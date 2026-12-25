#!/usr/bin/env python3
"""Figuras técnicas del libro 08 — Conocimiento general de la aeronave.

Siguen el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`. Hay tres clases:

* **Compartidas**: el diagrama V-n sale de `05_principios_vuelo.py` y la secuencia
  de salto, de `06_procedimientos.py`. Un cambio allí llega aquí al regenerarlas.
* **Por código** (anemómetro digital, documentos y ciclo de mantenimiento): se
  dibujan enteras; las dos últimas, con iconos calcados.
* **Dibujos**: el fondo es el calco de un modelo ilustrado (`arte/08-*.svg`, ver
  `modelos_08.py`) y aquí se añade lo que tiene que ser exacto: rótulos, flechas,
  relojes y pantallas. Las coordenadas son píxeles del modelo, con el origen arriba
  a la izquierda.

⚠️ **Qué se comprueba con el texto.**
* Colores de los mandos (`cap05`, CS 22.780): azul, aerofrenos; verde, compensador;
  amarillo, suelta del cable; rojo, suelta de la cúpula.
* Conectores (`cap07`): lo que distingue al mal cerrado es que **no asoma el pistón** junto
  a la rótula y el manguito se ha quedado arriba. La rótula parece en su sitio en los dos.
* Esquema eléctrico (`cap12`): el fusible principal va junto al borne positivo, antes
  del interruptor maestro, y hay un fusible por equipo.
* Ciclo (`cap09`): el ARC vale un año y admite dos prórrogas; el CofA no caduca.
* Anemómetro: la escala es lineal, 1,455° por km/h, medida en el instrumento real.
  Los arcos son los de ese planeador, no valores generales.

Los relojes en los que no caben cifras de 9 pt van sin cifras, y las pantallas no
llevan frecuencias ni altitudes inventadas.

Los rótulos van en los dos idiomas con `t(español, inglés)`; uno que no cabe en su
sitio detiene el script. Las figuras que se publican a menos del 100 % del ancho
dividen su cuerpo por ese factor (`cuerpo()`) para que siga pasando de 9 pt.

Uso:
    python3 tools/figuras/08_conocimiento_aeronave.py [--lang en] [--salida DIR] [nombre ...]

Con `--salida` escribe en `DIR/es` o `DIR/en` en lugar de en `imagenes/`, para
revisar antes de publicar.
"""

import sys
from importlib import import_module
from math import cos, radians, sin
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
import numpy as np

from esquemas import BLANCO, disco, filete, lienzo_pixeles, linea, pegar_arte, pegar_pieza, poligono
from esquemas import rotulo as rotulo_comun
from estilo import (
    ACERO, ANCHO_PULGADAS, HOJA, MARINO, NARANJA, NARANJA_TEXTO, TEXTO, VERDE_AZULADO,
    guardar_svg, usar_estilo,
)

FONDO = HOJA
ESTRUCTURA = MARINO
MENOR = 9.5
AZUL = "#1F59A3"
ROJO = "#B3261E"
AMARILLO = "#F2C230"
VERDE = "#12916E"
ESFERA = "#446682"

# Parte del ancho de la caja que ocupa cada figura en el libro, si no es toda.
ANCHOS = {
    "08-cap01-estructura-ala": .7, "08-cap01-planeador": .7, "08-cap03-mecanismo-tren": .8,
    "08-cap05-8-5-3-2-el-compensador-trim-tab-en-ingle": .6, "08-cap06-8-6-4-2-anemometro": .7,
    "08-cap09-ciclo-mantenimiento": .8, "08-cap14-1-11-2-equipos-de-emergencia-a-bordo": .8,
    "08-cap14-sistema-de-demanda-de-pulso-electronico": .7, "08-cap14-equipo-supervivencia": .7,
}

RAIZ = Path(__file__).resolve().parent.parent.parent
DESTINOS = {
    "es": RAIZ / "08-aeronave-sistemas" / "imagenes",
    "en": RAIZ / "en" / "08-aircraft-general-knowledge" / "imagenes",
}
IDIOMA = "es"


def t(es, en):
    """El rótulo en el idioma que se está dibujando."""
    return en if IDIOMA == "en" else es


def guarda(fig, nombre):
    return guardar_svg(fig, DESTINOS[IDIOMA] / f"{nombre}.svg", decimales=1)


def cuerpo(nombre, puntos=MENOR):
    """Cuerpo en el lienzo para que, ya colocada la figura, mida `puntos`."""
    return puntos / ANCHOS.get(nombre, 1)


# --------------------------------------------------------------------------
# Trazos comunes
# --------------------------------------------------------------------------
def rotulo(ax, x, y, texto, ancho=None, **kw):
    return rotulo_comun(ax, x, y, texto, ancho, **{"fontsize": MENOR, "ha": "center", **kw})


def negrita(ax, x, y, texto, ancho=None, **kw):
    return rotulo(ax, x, y, texto, ancho, **{"fontweight": "bold", "color": ESTRUCTURA, **kw})


def punto(ax):
    """Unidades del lienzo que mide un punto de imprenta."""
    x0, x1 = ax.get_xlim()
    return abs(x1 - x0) / (72 * ANCHO_PULGADAS)


def flecha(ax, puntos, color=ESTRUCTURA, lw=1.5, punta=7.0, z=6, halo=None, **kw):
    """Línea con punta maciza al final; grosor y punta, en puntos de imprenta."""
    e = punto(ax)
    p = [np.array(q, float) for q in puntos]
    u = (p[-1] - p[-2]) / np.hypot(*(p[-1] - p[-2]))
    n = np.array([-u[1], u[0]]) * punta * 0.42 * e
    base = p[-1] - u * punta * e
    if halo:
        poligono(ax, [p[-1], base + n, base - n], halo, z - .02, borde=halo, lw=3)
    poligono(ax, [p[-1], base + n, base - n], color, z + .1)
    p[-1] = p[-1] - u * punta * e * 0.85
    linea(ax, p, color, lw, z, halo=halo, **{"solid_capstyle": "butt", **kw})


def caja(ax, x0, y0, x1, y1, relleno=FONDO, borde=ESTRUCTURA, lw=1.4, z=5, radio=8):
    ax.add_patch(mpatches.FancyBboxPatch(
        (x0, y0), x1 - x0, y1 - y0, boxstyle=f"round,pad=0,rounding_size={radio}",
        facecolor=relleno, edgecolor=borde, lw=lw, zorder=z))


def caja_rotulo(ax, x0, y0, x1, y1, texto, tam=MENOR, margen=12, **kw):
    """Caja con su rótulo centrado, que tiene que caber."""
    caja(ax, x0, y0, x1, y1, **kw)
    rotulo(ax, (x0 + x1) / 2, (y0 + y1) / 2, texto, x1 - x0 - margen, fontsize=tam)


def arco(cx, cy, r, a0, a1, n=60):
    """Arco de `a0` a `a1`, en grados de rumbo: 0 arriba y en sentido horario."""
    a = np.radians(np.linspace(a0, a1, n))
    return np.stack([cx + r * np.sin(a), cy - r * np.cos(a)], 1)


def corona(ax, cx, cy, r0, r1, a0, a1, color, z=4):
    poligono(ax, [*arco(cx, cy, r0, a0, a1), *arco(cx, cy, r1, a1, a0)], color, z)


