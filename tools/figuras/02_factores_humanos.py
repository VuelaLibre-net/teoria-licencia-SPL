#!/usr/bin/env python3
"""Figuras técnicas del libro 02 — Factores Humanos.

⚠️ **Todas las cifras salen del propio capítulo y de su fuente.** La tabla del
tiempo útil de conciencia es la de la FAA (FAA-H-8083-25C, cap. 17, fig. 17-1),
la misma que cita `cap04-uso-de-oxigeno.qmd`, y el descenso de 7.000 a 3.000 m a
5 m/s es el ejemplo de ese capítulo. Si el texto cambia una cifra, hay que
cambiarla aquí y regenerar.

Las quince siguen el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`. El dibujo es
el calco de un modelo ilustrado (`arte/02-cap*.svg`, ver `modelos_02.py`); este
script le añade encima lo que tiene que ser exacto: rótulos, cajas, llamadas,
escalas y agujas. Las coordenadas son píxeles del modelo, con el origen arriba a
la izquierda. Los rótulos van en los dos idiomas, cada uno con
`t(español, inglés)`; un rótulo que no cabe en su sitio detiene el script.

Uso:
    python3 tools/figuras/02_factores_humanos.py [--lang en] [--salida DIR] [nombre ...]

Con `--salida` escribe en `DIR/es` o `DIR/en` en lugar de en `imagenes/`, para
revisar antes de publicar.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.font_manager import FontProperties
from matplotlib.path import Path as Trazado
from matplotlib.textpath import TextPath
from matplotlib.ticker import FixedLocator, NullLocator

from esquemas import BLANCO, lienzo_pixeles, pegar_arte
from esquemas import rotulo as rotulo_comun
from estilo import (
    ACERO, ANCHO_PULGADAS, CREMA, MARINO, NARANJA, NARANJA_TEXTO,
    RESISTENCIA, TEXTO, VERDE_AZULADO, guardar_svg, usar_estilo,
)

FONDO = CREMA
ESTRUCTURA = MARINO
CUERPO, MENOR = 11, 9.5   # Roboto Condensed es estrecha: cabe más cuerpo que en los otros libros
CIELO = "#D4E1E8"
TAPA = {"facecolor": FONDO, "edgecolor": "none", "pad": 1.2}   # tapa la cuadrícula bajo un rótulo

RAIZ = Path(__file__).resolve().parent.parent.parent
DESTINOS = {
    "es": RAIZ / "02-factores-humanos" / "imagenes",
    "en": RAIZ / "en" / "02-human-performance" / "imagenes",
}
IDIOMA = "es"


def t(es, en):
    """El rótulo en el idioma que se está dibujando."""
    return en if IDIOMA == "en" else es


def destino(nombre):
    return DESTINOS[IDIOMA] / nombre


def miles(n):
    """20000 -> «20.000» en español y «20,000» en inglés."""
    s = f"{n:,}"
    return s if IDIOMA == "en" else s.replace(",", ".")


# --------------------------------------------------------------------------
# Trazos comunes
# --------------------------------------------------------------------------
def linea(ax, puntos, color=ESTRUCTURA, lw=1.5, z=4, halo=None, **kw):
    """Línea quebrada; con `halo`, un borde crema que la separa del dibujo."""
    if halo:
        ax.plot(*zip(*puntos), color=halo, lw=lw + 2.2, zorder=z - .01,
                solid_capstyle="butt", solid_joinstyle="round")
    ax.plot(*zip(*puntos), color=color, lw=lw, zorder=z,
            **{"solid_capstyle": "round", "solid_joinstyle": "round", **kw})


def rect(ax, x0, y0, x1, y1, relleno=BLANCO, borde=ESTRUCTURA, lw=1.6, z=.5, radio=14):
    ax.add_patch(mpatches.FancyBboxPatch(
        (x0, y0), x1 - x0, y1 - y0, boxstyle=f"round,pad=0,rounding_size={radio}",
        facecolor=relleno, edgecolor=borde, lw=lw, zorder=z))


def disco(ax, x, y, r, relleno=ESTRUCTURA, borde="none", lw=0, z=4):
    ax.add_patch(mpatches.Circle((x, y), r, facecolor=relleno, edgecolor=borde, lw=lw, zorder=z))


def poligono(ax, puntos, relleno, z=4, borde="none", lw=0):
    ax.add_patch(mpatches.Polygon(puntos, closed=True, facecolor=relleno, edgecolor=borde,
                                  lw=lw, joinstyle="round", zorder=z))


def flecha_bloque(ax, x0, x1, y, grueso, punta, color):
    """Flecha maciza horizontal, de x0 a x1."""
    m, p = grueso / 2, punta / 2
    poligono(ax, [(x0, y - m), (x1 - p, y - m), (x1 - p, y - p), (x1, y),
                  (x1 - p, y + p), (x1 - p, y + m), (x0, y + m)], color, 3)


def rotulo(ax, x, y, texto, ancho=None, **kw):
    return rotulo_comun(ax, x, y, texto, ancho, **{"fontsize": MENOR, **kw})


def titulo(ax, x, y, texto, ancho, tam=CUERPO + 7):
    rotulo(ax, x, y, texto, ancho, ha="center", fontsize=tam, fontweight="bold", color=ESTRUCTURA)


def negrita(ax, x, y, texto, ancho=None, **kw):
    return rotulo(ax, x, y, texto, ancho, **{"fontweight": "bold", "color": ESTRUCTURA, **kw})


def parrafo(ax, x, y, nombre, texto, ancho, paso, ha="center", tam=CUERPO, ancho_nombre=None):
    """Un nombre en negrita y debajo su explicación; `y` es la primera línea."""
    for k, renglon in enumerate(nombre.split("\n")):
        negrita(ax, x, y + k * paso, renglon, ancho_nombre or ancho, ha=ha, fontsize=tam)
    y += (nombre.count("\n") + 1) * paso
    for k, renglon in enumerate(texto.split("\n")):
        rotulo(ax, x, y + k * paso, renglon, ancho, ha=ha)


def llamada(ax, puntos, z=6):
    """Línea de llamada que acaba en un punto naranja sobre lo que señala."""
    linea(ax, puntos, ESTRUCTURA, 1.6, z, halo=FONDO)
    disco(ax, *puntos[-1], 9.5, NARANJA, FONDO, 1.3, z + .1)


# --------------------------------------------------------------------------
# cap01 — Modelo SHELL
# --------------------------------------------------------------------------
def modelo_shell():
    """El piloto en el centro y cuatro interfaces, que es donde aparecen los fallos."""
    fig, ax = lienzo_pixeles((150, 10, 1002, 790))
    titulo(ax, 576, 48, t("El modelo SHELL", "The SHELL model"), 800)
    pegar_arte(ax, "02-cap01-modelo-shell")
    # Bordes exteriores rectos, encima del calco.
    for puntos in ([(476, 119), (676, 119)], [(231, 352), (231, 544)], [(922, 352), (922, 544)],
                   [(476, 776), (676, 776)]):
        linea(ax, puntos, ESTRUCTURA, 2.4, 2)
    for x, y, letra, nombre, glosa, ancho in (
            (576, 172, "S", "Software", t("procedimientos,\nlistas, normas", "procedures,\nchecklists, rules"), 222),
            (338, 410, "H", "Hardware", t("el planeador y\nsus instrumentos", "the glider and\nits instruments"), 190),
            (576, 410, "L", "Liveware", t("el piloto", "the pilot"), 200),
            (818, 410, "E", "Environment", t("el entorno", "the surroundings"), 185),
            (576, 645, "L", "Liveware", t("otras personas", "other people"), 222)):
        negrita(ax, x, y, letra, ha="center", fontsize=28)
        parrafo(ax, x, y + 50, nombre, glosa, ancho, 23)
    interfaz = t("Interfaz: zona\nde atención", "Interface:\nattention zone")
    for x, y, puntos in ((330, 240, [(410, 262), (516, 318)]), (330, 612, [(396, 584), (448, 517)]),
                         (840, 612, [(768, 588), (702, 512)]), (822, 700, [(724, 659), (606, 571)])):
        rotulo(ax, x, y, interfaz, 170, ha="center")
        (xa, ya), (xb, yb) = puntos
        u = np.array([xb - xa, yb - ya]) / np.hypot(xb - xa, yb - ya)
        n, p = np.array([-u[1], u[0]]), np.array([xb, yb])
        linea(ax, [(xa, ya), tuple(p - u * 14)], NARANJA, 1.7, 5, halo=FONDO, solid_capstyle="butt")
        poligono(ax, [p, p - u * 19 + n * 8.5, p - u * 19 - n * 8.5], NARANJA, 5.1)
    return guardar_svg(fig, destino("02-cap01-modelo-shell.svg"), decimales=1)


# --------------------------------------------------------------------------
# cap01 — Queso suizo
# --------------------------------------------------------------------------
def queso_suizo():
    """Un peligro atraviesa los agujeros alineados; el otro choca con una barrera."""
    fig, ax = lienzo_pixeles((14, 122, 1150, 768))
    titulo(ax, 577, 148, t("Modelo del queso suizo (James Reason)", "Swiss cheese model (James Reason)"), 1100)
    pegar_arte(ax, "02-cap01-queso-suizo")
    capas = (
        (258, t("Instrucción", "Training"), t("Formación\nincompleta en tomas\nfuera de campo", "Incomplete\ntraining in\noutlandings")),
        (468, t("Procedimientos", "Procedures"), t("Montaje sin\ncomprobación\ncruzada", "Rigging without\na cross-check")),
        (684, t("Listas de\nverificación", "Checklists"), t("Lista de prevuelo\nomitida por prisa", "Pre-flight\nchecklist skipped\nin a hurry")),
        (896, t("Supervisión", "Supervision"), t("Briefing del día\nsin meteorología", "Daily briefing\nwithout the\nweather")))
    for x, nombre, fallo in capas:
        n = nombre.count("\n")
        negrita(ax, x + 6, 244 - 14 * n, nombre, 206, ha="center", fontsize=CUERPO)
        for k, renglon in enumerate(fallo.split("\n")):
            rotulo(ax, x, 634 + 26 * k, renglon, 214, ha="center")
    negrita(ax, 72, 443, t("Peligro", "Hazard"), 112, ha="center", fontsize=CUERPO)
    negrita(ax, 1084, 398, t("Accidente\no incidente", "Accident\nor incident"), 126, ha="center")
    # La barrera que funciona se rotula en la barrera, no en el peligro.
    leyenda = t("Barrera que funciona", "Barrier that works")
    marca = negrita(ax, 592, 742, leyenda, 300, ha="center", color=VERDE_AZULADO, fontsize=CUERPO)
    medida = marca.get_window_extent(fig.canvas.get_renderer()).transformed(ax.transData.inverted())
    ax.add_patch(mpatches.Ellipse((min(medida.x0, medida.x1) - 24, 742), 22, 36,
                                  facecolor=VERDE_AZULADO, edgecolor=ESTRUCTURA, lw=1.3, zorder=4))
    return guardar_svg(fig, destino("02-cap01-queso-suizo.svg"), decimales=1)


# --------------------------------------------------------------------------
# cap01 — Cadena del error
# --------------------------------------------------------------------------
def cadena_error():
    """Ejemplo del capítulo: montaje con el perno sin asegurar, detectado a tiempo."""
    fig, ax = lienzo_pixeles((8, 20, 1144, 880))
    titulo(ax, 430, 78, t("La cadena del error", "The error chain"), 640, 27)
    pegar_arte(ax, "02-cap01-cadena-error", (0, 0, 1152, 400))
    eslabones = (
        (122, t("Error\nlatente", "Latent\nerror"), t("instrucciones\nde montaje\nincompletas", "incomplete\nrigging\ninstructions")),
        (350, t("Condiciones\nprevias", "Precon-\nditions"), t("fatiga, prisa,\nansiedad", "fatigue, haste,\nanxiety")),
        (566, t("Decisión\nerrónea", "Poor\ndecision"), t("montar\ndeprisa", "rushed\nrigging")),
        (784, t("Error\nactivo", "Active\nerror"), t("perno principal\nsin asegurar", "main pin\nnot secured")))
    for x, nombre, ejemplo in eslabones:
        # El primer renglón va por encima de los enganches, que estrechan el hueco.
        for v, renglon in zip((280, 310), nombre.split("\n")):
            negrita(ax, x, v, renglon, 142, ha="center")
        for k, renglon in enumerate(ejemplo.split("\n")):
            rotulo(ax, x, 412 + 26 * k, renglon, 205, ha="center")
    negrita(ax, 1049, 318, t("Accidente", "Accident"), 125, ha="center", color="#56687D")
    # La lista de chequeo.
    x, y = 784, 464
    poligono(ax, [(x - 11, y), (x + 11, y), (x + 11, y + 20), (x + 23, y + 20), (x, y + 43),
                  (x - 23, y + 20), (x - 11, y + 20)], VERDE_AZULADO, 3)
    negrita(ax, 724, 528, t("La lista de chequeo lo detecta", "The checklist catches it"), 420, ha="center", fontsize=CUERPO)
    rect(ax, 494, 550, 882, 754, BLANCO, ESTRUCTURA, 2.0, 2, 12)
    for k in range(5):
        v = 578 + 37 * k
        falla = k == 2
        rect(ax, 510, v - 12, 534, v + 12, NARANJA_TEXTO if falla else BLANCO,
             NARANJA_TEXTO if falla else "#9AA9BA", 1.3, 3, 4)
        if falla:
            for s in (1, -1):
                linea(ax, [(516, v - s * 6), (528, v + s * 6)], BLANCO, 1.8, 4)
            negrita(ax, 548, v, t("Pernos de las alas asegurados", "Wing pins secured"), 326)
        else:
            linea(ax, [(550, v), (860, v)], "#BCC7D2", 1.3, 3)
    flecha_bloque(ax, 887, 924, 652, 30, 58, VERDE_AZULADO)
    rect(ax, 929, 574, 1138, 730, BLANCO, VERDE_AZULADO, 2.2, .5, 16)
    pegar_arte(ax, "02-cap01-cadena-error", (946, 516, 1130, 592), (942, 592), z=1)
    negrita(ax, 1033, 700, t("Vuelo rechazado", "Flight rejected"), 194, ha="center", color=VERDE_AZULADO)
    # Conclusión.
    rect(ax, 14, 776, 1138, 874, BLANCO, VERDE_AZULADO, 2.4, 2, 20)
    disco(ax, 80, 825, 34, VERDE_AZULADO)
    linea(ax, [(64, 826), (76, 838), (98, 813)], BLANCO, 3.4, 5)
    linea(ax, [(136, 794), (136, 856)], VERDE_AZULADO, 1.6, 4)
    titulo(ax, 636, 826, t("Romper un solo eslabón salva el vuelo", "Breaking a single link saves the flight"), 960, 21)
    return guardar_svg(fig, destino("02-cap01-cadena-error.svg"), decimales=1)


# --------------------------------------------------------------------------
# cap01 — Pirámide de Maslow
# --------------------------------------------------------------------------
def piramide_maslow():
    fig, ax = lienzo_pixeles((30, 25, 1118, 850))
    titulo(ax, 574, 56, t("Pirámide de Maslow aplicada al piloto de planeador", "Maslow’s pyramid applied to the glider pilot"), 1080)
    pegar_arte(ax, "02-cap01-piramide-maslow")
    pegar_arte(ax, "02-cap01-cadena-error", (946, 516, 1130, 592), (638, 184), .5, 3, ESTRUCTURA)
    lado = ((98, 684), (130, 663.5), (250, 589), (400, 500), (500, 440.5), (650, 357), (824, 260))
    linea(ax, [(x, y) for y, x in lado], ESTRUCTURA, 2.5, 3)

    def borde(y):
        return np.interp(y, *zip(*lado))
    niveles = (
        (5, 160, 148, t("Autorrealización", "Self-actualisation"), t("dominio del vuelo,\nvuelos de onda y travesía", "mastery of flight, wave\nand cross-country flights")),
        (4, 300, 148, t("Estima", "Esteem"), t("habilidad de pilotaje, logros,\nrespeto de los compañeros", "flying skill, achievements,\nrespect from fellow pilots")),
        (3, 434, 148, t("Pertenencia", "Belonging"), t("el club, el trabajo\nen equipo, la comunidad\nde pilotos", "the club, teamwork,\nthe gliding\ncommunity")),
        (2, 568, 148, t("Seguridad", "Safety"), t("sentirse a salvo,\nintegridad física,\nestabilidad", "feeling safe,\nphysical integrity,\nstability")),
        (1, 704, 92, t("Fisiológicas", "Physiological"), t("hidratación,\nalimentación,\ndescanso, salud,\ntemperatura", "hydration,\nfood, rest,\nhealth,\ntemperature")))
    for numero, y, x, nombre, texto in niveles:
        negrita(ax, x - 32, y + (20 if numero > 1 else 24), str(numero), ha="center", fontsize=34)
        n = len(texto.split("\n"))
        parrafo(ax, x, y, nombre, texto, borde(y + 26 * n + 12) - x - 6, 26, "left", CUERPO + 1,
                borde(y) - x - 16)
        marca = ax.texts[-n - 1].get_window_extent(fig.canvas.get_renderer()).transformed(ax.transData.inverted())
        fin = borde(y) - 18
        if fin - marca.x1 > 24:
            linea(ax, [(marca.x1 + 12, y), (fin, y)], ESTRUCTURA, 1.2, 4)
            disco(ax, fin, y, 6.5)
    return guardar_svg(fig, destino("02-cap01-piramide-maslow.svg"), decimales=1)


# --------------------------------------------------------------------------
# cap02 — IMSAFE
# --------------------------------------------------------------------------
def imsafe():
    """Las seis preguntas; «sí» es siempre la respuesta que permite volar."""
    fig, ax = lienzo_pixeles((14, 8, 1146, 834))
    arte = "02-cap02-imsafe"
    titulo(ax, 580, 52, t("Lista IMSAFE", "IMSAFE checklist"), 1100, 36)
    linea(ax, [(24, 104), (1136, 104)], ACERO, 1.8, 3)
    filas = (
        ("I", (210, 138, 304, 228), t("Enfermedad", "Illness"), t("¿Estoy libre de enfermedad\ny de síntomas?", "Am I free of illness\nand symptoms?")),
        ("M", (210, 256, 304, 342), t("Medicación", "Medication"), t("¿Estoy libre de efectos\nde medicamentos?", "Am I free of the effects\nof medicines?")),
        ("S", (210, 370, 304, 470), t("Estrés", "Stress"), t("¿Estoy libre de preocupaciones\nque me distraigan?", "Am I free of worries that\ncould distract me?")),
        ("A", (208, 492, 306, 590), t("Alcohol", "Alcohol"), t("¿Llevo al menos 8 h sin beber?", "Has it been at least 8 h\nsince my last drink?")),
        ("F", (208, 612, 306, 694), t("Fatiga", "Fatigue"), t("¿Estoy descansado y alerta?", "Am I rested and alert?")),
        ("E", (208, 726, 306, 810), t("Alimentación", "Eating"), t("¿He comido y bebido\nlo suficiente?", "Have I eaten and\ndrunk enough?")))
    for k, (letra, zona, nombre, pregunta) in enumerate(filas):
        y0, y1 = 124 + 118 * k, 232 + 118 * k
        y = (y0 + y1) / 2
        rect(ax, 24, y0, 672, y1, BLANCO, ACERO, 1.2, .5, 14)
        rect(ax, 40, y - 22, 84, y + 22, BLANCO, ESTRUCTURA, 2.0, 2, 7)
        for x in (102, 188):
            linea(ax, [(x, y - 38), (x, y + 38)], ACERO, .9, 2)
        negrita(ax, 145, y, letra, ha="center", va="center_baseline", fontsize=31)
        pegar_arte(ax, arte, zona, (zona[0] - 8, y - (zona[3] - zona[1]) / 2))
        n = pregunta.count("\n") + 1
        parrafo(ax, 312, y - 13 * n, nombre, pregunta, 354, 26, "left", CUERPO + 1)
    # Piloto y planeador, algo reducidos para dejar sitio a las preguntas.
    pegar_arte(ax, arte, (630, 116, 1152, 668), (686, 150), .89)
    rect(ax, 686, 680, 1138, 826, BLANCO, NARANJA, 2.6, .5, 16)
    pegar_arte(ax, arte, (648, 690, 778, 806), (698, 696))
    linea(ax, [(836, 700), (836, 806)], NARANJA, 1.1, 3)
    negrita(ax, 984, 716, t("Si alguna respuesta es", "If any answer is"), 286, ha="center", fontsize=CUERPO)
    marca = negrita(ax, 850, 772, "NO,", color=NARANJA_TEXTO, fontsize=27)
    x = marca.get_window_extent(fig.canvas.get_renderer()).transformed(ax.transData.inverted()).x1
    negrita(ax, x + 10, 776, t("no vueles", "do not fly"), 1122 - x - 10, fontsize=15)
    return guardar_svg(fig, destino("02-cap02-imsafe.svg"), decimales=1)


# --------------------------------------------------------------------------
# cap02 — Escaneo visual
# --------------------------------------------------------------------------
def escaneo_visual():
    """Cinco sectores en orden, de atrás por la izquierda a atrás por la derecha."""
    fig, ax = lienzo_pixeles((22, 55, 1136, 822))
    arte = "02-cap02-escaneo-visual"
    titulo(ax, 578, 90, t("Escaneo visual: el método del reloj", "Visual scanning: the clock method"), 1080, 20)
    pegar_arte(ax, arte)
    cx, cy, r = 368, 497, 264
    ax.add_patch(mpatches.Circle((cx, cy), r, facecolor="none", edgecolor=ESTRUCTURA, lw=2.3, zorder=2))
    for h in range(4):
        a = np.radians(90 * h)
        linea(ax, [(cx + q * np.cos(a), cy + q * np.sin(a)) for q in (r - 22, r + 18)], ESTRUCTURA, 2.3, 2.1)
    for a, b in (((243, 267), (324, 468)), ((493, 267), (412, 468)), ((323, 522), (193, 694)), ((413, 522), (543, 694))):
        linea(ax, [a, b], ESTRUCTURA, 1.2, 1.5, halo=FONDO, ls=(0, (3.2, 2.2)))
    for x, y, n in ((195, 567, 1), (195, 409, 2), (367, 300, 3), (539, 409, 4), (539, 567, 5)):
        disco(ax, x, y, 20, FONDO, ESTRUCTURA, 1.3, 3)
        negrita(ax, x, y, str(n), ha="center", va="center_baseline", fontsize=CUERPO + 1)
    for x, y, n in ((66, 497, "9"), (668, 497, "3"), (368, 800, "6")):
        negrita(ax, x, y, n, ha="center", va="center_baseline", fontsize=CUERPO + 2)
    negrita(ax, 368, 192, t("12 en punto: el morro", "12 o’clock: the nose"), 330, ha="center", fontsize=CUERPO)
    rotulo(ax, 28, 722, t("Inicio: atrás\npor la izquierda", "Start: behind\non the left"), 180)
    rotulo(ax, 556, 722, t("Fin: atrás\npor la derecha", "End: behind\non the right"), 165)
    rotulo(ax, 620, 290, t("También por\nencima", "Also\nabove"), 150, ha="center")
    linea(ax, [(735, 180), (735, 780)], "#8FA0B4", 1.0, 2)
    for x0, y0, x1, y1, color, texto, y in (
            (862, 316, 1014, 430, VERDE_AZULADO, t("Mirar fuera", "Look outside"), 404),
            (758, 486, 926, 600, ESTRUCTURA, t("Instrumentos", "Instruments"), 576),
            (962, 486, 1118, 600, NARANJA, t("Actitud", "Attitude"), 576)):
        rect(ax, x0, y0, x1, y1, BLANCO, color, 2.2, .5, 14)
        rect(ax, x0, y0, x1, y1, "none", color, 2.2, 2, 14)
        negrita(ax, (x0 + x1) / 2, y, texto, x1 - x0 - 10, ha="center")
    return guardar_svg(fig, destino("02-cap02-escaneo-visual.svg"), decimales=1)


# --------------------------------------------------------------------------
# cap02 — Ilusión vestibular
# --------------------------------------------------------------------------
def ilusion_vestibular():
    """Viraje prolongado: el piloto cree volar nivelado y el indicador dice que no.

    El planeador se ve de frente, así que el ala baja de la derecha del dibujo es
    la izquierda del piloto: viraje a la izquierda. En el indicador, el horizonte
    gira entonces hacia la derecha, los mismos grados que alabea el planeador.
    """
    fig, ax = lienzo_pixeles((28, 26, 1316, 732))
    pegar_arte(ax, "02-cap02-ilusiones-opticas")
    alabeo = 26.0
    g = np.radians(alabeo)
    u, v = np.array([np.cos(g), np.sin(g)]), np.array([np.sin(g), -np.cos(g)])   # ala y «arriba»
    # Morro sin hélice: el planeador no tiene motor.
    c = np.array([486.0, 409.0])
    disco(ax, *c, 31, NARANJA, ESTRUCTURA, 1.5, 5)
    ax.add_patch(mpatches.Wedge(tuple(c), 30, 180 + alabeo + 8, 360 + alabeo - 8, facecolor=CIELO,
                                edgecolor=ESTRUCTURA, lw=1.2, zorder=5.1))
    for a, b in (((796, 159.5), (908, 165)), ((936, 165), (1050, 159.5))):
        linea(ax, [a, b], ESTRUCTURA, 2.6, 2)
        linea(ax, [a, b], BLANCO, 1.0, 2.1)
    rotulo(ax, 40, 100, t("Viraje a la izquierda,\nvisto de frente", "Left turn,\nseen from the front"), 330)
    linea(ax, [(120, 140), (150, 200)], ESTRUCTURA, .9, 4)
    for k, renglon in enumerate(t("Piensa que\nvuela\nnivelado", "Believes\nthe glider\nis level").split("\n")):
        negrita(ax, 922, 236 + 32 * k, renglon, 230, ha="center", fontsize=CUERPO)
    # Indicador de actitud.
    c, r = np.array([1134.0, 548.0]), 98
    rect(ax, 966, 378, 1302, 718, "#CBD3DB", ESTRUCTURA, 1.8, 2, 28)
    disco(ax, *c, 139, "#8C9CAC", ESTRUCTURA, 1.6, 3)
    disco(ax, *c, 126, "#3E5268", ESTRUCTURA, 1.2, 3.1)
    ax.add_patch(mpatches.Wedge(tuple(c), r, 180 + alabeo, 360 + alabeo, facecolor="#BFDcEC", lw=0, zorder=3.3))
    ax.add_patch(mpatches.Wedge(tuple(c), r, alabeo, 180 + alabeo, facecolor="#A9805B", lw=0, zorder=3.3))
    linea(ax, [c - u * r, c + u * r], BLANCO, 1.8, 3.4, solid_capstyle="butt")
    for k, w in ((22, 14), (42, 24), (-22, 14), (-42, 24)):
        linea(ax, [c + v * k - u * w, c + v * k + u * w], ESTRUCTURA if k > 0 else BLANCO, 1.1, 3.4)
    ax.add_patch(mpatches.Circle(tuple(c), r, facecolor="none", edgecolor=ESTRUCTURA, lw=1.5, zorder=3.6))
    for m in (-60, -45, -30, -20, -10, 0, 10, 20, 30, 45, 60):
        a = np.radians(m - 90)
        largo = 24 if m % 30 == 0 else 14
        linea(ax, [c + q * np.array([np.cos(a), np.sin(a)]) for q in (r + 2, r + largo)],
              NARANJA if m == 0 else BLANCO, 2.0 if m == 0 else 1.2, 3.7, solid_capstyle="butt")
        if abs(m) in (30, 60):
            negrita(ax, *((c + (161 if abs(m) == 30 else 163) * np.array([np.cos(a), np.sin(a)]))), f"{abs(m)}°", ha="center")
    p = c + v * (r - 3)
    poligono(ax, [p, p - v * 26 + u * 12, p - v * 26 - u * 12], NARANJA, 3.8, ESTRUCTURA, 1.0)
    avion = [(c[0] + dx, c[1] + dy) for dx, dy in ((-60, 0), (-26, 0), (-13, 14), (0, 0), (13, 14), (26, 0), (60, 0))]
    linea(ax, avion, ESTRUCTURA, 4.4, 4)
    linea(ax, avion, NARANJA, 2.4, 4.1)
    disco(ax, 1276, 692, 11, "#8C9CAC", ESTRUCTURA, 1.2, 3)
    return guardar_svg(fig, destino("02-cap02-ilusiones-opticas.svg"), decimales=1)


# --------------------------------------------------------------------------
# cap02 — Cinetosis
# --------------------------------------------------------------------------
def cinetosis():
    fig, ax = lienzo_pixeles((12, 18, 1334, 730))
    titulo(ax, 672, 50, t("La mirada al horizonte previene la cinetosis", "Looking at the horizon prevents motion sickness"), 1310)
    pegar_arte(ax, "02-cap02-cinetosis-fijacion")
    # Agujas de los relojes del panel.
    for x, y, r, a in ((378, 477, 30, -60), (545, 487, 30, -50), (421, 548, 27, -90), (497, 551, 26, -50)):
        disco(ax, x, y, r, "#1D2938", "#C9D4DC", 1.0, 2)
        for h in range(0, 360, 30):
            b = np.radians(h)
            linea(ax, [(x + q * np.cos(b), y + q * np.sin(b)) for q in (r - 7, r - 3)], "#C9D4DC", .7, 2.1)
        b = np.radians(a)
        linea(ax, [(x - 8 * np.cos(b), y - 8 * np.sin(b)), (x + (r - 9) * np.cos(b), y + (r - 9) * np.sin(b))], BLANCO, 1.3, 2.2)
    # Horizonte artificial: planeador nivelado.
    for desde, color in ((180, "#2FA0E0"), (0, "#8F5F3A")):
        ax.add_patch(mpatches.Wedge((459, 478), 31, desde, desde + 180, facecolor=color, lw=0, zorder=2))
    linea(ax, [(428, 478), (490, 478)], BLANCO, .9, 2.1, solid_capstyle="butt")
    linea(ax, [(442, 478), (453, 478), (459, 484), (465, 478), (476, 478)], "#F2B705", 1.3, 2.2)
    # Línea de mirada.
    ojo, punto = (334, 323), (801, 257)
    linea(ax, [ojo, punto], FONDO, 4.4, 5, solid_capstyle="butt")
    linea(ax, [ojo, punto], VERDE_AZULADO, 2.6, 5.1, ls=(0, (3.4, 1.8)), dash_capstyle="butt")
    for r, color in ((21, FONDO), (16, VERDE_AZULADO), (11.5, FONDO), (8, VERDE_AZULADO)):
        disco(ax, *punto, r, color, z=5.2)
    rotulo(ax, 828, 164, t("Mirada fija en un punto\nlejano del horizonte", "Eyes fixed on a distant\npoint on the horizon"), 312, ha="center", color=ESTRUCTURA, fontweight="bold")
    # Correcto y evitar.
    rect(ax, 62, 104, 364, 174, VERDE_AZULADO, FONDO, 1.6, 5, 34)
    negrita(ax, 232, 139, t("Correcto", "Correct"), 220, ha="center", va="center_baseline", color=BLANCO, fontsize=18)
    disco(ax, 71, 141, 48, VERDE_AZULADO, FONDO, .8, 6)
    disco(ax, 71, 141, 39, VERDE_AZULADO, FONDO, 2.0, 6.1)
    linea(ax, [(52, 143), (65, 156), (91, 128)], FONDO, 3.2, 6.2)
    for s in (1, -1):
        linea(ax, [(1165 - 142, 443 - s * 142), (1165 + 142, 443 + s * 142)], NARANJA, 5.2, 5)
    rect(ax, 1004, 202, 1326, 706, "none", NARANJA, 2.2, 6, 24)
    negrita(ax, 1204, 239, t("Evitar", "Avoid"), 160, ha="center", va="center_baseline", color=BLANCO, fontsize=18)
    negrita(ax, 1165, 648, t("Cabeza agachada\nsobre la pantalla", "Head down over\nthe screen"), 300, ha="center")
    return guardar_svg(fig, destino("02-cap02-cinetosis-fijacion.svg"), decimales=1)


# --------------------------------------------------------------------------
# cap02 — Curva de Yerkes-Dodson
# --------------------------------------------------------------------------
def curva_estres():
    """Curva cualitativa: los ejes no llevan escala porque el modelo no la tiene."""
    fig, ax = lienzo_pixeles((40, 32, 1306, 730))
    arte = "02-cap02-curva-estres"
    titulo(ax, 672, 66, t("Curva de Yerkes-Dodson", "The Yerkes-Dodson curve"), 1200, 20)
    x0, x1, c1, c2, techo, base = 102, 1278, 492, 888, 134, 666
    for a, b, color, nombre, glosa in (
            (x0, c1, "#D3E0EA", t("Infraactivación", "Under-arousal"), t("(apatía, distracción)", "(apathy, distraction)")),
            (c1, c2, "#D1E9DC", t("Activación óptima", "Optimal arousal"), t("(alerta)", "(alert)")),
            (c2, x1, "#FAE5CD", t("Sobreactivación", "Over-arousal"), t("(ansiedad, pánico)", "(anxiety, panic)"))):
        ax.add_patch(mpatches.Rectangle((a, techo), b - a, base - techo, facecolor=color, lw=0, zorder=.5))
        parrafo(ax, (a + b) / 2, 168, nombre, glosa, b - a - 20, 36, tam=CUERPO + 1)
    for x in (c1, c2):
        linea(ax, [(x, techo), (x, base)], ESTRUCTURA, 1.1, 2, ls=(0, (4, 3)))
    pegar_arte(ax, arte, (235, 228, 370, 362), z=3)
    pegar_arte(ax, arte, (640, 228, 760, 298), z=3)
    pegar_arte(ax, arte, (1020, 228, 1150, 362), z=3)
    cx, cumbre = (c1 + c2) / 2, 388
    x = np.linspace(136, 1244, 160)
    y = base - 20 - (base - 20 - cumbre) * np.exp(-((x - cx) / 262) ** 2)
    linea(ax, list(zip(x, y)), ESTRUCTURA, 2.8, 4)
    disco(ax, cx, cumbre, 14, z=5)
    linea(ax, [(cx, 340), (cx, 360)], ESTRUCTURA, 1.5, 4)
    poligono(ax, [(cx, 371), (cx - 8, 357), (cx + 8, 357)], ESTRUCTURA)
    rect(ax, cx - 156, 300, cx + 156, 344, ESTRUCTURA, ESTRUCTURA, 0, 4, 10)
    negrita(ax, cx, 322, t("Máximo rendimiento", "Peak performance"), 300, ha="center", va="center_baseline", color=BLANCO, fontsize=CUERPO)
    linea(ax, [(x0, 134), (x0, base), (1272, base)], ESTRUCTURA, 2.4, 5, solid_joinstyle="miter")
    poligono(ax, [(x0, 114), (x0 - 13, 140), (x0 + 13, 140)], ESTRUCTURA, 5)
    poligono(ax, [(1294, base), (1268, base - 13), (1268, base + 13)], ESTRUCTURA, 5)
    negrita(ax, (x0 + x1) / 2, 704, t("Nivel de activación", "Arousal level"), 500, ha="center", fontsize=CUERPO + 1)
    ax.text(62, (techo + base) / 2, t("Rendimiento", "Performance"), rotation=90, ha="center", va="center",
            fontsize=CUERPO + 1, fontweight="bold", color=ESTRUCTURA)
    return guardar_svg(fig, destino("02-cap02-curva-estres.svg"), decimales=1)


# --------------------------------------------------------------------------
# cap03 — Tipos de memoria
# --------------------------------------------------------------------------
def tipos_memoria():
    fig, ax = lienzo_pixeles((4, 96, 1340, 690))
    arte = "02-cap03-memoria-tipos"
    titulo(ax, 672, 136, t("Tipos de memoria", "Types of memory"), 1200, 22)
    # Los iconos, cada uno centrado en su caja.
    for zona, cx, y in (((68, 322, 182, 385), 100, 324), ((80, 390, 186, 482), 102, 392),
                        ((318, 340, 466, 446), 337, 340), ((664, 334, 770, 455), 665, 338),
                        ((958, 330, 1090, 430), 1004, 332), ((1156, 326, 1272, 438), 1222, 328)):
        pegar_arte(ax, arte, zona, (cx - (zona[2] - zona[0]) / 2, y), z=3)
    y0, y1 = 298, 676
    for a, b, tapa in ((8, 192, False), (234, 440, True), (566, 764, True)):
        if tapa:
            rect(ax, a, y0, b, y0 + 40, VERDE_AZULADO, VERDE_AZULADO, 0, 1, 18)
            ax.add_patch(mpatches.Rectangle((a, y0 + 22), b - a, 30, facecolor=BLANCO, lw=0, zorder=1.1))
        rect(ax, a, y0, b, y1, BLANCO, ESTRUCTURA, 2.0, .5, 18)
        rect(ax, a, y0, b, y1, "none", ESTRUCTURA, 2.0, 2, 18)
    rect(ax, 902, 242, 1334, 676, BLANCO, ESTRUCTURA, 2.0, 2, 18)
    linea(ax, [(905, 306), (1331, 306)], VERDE_AZULADO, 2.0, 2.1, solid_capstyle="butt")
    linea(ax, [(1106, 306), (1106, 673)], VERDE_AZULADO, 2.0, 2.1, solid_capstyle="butt")
    negrita(ax, 1118, 275, t("Memoria a largo plazo", "Long-term memory"), 400, ha="center", fontsize=CUERPO + 1)
    for a, b, color, texto in ((195, 231, ESTRUCTURA, None), (444, 562, NARANJA, t("Atención", "Attention")),
                               (768, 898, ESTRUCTURA, t("Repaso", "Rehearsal"))):
        flecha_bloque(ax, a, b, 432, 26, 54, color)
        if texto:
            negrita(ax, (a + b) / 2, 382, texto, b - a + 8, ha="center")
    for x, y, nombre, texto, ancho in (
            (100, 520, t("Información\nde los\nsentidos", "Information\nfrom the\nsenses"), "", 178),
            (337, 490, t("Memoria\nsensorial", "Sensory\nmemory"), t("menos de 1 s\nla visual, unos\nsegundos\nla auditiva", "under 1 s for\nvision, a few\nseconds for\nhearing"), 200),
            (665, 490, t("Memoria a\ncorto plazo", "Short-term\nmemory"), t("unos 30 s,\nunos 7\nelementos", "about 30 s,\nabout 7 items"), 192),
            (1004, 466, t("Declarativa", "Declarative"), t("las velocidades\ndel manual,\nexperiencias\npasadas", "speeds in the\nflight manual,\npast\nexperiences"), 198),
            (1220, 466, t("No declarativa\n(procedimental)", "Non-declarative\n(procedural)"), t("el tacto de la\npalanca, atarse\nlos zapatos", "the feel of the\nstick, tying\nyour shoes"), 212)):
        parrafo(ax, x, y, nombre, texto, ancho, 31, tam=MENOR)
    return guardar_svg(fig, destino("02-cap03-memoria-tipos.svg"), decimales=1)


# --------------------------------------------------------------------------
# cap03 — Modelo DECIDE
# --------------------------------------------------------------------------
def modelo_decide():
    fig, ax = lienzo_pixeles((94, 28, 1056, 800))
    arte = "02-cap03-decide"
    titulo(ax, 575, 62, t("El modelo DECIDE", "The DECIDE model"), 900, 25)
    pegar_arte(ax, arte)
    pasos = (
        (392, 211, VERDE_AZULADO, "D", "Detect", "Detectar", t("algo ha cambiado", "something\nhas changed")),
        (755, 211, NARANJA, "E", "Estimate", "Estimar", t("¿hace falta\nreaccionar?", "is a reaction\nneeded?")),
        (938, 447, VERDE_AZULADO, "C", "Choose", "Elegir", t("el resultado\nque se busca", "the outcome\nyou want")),
        (755, 682, NARANJA, "I", "Identify", "Identificar", t("las acciones que\nlo consiguen", "the actions that\nachieve it")),
        (391, 682, VERDE_AZULADO, "D", "Do", "Hacer", t("ejecutar la acción", "carry out\nthe action")),
        (210, 446, NARANJA, "E", "Evaluate", "Evaluar", t("comprobar\nel resultado", "check\nthe result")))
    for x, y, color, letra, ingles, espanol, texto in pasos:
        r = 103 if y != 447 and y != 446 else 106
        ax.add_patch(mpatches.Circle((x, y), r, facecolor="none", edgecolor=color, lw=2.6, zorder=3))
        negrita(ax, x, y - 70, letra, ha="center", va="center_baseline", fontsize=20)
        negrita(ax, x, y - 36, ingles, 170, ha="center", fontsize=CUERPO + 1)
        renglones = texto.split("\n")
        if IDIOMA == "es":
            negrita(ax, x, y - 11, espanol, 180, ha="center", color=TEXTO)
            inicio = y + 11
        else:
            inicio = y - 9
        for k, renglon in enumerate(renglones):
            rotulo(ax, x, inicio + 20 * k, renglon, 188, ha="center")
    return guardar_svg(fig, destino("02-cap03-decide.svg"), decimales=1)


# --------------------------------------------------------------------------
# cap03 — Visión de túnel
# --------------------------------------------------------------------------
def vision_tunel():
    """La atención se clava en el variómetro y el resto de la cabina se desvanece.

    El variómetro lleva escala regular de −5 a +5 m/s, con el cero a las nueve, y
    marca −4 m/s. Los demás relojes no llevan cifras: están fuera de la atención.
    """
    fig, ax = lienzo_pixeles((4, 48, 1150, 842))
    titulo(ax, 577, 78, t("Visión de túnel: el estrés extremo estrecha la atención", "Tunnel vision: extreme stress narrows attention"), 1130)
    pegar_arte(ax, "02-cap03-vision-tunel")
    cx, cy, r, paso = 576, 460, 106, 30.0

    def en(grados, q, centro=(cx, cy)):
        a = np.radians(grados)
        return centro[0] + q * np.cos(a), centro[1] + q * np.sin(a)
    for k in np.arange(-5, 5.01, .25):
        entero = abs(k - round(k)) < 1e-9
        linea(ax, [en(180 + paso * k, q) for q in (r - (18 if entero else 10), r - 3)], BLANCO,
              1.7 if entero else .8, 3, solid_capstyle="butt")
        if entero:
            n = f"{'+' if k > 0 else '−' if k < 0 else ''}{abs(int(round(k)))}"
            negrita(ax, *en(180 + paso * k, r - 35), n, ha="center", va="center_baseline", color=BLANCO, fontsize=MENOR)
    rotulo(ax, cx + 50, cy, "m/s", ha="center", va="center_baseline", color=BLANCO)
    a = 180 - paso * 4
    poligono(ax, [en(a, r - 45), en(a + 90, 5), en(a + 180, 16), en(a - 90, 5)], NARANJA, 9)
    disco(ax, cx, cy, 8, NARANJA, "#1D2D3D", 1.0, 9.1)
    tenue = "#C3D0DB"
    for x, y, q, agujas, marcas in ((379, 494, 60, ((-90, 44), (184, 36)), 10), (767, 494, 60, ((-40, 40),), 12),
                                    (259, 560, 26, ((-140, 16),), 8), (889, 560, 26, ((-90, 16),), 8)):
        for h in range(marcas):
            linea(ax, [en(-90 + 360 / marcas * h, k, (x, y)) for k in (q * .8, q * .93)], tenue, .9, 3)
        for grados, largo in agujas:
            linea(ax, [(x, y), en(grados, largo, (x, y))], tenue, 1.4, 3)
        disco(ax, x, y, q * .1, tenue, z=3.1)
    rect(ax, 694, 230, 974, 304, BLANCO, NARANJA, 1.7, 6, 8)
    negrita(ax, 834, 267, t("Atención centrada\nen un solo instrumento", "Attention fixed on\na single instrument"), 258, ha="center", color=TEXTO)
    linea(ax, [(704, 288), (629, 349)], NARANJA, 1.9, 5.5, halo=FONDO)
    disco(ax, 629, 349, 10, NARANJA, FONDO, 1.2, 6)
    rect(ax, 926, 382, 1146, 480, BLANCO, ESTRUCTURA, 1.4, 6, 8)
    rotulo(ax, 1036, 431, t("Resto de la cabina\ny el exterior,\ndesvanecidos", "Rest of the cockpit\nand the outside,\nfaded out"), 210, ha="center")
    linea(ax, [(960, 480), (938, 512)], ESTRUCTURA, 1.2, 5.5, halo=FONDO)
    disco(ax, 938, 512, 6, z=6)
    return guardar_svg(fig, destino("02-cap03-vision-tunel.svg"), decimales=1)


# --------------------------------------------------------------------------
# cap04 — Cianosis
# --------------------------------------------------------------------------
def cianosis():
    """Fuente (cap04, «Fases y síntomas»): «coloración azulada en labios y uñas»."""
    fig, ax = lienzo_pixeles((30, 20, 1122, 846))
    titulo(ax, 576, 66, t("Cianosis", "Cyanosis"), 700, 32)
    pegar_arte(ax, "02-cap04-cianosis")
    llamada(ax, [(230, 408), (350, 463)])
    llamada(ax, [(779, 232), (852, 285)])
    rect(ax, 45, 329, 230, 436, FONDO, ESTRUCTURA, 2.2, 7, 18)
    negrita(ax, 138, 382, t("Labios\nazulados", "Bluish\nlips"), 175, ha="center", fontsize=15)
    rect(ax, 588, 176, 779, 283, FONDO, ESTRUCTURA, 2.2, 7, 18)
    negrita(ax, 684, 229, t("Uñas\nazuladas", "Bluish\nnails"), 180, ha="center", fontsize=15)
    linea(ax, [(34, 775), (1118, 775)], ESTRUCTURA, 1.8, 3)
    nombre, texto = t(("Cianosis: ", "coloración azulada en labios y uñas por falta de oxígeno."),
                      ("Cyanosis: ", "bluish colouring of the lips and nails from lack of oxygen."))
    marcas = [negrita(ax, 0, 812, nombre, fontsize=14), rotulo(ax, 0, 812, texto, fontsize=14)]
    lapiz, datos = fig.canvas.get_renderer(), ax.transData.inverted()
    a, b = (m.get_window_extent(lapiz).transformed(datos).width for m in marcas)
    hueco = 8
    if a + b + hueco > 1080:
        raise SystemExit(f"La definición de cianosis mide {a + b:.0f} y caben 1080")
    x = 576 - (a + b + hueco) / 2
    marcas[0].set_x(x)
    marcas[1].set_x(x + a + hueco)
    return guardar_svg(fig, destino("02-cap04-cianosis.svg"), decimales=1)


# --------------------------------------------------------------------------
# cap04 — Pulsioxímetro
# --------------------------------------------------------------------------
def pulsioximetro():
    fig, ax = lienzo_pixeles((20, 84, 1116, 830))
    pegar_arte(ax, "02-cap04-pulsioximetro")
    poligono(ax, [(597, 236), (715, 292), (586, 478), (456, 404)], BLANCO, .5)
    # La lectura, escrita en el plano inclinado de la pantalla.
    renglon = np.array([102, 52]) / np.hypot(102, 52)
    bajada = np.array([-122, 162]) / np.hypot(122, 162)
    origen = np.array([651.0, 270.0])            # centro del borde superior de la pantalla

    def en_pantalla(texto, baja, tam, peso="bold"):
        trazo = TextPath((0, 0), texto, size=tam, prop=FontProperties(family=plt.rcParams["font.family"], weight=peso))
        caja = trazo.get_extents()
        v = trazo.vertices - ((caja.x0 + caja.x1) / 2, 0)
        puntos = origen + bajada * baja + v[:, :1] * renglon - v[:, 1:] * bajada
        ax.add_patch(mpatches.PathPatch(Trazado(puntos, trazo.codes), facecolor=ESTRUCTURA, lw=0, zorder=4))
    en_pantalla("SpO₂ %", 32, 27)
    en_pantalla("97", 90, 66)
    a = origen + bajada * 106
    linea(ax, [a - renglon * 54, a + renglon * 54], ACERO, 1.1, 4)
    en_pantalla(t("PR lpm", "PR bpm"), 134, 27)
    en_pantalla("72", 192, 66)
    for puntos in ([(862, 108), (801, 108), (766, 143)], [(368, 224), (460, 224), (539, 287)],
                   [(918, 316), (830, 316), (770, 319), (720, 327), (672, 338)], [(908, 418), (790, 416), (700, 418), (612, 425)],
                   [(222, 569), (261, 569), (331, 634)]):
        llamada(ax, puntos)
    for x, y, ha, texto in ((872, 108, "left", t("Pulsioxímetro", "Pulse oximeter")), (358, 224, "right", t("Pantalla", "Display")),
                            (928, 316, "left", t("Saturación", "Saturation")), (918, 418, "left", t("Pulso", "Pulse")),
                            (212, 569, "right", t("Dedo índice", "Index finger"))):
        negrita(ax, x, y, texto, 244 if ha == "left" else 330, ha=ha, va="center_baseline", fontsize=15)
    return guardar_svg(fig, destino("02-cap04-pulsioximetro.svg"), decimales=1)


# --------------------------------------------------------------------------
# cap04 — Tiempo útil de conciencia según la altitud
# --------------------------------------------------------------------------
# FAA-H-8083-25C (2023), cap. 17, fig. 17-1. Altitud en ft; TUC en minutos
# (mínimo, máximo). A 20.000 ft la FAA da «30 min o más»: sin máximo.
TUC_FAA = (
    (20000, 30.0, None),
    (22000, 5.0, 10.0),
    (25000, 3.0, 5.0),
    (28000, 2.5, 3.0),
    (30000, 1.0, 2.0),
    (35000, 0.5, 1.0),
)

# cap04: «Un descenso desde 7.000 m hasta 3.000 m a 5 m/s […] más de 13 minutos».
DESCENSO_MIN = (7000 - 3000) / 5 / 60      # 13,33 min
DESCENSO_FT = 7000 / 0.3048                # 22.966 ft, punto de partida
DESCENSO_FIN_FT = 3000 / 0.3048            # 9.843 ft, punto de llegada


def rotulo_tuc(minimo, maximo):
    if maximo is None:
        return t(f"{minimo:.0f} min o más", f"{minimo:.0f} min or more")
    if maximo <= 1:
        return t(f"{minimo * 60:.0f} a {maximo * 60:.0f} s",
                 f"{minimo * 60:.0f} to {maximo * 60:.0f} s")

    def num(x):
        if x == 2.5:
            return "2½"
        return f"{x:.0f}"
    return t(f"{num(minimo)} a {num(maximo)} min", f"{num(minimo)} to {num(maximo)} min")


def hipoxia_tiempo_conciencia():
    """El TUC de la FAA con los dos ejes a escala real.

    Eje vertical: altitud de presión en ft, lineal, de 0 a 36.000 ft, con los
    metros en el eje derecho. Eje horizontal: tiempo en escala logarítmica,
    porque el TUC cae dos órdenes de magnitud entre 20.000 y 35.000 ft. Cada
    altitud lleva una barra del mínimo al máximo de la FAA. La flecha vertical
    es el descenso del capítulo: sale de 7.000 m, llega a 3.000 m y está en la
    abscisa de los 13,3 min que dura, más que el TUC a la altitud de partida.
    """
    fig, ax = plt.subplots(figsize=(ANCHO_PULGADAS, ANCHO_PULGADAS * 0.74))

    x_min, x_max = 0.3, 90.0
    ax.set_xscale("log")
    ax.set_xlim(x_min, x_max)
    ax.set_ylim(0, 37500)

    # Límite de 10.000 ft: regla por defecto del AMC1 SAO.OP.150.
    ax.axhline(10000, color=NARANJA, lw=1.6, ls=(0, (5, 4)), zorder=2)
    ax.text(x_min * 1.12, 10500,
            t("Por encima de 10.000 ft: oxígeno\npor defecto (AMC1 SAO.OP.150)",
              "Above 10,000 ft: oxygen by\ndefault (AMC1 SAO.OP.150)"),
            fontsize=MENOR, color=NARANJA_TEXTO, fontweight="bold", ha="left", va="bottom", bbox=TAPA)
    ax.text(x_min * 1.12, 9400,
            t("Por debajo, la visión nocturna ya\nse degrada desde unos 5.000 ft",
              "Below it, night vision already\ndegrades from about 5,000 ft"),
            fontsize=MENOR, color=TEXTO, ha="left", va="top", bbox=TAPA)

    # Barras mínimo–máximo de la FAA.
    grosor = 900
    for alt, minimo, maximo in TUC_FAA:
        fin = maximo if maximo is not None else x_max
        ax.barh(alt, fin - minimo, left=minimo, height=grosor,
                color=ACERO if maximo else "#8CA3B8", lw=0, zorder=3)
        if maximo is None:
            # Sin máximo: la barra se abre hacia la derecha.
            ax.annotate("", xy=(x_max * 0.98, alt), xytext=(x_max * 0.7, alt),
                        arrowprops=dict(arrowstyle="-|>", color=ESTRUCTURA, lw=1.2),
                        zorder=4)
        etiqueta = rotulo_tuc(minimo, maximo)
        if maximo is None:
            # Encima de la barra, para no cruzar la flecha del descenso.
            ax.text(x_max * 0.97, alt + grosor * 0.75, etiqueta, fontsize=MENOR,
                    color=TEXTO, fontweight="bold", ha="right", va="bottom", zorder=5)
        elif alt == 22000:
            # A la izquierda: a la derecha pasa la flecha del descenso.
            ax.text(minimo / 1.08, alt, etiqueta, bbox=TAPA, fontsize=MENOR, color=TEXTO,
                    fontweight="bold", ha="right", va="center", zorder=5)
        else:
            ax.text(fin * 1.08, alt, etiqueta, bbox=TAPA, fontsize=MENOR, color=TEXTO,
                    fontweight="bold", ha="left", va="center", zorder=5)

    # Descenso del capítulo: 7.000 m -> 3.000 m a 5 m/s.
    ax.annotate("", xy=(DESCENSO_MIN, DESCENSO_FIN_FT), xytext=(DESCENSO_MIN, DESCENSO_FT),
                arrowprops=dict(arrowstyle="-|>", color=RESISTENCIA, lw=1.6,
                                linestyle=(0, (3, 2)), shrinkA=0, shrinkB=0),
                zorder=6)
    ax.plot(DESCENSO_MIN, DESCENSO_FT, "o", ms=6, color=RESISTENCIA, zorder=7)
    ax.text(DESCENSO_MIN * 1.07, 16500,
            t("Descenso de 7.000\na 3.000 m a 5 m/s:\n800 s ≈ 13,3 min",
              "Descent from 7,000\nto 3,000 m at 5 m/s:\n800 s ≈ 13.3 min"),
            fontsize=MENOR, color=RESISTENCIA, fontweight="bold", ha="left", va="center", bbox=TAPA)

    # Eje horizontal: marcas legibles, no potencias de diez.
    marcas = [0.5, 1, 2, 3, 5, 10, 30, 60]
    ax.xaxis.set_major_locator(FixedLocator(marcas))
    ax.xaxis.set_minor_locator(NullLocator())
    ax.set_xticklabels(["30 s", "1 min", "2", "3", "5", "10", "30", "60"])
    ax.set_xlabel(t("tiempo útil de conciencia (escala logarítmica, minutos)",
                    "time of useful consciousness (logarithmic scale, minutes)"))

    # Eje vertical a escala real: ft a la izquierda, m a la derecha.
    pies = [0, 5000, 10000, 15000, 20000, 25000, 30000, 35000]
    ax.set_yticks(pies)
    ax.set_yticklabels([miles(p) for p in pies])
    ax.set_ylabel(t("altitud de presión (ft)", "pressure altitude (ft)"), labelpad=2)
    metros = ax.secondary_yaxis(
        "right", functions=(lambda ft: ft * 0.3048, lambda m: m / 0.3048))
    metros.set_yticks([0, 2000, 4000, 6000, 8000, 10000])
    metros.set_yticklabels([miles(m) for m in (0, 2000, 4000, 6000, 8000, 10000)])
    metros.set_ylabel(t("altitud (m)", "altitude (m)"), labelpad=2)
    metros.spines["right"].set_color(ESTRUCTURA)

    ax.spines["top"].set_visible(False)
    ax.set_axisbelow(True)
    ax.grid(axis="both", color="#C9D5DD", lw=0.8)

    ax.text(x_min, -6800,
            t("Valores medios de la FAA (FAA-H-8083-25C, cap. 17): varían mucho entre personas\n"
              "y se acortan con el esfuerzo; la tabla de la OACI da cifras algo menores.",
              "FAA average values (FAA-H-8083-25C, ch. 17): they vary widely between individuals\n"
              "and shorten with exertion; the ICAO table gives somewhat lower figures."),
            fontsize=9, color=TEXTO, ha="left", va="top")
    return guardar_svg(fig, destino("02-cap04-hipoxia-tiempo-conciencia.svg"))


FIGURAS = {
    "02-cap01-modelo-shell": modelo_shell,
    "02-cap01-queso-suizo": queso_suizo,
    "02-cap01-cadena-error": cadena_error,
    "02-cap01-piramide-maslow": piramide_maslow,
    "02-cap02-imsafe": imsafe,
    "02-cap02-escaneo-visual": escaneo_visual,
    "02-cap02-ilusiones-opticas": ilusion_vestibular,
    "02-cap02-cinetosis-fijacion": cinetosis,
    "02-cap02-curva-estres": curva_estres,
    "02-cap03-memoria-tipos": tipos_memoria,
    "02-cap03-decide": modelo_decide,
    "02-cap03-vision-tunel": vision_tunel,
    "02-cap04-cianosis": cianosis,
    "02-cap04-hipoxia-tiempo-conciencia": hipoxia_tiempo_conciencia,
    "02-cap04-pulsioximetro": pulsioximetro,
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
