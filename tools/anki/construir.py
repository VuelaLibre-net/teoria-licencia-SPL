#!/usr/bin/env python3
"""Compila los mazos de un libro, o de la colección, a un paquete Anki (.apkg).

    tools/anki/construir.py <libro> <versión> <fecha-iso> <estado> <salida.apkg>
    tools/anki/construir.py --completo <salida.apkg> (<libro> <versión> <fecha-iso> <estado>)...

El segundo modo junta los libros en un solo árbol, para compartirlo en AnkiWeb
(ver `ANKIWEB.md`). Las tarjetas son las mismas notas, con los mismos GUID, que en
los mazos sueltos: quien importe los dos no las duplica.

Los cuatro datos se los pasa el **Makefile**, igual que al PDF, al EPUB, al RAG y
al paquete web: versión del `_quarto.yml`, fecha del último commit y estado de
`estado_libro`. No se deducen aquí; sería una quinta copia de esa lógica y
divergiría sin dar error.

Las tarjetas salen de `tools/anki/mazos/<libro>/capNN.yml`, que son fuente
canónica escrita a mano (ver `extraer.py`). Viven fuera del directorio del libro
a propósito: `fecha_libro` es el último commit que tocó `<libro>/`, así que
guardarlas dentro movería la fecha del colofón —y con ella el nombre del PDF, del
EPUB, del RAG y del paquete web— cada vez que se corrigiera una tarjeta.

⚠️ El .apkg es un mazo que el alumno **reimporta** sobre el suyo, no un fichero
nuevo cada vez. Eso obliga a que los identificadores sean estables: ver
`modelo.py`. Si dejan de serlo, la reimportación no actualiza: duplica, y el
alumno pierde el historial de repaso sin que nada dé error.
"""

from __future__ import annotations

import pathlib
import re
import sys
import unicodedata

import genanki
import yaml

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from modelo import MODELOS_POR_IDIOMA, guid, id_estable, markdown_a_html  # noqa: E402

RAIZ = pathlib.Path(__file__).resolve().parents[2]
MAZOS = RAIZ / "tools" / "anki" / "mazos"

CATEGORIAS = {"Seguridad", "Normativa", "Regla de oro", "Airmanship",
              "Safety", "Regulation", "Golden rule"}

# Lo que el mazo escribe por su cuenta, por idioma. La edición inglesa cuelga de
# su propia raíz para no mezclarse con los mazos españoles del alumno.
TEXTOS = {
    "es": {
        "raiz": "SPL",
        "cap": "cap.",
        "estado": "Estado de este mazo",
        "aviso": "El libro del que salen estas tarjetas todavía no es definitivo; su "
                 "contenido puede cambiar. Contrasta con el manual antes de dar por "
                 "buena una tarjeta que te choque.",
        "aviso_completo": "Los libros de los que salen estas tarjetas todavía no son "
                          "definitivos; su contenido puede cambiar. Contrasta con el manual "
                          "antes de dar por buena una tarjeta que te choque.",
        "generado": "Generado el",
        "licencia": '© 2026 <a href="https://vuelalibre.net">VuelaLibre.net</a>. Licencia '
                    '<a href="https://creativecommons.org/licenses/by-sa/4.0/deed.es">CC BY-SA 4.0</a>: '
                    "cita a VuelaLibre.net y comparte las adaptaciones con la misma licencia.",
    },
    "en": {
        "raiz": "SPL (EN)",
        "cap": "ch.",
        "estado": "Status of this deck",
        "aviso": "The book these cards come from is not final yet; its content may "
                 "change. Check the manual before trusting a card that surprises you.",
        "aviso_completo": "The books these cards come from are not final yet; their content "
                          "may change. Check the manual before trusting a card that "
                          "surprises you.",
        "generado": "Generated on",
        "licencia": '© 2026 <a href="https://vuelalibre.net">VuelaLibre.net</a>. Licence '
                    '<a href="https://creativecommons.org/licenses/by-sa/4.0/deed.en">CC BY-SA 4.0</a>: '
                    "credit VuelaLibre.net and share adaptations under the same licence.",
    },
}


def slug(texto: str) -> str:
    """Normaliza una etiqueta para Anki, que separa las etiquetas por espacios."""
    plano = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", plano.lower()).strip("-")


def idioma_libro(libro: str) -> str:
    quarto = (RAIZ / libro / "_quarto.yml").read_text(encoding="utf-8")
    m = re.search(r'^lang:\s*"?([a-z]+)"?', quarto, re.M)
    return m.group(1) if m else "es"


