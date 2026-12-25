#!/usr/bin/env python3
"""Figuras técnicas del libro 06 — Procedimientos Operativos.

Siguen el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`. Hay dos clases:

* **Por código** (franjas de altura tras una rotura de cable): se dibujan enteras.
* **Dibujos**: el fondo es el calco de un modelo ilustrado (`arte/06-*.svg`, ver
  `modelos_06.py`) y aquí se añade lo que tiene que ser exacto: rótulos,
  trayectorias, ángulos, flechas y cotas. Las coordenadas son píxeles del modelo,
  con el origen arriba a la izquierda.

⚠️ **De dónde sale cada cifra.**
* Rotura de cable: `cap07`, «Rotura de cable o fallo de remolque» (torno: 150 y
  200 m; remolque: 70 y 150 m; alabeos de 30° y 45°). Son valores formativos, no
  normativos, y dos de ellos esperan la respuesta de un FI(S) (TEC-13, issue
  #91): si cambian en el texto, cambian aquí. Pies: × 3,2808.
* Torno: `cap02` (rotación completa a 50–70 m, ascenso a 40–45°, previa a la
  suelta a 20–25°). La trayectoria se integra con esos ángulos, así que el arco
  acotado es el que forma de verdad con la horizontal.
* Circuito: `cap04`, «Estructura del circuito de tráfico».
* Viento cruzado: **se calcula**. Con velocidad aerodinámica V y viento W a θ del
  eje, la corrección es arcsen(W·sen θ / V) y la velocidad sobre el suelo,
  V·cos(corrección) − W·cos θ (ver `viento_cruzado`).
* Aerofrenos: las tres trayectorias son rectas que acaban en el mismo punto de
  toma, con los ángulos exagerados.

Los rótulos van en los dos idiomas con `t(español, inglés)`; uno que no cabe en su
sitio detiene el script. Las figuras verticales se publican a menos del 100 % del
ancho: su cuerpo se divide por ese factor para que siga pasando de 9 pt.

Uso:
    python3 tools/figuras/06_procedimientos.py [--lang en] [--salida DIR] [nombre ...]

Con `--salida` escribe en `DIR/es` o `DIR/en` en lugar de en `imagenes/`, para
revisar antes de publicar.
"""

import sys
from math import asin, atan2, cos, degrees, hypot, pi, radians, sin, tan
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
import numpy as np

from esquemas import BLANCO, disco, lienzo_pixeles, linea, pegar_arte, pegar_pieza, poligono
from esquemas import rotulo as rotulo_comun
from estilo import (
    ACERO, ANCHO_PULGADAS, CREMA, MARINO, NARANJA, NARANJA_TEXTO, TEXTO, VERDE_AZULADO,
    guardar_svg, usar_estilo,
)

FONDO = CREMA
ESTRUCTURA = MARINO
CUERPO, MENOR = 11, 9.5
AZUL = "#2767A8"
AIRE = "#CDDEE6"

RAIZ = Path(__file__).resolve().parent.parent.parent
DESTINOS = {
    "es": RAIZ / "06-procedimientos-operativos" / "imagenes",
    "en": RAIZ / "en" / "06-operational-procedures" / "imagenes",
}
IDIOMA = "es"


def t(es, en):
    """El rótulo en el idioma que se está dibujando."""
    return en if IDIOMA == "en" else es


def destino(nombre):
    return DESTINOS[IDIOMA] / nombre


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


def flecha(ax, puntos, color=ESTRUCTURA, lw=2.0, punta=7.0, z=6, halo=None, ambas=False, **kw):
    """Línea con punta maciza al final (o en los dos extremos); medidas en puntos de imprenta."""
    e = punto(ax)
    p = [np.array(q, float) for q in puntos]
    for fin, previo in ((-1, -2), (0, 1)) if ambas else ((-1, -2),):
        u = (p[fin] - p[previo]) / np.hypot(*(p[fin] - p[previo]))
        n = np.array([-u[1], u[0]]) * punta * 0.42 * e
        base = p[fin] - u * punta * e
        if halo:
            poligono(ax, [p[fin], base + n, base - n], halo, z - .02, borde=halo, lw=3)
        poligono(ax, [p[fin], base + n, base - n], color, z + .1)
        p[fin] = p[fin] - u * punta * e * 0.85
    linea(ax, p, color, lw, z, halo=halo, **{"solid_capstyle": "butt", **kw})


def punta_en(ax, x, y, angulo, color=ESTRUCTURA, tam=9.0, z=7):
    """Punta de flecha suelta, centrada en (x, y); `angulo` en grados, antihorario en pantalla."""
    e = punto(ax) * tam
    u = np.array([cos(radians(angulo)), -sin(radians(angulo))])
    n = np.array([-u[1], u[0]]) * .42
    c = np.array([x, y], float)
    poligono(ax, [c + u * .5 * e, c + (n - u * .5) * e, c - u * .3 * e, c - (n + u * .5) * e], color, z)


def curva(p0, p1, p2, p3, n=40):
    """Puntos de una Bézier cúbica."""
    s = np.linspace(0, 1, n)[:, None]
    p0, p1, p2, p3 = (np.array(p, float) for p in (p0, p1, p2, p3))
    return (1 - s) ** 3 * p0 + 3 * s * (1 - s) ** 2 * p1 + 3 * s ** 2 * (1 - s) * p2 + s ** 3 * p3


def suave(puntos, n=14):
    """Curva que pasa por todos los puntos (Catmull-Rom centrípeta simplificada)."""
    p = np.array([puntos[0], *puntos, puntos[-1]], float)
    salida = []
    for a, b, c, d in zip(p, p[1:], p[2:], p[3:]):
        salida += list(curva(b, b + (c - a) / 6, c - (d - b) / 6, c, n)[:-1])
    return np.array([*salida, p[-1]])


def arco(cx, cy, r, a0, a1, n=40):
    """Arco de `a0` a `a1` grados, antihorarios en pantalla."""
    a = np.radians(np.linspace(a0, a1, n))
    return np.stack([cx + r * np.cos(a), cy - r * np.sin(a)], 1)


def caja(ax, x0, y0, x1, y1, relleno=FONDO, borde=ESTRUCTURA, lw=1.6, z=5, radio=12):
    ax.add_patch(mpatches.FancyBboxPatch(
        (x0, y0), x1 - x0, y1 - y0, boxstyle=f"round,pad=0,rounding_size={radio}",
        facecolor=relleno, edgecolor=borde, lw=lw, zorder=z))


def insignia(ax, x, y, texto, r=25, tam=CUERPO + 3, relleno=ESTRUCTURA, z=7):
    disco(ax, x, y, r, relleno, z=z)
    rotulo(ax, x, y + r * .04, texto, fontsize=tam, fontweight="bold", color=BLANCO, zorder=z + 1)


def flecha_ancha(ax, a, b, ancho, color, z=6, cabeza=1.05):
    """Flecha maciza de cuerpo recto, de `a` a `b`."""
    a, b = np.array(a, float), np.array(b, float)
    u = (b - a) / np.hypot(*(b - a))
    n = np.array([-u[1], u[0]]) * ancho / 2
    c = b - u * ancho * cabeza
    poligono(ax, [a + n, c + n, c + n * 1.9, b, c - n * 1.9, c - n, a - n], color, z)


TAPA = dict(facecolor=FONDO, edgecolor="none", pad=1.6)

# Piezas de los calcos que se colocan sueltas: (dibujo, zona).
VELERO_PERFIL = ("06-cap04-pio-cabeceo", (54, 222, 274, 303))      # morro a la derecha, 5° abajo
VELERO_APROXIMA = ("06-cap04-aerofrenos-angulo", (583, 498, 814, 575))  # morro a la izquierda, 5° abajo
VELERO_PLANTA = ("06-cap06-viento-cruzado", (44, 402, 354, 522))   # morro arriba