def reloj(ax, cx, cy, r, aguja, marcas=range(0, 360, 36), relleno=MARINO, z=3):
    """Instrumento sin cifras: a este tamaño no llegarían a 9 pt."""
    disco(ax, cx, cy, r, relleno, z=z)
    for g in marcas:
        linea(ax, [arco(cx, cy, r * .76, g, g, 1)[0], arco(cx, cy, r * .92, g, g, 1)[0]], BLANCO, .8, z + .1)
    linea(ax, [arco(cx, cy, -r * .2, aguja, aguja, 1)[0], arco(cx, cy, r * .68, aguja, aguja, 1)[0]],
          BLANCO, 1.5, z + .2)
    disco(ax, cx, cy, r * .12, BLANCO, z=z + .3)


def tierra(ax, x, y, e=1.0, z=4):
    """Símbolo de masa, con la primera raya en (x, y)."""
    for dy, semi in ((0, 17), (9, 11), (18, 5)):
        linea(ax, [(x - semi * e, y + dy * e), (x + semi * e, y + dy * e)], ESTRUCTURA, 1.6, z)


# --------------------------------------------------------------------------
# Compartidas con otros libros
# --------------------------------------------------------------------------
def compartida(modulo, funcion, nombre):
    def dibuja():
        m = import_module(modulo)
        m.IDIOMA, m.DESTINOS = IDIOMA, DESTINOS
        return getattr(m, funcion)(f"{nombre}.svg")
    return dibuja


# --------------------------------------------------------------------------
# cap01 — Célula
# --------------------------------------------------------------------------
def panel_sandwich():
    n = "08-cap01-estructura-ala"
    fig, ax = lienzo_pixeles((50, 62, 1430, 968))
    pegar_arte(ax, n)
    k = dict(fontsize=cuerpo(n, 10.5))
    rotulo(ax, 292, 252, t("película\nadhesiva", "adhesive\nfilm"), 232, ha="right", **k)
    rotulo(ax, 446, 842, t("revestimiento superior", "upper skin"), 520, ha="left", **k)
    rotulo(ax, 130, 930, t("revestimiento inferior", "lower skin"), 520, ha="left", **k)
    rotulo(ax, 1150, 726, t("núcleo (nido\nde abeja)", "honeycomb\ncore"), 270, ha="left", va="center", **k)
    return guarda(fig, n)


def cabina():
    n = "08-cap01-8-1-2-1-cabina-de-un-planeador"
    fig, ax = lienzo_pixeles((8, 6, 1142, 846))
    pegar_arte(ax, "08-cap01-cabina")
    linea(ax, arco(532.5, 377.5, 15.5, 0, 360), "#E9B93F", 1.9, 3)

    caja(ax, 10, 12, 356, 132, "#FBE6E3", ROJO, 1.6)
    rotulo(ax, 183, 50, t("Apertura de emergencia\nde la cabina", "Emergency\ncanopy opening"), 324,
           fontweight="bold", color=ROJO)
    rotulo(ax, 183, 106, t("Tirar de 16 y 3 hacia atrás", "Pull 16 and 3 backwards"), 324,
           fontweight="bold", color=ROJO)
    leyenda = (("Compensador", "Trim"), ("Aerofrenos", "Airbrakes"), ("Apertura de cabina", "Canopy opening"),
               ("Pedal", "Rudder pedal"), ("Suelta de cable", "Cable release"), ("Palanca", "Control stick"),
               ("Variómetro mecánico", "Mechanical variometer"), ("Aireación", "Ventilation"),
               ("Brújula", "Compass"), ("Ajuste de pedales", "Pedal adjustment"), ("Altímetro", "Altimeter"),
               ("Variómetro eléctrico", "Electric variometer"), ("Radio", "Radio"), ("Tren", "Undercarriage"),
               ("Cinturones", "Harness"), ("Apertura de emergencia", "Emergency opening"),
               ("Micrófono", "Microphone"), ("Anemómetro", "Airspeed indicator"))
    for k, par in enumerate(leyenda):
        y, color = 156 + 30.2 * k, ROJO if k in (2, 15) else TEXTO
        rotulo(ax, 46, y, str(k + 1), ha="right", fontweight="bold", color=color)
        rotulo(ax, 60, y, t(*par), 260, ha="left", color=color)
    for cx, texto in ((82, t("Tren fuera", "Gear down")), (208, t("Tren dentro", "Gear up"))):
        rotulo(ax, cx, 741, texto, 122)

    for k, x, y in ((1, 418, 463), (2, 420, 368), (3, 868, 275), (4, 444, 247), (6, 636, 328), (7, 459, 193),
                    (8, 521, 169), (9, 561, 127), (10, 610, 169), (11, 670, 214), (12, 560, 300), (13, 560, 357),
                    (14, 691, 342), (16, 755, 440), (17, 766, 534), (18, 623, 128)):
        rotulo(ax, x, y, str(k), fontweight="bold", color=ROJO if k in (3, 16) else TEXTO)
    rotulo(ax, 532.5, 378, "5", fontweight="bold")
    rotulo(ax, 565, 516, "15", fontweight="bold", color=BLANCO)
    return guarda(fig, n)


def gancho():
    n = "08-cap01-planeador"
    fig, ax = lienzo_pixeles((2, 2, 1278, 784))
    pegar_arte(ax, "08-cap01-gancho")
    filete(ax, 2, 2, 1278, 784, ANCHOS[n])
    return guarda(fig, n)


# --------------------------------------------------------------------------
# cap03 — Tren
# --------------------------------------------------------------------------
def tren():
    n = "08-cap03-mecanismo-tren"
    fig, ax = lienzo_pixeles((22, 22, 842, 1057))
    pegar_arte(ax, "08-cap03-tren")
    k = dict(tam=cuerpo(n), radio=5, lw=1.2)
    poligono(ax, [(52, 186), (112, 186), (112, 191), (52, 196)], FONDO, 3)
    for caja_, es, en in (
            ((46, 45, 277, 78), "Rueda de punta de ala", "Wingtip wheel"),
            ((40, 137, 190, 192), "Patín metálico\n(de cola)", "Metal skid\n(tail)"),
            ((612, 145, 830, 178), "Rueda principal fija", "Fixed main wheel"),
            ((652, 393, 822, 426), "Patín de morro", "Nose skid"),
            ((629, 454, 776, 509), "Patín de\npunta de ala", "Wingtip\nskid"),
            ((36, 558, 196, 591), "Rueda de morro", "Nose wheel"),
            ((66, 706, 222, 761), "Rueda\nprincipal fija", "Fixed\nmain wheel"),
            ((502, 688, 651, 721), "Rueda de cola", "Tailwheel"),
            ((202, 908, 342, 963), "Rueda de cola\nde giro libre", "Breakaway\ntailwheel"),
            ((640, 827, 806, 883), "Rueda principal\nretráctil", "Retractable\nmain wheel")):
        caja_rotulo(ax, *caja_, t(es, en), **k)
    return guarda(fig, n)


# --------------------------------------------------------------------------
# cap05 — Mandos de vuelo
# --------------------------------------------------------------------------
def aerofreno():
    n = "08-cap05-8-5-3-1-el-aerofreno"
    fig, ax = lienzo_pixeles((3, 60, 1373, 729))
    pegar_arte(ax, "08-cap05-aerofreno")
    for a, b in (((427, 280), (437, 341)), ((442, 281), (452, 343)), ((938, 311), (941, 378)), ((954, 312), (957, 380))):
        linea(ax, [a, b], MARINO, .7, 3)
    filete(ax, 3, 60, 1373, 729)
    return guarda(fig, n)


