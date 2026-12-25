#!/usr/bin/env python3
"""Calca los modelos en ráster de las figuras del libro 02.

Los modelos, láminas de color plano con los rótulos en español, no se versionan:
lo que queda en el repositorio es su calco sin rótulos, `arte/02-cap*.svg`, que
`02_factores_humanos.py` pone de fondo y completa con textos, cajas y escalas.
Sólo hace falta repetirlo si cambia un modelo.

Uso:
    python3 tools/figuras/modelos_02.py CARPETA_DE_MODELOS [nombre ...]
"""

import sys
from concurrent.futures import ProcessPoolExecutor
from math import cos, radians, sin
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from estilo import ACERO, CREMA, MARINO, NARANJA, VERDE_AZULADO
from vectoriza import vectoriza

ARTE = Path(__file__).resolve().parent / "arte"
FONDO = {"#F8F4EC": CREMA}
FONDO_GRIS = {"#F5F4EF": CREMA}
BLANCO = "#FFFFFF"


def rect(x0, y0, x1, y1, color):
    return ([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color)


def marco(x0, y0, x1, y1, color="#F5F3EF", dentro=11, fuera=3):
    """Las cuatro tiras que tapan el borde de una caja sin tocar lo que contiene."""
    a, b, c, d = x0 - fuera, y0 - fuera, x1 + fuera, y1 + fuera
    return [rect(a, b, c, y0 + dentro, color), rect(a, y1 - dentro, c, d, color),
            rect(a, b, x0 + dentro, d, color), rect(x1 - dentro, b, c, d, color)]


def disco(cx, cy, r, color, hasta=None):
    """Círculo; con `hasta`, sólo la parte que queda por encima de esa altura."""
    puntos = [(cx + r * cos(radians(a)), cy + r * sin(radians(a))) for a in range(0, 360, 3)]
    return ([(x, min(y, hasta or y)) for x, y in puntos], color)


# nombre: (comienzo del archivo del modelo, opciones de `vectoriza`)
MODELOS = {
    "02-cap01-modelo-shell": ("2cb846ca", dict(
        paleta={"#F5F3EF": CREMA, "#CED9E4": "#CFDCE6", "#CADBCE": "#CADBCE", "#B6C7D7": "#B7C9DB",
                "#F0E3D2": "#F3E2CF", "#19315E": MARINO, "#E07020": NARANJA},
        lineas=("#19315E", "#E07020"),
        borrar=[(340, 5, 810, 70), (565, 68, 588, 116), (150, 435, 228, 460), (925, 435, 1005, 460),
                (565, 780, 588, 845), (295, 235, 445, 262), (330, 262, 408, 284),
                (275, 588, 425, 632), (752, 583, 905, 628), (715, 656, 865, 702),
                (490, 138, 662, 288), (240, 375, 420, 532), (510, 370, 642, 512),
                (738, 375, 903, 510), (496, 612, 656, 745), (416, 508, 434, 528)])),
    "02-cap01-queso-suizo": ("371039b8", dict(
        paleta={**FONDO, "#F9DD9C": "#F9DD9C", "#F2C66E": "#F2C66E", "#E0A050": "#E0A050",
                "#E85C04": NARANJA, "#182F5B": MARINO, "#177A78": VERDE_AZULADO},
        lineas=("#F8F4EC", "#182F5B", "#177A78"),
        borrar=[(130, 110, 1010, 185), (180, 225, 980, 264), (30, 375, 126, 412),
                (10, 468, 130, 525), (1020, 378, 1140, 435), (140, 625, 1000, 690)])),
    "02-cap01-cadena-error": ("a348d34b", dict(
        paleta={**FONDO_GRIS, "#23568E": "#23568E", "#5C89B8": "#5C89B8",
                "#1D467A": "#1D467A", "#17305B": MARINO, "#DFE4E7": "#DFE4E7", "#C9D4DC": "#C9D4DC",
                "#A5B2C2": "#A5B2C2", "#6B8595": "#6B8595", "#1E7A72": VERDE_AZULADO,
                "#DE590C": NARANJA, "#F87D29": "#F87D29", "#8A3A08": "#8A3A08"},
        lineas=("#17305B", "#8A3A08", "#1E7A72", "#A5B2C2"),
        borrar=[(255, 25, 890, 95), (995, 303, 1100, 332),
                (45, 275, 201, 345), (300, 270, 410, 355), (505, 275, 625, 345), (722, 275, 850, 347),
                (720, 320, 850, 347)],
        pintar=[rect(0, 389, 890, 864, "#F5F4EF"), rect(890, 400, 947, 864, "#F5F4EF"),
                rect(947, 400, 1152, 516, "#F5F4EF"), rect(947, 590, 1152, 864, "#F5F4EF"),
                rect(1125, 510, 1152, 600, "#F5F4EF")])),
    "02-cap01-piramide-maslow": ("9d2821b0", dict(
        paleta={**FONDO, "#B7DABD": "#B7DABD", "#CAE4CE": "#CAE4CE", "#AAC6DC": "#AAC6DC",
                "#C8DBE9": "#C8DBE9", "#17335F": MARINO, "#E95F03": NARANJA, "#F7A325": "#F7A325"},
        lineas=("#17335F", "#E95F03"),
        borrar=[(100, 30, 1050, 82), (40, 135, 392, 235), (388, 148, 638, 171), (40, 278, 352, 398),
                (348, 294, 549, 317), (40, 420, 410, 524), (406, 436, 465, 459), (40, 550, 302, 675),
                (298, 570, 386, 592), (30, 700, 262, 818)],
        pintar=[([(255, 700), (324, 700), (302, 744), (281, 790), (255, 790)], "#F8F4EC"),
                ([(312, 735), (338, 735), (338, 770), (292, 770)], "#CAE4CE"),
                ([(640, 180), (733, 181), (740, 200), (730, 226), (620, 230), (620, 212)], "#E95F03")])),
    "02-cap02-imsafe": ("bc52beea", dict(
        paleta={"#F9F5ED": CREMA, "#FEFFFE": BLANCO, "#173460": MARINO, "#D0DADC": "#D0DADC",
                "#2D5D80": "#2D5D80", "#1D446D": "#23507A", "#E65E0E": NARANJA, "#F6A030": "#F6A030",
                "#6B8998": "#6B8998", "#466375": "#466375", "#227E6C": VERDE_AZULADO,
                "#3B4E5B": "#2A3848", "#112843": MARINO, "#739EB8": "#739EB8", "#FCCCA7": "#FCCCA7"},
        lineas=("#173460", "#112843", "#227E6C"),
        borrar=[(250, 5, 900, 100), (1060, 80, 1140, 132), (15, 100, 1070, 114),
                (108, 142, 184, 222), (108, 262, 187, 338), (108, 382, 184, 462), (108, 500, 187, 580),
                (108, 616, 184, 694), (108, 728, 184, 806),
                (322, 142, 618, 228), (322, 260, 618, 344), (322, 378, 620, 465),
                (322, 510, 618, 570), (322, 624, 618, 684), (322, 728, 618, 812),
                (795, 690, 1125, 806), (625, 238, 636, 362)])),
    "02-cap02-escaneo-visual": ("209734e2", dict(
        paleta={"#F5F3EF": CREMA, "#A6CCAA": "#A6CCAA", "#79B197": "#79B197",
                "#EE8C4A": "#EE8C4A", "#8ABB9F": "#8ABB9F", "#609E84": "#609E84", "#17305C": MARINO,
                "#88A2B9": "#88A2B9", "#267A6A": VERDE_AZULADO, "#DF6016": NARANJA},
        lineas=("#F5F3EF", "#17305C", "#DF6016"),
        borrar=[(170, 60, 985, 120), (240, 180, 495, 208), (555, 262, 685, 314), (55, 482, 82, 514),
                (655, 482, 680, 514), (355, 786, 382, 816), (30, 684, 186, 738), (554, 684, 700, 738),
                (724, 175, 735, 785), (880, 388, 998, 418), (774, 560, 912, 588), (998, 560, 1080, 588)],
        pintar=[*marco(862, 317, 1014, 429), *marco(765, 487, 920, 599), *marco(963, 487, 1116, 599)] + [
                disco(x, y, 23, c) for x, y, c in ((195, 567, "#609E84"), (195, 409, "#79B197"),
                (367, 300, "#8ABB9F"), (539, 409, "#A6CCAA"), (539, 567, "#EE8C4A"))])),
    "02-cap02-ilusiones-opticas": ("91ef286d", dict(
        paleta={"#F8F4EB": CREMA, "#FEFFFE": BLANCO, "#D4E1E8": "#D4E1E8", "#1A305A": MARINO,
                "#E75F09": NARANJA, "#A8431A": "#C4500A"},
        lineas=("#E75F09", "#1A305A"),
        borrar=[(848, 222, 996, 312), (955, 370, 1312, 728)])),
    "02-cap02-cinetosis-fijacion": ("a5398941", dict(
        paleta={"#F8F4EB": CREMA, "#DCE8EF": "#DCE8EF", "#3E5063": "#3E5063", "#5A4133": "#5A4133",
                "#396895": "#396895", "#EC5C09": NARANJA, "#1B796F": VERDE_AZULADO,
                "#8B96A0": "#8B96A0", "#B0CB99": "#B0CB99", "#FCBD93": "#FCBD93", "#ACCEE4": "#A9CBE2",
                "#205186": "#205186", "#293848": "#293848", "#DBD78F": "#DBD78F", "#C2DCEE": "#C2DCEE",
                "#162E59": MARINO, "#78AEAD": "#78AEAD", "#5E9A78": "#5E9A78", "#2FA0E0": "#2FA0E0",
                "#8F5F3A": "#8F5F3A", "#637382": "#637382", "#A4AEB6": "#A4AEB6",
                "#16202E": MARINO},
        lineas=("#162E59", "#16202E"), minimo=28.0, tolerancia=0.7,
        borrar=[(180, 20, 1165, 82), (1048, 604, 1284, 682)],
        pintar=[rect(755, 134, 940, 200, "#DCE8EF"), rect(938, 148, 989, 206, "#DCE8EF"),
                rect(989, 125, 1042, 200, "#F8F4EB"), rect(125, 112, 345, 166, "#1B796F"),
                rect(1132, 212, 1276, 264, "#EC5C09")])),
    "02-cap02-curva-estres": ("a4ba9d0e", dict(
        paleta={**FONDO, "#FAE5CD": CREMA, "#D3E0EA": CREMA, "#D1E9DC": CREMA, "#17305F": MARINO,
                "#E45D05": NARANJA, "#5BA58C": "#5BA58C"},
        lineas=("#17305F", "#E45D05"),
        pintar=[rect(0, 0, 1344, 228, "#F8F4EC"), rect(0, 0, 235, 756, "#F8F4EC"),
                rect(0, 362, 1344, 756, "#F8F4EC"), rect(370, 220, 640, 370, "#F8F4EC"),
                rect(540, 298, 1000, 370, "#F8F4EC"), rect(760, 220, 1020, 370, "#F8F4EC"),
                rect(1150, 220, 1344, 370, "#F8F4EC")])),
    "02-cap03-memoria-tipos": ("749d600d", dict(
        paleta={**FONDO, "#FEFFFE": BLANCO, "#187871": VERDE_AZULADO, "#18315E": MARINO, "#E85E03": NARANJA},
        lineas=("#18315E",),
        borrar=[(380, 100, 970, 192), (45, 496, 212, 560), (296, 462, 498, 575), (628, 464, 804, 554),
                (508, 368, 614, 398), (822, 368, 914, 400), (970, 258, 1275, 296),
                (948, 448, 1102, 588), (1126, 448, 1303, 588)])),
    "02-cap03-decide": ("522781f4", dict(
        paleta={**FONDO, "#FEFFFF": BLANCO, "#18315D": MARINO, "#D0DBE5": "#D0DBE5",
                "#1E746D": VERDE_AZULADO, "#4B6682": "#4B6682", "#D86414": NARANJA},
        lineas=("#FEFFFF", "#18315D", "#1E746D", "#D86414"), tolerancia=0.5,
        borrar=[(330, 35, 820, 95)],
        pintar=[disco(392, 211, 95, BLANCO, 248), disco(755, 211, 95, BLANCO, 260),
                disco(938, 447, 98, BLANCO, 493), disco(755, 682, 97, BLANCO, 727),
                disco(391, 682, 96, BLANCO, 721), disco(210, 446, 98, BLANCO, 490)])),
    "02-cap03-vision-tunel": ("8ce13496", dict(
        paleta={"#F6F4F0": CREMA, "#DDE6EC": "#DDE6EC", "#B6C9D7": "#B6C9D7", "#C7D4DD": "#C7D4DD",
                "#97ADC0": "#97ADC0", "#6F89A1": "#6884A0", "#607E98": "#6884A0",
                "#3F6385": "#3F6385", "#618BAE": "#618BAE", "#152F58": "#3F6385", "#1E7A72": VERDE_AZULADO,
                "#1D2D3D": "#1D2D3D"},
        lineas=("#152F58", "#1E7A72", "#3F6385", "#C7D4DD"), minimo=24.0, tolerancia=0.7,
        borrar=[(55, 55, 1105, 105)],
        pintar=[disco(576, 460, 107, "#1D2D3D"), disco(379, 494, 61, "#6F89A1"),
                disco(767, 494, 61, "#6F89A1"), disco(259, 560, 27, "#6F89A1"),
                disco(889, 560, 27, "#6F89A1"), rect(704, 236, 924, 302, "#F6F4F0"),
                rect(978, 386, 1146, 468, "#F6F4F0")])),
    "02-cap04-cianosis": ("0ede3574", dict(
        paleta={**FONDO, "#F8C39D": "#F8C39D", "#5E7B88": "#5E7B88", "#664B39": "#664B39",
                "#2F4864": "#2F4864", "#183160": MARINO, "#152131": MARINO, "#84A0C6": "#84A0C6",
                "#E3A37F": "#E3A37F", "#BFCAD4": "#BFCAD4", "#6F85A4": "#6F85A4", "#4C6776": "#4C6776",
                "#A06848": "#A06848", "#FEFFFE": BLANCO},
        lineas=("#183160", "#152131", "#A06848"),
        borrar=[(365, 15, 800, 125), (582, 170, 784, 288), (40, 322, 236, 440), (0, 762, 1152, 850)])),
    "02-cap04-pulsioximetro": ("81a94443", dict(
        paleta={"#F6F2EB": CREMA, "#F7C2A0": "#F7C2A0", "#2C589A": "#2C589A", "#D3DCE6": "#D3DCE6",
                "#214581": "#214581", "#EDAD8A": "#EDAD8A", "#1E7C79": VERDE_AZULADO,
                "#7E91AA": "#7E91AA", "#162C4A": MARINO, "#173161": MARINO, "#4872B3": "#4872B3",
                "#B57058": "#B57058", "#E85E0A": NARANJA},
        lineas=("#162C4A", "#173161", "#B57058"),
        borrar=[(235, 205, 498, 242), (770, 90, 1095, 128), (850, 295, 1085, 336), (850, 400, 1010, 438),
                (45, 550, 268, 588)],
        pintar=[([(597, 243), (706, 296), (585, 468), (464, 402)], "#F6F2EB")])),
}


def calca(carpeta, nombre):
    clave, opciones = MODELOS[nombre]
    origen = next(Path(carpeta).glob(clave + "*"))
    destino = vectoriza(origen, ARTE / f"{nombre}.svg", **opciones)
    return f"{nombre}: {destino.stat().st_size // 1024} KB"


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    nombres = sys.argv[2:] or list(MODELOS)
    # Cada calco ocupa más de 1 GB mientras clasifica: de cinco en cinco.
    with ProcessPoolExecutor(5) as grupo:
        for linea in grupo.map(calca, [sys.argv[1]] * len(nombres), nombres):
            print(linea, flush=True)