def titulo_libro(libro: str) -> str:
    quarto = (RAIZ / libro / "_quarto.yml").read_text(encoding="utf-8")
    m = re.search(r'^\s+title:\s*"([^"]+)"', quarto, re.M)
    if not m:
        raise SystemExit(f"✗ {libro}/_quarto.yml no declara title:")
    return m.group(1)


def mazo_libro(libro: str) -> str:
    """Nombre del mazo de una asignatura.

    El mazo raíz agrupa las nueve asignaturas bajo un solo árbol plegable en
    Anki; cada asignatura es un submazo, y cada capítulo un submazo suyo.
    """
    numero = int(pathlib.PurePosixPath(libro).name.split("-")[0])
    return f"{TEXTOS[idioma_libro(libro)]['raiz']}::{numero:02d} {titulo_libro(libro)}"


def campos_de(tarjeta: dict, fuente: str) -> tuple[str, list[str]]:
    tipo = tarjeta.get("tipo", "basica")
    if tipo == "basica":
        return tipo, [
            markdown_a_html(tarjeta["anverso"]),
            markdown_a_html(tarjeta["reverso"]),
            fuente,
        ]
    if tipo == "cloze":
        return tipo, [
            markdown_a_html(tarjeta["texto"]),
            markdown_a_html(tarjeta.get("extra", "")) if tarjeta.get("extra") else "",
            fuente,
        ]
    raise SystemExit(f"✗ Tipo de tarjeta desconocido: {tipo!r} (id {tarjeta.get('id')})")


def anadir_libro(mazos: dict[str, genanki.Deck], libro: str, version: str) -> int:
    """Añade a `mazos` las tarjetas de un libro y devuelve cuántas son."""
    directorio = MAZOS / libro
    if not directorio.is_dir():
        raise SystemExit(f"✗ No hay mazos para {libro}: falta {directorio.relative_to(RAIZ)}")

    idioma = idioma_libro(libro)
    textos = TEXTOS[idioma]
    modelos = MODELOS_POR_IDIOMA[idioma]
    # Los libros ingleses van como en/<libro>: la etiqueta cambia la barra por el
    # separador de jerarquía de Anki.
    etiqueta_libro = libro.replace("/", "::")
    nombre_libro = titulo_libro(libro)
    raiz = mazo_libro(libro)

    vistos: set[str] = set()
    total = 0

    for ruta in sorted(directorio.glob("cap[0-9][0-9].yml")):
        # ⚠️ El error de YAML más frecuente al escribir tarjetas es un `: ` en
        # medio de un escalar sin comillas («Resumen SERA.8001: ¿qué recibe…»),
        # que el analizador toma por un mapa anidado. Sin este mensaje, lo que
        # se ve es una traza de treinta líneas de pyyaml.
        try:
            datos = yaml.safe_load(ruta.read_text(encoding="utf-8")) or {}
        except yaml.YAMLError as e:
            marca = getattr(e, "problem_mark", None)
            donde = f" (línea {marca.line + 1})" if marca else ""
            raise SystemExit(
                f"✗ {ruta.relative_to(RAIZ)}{donde}: YAML inválido.\n"
                "  Si el texto lleva «: » en medio, ponlo entre comillas o usa un bloque |.\n"
                f"  {getattr(e, 'problem', e)}"
            ) from None
        if datos.get("libro") != libro:
            raise SystemExit(f"✗ {ruta.name} dice libro: {datos.get('libro')!r}, se esperaba {libro!r}")
        capitulo = int(datos["capitulo"])
        # Los títulos llevan cursivas («(*airworthiness*)»), pero el nombre de un
        # mazo y el pie `Fuente` son texto plano: ahí el asterisco sale literal.
        titulo_cap = datos["titulo"].replace("*", "")
        tarjetas = datos.get("tarjetas") or []
        if not tarjetas:
            continue

        nombre_mazo = f"{raiz}::{capitulo:02d} {titulo_cap}"
        mazo = mazos.setdefault(
            nombre_mazo,
            genanki.Deck(id_estable(nombre_mazo), nombre_mazo, textos["licencia"]),
        )
        fuente = f"{nombre_libro} · {textos['cap']} {capitulo} — {titulo_cap} · v{version}"

        for tarjeta in tarjetas:
            id_tarjeta = tarjeta["id"]
            if id_tarjeta in vistos:
                raise SystemExit(f"✗ id de tarjeta repetido en {libro}: {id_tarjeta!r}")
            vistos.add(id_tarjeta)

            tipo, campos = campos_de(tarjeta, fuente)
            etiquetas = [f"spl::{etiqueta_libro}", f"spl::{etiqueta_libro}::cap{capitulo:02d}"]
            for extra in tarjeta.get("etiquetas") or []:
                etiquetas.append(f"spl::{slug(extra)}" if extra not in CATEGORIAS
                                 else f"spl::recuadro::{slug(extra)}")
            mazo.add_note(
                genanki.Note(
                    model=modelos[tipo],
                    fields=campos,
                    tags=etiquetas,
                    guid=guid(libro, capitulo, id_tarjeta),
                )
            )
            total += 1

    if not total:
        raise SystemExit(f"✗ {libro}: los mazos no tienen ni una tarjeta escrita")
    return total


