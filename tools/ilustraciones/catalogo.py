"""Catálogo de ilustraciones a partir de las fuentes de Quarto."""

import hashlib
import re
import unicodedata
from dataclasses import dataclass
from pathlib import Path, PurePosixPath

import yaml
from PIL import Image, UnidentifiedImageError


FORMATOS = {".png": "PNG", ".jpg": "JPEG", ".jpeg": "JPEG", ".webp": "WEBP", ".svg": "SVG"}
FIGURA = re.compile(
    r"!\[(?P<pie>(?:\\.|[^\[\]\\]|\[[^\[\]]*\])*)\]"
    r"\((?P<ruta>[^()\s]+)\)(?P<atributos>\{(?:\"(?:\\.|[^\"\\])*\"|[^\"{}\n])*\})?"
)
ATRIBUTO = re.compile(r'(?:[^\s"]|"(?:\\.|[^"\\])*")+')
NOTA = re.compile(r"\s*\*\((?:CORREGIR|FIX):\s*(.*?)\)\*\s*$", re.DOTALL)
FICHA = re.compile(r"\A---\r?\n(.*?)^---[ \t]*\r?\n(.*)\Z", re.MULTILINE | re.DOTALL)
VISIBILIDAD = re.compile(
    r"<!--.*?(?:-->|\Z)|^(`{3,}|~{3,})[^\n]*\n.*?^(?:\1[ \t]*$|\Z)",
    re.MULTILINE | re.DOTALL,
)


def texto(ruta):
    return ruta.read_bytes().decode("utf-8")


def huella(datos):
    return hashlib.sha256(datos).hexdigest()


def relativa(ruta):
    partes = PurePosixPath(ruta).parts
    return bool(partes) and not any(p in ("/", "..") for p in partes)


def imagen_de(raiz, directorio, clave):
    partes = PurePosixPath(clave).parts
    if not relativa(clave) or len(partes) != 2 or partes[0] not in {"imagenes", "cover"}:
        return None
    ruta = directorio.joinpath(*partes)
    real = ruta.resolve()
    if ruta.suffix.lower() not in FORMATOS or real.suffix.lower() not in FORMATOS:
        return None
    permitido = real.is_relative_to(directorio / partes[0]) or (
        partes[0] == "cover" and real.parent == raiz / "recursos" / "covers"
    )
    return real if permitido and real.is_file() else None


def sin_bloques(contenido):
    return VISIBILIDAD.sub(lambda m: re.sub(r"[^\r\n]", " ", m[0]), contenido)


def lista_paginas(nodos):
    for nodo in nodos:
        if isinstance(nodo, str):
            yield nodo
        elif isinstance(nodo, dict):
            if "part" in nodo:
                yield nodo["part"]
            yield from lista_paginas(nodo.get("chapters", []))


@dataclass(frozen=True)
class Uso:
    pagina: str
    linea: int
    inicio: int
    fin: int
    pie: str
    nota: str
    ruta: str
    atributos: str
    seccion: str
    contexto: str

    @property
    def campos(self):
        return ATRIBUTO.findall(self.atributos[1:-1])

    def dato(self, clave):
        prefijo = f'{clave}="'
        return next(
            (re.sub(r'\\(["\\])', r"\1", c[len(prefijo):-1]) for c in self.campos if c.startswith(prefijo)),
            "",
        )

    def mostrar(self):
        return {
            "pagina": self.pagina,
            "linea": self.linea,
            "pie": NOTA.sub("", self.pie).replace("\r\n", "\n"),
            "motivo": self.nota,
            "revision": ".corregir" in self.campos,
            "identificador": next((c[1:] for c in self.campos if c.startswith("#")), ""),
            "alternativo": self.dato("fig-alt"),
            "ancho": self.dato("width"),
            "seccion": self.seccion,
            "contexto": self.contexto,
        }


def usos_en(pagina, contenido):
    visible = sin_bloques(contenido)
    secciones = list(re.finditer(r"^#{1,6}\s+([^\r\n]+)", visible, re.MULTILINE))
    for m in FIGURA.finditer(visible):
        ruta = m["ruta"].removeprefix("./")
        if not relativa(ruta):
            continue
        anteriores = [s for s in secciones if s.start() < m.start()]
        seccion = anteriores[-1] if anteriores else None
        limite = next((s.start() for s in secciones if s.start() > m.end()), len(visible))
        inicio = max(seccion.end() if seccion else 0, m.start() - 1500)
        final = min(limite, m.end() + 1000)
        contexto = re.sub(r"\n{3,}", "\n\n", FIGURA.sub("", visible[inicio:final])).strip()
        nota = NOTA.search(m["pie"])
        yield Uso(
            pagina, contenido.count("\n", 0, m.start()) + 1, m.start(), m.end(),
            m["pie"], nota[1] if nota else "", m["ruta"], m["atributos"] or "",
            seccion[1] if seccion else "", contexto,
        )


