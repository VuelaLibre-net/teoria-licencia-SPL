#!/usr/bin/env python3
"""Calca los modelos en ráster de las figuras del libro 03.

Los modelos, láminas de color plano con los rótulos en español, no se versionan:
lo que queda en el repositorio es su calco sin rótulos, `arte/03-cap*.svg`, que
`03_meteorologia.py` pone de fondo y completa con textos, escalas y leyendas.
Sólo hace falta repetirlo si cambia un modelo.

No se calcan las figuras de datos (atmósfera ISA, isobaras, calles de nubes y base
de los cúmulos), que se dibujan con sus cifras, ni la carta SIGWX, que es la oficial.

Uso:
    python3 tools/figuras/modelos_03.py CARPETA_DE_MODELOS [nombre ...]
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from estilo import CREMA, MARINO, NARANJA
from vectoriza import calca_modelos, disco, rect

F = "#F8F4EC"
FONDO = {F: CREMA}
FG = "#F4F3EE"
BLANCO = "#FFFFFF"
HUECO = "#FF00FF"      # color que no está en ningún modelo
AZUL = "#2767A8"


CRESTAS_DE_NOCHE = [
    (1344, 533), (1325, 534), (1301, 525), (1277, 521), (1253, 517), (1241, 513), (1229, 520),
    (1217, 527), (1199, 536), (1181, 531), (1157, 525), (1133, 519), (1115, 514), (1097, 521),
    (1085, 519), (1067, 512), (1049, 508), (1037, 513), (1013, 527), (989, 538), (971, 553),
    (953, 557), (929, 551), (917, 548), (893, 560), (869, 570), (857, 571), (833, 562), (809, 557),
    (791, 550), (779, 553), (761, 558), (740, 568), (713, 563), (689, 554), (665, 544), (641, 542),
    (629, 548), (605, 554), (581, 541), (557, 524), (533, 512), (519, 506), (506, 511), (485, 517),
    (473, 510), (449, 500), (425, 495), (401, 501), (377, 506), (353, 509), (329, 503), (305, 508),
    (293, 509)]


# nombre: (comienzo del archivo del modelo, opciones de `vectoriza`)
MODELOS = {
    "03-cap02-brisa-de-dia": ("ac3defa7", dict(
        paleta={FG: CREMA, "#83A799": "#83A799", "#A3BDAA": "#A3BDAA", "#B7CDB7": "#B7CDB7",
                "#CADBC8": "#CADBC8", "#D4E0E3": "#D4E0E3", "#C3D3DB": "#C3D3DB", "#F3E3A0": "#F3E3A0",
                "#FAC52C": "#FAC52C", "#E0682A": NARANJA, "#1D7F78": NARANJA, "#17304F": MARINO,
                "#FFFFFF": BLANCO},
        lineas=("#17304F", FG, "#E0682A", "#1D7F78"), minimo=12.0, tolerancia=0.5,
        borrar=[(485, 22, 585, 79), (610, 100, 712, 156), (755, 158, 892, 214), (975, 146, 1075, 201),
                (1200, 60, 1290, 113)],
        pintar=[rect(0, 0, 293, 756, FG), rect(0, 420, 1344, 756, FG)])),
    "03-cap02-brisa-de-noche": ("ac3defa7", dict(
        paleta={FG: CREMA, "#284564": "#284564", "#395573": "#395573", "#4B6987": "#4B6987",
                "#5D7B99": "#5D7B99", "#7593B1": "#7593B1", "#AACCE7": "#AACCE7", "#459FE7": "#459FE7",
                HUECO: "#1F3F64", "#0F2D4B": MARINO},
        lineas=("#0F2D4B",), minimo=12.0, tolerancia=0.5,
        borrar=[(716, 650, 866, 708)],
        pintar=[rect(0, 0, 1344, 424, FG), rect(0, 0, 293, 756, FG),
                # El cielo, hasta la línea de las crestas; luna, estrellas y flechas van aparte.
                ([(293, 427), (1344, 427), *CRESTAS_DE_NOCHE], HUECO)])),
    "03-cap02-vuelo-ladera": ("35daedeb", dict(
        paleta={**FONDO, "#A3937B": "#A3937B", "#BBAA94": "#BBAA94", "#87A5AB": "#87A5AB",
                "#7E9BB3": "#7E9BB3", "#B5C8DA": "#B5C8DA", "#5A758D": "#5A758D", "#17305C": MARINO,
                "#E15D0C": NARANJA},
        lineas=("#17305C", "#B5C8DA"),
        borrar=[(300, 660, 515, 712)],
        pintar=[([(0, 0), (1152, 0), (1152, 488), (755, 488), (746, 580), (735, 604), (660, 608),
                  (515, 608), (505, 645), (0, 645)], F)])),
    "03-cap02-fohn-stau": ("f0e097c4", dict(
        paleta={**FONDO, "#9FB7C5": "#9FB7C5", "#153363": MARINO, "#3F5D87": "#3F5D87",
                "#E75D0F": NARANJA},
        lineas=("#153363",),
        borrar=[(55, 40, 330, 92), (850, 40, 1102, 92), (550, 115, 708, 190), (78, 232, 345, 272),
                (268, 293, 438, 358), (288, 356, 420, 392), (298, 390, 406, 428), (85, 488, 262, 588),
                (728, 285, 975, 352), (795, 350, 905, 392), (595, 580, 742, 610), (595, 612, 798, 724),
                (78, 780, 425, 850), (720, 780, 1075, 850)])),
    "03-cap02-brisa-marina": ("67a09420", dict(
        paleta={**FONDO, "#D9BE99": "#D9BE99", "#B1C6E0": "#B1C6E0", "#C6D6E4": "#C6D6E4",
                "#2767A8": AZUL, "#17305C": MARINO, "#ED5D09": NARANJA},
        lineas=("#17305C", "#2767A8"),
        borrar=[(375, 495, 640, 534), (1190, 485, 1455, 519), (1002, 338, 1182, 371),
                (872, 385, 906, 561)],
        pintar=[rect(870, 571, 908, 582, "#D9BE99")])),
    "03-cap02-convergencia-topografica": ("33234189", dict(
        paleta={"#F4F3ED": CREMA, "#99754B": "#99754B", "#AB8157": "#AB8157", "#C99F6F": "#C99F6F",
                "#B1C5DD": "#B1C5DD", "#1B3363": MARINO},
        lineas=("#1B3363",),
        borrar=[(32, 32, 134, 102), (32, 603, 134, 672), (258, 55, 606, 90), (258, 617, 606, 652)])),
    "03-cap03-estabilidad": ("0988342e", dict(
        paleta={**FONDO, "#4B758D": "#4B758D", "#153363": MARINO, "#E75D03": NARANJA},
        lineas=("#153363",),
        borrar=[(130, 45, 426, 98), (706, 45, 965, 98), (223, 268, 320, 314), (800, 248, 894, 292),
                (55, 260, 131, 296), (630, 260, 714, 296), (400, 260, 527, 297), (978, 260, 1104, 297),
                (72, 455, 498, 570), (642, 455, 1080, 570), (223, 738, 319, 774), (800, 738, 895, 774)],
        pintar=[disco(76, 72, 29, "#E75D03"), disco(652, 72, 29, "#E75D03")])),
    "03-cap03-modelo-burbuja": ("983eb2a7", dict(
        paleta={**FONDO, "#6F5D51": "#6F5D51", "#1B3363": MARINO, "#D4E3ED": "#D4E3ED",
                "#93A9BB": "#93A9BB", "#B7CFE1": "#B7CFE1", "#E75D09": NARANJA},
        lineas=("#1B3363", "#E75D09"),
        borrar=[(112, 120, 288, 185), (864, 122, 1098, 158), (58, 268, 278, 302), (874, 268, 1093, 302),
                (452, 498, 699, 570), (145, 612, 381, 648), (770, 612, 1006, 648),
                (103, 682, 289, 754), (860, 682, 1047, 754)])),
    "03-cap03-modelo-columna": ("a92ed4fe", dict(
        paleta={**FONDO, "#39698D": "#39698D", "#527C94": "#527C94", "#688C9F": "#688C9F",
                "#7E9AAC": "#7E9AAC", "#8CA3B7": "#8CA3B7", "#9FB5C8": "#9FB5C8", "#B0C5DB": "#B0C5DB",
                "#2163AB": AZUL, "#152D51": MARINO, "#E75709": NARANJA, "#ED7521": "#EF7D2C"},
        lineas=("#152D51",), tolerancia=0.7)),
    "03-cap03-ciclo-vida-termica": ("d682a82a", dict(
        paleta={**FONDO, "#DBE6EC": "#DBE6EC", "#B1C6E0": "#B1C6E0", "#1B3363": MARINO,
                "#E7630F": NARANJA},
        lineas=("#1B3363", "#E7630F"),
        borrar=[(105, 322, 213, 351)])),
    "03-cap04-onda-montana": ("a9a6eb68", dict(
        paleta={"#F8F5EC": CREMA, "#D4E2EB": "#D4E2EB", "#B7CDDF": "#B7CDDF", "#D3E2D3": "#D3E2D3",
                "#B3C9AF": "#B3C9AF", "#826E60": "#826E60", "#A89582": "#A89582", "#695749": "#695749",
                "#5B7F9B": "#5B7F9B", "#234070": MARINO, "#698B6B": "#698B6B", "#E75D0D": NARANJA,
                "#604F8D": "#604F8D", "#FFFFFF": BLANCO},
        lineas=("#5B7F9B", "#234070", "#698B6B", "#E75D0D"),
        borrar=[(420, 38, 895, 92), (880, 88, 937, 109), (848, 333, 907, 357),
                (1092, 333, 1233, 378), (1058, 603, 1269, 629), (497, 491, 630, 513), (732, 682, 914, 707)],
        pintar=[rect(0, 0, 411, 756, "#F8F5EC"), rect(0, 706, 1344, 756, "#F8F5EC"),
                rect(1303, 0, 1344, 756, "#F8F5EC"), rect(0, 0, 1344, 38, "#F8F5EC"),
                rect(825, 166, 936, 186, "#B7CDDF"), rect(1040, 587, 1270, 632, "#D3E2D3"),
                rect(822, 546, 920, 575, "#F8F5EC"),
                ([(821, 545), (832, 556), (845, 564), (865, 571), (893, 574), (921, 571), (921, 577),
                  (821, 577)], "#D3E2D3"),
                # Bajo la leyenda, que pasa fuera del dibujo.
                rect(602, 632, 1087, 674, "#D3E2D3"),
                ([(602, 632), (724, 632), (767, 676), (602, 676)], "#826E60")])),
    "03-cap05-virga-microburst": ("1cf7d393", dict(
        paleta={**FONDO, "#B2C9DC": "#B2C9DC", "#97B0C8": "#97B0C8", "#C5D6E6": "#C5D6E6",
                "#DBE7ED": "#DBE7ED", "#9DBFDA": "#9DBFDA", "#75A5C9": "#75A5C9", "#5187B7": "#5187B7",
                "#17305C": MARINO, "#CEA97B": "#CEA97B", "#EECFAB": "#EECFAB", "#E1BD92": "#E1BD92",
                "#AB7B51": "#AB7B51", "#C95D21": "#C95D21", "#8799AD": "#8799AD"},
        lineas=("#17305C", "#C95D21", "#8799AD"), minimo=26.0, tolerancia=1.0,
        borrar=[(435, 65, 716, 97), (170, 200, 270, 256), (488, 297, 664, 331), (700, 410, 936, 495),
                (125, 545, 300, 598), (845, 550, 1030, 602), (1028, 550, 1053, 577),
                (490, 803, 662, 833)])),
    "03-cap06-frente-frio-estructura": ("98c9f0c3", dict(
        paleta={**FONDO, "#B1C6E0": "#B1C6E0", "#F8D6B5": "#F8D6B5", "#C8D6E3": "#C8D6E3",
                "#FFFFFF": BLANCO, "#1B3363": MARINO, "#4F6A88": "#4F6A88", "#E75D03": NARANJA},
        lineas=("#1B3363", "#4F6A88"),
        borrar=[(118, 70, 437, 113), (988, 70, 1256, 108), (155, 220, 366, 346), (1108, 262, 1386, 390),
                (72, 555, 595, 626), (700, 573, 896, 613), (1132, 563, 1357, 599)])),
    "03-cap06-frente-calido-nubes": ("b8b51982", dict(
        paleta={**FONDO, "#B1C6E0": "#B1C6E0", "#F8A65C": "#F8A65C", "#CEDAE0": "#CEDAE0",
                "#ABB6C2": "#ABB6C2", "#EAEFF3": "#EAEFF3", "#75818D": "#75818D", "#1B335D": MARINO,
                "#ED5F0F": NARANJA, "#33262A": MARINO},
        lineas=("#1B335D", "#75818D", "#33262A"),
        borrar=[(108, 100, 393, 135), (930, 88, 1279, 149), (677, 164, 922, 226), (447, 234, 681, 297),
                (161, 302, 433, 364), (80, 500, 256, 533), (958, 476, 1097, 509), (686, 568, 1045, 601),
                (367, 656, 584, 694), (774, 648, 1165, 710)],
        pintar=[rect(342, 594, 614, 616, "#B1C6E0"), rect(334, 625, 614, 648, F),
                rect(334, 616, 614, 625, "#1B335D")])),
    "03-cap06-frente-ocluido": ("ec9cbdf3", dict(
        paleta={**FONDO, "#9EBDDB": "#9EBDDB", "#F3A55D": "#F3A55D", "#C8D6E2": "#C8D6E2",
                "#B3C7DE": "#B3C7DE", "#9AB1CF": "#9AB1CF", "#1B3363": MARINO, "#7B33AB": "#7B33AB"},
        lineas=("#1B3363",),
        borrar=[(163, 116, 289, 147), (850, 52, 1121, 84), (608, 154, 866, 187), (236, 240, 533, 274),
                (788, 354, 967, 427), (144, 455, 219, 525), (1036, 502, 1218, 533),
                (341, 645, 552, 711), (636, 648, 873, 721)])),
    "03-cap09-ciclo-tormenta": ("dc0893a7", dict(
        paleta={"#DBE4EB": CREMA, HUECO: CREMA, "#FFFFFF": "#EEF4F8", "#ABC2D4": "#ABC2D4",
                "#93AEC6": "#93AEC6", "#152745": MARINO, "#64809F": "#64809F", "#DB5F13": NARANJA},
        lineas=("#152745", "#64809F", "#DB5F13"),
        pintar=[rect(0, 0, 143, 756, HUECO), rect(1226, 0, 1344, 756, HUECO),
                rect(0, 0, 1344, 40, HUECO), rect(0, 465, 1344, 756, HUECO),
                rect(496, 0, 507, 756, HUECO), rect(862, 0, 873, 756, HUECO)],
        inundar=[(p, "#FFFFFF", 40) for p in (
            (310, 345), (290, 390), (330, 380), (700, 90), (580, 180), (800, 130), (650, 180),
            (640, 262), (770, 200), (720, 300), (750, 330), (800, 260), (850, 330), (720, 380),
            (1000, 80), (1150, 110), (900, 120), (1040, 290))])),
    "03-cap09-flujo-crestas": ("3525a97d", dict(
        paleta={"#F4F4EF": CREMA, "#335781": "#335781", "#173363": MARINO, "#8DA5B7": "#8DA5B7",
                "#CDDAE5": "#CDDAE5", "#A8BCCD": "#A8BCCD", "#FFFFFF": BLANCO, "#C8642A": NARANJA},
        lineas=("#173363", "#C8642A"),
        borrar=[(24, 22, 84, 82), (24, 375, 84, 435), (24, 808, 84, 868)],
        pintar=[([(598, 1272), (662, 1272), (662, 1160), (650, 1182), (641, 1216), (622, 1236)],
                 "#335781")])),
    "03-cap09-cizalladura": ("1d69d2bc", dict(
        paleta={**FONDO, "#E9F0F6": "#E9F0F6", "#D5E3EF": "#D5E3EF", "#BDCFE1": "#BDCFE1",
                "#17305C": MARINO, "#D8681F": NARANJA},
        lineas=("#17305C", "#D8681F"), minimo=12.0,
        pintar=[rect(0, 0, 1344, 138, F), rect(0, 650, 1344, 756, F)])),
    "03-cap04-familias-nubes-perfil": ("4acb3041", dict(
        paleta={**FONDO, "#E7EFF7": CREMA, "#DAE6EF": CREMA, "#DCECE1": CREMA,
                "#FFFFFF": "#EEF4F8", "#C7D9E7": "#C7D9E7",
                "#A9C1D7": "#A9C1D7", "#152D4B": MARINO, "#5F82A5": "#5F82A5"},
        lineas=("#152D4B", "#5F82A5"),
        borrar=[(160, 40, 1236, 84), (0, 90, 173, 720), (180, 110, 405, 147), (180, 390, 422, 423),
                (180, 611, 502, 641), (240, 246, 364, 277), (432, 246, 643, 277), (648, 316, 853, 347),
                (200, 534, 399, 565), (424, 530, 619, 561), (660, 460, 836, 521), (228, 675, 370, 703),
                (405, 675, 637, 703), (930, 506, 1035, 564), (172, 373, 900, 383), (172, 464, 641, 475),
                (850, 464, 900, 475), (172, 602, 660, 612), (834, 602, 900, 612), (889, 90, 903, 724),
                (160, 700, 1272, 713), (1030, 356, 1233, 437)],
        inundar=[(p, "#FFFFFF", 30) for p in (
            (980, 620), (520, 652), (750, 296), (300, 496), (252, 501), (345, 501), (277, 519),
            (322, 519))])),
}


if __name__ == "__main__":
    calca_modelos(MODELOS, __doc__, sys.argv[1:])