def flaps():
    n = "08-cap05-8-5-3-2-flaps"
    fig, ax = lienzo_pixeles((8, 4, 1336, 742))
    pegar_arte(ax, "08-cap05-flaps")
    f = dict(lw=1.2, punta=6, halo=FONDO)
    k = dict(fontsize=10.5)
    negrita(ax, 503, 28, t("Compensador", "Trim tab"), 230, ha="right", **k)
    flecha(ax, [(515, 37), (560, 50), (645, 107)], **f)
    flecha(ax, [(515, 37), (560, 50), (744, 107)], **f)
    negrita(ax, 453, 113, t("Timón de\nprofundidad", "Elevator"), 230, ha="right", **k)
    flecha(ax, [(460, 105), (534, 127)], **f)
    negrita(ax, 440, 314, "Flaps", 150, ha="right", color=VERDE_AZULADO, **k)
    flecha(ax, [(451, 335), (517, 431)], VERDE_AZULADO, **f)
    flecha(ax, [(451, 335), (804, 426)], VERDE_AZULADO, **f)
    for x, x0, x1 in ((108, 109, 137), (1236, 1236, 1207)):
        negrita(ax, x, 390, t("Alerón", "Aileron"), 160, **k)
        flecha(ax, [(x0, 407), (x1, 492)], **f)
    for x, x0, x1 in ((383, 378, 327), (970, 967, 1018)):
        negrita(ax, x, 624, t("Aerofreno", "Airbrake"), 200, color=NARANJA_TEXTO, **k)
        flecha(ax, [(x0, 604), (x1, 508)], NARANJA, **f)
    return guarda(fig, n)


def compensador():
    n = "08-cap05-8-5-3-2-el-compensador-trim-tab-en-ingle"
    fig, ax = lienzo_pixeles((3, 3, 1149, 861))
    pegar_arte(ax, "08-cap05-compensador")
    filete(ax, 3, 3, 1149, 861, ANCHOS[n])
    linea(ax, [(638, 446.6), (759, 513.8)], MARINO, 1.7, 3)
    a, b, c, d = (np.array(p, float) for p in ((707, 655), (862, 590), (883, 692), (727, 760)))
    for u, v, color in ((0, .25, "#C8102E"), (.25, .75, "#F1B60F"), (.75, 1, "#C8102E")):
        poligono(ax, [a + (d - a) * u, b + (c - b) * u, b + (c - b) * v, a + (d - a) * v], color, 3)
    return guarda(fig, n)


# --------------------------------------------------------------------------
# cap06 — Instrumentos
# --------------------------------------------------------------------------
def anemometro():
    n = "08-cap06-8-6-4-2-anemometro"
    fig, ax = lienzo_pixeles((258, 108, 916, 764))
    cx, cy, g = 588, 437, lambda v: 7.3 + (v - 160) * 1.455
    menor = dict(fontsize=cuerpo(n), color=BLANCO)
    for x, y in ((308, 180), (870, 180), (311, 701)):
        disco(ax, x, y, 40, ESFERA, MARINO, 1.6, 2)
        for h in ((21, 7), (7, 21)):
            poligono(ax, [(x - h[0], y - h[1]), (x + h[0], y - h[1]), (x + h[0], y + h[1]), (x - h[0], y + h[1])], MARINO, 3)
    disco(ax, 852, 702, 50, MARINO, z=2)
    for a in range(0, 360, 12):
        linea(ax, [arco(852, 702, 43, a, a, 1)[0], arco(852, 702, 48, a, a, 1)[0]], "#8FA5B8", .8, 3)
    disco(ax, 852, 702, 39, ESFERA, z=3)
    disco(ax, cx, cy, 320, ESFERA, MARINO, 1.8, 3)
    disco(ax, cx, cy, 306, ESFERA, MARINO, 1.8, 3.1)
    for r0, r1, v0, v1, color in ((274, 290, 89, 180, "#1FA36F"), (274, 290, 180, 250, "#ECA034"),
                                  (258, 271, 61, 150, BLANCO)):
        corona(ax, cx, cy, r0, r1, g(v0), g(v1), color, 4)
    corona(ax, cx, cy, 262, 292, g(249.4), g(251.4), "#E0301E", 4.4)
    for v in range(30, 271, 5):
        largo = 26 if v % 20 == 0 else 14
        linea(ax, [arco(cx, cy, 290 - largo, g(v), g(v), 1)[0], arco(cx, cy, 290, g(v), g(v), 1)[0]], BLANCO, 1.1, 4.2)
    for v in range(40, 261, 20):
        x, y = arco(cx, cy, 224 if v not in (40, 260) else 232, g(v), g(v), 1)[0]
        negrita(ax, x, y, str(v), color=BLANCO, fontsize=cuerpo(n, 11.5))
    x, y = arco(cx, cy, 262, 180, 180, 1)[0]
    rotulo(ax, x + 6, y, "km/h", **menor)
    # Triángulo amarillo, línea azul, W-1 y W-2, y aguja roja.
    for v, color in ((100, "#F5B731"), (170, BLANCO), (195, BLANCO)):
        p = g(v)
        fuera, dentro = (294, 270) if v == 100 else (290, 266)
        poligono(ax, [arco(cx, cy, fuera, p - 2.6, p - 2.6, 1)[0], arco(cx, cy, fuera, p + 2.6, p + 2.6, 1)[0],
                      arco(cx, cy, dentro, p, p, 1)[0]], color, 5, MARINO, .8)
    corona(ax, cx, cy, 266, 294, g(94.4), g(95.8), "#3E9BE0", 5)
    for v, r, texto in ((172, 246, "W-1"), (192.5, 236, "W-2")):
        x, y = arco(cx, cy, r, g(v), g(v), 1)[0]
        rotulo(ax, x, y, texto, **menor)
    p = g(130)
    poligono(ax, [arco(cx, cy, 202, p - 2.6, p - 2.6, 1)[0], arco(cx, cy, 250, p - 2.1, p - 2.1, 1)[0],
                  arco(cx, cy, 276, p, p, 1)[0], arco(cx, cy, 250, p + 2.1, p + 2.1, 1)[0],
                  arco(cx, cy, 202, p + 2.6, p + 2.6, 1)[0]], "#E0461E", 6, MARINO, .8)
    # Centro: temperatura, altitud, presión de referencia y velocidad vertical.
    disco(ax, cx, cy, 200, "#3B5B77", MARINO, 1.6, 4.5)
    k = dict(color=BLANCO, zorder=8)
    rotulo(ax, cx, 288, "27", fontsize=cuerpo(n, 19), **k)
    rotulo(ax, cx, 326, "OAT °C", **menor)
    marco = [(438, 400), (584, 400), (584, 362), (596, 350), (716, 350), (738, 372), (746, 446), (738, 520), (716, 542),
             (596, 542), (584, 530), (584, 490), (438, 490), (426, 478), (426, 412)]
    poligono(ax, marco, "#2C4A66", 5, BLANCO, 1.5)
    for x, y, texto in ((474, 446, "1"), (548, 446, "9"), (622, 446, "6"), (684, 446, "0"), (622, 380, "7"),
                        (684, 380, "0"), (622, 512, "5"), (684, 512, "0")):
        rotulo(ax, x, y, texto, fontsize=cuerpo(n, 20), **k)
    for x in (653, 712):
        linea(ax, [(x, 352), (x, 540)], MARINO, 1.1, 6)
    for y in range(376, 520, 14):
        linea(ax, [(728, y), (738, y)], BLANCO, .8, 6)
    poligono(ax, [(724, 446), (742, 436), (742, 456)], BLANCO, 7)
    rotulo(ax, 505, 518, "1007 mbar", 160, **menor)
    rotulo(ax, 574, 578, t("−5,95", "−5.95"), fontsize=cuerpo(n, 17), **k)
    rotulo(ax, 580, 614, "Vario m/s", **menor)
    # Arco del variómetro: 0 a las tres y de 0 a 5 m/s de descenso, en magenta.
    linea(ax, arco(cx, cy, 193, 46, 134), BLANCO, 1.2, 6)
    for a in range(46, 135, 11):
        linea(ax, [arco(cx, cy, 182, a, a, 1)[0], arco(cx, cy, 193, a, a, 1)[0]], BLANCO, .9, 6)
    corona(ax, cx, cy, 174, 190, 90, 134, "#A53AA0", 5.8)
    return guarda(fig, n)