# --------------------------------------------------------------------------
# cap01 — La inspección prevuelo
# --------------------------------------------------------------------------
def prevuelo():
    """Recorrido antihorario con siete paradas. Se publica al 50 % del ancho."""
    fig, ax = lienzo_pixeles((190, 66, 752, 1120))
    pegar_arte(ax, "06-cap01-prevuelo")
    for n, (x, y) in enumerate(((336.5, 646), (471, 890), (560.5, 638), (715, 615.5), (624.5, 550),
                                (560.5, 547), (474, 288.5)), 1):
        insignia(ax, x, y, str(n), 21.5, 21, NARANJA if n == 1 else ESTRUCTURA)
    return guardar_svg(fig, destino("06-cap01-prevuelo.svg"), decimales=1)


# --------------------------------------------------------------------------
# cap02 — Las fases del torno
# --------------------------------------------------------------------------
def torno_fases():
    """Trayectoria integrada con los ángulos del texto."""
    fig, ax = lienzo_pixeles((6, -14, 1342, 744))
    suelo, torno = 718, (1253, 704)
    poligono(ax, [(6, suelo), (1342, suelo), (1342, 744), (6, 744)], VERDE_AZULADO, 1)
    linea(ax, [(6, suelo), (1342, suelo)], ESTRUCTURA, 1.4, 2)
    pegar_arte(ax, "06-cap02-torno", z=4)

    x = np.arange(165, 1296.0)
    angulo = np.interp(x, (165, 500, 790, 895, 1075, 1180, 1295), (0, 43, 43, 23, 7, 0, -4))
    y = 700 - np.concatenate([[0], np.cumsum(np.tan(np.radians(angulo[:-1])))])

    def en(px):
        k = int(px - 165)
        return x[k], y[k], angulo[k]
    linea(ax, list(zip(x[::6], y[::6])), ESTRUCTURA, 2.4, 3, linestyle=(0, (.1, 2.2)), dash_capstyle="round")
    punta_en(ax, 1300, y[-1], -4, tam=9)

    # Cables, con un poco de comba.
    for px in (330, 500, 690, 890, 1062):
        a = np.array(en(px)[:2]) + (0, 9)
        b = np.array(torno)
        medio = (a + b) / 2 + (0, 14)
        linea(ax, curva(a, a + (medio - a) * 2 / 3, b + (medio - b) * 2 / 3, b), ACERO, 1.1, 2.5,
              linestyle=(0, (4, 2)))
    linea(ax, [(1249, 206), (1253, 700)], ACERO, 1.1, 2.5, linestyle=(0, (6, 3)))

    for px, py, giro in ((56, 703, 0), (142, 703, 0), *(en(p) for p in (330, 500, 690, 890, 1062, 1205))):
        pegar_pieza(ax, *VELERO_PERFIL, (px, py - 4), .40, giro + 5, z=6, relleno=BLANCO, lw=.5,
                    sin=(NARANJA,))

    # Ángulos: de la horizontal a la trayectoria.
    for px, texto in ((690, "40–45°"), (890, "20–25°")):
        ax0, ay0, giro = en(px)
        linea(ax, [(ax0, ay0), (ax0 + 118, ay0)], NARANJA, 1.5, 5)
        linea(ax, arco(ax0, ay0, 92, 0, giro), NARANJA, 1.8, 5)
        negrita(ax, ax0 + 124, ay0, texto, 110, ha="left", color=NARANJA_TEXTO, fontsize=CUERPO, bbox=TAPA)

    # Altura al completar la rotación.
    y500 = en(500)[1]
    flecha(ax, [(500, y500 + 20), (500, suelo)], NARANJA, 1.5, 6, ambas=True)
    negrita(ax, 500, 650, "50–70 m", 130, color=NARANJA_TEXTO,
            bbox=dict(facecolor=FONDO, edgecolor=NARANJA, lw=1.2, boxstyle="round,pad=.25"))

    # Fases.
    for n, (x0, x1, yy, texto) in enumerate((
            (16, 165, 632, t("Rodadura", "Ground\nroll")), (165, 500, 500, t("Rotación", "Rotation")),
            (500, 895, 150, t("Ascenso", "Climb")),
            (895, 1075, 96, t("Previa a\nla suelta", "Pre-\nrelease")),
            (1075, 1310, 46, t("Suelta", "Release"))), 1):
        flecha(ax, [(x0, yy), (x1, yy)], ESTRUCTURA, 1.2, 5.5, ambas=True)
        alto = 26 if "\n" not in texto else 44
        ancho = 34 * .5 * max(len(p) for p in texto.split("\n")) + 0
        cx = (x0 + x1) / 2 + 18 + 22 * (n == 1)
        negrita(ax, cx, yy - alto, texto, x1 - x0 + 40, fontsize=CUERPO)
        insignia(ax, cx - ancho / 2 - 26, yy - alto, str(n), 17, MENOR + .5)
    for px, y0, y1 in ((16, 632, 686), (165, 500, 566), (165, 634, 686), (500, 150, y500 - 34), (895, 96, en(895)[1] - 34),
                       (1075, 46, en(1075)[1] - 34), (1310, 46, en(1290)[1] - 12)):
        linea(ax, [(px, y0), (px, y1)], ACERO, 1.0, 3, linestyle=(0, (3, 2)))
    negrita(ax, 1300, 578, t("Torno", "Winch"), 100, fontsize=CUERPO)
    return guardar_svg(fig, destino("06-cap02-torno-fases.svg"), decimales=1)


# --------------------------------------------------------------------------
# cap02 — Posición en el remolque
# --------------------------------------------------------------------------
def aerotow_posicion():
    fig, ax = lienzo_pixeles((4, 16, 1340, 738))
    pegar_arte(ax, "06-cap02-aerotow-posicion")
    for y, texto in ((47, t("Posición de remolque alta", "High tow position")),
                     (704, t("Posición de remolque baja", "Low tow position"))):
        caja(ax, 590, y - 27, 1010, y + 27, "#FBD9B5", NARANJA, 1.4, radio=10)
        negrita(ax, 800, y, texto, 400, fontsize=CUERPO + 1)
    for y in (216, 532):
        negrita(ax, 445, y, t("Estela", "Wake"), 160, fontsize=CUERPO + 1)
    return guardar_svg(fig, destino("06-cap02-aerotow-posicion.svg"), decimales=1)


# --------------------------------------------------------------------------
# cap02 — Rodear la estela
# --------------------------------------------------------------------------
def boxing_wake():
    """Visto desde detrás del remolcador. La estela queda dentro del recuadro."""
    fig, ax = lienzo_pixeles((66, -14, 1630, 600))
    pegar_arte(ax, "06-cap02-boxing-wake")
    # Posición baja: el mismo planeador que en la alta, por debajo de la estela.
    linea(ax, [(848, 396), (848, 462)], ESTRUCTURA, 1.4, 2)
    pegar_pieza(ax, "06-cap02-velero-detras", (590, 84, 1106, 158), (848, 446), relleno=FONDO, z=5)
    ruta = [(330, 480), (330, 154), (1366, 154), (1366, 480), (330, 480)]
    linea(ax, ruta, NARANJA, 2, 1.5, linestyle=(0, (4, 2.4)), dash_capstyle="butt")
    # Sentido del recorrido que da el texto: B, C, D, E, F y de vuelta a B.
    for x, y, giro in ((330, 300, 90), (590, 154, 0), (1106, 154, 0), (1366, 300, -90),
                       (1106, 480, 180), (590, 480, 180)):
        punta_en(ax, x, y, giro, NARANJA, 10, 3)
    for x, y, letra, texto in (
            (330, 40, "D", t("Esquina superior\nizquierda", "Top left\ncorner")),
            (848, 40, "A", t("Posición alta\nnormal", "Normal high\ntow position")),
            (1366, 40, "E", t("Esquina superior\nderecha", "Top right\ncorner")),
            (330, 548, "C", t("Esquina inferior\nizquierda", "Bottom left\ncorner")),
            (848, 548, "B", t("Posición\nbaja", "Low tow\nposition")),
            (1366, 548, "F", t("Esquina inferior\nderecha", "Bottom right\ncorner"))):
        caja(ax, x - 150, y - 44, x + 170, y + 44, "#E1E9D4", "none", 0, 4, 12)
        insignia(ax, x - 150, y, letra, 31, CUERPO + 2, VERDE_AZULADO)
        negrita(ax, x + 22, y, texto, 270)
    return guardar_svg(fig, destino("06-cap02-boxing-wake.svg"), decimales=1)