def escribir(mazos: dict[str, genanki.Deck], salida: pathlib.Path) -> None:
    salida.parent.mkdir(parents=True, exist_ok=True)
    genanki.Package(list(mazos.values())).write_to_file(salida)


def construir(libro: str, version: str, fecha: str, estado: str, salida: pathlib.Path) -> int:
    mazos: dict[str, genanki.Deck] = {}
    total = anadir_libro(mazos, libro, version)

    idioma = idioma_libro(libro)
    textos = TEXTOS[idioma]
    raiz = mazo_libro(libro)
    nombre_libro = titulo_libro(libro)

    # ⚠️ El estado editorial viaja en una tarjeta propia y no en el nombre del
    # mazo: el nombre es la identidad del mazo en la colección del alumno y
    # cambiarlo al pasar de «En revisión» a completado le crearía un árbol nuevo
    # y le dejaría el viejo al lado, con las tarjetas duplicadas.
    if estado:
        aviso = mazos.setdefault(
            raiz, genanki.Deck(id_estable(raiz), raiz, textos["licencia"])
        )
        aviso.add_note(
            genanki.Note(
                model=MODELOS_POR_IDIOMA[idioma]["basica"],
                fields=[
                    markdown_a_html(f"**{textos['estado']}:** {nombre_libro} v{version}"),
                    markdown_a_html(f"**{estado}.** {textos['aviso']}"),
                    f"{textos['generado']} {fecha}",
                ],
                tags=[f"spl::{libro.replace('/', '::')}", "spl::aviso"],
                guid=guid(libro, 0, "aviso-de-estado"),
            )
        )

    escribir(mazos, salida)
    return total


def construir_completo(libros: list[tuple[str, ...]], salida: pathlib.Path) -> int:
    """Junta varios libros, dados como (libro, versión, fecha, estado), en un árbol."""
    idiomas = {idioma_libro(libro) for libro, *_ in libros}
    if len(idiomas) != 1:
        raise SystemExit("✗ El mazo completo no puede mezclar idiomas")
    idioma = idiomas.pop()
    textos = TEXTOS[idioma]
    raiz = textos["raiz"]

    # El mazo raíz se declara aunque no lleve aviso: su descripción es donde se
    # lee la licencia al abrir la colección entera.
    mazos = {raiz: genanki.Deck(id_estable(raiz), raiz, textos["licencia"])}
    total = sum(anadir_libro(mazos, libro, version) for libro, version, _, _ in libros)

    # Un solo aviso en la raíz, y no los nueve de los mazos sueltos: serían las
    # nueve primeras tarjetas que vería el alumno, todas iguales.
    pendientes = [
        f"- {mazo_libro(libro).split('::', 1)[1]}: v{version}. {estado}"
        for libro, version, _, estado in libros if estado
    ]
    if pendientes:
        mazos[raiz].add_note(
            genanki.Note(
                model=MODELOS_POR_IDIOMA[idioma]["basica"],
                fields=[
                    markdown_a_html(f"**{textos['estado']}**"),
                    markdown_a_html(textos["aviso_completo"] + "\n\n" + "\n".join(pendientes)),
                    f"{textos['generado']} {max(fecha for _, _, fecha, _ in libros)}",
                ],
                tags=["spl::aviso"],
                guid=guid(f"completo-{idioma}", 0, "aviso-de-estado"),
            )
        )

    escribir(mazos, salida)
    return total


def main(argv: list[str]) -> int:
    if len(argv) > 3 and argv[1] == "--completo" and (len(argv) - 3) % 4 == 0:
        salida, datos = argv[2], argv[3:]
        libros = [tuple(datos[i:i + 4]) for i in range(0, len(datos), 4)]
        total = construir_completo(libros, pathlib.Path(salida))
        print(f"✓ {total} tarjetas en {salida}")
        return 0
    if len(argv) != 6:
        print(__doc__, file=sys.stderr)
        return 2
    _, libro, version, fecha, estado, salida = argv
    total = construir(libro, version, fecha, estado, pathlib.Path(salida))
    print(f"✓ {total} tarjetas en {salida}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