def variometro():
    n = "08-cap06-un-sistema-de-variometro-de-energia-tota"
    fig, ax = lienzo_pixeles((2, 4, 1406, 700))
    pegar_arte(ax, "08-cap06-variometro")
    filete(ax, 2, 4, 1406, 700)
    f = dict(lw=1.4, punta=6.5, halo=FONDO)
    k = dict(radio=2)
    caja_rotulo(ax, 14, 104, 184, 154, t("Tubo pitot", "Pitot tube"), **k)
    flecha(ax, [(95, 154), (95, 206)], **f)
    caja_rotulo(ax, 112, 26, 392, 76, t("Botella de capacidad", "Capacity bottle"), **k)
    flecha(ax, [(244, 76), (238, 150), (226, 185)], **f)
    caja_rotulo(ax, 416, 60, 706, 110, t("Variómetro con audio", "Variometer with audio"), **k)
    flecha(ax, [(440, 110), (368, 184)], **f)
    caja_rotulo(ax, 6, 352, 202, 402, t("Toma estática", "Static source"), **k)
    flecha(ax, [(170, 352), (175, 318)], **f)
    caja_rotulo(ax, 24, 432, 262, 482, t("Anemómetro", "Airspeed indicator"), **k)
    flecha(ax, [(206, 432), (252, 288)], **f)
    caja_rotulo(ax, 130, 520, 296, 570, t("Altímetro", "Altimeter"), **k)
    flecha(ax, [(278, 520), (289, 274)], **f)
    caja_rotulo(ax, 616, 574, 874, 662, t("Tubería a la sonda\nde energía total", "Tube to the total\nenergy probe"), **k)
    flecha(ax, [(716, 574), (742, 394)], **f)
    caja_rotulo(ax, 886, 142, 1204, 340, t(
        "Sonda de energía total:\nsustituye a la toma\nestática del variómetro\n(presión estática\nmenos dinámica)",
        "Total energy probe:\nreplaces the static\nsource of the variometer\n(static pressure minus\ndynamic pressure)"), **k)
    flecha(ax, [(1181, 142), (1181, 128)], **f)

    # Esfera: 0 a las nueve y ±10 m/s a 70° de él.
    cx, cy, r, g = 449, 527, 106, lambda v: 270 + 7 * v
    caja(ax, 322, 393, 577, 661, radio=16, lw=1.8, z=5)
    for x in (350, 547):
        for y in (417, 635):
            disco(ax, x, y, 10, "#7091A3", MARINO, 1, 6)
            linea(ax, [(x - 5, y), (x + 5, y)], MARINO, 1.2, 6.1)
            linea(ax, [(x, y - 5), (x, y + 5)], MARINO, 1.2, 6.1)
    disco(ax, cx, cy, 123, "#517489", MARINO, 1.4, 6)
    disco(ax, cx, cy, 112, FONDO, MARINO, 1.2, 6.1)
    corona(ax, cx, cy, 94, 110, g(0), g(10), VERDE_AZULADO, 6.2)
    corona(ax, cx, cy, 94, 110, g(-10), g(0), "#E8862A", 6.2)
    for v in range(-10, 11):
        linea(ax, [arco(cx, cy, 86 if v % 5 == 0 else 97, g(v), g(v), 1)[0], arco(cx, cy, 110, g(v), g(v), 1)[0]],
              MARINO, 1.3 if v % 5 == 0 else .8, 6.4)
    for v in (-10, -5, 0, 5, 10):
        x, y = arco(cx, cy, 64, g(v), g(v), 1)[0]
        negrita(ax, x + (6 if v else -3), y, f"{'+' if v > 0 else '−' if v else ''}{abs(v)}",
                color=VERDE_AZULADO if v > 0 else NARANJA_TEXTO if v else MARINO)
    rotulo(ax, 514, 482, "m/s")
    poligono(ax, [(404, 527), (449, 521), (478, 524), (478, 530), (449, 533)], MARINO, 7)
    disco(ax, cx, cy, 9, "#7091A3", MARINO, 1.2, 7.1)
    return guarda(fig, n)


def _flarm(ax, x0, y0, x1, y1, detalle):
    """Visor de tráfico: luces de estado, rosa de ocho rumbos y «encima/debajo»."""
    e = (x1 - x0) / 489
    q = lambda x, y: (x0 + (x - 640) * e, y0 + (y - 82) * e)
    luz = lambda x, y, color, r=11: disco(ax, *q(x, y), r * e, color, HOJA, 1.2 if detalle else 0, 7)
    caja(ax, x0, y0, x1, y1, MARINO, MARINO, 1.2, 6, 14 * e)
    if detalle:
        caja(ax, *q(647, 89), *q(1121, 377), MARINO, HOJA, 1.2, 6.1, 10)
    verde, rojo = "#2BB07C", "#F0402C"
    for k in range(8):
        a = k * 45 - 45
        x, y = 1006 + 88 * sin(radians(a)), 230 - 100 * cos(radians(a))
        dentro = (1006 + 42 * sin(radians(a)), 230 - 46 * cos(radians(a)))
        linea(ax, [q(*dentro), q(x, y)], HOJA, 1.2 if detalle else .5, 6.5)
        luz(x, y, rojo if k == 0 else HOJA, 13 if k == 0 else 11)
    for y in (210, 250, 290, 330):
        luz(677, y, verde)
    luz(900, 117, HOJA)
    luz(908, 352, rojo, 13)
    silueta = [(1006, 176), (999, 188), (997, 216), (944, 222), (944, 233), (998, 238), (1001, 282), (988, 288),
               (988, 296), (1024, 296), (1024, 288), (1011, 282), (1014, 238), (1068, 233), (1068, 222), (1015, 216),
               (1013, 188)]
    poligono(ax, [q(*p) for p in silueta], MARINO if detalle else HOJA, 6.8, HOJA, 1.3 if detalle else 0)
    caja(ax, *q(782, 203), *q(868, 295), MARINO, HOJA, 1.2 if detalle else .5, 6.3, 7 * e)
    if detalle:
        k = dict(color=HOJA, zorder=8)
        negrita(ax, 664, 141, "FLARM", 170, ha="left", **{**k, "fontsize": 15})
        for y, texto in ((210, "RX"), (250, "TX"), (290, "GPS"), (330, "Power")):
            rotulo(ax, 699, y, texto, 80, ha="left", **k)
        rotulo(ax, 825, 249, t("Modo", "Mode"), 80, **k)
        rotulo(ax, 882, 117, t("encima", "above"), 90, ha="right", **k)
        rotulo(ax, 888, 352, t("debajo", "below"), 90, ha="right", **k)