# --------------------------------------------------------------------------
# cap03 — Centrar la térmica
# --------------------------------------------------------------------------
# Contorno exterior de la térmica, por lóbulos.
_TERMICA = [
    [(200, 405), (210, 345), (250, 292), (305, 268), (368, 264)],
    [(368, 264), (392, 228), (432, 210), (470, 218), (499, 238)],
    [(499, 238), (545, 222), (600, 227), (645, 262), (660, 320)],
    [(660, 320), (715, 350), (752, 420), (775, 520), (774, 610), (752, 668)],
    [(752, 668), (766, 730), (755, 795), (715, 838), (684, 852)],
    [(684, 852), (680, 905), (640, 948), (590, 955), (555, 925)],
    [(555, 925), (530, 985), (465, 1022), (385, 1026), (320, 990), (290, 905)],
    [(290, 905), (215, 918), (130, 880), (60, 800), (18, 700), (12, 600), (45, 505), (115, 432), (200, 405)],
]


def centrado_termica():
    """Térmica en planta: el ascenso crece hacia el núcleo y el círculo se corre hacia él.

    Las curvas de igual ascenso se dibujan por código para que el círculo nuevo
    quede centrado en el núcleo. Se publica al 70 % del ancho.
    """
    f = 1 / .70
    fig, ax = lienzo_pixeles((4, 8, 891, 1112))
    pegar_arte(ax, "06-cap03-centrado-termica")
    # Hueco de la rosa, con borde de vegetación en lugar de un corte recto.
    poligono(ax, suave([(95, 192), (103, 232), (92, 262), (106, 290), (99, 320), (120, 346), (140, 384),
                        (172, 392), (196, 376), (203, 342), (213, 312), (197, 286), (207, 255), (196, 214),
                        (150, 188), (95, 192)]), FONDO, 1.5)
    r, medio = 170, 15
    c1 = np.array([245, 797.0])
    lago = np.array([785, 170.0])
    d = (lago - c1) / hypot(*(lago - c1))
    c2 = c1 + d * 290

    borde = np.concatenate([suave(lobulo)[:-1] for lobulo in _TERMICA])
    centro = np.array([390, 620.0])
    tonos = ["#45AD85", "#81C18F", "#B7D192", "#D9D494"] + ["#F3C97C"] * 3 + ["#F0B65F"] * 2 \
        + ["#F0A749"] * 2 + ["#EE953F"] * 2
    for k, tono in enumerate(tonos):
        s = 1 - k / (len(tonos) + .6)
        eje = centro + (c2 - centro) * (1 - s)
        ax.add_patch(mpatches.Polygon(eje + (borde - centro) * s, closed=True, facecolor=tono, lw=.9,
                                      edgecolor="#19794E" if k < 4 else "#B4670E", zorder=2 + k * .01))

    # Círculo inicial.
    ax.add_patch(mpatches.Annulus(tuple(c1), r + medio, 2 * medio, facecolor="#387FA6",
                                  edgecolor=ESTRUCTURA, lw=1.5, zorder=4))
    # Se deja la virada con el morro hacia el lago y se cierra en el círculo nuevo.
    n = np.array([d[1], -d[0]])
    ruta = [c1 + r * n + d * s for s in np.linspace(14, 290, 60)]
    a0 = atan2(-n[1], n[0])
    ruta += [c2 + r * np.array([cos(a0 - a), -sin(a0 - a)]) for a in np.linspace(0, 2 * pi - .36, 240)[1:]]
    ruta = np.array(ruta)
    s = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(ruta, axis=0).T))])
    tramos = 18
    paso = s[-1] / tramos
    for k in range(tramos):
        q = [np.array([np.interp(v, s, ruta[:, 0]), np.interp(v, s, ruta[:, 1])])
             for v in np.linspace(k * paso, (k + .76) * paso, 9)]
        u = np.gradient(np.array(q), axis=0)
        u /= np.hypot(*u.T)[:, None]
        lado = np.stack([-u[:, 1], u[:, 0]], 1) * medio
        poligono(ax, np.concatenate([q + lado, (q - lado)[::-1]]), "#8CC4E0", 5, ESTRUCTURA, 1.1)

    # El planeador, en el punto del círculo donde el ala alta mira al lago.
    sitio = c1 + r * d
    morro = np.array([-d[1], d[0]])            # viraje a la derecha: el ala alta es la izquierda
    giro = degrees(atan2(-morro[1], morro[0])) - 90
    flecha(ax, [sitio + d * 100, sitio + d * 232], NARANJA, 5, 14, 6.5, halo=FONDO)
    pegar_pieza(ax, *VELERO_PLANTA, tuple(sitio + morro * 4), .86, giro, relleno=BLANCO, z=7, lw=.5)

    # Rosa.
    for dx, dy in ((0, -1), (0, 1), (1, 0), (-1, 0)):
        flecha(ax, [(147, 142), (147 + 88 * dx, 142 + 88 * dy)], ESTRUCTURA, 2.8, 11)
    for x, y, letra in ((147, 34, "N"), (147, 252, "S"), (255, 142, "E"), (37, 142, t("O", "W"))):
        negrita(ax, x, y, letra, fontsize=CUERPO * f)
    negrita(ax, 800, 168, t("Lago", "Lake"), 100, color=BLANCO, fontsize=CUERPO * f)

    # Llamadas.
    naranja = dict(relleno="#FBD9B5", borde=NARANJA_TEXTO)
    for (x0, y0, x1, y1), pico, texto in (
            ((478, 776, 884, 866), (tuple(c2 + (40, 172)), 520, 560),
             t("Mueve el círculo\nhacia el lago", "Move the circle\ntowards the lake")),
            ((140, 1012, 882, 1104), ((232, 968), 214, 254),
             t("El ascenso es máximo cuando\nel ala alta apunta hacia el lago",
               "Lift is strongest when the\nhigh wing points towards the lake"))):
        caja(ax, x0, y0, x1, y1, **naranja, z=8, radio=10)
        (px, py), a, b = pico
        poligono(ax, [(a, y0 + 3), (px, py), (b, y0 + 3)], naranja["relleno"], 8.1)
        linea(ax, [(a, y0), (px, py), (b, y0)], NARANJA_TEXTO, 1.6, 8.2)
        negrita(ax, (x0 + x1) / 2, (y0 + y1) / 2, texto, x1 - x0 - 24, fontsize=MENOR * f, zorder=9)
    return guardar_svg(fig, destino("06-cap03-centrado-termica.svg"), decimales=1)


# --------------------------------------------------------------------------
# cap03 — La onda de montaña
# --------------------------------------------------------------------------
VERDE = "#2C8A5B"


