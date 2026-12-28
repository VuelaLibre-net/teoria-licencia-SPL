"""Conserva la última edición de cada libro, idioma y formato de build/."""

from __future__ import annotations

import argparse
import re
from collections import defaultdict
from datetime import date
from importlib import import_module
from pathlib import Path

# La serie 1.0-rc.N precede a 1.0.0-rc.0. Compartimos el criterio del manual.
version_to_tuple = import_module("consolidar-completo").version_to_tuple

FORMATOS = {"pdf": ".pdf", "epub": ".epub", "rag": ".md", "web": ".web.tar.gz", "anki": ".apkg"}
NOMBRE = re.compile(r"(.+)-([0-9]+\.[0-9]+(?:\.[0-9]+)?(?:-rc\.[0-9]+)?)-([0-9]{6})")


def anteriores(raiz: Path, libros: set[str], generado: Path | None = None):
    """Con --generado, sólo limpia el grupo cuya última edición acaba de salir."""
    if raiz.is_symlink():
        return
    for formato, extension in FORMATOS.items():
        carpeta = raiz / formato
        if generado is not None and generado.parent != carpeta:
            continue
        if carpeta.is_symlink() or not carpeta.is_dir():
            continue
        grupos = defaultdict(list)
        for ruta in carpeta.glob(f"*{extension}"):
            if ruta.is_symlink() or not ruta.is_file():
                continue
            nombre = NOMBRE.fullmatch(ruta.name.removesuffix(extension))
            if not nombre:
                continue
            libro, version, fecha = nombre.groups()
            completo = libro == "manual-completo" and formato in ("pdf", "epub", "rag", "anki")
            if libro not in libros and not completo:
                continue
            try:
                dia = date.fromisoformat(f"20{fecha[:2]}-{fecha[2:4]}-{fecha[4:]}")
            except ValueError:
                continue
            grupos[libro].append((version_to_tuple(version), dia, ruta))

        for ediciones in grupos.values():
            ediciones.sort()
            ultima = ediciones[-1][2]
            if generado is not None and generado != ultima:
                continue
            if ultima.stat().st_size == 0:
                continue
            for _, _, ruta in ediciones[:-1]:
                yield ruta


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("raiz", type=Path)
    parser.add_argument("libros", nargs="+")
    parser.add_argument("--generado", type=Path)
    parser.add_argument("--simular", action="store_true")
    args = parser.parse_args()
    if args.generado and (not args.generado.is_file() or not args.generado.stat().st_size):
        parser.error(f"Entregable ausente o vacío: {args.generado}")

    rutas = sorted(anteriores(args.raiz, set(args.libros), args.generado))
    for ruta in rutas:
        if not args.simular:
            ruta.unlink()
        print(f"{'Se borraría' if args.simular else 'Borrado'}: {ruta}")
    if not args.generado:
        print(f"Versiones antiguas: {len(rutas)}")


if __name__ == "__main__":
    main()
