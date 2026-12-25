#!/usr/bin/env python3
"""Calca los modelos en ráster de las figuras del libro 09.

Los modelos, láminas de color plano, no se versionan: lo que queda en el
repositorio es su calco, `arte/09-*.svg`, que `09_navegacion.py` completa. Sólo
hace falta repetirlo si cambia un modelo.

Se calca una cosa: las cifras manuscritas de la tablilla de desvíos. La rejilla,
los rótulos impresos y las demás figuras del libro se dibujan enteros por código.

Uso:
    python3 tools/figuras/modelos_09.py CARPETA_DE_MODELOS [nombre ...]
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from estilo import CREMA
from vectoriza import calca_modelos

PAPEL = "#FFFDF1"
TINTA = "#0432F5"

# nombre: (comienzo del archivo del modelo, opciones de `vectoriza`)
MODELOS = {
    "09-cap02-tablilla": ("ChatGPT Image Dec 25, 2026, 12_04_13", dict(
        paleta={PAPEL: CREMA, "#CFE2FA": CREMA, "#0A1A5C": CREMA, TINTA: "#1F4FD8"},
        minimo=30.0)),
}

if __name__ == "__main__":
    calca_modelos(MODELOS, __doc__, sys.argv[1:])