def onda_esquema():
    """Perfil de viento y temperatura, y sistema de onda a sotavento."""
    fig, ax = lienzo_pixeles((-6, -46, 1282, 812))
    pie = 742
    poligono(ax, [(378, 716), (1274, 716), (1274, pie), (378, pie)], VERDE, 1.5)
    pegar_arte(ax, "06-cap03-onda-esquema", z=3)
    # Pie de la ladera de sotavento, que en el modelo tapaba un rótulo.
    poligono(ax, [(576, 652), (700, 652), (764, 716), (560, 716)], "#666958", 3.1)
    poligono(ax, [(700, 650), (790, 650), (790, 717), (765, 717)], FONDO, 3.3)
    poligono(ax, [(636, 640), (690, 640), (700, 651), (765, 716), (716, 716), (700, 692), (676, 678),
                  (662, 660)], "#2C3E50", 3.2)

    # Líneas de corriente, con las crestas sobre x = 740, 955 y 1170.
    def onda(base, alto):
        x = np.linspace(380, 1270, 260)
        entra = np.clip((x - 385) / 70, 0, 1)
        return x, base - alto * entra * np.cos(2 * pi * (x - 740) / 215)
    ORO = "#D7A242"
    for base, alto in ((122, 9), (222, 14), (306, 19), (390, 22), (486, 32)):
        x, y = onda(base, alto)
        linea(ax, list(zip(x, y)), ORO, 3.6, 2)
        for px in (408, 628, 843, 1058, 1262):
            k = int(np.abs(x - px).argmin())
            giro = degrees(atan2(-(y[min(k + 2, 259)] - y[k - 2]), x[min(k + 2, 259)] - x[k - 2]))
            punta_en(ax, px, y[k], giro, ORO, 10, 2.1)
    for base, alto in ((264, 16), (348, 20), (438, 26)):
        linea(ax, list(zip(*onda(base, alto))), ORO, 1.6, 1.9)
    x = np.linspace(600, 1270, 200)
    alto = np.interp(x, (600, 740, 955, 1170), (44, 44, 34, 26))
    linea(ax, list(zip(x, np.interp(x, (740, 1170), (498, 516)) - alto * np.cos(2 * pi * (x - 740) / 215))),
          ORO, 1.6, 1.9, linestyle=(0, (4, 2.5)))

    # Corrientes principales: baja tras la montaña y sube en la primera onda.
    for base, alto in ((306, 19), (390, 22), (486, 32)):
        for x0, color in ((580, NARANJA), (672, VERDE)):
            p = [base - alto * cos(2 * pi * (v - 740) / 215) for v in (x0 - 14, x0 + 24)]
            flecha_ancha(ax, (x0 - 14, p[0]), (x0 + 24, p[1]), 13, color, 6, 1.4)
    flecha_ancha(ax, (666, 548), (694, 520), 13, VERDE, 6, 1.4)

    # Rotores: por arriba van con el viento.
    for cx, cy in ((740, 530), (955, 550), (1171, 572)):
        for a0 in (150, -30):
            p = arco(cx, cy, 22, a0, a0 - 140)
            flecha(ax, p, NARANJA, 2.6, 8, 4)

    linea(ax, [(378, 151), (1274, 151)], ESTRUCTURA, 1.1, 2.4, linestyle=(0, (5, 3)))
    negrita(ax, 846, 164, t("Tropopausa", "Tropopause"), 200, bbox=TAPA, zorder=7)
    negrita(ax, 392, -10, t("Lenticulares estacionarios: cirrocúmulos (CCSL)\ny altocúmulos (ACSL)",
                            "Stationary lenticulars: cirrocumulus (CCSL)\nand altocumulus (ACSL)"), 760, ha="left")
    negrita(ax, 738, 84, "CCSL", 70, ha="right")
    negrita(ax, 846, 334, "ACSL", 74, bbox=TAPA)
    for px, py in (((806, 334), (776, 314)), ((886, 334), (912, 314))):
        flecha(ax, [px, py], ESTRUCTURA, 1.3, 6, 7)
    rotulo(ax, 848, 602, t("Nube rodillo", "Rotor cloud"), 180, bbox=TAPA)
    for px, py in (((796, 584), (767, 506)), ((900, 584), (930, 528))):
        flecha(ax, [px, py], ESTRUCTURA, 1.3, 6, 7)
    rotulo(ax, 530, 628, t("Nube de\ncasquete", "Cap\ncloud"), 130, color=BLANCO, fontweight="bold")
    flecha(ax, [(530, 592), (530, 526)], BLANCO, 1.6, 7, 7)
    # La onda no acaba en la tropopausa: puede llegar a la estratosfera.
    for y0, y1 in ((62, 524), (532, 712)):
        flecha(ax, [(1124, y0), (1124, y1)], ESTRUCTURA, 1.4, 7, 6, ambas=True)
    negrita(ax, 1124, 266, t("Región de onda\na sotavento", "Lee wave\nregion"), 220, bbox=TAPA, zorder=8)
    negrita(ax, 1124, 656, t("Zona turbulenta inferior", "Lower turbulent zone"), 290, bbox=TAPA, zorder=8)
    negrita(ax, 850, 729, t("Distancia horizontal", "Horizontal distance"), 280, color=BLANCO, ha="right",
            fontsize=9)
    flecha(ax, [(862, 729), (960, 729)], BLANCO, 1.6, 7, 6)

    # Panel izquierdo: 5.000 ft cada 105 px.
    for y0, y1, color in ((111, 214, "#E1EAEC"), (214, 319, "#C6DCE0"), (319, 427, "#E1EAEC"),
                          (532, 600, "#E3EAE0"), (600, 684, "#CBDFCF"), (684, pie, "#A9C9BC")):
        poligono(ax, [(78, y0), (372, y0), (372, y1), (78, y1)], color, 1)
    for miles_ft, y in ((5, 637), (10, 532), (15, 427), (20, 319), (25, 214), (30, 111)):
        linea(ax, [(66, y), (78, y)], ESTRUCTURA, 1.6, 5)
        rotulo(ax, 60, y, str(miles_ft), ha="right")
    linea(ax, [(78, 66), (78, pie), (372, pie)], ESTRUCTURA, 1.8, 5)
    linea(ax, [(378, 20), (378, pie), (1274, pie)], ESTRUCTURA, 1.8, 5)
    negrita(ax, 10, 400, t("Altitud (miles de pies)", "Altitude (thousands of feet)"), rotation=90)
    linea(ax, [(110, 70), (96, 143), (293, 505), (300, 622)], NARANJA, 2.4, 3)
    linea(ax, curva((300, 622), (312, 672), (340, 708), (364, 740)), NARANJA, 2.4, 3)
    linea(ax, [(88, 740), (117, 606), (193, 494), (260, 175)], AZUL, 2.4, 3)
    linea(ax, curva((260, 175), (266, 128), (240, 112), (212, 106)), AZUL, 2.4, 3)
    linea(ax, curva((212, 106), (182, 98), (168, 86), (166, 70)), AZUL, 2.4, 3)
    negrita(ax, 134, 254, t("Temperatura", "Temperature"), rotation=-61, color=NARANJA_TEXTO)
    negrita(ax, 262, 270, t("Viento", "Wind"), rotation=78, color=AZUL)
    for y in (503, 580):
        linea(ax, [(238, y), (282, y)], VERDE_AZULADO, 1.5, 4)
    flecha(ax, [(260, 505), (260, 578)], VERDE_AZULADO, 1.5, 6, ambas=True)
    negrita(ax, 252, 541, t("Capa\nestable", "Stable\nlayer"), 100, ha="right", color="#0F5F55")
    negrita(ax, 96, 10, t("Viento", "Wind"), 100, ha="left", fontsize=CUERPO)
    flecha(ax, [(196, 10), (352, 10)], ESTRUCTURA, 2, 9)

    for x, color, texto in ((250, NARANJA, t("Corriente descendente principal", "Main downdraught")),
                            (740, VERDE, t("Corriente ascendente principal", "Main updraught"))):
        flecha_ancha(ax, (x, 784), (x + 44, 784), 16, color, 5, 1.4)
        rotulo(ax, x + 58, 784, texto, 410, ha="left")
    return guardar_svg(fig, destino("06-cap03-onda-esquema.svg"), decimales=1)


# --------------------------------------------------------------------------
# cap04 — El circuito
# --------------------------------------------------------------------------
def _toma(ax, x, y, r=15, z=6):
    """Punto de toma: diana de cuatro cuartos."""
    disco(ax, x, y, r, BLANCO, ESTRUCTURA, 1.4, z)
    for a in (0, 180):
        ax.add_patch(mpatches.Wedge((x, y), r * .8, a, a + 90, facecolor=VERDE_AZULADO, lw=0, zorder=z + .1))


