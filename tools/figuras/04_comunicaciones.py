#!/usr/bin/env python3
"""Figuras técnicas del libro 04 — Comunicaciones.

⚠️ **Todas las cifras y frases salen del propio capítulo y sus fuentes verificadas.**
Si el texto cambia una frecuencia o una fraseología, hay que cambiarla aquí y regenerar.

Siguen el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`. Hay dos clases:

* **Por código** (viento magnético y geográfico, estructura de la llamada de
  emergencia): se dibujan enteras.
* **Dibujos**: el fondo es el calco de un modelo ilustrado (`arte/04-cap*.svg`, ver
  `modelos_04.py`) y aquí se añade lo que tiene que ser exacto: rótulos, relojes,
  pantallas de radio y trayectorias. Las coordenadas son píxeles del modelo, con el
  origen arriba a la izquierda.

La carta de puntos de notificación es la oficial de ENAIRE y no pasa por aquí.

Los rótulos van en los dos idiomas con `t(español, inglés)`; uno que no cabe en su
sitio detiene el script.

Uso:
    python3 tools/figuras/04_comunicaciones.py [--lang en] [--salida DIR] [nombre ...]

Con `--salida` escribe en `DIR/es` o `DIR/en` en lugar de en `imagenes/`, para
revisar antes de publicar.
"""

import sys
from math import cos, radians, sin
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import matplotlib.patches as mpatches
import numpy as np
from matplotlib.font_manager import FontProperties
from matplotlib.path import Path as Trazado
from matplotlib.textpath import TextPath

from esquemas import BLANCO, disco, filete, lienzo_pixeles, linea, pegar_arte, poligono
from esquemas import rotulo as rotulo_comun
from estilo import (
    ANCHO_PULGADAS, HOJA, MARINO, NARANJA, NARANJA_TEXTO, TEXTO, VERDE_AZULADO,
    guardar_svg, usar_estilo,
)

FONDO = HOJA
ESTRUCTURA = MARINO
CUERPO, MENOR = 11, 9.5
AZUL = "#2767A8"
AZUL_CLARO = "#E3EAEF"
NARANJA_CLARO = "#FCE9D9"
ESFERA = "#455C69"
PANTALLA = "#1A2A3C"
FLECHA_TEXTO = ["Roboto Condensed", "DejaVu Sans"]     # la primera no trae «→»

