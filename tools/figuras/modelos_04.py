#!/usr/bin/env python3
"""Calca los modelos en ráster de las figuras del libro 04.

Los modelos, láminas de color plano con los rótulos en español, no se versionan:
lo que queda en el repositorio es su calco sin rótulos, `arte/04-cap*.svg`, que
`04_comunicaciones.py` pone de fondo y completa con textos, relojes y pantallas.
Sólo hace falta repetirlo si cambia un modelo.

No se calcan la rosa de vientos ni la llamada de emergencia, que se dibujan por
código, ni la carta de Salamanca, que es la oficial de ENAIRE.

Uso:
    python3 tools/figuras/modelos_04.py CARPETA_DE_MODELOS [nombre ...]
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from estilo import CREMA, MARINO, NARANJA
from vectoriza import calca_modelos, disco, rect

F = "#FAF5EC"
FONDO = {F: CREMA}
BLANCO = "#FFFFFF"


def ovalo(cx, cy, rx, ry, color):
    """Esfera de un reloj visto de lado: se tapa y la rehace el script."""
    puntos, _ = disco(0, 0, 1, color)
    return ([(cx + x * rx, cy + y * ry) for x, y in puntos], color)


# nombre: (comienzo del archivo del modelo, opciones de `vectoriza`)
MODELOS = {
    "04-cap01-disciplina-radio": ("7a422d4d", dict(
        paleta={**FONDO, "#67818E": "#67818E", "#A4B6BF": "#A4B6BF", "#D8E1E4": "#D8E1E4",
                "#376795": "#376795", "#455C69": "#455C69", "#2A3A49": "#2A3A49",
                "#234A72": "#234A72", "#142033": MARINO, "#F0852C": NARANJA, "#678FB1": "#678FB1"},
        lineas=("#142033",), minimo=12.0, tolerancia=0.7,
        borrar=[(832, 180, 872, 199),
                (921, 284, 962, 302), (900, 357, 968, 378), (893, 376, 996, 404),
                (912, 456, 976, 480), (978, 466, 1008, 486)],
        pintar=[rect(0, 0, 1152, 62, F), rect(408, 90, 640, 164, F),
                ([(372, 206), (376, 188), (408, 158), (436, 158), (436, 166), (392, 206)], F),
                ovalo(945, 173, 53, 63, "#455C69"), ovalo(1074, 169, 59, 72, "#455C69"),
                ovalo(820, 272, 46, 62, "#455C69"),
                ([(981, 304), (1109, 317), (1107, 391), (979, 377)], "#2A3A49"),
                ([(1035, 402), (1109, 414), (1107, 493), (1029, 479)], "#2A3A49")])),
    "04-cap02-cambio-frecuencia": ("448a4c82", dict(
        paleta={**FONDO, "#DFE7ED": "#DFE7ED", "#38618E": "#38618E", "#B8CAD7": "#B8CAD7",
                "#1D3150": MARINO},
        lineas=("#1D3150",),
        borrar=[(90, 143, 478, 217), (660, 165, 1055, 200)],
        pintar=[rect(0, 0, 1152, 122, F), rect(0, 519, 1152, 864, F)])),
    "04-cap02-frecuencia-correcta": ("7c07dedc", dict(
        paleta={**FONDO, "#FFFFFF": BLANCO, "#A6B8C5": "#A6B8C5", "#6F889D": "#6F889D",
                "#3F5971": "#3F5971", "#CDD6DC": "#CDD6DC", "#18283A": MARINO, "#E8602B": NARANJA},
        lineas=("#18283A",),
        borrar=[(276, 84, 480, 194)],
        pintar=[rect(276, 84, 480, 196, F), rect(850, 138, 1100, 251, F),
                rect(535, 216, 802, 354, F), rect(112, 306, 160, 320, F),
                # La pista: el script le pone el contorno y las marcas.
                ([(508, 388), (569, 371), (1038, 416), (988, 448)], "#CDD6DC"),
                ([(964, 249), (992, 249), (966, 302)], F),
                ([(322, 194), (358, 190), (327, 222)], F),
                ([(540, 617), (637, 629), (635, 686), (538, 670)], F),
                ([(541, 688), (571, 691), (570, 703), (540, 699)], "#A6B8C5"),
                ([(600, 695), (629, 698), (628, 710), (599, 707)], "#A6B8C5"),
                # La franja de abajo la dibuja el script; sólo se aprovechan sus iconos.
                rect(0, 756, 1152, 772, F), rect(0, 772, 54, 824, F), rect(103, 772, 428, 824, F),
                rect(481, 772, 766, 824, F), rect(829, 772, 1152, 824, F),
                rect(0, 824, 1152, 864, F)])),
    "04-cap03-luz-tx": ("eb720710", dict(
        paleta={**FONDO, "#B6C5CD": "#B6C5CD", "#5D7387": "#5D7387", "#8EA0AE": "#8EA0AE",
                "#495F71": "#495F71", "#537B9E": "#537B9E", "#1A2A3C": "#1A2A3C",
                "#D1C1A7": "#D1C1A7", "#DAE3E8": "#DAE3E8", "#6C7D8D": "#6C7D8D",
                "#0E1A2A": MARINO, "#E8602B": NARANJA},
        lineas=("#0E1A2A",), minimo=14.0, tolerancia=0.7,
        pintar=[rect(772, 0, 1344, 756, F), rect(746, 225, 771, 258, "#B6C5CD"),
                disco(485, 105, 56, "#495F71"), disco(664, 108, 60, "#495F71"),
                rect(447, 208, 550, 270, "#1A2A3C"), rect(561, 221, 690, 253, "#1A2A3C"),
                ([(410, 314), (441, 314), (441, 332), (410, 334)], "#495F71")])),
    "04-cap03-radio": ("eb720710", dict(
        paleta={**FONDO, "#6C7D8D": "#6C7D8D", "#B6C5CD": "#B6C5CD", "#495F71": "#495F71",
                "#1A2A3C": "#1A2A3C", "#0E1A2A": MARINO, "#E8602B": NARANJA},
        lineas=("#0E1A2A",),
        pintar=[rect(0, 0, 806, 756, F), rect(0, 0, 1344, 184, F), rect(0, 346, 1344, 756, F),
                rect(1304, 0, 1344, 756, F),
                rect(834, 208, 1003, 320, "#1A2A3C"), rect(1018, 238, 1216, 286, "#1A2A3C")])),
    "04-cap04-atis-escucha": ("7b75ce8f", dict(
        paleta={**FONDO, "#A8B8C5": "#A8B8C5", "#4C657F": "#4C657F", "#1C3657": MARINO,
                "#6F8499": "#6F8499", "#3B8872": "#6F8499"},
        lineas=("#1C3657",),
        borrar=[(186, 172, 406, 204), (374, 725, 533, 754), (724, 145, 1118, 286),
                (900, 350, 1127, 381), (915, 707, 1125, 737), (348, 476, 456, 502)],
        pintar=[([(222, 570), (408, 588), (398, 676), (300, 668), (282, 664), (205, 668)], F),
                disco(48, 138, 26, "#1C3657"), disco(640, 139, 26, "#1C3657"),
                # El tablero de la segunda viñeta acababa en un corte recto junto a la cara.
                rect(743, 424, 786, 487, F),
                ([(798, 428), (775, 441), (757, 455), (745, 472), (731, 477), (721, 491), (715, 504),
                  (702, 511), (681, 509), (687, 543), (780, 543), (786, 530), (786, 455), (797, 445)], "#A8B8C5")])),
    "04-cap04-qnh-qfe": ("87537a30", dict(
        paleta={**FONDO, "#DDE5EB": "#DDE5EB", "#70889C": "#70889C", "#305F83": "#305F83",
                "#628AAA": "#628AAA", "#BCCCD8": "#BCCCD8", "#1D3150": MARINO},
        lineas=("#1D3150",),
        pintar=[rect(0, 0, 286, 600, F), rect(1036, 0, 1344, 420, F), rect(1080, 420, 1344, 534, F),
                rect(0, 560, 340, 665, F), rect(340, 530, 779, 545, F), rect(360, 536, 530, 664, F),
                rect(488, 530, 776, 700, F),
                disco(449, 208, 149, "#DDE5EB", 352), disco(873, 208, 149, "#DDE5EB", 352),
                rect(358, 360, 528, 390, "#DDE5EB"), rect(783, 360, 953, 390, "#DDE5EB")])),
    "04-cap05-senales-luces": ("b21a6e52", dict(
        paleta={**FONDO, "#5B7688": "#5B7688", "#7890A1": "#7890A1", "#87A1B0": "#87A1B0",
                "#305A84": "#305A84", "#1BA465": "#1BA465", "#49A484": "#49A484",
                "#7FA59B": "#7FA59B", "#90B2B2": "#90B2B2", "#ACC4D2": "#ACC4D2",
                "#CADDE8": "#CADDE8", "#ECEFEC": "#ECEFEC", "#84C5AB": "#84C5AB", "#324C66": "#324C66", "#E1EAEC": "#E1EAEC",
                "#C5D3D8": "#C5D3D8", "#92B2C6": "#92B2C6", "#1F3249": "#1F3249",
                "#C1B7A3": "#C1B7A3", "#12203A": MARINO, "#E8602B": NARANJA},
        lineas=("#12203A", "#CADDE8", "#ECEFEC"), minimo=30.0, tolerancia=1.0,
        pintar=[disco(290, 495, 29, "#1F3249"), disco(209, 563, 33, "#1F3249"),
                disco(372, 545, 32, "#1F3249")])),
    "04-cap06-interceptacion-serie1": ("da06146f", dict(
        paleta={**FONDO, "#627B8B": "#627B8B", "#89A2B0": "#89A2B0", "#4A6779": "#4A6779",
                "#CFD5DC": "#CFD5DC", "#1F3960": MARINO, "#E25F20": NARANJA},
        lineas=("#1F3960", "#E25F20"),
        pintar=[rect(0, 0, 1152, 480, F), rect(0, 0, 312, 864, F), rect(838, 0, 1152, 864, F),
                rect(806, 480, 1152, 600, F), rect(660, 480, 760, 584, F), rect(0, 762, 1152, 864, F),
                rect(826, 584, 1152, 642, F),
                rect(312, 480, 347, 540, F)])),
    "04-cap07-bloqueo-montana": ("227cbc4a", dict(
        paleta={**FONDO, "#E1E7EB": "#E1E7EB", "#7C91A8": "#7C91A8", "#B3C4CF": "#B3C4CF",
                "#1D2C42": MARINO},
        lineas=("#1D2C42",),
        pintar=[rect(0, 0, 1493, 160, F), rect(0, 160, 615, 396, F), rect(866, 160, 1493, 400, F),
                rect(0, 395, 82, 470, F),
                rect(600, 205, 645, 226, F), rect(205, 380, 270, 418, F), rect(400, 396, 480, 430, F), rect(780, 214, 1493, 330, F),
                rect(238, 420, 577, 451, F), rect(1310, 340, 1420, 432, F),
                rect(1080, 400, 1262, 440, F),
                ([(575, 420), (632, 415), (627, 423), (577, 456)], F),
                ([(577, 456), (627, 423), (650, 470), (590, 480)], "#E1E7EB"),
                rect(255, 500, 330, 532, F), rect(1095, 500, 1195, 532, F),
                rect(700, 445, 790, 480, "#E1E7EB"), rect(150, 562, 1340, 640, "#E1E7EB")])),
}


if __name__ == "__main__":
    calca_modelos(MODELOS, __doc__, sys.argv[1:])