def circuito_estandar():
    fig, ax = lienzo_pixeles((8, 8, 1078, 944))
    pista = "#31566F"
    # --- Planta ---
    negrita(ax, 28, 33, t("Vista en planta", "Plan view"), ha="left")
    ruta = [(891, 380), *curva((891, 172), (891, 130), (862, 104), (822, 104)), (200, 104)]
    ruta += [*curva((200, 104), (158, 104), (131, 132), (131, 172)),
             *curva((131, 312), (131, 352), (158, 380), (200, 380)), (476, 380)]
    poligono(ax, [(427, 357), (836, 357), (836, 403), (427, 403)], pista, 2)
    for y in (364, 374, 386, 396):
        linea(ax, [(437, y), (456, y)], BLANCO, 2, 2.1, solid_capstyle="butt")
    linea(ax, [(508, 380), (824, 380)], BLANCO, 1.8, 2.1, linestyle=(0, (7, 5)), dash_capstyle="butt")
    linea(ax, ruta, ESTRUCTURA, 3, 3)
    for x, y, giro in ((891, 246, 90), (455, 104, 180), (131, 242, -90), (312, 380, 0)):
        punta_en(ax, x, y, giro, tam=13)
    _toma(ax, 476, 380)
    pegar_pieza(ax, "06-cap04-circuito-estandar", (172, 34, 246, 173), (209, 103.5), relleno=FONDO)
    linea(ax, [(210, 114), (464, 368)], ESTRUCTURA, 1.2, 2.5, linestyle=(0, (4, 3)))
    linea(ax, [(200, 172), (200, 246)], ESTRUCTURA, 1.2, 2.5, linestyle=(0, (4, 3)))
    linea(ax, arco(200, 104, 92, -90, -45), NARANJA, 2, 5)
    negrita(ax, 252, 214, "45°", 70, color=NARANJA_TEXTO, fontsize=CUERPO + 1)
    flecha(ax, [(698, 114), (698, 346)], ESTRUCTURA, 1.4, 7, ambas=True)
    for y in (114, 346):
        linea(ax, [(684, y), (712, y)], ESTRUCTURA, 1.2, 5)
    rotulo(ax, 716, 230, t("200–400 m\nde la pista", "200–400 m\nfrom the\nrunway"), 150, ha="left")
    negrita(ax, 538, 33, t("2. Viento en cola", "2. Downwind"), 260, fontsize=CUERPO)
    rotulo(ax, 538, 66, t("200–300 m de altura", "200–300 m height"), 260)
    negrita(ax, 62, 200, t("3. Base", "3. Base"), 110, fontsize=CUERPO)
    rotulo(ax, 62, 246, t("150 m\nal inicio", "150 m at\nthe start"), 108)
    negrita(ax, 306, 412, t("4. Final", "4. Final"), 130, fontsize=CUERPO)
    negrita(ax, 520, 424, t("Punto de toma", "Touchdown point"), 230)
    negrita(ax, 990, 200, t("1. Viento\ncruzado", "1. Crosswind"), 170, fontsize=CUERPO)
    rotulo(ax, 990, 282, t("250–300 m\nal completar\nel tramo", "250–300 m\non completing\nthe leg"), 170)
    rotulo(ax, 1066, 424, t("Alturas orientativas (QFE)", "Indicative heights (QFE)"), 330, ha="right")
    linea(ax, [(28, 456), (1062, 456)], ESTRUCTURA, 1.2)

    # --- Perspectiva: la pista sigue la prolongación del tramo final ---
    negrita(ax, 28, 490, t("Vista en 3D", "3D view"), ha="left")
    pend = (888 - 825) / (835 - 145)

    def eje(x):
        return 888 - pend * (x - 145)
    aire = [(835, 641), *curva((940, 570), (976, 548), (972, 536), (922, 543)), (300, 638)]
    aire += [*curva((300, 638), (250, 652), (218, 676), (192, 705)), (118, 792),
             *curva((118, 792), (94, 822), (104, 840), (145, 844)), (432, eje(432))]
    tierra = [(835, eje(835)), *curva((940, 736), (976, 712), (972, 700), (922, 706)), (300, 762)]
    tierra += [*curva((300, 762), (250, 770), (218, 782), (192, 800)), (118, 862),
               *curva((118, 862), (94, 884), (104, 892), (145, 888)), (432, eje(432))]
    # Cortina entre la trayectoria y su huella, por tramos.
    for (a0, a1), tono in (((0, 41), "#BBD3DF"), ((40, 42), AIRE), ((41, 83), "#C3D8E2"), ((82, 124), AIRE)):
        poligono(ax, [*aire[a0:a1 + 1], *tierra[a0:a1 + 1][::-1]], tono, 1.2)
    linea(ax, tierra, "#7B939E", 1.8, 1.6)
    for k in (0, 40, 41, 81, 123):
        linea(ax, [aire[k], tierra[k]], ACERO, 1.1, 1.7, linestyle=(0, (4, 3)))
    ancho = 22
    for x0, x1 in ((392, 806),):
        poligono(ax, [(x0 + 18, eje(x0 + 18) - ancho * .8), (x1 + 18, eje(x1 + 18) - ancho * .8),
                      (x1 - 18, eje(x1 - 18) + ancho * .8), (x0 - 18, eje(x0 - 18) + ancho * .8)], pista, 2)
    linea(ax, [(468, eje(468)), (788, eje(788))], BLANCO, 1.8, 2.1, linestyle=(0, (7, 5)), dash_capstyle="butt")
    linea(ax, aire, ESTRUCTURA, 3, 3)
    for x, y, giro in ((893, 602, 34), (612, 590, 189), (157, 746, 230), (290, 854, -4)):
        punta_en(ax, x, y, giro, tam=13)
    _toma(ax, 432, eje(432))
    pegar_pieza(ax, "06-cap04-circuito-estandar", (356, 568, 486, 672), (421, 620), relleno=FONDO, z=6)
    negrita(ax, 600, 548, t("2. Viento en cola", "2. Downwind"), 260, fontsize=CUERPO)
    negrita(ax, 1000, 634, t("1. Viento\ncruzado", "1. Cross-\nwind"), 150, fontsize=CUERPO)
    negrita(ax, 66, 706, t("3. Base", "3. Base"), 120, fontsize=CUERPO)
    negrita(ax, 262, 806, t("4. Final", "4. Final"), 130, fontsize=CUERPO)
    negrita(ax, 448, 912, t("Punto de toma", "Touchdown point"), 230)
    rotulo(ax, 1066, 924, t("Esquema sin escala", "Not to scale"), 280, ha="right")
    return guardar_svg(fig, destino("06-cap04-circuito-estandar.svg"), decimales=1)


# --------------------------------------------------------------------------
# cap04 — Aerofrenos en la final
# --------------------------------------------------------------------------
def aerofrenos_angulo():
    """Tres rectas al mismo punto de toma: cuanto más alto, más aerofreno."""
    fig, ax = lienzo_pixeles((10, 30, 1340, 760))
    toma = np.array([150, 706.0])
    linea(ax, [(20, 710), (1330, 710)], ESTRUCTURA, 3.4, 3)
    _toma(ax, *toma, 17, 7)
    negrita(ax, 150, 742, t("Punto de toma", "Touchdown point"), 300)
    for ang, color, tinta, x_velero, x_texto, texto in (
            (28.5, NARANJA, NARANJA_TEXTO, 720, 1040, t("Trayectoria alta: aerofrenos 100 %",
                                                        "High path: 100% airbrakes")),
            (18.5, VERDE_AZULADO, "#0F5F55", 560, 966, t("Trayectoria correcta: aerofrenos 50 %",
                                                         "Correct path: 50% airbrakes")),
            (8.5, ESTRUCTURA, ESTRUCTURA, 720, 1085, t("Trayectoria baja: aerofrenos cerrados",
                                                       "Low path: airbrakes closed"))):
        u = np.array([cos(radians(ang)), -sin(radians(ang))])
        lejos = min((1320 - toma[0]) / u[0], (706 - 54) / -u[1])
        linea(ax, [toma + u * 34, toma + u * lejos], color, 2.4, 4, linestyle=(0, (5, 3)), dash_capstyle="butt")
        punta_en(ax, *(toma + u * 250), 180 + ang, color, 13)
        sitio = toma + u * (x_velero - toma[0]) / u[0]
        pegar_pieza(ax, *VELERO_APROXIMA, tuple(sitio), .82, ang - 5, relleno=FONDO, z=6, lw=.3)
        p = toma + u * (x_texto - toma[0]) / u[0] + np.array([u[1], -u[0]]) * 24
        negrita(ax, *p, texto, color=tinta, rotation=ang, rotation_mode="anchor")
    rotulo(ax, 1330, 742, t("Ángulos exagerados", "Angles exaggerated"), 300, ha="right")
    return guardar_svg(fig, destino("06-cap04-aerofrenos-angulo.svg"), decimales=1)