def flarm():
    n = "08-cap06-4-2-ver-y-evitar"
    fig, ax = lienzo_pixeles((4, 74, 1136, 792))
    pegar_arte(ax, "08-cap06-flarm")
    pegar_pieza(ax, "08-cap06-veleros", (88, 284, 146, 314), (117, 299), 1.3, relleno=HOJA)
    pegar_pieza(ax, "08-cap06-veleros", (822, 568, 926, 610), (877, 588), 1.2, relleno=HOJA)
    # El lanilla de la cúpula.
    linea(ax, [(237, 100), (262, 122), (300, 160), (345, 207)], MARINO, 2.2, 3)
    linea(ax, [(237, 100), (262, 122), (300, 160), (345, 207)], HOJA, 1.0, 3.1)
    reloj(ax, 268, 470, 36, 270, (0, 45, 90, 135, 180, 225, 270, 315))
    for lado in (-1, 1):
        poligono(ax, [(268 + lado * 5, 480), (268 + lado * 24, 477), (268 + lado * 23, 488), (268 + lado * 5, 491)], HOJA, 4)
    reloj(ax, 380, 498, 50, 292)
    corona(ax, 380, 498, 45, 49, 268, 312, "#2BB07C", 3.4)
    corona(ax, 380, 498, 45, 49, 222, 268, "#ECA034", 3.4)
    reloj(ax, 264, 568, 39, 278)
    reloj(ax, 371, 598, 40, 42)
    reloj(ax, 483, 620, 39, 4, range(0, 360, 30))
    disco(ax, 310, 664, 27, MARINO, z=3)
    caja(ax, 295, 655, 326, 673, "#A9C2A0", MARINO, .6, 3.2, 2)
    # Radio, con el visor apagado.
    caja(ax, 268, 706, 336, 728, MARINO, "#8FA0AE", .8, 3.2, 3)
    for x, y, r in ((276, 752, 10), (306, 760, 13), (332, 754, 9)):
        disco(ax, x, y, r, "#5B7283", MARINO, 1, 3.2)
    poligono(ax, [(369, 386), (452, 397), (446, 440), (365, 426)], FONDO, 3.9)
    _flarm(ax, 366, 386, 452, 438, False)
    caja(ax, 359, 364, 468, 459, "none", VERDE_AZULADO, 2.6, 8, 1)
    flecha(ax, [(470, 410), (636, 376)], VERDE_AZULADO, 3.0, 12, 8, halo=FONDO)
    _flarm(ax, 640, 82, 1129, 384, True)
    for x, y, r in ((128, 300, 55), (879, 586, 96)):
        disco(ax, x, y, r, "none", "#C5281C", 2.6, 8)
    return guarda(fig, n)


# --------------------------------------------------------------------------
# cap07 — Conectores de mandos
# --------------------------------------------------------------------------
def conectores():
    n = "08-cap07-conectores-mandos"
    fig, ax = lienzo_pixeles((90, 2, 1140, 752))
    pegar_arte(ax, "08-cap07-conectores")
    # La señal de que la rótula ha entrado del todo es el pistón que asoma tras ella: está
    # en «Correcto» y falta en «Incorrecto». Por fuera, la rótula se ve igual en los dos.
    f = dict(lw=1.3)
    k = dict(fontsize=12, fontweight="bold")
    rotulo(ax, 170, 190, t("Correcto", "Correct"), 220, ha="left", color=VERDE_AZULADO, **k)
    linea(ax, [(170, 214), (326, 214), (440, 290)], VERDE_AZULADO, z=6, **f)
    rotulo(ax, 962, 130, t("Incorrecto", "Incorrect"), 176, ha="left", color=NARANJA_TEXTO, **k)
    linea(ax, [(1118, 152), (963, 152), (884, 102)], NARANJA, z=6, **f)
    rotulo(ax, 250, 519, t("Cerrado", "Closed"), 160, ha="right", color=MARINO, **k)
    poligono(ax, [(266, 523), (333, 523), (333, 505), (368, 542), (333, 578), (333, 560), (266, 560)], MARINO, 5)
    rotulo(ax, 652, 681, t("Orificio de inspección", "Inspection hole"), 330, ha="left", color=MARINO, **k)
    linea(ax, [(966, 705), (640, 705), (536, 585)], MARINO, z=6, **f)
    disco(ax, 531, 580, 7, BLANCO, MARINO, 1.4, 6)
    return guarda(fig, n)


