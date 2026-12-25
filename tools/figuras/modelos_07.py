#!/usr/bin/env python3
"""Calca los modelos en ráster de las figuras del libro 07.

Los modelos, láminas de color plano con los rótulos en español, no se versionan:
lo que queda en el repositorio es su calco sin rótulos, `arte/07-*.svg`, que
`07_planificacion.py` pone de fondo y completa con textos, flechas y cotas. Sólo
hace falta repetirlo si cambia un modelo.

Son dos: el perfil del planeador y el paisaje del cono de alcance. Las otras ocho
figuras son gráficas y formularios, y se dibujan enteras por código.

Uso:
    python3 tools/figuras/modelos_07.py CARPETA_DE_MODELOS [nombre ...]
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from estilo import CREMA, MARINO
from vectoriza import calca_modelos, disco, rect

F = "#FCF6ED"
B = "#FFFFFF"
SOMBRA = "#D0DEE6"
VIDRIO = "#CCE8F2"


def salvo(ancho, alto, zona, color="#FAF6EA"):
    """Rectángulos que tapan todo el modelo menos `zona`."""
    x0, y0, x1, y1 = zona
    return [rect(0, 0, ancho, y0, color), rect(0, y1, ancho, alto, color),
            rect(0, y0, x0, y1, color), rect(x1, y0, ancho, y1, color)]


# nombre: (comienzo del archivo del modelo, opciones de `vectoriza`)
MODELOS = {
    "07-cap01-datum-momento": ("03871953", dict(
        # Donde una línea de referencia cruza el contorno, su color pasa a marino.
        paleta={F: CREMA, B: B, SOMBRA: "#CDDDE6", VIDRIO: "#C9E4EF", "#546F81": "#546F81",
                "#1D375A": MARINO, "#CF7037": MARINO, "#2D7D5A": MARINO},
        lineas=(F, B, "#1D375A", "#CF7037", "#2D7D5A"), minimo=4.0,
        pintar=[rect(0, 0, 1408, 149, F), rect(0, 149, 1140, 227, F), rect(0, 404, 1408, 704, F), rect(700, 370, 1140, 404, F),
                # Lastre de morro.
                rect(100, 220, 110, 297, F), rect(102, 303, 108, 325, B), disco(105, 331, 9, B),
                rect(102, 338, 108, 359, B), rect(102, 360, 108, 370, SOMBRA), rect(102, 376, 108, 404, F),
                # Piloto.
                rect(313, 220, 320, 228, F), rect(313, 234, 320, 246, VIDRIO), rect(314, 250, 319, 299, "#1D375A"),
                rect(312, 303, 321, 306, B), disco(316, 313, 9, B), rect(313, 320, 320, 371, B),
                rect(313, 373, 320, 385, SOMBRA), rect(313, 391, 320, 404, F),
                # Datum.
                rect(453, 220, 461, 259, F), ([(453, 267), (461, 269), (461, 288), (453, 300)], B),
                ([(453, 312), (460, 315), (462, 365), (453, 366)], B), rect(453, 367, 461, 380, SOMBRA),
                rect(453, 386, 461, 404, F),
                # Planeador vacío.
                rect(690, 205, 780, 232, F),
                ([(556, 279), (556, 225), (710, 200), (710, 290), (640, 284), (567, 279)], F),
                rect(559, 289, 567, 292, B), disco(563, 303, 9, SOMBRA), rect(559, 294, 567, 313, SOMBRA),
                rect(559, 321, 567, 366, SOMBRA), rect(559, 373, 567, 404, F),
                # Centro de gravedad y su llamada.
                disco(515, 341, 14, SOMBRA), ([(526, 336), (586, 358), (582, 364), (526, 348)], SOMBRA),
                ([(596, 366), (604, 364), (760, 395), (760, 404), (690, 404)], F),
                # Lastre de cola.
                ([(1030, 200), (1195, 280), (1192, 288), (1030, 240)], F),
                ([(1208, 285), (1243, 298), (1240, 308), (1206, 292)], B), disco(1249, 307, 9, B),
                rect(1246, 312, 1252, 314, B), rect(1246, 316, 1252, 320, SOMBRA), rect(1246, 326, 1252, 404, F)])),
    # Sólo el paisaje, alisado: el cono, la base y las cotas los dibuja el script encima
    # de sus propias líneas.
    "07-cap05-cono-alcance": ("76402d58", dict(
        paleta={"#FAF6EA": CREMA, "#E8F1F3": CREMA, "#C7DBD0": "#C7DBD0", "#AEC6A3": "#B2CBA5",
                "#C3D5B3": "#C3D5B3", "#8FAF86": "#9AB78F", "#9EBA91": "#9AB78F", "#7CA280": "#7CA280",
                "#6D9475": "#6D9475", "#8FB0A2": "#8FB0A2", "#9DC2BD": "#A7CCD1", "#A7CCD1": "#A7CCD1",
                "#C6DDE8": "#C6DDE8", "#86B1C6": "#86B1C6", "#A08572": "#B5937A", "#B5B3AC": "#C9C2B4",
                "#4F6B62": "#6D9475", "#1D3B60": "#6D9475"},
        lineas=("#FAF6EA", "#86B1C6", "#4F6B62", "#1D3B60"), minimo=60.0, tolerancia=1.0, mediana=5,
        pintar=[rect(850, 40, 1152, 350, "#FAF6EA"), rect(858, 350, 1140, 396, "#C7DBD0"),
                rect(858, 396, 1140, 450, "#AEC6A3"), rect(120, 220, 390, 304, "#FAF6EA"),
                rect(470, 260, 660, 303, "#FAF6EA"), rect(560, 300, 712, 338, "#FAF6EA"),
                ([(556, 306), (640, 350), (556, 350)], "#C6DDE8"),
                ([(330, 300), (350, 300), (378, 330), (366, 330), (330, 312)], "#FAF6EA"),
                ([(364, 330), (380, 330), (412, 360), (405, 378), (385, 372)], "#C7DBD0"),
                rect(275, 744, 775, 843, "#8FAF86"), rect(676, 512, 760, 552, "#9EBA91")])),
    "07-cap05-planeador": ("76402d58", dict(
        paleta={"#FAF6EA": CREMA, "#C6DDE8": "#C6DDE8", "#1D3B60": MARINO},
        lineas=("#FAF6EA", "#1D3B60"), minimo=3.0, pintar=salvo(1152, 864, (470, 262, 662, 299)))),
}


if __name__ == "__main__":
    calca_modelos(MODELOS, __doc__, sys.argv[1:])