# --------------------------------------------------------------------------
# cap04 — Oscilación inducida por el piloto
# --------------------------------------------------------------------------
def pio_cabeceo():
    fig, ax = lienzo_pixeles((36, 104, 1528, 486))
    pegar_arte(ax, "06-cap04-pio-cabeceo")
    for x, y, texto in ((160, 190, t("Final", "Final")), (405, 314, t("Recogida", "Round-out")),
                        (652, 250, t("Morro arriba", "Nose up")), (900, 312, t("Morro abajo", "Nose down")),
                        (1136, 152, t("Morro arriba", "Nose up"))):
        negrita(ax, x, y, texto, 240, fontsize=CUERPO)
    negrita(ax, 1456, 326, t("Toma\ndura", "Hard\nlanding"), 140, fontsize=CUERPO, color=NARANJA_TEXTO)
    return guardar_svg(fig, destino("06-cap04-pio-cabeceo.svg"), decimales=1)


# --------------------------------------------------------------------------
# cap05 — Las 7 S
# --------------------------------------------------------------------------
def siete_s():
    fig, ax = lienzo_pixeles((36, 124, 1006, 972))
    for zona in ((0, 0, 1024, 432), (0, 432, 700, 690), (0, 690, 1024, 1024)):     # sin el panel 5
        pegar_arte(ax, "06-cap05-7s-campo", zona)
    # 5. La regla 1:10: lo que consume un obstáculo en la cabecera.
    x0, x1, base, alto = 742, 984, 604, 92
    pegar_pieza(ax, "06-cap05-7s-campo", (712, 444, 806, 640), (x0, base - alto / 2), alto / 168, z=5)
    poligono(ax, [(x0, base - alto), (x1, base), (x0, base)], "#FCE3CF", 3)
    flecha(ax, [(x0 + 8, base - alto + 3), (x1, base)], NARANJA, 2.6, 9, 5.2)
    linea(ax, [(708, base + 3), (1000, base + 3)], ESTRUCTURA, 4, 6)
    negrita(ax, x0 - 24, base - alto - 14, "10 m", 80)
    flecha(ax, [(x0, base + 20), (x1, base + 20)], ESTRUCTURA, 1.3, 6, ambas=True)
    negrita(ax, (x0 + x1) / 2, base + 34, "100 m", 100, bbox=TAPA)
    negrita(ax, 912, base - 104, "1:10", 90, fontsize=CUERPO + 3, color=NARANJA_TEXTO)
    rotulo(ax, 916, base - 74, t("(sin escala)", "(not to scale)"), 150)
    for x, y, es, en in ((240, 410, "1. Tamaño (Size)", "1. Size"), (752, 410, "2. Forma (Shape)", "2. Shape"),
                         (178, 668, "3. Pendiente (Slope)", "3. Slope"),
                         (498, 668, "4. Superficie (Surface)", "4. Surface"),
                         (846, 670, "5. Alrededores (Surroundings)", "5. Surroundings"),
                         (258, 954, "6. Animales (Stock)", "6. Stock"), (734, 954, "7. Sol (Sun)", "7. Sun")):
        negrita(ax, x, y, t(es, en), 322, fontsize=CUERPO)
    return guardar_svg(fig, destino("06-cap05-7s-campo.svg"), decimales=1)


# --------------------------------------------------------------------------
# cap06 — El escaneo visual
# --------------------------------------------------------------------------
def escaneo_visual():
    fig, ax = lienzo_pixeles((26, -2, 1022, 1024))
    pegar_arte(ax, "06-cap06-escaneo-visual")
    negrita(ax, 524, 24, t("El ciclo de escaneo: mirar fuera, actitud, instrumentos",
                           "The scan cycle: lookout, attitude, instruments"), 900, fontsize=CUERPO + 2.5)
    # Pico de la llamada, entero en naranja hasta la punta.
    poligono(ax, [(340, 202), (351, 203.5), (481, 387), (357, 180), (344, 180)], NARANJA, 4)
    linea(ax, [(351, 203.5), (481, 387), (357, 180)], ESTRUCTURA, 1.1, 4.1)
    negrita(ax, 640, 128, t("Por encima", "Above"), 200, fontsize=CUERPO)
    negrita(ax, 203, 180, t("El ciclo empieza aquí", "The cycle starts here"), 290, color=BLANCO, fontsize=CUERPO + 1)
    rotulo(ax, 202, 277, t("En recto o en viraje, la zona\nprioritaria es una banda ancha\ncentrada en el horizonte.",
                           "Flying straight or turning, the\npriority area is a wide band\ncentred on the horizon."), 280)
    negrita(ax, 508, 320, t("Delante", "Ahead"), 120)
    negrita(ax, 762, 326, t("45° derecha", "45° right"), 130)
    negrita(ax, 186, 552, t("45° izquierda", "45° left"), 140)
    negrita(ax, 946, 378, t("90° derecha\ny atrás hasta\ndonde puedas", "90° right and\nas far back\nas you can"), 150)
    negrita(ax, 122, 676, t("90° izquierda\ny atrás hasta\ndonde puedas", "90° left and\nas far back\nas you can"), 150)
    negrita(ax, 511, 397, t("Horizonte", "Horizon"), rotation=11, fontsize=CUERPO + 1)
    rotulo(ax, 727, 908, t("En viraje, escanea\na lo largo del", "In a turn, scan\nalong the"), 176)
    rotulo(ax, 732, 944, t("horizonte,", "horizon,"), 160)
    negrita(ax, 740, 970, t("no bajo el ala", "not below the wing"), 170, color=NARANJA_TEXTO, fontsize=9)
    return guardar_svg(fig, destino("06-cap06-escaneo-visual.svg"), decimales=1)


# --------------------------------------------------------------------------
# cap06 — Viento cruzado
# --------------------------------------------------------------------------
def deriva(velocidad, viento, angulo):
    """Corrección de rumbo (grados) y velocidad sobre el suelo, con el viento a `angulo` del eje."""
    corr = asin(viento * sin(radians(angulo)) / velocidad)
    return degrees(corr), velocidad * cos(corr) - viento * cos(radians(angulo))