# --------------------------------------------------------------------------
# cap08 — Documentos
# --------------------------------------------------------------------------
def documentos():
    n = "08-cap08-documentos-bordo"
    fig, ax = lienzo_pixeles((0, 0, 1240, 790))
    azul = "#456881"
    caja(ax, 8, 8, 826, 782, azul, MARINO, 2, 1, 26)
    for x0, y0, x1, y1 in ((20, 20, 814, 770),):
        ax.add_patch(mpatches.FancyBboxPatch((x0, y0), x1 - x0, y1 - y0, boxstyle="round,pad=0,rounding_size=18",
                                             facecolor="none", edgecolor="#C6D7E3", lw=.9, ls=(0, (4, 3)), zorder=1.1))
    k = dict(fontsize=10.5)
    for x0, x1, titulo in ((34, 402, t("A bordo", "On board")), (416, 800, t("En el aeródromo", "At the aerodrome"))):
        caja(ax, x0, 34, x1, 756, FONDO, FONDO, 1, 1.5, 14)
        caja(ax, x0 + 8, 42, x1 - 8, 96, MARINO, MARINO, 1, 2, 10)
        rotulo(ax, (x0 + x1) / 2, 69, titulo, x1 - x0 - 30, color=BLANCO, fontweight="bold", fontsize=14)
    icono = lambda zona, x, y, e: pegar_pieza(ax, "08-cap08-iconos", zona, (x, y), e, z=4)

    for y0, y1 in ((108, 324), (336, 532), (544, 748)):
        caja(ax, 44, y0, 392, y1, FONDO, MARINO, 1.4, 2, 10)
    icono((184, 232, 298, 370), 102, 216, .84)
    negrita(ax, 158, 188, t("Manual de\nvuelo (AFM)", "Flight manual\n(AFM)"), 230, ha="left", fontsize=11.5)
    rotulo(ax, 158, 250, "ASG 29 E", 206, ha="left", **k)
    icono((172, 434, 290, 538), 102, 434, .84)
    negrita(ax, 158, 434, t("Cartas\naeronáuticas\nactualizadas", "Current\naeronautical\ncharts"), 230, ha="left", fontsize=11.5)
    icono((182, 594, 284, 724), 102, 646, .84)
    negrita(ax, 158, 646, t("Información\nsobre señales de\ninterceptación", "Information\non interception\nsignals"),
            230, ha="left", fontsize=11.5)

    alto, sep = 119, 11.25
    y = [108 + (alto + sep) * i for i in range(5)]
    for v in y:
        caja(ax, 426, v, 790, v + alto, FONDO, MARINO, 1.4, 2, 10)
    negrita(ax, 444, y[0] + 30, "CofA", ha="left", fontsize=14)
    rotulo(ax, 444, y[0] + 82, t("Certificado de\naeronavegabilidad", "Certificate of\nairworthiness"), 250, ha="left", **k)
    icono((712, 212, 794, 304), 738, y[0] + 58, 1)
    negrita(ax, 444, y[1] + 30, "ARC", ha="left", fontsize=14)
    rotulo(ax, 444, y[1] + 82, t("Certificado de revisión de\nla aeronavegabilidad",
                                 "Airworthiness review\ncertificate"), 336, ha="left", **k)
    caja(ax, 668, y[1] + 12, 776, y[1] + 48, "#DFF0EA", VERDE_AZULADO, 1.4, 3, 8)
    rotulo(ax, 722, y[1] + 30, t("Válido", "Valid"), 98, color=VERDE_AZULADO, fontweight="bold", **k)
    negrita(ax, 444, y[2] + alto / 2, t("Certificado\nde matrícula", "Certificate of\nregistration"), 190, ha="left", fontsize=11.5)
    for u, v, color in ((0, .25, "#C8102E"), (.25, .75, "#F1B60F"), (.75, 1, "#C8102E")):
        poligono(ax, [(726, y[2] + 14 + 38 * u), (780, y[2] + 14 + 38 * u), (780, y[2] + 14 + 38 * v),
                      (726, y[2] + 14 + 38 * v)], color, 3)
    ax.add_patch(mpatches.Rectangle((726, y[2] + 14), 54, 38, facecolor="none", edgecolor=MARINO, lw=.9, zorder=3.1))
    caja(ax, 636, y[2] + 62, 780, y[2] + 106, FONDO, MARINO, 1.3, 3, 8)
    negrita(ax, 708, y[2] + 84, "EC-GLI", 134, fontsize=13)
    icono((508, 560, 582, 640), 472, y[3] + alto / 2, 1)
    negrita(ax, 514, y[3] + alto / 2, t("Seguro de\nresponsabilidad civil", "Third-party liability\ninsurance"),
            272, ha="left", fontsize=11.2)
    icono((514, 660, 582, 742), 472, y[4] + alto / 2, 1)
    negrita(ax, 514, y[4] + alto / 2, t("Licencia de\nestación de radio", "Radio station\nlicence"), 272, ha="left", fontsize=11.2)

    caja(ax, 846, 8, 1232, 782, "#DDE6E8", MARINO, 2, 1, 22)
    caja(ax, 992, 22, 1086, 42, FONDO, MARINO, 1.4, 2, 9)
    caja(ax, 860, 58, 1218, 768, FONDO, MARINO, 1.6, 2, 10)
    caja(ax, 860, 58, 1218, 122, MARINO, MARINO, 1.6, 2.1, 10)
    rotulo(ax, 1039, 90, t("Lista de chequeo prevuelo", "Pre-flight checklist"), 346, color=BLANCO, fontweight="bold", fontsize=11.2)
    puntos = (("Documentación a bordo", "Documents on board"), ("Mandos", "Controls"), ("Instrumentos", "Instruments"),
              ("Cinturones y arneses", "Straps and harnesses"), ("Superficies de control", "Control surfaces"),
              ("Tren de aterrizaje", "Undercarriage"), ("Gancho de remolque", "Towhook"),
              ("Toma estática y pitot", "Static source and pitot"), ("Altímetro ajustado", "Altimeter set"),
              ("Compensador", "Trim"), ("Flaps, si los lleva", "Flaps, if fitted"), ("Viento y pista", "Wind and runway"))
    for i, par in enumerate(puntos):
        yy = 156 + 52.4 * i
        caja(ax, 880, yy - 13, 906, yy + 13, FONDO, MARINO, 1.4, 3, 4)
        rotulo(ax, 922, yy, t(*par), 292, ha="left", **k)
    return guarda(fig, n)


# --------------------------------------------------------------------------
# cap09 — Ciclo de la aeronavegabilidad
# --------------------------------------------------------------------------
def ciclo():
    n = "08-cap09-ciclo-mantenimiento"
    fig, ax = lienzo_pixeles((0, 0, 1000, 980))
    c, R = np.array([500, 445]), 345
    nodo = lambda a: c + R * np.array([cos(radians(a)), -sin(radians(a))])
    cofa, tareas, arc = nodo(150), nodo(30), nodo(270)
    # Flechas del ciclo, de un nodo al siguiente y en sentido horario.
    for a0, a1 in ((-34, 24), (86, 144), (206, 264)):
        ancho, r = 27, 372
        corona(ax, *c, r - ancho, r + ancho, a0, a1 - 9, MARINO, 2)
        p = arco(*c, r, a1 - 9.4, a1 + 5, 2)
        poligono(ax, [arco(*c, r - 58, a1 - 9.4, a1 - 9.4, 1)[0], p[1], arco(*c, r + 58, a1 - 9.4, a1 - 9.4, 1)[0]], MARINO, 2.1)
    for p, color in ((cofa, VERDE_AZULADO), (tareas, "#E8862A"), (arc, VERDE_AZULADO)):
        disco(ax, *p, 178, FONDO, MARINO, 1.4, 3)
        disco(ax, *p, 164, color, MARINO, 1.4, 3.1)
        disco(ax, *p, 149, FONDO, MARINO, 1.4, 3.2)
    k = dict(fontsize=cuerpo(n), linespacing=1.12)
    m = dict(fontsize=cuerpo(n, 10), linespacing=1.12)
    icono = lambda zona, p, e: pegar_pieza(ax, "08-cap09-iconos", zona, p, e, z=5)
    # En el centro, el programa que gobierna todo lo demás.
    for a in (150, 30, 270):
        linea(ax, [c, nodo(a)], MARINO, 3, 2.5)
    disco(ax, *c, 130, FONDO, MARINO, 1.4, 3)
    disco(ax, *c, 120, ACERO, MARINO, 1.4, 3.1)
    disco(ax, *c, 105, FONDO, MARINO, 1.4, 3.2)
    icono((464, 408, 554, 494), c + (0, -66), .6)
    negrita(ax, *(c + (0, -16)), "AMP", 170, fontsize=cuerpo(n, 15))
    rotulo(ax, *(c + (0, 38)), t("programa de\nmantenimiento", "maintenance\nprogramme"), 180, **k)
    rotulo(ax, 296, 592, t("planificación\ncontinua", "continuous\nplanning"), 190, color=ACERO, fontweight="bold", **k)
    icono((108, 228, 310, 354), cofa + (0, -78), .82)
    negrita(ax, *(cofa + (0, 24)), t("Validez del\ncertificado de\naeronavegabilidad", "Validity of the\ncertificate of\nairworthiness"), 270, **m)
    rotulo(ax, *(cofa + (0, 92)), t("CofA en vigor", "CofA valid"), 215, color=VERDE_AZULADO, fontweight="bold", **k)
    icono((704, 234, 894, 346), tareas + (0, -84), .82)
    negrita(ax, *(tareas + (0, -8)), t("Tareas de\nmantenimiento", "Maintenance\ntasks"), 270, **m)
    rotulo(ax, *(tareas + (0, 74)), t("inspecciones\nreparaciones\nsustituciones", "inspections\nrepairs\nreplacements"), 230, **k)
    icono((448, 750, 588, 860), arc + (0, -76), .82)
    negrita(ax, *(arc + (0, 14)), t("Emisión del\nARC anual", "Issue of the\nannual ARC"), 270, **m)
    caja(ax, arc[0] - 104, arc[1] + 62, arc[0] + 104, arc[1] + 102, VERDE_AZULADO, VERDE_AZULADO, 1, 5, 18)
    rotulo(ax, arc[0], arc[1] + 82, t("+ dos prórrogas", "+ two extensions"), 196, color=BLANCO, fontweight="bold", **k)
    return guarda(fig, n)


