#!/usr/bin/env python3
"""Calca los modelos en ráster de las figuras del libro 05.

Los modelos, láminas de color plano con los rótulos en español, no se versionan:
lo que queda en el repositorio es su calco sin rótulos, `arte/05-cap*.svg`, que
`05_principios_vuelo.py` pone de fondo y completa con textos, fuerzas, cotas y
relojes. Sólo hace falta repetirlo si cambia un modelo.

No se calcan el perfil alar, las dos polares, el factor de carga ni el diagrama
V-n, que se dibujan por código con sus datos.

Uso:
    python3 tools/figuras/modelos_05.py CARPETA_DE_MODELOS [nombre ...]
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from estilo import CREMA, MARINO, NARANJA, VERDE_AZULADO
from vectoriza import calca_modelos, disco, rect

F = "#FAF5EC"
FONDO = {F: CREMA}
TABLERO = "#C4D9E4"
CIELO = "#DDEAEF"


def mover(formas, dx, dy=0):
    """Las mismas formas en otra viñeta."""
    return [([(x + dx, y + dy) for x, y in puntos], color) for puntos, color in formas]


# Zona de instrumentos del hilo de lana: se tapa entera y la rehace el script.
INSTRUMENTOS = [([(258, 291), (386, 291), (478, 360), (498, 400), (526, 470), (522, 495), (108, 495),
                  (106, 478), (150, 382), (172, 360)], TABLERO)]
# Esferas de la barrena, sin sus cifras.
ESFERAS = [disco(327.6, 321.8, 25.5, "#1B385D"), disco(394.7, 321.8, 25.5, "#1B385D"),
           disco(339.4, 370.6, 17.5, "#1B385D"), disco(383, 370.6, 17.5, "#1B385D")]
HORIZONTE = [([(318, 456), (410, 477), (410, 500), (318, 479)], F)]

# nombre: (comienzo del archivo del modelo, opciones de `vectoriza`)
MODELOS = {
    "05-cap01-capa-limite": ("3193b2b5", dict(
        paleta={**FONDO, "#FAC789": "#FAC789", "#B0D4D9": "#B0D4D9", "#437A9C": "#437A9C",
                "#C4602A": NARANJA, "#D67C2C": NARANJA, "#1B2F48": MARINO},
        lineas=("#437A9C", "#C4602A", "#D67C2C", "#1B2F48"),
        pintar=[rect(0, 0, 1206, 82, F), rect(240, 98, 1080, 135, F), rect(28, 160, 146, 190, F),
                rect(30, 386, 212, 414, F), rect(30, 428, 594, 488, F), rect(0, 504, 1206, 568, F), rect(0, 504, 610, 832, F), rect(996, 574, 1162, 600, F),
                rect(618, 714, 746, 744, F), rect(618, 778, 856, 812, F)])),
    "05-cap01-efecto-suelo": ("95331062", dict(
        paleta={**FONDO, "#FDCA9D": "#FDCA9D", "#5E7380": "#5E7380", "#C6D7DF": "#C6D7DF",
                "#23577D": "#23577D", "#42697E": "#42697E", "#C0652E": NARANJA, "#1D2D3D": MARINO},
        lineas=(F, "#1D2D3D", "#42697E", "#C0652E"),
        pintar=[rect(0, 0, 1344, 46, F), rect(50, 75, 352, 131, F), rect(306, 114, 352, 143, F),
                rect(1118, 72, 1344, 136, F), rect(1140, 198, 1344, 264, F),
                rect(506, 304, 908, 338, F), ([(473, 275), (486, 275), (516, 318), (498, 318)], F), rect(1150, 338, 1330, 368, F),
                rect(0, 383, 1344, 440, F), rect(55, 455, 282, 540, F), rect(265, 518, 314, 558, F),
                rect(540, 470, 684, 542, F), rect(586, 540, 611, 582, F), rect(694, 452, 1040, 544, F),
                rect(40, 652, 288, 682, F), rect(234, 627, 260, 656, F), rect(448, 658, 698, 706, F),
                rect(1140, 572, 1344, 636, F), rect(1140, 676, 1344, 704, F), rect(0, 716, 1344, 756, F),
                # Ni matrícula, ni bandera, ni modelo.
                rect(545, 127, 567, 147, F), rect(464, 548, 486, 568, F),
                rect(624, 191, 697, 214, F), rect(554, 607, 624, 629, F),
                rect(810, 201, 898, 222, F), rect(750, 610, 864, 629, F)])),
    "05-cap01-vortices-punta-ala": ("99bbb2fa", dict(
        paleta={**FONDO, "#D0E5EA": "#D0E5EA", "#A9D1DE": "#A9D1DE", "#37799B": "#37799B",
                "#8AAEC3": "#8AAEC3", "#DE6927": NARANJA, "#1B3556": MARINO},
        lineas=(F, "#1B3556", "#37799B", "#DE6927"),
        borrar=[(303, 702, 472, 760)],
        pintar=[rect(0, 0, 1152, 82, F), rect(860, 80, 884, 130, F), rect(577, 0, 586, 864, F),
                rect(0, 497, 1152, 556, F), rect(586, 497, 1152, 864, F),
                # Panel 1: sólo el planeador; el aire lo dibuja el script.
                rect(0, 82, 256, 170, F), rect(335, 82, 586, 170, F),
                rect(28, 140, 53, 250, F), rect(538, 140, 566, 250, F),
                ([(50, 160), (256, 160), (281, 182), (281, 199), (56, 184)], F),
                ([(541, 160), (335, 160), (310, 182), (310, 199), (535, 184)], F),
                ([(50, 200), (118, 204), (250, 217), (276, 222), (276, 262), (50, 262)], F),
                ([(541, 200), (473, 204), (341, 217), (315, 222), (315, 262), (541, 262)], F)])),
    "05-cap03-efecto-diedro": ("bf2d28b0", dict(
        paleta={**FONDO, "#C4D7E0": "#C4D7E0", "#E1EBEB": "#E1EBEB", "#D67A3E": NARANJA,
                "#556777": "#556777", "#223549": MARINO},
        lineas=(F, "#223549"),
        pintar=[rect(54, 312, 82, 392, F), rect(1264, 312, 1294, 392, F), ([(0, 375), (600, 375), (629, 378), (629, 385), (0, 385)], F),
                ([(1344, 375), (745, 375), (716, 378), (716, 385), (1344, 385)], F),
                rect(40, 392, 300, 452, F), rect(1050, 392, 1330, 452, F)])),
    "05-cap03-efecto-veleta": ("4c391da1", dict(
        paleta={**FONDO, "#D9E6EC": "#D9E6EC", "#C4D7E3": "#C4D7E3", "#9EC3D6": "#9EC3D6",
                "#3F7FA1": "#3F7FA1", "#A9AFB6": "#9DAEBC", "#D96B2C": NARANJA, "#1B385C": MARINO},
        lineas=(F, "#1B385C", "#3F7FA1", "#A9AFB6", "#D96B2C"), minimo=5.0,
        pintar=[rect(20, 15, 342, 84, F), rect(742, 15, 1142, 84, F), rect(416, 132, 618, 170, F), rect(712, 20, 728, 684, F),
                rect(1146, 132, 1348, 170, F), rect(206, 336, 254, 369, F), rect(1150, 324, 1198, 355, F),
                rect(487, 415, 568, 448, F), rect(44, 564, 340, 600, F), rect(782, 240, 944, 305, F)])),
    "05-cap03-planeador-perfil": ("23549cee", dict(
        paleta={**FONDO, "#1E2C3E": MARINO}, lineas=(F, "#1E2C3E"),
        pintar=[rect(391, 0, 1176, 832, F), rect(0, 0, 1176, 100, F), rect(0, 200, 1176, 832, F)])),
    "05-cap04-coordinacion-viraje": ("0540f2b1", dict(
        paleta={**FONDO, "#C7DEEB": "#C7DEEB", "#427DA5": "#427DA5", "#8BB2CD": "#8BB2CD",
                "#DE712D": NARANJA, "#2B855F": VERDE_AZULADO, "#1B3758": MARINO},
        lineas=(F, "#1B3758", "#427DA5", "#DE712D", "#2B855F"), minimo=4.0,
        pintar=[rect(0, 0, 1304, 52, F), rect(0, 670, 1304, 768, F),
                *HORIZONTE, *mover(HORIZONTE, 434), *mover(HORIZONTE, 868)])),
    "05-cap04-guinada-adversa": ("7e16d8c3", dict(
        paleta={**FONDO, "#C4D9E0": "#C4D9E0", "#436D93": "#436D93", "#2E5479": "#2E5479",
                "#89A6BF": "#89A6BF", "#DF7031": NARANJA, "#18283A": MARINO},
        lineas=("#18283A", "#DF7031"),
        pintar=[rect(398, 10, 432, 178, F), rect(706, 40, 1040, 120, F),
                ([(300, 176), (560, 176), (540, 215), (437, 380), (418, 414), (408, 414), (408, 384),
                  (300, 384)], F),
                rect(218, 806, 560, 890, F), rect(0, 330, 226, 450, F),
                ([(848, 546), (1066, 585), (1066, 622), (848, 602)], F)])),
    "05-cap04-hilo-lana-estados": ("cac59aec", dict(
        paleta={"#FCF7EB": CREMA, TABLERO: TABLERO, "#D3E4EA": "#D3E4EA", "#A1C1D0": "#A1C1D0",
                "#4F7D9E": "#4F7D9E", "#FD9A5F": "#FD9A5F", "#4FAF8B": "#4FAF8B", "#BE5327": "#BE5327",
                "#1F7258": "#1F7258", "#466A82": "#466A82", "#9DB5BE": "#9DB5BE", "#1B3556": MARINO},
        lineas=("#1B3556", "#466A82", "#BE5327", "#1F7258", "#9DB5BE"), minimo=9.0, tolerancia=0.45,
        pintar=[rect(0, 0, 1729, 64, "#FCF7EB"), rect(258, 78, 378, 114, "#FCF7EB"),
                rect(786, 78, 958, 114, "#FCF7EB"), rect(1354, 68, 1484, 130, "#FCF7EB"),
                *INSTRUMENTOS, *mover(INSTRUMENTOS, 545), *mover(INSTRUMENTOS, 1103)])),
    "05-cap06-recuperacion-barrena": ("cfd73dc3", dict(
        paleta={**FONDO, "#D1E5EC": "#D1E5EC", "#DECC87": "#DECC87", "#39617F": "#39617F",
                "#7A9D5F": "#7A9D5F", "#86AABF": "#86AABF", "#3E7FA4": "#3E7FA4", "#C3CB81": "#C3CB81",
                "#9EAC6D": "#9EAC6D", "#ACC174": "#ACC174", "#62875B": "#62875B", "#B5CCBB": "#B5CCBB",
                "#93AE8E": "#93AE8E", "#EFEBCB": "#EFEBCB", "#D96B2C": NARANJA, "#2F9A72": "#2F9A72",
                "#1B385D": MARINO},
        lineas=("#1B385D", "#D96B2C", "#EFEBCB"), minimo=14.0, tolerancia=0.7,
        pintar=[rect(0, 0, 1178, 158, F), rect(0, 404, 1178, 505, F), rect(0, 751, 1178, 831, F),
                *ESFERAS, *mover(ESFERAS, 455.3), *mover(ESFERAS, 0, 347.6), *mover(ESFERAS, 455.3, 347.6)])),
    "05-cap07-espiral-vs-barrena": ("0277c8e2", dict(
        paleta={"#FEF9ED": CREMA, CIELO: CIELO, "#7AA054": "#7AA054", "#90A95E": "#90A95E",
                "#ACBA6C": "#ACBA6C", "#B0CED8": "#B0CED8", "#C9D18F": "#C9D18F", "#5C7948": "#5C7948",
                "#8DAD91": "#8DAD91", "#426989": "#426989", "#C8603F": "#C8603F", "#1B3249": MARINO},
        lineas=("#FEF9ED", "#1B3249", "#426989"), minimo=9.0, tolerancia=0.5,
        pintar=[rect(0, 0, 832, 66, "#FEF9ED"), rect(0, 383, 832, 463, "#FEF9ED"),
                rect(0, 757, 832, 848, "#FEF9ED"), rect(556, 848, 832, 857, "#FEF9ED"),
                rect(168, 476, 240, 541, CIELO)])),
}


if __name__ == "__main__":
    calca_modelos(MODELOS, __doc__, sys.argv[1:])