def viento_cruzado():
    fig, ax = lienzo_pixeles((14, 74, 1222, 834))
    V, W = 110, 19
    for x in (362, 744):
        linea(ax, [(x, 88), (x, 580)], ACERO, 1.1)
    linea(ax, [(26, 602), (1210, 602)], ESTRUCTURA, 1.4)

    for x, titulo in ((190, t("Sin viento", "No wind")), (548, t("«Cangrejo» en final", "“Crabbing” on final"))):
        negrita(ax, x, 102, titulo, 330, fontsize=CUERPO + 1.5)
        rotulo(ax, x, 138, t("Objetivo", "Target"))
        disco(ax, x, 174, 17, FONDO, ESTRUCTURA, 3)
        disco(ax, x, 174, 7, ESTRUCTURA, z=5)
        flecha(ax, [(x, 522), (x, 198)], ESTRUCTURA, 3, 11, 4)
    rotulo(ax, 178, 350, t("Trayectoria", "Track"), 150, ha="right")
    rotulo(ax, 536, 350, t("Trayectoria", "Track"), 150, ha="right")
    pegar_pieza(ax, *VELERO_PLANTA, (190, 462), relleno=FONDO, z=6)
    # Morro hacia el viento, que llega por la derecha. Ángulo exagerado.
    exagera = 24
    u = np.array([sin(radians(exagera)), -cos(radians(exagera))])
    c = np.array([548, 470.0])
    flecha(ax, [c, c + u * 300], NARANJA, 3, 11, 4.5)
    pegar_pieza(ax, *VELERO_PLANTA, tuple(c - u * 8), .94, -exagera, relleno=FONDO, z=6)
    linea(ax, arco(*c, 170, 90, 90 - exagera), NARANJA, 2, 5)
    negrita(ax, *(c + u * 300 + (4, -16)), t("Rumbo", "Heading"), 110, color=NARANJA_TEXTO)
    rotulo(ax, 607, 392, t("Ángulo de\ncorrección,\nexagerado", "Correction\nangle,\nexaggerated"), 133,
           ha="left")
    negrita(ax, 190, 562, t("Rumbo = trayectoria", "Heading = track"), 330)
    negrita(ax, 552, 554, t("Morro hacia el viento", "Nose into wind"), 330)
    rotulo(ax, 552, 582, t("Trayectoria sobre el eje de pista", "Track along the centre line"), 366)

    x0, x1 = 758, 1212
    negrita(ax, (x0 + x1) / 2, 102, t("Corrección del rumbo", "Heading correction"), 400, fontsize=CUERPO + 1.5)
    rotulo(ax, (x0 + x1) / 2, 138, t(f"Velocidad aerodinámica: {V} km/h", f"Airspeed: {V} km/h"), 440)
    flecha(ax, [(838, 172), (764, 172)], NARANJA, 4.4, 12)
    negrita(ax, 850, 172, t(f"Viento de la derecha: {W} km/h", f"Wind from the right: {W} km/h"), 360, ha="left")
    for y, angulo in ((198, 30), (328, 45), (458, 90)):
        corr, suelo = deriva(V, W, angulo)
        caja(ax, x0, y, x1, y + 118, "#E7F0F2", ESTRUCTURA, 1.4, 3)
        negrita(ax, (x0 + x1) / 2, y + 23, t(f"Viento a {angulo}° del eje de pista", f"Wind at {angulo}° to the runway"),
                440, fontsize=CUERPO)
        for dy, texto, valor, tinta in (
                (59, t("Corrección de rumbo", "Heading correction"), f"≈ {corr:.0f}°", NARANJA_TEXTO),
                (93, t("Velocidad sobre el suelo", "Ground speed"), f"≈ {suelo:.0f} km/h", ESTRUCTURA)):
            rotulo(ax, x0 + 16, y + dy, texto, 300, ha="left")
            negrita(ax, x1 - 16, y + dy, valor, 130, ha="right", color=tinta)

    negrita(ax, 30, 636, t("Justo antes de la toma", "Just before touchdown"), 560, ha="left", fontsize=CUERPO + 1.5)
    for y, a, b in ((680, t("Pedal", "Rudder"), t("Alinea el morro con el eje de pista.",
                                                  "Align the nose with the centre line.")),
                    (716, t("Alerón", "Aileron"), t("Baja el ala de barlovento, sólo lo necesario.",
                                                    "Lower the into-wind wing, only as needed."))):
        negrita(ax, 30, y, a, 90, ha="left")
        rotulo(ax, 124, y, b, 480, ha="left")
    negrita(ax, 30, 774, t("La rueda principal debe tocar\nsin deriva lateral.",
                           "The main wheel must touch down\nwith no sideways drift."), 560, ha="left")
    pegar_arte(ax, "06-cap06-viento-cruzado", (600, 660, 1150, 757), z=5)
    linea(ax, [(640, 822), (708, 759), (1074, 759), (1142, 822)], ESTRUCTURA, 1.4)
    linea(ax, [(877, 768), (877, 822)], ESTRUCTURA, 2.4, linestyle=(0, (3, 2)), dash_capstyle="butt")
    negrita(ax, 877, 640, t("Vista desde atrás", "View from behind"), 260)
    negrita(ax, 1110, 648, t("Viento", "Wind"), 120)
    flecha(ax, [(1166, 680), (1050, 680)], NARANJA, 4.4, 12)
    return guardar_svg(fig, destino("06-cap06-viento-cruzado.svg"), decimales=1)


# --------------------------------------------------------------------------
# cap07 — Franjas de decisión tras una rotura de cable
# --------------------------------------------------------------------------
def emergencia_altura():
    """Dos columnas de franjas de altura AGL: torno y remolque por avión."""
    fig, ax = plt.subplots(figsize=(ANCHO_PULGADAS, ANCHO_PULGADAS * 0.72))
    fig.subplots_adjust(left=.095, right=.995, bottom=.01, top=.995)
    ax.set_xlim(0, 10.35)
    ax.set_ylim(-42, 303)
    for lado in ("top", "right", "bottom"):
        ax.spines[lado].set_visible(False)
    ax.spines["left"].set_linewidth(1.3)
    ax.set_xticks([])
    ax.set_yticks([0, 50, 70, 100, 150, 200, 250])
    ax.tick_params(labelsize=MENOR, width=1.1)
    ax.set_ylabel(t("altura sobre el terreno (m AGL)", "height above ground (m AGL)"), fontsize=MENOR + .5)

    RECTO, CORTO, NORMAL = "#F6CAC1", "#F6D69E", "#D5EADF"
    franjas = {
        "torno": [
            (0, 150, RECTO, t("Recto por delante,\nen la pista restante\no en campo libre.\nNunca virar de vuelta.",
                              "Straight ahead, on\nthe remaining runway\nor a clear field.\nNever turn back.")),
            (150, 200, CORTO, t("Circuito abreviado muy\nrecortado (alabeo ≤ 30°)",
                                "Very short circuit\n(bank ≤ 30°)")),
            (200, 280, NORMAL, t("Circuito abreviado\nestándar", "Standard short\ncircuit")),
        ],
        "remolque": [
            (0, 70, RECTO, t("Recto por delante\n(cambios de rumbo ≤ 30°)", "Straight ahead\n(heading changes ≤ 30°)")),
            (70, 150, CORTO, t("Retorno con viraje hacia\nel viento cruzado (≈ 45°)\no aproximación recortada\na un campo alternativo",
                               "Turn back into the\ncrosswind (≈ 45° bank)\nor short approach\nto another field")),
            (150, 280, NORMAL, t("Circuito recortado o normal,\naterrizando de cara al viento",
                                 "Short or normal circuit,\nlanding into wind")),
        ],
    }
    columnas = {"torno": (0.35, 4.2), "remolque": (5.35, 9.2)}
    titulos = {"torno": t("Lanzamiento por torno", "Winch launch"),
               "remolque": t("Remolque por avión", "Aerotow")}
    for clave, (x0, x1) in columnas.items():
        for y0, y1, color, texto in franjas[clave]:
            ax.add_patch(mpatches.Rectangle((x0, y0), x1 - x0, y1 - y0, facecolor=color,
                                            edgecolor=ESTRUCTURA, lw=1.2))
            ax.text((x0 + x1) / 2, (y0 + y1) / 2, texto, fontsize=MENOR + .5, color=TEXTO,
                    ha="center", va="center", linespacing=1.2)
        ax.text((x0 + x1) / 2, 292, titulos[clave], fontsize=CUERPO + 1, color=ESTRUCTURA,
                ha="center", va="center", fontweight="bold")
    # Cotas en pies, al lado de cada límite.
    for metros, x in ((150, 4.2), (200, 4.2), (70, 9.2), (150, 9.2)):
        ax.plot([x, x + .12], [metros, metros], color=ESTRUCTURA, lw=1.2)
        ax.text(x + .17, metros, f"≈ {round(metros * 3.2808, -1):.0f} ft", fontsize=MENOR, color=TEXTO,
                ha="left", va="center")
    ax.text(4.75, -24, t("Primero, siempre: bajar el morro y recuperar velocidad.\n"
                         "Valores formativos: mandan el AFM y las instrucciones del campo.",
                         "First, always: lower the nose and regain speed.\n"
                         "Training values: the AFM and local instructions prevail."),
            fontsize=MENOR + .5, color=ESTRUCTURA, ha="center", va="center", linespacing=1.3)
    ax.plot([0, 9.6], [0, 0], color=ESTRUCTURA, lw=1.6)
    ax.spines["left"].set_bounds(0, 280)
    return guardar_svg(fig, destino("06-cap07-emergencia-altura.svg"))