# --------------------------------------------------------------------------
# cap10 y cap11 — Motor y lastre
# --------------------------------------------------------------------------
def motor():
    n = "08-cap10-motor-retractil"
    fig, ax = lienzo_pixeles((3, 3, 1789, 569))
    pegar_arte(ax, "08-cap10-motor")
    filete(ax, 3, 3, 1789, 569)
    return guarda(fig, n)


def lastre():
    n = "08-cap11-lastre-agua"
    fig, ax = lienzo_pixeles((9, 3, 1616, 599))
    pegar_arte(ax, "08-cap11-lastre")
    k = dict(fontsize=12, fontweight="bold", color=BLANCO)
    for x0, x1, color, texto in ((226, 597, NARANJA_TEXTO, t("Válvula cerrada", "Valve closed")),
                                 (1031, 1402, "#0E6F63", t("Válvula abierta", "Valve open"))):
        caja(ax, x0, 520, x1, 586, color, MARINO, 1.6, 5, 4)
        rotulo(ax, (x0 + x1) / 2, 553, texto, 340, **k)
    return guarda(fig, n)


# --------------------------------------------------------------------------
# cap12 — Esquema eléctrico
# --------------------------------------------------------------------------
def electrico():
    n = "08-cap12-sistema-electrico"
    fig, ax = lienzo_pixeles((40, 168, 1010, 1000))
    pegar_arte(ax, "08-cap12-esquema")
    pegar_arte(ax, "08-cap12-velero", (0, 0, 1024, 1024), (0, 56))
    b = dict(ha="left", fontsize=10)
    negrita(ax, 455, 194, t("Bus de distribución (+)", "Distribution bus (+)"), 320, fontsize=10.5)
    for x in (370, 594, 832):
        rotulo(ax, x, 288, t("Fusible\n(1 equipo)", "Fuse\n(1 item)"), 118, **b)
    negrita(ax, 148, 362, t("Interruptor\nmaestro", "Master\nswitch"), 132, **b)
    negrita(ax, 144, 570, t("Fusible\nprincipal", "Main\nfuse"), 132, **b)
    for x, texto in ((378, t("Variómetro", "Variometer")), (571, "GPS"), (832, "Radio")):
        negrita(ax, x, 492, texto, 150, fontsize=10.5)
    rotulo(ax, 109, 329, "ON", 50, color=BLANCO, fontweight="bold", fontsize=9)
    rotulo(ax, 109, 398, "OFF", 50, color=BLANCO, fontweight="bold", fontsize=9)
    # Pantallas, sin frecuencias ni altitudes inventadas.
    reloj(ax, 355, 407, 54, 270, range(180, 361, 18))
    for p in ([(508, 432), (548, 408), (590, 424), (634, 386)], [(520, 364), (536, 396), (532, 452)],
              [(600, 452), (612, 404), (596, 366)]):
        linea(ax, p, "#7E96A4", 1.1, 3)
    linea(ax, [(516, 446), (552, 424), (571, 409), (606, 380)], NARANJA, 1.6, 3.1)
    poligono(ax, [(571, 394), (565, 421), (571, 415), (577, 421)], MARINO, 3.4)
    # El variómetro también tiene su masa, y el borne negativo cierra el circuito.
    linea(ax, [(300, 470), (300, 514)], MARINO, 2.6, 3)
    tierra(ax, 300, 515)
    linea(ax, [(204, 758), (204, 738), (262, 738), (262, 776)], MARINO, 2.6, 3)
    tierra(ax, 262, 777)
    negrita(ax, 109, 800, "+", color=BLANCO, fontsize=15)
    negrita(ax, 204, 798, "−", color=BLANCO, fontsize=15)
    negrita(ax, 156, 838, t("Batería", "Battery"), 140, color=BLANCO, fontsize=11.5)
    f = dict(lw=1.4, punta=7, halo=FONDO)
    negrita(ax, 1000, 566, t("Batería, detrás del asiento", "Battery, behind the seat"), 330, ha="right", fontsize=10)
    flecha(ax, [(866, 582), (866, 650)], **f)
    negrita(ax, 1000, 946, t("Mazo de cables\nhacia el tablero", "Wiring loom\nto the panel"), 230, ha="right", fontsize=10)
    flecha(ax, [(862, 945), (780, 941), (734, 924), (706, 894)], **f)
    return guarda(fig, n)


# --------------------------------------------------------------------------
# cap14 — Equipo de emergencia
# --------------------------------------------------------------------------
def mensajero():
    n = "08-cap14-1-11-2-equipos-de-emergencia-a-bordo"
    fig, ax = lienzo_pixeles((144, 18, 1012, 846))
    pegar_arte(ax, "08-cap14-mensajero")
    c = cuerpo(n, 9.2)
    k = dict(fontsize=c)
    iz = dict(ha="left", **k)
    mensajes, seguimiento = t("Mensajes", "Messages"), t("Seguimiento", "Tracking")
    # Aparato.
    rotulo(ax, 300, 315, mensajes, 138, color=BLANCO, **iz)
    rotulo(ax, 300, 351, seguimiento, 146, **iz)
    rotulo(ax, 300, 386, "S.O.S.", 146, **iz)
    rotulo(ax, 300, 421, t("Ajustes", "Settings"), 146, **iz)
    disco(ax, 267, 386, 6, NARANJA, z=4)
    for r in (11, 17):
        for a in (90, 270):
            linea(ax, arco(267, 386, r, a - 38, a + 38), NARANJA, 1.4, 4)
    rotulo(ax, 439, 562, "S.O.S.", 74, color=BLANCO, fontweight="bold", **k)
    for y, x0, paso, letras in ((614, 206, 29.1, "QWERTYUIOP"), (653, 206, 29.1, t("ASDFGHJKLÑ", "ASDFGHJKL")),
                                (691, 214, 33, "ZXCVBNM")):
        for i, letra in enumerate(letras):
            rotulo(ax, x0 + paso * i, y, letra, 26, color=BLANCO, **k)
    rotulo(ax, 240, 731, "123", 50, color=BLANCO, **k)
    # Teléfono.
    poligono(ax, [(896, 56), (968, 56), (968, 80), (896, 80)], "#456B85", 3)
    for i in range(4):
        poligono(ax, [(900 + 6 * i, 75), (904 + 6 * i, 75), (904 + 6 * i, 71 - 4 * i), (900 + 6 * i, 71 - 4 * i)], BLANCO, 3.1)
    caja(ax, 933, 61, 960, 75, BLANCO, BLANCO, 1, 3.1, 3)
    rotulo(ax, 696, 124, t("Seguridad y\ncomunicación", "Safety and\nmessaging"), 230, ha="left", color=BLANCO,
           fontweight="bold", fontsize=cuerpo(n, 10.5))
    rotulo(ax, 680, 221, mensajes, 108, color=BLANCO, **k)
    rotulo(ax, 805, 221, seguimiento, 118, **k)
    rotulo(ax, 926, 221, "S.O.S.", 100, color=BLANCO, fontweight="bold", **k)
    rotulo(ax, 671, 275, mensajes, 200, fontweight="bold", **iz)
    rotulo(ax, 650, 319, t("Todo bien, en ruta.", "All well, on course."), 234, **iz)
    rotulo(ax, 704, 364, t("Recibido. Avisa al llegar.", "Got it. Tell us on landing."), 258, **iz)
    rotulo(ax, 644, 413, t("Escribe un mensaje…", "Write a message…"), 268, color="#52687A", **iz)
    caja(ax, 927, 398, 969, 427, "#456B85", "#456B85", 1, 4, 6)
    poligono(ax, [(938, 413), (961, 403), (953, 423), (949, 415)], BLANCO, 5)
    rotulo(ax, 672, 464, seguimiento, 200, fontweight="bold", **iz)
    ruta = [(673, 597), (697, 591), (720, 578), (745, 567), (780, 570), (806, 562), (827, 551), (850, 547), (873, 541), (896, 527)]
    linea(ax, ruta, "#456B85", 2.2, 4, halo=HOJA)
    for i, r in ((0, 8), (2, 5), (4, 5), (6, 5), (8, 5)):
        disco(ax, *ruta[i], r, "#456B85", HOJA, 1.1, 4.2)
    rotulo(ax, 666, 657, t("Seguimiento activo", "Tracking active"), 270, fontweight="bold", **iz)
    rotulo(ax, 786, 725, "S.O.S.", 150, ha="left", color=BLANCO, fontweight="bold", fontsize=cuerpo(n, 13))
    rotulo(ax, 800, 757, t("Enviar alerta de emergencia", "Send emergency alert"), 336, color=BLANCO, **k)
    return guarda(fig, n)


