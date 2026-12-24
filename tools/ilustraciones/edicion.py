"""Guarda cambios puntuales en Quarto y conserva una copia fuera del repositorio."""

import base64
import binascii
import io
import os
import re
import stat
import tempfile
from datetime import datetime
from pathlib import Path

import yaml
from PIL import Image, ImageCms, ImageOps, UnidentifiedImageError

from catalogo import ATRIBUTO, FICHA, FIGURA, FORMATOS, NOTA, Libro, texto


MAX_IMAGEN = 16 * 1024 * 1024
MAX_PIXELES = 36_000_000
SRGB = ImageCms.createProfile("sRGB")


class Conflicto(ValueError):
    pass


def raster(datos, destino):
    try:
        bruto = base64.b64decode(datos, validate=True)
    except (ValueError, binascii.Error, TypeError) as error:
        raise ValueError("No se pudo leer la imagen importada.") from error
    if len(bruto) > MAX_IMAGEN:
        raise ValueError("La imagen importada supera los 16 MiB.")
    try:
        with Image.open(io.BytesIO(bruto)) as fuente:
            if fuente.format not in FORMATOS.values() or getattr(fuente, "is_animated", False):
                raise ValueError("Importa una imagen estática PNG, JPEG o WebP.")
            if fuente.width * fuente.height > MAX_PIXELES:
                raise ValueError("La imagen importada supera los 36 megapíxeles.")
            imagen = ImageOps.exif_transpose(fuente)
            perfil = imagen.info.get("icc_profile")
            transparencia = imagen.convert("RGBA").getchannel("A")
            rgb = imagen.convert("RGB")
            if perfil:
                try:
                    entrada = ImageCms.ImageCmsProfile(io.BytesIO(perfil))
                    base = imagen if imagen.mode == "CMYK" else rgb
                    rgb = ImageCms.profileToProfile(base, entrada, SRGB, outputMode="RGB")
                except (ImageCms.PyCMSError, OSError):
                    raise ValueError("El perfil de color de la imagen no se puede convertir a sRGB.") from None
            salida = io.BytesIO()
            opciones = {}
            if destino == "JPEG":
                blanco = Image.new("RGB", imagen.size, "white")
                blanco.paste(rgb, mask=transparencia)
                rgb = blanco
                opciones = {"quality": 95, "subsampling": 0}
            elif transparencia.getextrema() != (255, 255):
                rgb.putalpha(transparencia)
            rgb.info.clear()
            rgb.save(salida, destino, **opciones)
            return salida.getvalue()
    except (UnidentifiedImageError, OSError, Image.DecompressionBombError) as error:
        raise ValueError("El archivo no es una imagen raster válida.") from error


def valor(payload, clave, limite=5000):
    dato = payload.get(clave, "")
    if not isinstance(dato, str) or "\0" in dato or len(dato) > limite:
        raise ValueError(f"El campo «{clave}» no es válido.")
    return dato.strip()


def actualizar_uso(uso, cambio):
    pie = valor(cambio, "pie")
    alternativo = valor(cambio, "alternativo")
    if NOTA.search(pie):
        raise ValueError("La nota de corrección ya tiene su propio campo.")
    if cambio.get("pie") != uso.mostrar()["pie"] and ("\n" in pie or "\r" in pie):
        raise ValueError("El pie debe quedar en un solo párrafo.")
    if "\n" in alternativo or "\r" in alternativo:
        raise ValueError("El texto alternativo debe quedar en una sola línea.")
    retirar = cambio.get("retirar") is True
    nota = NOTA.search(uso.pie)
    if nota and not retirar:
        pie += nota[0] if pie else nota[0].lstrip()
    atributos = uso.atributos
    if retirar or alternativo != uso.dato("fig-alt"):
        campos = ATRIBUTO.findall(atributos[1:-1])
        if retirar:
            campos = [c for c in campos if c != ".corregir"]
        if alternativo != uso.dato("fig-alt"):
            campos = [c for c in campos if not c.startswith('fig-alt="')]
            if alternativo:
                escapado = alternativo.replace("\\", "\\\\").replace('"', '\\"')
                campos.append(f'fig-alt="{escapado}"')
        atributos = "{" + " ".join(campos) + "}" if campos else ""
    marcado = f"![{pie}]({uso.ruta}){atributos}"
    if not FIGURA.fullmatch(marcado):
        raise ValueError("El pie contiene marcado que no se puede guardar en la figura.")
    return marcado


