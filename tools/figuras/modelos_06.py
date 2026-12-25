#!/usr/bin/env python3
"""Calca los modelos en ráster de las figuras del libro 06.

Los modelos, láminas de color plano con los rótulos en español, no se versionan:
lo que queda en el repositorio es su calco sin rótulos, `arte/06-*.svg`, que
`06_procedimientos.py` pone de fondo y completa con textos, trayectorias, flechas
y cotas. Sólo hace falta repetirlo si cambia un modelo.

No se calcan las franjas de altura de la rotura de cable, que se dibujan por
código. De la onda, el circuito, los aerofrenos, el torno y el viento cruzado sólo
se calcan las siluetas: las líneas salen del script.

Uso:
    python3 tools/figuras/modelos_06.py CARPETA_DE_MODELOS [nombre ...]
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from estilo import CREMA, MARINO, NARANJA, VERDE_AZULADO
from vectoriza import calca_modelos, disco, rect

F = "#F9F6EC"
FONDO = {F: CREMA}
ESTELA = "#ABCBDF"


def salvo(ancho, alto, *zonas, color=F):
    """Rectángulos que tapan todo el modelo menos `zonas` (x0, y0, x1, y1)."""
    cortes = sorted({0, alto, *(y for z in zonas for y in (z[1], z[3]))})
    formas = []
    for y0, y1 in zip(cortes, cortes[1:]):
        x = 0
        for zx0, zx1 in sorted((z[0], z[2]) for z in zonas if z[1] <= y0 and z[3] >= y1):
            if zx0 > x:
                formas.append(rect(x, y0, zx0 - 1, y1, color))
            x = max(x, zx1 + 1)
        formas.append(rect(x, y0, ancho, y1, color))
    return formas


# nombre: (comienzo del archivo del modelo, opciones de `vectoriza`)
MODELOS = {
    "06-cap01-prevuelo": ("3a80c110", dict(
        paleta={**FONDO, "#DAE5EB": "#DAE5EB", "#B0CFDA": "#B0CFDA", "#8CB3C4": "#8CB3C4",
                "#DF6F2A": NARANJA, "#3A5068": MARINO, "#1B385B": MARINO},
        lineas=(F, "#1B385B", "#3A5068"), pintar=[rect(0, 0, 864, 70, F)])),
    "06-cap02-torno": ("614042a3", dict(
        paleta={**FONDO, "#249267": VERDE_AZULADO, "#E37436": NARANJA, "#4481A7": "#4481A7",
                "#1B3758": MARINO},
        lineas=(F, "#1B3758", "#E37436"), minimo=3.0,
        pintar=[*salvo(1344, 756, (1226, 152, 1272, 203), (1250, 606, 1336, 717)),
                # El cable que llega al torno.
                ([(1240, 600), (1262, 600), (1262, 682), (1251, 690), (1251, 712), (1240, 712)], F)])),
    "06-cap02-aerotow-posicion": ("6a6bd7eb", dict(
        paleta={**FONDO, ESTELA: ESTELA, "#DC712D": NARANJA, "#2A649A": "#2A649A", "#12314C": MARINO},
        lineas=(F, "#12314C", "#DC712D"), minimo=4.0,
        pintar=[rect(598, 14, 1010, 78, F), rect(610, 668, 992, 732, F),
                rect(396, 194, 494, 236, ESTELA), rect(396, 510, 494, 552, ESTELA)])),
    "06-cap02-boxing-wake": ("fa670033", dict(
        paleta={**FONDO, "#3E7FA3": "#3E7FA3", "#CDDFE9": "#CDDFE9", "#9BBAD1": "#9BBAD1",
                "#C9743F": CREMA, "#1F3A58": MARINO},
        lineas=(F, "#1F3A58", "#CDDFE9", "#C9743F"), minimo=4.0,
        pintar=[rect(0, 0, 1651, 74, F), rect(0, 512, 1651, 608, F), rect(585, 402, 1118, 608, F)])),
    # El planeador visto desde atrás, suelto, para la posición B.
    "06-cap02-velero-detras": ("fa670033", dict(
        paleta={**FONDO, "#CDDFE9": "#CDDFE9", "#C9743F": CREMA, "#1F3A58": MARINO},
        lineas=(F, "#1F3A58", "#CDDFE9", "#C9743F"), minimo=4.0,
        pintar=salvo(1651, 608, (596, 90, 1100, 152)))),
    "06-cap03-centrado-termica": ("0acb2573", dict(
        paleta={**FONDO, "#81C18F": "#81C18F", "#387FA6": "#387FA6", "#65AACE": "#65AACE",
                "#1A365C": MARINO, "#45AD85": "#81C18F", "#1A7A50": "#81C18F",
                "#EE953F": CREMA, "#C8662A": CREMA},
        lineas=("#1A365C", "#1A7A50", "#C8662A"), minimo=60.0, tolerancia=0.5,
        pintar=[rect(20, 0, 264, 196, F), rect(112, 190, 186, 268, F), rect(757, 150, 795, 188, "#65AACE"),
                ([(795, 146), (840, 146), (840, 190), (757, 190), (762, 176), (788, 168)], "#387FA6"),
                # La térmica y las llamadas las dibuja el script, encima de esto.
                ([(205, 300), (300, 262), (430, 205), (580, 217), (665, 315), (745, 390), (782, 560),
                  (766, 800), (690, 860), (600, 960), (430, 1035), (290, 940), (110, 900), (66, 800), (8, 640),
                  (30, 500), (110, 420), (200, 405)], "#81C18F"),
                disco(245, 797, 180, "#81C18F"), rect(530, 742, 590, 800, "#81C18F"),
                rect(518, 793, 862, 849, "#81C18F"), rect(218, 955, 246, 1034, "#81C18F"),
                rect(149, 1028, 869, 1084, "#81C18F")])),
    "06-cap03-onda-esquema": ("cd3170c8", dict(
        paleta={**FONDO, "#FFFFFF": "#FFFFFF", "#D7A242": CREMA, "#D56C33": CREMA,
                "#CFE0E2": "#CFE0E2", "#666958": "#666958", "#9B967F": "#9B967F",
                "#7E98AC": "#7E98AC", "#2D3E4E": "#2D3E4E"},
        lineas=("#7E98AC", "#D7A242", "#D56C33", "#2D3E4E"), minimo=10.0,
        pintar=[*salvo(1280, 767, (748, 70, 1086, 112), (698, 278, 774, 310), (704, 358, 774, 387),
                       (911, 278, 1000, 310), (918, 358, 1000, 387), (708, 468, 768, 501),
                       (920, 492, 980, 521), (1146, 514, 1194, 543), (380, 460, 786, 714)),
                rect(470, 488, 597, 512, "#FFFFFF"), rect(845, 62, 905, 84, F),
                ([(609, 460), (706, 460), (706, 504), (786, 504), (786, 655), (700, 655), (645, 590),
                  (636, 578), (622, 562), (609, 538)], F),
                rect(576, 653, 786, 704, "#666958")])),
    "06-cap04-circuito-estandar": ("0cb2d9b0", dict(
        paleta={**FONDO, "#CDDEE6": CREMA, "#1C3756": MARINO}, lineas=(F, "#1C3756"),
        pintar=[*salvo(1085, 960, (172, 34, 245, 172), (358, 570, 484, 670)), rect(172, 30, 191, 48, F),
                rect(208, 109, 245, 172, F), rect(172, 106, 181, 113, F), rect(358, 614, 381, 640, F)])),
    "06-cap04-aerofrenos-angulo": ("f5c8bf1c", dict(
        paleta={**FONDO, "#213859": MARINO}, lineas=(F, "#213859"), minimo=3.0,
        pintar=[*salvo(1344, 756, (583, 496, 813, 575)), rect(695, 541, 737, 550, F), rect(583, 496, 700, 525, F), rect(578, 520, 596, 535, F)])),
    "06-cap04-pio-cabeceo": ("21807e94", dict(
        paleta={**FONDO, "#D6E3EA": "#CDDDE6", "#D77335": NARANJA, "#1F375B": MARINO},
        lineas=(F, "#1F375B", "#D77335"), minimo=4.0,
        pintar=[rect(0, 0, 1564, 118, F), rect(110, 118, 215, 190, F), rect(318, 280, 490, 320, F),
                rect(540, 200, 770, 243, F), rect(785, 265, 1003, 306, F), rect(1024, 112, 1252, 152, F),
                rect(1310, 265, 1510, 305, F), rect(0, 476, 1564, 608, F)])),
    "06-cap05-7s-campo": ("f7ec200d", dict(
        paleta={**FONDO, "#F7CDA9": "#F7CDA9", "#E2712A": NARANJA, "#258862": VERDE_AZULADO,
                "#1C3A5F": MARINO},
        lineas=(F, "#1C3A5F", "#258862", "#E2712A"), minimo=4.0,
        pintar=[rect(0, 0, 1024, 112, F), rect(0, 388, 1024, 435, F), rect(0, 645, 1024, 694, F),
                rect(0, 932, 1024, 1024, F), rect(803, 440, 1024, 640, F), rect(718, 582, 751, 640, F),
                rect(767, 582, 803, 640, F), rect(718, 616, 803, 640, F)])),
    "06-cap06-escaneo-visual": ("77fc564a", dict(
        paleta={**FONDO, "#B8D3E4": "#B8D3E4", "#85B9C7": "#85B9C7", "#D86C2B": NARANJA,
                "#4A6A85": "#4A6A85", "#1C3451": MARINO},
        lineas=(F, "#1C3451", "#4A6A85"), minimo=8.0, tolerancia=0.6,
        pintar=[rect(0, 0, 1024, 52, F), rect(584, 108, 714, 142, F), rect(60, 164, 346, 197, "#D86C2B"),
                rect(66, 238, 338, 316, F), rect(474, 310, 556, 342, F), rect(722, 316, 810, 348, F),
                rect(888, 338, 1012, 420, F), rect(166, 540, 244, 568, F), rect(64, 632, 190, 716, F),
                ([(449, 393), (571, 371), (575, 399), (454, 421)], "#B8D3E4"),
                rect(627, 880, 815, 906, F), rect(648, 906, 815, 932, F),
                rect(645, 932, 818, 957, F), rect(674, 957, 815, 983, F)])),
    "06-cap06-viento-cruzado": ("a6441ba9", dict(
        paleta={**FONDO, "#D9E6EC": "#CDDDE6", "#1E3A58": MARINO}, lineas=(F, "#1E3A58"), minimo=4.0,
        pintar=[*salvo(1215, 832, (46, 407, 352, 520), (616, 664, 1140, 756)), rect(1030, 660, 1140, 692, F),
                rect(189, 400, 208, 407, F)])),
    "06-cap07-lastre-asimetrico": ("c0e0164d", dict(
        paleta={"#FEF9ED": CREMA, "#CBDDE3": "#CBDDE3", "#E37532": NARANJA, "#4282A8": "#4282A8",
                "#193B61": MARINO},
        lineas=("#FEF9ED", "#193B61"),
        pintar=[rect(0, 0, 1248, 160, "#FEF9ED"), rect(960, 160, 1030, 266, "#FEF9ED"),
                rect(200, 496, 290, 830, "#FEF9ED"), rect(0, 505, 1248, 831, "#FEF9ED"),
                rect(870, 365, 1120, 402, "#FEF9ED"),
                # Vista desde atrás: sin cabina, la deriva va por delante del fuselaje.
                ([(596 + 1, 351), (623, 344), (650, 356), (658, 385), (656, 412), (640, 431), (612, 431),
                  (596, 414), (590, 388)], "#FEF9ED"),
                rect(580, 262, 627, 338, "#FEF9ED")])),
    "06-cap08-paracaidas": ("036d5b8d", dict(
        paleta={**FONDO, "#DBCAB2": "#DBCAB2", "#548FB4": "#548FB4", "#CDDFE6": "#CDDFE6",
                "#DF7432": NARANJA, "#F9CDAE": "#F9CDAE", "#6E97B0": "#6E97B0", "#395575": "#395575",
                "#1C304D": MARINO},
        lineas=(F, "#1C304D", "#DF7432"), minimo=5.0, tolerancia=0.45,
        pintar=[rect(0, 0, 891, 120, F), rect(640, 278, 891, 842, F)])),
    "06-cap08-secuencia-salto": ("f508c7c0", dict(
        paleta={**FONDO, "#D0E2E8": "#D0E2E8", "#3F7DA3": "#3F7DA3", "#DD7431": NARANJA, "#1B375E": MARINO},
        lineas=(F, "#1B375E"),
        pintar=[*salvo(1248, 831, (100, 0, 345, 831)),
                *(rect(90, y - 6, 350, y + 7, F) for y in (166, 332, 498, 664))])),
}


if __name__ == "__main__":
    calca_modelos(MODELOS, __doc__, sys.argv[1:])