def oxigeno():
    n = "08-cap14-sistema-de-demanda-de-pulso-electronico"
    fig, ax = lienzo_pixeles((0, 22, 1012, 996))
    pegar_arte(ax, "08-cap14-oxigeno")
    k = dict(fontsize=cuerpo(n, 10), linespacing=1.12)
    rotulo(ax, 184, t(98, 84), t("Regulador y\nmanómetro", "Regulator\nand pressure\ngauge"), 192, ha="right", **k)
    rotulo(ax, 84, 306, t("Botella de\noxígeno", "Oxygen\ncylinder"), 164, **k)
    rotulo(ax, 456, 246, t("Manguera\nde conexión", "Supply\nhose"), 230, ha="left", **k)
    rotulo(ax, 950, 304, t("Cánula\nnasal", "Nasal\ncannula"), 118, **k)
    rotulo(ax, 176, 924, t("Funda", "Cover"), 160, ha="right", **k)
    negrita(ax, 518, 684, "EDS", 100, color=BLANCO, fontsize=cuerpo(n, 12))
    # Manómetro: el final de la escala, en rojo.
    for a0, a1, color in ((-62, -8, VERDE_AZULADO), (-8, 34, "#E8862A"), (34, 66, "#C5281C")):
        corona(ax, 266, 184, 17, 26, a0, a1, color, 3)
    linea(ax, [(252, 198), (278, 172)], MARINO, 1.6, 3.1)
    disco(ax, 266, 184, 4, MARINO, z=3.2)
    # Etiqueta: rombo amarillo de comburente, llama sobre círculo.
    x, y = 265, 452
    poligono(ax, [(x, y - 48), (x + 48, y), (x, y + 48), (x - 48, y)], "#FFD100", 4, MARINO, 1.3)
    llama = [(0, -30), (7, -19), (15, -10), (13, 3), (4, 9), (6, 0), (0, -6), (-5, 2), (-3, 9), (-13, 4), (-15, -7), (-7, -12)]
    poligono(ax, [(x + a, y + b) for a, b in llama], "#111111", 5)
    disco(ax, x, y + 17, 7, "none", "#111111", 1.7, 5)
    negrita(ax, 265, 524, t("OXÍGENO", "OXYGEN"), 118, fontsize=cuerpo(n, 9), color=TEXTO)
    return guarda(fig, n)


def supervivencia():
    n = "08-cap14-equipo-supervivencia"
    fig, ax = lienzo_pixeles((38, 232, 1232, 1228))
    pegar_arte(ax, "08-cap14-supervivencia")
    k = dict(fontsize=cuerpo(n, 10.5), linespacing=1.12)
    for x, y, es, en, ancho in (
            (182, 350, "Baliza PLB", "PLB", 260), (1086, 384, "Botella\nde agua", "Water\nbottle", 270),
            (128, 784, "Espejo de\nseñales", "Signal\nmirror", 170), (1148, 784, "Primeros\nauxilios", "First-aid\nkit", 165),
            (602, 912, "Manta térmica", "Thermal blanket", 330), (312, 1190, "Silbato", "Whistle", 280),
            (594, 1190, "Teléfono móvil", "Mobile phone", 280), (884, 1190, "Batería externa", "Power bank", 290)):
        rotulo(ax, x, y, t(es, en), ancho, **k)
    negrita(ax, 321, 588, "PLB", 70, fontsize=cuerpo(n, 9.5))
    return guarda(fig, n)


FIGURAS = {
    "08-cap01-estructura-ala": panel_sandwich,
    "08-cap01-8-1-2-1-cabina-de-un-planeador": cabina,
    "08-cap01-planeador": gancho,
    "08-cap02-diagrama-vn": compartida("05_principios_vuelo", "diagrama_vn", "08-cap02-diagrama-vn"),
    "08-cap03-mecanismo-tren": tren,
    "08-cap05-8-5-3-1-el-aerofreno": aerofreno,
    "08-cap05-8-5-3-2-flaps": flaps,
    "08-cap05-8-5-3-2-el-compensador-trim-tab-en-ingle": compensador,
    "08-cap06-8-6-4-2-anemometro": anemometro,
    "08-cap06-un-sistema-de-variometro-de-energia-tota": variometro,
    "08-cap06-4-2-ver-y-evitar": flarm,
    "08-cap07-conectores-mandos": conectores,
    "08-cap08-documentos-bordo": documentos,
    "08-cap09-ciclo-mantenimiento": ciclo,
    "08-cap10-motor-retractil": motor,
    "08-cap11-lastre-agua": lastre,
    "08-cap12-sistema-electrico": electrico,
    "08-cap13-secuencia-salto": compartida("06_procedimientos", "secuencia_salto", "08-cap13-secuencia-salto"),
    "08-cap14-1-11-2-equipos-de-emergencia-a-bordo": mensajero,
    "08-cap14-sistema-de-demanda-de-pulso-electronico": oxigeno,
    "08-cap14-equipo-supervivencia": supervivencia,
}


def main(argv):
    global IDIOMA
    argv = list(argv[1:])
    while argv[:1] in (["--lang"], ["--salida"]):
        opcion, valor = argv[0], argv[1] if len(argv) > 1 else ""
        argv = argv[2:]
        if opcion == "--lang":
            IDIOMA = valor
        else:
            DESTINOS.update({idioma: Path(valor) / idioma for idioma in DESTINOS})
    if IDIOMA not in DESTINOS:
        raise SystemExit(f"Idioma desconocido «{IDIOMA}». Disponibles: {', '.join(DESTINOS)}")
    DESTINOS[IDIOMA].mkdir(parents=True, exist_ok=True)
    usar_estilo(FONDO, ESTRUCTURA, "Roboto Condensed")
    # Los subíndices de las velocidades del V-n, en la misma letra: mathtext usa DejaVu por defecto.
    plt.rcParams.update({"mathtext.fontset": "custom", "mathtext.rm": "Roboto Condensed",
                         "mathtext.it": "Roboto Condensed", "mathtext.bf": "Roboto Condensed:bold"})
    for nombre in (argv or list(FIGURAS)):
        if nombre not in FIGURAS:
            raise SystemExit(f"No conozco «{nombre}». Disponibles: {', '.join(FIGURAS)}")
        ruta = FIGURAS[nombre]()
        print(f"✓ {ruta.name} ({ruta.stat().st_size / 1024:.0f} KB)")


if __name__ == "__main__":
    main(sys.argv)