def campo_yaml(cabecera, clave, dato):
    valor_yaml = yaml.safe_dump({clave: dato}, allow_unicode=True, sort_keys=False, width=1000).rstrip()
    campo = re.compile(rf"^{re.escape(clave)}:[^\r\n]*(?:\r?\n[ \t]+[^\r\n]*)*", re.M)
    if campo.search(cabecera):
        return campo.sub(lambda _: valor_yaml, cabecera, count=1)
    return f"{cabecera.rstrip()}\n{valor_yaml}\n"


def actualizar_ficha(ficha, nombre, local, sustituida, origen, encargo):
    bloque = FICHA.match(ficha["original"]) if ficha else None
    if ficha and not bloque:
        raise ValueError("La ficha no tiene cabecera YAML. Corrígela antes de editar su procedencia.")
    cabecera, cuerpo = bloque.groups() if bloque else (f"schema: 1\nfigura: {nombre}\n", f"# {nombre}\n")
    if local is not None:
        cabecera = campo_yaml(cabecera, "pie_de_galeria", local)
    if sustituida:
        for clave, dato in {
            "estado": "borrador", "fecha": datetime.now().date().isoformat(),
            "herramienta": {"nombre": "ChatGPT (chatgpt.com)" if origen == "chatgpt" else "Importación local", "version": ""},
            "revision": {"persona": "", "fecha": ""},
        }.items():
            cabecera = campo_yaml(cabecera, clave, dato)
        anterior = ficha["datos"].get("herramienta") if ficha else None
        anterior = anterior.get("nombre", "") if isinstance(anterior, dict) else ""
        historial = f" Herramienta anterior: {anterior}." if anterior else ""
        cuerpo += (
            f"\n\n## Sustitución del {datetime.now().date().isoformat()}\n\n"
            f"Imagen importada en el taller; pendiente de revisión técnica.{historial}\n"
        )
        if encargo:
            delim = "`" * max(3, 1 + max(map(len, re.findall(r"`+", encargo)), default=0))
            cuerpo += f"\nEncargo utilizado:\n\n{delim}text\n{encargo}\n{delim}\n"
    return f"---\n{cabecera.rstrip()}\n---\n{cuerpo}".encode()


def anotar(ruta, nombre, paginas, acciones):
    contenido = texto(ruta)
    linea = f"\n* **{nombre} ({paginas})** — {'; '.join(acciones)}.\n"
    siguiente = re.search(r"^## \[.*", contenido, re.M)
    if siguiente and siguiente[0].strip() == "## [En curso]":
        posicion = siguiente.end()
        return (contenido[:posicion] + "\n" + linea + contenido[posicion:]).encode()
    if siguiente:
        posicion = siguiente.start()
        return (contenido[:posicion] + "## [En curso]\n" + linea + "\n" + contenido[posicion:]).encode()
    raise ValueError("No se encontró una sección de versión para anotar el cambio.")


def escribir(ruta, datos):
    ruta.parent.mkdir(parents=True, exist_ok=True)
    temporal = None
    try:
        with tempfile.NamedTemporaryFile(dir=ruta.parent, prefix=".taller-", delete=False) as fichero:
            temporal = Path(fichero.name)
            if ruta.exists():
                os.fchmod(fichero.fileno(), stat.S_IMODE(ruta.stat().st_mode))
            else:
                os.fchmod(fichero.fileno(), 0o644)
            fichero.write(datos)
            fichero.flush()
            os.fsync(fichero.fileno())
        os.replace(temporal, ruta)
    finally:
        if temporal:
            temporal.unlink(missing_ok=True)