# --------------------------------------------------------------------------
# cap07 — Lastre asimétrico
# --------------------------------------------------------------------------
def lastre_asimetrico():
    """Visto desde atrás, como lo siente el piloto: palanca y pedal van al mismo lado que la flecha."""
    fig, ax = lienzo_pixeles((12, 88, 1212, 806))
    pegar_arte(ax, "06-cap07-lastre-asimetrico")
    # Desde atrás no se ve la cabina: el cono de cola y la deriva van delante.
    giro = 11
    ax.add_patch(mpatches.Ellipse((624, 388), 80, 100, angle=-giro, facecolor=FONDO,
                                  edgecolor=ESTRUCTURA, lw=1.5, zorder=3))
    arriba = np.array([-sin(radians(giro)), -cos(radians(giro))])
    lado = np.array([-arriba[1], arriba[0]])
    cola = np.array([621, 376.0])
    punta = cola + arriba * 126
    deriva_ = [cola - lado * 12, punta - lado * 7, punta + lado * 7, cola + lado * 12]
    poligono(ax, deriva_, FONDO, 4, ESTRUCTURA, 1.5)
    linea(ax, [cola + arriba * 6, punta - arriba * 4], ESTRUCTURA, 1, 4.1)
    ax.add_patch(mpatches.Ellipse(tuple(cola), 28, 32, angle=-giro, facecolor="#CBDDE3",
                                  edgecolor=ESTRUCTURA, lw=1.4, zorder=4.2))
    flecha_ancha(ax, (994, 262), (994, 172), 15, ESTRUCTURA)
    negrita(ax, 994, 136, t("Alerón hacia arriba", "Aileron up"), 330, fontsize=CUERPO + 1.5)
    negrita(ax, 1004, 384, t("Ala ligera, elevada", "Light wing, raised"), 330)
    flecha_ancha(ax, (246, 500), (246, 596), 15, NARANJA)
    negrita(ax, 246, 632, t("Alerón hacia abajo", "Aileron down"), 330, fontsize=CUERPO + 1.5, color=NARANJA_TEXTO)
    negrita(ax, 246, 674, t("Ala con agua retenida, caída", "Wing retaining water, low"), 420)
    flecha_ancha(ax, (734, 536), (1100, 536), 15, ESTRUCTURA, cabeza=1.6)
    negrita(ax, 916, 586, t("Palanca y pedal", "Stick and rudder"), 340, fontsize=CUERPO + 1.5)
    rotulo(ax, 916, 624, t("hacia el ala ligera", "towards the light wing"), 340, fontsize=CUERPO)
    rotulo(ax, 30, 116, t("Vista desde atrás", "View from behind"), 260, ha="left", fontsize=CUERPO)
    linea(ax, [(30, 718), (1194, 718)], ESTRUCTURA, 1.2)
    negrita(ax, 612, 760, t("Aproximación +15–20 km/h  ·  Virajes suaves hacia el ala ligera  ·  Alas niveladas en la toma",
                            "Approach +15–20 km/h  ·  Gentle turns towards the light wing  ·  Wings level at touchdown"), 1180)
    return guardar_svg(fig, destino("06-cap07-lastre-asimetrico.svg"), decimales=1)


# --------------------------------------------------------------------------
# cap08 — La caída con paracaídas
# --------------------------------------------------------------------------
def paracaidas():
    """Los cinco puntos de contacto. Se publica al 80 % del ancho."""
    f = 1 / .80
    fig, ax = lienzo_pixeles((0, 84, 912, 1146))
    pegar_arte(ax, "06-cap08-paracaidas")
    negrita(ax, 640, 106, t("PLF: cinco puntos de contacto", "PLF: five points of contact"), 470,
            fontsize=CUERPO * f)
    for n, y, y0, texto in ((5, 314, 317, t("Dorsal ancho", "Latissimus\ndorsi")), (4, 478, 478.5, t("Glúteo", "Buttock")),
                            (3, 580, 579, t("Cara externa\ndel muslo", "Outer side\nof the thigh")),
                            (2, 688, 688.5, t("Cara externa de\nla pantorrilla", "Outer side\nof the calf")),
                            (1, 804, 805.5, t("Antepiés", "Balls of\nthe feet"))):
        linea(ax, [(636, y0), (652, y0)], NARANJA, 1.6, 2)
        alto = 36 if "\n" in texto else 30
        caja(ax, 646, y - alto, 906, y + alto, z=4, radio=16)
        insignia(ax, 681, y, str(n), 23, 15)
        negrita(ax, 713, y, texto, 188, ha="left", fontsize=MENOR * f, linespacing=1.05)
    return guardar_svg(fig, destino("06-cap08-paracaidas.svg"), decimales=1)


# --------------------------------------------------------------------------
# cap08 — La secuencia de salto
# --------------------------------------------------------------------------
def secuencia_salto(archivo="06-cap08-secuencia-salto.svg"):
    fig, ax = lienzo_pixeles((4, 4, 1130, 828))
    pegar_arte(ax, "06-cap08-secuencia-salto")
    pasos = (
        (t("Desprende la cúpula", "Jettison the canopy"),
         t("Sigue el manual de vuelo del planeador.", "Follow the sailplane's flight manual.")),
        (t("Suelta los cinturones del planeador", "Release the sailplane's harness"),
         t("El arnés del paracaídas se queda contigo.", "The parachute harness stays with you.")),
        (t("Sal de la cabina", "Leave the cockpit"),
         t("Aléjate del fuselaje y de la cola.", "Get clear of the fuselage and the tail.")),
        (t("Acciona la anilla", "Pull the ripcord"),
         t("Sigue las indicaciones del manual del paracaídas.", "Follow the parachute manual.")),
        (t("Campana desplegada", "Parachute open"),
         t("Localiza los obstáculos y prepara la toma de tierra.", "Look for obstacles and prepare to land.")))
    linea(ax, [(43, 83), (43, 748)], ACERO, 2.2, 3)
    for n, (titulo, texto) in enumerate(pasos):
        y = 83 + 166.2 * n
        insignia(ax, 43, y, str(n + 1), 31, CUERPO + 5)
        negrita(ax, 374, y - 24, titulo, 740, ha="left", fontsize=CUERPO + 4)
        rotulo(ax, 374, y + 26, texto, 740, ha="left", fontsize=CUERPO + 1)
        if n:
            linea(ax, [(98, y - 83), (1122, y - 83)], ACERO, 1.0)
    return guardar_svg(fig, destino(archivo), decimales=1)


FIGURAS = {
    "06-cap01-prevuelo": prevuelo,
    "06-cap02-torno-fases": torno_fases,
    "06-cap02-aerotow-posicion": aerotow_posicion,
    "06-cap02-boxing-wake": boxing_wake,
    "06-cap03-centrado-termica": centrado_termica,
    "06-cap03-onda-esquema": onda_esquema,
    "06-cap04-circuito-estandar": circuito_estandar,
    "06-cap04-aerofrenos-angulo": aerofrenos_angulo,
    "06-cap04-pio-cabeceo": pio_cabeceo,
    "06-cap05-7s-campo": siete_s,
    "06-cap06-escaneo-visual": escaneo_visual,
    "06-cap06-viento-cruzado": viento_cruzado,
    "06-cap07-emergencia-altura": emergencia_altura,
    "06-cap07-lastre-asimetrico": lastre_asimetrico,
    "06-cap08-paracaidas": paracaidas,
    "06-cap08-secuencia-salto": secuencia_salto,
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
    for nombre in (argv or list(FIGURAS)):
        if nombre not in FIGURAS:
            raise SystemExit(f"No conozco «{nombre}». Disponibles: {', '.join(FIGURAS)}")
        ruta = FIGURAS[nombre]()
        print(f"✓ {ruta.name} ({ruta.stat().st_size / 1024:.0f} KB)")


if __name__ == "__main__":
    main(sys.argv)