RAIZ = Path(__file__).resolve().parent.parent.parent
DESTINOS = {
    "es": RAIZ / "04-comunicaciones" / "imagenes",
    "en": RAIZ / "en" / "04-communications" / "imagenes",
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


def flecha(ax, puntos, color=ESTRUCTURA, lw=2.0, punta=7.0, z=6, halo=None, **kw):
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


def curva(p0, p1, p2, p3, n=50):
    """Puntos de una Bézier cúbica."""
    s = np.linspace(0, 1, n)[:, None]
    p0, p1, p2, p3 = (np.array(p, float) for p in (p0, p1, p2, p3))
    return (1 - s) ** 3 * p0 + 3 * s * (1 - s) ** 2 * p1 + 3 * s ** 2 * (1 - s) * p2 + s ** 3 * p3


def caja(ax, x0, y0, x1, y1, relleno=FONDO, borde=ESTRUCTURA, lw=1.6, z=5, radio=12):
    ax.add_patch(mpatches.FancyBboxPatch(
        (x0, y0), x1 - x0, y1 - y0, boxstyle=f"round,pad=0,rounding_size={radio}",
        facecolor=relleno, edgecolor=borde, lw=lw, zorder=z))


def insignia(ax, x, y, texto, r=25, tam=CUERPO + 3, relleno=ESTRUCTURA, z=7):
    disco(ax, x, y, r, relleno, z=z)
    rotulo(ax, x, y + r * .04, texto, fontsize=tam, fontweight="bold", color=BLANCO, zorder=z + 1)


def bocadillo(ax, x0, y0, x1, y1, pico, relleno=BLANCO, borde=ESTRUCTURA, z=5, lw=1.6, radio=12):
    """Caja redondeada con pico: `pico` = (x, x, (x, y)), en el lado de abajo."""
    caja(ax, x0, y0, x1, y1, relleno, borde, lw, z, radio)
    a, b, fin = pico
    poligono(ax, [(a, y1 - 3), (a, y1), fin, (b, y1), (b, y1 - 3)], relleno, z + .1)
    linea(ax, [(a, y1), fin, (b, y1)], borde, lw, z + .2)


def reloj(ax, cx, cy, rx, ry, aguja, marcas=range(-150, 151, 25), color=ESFERA, z=3, lw=1.8):
    """Reloj sin cifras: en un panel visto de lejos no se leerían a 9 pt."""
    def p(grados, k):
        return cx + rx * k * sin(radians(grados)), cy - ry * k * cos(radians(grados))
    for g in marcas:
        linea(ax, [p(g, .80), p(g, .95)], BLANCO, .8, z)
    linea(ax, [p(aguja + 180, .18), p(aguja, .70)], BLANCO, lw, z)
    disco(ax, cx, cy, min(rx, ry) * .10, BLANCO, z=z + .1)


def pantalla(ax, x, y, texto, tam, color=BLANCO, **kw):
    rotulo(ax, x, y, texto, **{"fontsize": tam, "color": color, "fontweight": "bold", **kw})


# --------------------------------------------------------------------------
# cap01 — Micrófono y PTT
# --------------------------------------------------------------------------
def disciplina_radio():
    """Micrófono cerca de la boca, PTT pulsado y TX encendido mientras se emite.

    Los relojes van sin cifras y los mandos de la radio sólo con las que existen.
    """
    fig, ax = lienzo_pixeles((0, 0, 1152, 864))
    pegar_arte(ax, "04-cap01-disciplina-radio")
    filete(ax, 9, 70, 1139, 853, tapa=9)
    x = 576
    medio = rotulo(ax, x, 36, t("Uso correcto del micrófono y del PTT", "Using the microphone and the PTT"),
                   820, fontsize=CUERPO + 7, fontweight="bold", color=ESTRUCTURA)
    caja_t = medio.get_window_extent(fig.canvas.get_renderer()).transformed(ax.transData.inverted())
    for a, b in ((22, caja_t.x0 - 22), (caja_t.x1 + 22, 1130)):
        linea(ax, [(a, 36), (b, 36)], ESTRUCTURA, 1.6)
    for n, x0, y0, x1, y1, texto, a, b in (
            (1, 414, 88, 692, 166, t("Micrófono\ncerca de la boca", "Microphone\nclose to the mouth"), (424, 164), (376, 201)),
            (2, 497, 229, 735, 300, t("Mantén pulsado\nel PTT", "Hold down\nthe PTT"), (660, 298), (722, 350))):
        flecha(ax, [a, b], lw=3, punta=11, halo=FONDO)
        caja(ax, x0, y0, x1, y1, FONDO, z=6.5)
        insignia(ax, x0 + 34, (y0 + y1) / 2, str(n), 22, CUERPO + 3)
        negrita(ax, x0 + 66, (y0 + y1) / 2 + 1, texto, x1 - x0 - 70, ha="left")
    reloj(ax, 945, 173, 53, 63, -125)
    reloj(ax, 1074, 169, 59, 72, 60, range(0, 360, 36))
    # Horizonte artificial nivelado.
    cielo = [(820 + 30 * cos(radians(a)), 272 - 40 * sin(radians(a))) for a in range(0, 181, 6)]
    poligono(ax, cielo, "#92B9D6", 3)
    linea(ax, [(790, 272), (850, 272)], BLANCO, 1.2, 3.1)
    linea(ax, [(800, 278), (814, 278), (820, 284), (826, 278), (840, 278)], NARANJA, 1.6, 3.2)
    pantalla(ax, 940, 291, "VOL", MENOR)
    pantalla(ax, 927, 385, "SQL", MENOR)
    pantalla(ax, 990, 326, "COM", MENOR, ha="left", rotation=-4)
    pantalla(ax, 988, 357, "118.505", CUERPO + 2, ha="left", rotation=-4)
    poligono(ax, [(1035, 402), (1109, 414), (1107, 493), (1029, 479)], NARANJA, 3)
    pantalla(ax, 1070, 448, "TX", CUERPO + 8, rotation=-7)
    negrita(ax, 1050, 578, t("TX encendido:\nestás emitiendo", "TX lit: you are\ntransmitting"), 190)
    flecha(ax, [(1058, 548), (1064, 500)], NARANJA, 1.8, 8, halo=FONDO)
    return guardar_svg(fig, destino("04-cap01-disciplina-radio.svg"), decimales=1)


# --------------------------------------------------------------------------
# cap02 — Cambio de frecuencia
# --------------------------------------------------------------------------
def cambio_frecuencia():
    """Salida de espacio controlado: petición, instrucción y colación.

    La frecuencia es la de Air Marugán, 123,500 MHz (`cap02`, «Cambio y abandono
    de frecuencia»).
    """
    fig, ax = lienzo_pixeles((0, 58, 1152, 782))
    pegar_arte(ax, "04-cap02-cambio-frecuencia")
    rotulo(ax, 576, 91, t("Salida del espacio aéreo controlado", "Leaving controlled airspace"), 900,
           fontsize=CUERPO + 6, fontweight="bold", color=ESTRUCTURA)
    negrita(ax, 292, 162, t("Espacio aéreo controlado", "Controlled airspace"), 480, fontsize=CUERPO + 2)
    rotulo(ax, 292, 198, t("Sector de Ávila", "Ávila sector"), 300, fontsize=CUERPO, color=ESTRUCTURA)
    negrita(ax, 850, 162, t("Espacio aéreo no controlado", "Uncontrolled airspace"), 480, fontsize=CUERPO + 2)
    frecuencia = t("123,500", "123.500")
    pasos = (
        (22, 340, ESTRUCTURA, FONDO, t("Piloto", "Pilot"),
         t("… abandonando espacio\naéreo controlado por el\nsector de Ávila, solicito\ncambio de frecuencia.",
           "… leaving controlled\nairspace via the Ávila\nsector, request\nfrequency change.")),
        (417, 735, NARANJA, FONDO, t("Controlador", "Controller"),
         t(f"… cambie a frecuencia\nde autoinformación\n{frecuencia}, buen vuelo.",
           f"… change to blind\nbroadcast frequency\n{frecuencia}, good flight.")),
        (812, 1130, ESTRUCTURA, "#DFE7ED", t("Colación", "Readback"),
         t(f"Cambiando a {frecuencia},\nmuchas gracias y buen\ndía, EC-DPE.",
           f"Changing to {frecuencia},\nthank you and good\nday, EC-DPE.")))
    for n, (x0, x1, color, relleno, quien, texto) in enumerate(pasos, 1):
        insignia(ax, x0 + 44, 556, str(n), 23, relleno=color)
        negrita(ax, x0 + 78, 557, quien, 230, ha="left", fontsize=CUERPO + 1,
                color=NARANJA_TEXTO if color == NARANJA else color)
        bocadillo(ax, x0, 590, x1, 738, (x0 + 58, x0 + 92, (x0 + 62, 768)), relleno, color)
        rotulo(ax, x0 + 18, 664, texto, 292, ha="left", fontsize=CUERPO)
    for x in (366, 761):
        linea(ax, [(x, 640), (x + 24, 664), (x, 688)], ESTRUCTURA, 3)
    return guardar_svg(fig, destino("04-cap02-cambio-frecuencia.svg"), decimales=1)


# --------------------------------------------------------------------------
# cap02 — Escucha previa
# --------------------------------------------------------------------------
def altavoz(ax, x, y, z=8):
    poligono(ax, [(x, y - 5), (x + 7, y - 5), (x + 15, y - 12), (x + 15, y + 12), (x + 7, y + 5), (x, y + 5)],
             "#CDD6DC", z, ESTRUCTURA, 1.1)
    for r in (6, 11):
        linea(ax, [(x + 17 + r * cos(radians(a)), y + r * sin(radians(a))) for a in range(-50, 51, 10)],
              ESTRUCTURA, 1.1, z)


def _pista(ax):
    """Pista 27 vista de lado: contorno, umbrales, eje y designador, en perspectiva."""
    esquinas = np.array([(508, 388), (569, 371), (1038, 416), (988, 448)], float)   # u, v = 00, 01, 11, 10
    ec, res = [], []
    for (u, v), (x, y) in zip(((0, 0), (0, 1), (1, 1), (1, 0)), esquinas):
        ec += [[u, v, 1, 0, 0, 0, -u * x, -v * x], [0, 0, 0, u, v, 1, -u * y, -v * y]]
        res += [x, y]
    h = np.append(np.linalg.solve(np.array(ec), res), 1).reshape(3, 3)

    def p(uv):
        q = np.c_[np.atleast_2d(uv), np.ones(len(np.atleast_2d(uv)))] @ h.T
        return q[:, :2] / q[:, 2:]
    poligono(ax, esquinas, "none", 1.6, "#7A91A5", 1.2)
    gris = "#5B758A"
    for k in range(6):
        v = .12 + k * .14
        for a, b in ((.035, .10), (.90, .965)):
            poligono(ax, p([(a, v), (b, v), (b, v + .07), (a, v + .07)]), gris, 1.6)
    for u in np.arange(.15, .76, .075):
        poligono(ax, p([(u, .475), (u + .04, .475), (u + .04, .525), (u, .525)]), gris, 1.6)
    # El 27 se lee desde el avión que aterriza hacia el oeste: su base mira al umbral este.
    letras = TextPath((0, 0), "27", size=1, prop=FontProperties(family="Roboto Condensed", weight="bold"))
    c = letras.get_extents()
    x = (letras.vertices[:, 0] - c.x0) / c.width
    y = (letras.vertices[:, 1] - c.y0) / c.height
    ax.add_patch(mpatches.PathPatch(Trazado(p(np.c_[.885 - .06 * y, .22 + .56 * x]), letras.codes),
                                    facecolor=gris, lw=0, zorder=1.6))


def frecuencia_correcta():
    """Tres llamadas que dan la pista, el viento y el tráfico antes de llegar.

    Pista 27 con viento de 260°: el remolque despega hacia el oeste (izquierda), el
    viento en cola izquierda va hacia el este por el lado sur y la manga apunta al este.
    """
    fig, ax = lienzo_pixeles((0, 58, 1152, 894))
    pegar_arte(ax, "04-cap02-frecuencia-correcta")
    filete(ax, 0, 58, 1152, 894)
    _pista(ax)
    for a, b in ((232, 303), (472, 534), (806, 880), (1054, 1152)):     # horizonte
        linea(ax, [(a, 313), (b, 313)], "#A6B8C5", 1.2, .5)
    linea(ax, [(278, 253), (352, 292)], ESTRUCTURA, .9, 2)               # cable de remolque
    for x0, y0, x1, y1, pico, texto in (
            (272, 88, 472, 196, (322, 352, (327, 222)),
             t("Remolque\ndespegando,\npista 27.", "Aerotow\ntaking off,\nrunway 27.")),
            (532, 233, 806, 345, (626, 656, (620, 427)),
             t("Velero EC-ABC,\nviento en cola\nizquierda, pista 27.",
               "Glider EC-ABC,\nleft-hand downwind,\nrunway 27.")),
            (842, 134, 1100, 246, (958, 988, (966, 299)),
             t("Velero EC-JKL,\nfinal pista 27,\nviento 260° / 10 kt.",
               "Glider EC-JKL,\nfinal, runway 27,\nwind 260° / 10 kt."))):
        bocadillo(ax, x0, y0, x1, y1, pico)
        altavoz(ax, x0 + 13, y0 + 28)
        rotulo(ax, x0 + 50, (y0 + y1) / 2 + 1, texto, x1 - x0 - 56, ha="left")
    for n, x, y in ((1, 466, 90), (2, 804, 235), (3, 1098, 136)):
        insignia(ax, x, y, str(n), 18, CUERPO)
    pantalla(ax, 589, 640, "123.500", CUERPO, ESTRUCTURA, rotation=-3)
    caja(ax, 566, 657, 610, 681, "#1E7F4F", "none", 0, 7, 4)
    pantalla(ax, 588, 669.5, "RX", MENOR)

    caja(ax, 30, 760, 1122, 874, FONDO, z=.9)
    columnas = (
        (116, 275, t("Pista en uso: 27", "Runway in use: 27"),
         t("Las llamadas te dicen\ncuál está activa.", "The calls tell you\nwhich one is active.")),
        (492, 262, t("Viento: 260° / 10 kt", "Wind: 260° / 10 kt"),
         t("Confirmado por radio\ny por la manga.", "Confirmed by radio\nand by the windsock.")),
        (840, 274, t("Densidad de tráfico", "Traffic density"),
         t("Remolque y circuito\nantes de llegar.", "Aerotow and circuit\nbefore you arrive.")))
    for x, ancho, titulo, texto in columnas:
        negrita(ax, x, 783, titulo, ancho, ha="left", fontsize=CUERPO + .5)
        rotulo(ax, x, 830, texto, ancho, ha="left")
    for x in (405, 757):
        linea(ax, [(x, 774), (x, 860)], "#7E96A8", 1.2)
    return guardar_svg(fig, destino("04-cap02-frecuencia-correcta.svg"), decimales=1)


# --------------------------------------------------------------------------
# cap03 — Luz TX
# --------------------------------------------------------------------------
def luz_tx():
    """Al soltar el PTT, el indicador TX tiene que apagarse (`cap03`, micrófono bloqueado).

    La flecha va de la radio que emite a la misma radio después de soltar.
    """
    fig, ax = lienzo_pixeles((10, 20, 1334, 738))
    pegar_arte(ax, "04-cap03-luz-tx")
    pegar_arte(ax, "04-cap03-radio", z=5.5)
    reloj(ax, 485, 105, 56, 56, -110)
    reloj(ax, 664, 108, 60, 60, 65, range(0, 360, 36))
    # Encendido y apagado se distinguen también en gris: recuadro lleno o trazo discontinuo.
    caja(ax, 449, 212, 547, 268, NARANJA, "none", 0, 6, 4)
    pantalla(ax, 498, 245, "TX", CUERPO + 12)
    pantalla(ax, 625, 238, "123.500", CUERPO + 1)
    pantalla(ax, 530, 331, "PTT", MENOR)
    linea(ax, [(503, 333), (458, 341)], BLANCO, 1.4, 7)
    caja(ax, 792, 165, 1315, 385, FONDO, radio=26)
    pantalla(ax, 918, 265, "TX", CUERPO + 18, "#46596C")
    ax.add_patch(mpatches.Rectangle((836, 211), 165, 107, facecolor="none", edgecolor=BLANCO, lw=1.8,
                                    ls=(0, (3, 1.6)), zorder=8))
    caja(ax, 1236, 213, 1263, 233, "#46596C", ESTRUCTURA, 1, 8, 4)     # piloto apagado
    pantalla(ax, 1117, 263, "123.500", CUERPO + 3)
    flecha(ax, [(748, 242), (791, 242)], lw=5, punta=11, halo=FONDO, z=9)
    flecha(ax, [(1053, 388), (1053, 462)], lw=5, punta=13)
    caja(ax, 792, 466, 1315, 716, FONDO, radio=26)
    negrita(ax, 1053, 506, t("Comprobación visual", "Visual check"), 440, fontsize=CUERPO + 2)
    rotulo(ax, 822, 571, t("Suelta el botón PTT y comprueba\nque la indicación TX se apaga.",
                           "Release the PTT button and check\nthat the TX indicator goes out."),
           480, ha="left", fontsize=CUERPO)
    disco(ax, 853, 659, 29, VERDE_AZULADO, z=6)
    linea(ax, [(840, 660), (849, 670), (867, 648)], BLANCO, 3.4, 7)
    negrita(ax, 897, 660, t("La transmisión ha finalizado.", "The transmission has ended."), 405,
            ha="left", fontsize=CUERPO)
    return guardar_svg(fig, destino("04-cap03-luz-tx.svg"), decimales=1)


# --------------------------------------------------------------------------
# cap04 — ATIS
# --------------------------------------------------------------------------
def atis_escucha():
    """Primero el ATIS y después una sola llamada a la Torre.

    Datos del boletín de Jerez de `cap04`: pista 02, viento 040°/10 kt, QNH 1018,
    información Bravo. Las pantallas dicen «ATIS» y «TWR»: el capítulo no da frecuencias.
    """
    fig, ax = lienzo_pixeles((-6, 84, 1158, 796))
    pegar_arte(ax, "04-cap04-atis-escucha")
    for n, x in ((1, 48), (2, 640)):
        insignia(ax, x, 138, str(n), 32, CUERPO + 9)
    negrita(ax, 296, 188, t("Escuchar ATIS", "Listen to ATIS"), 232, fontsize=CUERPO + 2)
    negrita(ax, 454, 739, t("Tomar nota", "Take notes"), 168, fontsize=CUERPO + 1)
    negrita(ax, 1013, 365, t("Cambiar a Torre", "Change to Tower"), 234, fontsize=CUERPO + 1)
    negrita(ax, 1020, 721, t("Llamada única", "A single call"), 228, fontsize=CUERPO + 2)
    negrita(ax, 730, 215, t("Jerez Torre, velero EC-DPE,\na 10 millas al norte, con\ninformación Bravo, solicito…",
                            "Jerez Tower, glider EC-DPE,\n10 miles north, with\ninformation Bravo, request…"),
            405, ha="left", fontsize=CUERPO + 1.5, linespacing=1.4)
    # Borde del tablero de la segunda viñeta, donde el calco se ha rehecho.
    linea(ax, curva((797, 430), (775, 439), (757, 453), (744, 472)), ESTRUCTURA, 1.9)
    linea(ax, curva((799, 440), (782, 447), (768, 457), (757, 471)), ESTRUCTURA, 1.9)
    pantalla(ax, 402, 494, "ATIS", CUERPO, ESTRUCTURA)
    pantalla(ax, 996, 509, "TWR", CUERPO, ESTRUCTURA)
    negrita(ax, 313, 622, t("Pista 02\nViento 040°/10 kt\nQNH 1018\nInfo Bravo",
                            "Runway 02\nWind 040°/10 kt\nQNH 1018\nInfo Bravo"),
            198, rotation=-5)
    return guardar_svg(fig, destino("04-cap04-atis-escucha.svg"), decimales=1)


# --------------------------------------------------------------------------
# cap04 — QNH y QFE
# --------------------------------------------------------------------------
def _altimetro(ax, cx, cy, pies, ajuste):
    """Esfera exacta: una vuelta son 1.000 ft la aguja larga y 10.000 ft la corta."""
    def p(vueltas, r):
        a = 2 * np.pi * vueltas
        return cx + r * np.sin(a), cy - r * np.cos(a)
    for k in range(50):
        if 21 <= k <= 29 and k != 25:
            continue        # la ventanilla tapa el borde de abajo
        linea(ax, [p(k / 50, 141 if k % 5 else 143), p(k / 50, 131 if k % 5 else 124)], ESTRUCTURA,
              1.0 if k % 5 else 1.8, 3)
    for k in range(10):
        negrita(ax, *p(k / 10, 106 if k != 5 else 104), str(k), fontsize=CUERPO + 2)
    rotulo(ax, cx, cy + 58, "ft", color=ESTRUCTURA)
    for vueltas, largo, medio in ((pies / 10000, 74, 8), (pies / 1000, 112, 5.5)):
        u = np.array(p(vueltas, 1)) - (cx, cy)
        n = np.array([-u[1], u[0]]) * medio
        c = np.array([cx, cy])
        poligono(ax, [c - u * 28 + n, c + u * (largo - 16) + n, c + u * largo, c + u * (largo - 16) - n,
                      c - u * 28 - n], "#70889C", 9, ESTRUCTURA, 1.3)
    disco(ax, cx, cy, 10, "#70889C", ESTRUCTURA, 1.3, 9.5)
    negrita(ax, cx - 6 if ajuste.startswith("QNH") else cx - 5, 375, ajuste, 176)


def qnh_qfe():
    """En un campo a 2.000 ft: con QNH marca 2.000 ft; con QFE, cero.

    942 hPa es la presión estándar a 2.000 ft con 1013 hPa al nivel del mar.
    """
    fig, ax = lienzo_pixeles((14, 34, 1330, 728))
    pegar_arte(ax, "04-cap04-qnh-qfe")
    _altimetro(ax, 449, 208, 2000, "QNH 1013 hPa")
    _altimetro(ax, 873, 208, 0, "QFE 942 hPa")
    pies = t("2.000 ft", "2,000 ft")
    for x0, x1, color, ajuste, texto, enlace in (
            (26, 268, ESTRUCTURA, "QNH 1013 hPa",
             t(f"Indica {pies}:\nla elevación del\naeródromo\n(altitud AMSL).",
               f"Reads {pies}:\nthe aerodrome\nelevation\n(altitude AMSL)."), [(268, 206), (291, 214)]),
            (1072, 1318, VERDE_AZULADO, "QFE 942 hPa",
             t("Indica 0 ft: la\naltura sobre\nel campo.", "Reads 0 ft: the\nheight above\nthe aerodrome."),
             [(1072, 206), (1034, 218)])):
        alto = 172 + 39 * texto.count("\n")
        linea(ax, enlace, color, 1.6)
        caja(ax, x0, 104, x1, alto + 46, FONDO, color)
        linea(ax, [(x0, 158), (x1, 158)], color, 1.6, 6)
        negrita(ax, x0 + 16, 132, ajuste, x1 - x0 - 22, ha="left", fontsize=CUERPO + .5, color=color)
        rotulo(ax, x0 + 16, (158 + alto + 46) / 2, texto, x1 - x0 - 22, ha="left", fontsize=CUERPO)
    linea(ax, [*curva((484, 676), (590, 640), (640, 541), (766, 538)), (780, 538)], ESTRUCTURA, 2.6, 2)
    linea(ax, [(362, 538), (700, 538)], NARANJA, 1.8, ls=(0, (4, 2)))
    for a, b in ((602, 541), (602, 666)):
        flecha(ax, [(382, a), (382, b)], NARANJA, 2, 9)
    negrita(ax, 402, 596, pies, 130, ha="left", fontsize=CUERPO + 2, color=NARANJA_TEXTO)
    negrita(ax, 56, 625, t("Nivel medio del mar\n(0 ft MSL)", "Mean sea level\n(0 ft MSL)"), 300,
            ha="left", fontsize=CUERPO)
    negrita(ax, 1040, 590, t(f"Aeródromo a {pies} de elevación", f"Aerodrome elevation: {pies}"), 520,
            fontsize=CUERPO)
    return guardar_svg(fig, destino("04-cap04-qnh-qfe.svg"), decimales=1)


# --------------------------------------------------------------------------
# cap04 — Viento magnético y geográfico
# --------------------------------------------------------------------------
def viento_mag_geo():
    """Un mismo viento medido desde el norte geográfico (NG) y el magnético (NM).

    Fuente: `cap04`, «La dualidad del viento».
      * Rosa graduada cada 10°, sin omisiones ni duplicados.
      * El viento entra DESDE su dirección de procedencia: 228° V = 240° M.
      * Declinación de 12° W, exagerada para que se vea; en la Península va de ≈1° W
        a ≈2° E.
    """
    decl_w, viento_v, viento_m = 12, 228, 240
    assert viento_v + decl_w == viento_m
    fig, ax = lienzo_pixeles((0, 0, 1152, 508))
    cx, cy, R = 262, 262, 150

    def p(g, r):
        return cx + r * sin(radians(g)), cy - r * cos(radians(g))

    def arco(desde, hasta, r):
        return [p(g, r) for g in np.linspace(desde, hasta, 90)]
    disco(ax, cx, cy, R, FONDO, ESTRUCTURA, 2.0, 1)
    cardinales = {90: "E", 180: "S", 270: t("W", "W")}
    for g in range(0, 360, 10):
        largo = 14 if g % 30 == 0 else 8
        linea(ax, [p(g, R - largo), p(g, R)], ESTRUCTURA, 1.6 if g % 30 == 0 else .9, 2)
        if g % 30 == 0 and g:
            if g in cardinales:
                negrita(ax, *p(g, R + 20), cardinales[g], fontsize=CUERPO + 2)
            else:
                rotulo(ax, *p(g, R + 29), f"{g:03d}°")
    # Ejes norte y declinación.
    flecha(ax, [(cx, cy), p(0, R + 58)], lw=2.8, punta=12, z=5)
    flecha(ax, [(cx, cy), p(-decl_w, R + 52)], NARANJA, 2.8, 12, 4.9)
    negrita(ax, cx + 14, cy - R - 52, t("NG (000°)", "TN (000°)"), 130, ha="left", fontsize=CUERPO)
    x, y = p(-decl_w, R + 52)
    negrita(ax, x - 3, y - 18, t("NM", "MN"), 60, fontsize=CUERPO, color=NARANJA_TEXTO)
    linea(ax, arco(-decl_w, 0, 118), NARANJA, 2.2, 5)
    negrita(ax, 96, 58, t("Declinación\nmagnética (W)*", "Magnetic\nvariation (W)*"), 170, color=NARANJA_TEXTO)
    flecha(ax, curva((92, 88), (104, 148), (170, 156), p(-decl_w / 2, 121)), NARANJA, 1.3, 6, 5.5, halo=FONDO)
    # Viento y sus dos medidas.
    flecha(ax, [p(viento_v, R - 3), p(viento_v, 12)], AZUL, 4.6, 14, 6)
    disco(ax, cx, cy, 8, ESTRUCTURA, z=7)
    flecha(ax, arco(0, viento_v - 4, 52), ESTRUCTURA, 1.8, 7, 4)
    flecha(ax, arco(-decl_w, viento_v - 2, 96), NARANJA, 1.8, 7, 4, ls=(0, (3.4, 1.8)))
    tapa = {"facecolor": FONDO, "edgecolor": "none", "pad": 1.5}
    negrita(ax, *p(92, 50), t("228° V", "228° T"), bbox=tapa)
    negrita(ax, *p(145, 96), "240° M", color=NARANJA_TEXTO, bbox=tapa)
    negrita(ax, 92, 454, t("Viento entrante\n(procede de aquí)", "Incoming wind\n(blows from here)"), 184, color=AZUL)
    flecha(ax, curva((92, 426), (94, 400), (112, 380), p(viento_v, R + 7)), AZUL, 1.5, 7, 5)

    x0, x1 = 500, 1136
    negrita(ax, x0 + 4, 40, t("El mismo viento real, dos lecturas", "The same real wind, two readings"), 620,
            ha="left", fontsize=CUERPO + 3)
    for y0, borde, tinta, relleno, titulo, texto in (
            (70, NARANJA, NARANJA_TEXTO, NARANJA_CLARO, t("Por radio: Torre y ATIS", "By radio: Tower and ATIS"),
             t("Referido al norte magnético (NM)\n→ «Viento 240°, 15 kt»\nCoincide con la pista y la brújula.",
               "Referenced to magnetic north (MN)\n→ “Wind 240°, 15 kt”\nMatches the runway and the compass.")),
            (248, ESTRUCTURA, ESTRUCTURA, AZUL_CLARO,
             t("Escrito: METAR, VOLMET y mapas", "Written: METAR, VOLMET and charts"),
             t("Referido al norte geográfico (NG)\n→ 228° V (ejemplo: 240° M − 12° W)\n"
               "El VOLMET lee los METAR (verdadero).",
               "Referenced to true north (TN)\n→ 228° T (example: 240° M − 12° W)\n"
               "VOLMET reads out the METARs (true)."))):
        caja(ax, x0, y0, x1, y0 + 162, relleno, borde)
        negrita(ax, x0 + 22, y0 + 27, titulo, 590, ha="left", fontsize=CUERPO + 1, color=tinta)
        rotulo(ax, x0 + 22, y0 + 102, texto, 590, ha="left", fontsize=CUERPO, linespacing=1.3,
               fontfamily=FLECHA_TEXTO)
    rotulo(ax, x0 + 4, 458, t("* Declinación exagerada (12° W) para que se vea.\n"
                              "   En la Península oscila entre ≈1° W y ≈2° E (AIP).",
                              "* Variation exaggerated (12° W) so that it can be seen.\n"
                              "   Across mainland Spain it is ≈1° W to ≈2° E (AIP)."), 630, ha="left")
    return guardar_svg(fig, destino("04-cap04-viento-mag-geo.svg"))


# --------------------------------------------------------------------------
# cap05 — Pistola de luces
# --------------------------------------------------------------------------
def senales_luces():
    """Luz verde fija de la torre hacia un planeador en vuelo. Sin rótulos."""
    fig, ax = lienzo_pixeles((0, 24, 1152, 864))
    pegar_arte(ax, "04-cap05-senales-luces")
    reloj(ax, 290, 495, 29, 29, 45, range(0, 360, 36), lw=1.4)
    reloj(ax, 209, 563, 33, 33, -100, lw=1.4)
    reloj(ax, 372, 545, 32, 32, 65, lw=1.4)
    return guardar_svg(fig, destino("04-cap05-senales-luces.svg"), decimales=1)


# --------------------------------------------------------------------------
# cap06 — Estructura de la llamada de emergencia
# --------------------------------------------------------------------------
def estructura_emergencia():
    """Orden de la llamada de socorro o urgencia, SERA.14095(b)(1)(ii) y (c)(1)(ii)."""
    pasos = (
        (t("1. A quién", "1. Whom"), t("Dependencia ATS (p. ej., Madrid Información)",
                                       "ATS unit (e.g. Madrid Information)")),
        (t("2. Quién", "2. Who"), t("Identificación y tipo (p. ej., Velero ASK-21, EC-DPE)",
                                    "Identification and type (e.g. Glider ASK-21, EC-DPE)")),
        (t("3. Qué pasa", "3. What"), t("Naturaleza del peligro o urgencia", "Nature of the distress or urgency")),
        (t("4. Intenciones", "4. Intentions"), t("Acción prevista y ayuda solicitada",
                                                 "What you will do and the help you need")),
        (t("5. Dónde", "5. Where"), t("Posición, altitud/FL y rumbo", "Position, altitude/FL and heading")),
        (t("6. Personas y otros datos", "6. Persons and other data"),
         t("Personas a bordo (POB) y otra información útil", "Persons on board (POB) and other useful information")))
    alto, hueco, cabeza = 74, 27, 92
    total = 14 + cabeza + len(pasos) * (alto + hueco) + 14
    fig, ax = lienzo_pixeles((0, 0, 864, total))
    x0, x1, cx = 90, 774, 432
    caja(ax, x0, 14, x1, 14 + cabeza, NARANJA)
    rotulo(ax, cx, 14 + cabeza / 2, t("MAYDAY ×3 (socorro) /\nPAN PAN ×3 (urgencia)",
                                      "MAYDAY ×3 (distress) /\nPAN PAN ×3 (urgency)"), 640,
           fontsize=CUERPO + 6, fontweight="bold", color=BLANCO)
    y = 14 + cabeza
    for n, (titulo, texto) in enumerate(pasos, 1):
        flecha(ax, [(cx, y), (cx, y + hueco - 1)], lw=2.6, punta=9)
        y += hueco
        clave = n == 3
        caja(ax, x0, y, x1, y + alto, NARANJA_CLARO if clave else "#EDF1F4", NARANJA if clave else ESTRUCTURA)
        negrita(ax, cx, y + 23, titulo, 640, fontsize=CUERPO + 4,
                color=NARANJA_TEXTO if clave else ESTRUCTURA)
        rotulo(ax, cx, y + 53, texto, 650, fontsize=CUERPO)
        y += alto
    return guardar_svg(fig, destino("04-cap06-estructura-emergencia.svg"))


# --------------------------------------------------------------------------
# cap06 — Interceptación, serie 1
# --------------------------------------------------------------------------
def interceptacion_serie1():
    """Serie 1 de SERA.11015, tabla S11-1: «Ha sido interceptado. Sígame»."""
    fig, ax = lienzo_pixeles((14, 128, 1138, 846))
    pegar_arte(ax, "04-cap06-interceptacion-serie1")
    flecha(ax, curva((453, 474), (490, 330), (466, 232), (340, 197)), VERDE_AZULADO, 3, 14, ls=(0, (2.6, 1.3)))
    flecha(ax, curva((703, 580), (706, 370), (672, 300), (537, 257)), ESTRUCTURA, 3, 14, ls=(0, (2.6, 1.3)))
    negrita(ax, 192, 158, t("Viraje horizontal lento", "Slow level turn"), 300, fontsize=CUERPO + 1,
            color=VERDE_AZULADO)
    rotulo(ax, 192, 188, t("hacia el rumbo deseado", "onto the desired heading"), 300, fontsize=CUERPO,
           color=VERDE_AZULADO)
    for n, x0, y0, x1, y1, titulo, texto, lema in (
            (1, 46, 326, 336, 512, t("Interceptor", "Interceptor"),
             t("Por delante y a la izquierda.\nAlabea y enciende y apaga\nlas luces.",
               "Ahead and to the left.\nRocks its wings and\nflashes its lights."),
             t("«Sígame»", "“Follow me”")),
            (2, 822, 440, 1130, 588, t("Planeador interceptado", "Intercepted glider"),
             t("Alabea y le sigue.", "Rocks its wings and follows."),
             t("«Comprendido, lo cumpliré»", "“Understood, will comply”"))):
        caja(ax, x0, y0, x1, y1, FONDO)
        cx = (x0 + x1) / 2
        negrita(ax, cx, y0 + 34, titulo, x1 - x0 - 26, fontsize=CUERPO)
        rotulo(ax, cx, (y0 + y1) / 2 + 4, texto, x1 - x0 - 14)
        negrita(ax, cx, y1 - 27, lema, x1 - x0 - 14)
        insignia(ax, x0 - 4, y0 - 4, str(n), 22)
    caja(ax, 70, 774, 1078, 834, NARANJA_CLARO, NARANJA)
    aviso = t("Además: notifica al ATS · llama en 121,500 MHz · selecciona 7700",
              "Also: notify ATS · call on 121.500 MHz · squawk 7700")
    marca = negrita(ax, 600, 804, aviso, 880, fontsize=CUERPO + 1, color=NARANJA_TEXTO)
    borde = marca.get_window_extent(fig.canvas.get_renderer()).transformed(ax.transData.inverted()).x0
    insignia(ax, borde - 34, 804, "!", 20, relleno=NARANJA)
    return guardar_svg(fig, destino("04-cap06-interceptacion-serie1.svg"), decimales=1)


# --------------------------------------------------------------------------
# cap07 — Bloqueo orográfico
# --------------------------------------------------------------------------
def bloqueo_montana():
    """La VHF va en línea recta: la sierra corta el enlace directo y el relé lo salva."""
    fig, ax = lienzo_pixeles((0, 66, 1493, 640))
    pegar_arte(ax, "04-cap07-bloqueo-montana")
    linea(ax, [(576, 455), (592, 446), (610, 434), (628, 421)], ESTRUCTURA, 2.2, 3)
    ax.axhspan(566, 640, facecolor="#E1E7EB", zorder=.5)
    linea(ax, [(221, 414), (634, 215)], AZUL, 2.8)
    flecha(ax, [(787, 217), (1259, 433)], AZUL, 2.8, 10)
    linea(ax, [(246, 432), (582, 440)], NARANJA, 2.8, ls=(0, (2.8, 1.5)))
    for s in (1, -1):
        linea(ax, [(586, 440 - 17 * s), (620, 440 + 17 * s)], NARANJA, 5, 7, solid_capstyle="butt")
    n = {"fontsize": CUERPO}
    negrita(ax, 746, 118, t("Aeronave puente\n(relé aéreo)", "Relay aircraft\n(airborne relay)"), 300, **n)
    negrita(ax, 158, 360, t("Planeador\nEC-DPE", "Glider\nEC-DPE"), 190, **n)
    negrita(ax, 1362, 372, t("Estación\nterrestre (FIS)", "Ground\nstation (FIS)"), 230, **n)
    relevo = t("Relé aéreo\nen línea recta", "Straight-line\nairborne relay")
    negrita(ax, 330, 222, relevo, 220, **n)
    flecha(ax, [(392, 262), (436, 304)], lw=1.8, punta=8)
    negrita(ax, 1140, 232, relevo, 220, **n)
    flecha(ax, [(1076, 272), (1038, 324)], lw=1.8, punta=8)
    negrita(ax, 546, 372, t("Enlace directo\nbloqueado", "Direct link\nblocked"), 240,
            color=NARANJA_TEXTO, **n)
    flecha(ax, [(462, 396), (442, 428)], NARANJA, 1.8, 8)
    negrita(ax, 292, 512, t("Valle", "Valley"), 120, **n)
    negrita(ax, 746, 470, t("Sierra", "Mountains"), 200, **n)
    negrita(ax, 1140, 512, t("Llanura", "Plain"), 130, **n)
    caja(ax, 110, 578, 1383, 630, FONDO)
    linea(ax, [(136, 604), (200, 604)], NARANJA, 2.8, 6, ls=(0, (2.8, 1.5)))
    rotulo(ax, 214, 605, t("Enlace directo (sin línea de vista)", "Direct link (no line of sight)"),
           540, ha="left")
    linea(ax, [(770, 604), (834, 604)], AZUL, 2.8, 6)
    rotulo(ax, 848, 605, t("Relé aéreo (con línea de vista)", "Airborne relay (with line of sight)"), 525, ha="left")
    return guardar_svg(fig, destino("04-cap07-bloqueo-montana.svg"), decimales=1)


FIGURAS = {
    "04-cap01-disciplina-radio": disciplina_radio,
    "04-cap02-cambio-frecuencia": cambio_frecuencia,
    "04-cap02-frecuencia-correcta": frecuencia_correcta,
    "04-cap03-luz-tx": luz_tx,
    "04-cap04-atis-escucha": atis_escucha,
    "04-cap04-qnh-qfe": qnh_qfe,
    "04-cap04-viento-mag-geo": viento_mag_geo,
    "04-cap05-senales-luces": senales_luces,
    "04-cap06-estructura-emergencia": estructura_emergencia,
    "04-cap06-interceptacion-serie1": interceptacion_serie1,
    "04-cap07-bloqueo-montana": bloqueo_montana,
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