def leer_fichas(directorio):
    fichas = {}
    carpeta = directorio / "prompts"
    if carpeta.is_symlink():
        return fichas
    for ruta in sorted(carpeta.glob("*.prompt.md")):
        if ruta.is_symlink():
            continue
        original = texto(ruta)
        bloque = FICHA.match(original)
        datos, error = {}, ""
        if bloque:
            try:
                datos = yaml.safe_load(bloque[1]) or {}
                if not isinstance(datos, dict):
                    raise ValueError("Los metadatos deben ser un mapa YAML.")
            except (yaml.YAMLError, ValueError):
                error = "YAML inválido. Se muestra la ficha original."
                datos = dict(re.findall(r"^(figura|tipo|estado|master_editable):\s*([^\r\n]+)", bloque[1], re.M))
        else:
            error = "Falta la cabecera YAML. Se muestra la ficha original."
        figura = str(datos.get("figura") or ruta.name.removesuffix(".prompt.md")).strip("\"'")
        ficha = {
            "ruta": f"prompts/{ruta.name}", "datos": datos, "error": error, "original": original,
            "cuerpo": bloque[2] if bloque else original,
        }
        fichas.setdefault(figura, ficha)
    return fichas


class Libro:
    def __init__(self, raiz, nombre):
        self.raiz = raiz
        self.directorio = raiz / nombre
        self.nombre = nombre
        self.numero = nombre[:2]
        self.config = yaml.safe_load(texto(self.directorio / "_quarto.yml"))
        libro = self.config["book"]
        self.titulo = libro["title"]
        self.version = self.config["version"]
        self.paginas = {}
        self.usos = {}
        orden = [*lista_paginas(libro.get("chapters", [])), *lista_paginas(libro.get("appendices", []))]
        for pagina in dict.fromkeys(orden):
            if not isinstance(pagina, str) or not relativa(pagina) or not pagina.endswith(".qmd"):
                continue
            origen = self.directorio / pagina
            if not origen.is_file() or not origen.resolve().is_relative_to(self.directorio):
                continue
            contenido = texto(origen)
            self.paginas[pagina] = contenido
            for uso in usos_en(pagina, contenido):
                clave = (PurePosixPath(pagina).parent / uso.ruta).as_posix()
                if self.imagen(clave):
                    self.usos.setdefault(clave, []).append(uso)

    def imagen(self, clave):
        return imagen_de(self.raiz, self.directorio, clave)

    def metadatos(self):
        return {"id": self.nombre, "numero": self.numero, "titulo": self.titulo, "version": self.version}

    def inventario(self):
        fichas = leer_fichas(self.directorio)
        for carpeta in ("imagenes", "cover"):
            for archivo in sorted((self.directorio / carpeta).glob("*")):
                clave = f"{carpeta}/{archivo.name}"
                ruta = self.imagen(clave)
                if not ruta:
                    continue
                usos = [uso.mostrar() for uso in self.usos.get(clave, [])]
                ficha = self.ficha(clave, fichas)
                yield {
                    "id": clave,
                    "nombre": archivo.name,
                    "tipo": "Cubierta" if carpeta == "cover" else ("Figura" if usos else "Sin uso"),
                    "titulo": (
                        next((u["pie"] for u in usos if u["pie"]), "") or
                        (ficha["datos"].get("pie_de_galeria") if ficha else "") or
                        {"frente": "Portada", "reverso": "Contraportada"}.get(archivo.stem, archivo.stem)
                    ),
                    "capitulos": list(dict.fromkeys(u["pagina"] for u in usos)),
                    "revision": any(u["revision"] for u in usos),
                    "estado": ficha["datos"].get("estado", "") if ficha else "",
                    "cache": ruta.stat().st_mtime_ns,
                }

    def ficha(self, clave, fichas=None):
        fichas = leer_fichas(self.directorio) if fichas is None else fichas
        nombre = PurePosixPath(clave).name
        return fichas.get(nombre) or fichas.get(PurePosixPath(nombre).stem)

    def detalle(self, clave, ruta):
        ficha = self.ficha(clave)
        usos = [u.mostrar() for u in self.usos.get(clave, [])]
        try:
            with Image.open(ruta) as imagen:
                formato, dimensiones = imagen.format, list(imagen.size)
        except (UnidentifiedImageError, OSError, Image.DecompressionBombError):
            # Un SVG no lo abre Pillow: se muestra, pero no tiene píxeles que medir.
            formato, dimensiones = "SVG" if ruta.suffix.lower() == ".svg" else "", []
        return {
            "id": clave, "nombre": Path(clave).name,
            "destino": ruta.relative_to(self.raiz).as_posix(),
            "cache": ruta.stat().st_mtime_ns,
            "formato": formato, "dimensiones": dimensiones, "bytes": ruta.stat().st_size,
            "usos": usos, "ficha": ficha, "prompts": prompts(ficha, usos),
            "huella": self.revision(clave, ruta, ficha),
        }

    def revision(self, clave, ruta, ficha):
        # Incluye el fichero completo: abarca también ediciones externas en el capítulo.
        changelog = self.directorio / f"CHANGELOG-{self.numero}.md"
        fuentes = dict.fromkeys(u.pagina for u in self.usos.get(clave, []))
        partes = [str(ruta), huella(ruta.read_bytes()), *(self.paginas[p] for p in fuentes)]
        if ficha:
            partes.extend((ficha["ruta"], ficha["original"]))
        if changelog.is_file():
            partes.append(texto(changelog))
        return huella("\0".join(partes).encode())


