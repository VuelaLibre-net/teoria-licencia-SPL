#!/usr/bin/env python3
"""Calca los modelos en ráster de las figuras del libro 08.

Los modelos, láminas de color plano con los rótulos en español, no se versionan:
lo que queda en el repositorio es su calco sin rótulos, `arte/08-*.svg`, que
`08_conocimiento_aeronave.py` pone de fondo y completa con textos, flechas y
relojes. Sólo hace falta repetirlo si cambia un modelo.

No se calcan el diagrama V-n, que comparte con el libro 05; la secuencia de salto,
que comparte con el libro 06; ni el anemómetro digital, que se dibuja por código.
De los documentos y del ciclo de mantenimiento sólo se calcan los iconos.

Uso:
    python3 tools/figuras/modelos_08.py CARPETA_DE_MODELOS [nombre ...]
"""

import sys
from math import cos, radians, sin
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from estilo import CREMA, MARINO, NARANJA, VERDE_AZULADO
from vectoriza import calca_modelos, disco, rect

F = "#FAF5EC"
B = "#FFFFFF"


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


def fuera_del_disco(cx, cy, r, zona, color=F):
    """Tapa `zona` menos el círculo: un polígono con el hueco unido al borde."""
    x0, y0, x1, y1 = zona
    aro = [(cx + r * cos(radians(a)), cy + r * sin(radians(a))) for a in range(0, 361, 3)]
    return ([(x1, cy), (x1, y1), (x0, y1), (x0, y0), (x1, y0), (x1, cy), *aro[::-1]], color)


TECLAS = ([(x, 614) for x in (206, 235, 264, 293, 322, 351, 380, 409, 438, 468)]
          + [(x, 653) for x in (206, 235, 264, 293, 322, 351, 380, 409, 438, 468)]
          + [(x, 691) for x in (214, 248, 281, 314, 347, 379, 412)])

ELECTRICO = dict(
    paleta={F: CREMA, "#D5E7ED": "#D5E7ED", "#C4D3DB": "#C9DAE2", "#B0C5D1": "#B7CBD6", "#97ADBA": "#97ADBA", "#7E96A4": "#7E96A4",
            "#4D687C": "#4D687C", "#3F7094": "#3F7094", "#2C5C7E": "#2C5C7E", "#E6892B": "#E8862A",
            "#5DAF78": VERDE_AZULADO, "#6E777B": "#4D687C", "#1D354D": MARINO, "#152736": MARINO},
    lineas=(F, "#1D354D", "#152736", "#6E777B"), minimo=3.0,
    pintar=[rect(0, 0, 1024, 208, F), rect(0, 950, 1024, 1024, F), rect(144, 338, 284, 386, F),
            rect(366, 262, 466, 310, F), rect(592, 262, 690, 310, F), rect(828, 262, 926, 310, F),
            rect(284, 478, 342, 502, F), rect(366, 478, 428, 502, F), rect(530, 478, 640, 502, F),
            rect(790, 478, 870, 502, F), rect(138, 538, 256, 590, F), rect(104, 896, 212, 924, F),
            rect(300, 632, 482, 700, F), rect(752, 858, 952, 930, F), rect(338, 478, 372, 552, F),
            ([(482, 664), (520, 672), (556, 704), (560, 722), (556, 734), (538, 716), (520, 692), (482, 682)], F),
            ([(698, 830), (708, 828), (752, 872), (752, 888), (736, 880)], F),
            rect(94, 322, 124, 336, "#4D687C"), rect(92, 390, 126, 406, "#4D687C"),
            rect(507, 362, 636, 456, "#D5E7ED"), rect(84, 788, 226, 852, "#3F7094"),
            rect(740, 388, 898, 410, "#2C5C7E"),
            ([(853, 652), (914, 636), (917, 660), (857, 678)], "#B0C5D1"),
            disco(355, 407, 53, "#4D687C")])
# El esquema y el planeador van por separado: el script los recoloca.
ESQUEMA, VELERO = ({**ELECTRICO, "pintar": ELECTRICO["pintar"] + tapas} for tapas in (
    [rect(300, 526, 1024, 1024, F), rect(444, 500, 498, 560, F)], [rect(0, 0, 1024, 526, F), rect(0, 500, 306, 1024, F),
     rect(490, 520, 540, 542, F), rect(725, 520, 782, 542, F)]))