def guardar(libro, clave, ruta, payload, datos):
    ficha = libro.ficha(clave)
    if payload.get("huella") != libro.revision(clave, ruta, ficha):
        raise Conflicto("La imagen o sus fuentes han cambiado. Vuelve a abrir la ficha antes de guardar.")

    cambios = payload.get("usos", [])
    usos = libro.usos.get(clave, [])
    if not isinstance(cambios, list) or len(cambios) != len(usos) or any(not isinstance(c, dict) for c in cambios):
        raise ValueError("La lista de apariciones de la imagen no es válida.")
    archivos = {}
    acciones = []
    originales = {}
    tocados = set()
    por_pagina = {}
    es_cubierta = clave.startswith("cover/")
    for uso, cambio in zip(usos, cambios):
        if es_cubierta:
            continue
        por_pagina.setdefault(uso.pagina, []).append((uso, cambio))
    for pagina, pares in por_pagina.items():
        antes = muestra = libro.paginas[pagina]
        for uso, cambio in reversed(pares):
            visible = uso.mostrar()
            if (
                cambio.get("pie") == visible["pie"] and cambio.get("alternativo") == visible["alternativo"]
                and cambio.get("retirar") is not True
            ):
                continue
            nuevo = actualizar_uso(uso, cambio)
            muestra = muestra[:uso.inicio] + nuevo + muestra[uso.fin:]
        if muestra != antes:
            archivo = (libro.directorio / pagina).resolve()
            if not archivo.is_relative_to(libro.directorio):
                raise Conflicto("La página de origen ya no pertenece al libro.")
            archivos[archivo] = muestra.encode()
            originales[archivo] = antes.encode()
            tocados.add(Path(pagina).stem)
    if tocados:
        acciones.append("se actualizan el pie, el texto alternativo o la marca de revisión")
    nueva = payload.get("imagen")
    if nueva and ruta.suffix.lower() == ".svg":
        raise ValueError("Esta figura se dibuja por código: cambia su máster y regenérala.")
    if nueva:
        archivos[ruta] = raster(nueva, FORMATOS[ruta.suffix.lower()])
        acciones.append("se sustituye la imagen")
        tocados.update(Path(uso.pagina).stem for uso in usos)
    local = valor(payload, "pie_local") if "pie_local" in payload else None
    if local == (ficha["datos"].get("pie_de_galeria", "") if ficha else ""):
        local = None
    if local is not None and usos and not es_cubierta:
        raise ValueError("Edita el pie publicado en su página de origen.")
    if local is not None or (nueva and not es_cubierta):
        nombre = Path(clave).name
        relativo = ficha["ruta"] if ficha else f"prompts/{Path(nombre).stem}.prompt.md"
        archivo = libro.directorio / relativo
        if not archivo.resolve().is_relative_to(libro.directorio / "prompts") or archivo.is_symlink():
            raise Conflicto("La ficha de procedencia no está dentro del directorio del libro.")
        archivos[archivo] = actualizar_ficha(
            ficha, nombre, local, bool(nueva), payload.get("origen"), valor(payload, "encargo", 20_000),
        )
        originales[archivo] = ficha["original"].encode() if ficha else None
    if acciones:
        registro = libro.directorio / f"CHANGELOG-{libro.numero}.md"
        if not registro.is_file() or registro.is_symlink():
            raise ValueError("No se encontró el CHANGELOG del libro.")
        ubicacion = ", ".join(sorted(tocados)) or ("cubierta" if es_cubierta else "recurso sin uso")
        archivos[registro] = anotar(registro, Path(clave).name, ubicacion, acciones)
    if not archivos:
        return {"mensaje": "No hay cambios que guardar."}

    # Detecta ediciones externas durante la preparación, antes de tocar los originales.
    actual = Libro(libro.raiz, libro.nombre)
    ruta_actual = actual.imagen(clave)
    if not ruta_actual or actual.revision(clave, ruta_actual, actual.ficha(clave)) != payload["huella"]:
        raise Conflicto("Un archivo ha cambiado mientras preparabas la edición.")
    for archivo in archivos:
        antes = archivo.read_bytes() if archivo.exists() else None
        if originales.setdefault(archivo, antes) != antes:
            raise Conflicto("Un archivo ha cambiado mientras preparabas la edición.")
    copia = Path(tempfile.mkdtemp(prefix=datetime.now().strftime("%Y%m%d-%H%M%S-"), dir=datos))
    for archivo, antes in originales.items():
        if antes is not None:
            respaldo = copia / archivo.relative_to(libro.raiz)
            respaldo.parent.mkdir(parents=True, exist_ok=True)
            respaldo.write_bytes(antes)
    escritos = []
    try:
        for archivo, contenido in archivos.items():
            escribir(archivo, contenido)
            escritos.append(archivo)
    except OSError as error:
        for archivo in reversed(escritos):
            if originales[archivo] is None:
                archivo.unlink()
            else:
                escribir(archivo, originales[archivo])
        raise OSError(f"No se pudo guardar. Copia de los originales: {copia}") from error
    return {"mensaje": "Cambios guardados.", "copia": str(copia)}