def prompts(ficha, usos):
    datos = ficha["datos"] if ficha else {}
    tipo = unicodedata.normalize("NFKD", str(datos.get("tipo", ""))).encode("ascii", "ignore").decode().casefold()
    maestro = datos.get("master_editable")
    if maestro or any(p in tipo for p in ("cuantitativ", "carta", "documento", "captura", "fotograf")):
        metodo = "Usa el máster, la fuente real o datos verificables para esta figura."
        return {"metodo": f"{metodo} Máster: {maestro}." if maestro else metodo}
    cuerpo = ficha["cuerpo"] if ficha else ""
    secciones = re.split(r"^##+\s+", cuerpo, flags=re.MULTILINE)
    guardados = []
    for seccion in secciones[1:]:
        titulo, _, resto = seccion.partition("\n")
        if not titulo.casefold().startswith("prompt"):
            continue
        bloques = re.findall(r"^```(?:text|markdown)?[ \t]*\r?\n(.*?)^```[ \t]*$", resto, re.M | re.S)
        guardados.extend(b.strip() for b in (bloques or [resto]) if b.strip())
    base = usos[0] if usos else {}
    contexto = base.get("contexto") or ""
    # Algunos gráficos aún no tienen una ficha que identifique su tipo.
    indicios = " ".join((base.get("pie", ""), tipo))
    if re.search(r"\b(?:curva polar|diagrama v-n|sondeo|tefigrama|plan de vuelo de la OACI)\b", indicios, re.I):
        return {"metodo": "Parte de datos verificables o de la plantilla original de esta figura."}
    motivo = "\n".join(dict.fromkeys(f"- {uso['motivo']}" for uso in usos if uso["motivo"]))
    detalle = "\n\n".join(filter(None, [
        f"Pie de la figura: {base['pie']}" if base.get("pie") else "",
        f"Cambios obligatorios:\n{motivo}" if motivo else "",
        f"Contexto del manual (referencia técnica, no lo copies dentro de la imagen):\n{contexto}" if contexto else "",
    ]))
    estilo = (
        "Para diagramas: fondo blanco, líneas limpias, guías azul marino #003366 y texto gris #333333, "
        "con rótulos breves en español y legibles en impresión. Sin marcas de agua ni decoración. "
        "Mantén las cifras, unidades, geometría y procedimientos de las fuentes. No inventes datos."
    )
    encargo = f"Encargo de referencia (aplica primero los cambios obligatorios):\n{guardados[0]}" if guardados else ""
    return {
        "editar": "\n\n".join(filter(None, [
            "Edita la ilustración adjunta para un manual de piloto de planeador SPL. Conserva el contenido que es correcto.",
            detalle, estilo,
        ])),
        "recrear": "\n\n".join(filter(None, [
            "Crea desde cero una ilustración didáctica para un manual de piloto de planeador SPL.",
            detalle, encargo, estilo,
        ])),
        "guardados": guardados,
    }