# nombre: (comienzo del archivo del modelo, opciones de `vectoriza`)
MODELOS = {
    "08-cap01-estructura-ala": ("ChatGPT Image Dec 25, 2026, 10_17", dict(
        paleta={"#FEFAF2": CREMA, "#99C3E7": "#9DC3E0", "#BCF8E9": "#C5E9E0", "#3EBF9A": "#3FA68E",
                "#97AAC7": "#97AAC7", "#051D4E": MARINO},
        lineas=("#FEFAF2", "#051D4E"), minimo=4.0,
        pintar=[rect(55, 228, 299, 280, "#FEFAF2"), rect(440, 816, 818, 862, "#FEFAF2"),
                rect(120, 902, 492, 952, "#FEFAF2"), rect(1062, 724, 1428, 772, "#FEFAF2")])),
    "08-cap01-cabina": ("7a5a02f6", dict(
        paleta={"#FAF7ED": CREMA, "#132C5B": MARINO, "#1F59A3": "#1F59A3", "#207854": "#207854",
                "#A6231B": "#B3261E", "#E9BD4F": "#E9B93F", "#1D1A15": MARINO},
        lineas=("#FAF7ED", "#132C5B", "#1D1A15", "#A6231B", "#E9BD4F"), minimo=3.0,
        pintar=[rect(*z, "#FAF7ED") for z in (
            (0, 0, 352, 758), (280, 812, 1100, 852), (550, 114, 572, 140), (609, 117, 637, 139),
            (511, 157, 531, 181), (597, 158, 622, 181), (450, 181, 468, 206), (657, 202, 682, 226),
            (437, 236, 456, 259), (547, 289, 573, 311), (547, 346, 573, 369), (629, 317, 642, 341),
            (679, 331, 705, 354), (411, 356, 429, 380), (524, 365, 541, 391), (410, 450, 426, 473),
            (859, 264, 877, 287), (741, 429, 768, 452), (751, 521, 778, 546))]
        + [rect(552, 503, 579, 529, "#132C5B")])),
    "08-cap01-gancho": ("1e3c8d02", dict(
        paleta={F: CREMA, "#DCE4E9": "#D8E2E8", "#ADC4D3": "#ADC4D3", "#8996A1": "#8996A1",
                "#4C6E88": "#4C6E88", "#34506E": "#34506E", "#1D334F": MARINO, "#DD5828": NARANJA,
                "#F1B233": "#F1B233"},
        lineas=(F, "#1D334F", "#DD5828"), minimo=5.0)),
    "08-cap03-tren": ("e76103c5", dict(
        paleta={"#F9F5EB": CREMA, "#BBCDD5": "#BBCDD5", "#DFE8EB": "#DFE8EB", "#8B97A1": "#8B97A1",
                "#E77A43": "#E8793F", "#283643": MARINO, "#46627C": "#46627C", "#C0452A": "#C0452A",
                "#C0633C": "#D4642B"},
        lineas=("#F9F5EB", "#283643", "#C0633C", "#C0452A"), minimo=3.0,
        pintar=[rect(*z, "#F9F5EB") for z in (
            (0, 1054, 864, 1152), (102, 45, 277, 78), (52, 141, 179, 191), (655, 144, 818, 176),
            (652, 393, 720, 426), (629, 460, 803, 494), (37, 558, 175, 591), (63, 718, 221, 751),
            (528, 688, 651, 721), (202, 899, 328, 955), (640, 827, 779, 883))])),
    "08-cap05-aerofreno": ("6ce7c555", dict(
        paleta={"#FCFAF6": CREMA, "#6F93A7": "#7FA0B2", "#8FAABA": "#9BB4C2", "#4E708A": "#557991",
                "#BDCED6": "#BDCED6", "#DB5621": NARANJA, "#B84520": "#B84520", "#362735": MARINO, "#1C3556": MARINO},
        lineas=("#1C3556", "#362735"), minimo=5.0)),
    "08-cap05-flaps": ("9a53814b", dict(
        paleta={F: CREMA, "#C9DAE6": "#C6D7E3", "#EFF3F6": "#EFF4F6", "#DEE9F3": "#DEE9F3",
                "#147D5A": VERDE_AZULADO, "#D05C2C": NARANJA, "#1B2A42": MARINO},
        lineas=(F, "#1B2A42", "#147D5A", "#D05C2C"), minimo=3.0,
        borrar=[(292, 10, 508, 46), (262, 80, 458, 144), (348, 300, 440, 331), (50, 364, 166, 406),
                (1178, 364, 1294, 406), (296, 605, 470, 638), (884, 605, 1056, 638)])),
    "08-cap05-compensador": ("3a2765a5", dict(
        paleta={"#FCFAF6": CREMA, "#A8B9C9": "#A8B9C9", "#C4D4E0": "#C4D4E0", "#D52F2E": "#C8102E",
                "#EB9B01": "#F1B60F", "#4D708D": "#4D708D", "#1C2B4C": MARINO},
        lineas=("#FCFAF6", "#1C2B4C", "#C4D4E0"), minimo=4.0,
        # El emblema lleva un texto ilegible: se quita. La bandera la dibuja el script.
        pintar=[([(640, 444), (757, 509), (757, 526), (640, 526)], "#FCFAF6"),
                ([(700, 652), (866, 583), (890, 696), (722, 766)], "#FCFAF6")])),
    "08-cap06-variometro": ("074990c9", dict(
        paleta={F: CREMA, "#AEC4CF": "#AEC4CF", "#DEE7EB": F, "#7091A3": "#7091A3", "#517489": "#517489",
                "#389681": "#389681", "#5FB898": "#6DBB9F", "#ECB16A": "#ECB16A", "#AA7F4A": "#AA7F4A",
                "#1A385C": MARINO, "#1F3243": MARINO},
        lineas=(F, "#1F3243", "#1A385C"), minimo=3.0,
        pintar=[rect(128, 25, 388, 84, F), rect(28, 103, 187, 160, F), rect(271, 103, 668, 160, F),
                rect(888, 158, 1210, 291, F), rect(67, 384, 250, 437, F),
                ([(234, 82), (252, 82), (243, 158), (236, 173), (226, 172), (228, 150)], F),
                rect(85, 158, 106, 196, F), rect(280, 158, 300, 173, F), rect(280, 178, 300, 194, F),
                ([(279, 172), (301, 172), (301, 177), (279, 177)], "#1F3243"),
                rect(168, 330, 184, 386, F),
                # Rótulos en perspectiva del tablero y del variómetro.
                ([(246, 290), (274, 281), (274, 299), (246, 309)], "#AEC4CF"),
                ([(281, 276), (308, 266), (308, 284), (281, 293)], "#AEC4CF"),
                ([(355, 204), (396, 194), (400, 228), (356, 252)], F),
                rect(326, 397, 573, 657, F)])),
    "08-cap06-flarm": ("cc4e4954", dict(
        paleta={F: CREMA, "#E6EFF0": "#E2EDF1", "#C6D9E0": "#C6D9E0", "#A9C2CB": "#A9C2CB",
                "#DDE3CF": "#DDE3CF", "#A1B8AB": "#A4BBAE", "#7D9498": "#86A09F", "#576E7F": "#5B7283",
                "#8FA0AE": "#8FA0AE", "#364F63": "#3A5368", "#1C395B": MARINO, "#152D42": MARINO,
                "#BB4036": "#C5281C", "#4395BC": "#4395BC", "#AB7C41": "#C98A3C", "#F2C4AB": "#F2C4AB",
                "#28A072": VERDE_AZULADO},
        lineas=("#152D42", "#1C395B", "#BB4036"), minimo=18.0, tolerancia=0.6, mediana=3,
        pintar=[rect(630, 74, 1140, 392, F), rect(601, 355, 640, 420, F),
                rect(303, 371, 355, 409, "#E6EFF0"), rect(312, 335, 354, 370, "#364F63"),
                rect(326, 314, 344, 326, "#576E7F"),
                ([(146, 563), (201, 600), (199, 607), (144, 572)], "#576E7F"),
                ([(299, 618), (331, 631), (330, 638), (299, 625)], "#576E7F"),
                ([(531, 626), (561, 630), (558, 671), (530, 666)], "#A7544E"),
                # El velero de cada paisaje se calca aparte, sin alisar.
                rect(92, 288, 142, 310, "#C6D9E0"), rect(826, 572, 922, 606, "#A9C2CB"),
                # Relojes: los dibuja el script encima.
                disco(268, 470, 38, "#364F63"), disco(380, 498, 52, "#364F63"), disco(264, 568, 41, "#364F63"),
                disco(371, 598, 42, "#364F63"), disco(483, 620, 41, "#364F63"), disco(310, 664, 29, "#364F63"),
                # La radio.
                ([(262, 694), (349, 719), (344, 782), (254, 782)], "#364F63")])),
    "08-cap06-veleros": ("cc4e4954", dict(
        paleta={"#C6D9E0": CREMA, B: B, "#1C395B": MARINO}, lineas=(B, "#1C395B"), minimo=2.0,
        pintar=salvo(1150, 864, (92, 288, 142, 310), (826, 572, 922, 606), color="#C6D9E0"))),
    "08-cap07-conectores": ("0631feaa", dict(
        paleta={"#F9F4EA": CREMA, "#AABECD": "#AABECD", "#67869E": "#67869E", "#4A687E": "#4A687E",
                "#E1B173": "#E1B173", "#C27F39": "#C98540", "#A26731": "#A26731", "#1E3859": MARINO},
        lineas=("#F9F4EA", "#1E3859"), minimo=3.0,
        pintar=[rect(100, 165, 330, 226, "#F9F4EA"), rect(110, 495, 366, 580, "#F9F4EA"),
                rect(552, 655, 980, 712, "#F9F4EA"), rect(925, 100, 1130, 160, "#F9F4EA"),
                ([(549, 598), (560, 594), (655, 700), (640, 712)], "#F9F4EA"),
                ([(322, 212), (330, 208), (408, 262), (402, 268)], "#F9F4EA")])),
    "08-cap08-iconos": ("5d14b144", dict(
        paleta={"#F9F8F3": CREMA, "#456881": "#456881", "#DDE6E8": "#DDE6E8", "#95A2AD": "#7C93A5",
                "#1E3F5C": MARINO, "#1F3243": MARINO},
        lineas=("#F9F8F3", "#1F3243", "#1E3F5C"), minimo=3.0,
        pintar=salvo(1248, 831, (184, 232, 298, 370), (172, 434, 290, 538), (182, 594, 284, 724),
                     (712, 212, 794, 304), (508, 560, 582, 640), (514, 660, 582, 742), color="#F9F8F3"))),
    "08-cap09-iconos": ("8445c63c", dict(
        paleta={F: CREMA, "#1B9473": VERDE_AZULADO, "#DC801D": "#E8862A", "#4C6F86": "#4C6F86",
                "#DEE7EB": "#DEE7EB", "#1C2D42": MARINO},
        lineas=(F, "#1C2D42"), minimo=3.0,
        pintar=salvo(1024, 1024, (110, 230, 308, 350), (706, 236, 892, 344), (450, 752, 586, 858),
                     (466, 410, 552, 492))
        + [fuera_del_disco(x, y, 118, (x - 130, y - 130, x + 130, y + 130)) for x, y in ((215, 341), (800, 341), (509, 861))])),
    "08-cap10-motor": ("fe56f35b", dict(
        paleta={"#FCF7EC": CREMA, "#C2CECF": "#C4D2D6", "#9DB1AB": "#A3B8AF", "#ECD5A5": "#ECD8AE",
                "#7E9AAC": "#7E9AAC", "#637F8B": "#64808D", "#506F7F": "#4F6E80", "#D9592B": NARANJA,
                "#A5A6A2": "#AEB9C0", "#293740": MARINO, "#1C3556": MARINO},
        lineas=("#FCF7EC", "#293740", "#1C3556", "#A5A6A2"), minimo=6.0, tolerancia=0.45)),
    "08-cap11-lastre": ("f83e7561", dict(
        paleta={"#F9F4EB": CREMA, "#E7912F": "#EDA04D", "#CE741C": "#D9812C", "#F2AC4D": "#F4B566",
                "#27486A": "#27486A", "#627E95": "#627E95", "#93ACBC": "#93ACBC", "#1C3556": MARINO,
                "#353334": MARINO},
        lineas=("#F9F4EB", "#353334", "#1C3556"), minimo=6.0,
        pintar=[rect(230, 528, 593, 582, "#E7912F"), rect(1035, 528, 1398, 582, "#E7912F")])),
    "08-cap12-esquema": ("daace033", ESQUEMA),
    "08-cap12-velero": ("daace033", VELERO),
    "08-cap14-mensajero": ("a529da3a", dict(
        paleta={"#F9F4EA": CREMA, "#DDE8E9": "#DDE8E9", "#C2D5D4": "#C2D5D4", "#8598AD": "#8FA5B8",
                "#ADC2CE": "#ADC2CE", "#4B5C67": "#52687A", "#41657D": "#456B85", "#1C344C": MARINO,
                "#E6861E": "#E8862A", "#C66920": "#CC6C22", "#E25A08": NARANJA, "#2F9E68": VERDE_AZULADO},
        lineas=("#F9F4EA", "#1C344C"), minimo=4.0,
        borrar=[(292, 299, 388, 330), (292, 338, 408, 366), (292, 373, 360, 400), (292, 407, 368, 434),
                (406, 549, 473, 575), *((x - 9, y - 13, x + 9, y + 13) for x, y in TECLAS), (220, 718, 260, 743),
                (634, 56, 690, 80), (690, 96, 868, 154), (640, 207, 722, 232), (755, 207, 858, 232),
                (895, 207, 960, 232), (666, 261, 760, 290), (645, 306, 796, 331), (904, 315, 968, 338),
                (699, 350, 966, 379), (639, 402, 794, 423), (666, 451, 786, 477), (661, 637, 814, 659),
                (661, 656, 842, 677), (782, 706, 880, 744), (694, 745, 908, 768)],
        pintar=[rect(898, 596, 972, 628, "#C2D5D4")])),
    "08-cap14-oxigeno": ("86dd4daf", dict(
        paleta={F: CREMA, "#0E966B": "#12916E", "#0E7E62": "#0F7A60", "#59B594": "#67B79C", "#384D69": "#384D69",
                "#7C9BAE": "#7F9DB0", "#5C7C93": "#5C7C93", "#9FB2C1": "#A3B6C4", "#D1DFE9": "#D1DFE9",
                "#ED8729": "#E8862A", "#E24E25": NARANJA, "#2B85B8": "#2B85B8", "#1E344E": MARINO},
        lineas=(F, "#1E344E", "#D1DFE9"), minimo=3.0,
        pintar=[rect(36, 78, 208, 139, F),
                rect(14, 284, 148, 342, F), rect(454, 226, 618, 284, F), rect(906, 284, 1004, 342, F),
                rect(88, 906, 178, 940, F), rect(486, 660, 552, 694, "#384D69"),
                rect(203, 404, 326, 546, F)])),
    "08-cap14-supervivencia": ("ChatGPT Image Dec 25, 2026, 10_18", dict(
        paleta={"#FDF9F1": CREMA, "#FE860E": "#EF7F1A", "#FD6A0C": "#00804A", "#C3D6EB": "#C3D6EB",
                "#97BBDF": "#97BBDF", "#048892": VERDE_AZULADO, "#023E7A": "#1D4673", "#03204E": MARINO},
        lineas=("#FDF9F1", "#03204E"), minimo=4.0,
        pintar=[rect(*z, "#FDF9F1") for z in (
            (0, 0, 1254, 228), (84, 326, 282, 374), (1004, 332, 1162, 428), (50, 736, 208, 786), (50, 786, 203, 826),
            (1066, 740, 1226, 826), (534, 876, 672, 944), (240, 1166, 380, 1210), (460, 1168, 728, 1212),
            (792, 1168, 1080, 1212), (292, 572, 350, 602))]
        + [rect(845, 990, 910, 1006, "#FDF9F1")])),
}


if __name__ == "__main__":
    calca_modelos(MODELOS, __doc__, sys.argv[1:])
