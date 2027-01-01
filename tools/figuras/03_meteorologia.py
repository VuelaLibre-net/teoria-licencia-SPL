#!/usr/bin/env python3
"""Figuras técnicas del libro 03 — Meteorología.

⚠️ **Todas las cifras salen del propio capítulo y sus fuentes verificadas.** Cada
función anota la suya. Si el texto cambia una cifra o un umbral, hay que cambiarlo
aquí y regenerar.

Siguen el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`. Hay tres clases:

* **De datos** (atmósfera ISA, isobaras, calles de nubes, base de los cúmulos): se
  dibujan enteras con sus cifras.
* **Dibujos**: el fondo es el calco de un modelo ilustrado (`arte/03-cap*.svg`, ver
  `modelos_03.py`) y aquí se añade lo que tiene que ser exacto: rótulos, escalas,
  leyendas y símbolos de los frentes. Las coordenadas son píxeles del modelo, con
  el origen arriba a la izquierda.
* **Carta SIGWX**: es la oficial de AEMET, íntegra y ampliada con interpolación
  no generativa; sólo son nuestras las marcas A–F y la clave de lectura.

Los rótulos van en los dos idiomas con `t(español, inglés)`; uno que no cabe en su
sitio detiene el script.

Uso:
    python3 tools/figuras/03_meteorologia.py [--lang en] [--salida DIR] [nombre ...]

Con `--salida` escribe en `DIR/es` o `DIR/en` en lugar de en `imagenes/`, para
revisar antes de publicar.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import matplotlib.patches as mpatches
import numpy as np

from esquemas import BLANCO, disco, lienzo_pixeles, linea, pegar_arte, poligono
from esquemas import rotulo as rotulo_comun
from estilo import (
    ANCHO_PULGADAS, HOJA, MARINO, NARANJA, NARANJA_TEXTO, TEXTO,
    VERDE_AZULADO, guardar_svg, lienzo, usar_estilo,
)

FONDO = HOJA
ESTRUCTURA = MARINO
CUERPO, MENOR = 11, 9.5
REJILLA = "#C3D1DC"
BANDA = "#D4E2EB"
CIELO_CLARO = "#DBE6EC"
ACERO_CLARO = "#9DB1C4"
AZUL = "#2767A8"
AMBIENTE = "#45698D"
PURPURA = "#604F8D"
ROJO_FRENTE = "#C8102E"      # color normalizado del frente cálido
TAPA = {"facecolor": FONDO, "edgecolor": "none", "pad": 1.4}

RAIZ = Path(__file__).resolve().parent.parent.parent
DESTINOS = {
    "es": RAIZ / "03-meteorologia" / "imagenes",
    "en": RAIZ / "en" / "03-meteorology" / "imagenes",
}
IDIOMA = "es"


def t(es, en):
    """El rótulo en el idioma que se está dibujando."""
    return en if IDIOMA == "en" else es


def destino(nombre):
    return DESTINOS[IDIOMA] / nombre


def miles(n):
    """20000 -> «20.000» en español y «20,000» en inglés."""
    s = f"{int(n):,}"
    return s if IDIOMA == "en" else s.replace(",", ".")


# --------------------------------------------------------------------------
# Trazos comunes
# --------------------------------------------------------------------------
def rotulo(ax, x, y, texto, ancho=None, **kw):
    return rotulo_comun(ax, x, y, texto, ancho, **{"fontsize": MENOR, "ha": "center", **kw})


def negrita(ax, x, y, texto, ancho=None, **kw):
    return rotulo(ax, x, y, texto, ancho, **{"fontweight": "bold", "color": ESTRUCTURA, **kw})


def flecha(ax, puntos, color=ESTRUCTURA, lw=2.0, punta=7.0, z=6, ambas=False, **kw):
    """Línea con punta maciza al final; grosor y punta, en puntos de imprenta."""
    x0, x1 = ax.get_xlim()
    escala = abs(x1 - x0) / (72 * ANCHO_PULGADAS)
    largo, medio = punta * escala, punta * 0.42 * escala
    p = [np.array(q, float) for q in puntos]

    def remate(fin, antes):
        u = (fin - antes) / np.hypot(*(fin - antes))
        n = np.array([-u[1], u[0]])
        poligono(ax, [fin, fin - u * largo + n * medio, fin - u * largo - n * medio], color, z + .1)
        return fin - u * largo * 0.85
    p[-1] = remate(p[-1], p[-2])
    if ambas:
        p[0] = remate(p[0], p[1])
    linea(ax, p, color, lw, z, **{"solid_capstyle": "butt", **kw})


def curva(p0, p1, p2, n=30):
    """Puntos de una Bézier cuadrática."""
    s = np.linspace(0, 1, n)[:, None]
    p0, p1, p2 = (np.array(p, float) for p in (p0, p1, p2))
    return (1 - s) ** 2 * p0 + 2 * s * (1 - s) * p1 + s ** 2 * p2


def bloque(ax, x0, y0, x1, y1, relleno, z=.5, **kw):
    ax.add_patch(mpatches.Rectangle((x0, y0), x1 - x0, y1 - y0, facecolor=relleno,
                                    edgecolor="none", zorder=z, **kw))


def caja_redonda(ax, x0, y0, x1, y1, relleno=BLANCO, borde=ESTRUCTURA, lw=1.6, z=5, radio=10):
    ax.add_patch(mpatches.FancyBboxPatch(
        (x0, y0), x1 - x0, y1 - y0, boxstyle=f"round,pad=0,rounding_size={radio}",
        facecolor=relleno, edgecolor=borde, lw=lw, zorder=z))


def insignia(ax, x, y, texto, r=25, tam=CUERPO + 3, relleno=ESTRUCTURA, color=BLANCO):
    disco(ax, x, y, r, relleno, z=7)
    rotulo(ax, x, y + r * .04, texto, fontsize=tam, fontweight="bold", color=color)


def cumulo(ax, cx, base, ancho, alto, z=4):
    """Cúmulo de base plana hecho con tres cúpulas, en unidades de los ejes."""
    u = np.linspace(-0.5, 0.5, 200)
    cupulas = [h * np.sqrt(np.clip(1 - ((u - c) / r) ** 2, 0, 1))
               for h, c, r in ((.56, -.30, .20), (1, -.01, .27), (.66, .28, .22))]
    y = base + np.maximum.reduce(cupulas) * alto
    ax.fill(np.r_[cx + u * ancho, cx - ancho / 2], np.r_[y, base], facecolor="#B1C6E0",
            edgecolor=ESTRUCTURA, lw=1.6, joinstyle="round", zorder=z)


def ejes(ax, xs, ys, x_texto, y_texto):
    """Ejes de una gráfica de datos."""
    ax.set_axis_on()
    ax.set_aspect("auto")
    ax.set_axisbelow(True)
    ax.grid(True, color=REJILLA, lw=.8)
    ax.set_xticks(xs, [f"−{abs(v)}" if v < 0 else str(v) for v in xs], fontsize=MENOR)
    ax.set_yticks(ys, [miles(v) for v in ys], fontsize=MENOR)
    ax.tick_params(color=ESTRUCTURA, width=1.2, length=4)
    ax.set_xlabel(x_texto, fontsize=CUERPO, fontweight="bold", labelpad=5)
    ax.set_ylabel(y_texto, fontsize=CUERPO, fontweight="bold", labelpad=5)
    for lado in ("top", "right"):
        ax.spines[lado].set_visible(False)
    for lado in ("left", "bottom"):
        ax.spines[lado].set_linewidth(1.4)


def senala(ax, texto, xy, xytext, color=ESTRUCTURA, fondo=FONDO, **kw):
    """Rótulo con flecha sobre una gráfica de datos."""
    ax.annotate(texto, xy=xy, xytext=xytext, zorder=7,
                arrowprops=dict(arrowstyle="-|>,head_length=0.5,head_width=0.27", color=color,
                                lw=1.4, shrinkA=2, shrinkB=5),
                bbox=dict(boxstyle="round,pad=0.2", fc=fondo, ec="none"),
                **{"fontsize": MENOR, "color": TEXTO, "ha": "left", "va": "center", **kw})


# --------------------------------------------------------------------------
# cap01 — Perfil de temperatura de la atmósfera estándar ISA
# --------------------------------------------------------------------------
def atmosfera_isa():
    """Perfil de temperatura ISA hasta 20.000 m (tropopausa a 11.000 m).

    Fuente: FAA AC 00-6B (2016), tabla 1-2; `cap01-la-atmosfera.qmd`.
      * Nivel del mar (0 m): 15 °C, 1013,25 hPa.
      * Gradiente troposférico: −6,5 °C / 1.000 m.
      * Tropopausa: 11.000 m (36.090 ft), −56,5 °C.
      * Estratosfera (11.000–20.000 m): temperatura constante −56,5 °C.
    """
    fig, ax = lienzo(0.62)
    ejes(ax, range(-70, 21, 10), range(0, 20001, 2000),
         t("Temperatura (°C)", "Temperature (°C)"), t("Altitud (m)", "Altitude (m)"))
    ax.axhspan(11000, 20000, facecolor=BANDA, zorder=0)
    ax.axhline(11000, color=ESTRUCTURA, lw=1.8, ls=(0, (5, 3)), zorder=2)
    ax.plot([15, -56.5, -56.5], [0, 11000, 20000], color=ESTRUCTURA, lw=3.2, zorder=4)
    for mec, ms, mew in ((NARANJA, 10.5, 1.2), (ESTRUCTURA, 8, 2.2)):
        ax.plot([15, -56.5], [0, 11000], "o", color=mec, ms=ms, mfc=FONDO, mew=mew,
                clip_on=False, zorder=6)
    ax.text(-17, 16100, t("Estratosfera", "Stratosphere"), fontsize=CUERPO + 2,
            fontweight="bold", color=ESTRUCTURA, ha="center", va="center",
            bbox=dict(boxstyle="round,pad=0.2", fc=BANDA, ec="none"), zorder=5)
    senala(ax, t("Tropopausa: 11.000 m (36.090 ft), −56,5 °C",
                 "Tropopause: 11,000 m (36,090 ft), −56.5 °C"),
           (-56.5, 11000), (-45, 12850), fondo=BANDA, fontweight="bold")
    senala(ax, t("Troposfera:\n−6,5 °C por cada 1.000 m", "Troposphere:\n−6.5 °C per 1,000 m"),
           (-19.1, 5250), (-8, 6900))
    senala(ax, t("Nivel del mar:\n15 °C, 1013,25 hPa", "Sea level:\n15 °C, 1013.25 hPa"),
           (15, 0), (-14, 1900), ha="right")
    ax.set_xlim(-70, 21)
    ax.set_ylim(0, 20000)
    return guardar_svg(fig, destino("03-cap01-atmosfera-isa.svg"))


# --------------------------------------------------------------------------
# cap02 — Fuerza del gradiente de presión e isobaras
# --------------------------------------------------------------------------
def _presion_campo(x, y):
    """Campo barométrico suave y monótono con A (izq.) y B (der.).

    Isobaras cerradas 1024 y 1020 alrededor de A; 1016, 1012, 1008, 1004 y 1000
    descendiendo de forma estrictamente monótona hacia B.
    Gradiente fuerte entre A y B; gradiente suave al este de B y oeste de A.
    """
    xh, yh = 2.15, 3.25
    xl, yl = 6.25, 3.15

    # Transición suave de anchura horizontal (sin salto de derivada en el centro).
    sx_h = 1.95 - 0.45 * np.tanh((x - xh) / 0.8)
    sy_h = 1.95
    r2_h = ((x - xh) / sx_h) ** 2 + ((y - yh) / sy_h) ** 2

    sx_l = 2.05 + 0.65 * np.tanh((x - xl) / 0.8)
    sy_l = 1.90
    r2_l = ((x - xl) / sx_l) ** 2 + ((y - yl) / sy_l) ** 2

    return 1013.2 + 13.8 * np.exp(-0.5 * r2_h) - 15.6 * np.exp(-0.5 * r2_l)


def _gradiente_numerico(x, y, eps=1e-3):
    dpdx = (_presion_campo(x + eps, y) - _presion_campo(x - eps, y)) / (2 * eps)
    dpdy = (_presion_campo(x, y + eps) - _presion_campo(x, y - eps)) / (2 * eps)
    return float(dpdx), float(dpdy)


def _viento(ax, x, y, ux, uy, longitud):
    """Flecha hueca del viento en superficie."""
    dx, dy = ux * longitud, uy * longitud
    ax.add_patch(mpatches.FancyArrow(
        x - dx * 0.45, y - dy * 0.45, dx, dy, width=0.15, head_width=0.40, head_length=0.34,
        length_includes_head=True, facecolor=BANDA, edgecolor=AZUL, linewidth=1.8,
        joinstyle="miter", zorder=7))


def _rotular_isobara(ax, cs, idx_nivel, valor, objetivo_xy):
    """Coloca exactamente un rótulo horizontal sobre el contorno del nivel dado,
    en el punto del contorno más próximo a `objetivo_xy`."""
    segs = cs.allsegs[idx_nivel]
    mejor_pt = None
    mejor_d2 = float("inf")
    ox, oy = objetivo_xy
    for seg in segs:
        if len(seg) < 5:
            continue
        d2 = (seg[:, 0] - ox) ** 2 + (seg[:, 1] - oy) ** 2
        i = int(np.argmin(d2))
        if d2[i] < mejor_d2:
            mejor_d2 = float(d2[i])
            mejor_pt = (float(seg[i, 0]), float(seg[i, 1]))
    if mejor_pt is not None:
        ax.text(
            mejor_pt[0], mejor_pt[1], str(valor),
            fontsize=CUERPO, fontweight="bold", color=ESTRUCTURA,
            ha="center", va="center",
            bbox=dict(boxstyle="round,pad=0.14", fc=FONDO, ec="none"),
            zorder=4,
        )


def gradiente_isobaras():
    """Mapa isobárico esquemático (hemisferio norte) sin costas.

    Fuente: FAA AC 00-6B (2016), §7.4–7.5; `cap02-viento.qmd`.
      * Isobaras cada 4 hPa: 1024, 1020, 1016, 1012, 1008, 1004, 1000.
      * Fuerza del gradiente: perpendicular a las isobaras, de A a B (discontinua).
      * Viento en superficie (HN): casi paralelo a las isobaras, sentido horario
        alrededor de A y antihorario alrededor de B, cruzando ~25° hacia B.
    """
    fig, ax = lienzo(0.66)
    fig.subplots_adjust(left=0, right=1, bottom=0, top=1)
    ax.set_xlim(0.0, 10.6)
    ax.set_ylim(-0.75, 6.25)
    x0, x1, y0, y1 = 0.15, 10.45, 0.25, 6.15
    ax.add_patch(mpatches.Rectangle((x0, y0), x1 - x0, y1 - y0, facecolor=FONDO,
                                    edgecolor=ESTRUCTURA, lw=1.8, zorder=3, fill=False))
    X, Y = np.meshgrid(np.linspace(x0, x1, 340), np.linspace(y0, y1, 240))
    niveles = [1000, 1004, 1008, 1012, 1016, 1020, 1024]
    cs = ax.contour(X, Y, _presion_campo(X, Y), levels=niveles, colors=ESTRUCTURA,
                    linewidths=1.7, zorder=2)
    sitios = {1024: (2.15, 4.45), 1020: (2.15, 5.20), 1016: (3.45, 0.90), 1012: (4.35, 0.90),
              1008: (6.30, 5.65), 1004: (6.30, 4.95), 1000: (6.30, 4.25)}
    for k, valor in enumerate(niveles):
        _rotular_isobara(ax, cs, k, valor, sitios[valor])
    for x, y, letra, color in ((2.15, 3.25, t("A", "H"), ESTRUCTURA), (6.25, 3.15, t("B", "L"), NARANJA)):
        ax.text(x, y, letra, fontsize=24, fontweight="bold", color=color, ha="center", va="center", zorder=6)

    # Fuerza del gradiente (−grad p) y viento, a 65° de ella en sentido horario (HN).
    for px, py, largo in ((4.02, 2.20, 0.96), (8.75, 3.65, 0.72)):
        g = -np.array(_gradiente_numerico(px, py))
        u = g / np.hypot(*g)
        p = np.array([px, py])
        flecha(ax, [p - u * largo * .45, p + u * largo * .55], lw=2.2, punta=9, z=5, ls=(0, (2.6, 1.3)))
    c, s = np.cos(np.radians(65)), np.sin(np.radians(65))
    for px, py, largo in ((4.52, 3.50, 1.32),    # isobaras juntas: viento fuerte
                          (6.40, 1.35, 1.00),    # sur de B: giro antihorario
                          (9.15, 2.45, 0.76),    # este de B: isobaras separadas, flojo
                          (0.95, 2.15, 0.76)):   # suroeste de A: giro horario
        gx, gy = _gradiente_numerico(px, py)
        ux, uy = -np.array([gx, gy]) / np.hypot(gx, gy)
        _viento(ax, px, py, ux * c + uy * s, -ux * s + uy * c, largo)

    marco = dict(boxstyle="round,pad=0.3", fc="#B7C9DB", ec=ESTRUCTURA, lw=1.4)
    for texto, xy, xt in (
            (t("Isobaras juntas:\nviento fuerte", "Isobars close together:\nstrong wind"),
             (4.02, 4.25), (4.15, 5.52)),
            (t("Isobaras separadas:\nviento flojo", "Isobars far apart:\nlight wind"),
             (9.25, 3.85), (8.95, 5.30))):
        ax.annotate(texto, xy=xy, xytext=xt, fontsize=MENOR, fontweight="bold", color=ESTRUCTURA,
                    ha="center", va="center", bbox=marco, zorder=8,
                    arrowprops=dict(arrowstyle="-|>,head_length=0.55,head_width=0.3",
                                    color=ESTRUCTURA, lw=1.6, shrinkA=0, shrinkB=0))
    ly = -0.26
    flecha(ax, [(0.45, ly), (1.40, ly)], lw=2.2, punta=9, ls=(0, (2.6, 1.3)))
    rotulo(ax, 1.55, ly, t("Fuerza del gradiente de presión", "Pressure gradient force"), ha="left")
    _viento(ax, 6.65, ly, 1.0, 0.0, 0.95)
    rotulo(ax, 7.35, ly, t("Viento en superficie", "Surface wind"), ha="left")
    return guardar_svg(fig, destino("03-cap02-gradiente-isobaras.svg"))


# --------------------------------------------------------------------------
# cap02 — Ciclo de las brisas de ladera
# --------------------------------------------------------------------------
def _onda(x, y0, y1, amplitud=4.5, vueltas=3):
    s = np.linspace(0, 1, 60)
    return np.c_[x + amplitud * np.sin(s * vueltas * 2 * np.pi), y0 + (y1 - y0) * s]


def ciclo_anabatico_catabatico():
    """De día el aire sube por las laderas soleadas; de noche baja por ellas al valle.

    Fuente: FAA AC 00-6B (2016), §9.6 y §9.8; `cap02-viento.qmd`.
    """
    # Los dos paneles del modelo, uno sobre otro, con su texto debajo.
    bajo_dia, alto_noche = 420, 625
    fig, ax = lienzo_pixeles((293, -62, 1344, 1036))
    baja = alto_noche - 427
    cuerpo = dict(ha="left", va="top", linespacing=1.25)

    negrita(ax, 300, -32, t("Vientos anabáticos (brisas de valle), de día",
                            "Anabatic winds (valley breezes), by day"), 1000, ha="left", fontsize=CUERPO + 2)
    pegar_arte(ax, "03-cap02-brisa-de-dia")
    crestas = t("Térmicas en\ncrestas soleadas", "Thermals on\nsunny ridges")
    laderas = t("Térmicas en\nladeras soleadas", "Thermals on\nsunny slopes")
    rotulo(ax, 560, 52, crestas, 180, linespacing=1.1)
    rotulo(ax, 690, 120, laderas, 180, linespacing=1.1)
    rotulo(ax, 1225, 76, crestas, 180, linespacing=1.1)
    rotulo(ax, 1012, 158, laderas, 180, linespacing=1.1)
    rotulo(ax, 828, 184, t("Subsidencia\ncompensatoria\nsuave", "Gentle\ncompensating\nsubsidence"),
           180, linespacing=1.1)
    y = bajo_dia + 14
    rotulo(ax, 300, y, t(
        "El sol calienta antes las laderas y las crestas que el\nfondo del valle. Ese aire se hace"
        " menos denso, sube y\n«succiona» aire más fresco del fondo, ladera arriba.",
        "The sun heats the slopes and ridges before the valley\nfloor. That air becomes less dense,"
        " rises and “sucks”\ncooler air up the hillsides from the valley floor."), 560, **cuerpo)
    for k, (icono, texto) in enumerate((
            ("flecha", t("Disparadores excelentes de térmicas.", "Excellent triggers for thermals.")),
            ("sol", t("Busca siempre las laderas orientadas\nal sol (solanas).",
                      "Always look for slopes facing\nthe sun.")))):
        yk = y + 14 + 42 * k
        if icono == "flecha":
            flecha(ax, [tuple(q) for q in _onda(905, yk + 16, yk - 6, 3.5, 2)] + [(905, yk - 20)], lw=1.8)
        else:
            for a in np.radians(np.arange(0, 360, 45)):
                linea(ax, [(905 + r * np.cos(a), yk + 14 + r * np.sin(a)) for r in (15, 21)], lw=1.2)
            disco(ax, 905, yk + 14, 11, "#FAC52C", ESTRUCTURA, 1.2)
        rotulo(ax, 935, yk, texto, 400, ha="left", va="center" if k == 0 else "top", linespacing=1.2)

    negrita(ax, 300, alto_noche - 32, t("Vientos catabáticos (brisas de montaña), al atardecer y de noche",
                                       "Katabatic winds (mountain breezes), in the evening and at night"),
            1040, ha="left", fontsize=CUERPO + 2)
    pegar_arte(ax, "03-cap02-brisa-de-noche", (280, 415, 1356, 770), (280, 415 + baja))
    disco(ax, 355, 470 + baja, 28, "#FBFCFC")
    for dx, dy, r in ((-10, -4, 9), (8, 9, 5), (12, -8, 4)):
        disco(ax, 355 + dx, 470 + baja + dy, r, "#D4DDE2", z=4.1)
    for x, dy in ((440, 468), (560, 448), (612, 470), (655, 465), (648, 446), (905, 462), (960, 446),
                  (1000, 472), (1140, 455), (1185, 478), (1240, 450), (1290, 470), (1322, 448)):
        disco(ax, x, dy + baja, 1.7, "#FFFFFF")
    for x, y0, y1 in ((507, 506, 462), (531, 508, 462), (773, 548, 512), (797, 545, 512),
                      (1042, 506, 464), (1066, 508, 464)):
        flecha(ax, [tuple(q) for q in _onda(x, y0 + baja, y1 + baja + 6, 3)] + [(x, y1 + baja - 8)],
               "#FFFFFF", 1.4, 5)
    rotulo(ax, 785, 474 + baja, t("Las cimas se enfrían\nrápidamente", "The peaks cool\nquickly"), 230,
           color="#FFFFFF", linespacing=1.1)
    negrita(ax, 790, 664 + baja, t("Aire frío y denso\nacumulado en el\nfondo del valle",
                                   "Cold, dense air\ncollected on the\nvalley floor"), 240, linespacing=1.08)
    rotulo(ax, 300, 756 + baja + 14, t(
        "Ocurre lo inverso: las cimas se enfrían deprisa al emitir radiación al espacio, y el aire frío y\n"
        "denso «resbala» ladera abajo hasta acumularse en el fondo del valle.",
        "The reverse happens: the peaks cool quickly by radiating heat into space, and the cold,\n"
        "dense air “slides” down the slopes and collects on the valley floor."), 1040, **cuerpo)
    return guardar_svg(fig, destino("03-cap02-ciclo-anabatico-catabatico.svg"), decimales=1)


# --------------------------------------------------------------------------
# cap02 — Vuelo de ladera
# --------------------------------------------------------------------------
def vuelo_ladera():
    """El viento remonta el escarpe; la zona de ascendencia queda delante y encima."""
    fig, ax = lienzo_pixeles((0, 10, 1152, 864))
    pegar_arte(ax, "03-cap02-vuelo-ladera")
    # Zona de ascendencia: la del modelo.
    zona = np.array([(312, 497), (318, 470), (345, 428), (385, 382), (440, 328), (495, 283), (555, 237),
                     (600, 206), (640, 180), (685, 157), (730, 148), (770, 158), (795, 190), (806, 235),
                     (810, 290), (805, 350), (795, 400), (775, 450), (745, 500), (700, 548), (645, 580),
                     (580, 596), (515, 600), (445, 594), (385, 576), (340, 545)], float)
    k = np.arange(len(zona) + 1)
    s = np.linspace(0, len(zona), 300)
    borde = np.c_[np.interp(s, k, np.r_[zona[:, 0], zona[0, 0]]), np.interp(s, k, np.r_[zona[:, 1], zona[0, 1]])]
    for _ in range(12):
        borde = (np.roll(borde, 2, 0) + borde + np.roll(borde, -2, 0)) / 3
    poligono(ax, borde, CIELO_CLARO, z=2)
    linea(ax, [*borde, borde[0]], ESTRUCTURA, 2.2, 4, ls=(0, (4, 2.4)), solid_capstyle="butt",
          dash_capstyle="butt")
    # Líneas de corriente: todas suben sobre el escarpe, más cuanto más abajo pasan.
    x = np.linspace(22, 1070, 120)
    for y0, y1, centro in ((42, 42, 700), (114, 104, 690), (186, 164, 690), (258, 222, 680), (340, 280, 680),
                           (425, 340, 680), (518, 400, 670), (617, 460, 665)):
        y = y0 + (y1 - y0) / (1 + np.exp(-(x - centro) / 95))
        flecha(ax, [*zip(x, y), (1094, y[-1])], NARANJA, 2.0, 8, z=3)
    negrita(ax, 590, 335, t("Zona de\nascendencia", "Zone\nof lift"), 260, fontsize=CUERPO + 2,
            bbox={**TAPA, "facecolor": CIELO_CLARO})
    rotulo(ax, 428, 686, t("Remolino", "Eddy"), 130, ha="right", fontsize=CUERPO)
    flecha(ax, [(438, 686), (508, 686)], lw=1.6)
    return guardar_svg(fig, destino("03-cap02-vuelo-ladera.svg"), decimales=1)


# --------------------------------------------------------------------------
# cap02 — Efecto Foehn y Stau
# --------------------------------------------------------------------------
def fohn_stau():
    """Sube húmedo por barlovento y baja seco por sotavento, donde llega más caliente.

    Fuente: ejemplo de `cap02-viento.qmd`: 15 °C en barlovento, unos 22 °C en sotavento
    (DALR 1 °C/100 m; SALR unos 0,5 °C/100 m).
    """
    fig, ax = lienzo_pixeles((0, 20, 1152, 864))
    pegar_arte(ax, "03-cap02-fohn-stau")
    grande = dict(fontsize=CUERPO + 4)
    negrita(ax, 65, 66, t("Barlovento", "Windward"), 300, ha="left", **grande)
    negrita(ax, 1088, 66, t("Sotavento", "Leeward"), 300, ha="right", **grande)
    negrita(ax, 628, 152, t("Pared de\nFoehn", "Foehn\nwall"), 200, fontsize=CUERPO)
    negrita(ax, 86, 246, t("Nube orográfica", "Orographic cloud"), 300, ha="left", fontsize=CUERPO)
    negrita(ax, 340, 352, t("Ascenso\nadiabático\nhúmedo\n(SALR)", "Moist\nadiabatic\nascent\n(SALR)"), 160)
    negrita(ax, 170, 535, t("Ascenso\nadiabático\nseco (DALR)", "Dry\nadiabatic\nascent (DALR)"), 180)
    negrita(ax, 885, 325, t("Descenso\nadiabático seco\n(DALR)", "Dry adiabatic\ndescent\n(DALR)"), 250)
    claro = dict(color="#FFFFFF", fontsize=CUERPO)
    negrita(ax, 665, 640, t("Viento\ndescendente\ncálido y seco\n(Foehn)", "Warm, dry\ndescending\nwind\n(Foehn)"),
            215, **claro)
    negrita(ax, 65, 813, t("Temperatura del valle\n(barlovento): 15 °C", "Valley temperature\n(windward): 15 °C"),
            400, ha="left", **claro)
    negrita(ax, 1088, 813, t("Temperatura del valle\n(sotavento): 22 °C", "Valley temperature\n(leeward): 22 °C"),
            400, ha="right", **claro)
    return guardar_svg(fig, destino("03-cap02-fohn-stau.svg"), decimales=1)


# --------------------------------------------------------------------------
# cap02 — Brisa marina
# --------------------------------------------------------------------------
def brisa_marina():
    """El aire marítimo entra bajo el del interior y ambos ascienden en la convergencia."""
    fig, ax = lienzo_pixeles((0, 0, 1493, 650))
    pegar_arte(ax, "03-cap02-brisa-marina")
    bloque(ax, 866, 564, 912, 572, "#D9BE99", 2)
    linea(ax, [(862, 569), (914, 566)], ESTRUCTURA, 1.0, 4)
    linea(ax, [(921, 384), (921, 566)], ESTRUCTURA, 1.4, 4, ls=(0, (4, 2.5)), solid_capstyle="butt")
    negrita(ax, 440, 512, t("Aire marítimo más frío", "Cooler sea air"), 420, color=AZUL)
    negrita(ax, 1318, 500, t("Aire interior más cálido", "Warmer inland air"), 340, color=NARANJA_TEXTO)
    negrita(ax, 1014, 376, t("Nube de cortina", "Curtain cloud"), 260, ha="left")
    negrita(ax, 921, 607, t("Línea de convergencia", "Convergence line"), 420)
    return guardar_svg(fig, destino("03-cap02-brisa-marina.svg"), decimales=1)


# --------------------------------------------------------------------------
# cap02 — Circulación a través de una calle de nubes
# --------------------------------------------------------------------------
def calles_nubes():
    """Corte transversal de dos calles de nubes: cuatro rodillos contrarrotatorios.

    Fuente: FAA Glider Flying Handbook (FAA-H-8083-13B, 2024), cap. 9,
    fig. 9-12 «Circulation across a cloud street»; `cap02-viento.qmd`.
      * La capa convectiva tiene una altura H, limitada por una inversión.
      * Entre dos calles hay unas 3H, y el dibujo está a esa escala.
      * Los rodillos alternan giro antihorario–horario–antihorario–horario:
        suben juntos bajo cada hilera de cúmulos y bajan juntos en el claro.
      * El viento sopla a lo largo de las calles (perpendicular al dibujo).
    """
    fig, ax = lienzo(0.345)
    fig.subplots_adjust(left=0, right=1, bottom=0, top=1)
    ax.set_xlim(-0.62, 6.20)
    ax.set_ylim(-0.46, 0.345 * 6.82 - 0.46)
    bloque(ax, 0, -0.16, 6, 0, "#DFE4EE")
    linea(ax, [(0, 0), (6, 0)], ESTRUCTURA, 2.4, 2, solid_capstyle="butt")
    bloque(ax, 0, 1, 6, 1.24, BANDA)
    linea(ax, [(0, 1), (6, 1)], ESTRUCTURA, 2.0, 2, ls=(0, (5, 3)), solid_capstyle="butt")
    negrita(ax, 5.95, 1.12, t("Inversión: techo de la capa convectiva",
                              "Inversion: top of the convective layer"), 3.4, ha="right")
    for cx in (1.5, 4.5):
        cumulo(ax, cx, 0.78, 1.05, 0.21, 5)
        linea(ax, [(cx, 1.30), (cx, 1.62)], ESTRUCTURA, 1.3, 3)
    # Cada rodillo, dos arcos con la punta en el sentido de giro que ve el lector.
    for k, cx in enumerate((0.75, 2.25, 3.75, 5.25)):
        for a0, a1 in ((100, 258), (280, 438)):
            a = np.radians(np.linspace(a0, a1, 50))
            a = a[::-1] if k % 2 else a
            flecha(ax, np.c_[cx + 0.58 * np.cos(a), 0.40 + 0.31 * np.sin(a)], ESTRUCTURA, 2.4, 9, z=4)
    for x, y0, y1, texto, color in (
            (1.5, 0.10, 0.70, t("Ascendencia", "Lift"), VERDE_AZULADO),
            (3.0, 0.72, 0.10, t("Descendencia", "Sink"), NARANJA),
            (4.5, 0.10, 0.70, t("Ascendencia", "Lift"), VERDE_AZULADO)):
        flecha(ax, [(x, y0), (x, y1)], color, 4.2, 13, z=6)
        negrita(ax, x, -0.31, texto, 1.4, fontsize=CUERPO,
                color=NARANJA_TEXTO if color == NARANJA else color)
    flecha(ax, [(-0.22, 0), (-0.22, 1)], lw=1.8, punta=8, ambas=True)
    negrita(ax, -0.42, 0.5, "H", fontsize=CUERPO + 4)
    flecha(ax, [(1.5, 1.50), (4.5, 1.50)], lw=1.8, punta=8, ambas=True)
    negrita(ax, 3.0, 1.50, t("≈ 3H entre calles", "≈ 3H between streets"), 1.7, fontsize=CUERPO + 1,
            bbox={**TAPA, "pad": 3})
    disco(ax, -0.32, 1.50, 0.13, FONDO, ESTRUCTURA, 1.8)
    for d in (1, -1):
        linea(ax, [(-0.32 - .085, 1.5 - d * .085), (-0.32 + .085, 1.5 + d * .085)], ESTRUCTURA, 1.8, 5)
    rotulo(ax, -0.12, 1.50, t("Viento a lo largo\nde las calles", "Wind along\nthe streets"), 1.5, ha="left")
    return guardar_svg(fig, destino("03-cap02-calles-nubes.svg"))


# --------------------------------------------------------------------------
# cap02 — Convergencia topográfica
# --------------------------------------------------------------------------
def convergencia_topografica():
    """Vista en planta: el viento rodea el relieve y vuelve a juntarse a sotavento."""
    fig, ax = lienzo_pixeles((40, 20, 1244, 590))
    nombre = "03-cap02-convergencia-topografica"
    pegar_arte(ax, nombre, (0, 90, 864, 590))
    # El caso B, que en el modelo va debajo, se pone al lado.
    pegar_arte(ax, nombre, (200, 655, 700, 1152), (200 + 595, 105))
    linea(ax, [(850, 40), (850, 575)], ACERO_CLARO, 1.2, 2)
    for x, letra, xt in ((75, "A", 431), (895, "B", 595 + 431)):
        insignia(ax, x, 60, letra, 24, relleno=VERDE_AZULADO)
        negrita(ax, xt, 62, t("Línea de\nconvergencia", "Convergence\nline"), 200, fontsize=CUERPO)
    return guardar_svg(fig, destino("03-cap02-convergencia-topografica.svg"), decimales=1)


# --------------------------------------------------------------------------
# cap03 — Estabilidad
# --------------------------------------------------------------------------
def estabilidad():
    """Una burbuja seca que sube de 20 a 11 °C, en un ambiente a 9 °C (A) o a 13 °C (B).

    Fuente: FAA Glider Flying Handbook (FAA-H-8083-13B, 2024), cap. 9;
    `cap03-termodinamica.qmd`.
    """
    fig, ax = lienzo_pixeles((0, 14, 1152, 864))
    pegar_arte(ax, "03-cap03-estabilidad")
    claro = dict(color="#FFFFFF", fontweight="bold")
    for dx, y, letra, titulo, ambiente, texto in (
            (0, 290, "A", t("Aire inestable", "Unstable air"), 9,
             t("El ambiente se enfría más\ndeprisa: la burbuja queda más\ncaliente y sigue subiendo.",
               "The surroundings cool faster\nthan the bubble: it stays\nwarmer and keeps rising.")),
            (577, 270, "B", t("Aire estable", "Stable air"), 13,
             t("El ambiente se enfría más\ndespacio: la burbuja queda más\nfría y vuelve a bajar.",
               "The surroundings cool more\nslowly than the bubble: it ends\nup colder and sinks back."))):
        negrita(ax, 76 + dx, 73, letra, fontsize=CUERPO + 6)
        negrita(ax, 134 + dx, 73, titulo, 420, ha="left", fontsize=CUERPO + 6)
        rotulo(ax, 270 + dx, y, "11 °C", 170, fontsize=CUERPO + 4, **claro)
        rotulo(ax, 94 + dx, 278, f"{ambiente} °C", 86, fontsize=CUERPO + 1, **claro)
        rotulo(ax, 94 + dx, 232, t("Ambiente", "Surroundings"), 160)
        rotulo(ax, 463 + dx, 278, t("3.000 ft", "3,000 ft"), 130, fontsize=CUERPO + 1, **claro)
        rotulo(ax, 286 + dx, 511, texto, 440, fontsize=CUERPO)
        rotulo(ax, 270 + dx, 756, "20 °C", 105, fontsize=CUERPO + 1, **claro)
    return guardar_svg(fig, destino("03-cap03-estabilidad.svg"), decimales=1)


# --------------------------------------------------------------------------
# cap03 — Base de los cúmulos
# --------------------------------------------------------------------------
def base_cumulos_dalr_nca():
    """Gráfico temperatura–altura de la formación de la base de los cúmulos.

    Fuente: FAA AC 00-6B (2016), §11.2–11.3; `cap03-termodinamica.qmd`.
      * T superficie = 26 °C, Td = 16 °C → (26 − 16) × 400 = 4.000 ft.
      * Burbuja (DALR −3 °C/1.000 ft): (26 °C, 0 ft) → (14 °C, 4.000 ft).
      * Punto de rocío (−0,5 °C/1.000 ft): (16 °C, 0 ft) → (14 °C, 4.000 ft).
      * Burbuja saturada (SALR −1,5 °C/1.000 ft): (14 °C, 4.000 ft) → (9,5 °C, 7.000 ft).
      * Ambiente ilustrativo: parte de la temperatura en tierra (26 °C, la del METAR) y se
        enfría más deprisa que la burbuja en los primeros cientos de pies, como sobre el
        suelo recalentado de un día de térmicas: (26 °C, 0) → (22 °C, 600) → (10 °C, 4.000)
        → (2 °C, 7.000).
    """
    fig, ax = lienzo(0.70)
    ejes(ax, range(0, 31, 5), range(0, 7001, 1000), t("Temperatura (°C)", "Temperature (°C)"),
         t("Altura sobre el aeródromo (ft)", "Height above the aerodrome (ft)"))
    ax.axhline(4000, color=ESTRUCTURA, lw=2.0, ls=(0, (5, 3)), zorder=2)
    cumulo(ax, 24.8, 4000, 7.2, 1450, 3)
    ax.plot([26, 22, 10, 2], [0, 600, 4000, 7000], color=AMBIENTE, lw=2.2, ls="-.", zorder=3)
    ax.plot([16, 14], [0, 4000], color=VERDE_AZULADO, lw=2.8, ls=(0, (4, 2)), zorder=4)
    ax.plot([26, 14, 9.5], [0, 4000, 7000], color=NARANJA, lw=3.0, zorder=5)
    for x, y, color, relleno in ((26, 0, NARANJA, FONDO), (16, 0, VERDE_AZULADO, FONDO),
                                 (14, 4000, ESTRUCTURA, NARANJA)):
        ax.plot([x], [y], "o", color=color, ms=8, mfc=relleno, mew=2.2, clip_on=False, zorder=7)
    ax.text(24.8, 3840, t("Base del cúmulo (NCA)", "Cumulus base (LCL)"), fontsize=MENOR,
            fontweight="bold", color=ESTRUCTURA, ha="center", va="top", bbox=TAPA, zorder=7)
    ax.text(13.2, 4130, "14 °C", fontsize=CUERPO, fontweight="bold", color=ESTRUCTURA,
            ha="right", va="bottom", bbox=TAPA, zorder=7)
    ax.text(29.6, 6950, t("T = 26 °C, Td = 16 °C\n(26 − 16) × 400 = 4.000 ft",
                          "T = 26 °C, Td = 16 °C\n(26 − 16) × 400 = 4,000 ft"),
            fontsize=MENOR, fontweight="bold", ha="right", va="top", linespacing=1.3, zorder=8,
            bbox=dict(boxstyle="round,pad=0.4", fc=FONDO, ec=ESTRUCTURA, lw=1.4))
    senala(ax, t("Burbuja saturada:\nunos −1,5 °C por\ncada 1.000 ft (SALR)",
                 "Saturated bubble:\nabout −1.5 °C per\n1,000 ft (SALR)"), (11.4, 5750), (13.3, 6200), NARANJA)
    senala(ax, t("Burbuja:\n−3 °C por cada\n1.000 ft (DALR)", "Bubble:\n−3 °C per\n1,000 ft (DALR)"),
           (20.9, 1700), (23.0, 2700), NARANJA)
    senala(ax, t("Punto de rocío:\n−0,5 °C por cada 1.000 ft", "Dew point:\n−0.5 °C per 1,000 ft"),
           (15, 2000), (0.8, 2550), VERDE_AZULADO)
    senala(ax, t("Ambiente", "Surroundings"), (5.5, 5680), (0.8, 5100), AMBIENTE)
    ax.annotate("", xy=(23, 1000), xytext=(15.5, 1000), zorder=6,
                arrowprops=dict(arrowstyle="<|-|>,head_length=0.5,head_width=0.27", color=ESTRUCTURA,
                                lw=1.5, shrinkA=1.5, shrinkB=1.5))
    ax.text(14.6, 1000, t("Se acercan 2,5 °C\npor cada 1.000 ft", "They close by 2.5 °C\nper 1,000 ft"),
            fontsize=MENOR, ha="right", va="center", bbox=TAPA, zorder=7)
    ax.set_xlim(0, 30)
    ax.set_ylim(0, 7100)
    return guardar_svg(fig, destino("03-cap03-base-cumulos-dalr-nca.svg"))


# --------------------------------------------------------------------------
# cap03 — Modelos de térmica y ciclo de vida
# --------------------------------------------------------------------------
def modelo_burbuja():
    """Anillo de vórtice. Fuente: FAA-H-8083-13B (2024), cap. 9, fig. 9-6."""
    fig, ax = lienzo_pixeles((0, 14, 1152, 850))
    pegar_arte(ax, "03-cap03-modelo-burbuja")
    k = dict(fontsize=CUERPO)
    rotulo(ax, 282, 150, t("Aire\ndescendente", "Descending\nair"), 200, ha="right", **k)
    rotulo(ax, 872, 140, t("Aire descendente", "Descending air"), 270, ha="left", **k)
    rotulo(ax, 274, 285, t("Zona de succión", "Suction zone"), 260, ha="right", **k)
    rotulo(ax, 878, 285, t("Zona de succión", "Suction zone"), 260, ha="left", **k)
    rotulo(ax, 576, 533, t("Viento ascendente\n(corriente térmica)", "Updraught\n(thermal)"), 248, **k)
    rotulo(ax, 378, 630, t("Viento de entrada", "Inflow"), 300, ha="right", **k)
    rotulo(ax, 774, 630, t("Viento de entrada", "Inflow"), 300, ha="left", **k)
    ambiente = t("Aire ambiente\nconvergente", "Converging\nambient air")
    rotulo(ax, 286, 712, ambiente, 230, ha="right", **k)
    rotulo(ax, 866, 712, ambiente, 230, ha="left", **k)
    return guardar_svg(fig, destino("03-cap03-modelo-burbuja.svg"), decimales=1)


def modelo_columna():
    """Pluma continua. Fuente: FAA-H-8083-13B (2024), cap. 9, fig. 9-7. No lleva rótulos."""
    fig, ax = lienzo_pixeles((-330, 14, 1190, 1150))
    pegar_arte(ax, "03-cap03-modelo-columna")
    return guardar_svg(fig, destino("03-cap03-modelo-columna.svg"), decimales=1)


def ciclo_vida_termica():
    """De la burbuja que se desprende al cúmulo que se disuelve, con el viento de izquierda a derecha."""
    fig, ax = lienzo_pixeles((0, 20, 1493, 636))
    pegar_arte(ax, "03-cap03-ciclo-vida-termica")
    negrita(ax, 205, 337, t("Viento", "Wind"), 190, ha="right", fontsize=CUERPO + 2)
    return guardar_svg(fig, destino("03-cap03-ciclo-vida-termica.svg"), decimales=1)


# --------------------------------------------------------------------------
# cap04 — Los diez géneros de nubes
# --------------------------------------------------------------------------
def familias_nubes_perfil():
    """Los diez géneros de la OMM por pisos, en latitudes medias.

    Fuente: OMM, Atlas Internacional de Nubes; `cap04-nubes-y-niebla.qmd`.
      * Piso bajo: superficie–2 km; medio: 2–7 km; alto: 5–13 km. El medio y el alto
        se solapan entre 5 y 7 km.
      * El nimboestrato se clasifica en el piso medio, pero se extiende a los otros.
      * Cúmulos y cumulonimbos, aparte: se desarrollan en vertical.
    """
    fig, ax = lienzo_pixeles((62, 26, 1282, 716))

    def y(km):
        return 699 - km * (699 - 102) / 13
    x0, x1 = 168, 896
    for a, b, color in ((0, 2, "#DCECE1"), (2, 5, "#D6E3ED"), (5, 7, "#C6D7E5"), (7, 13, "#E4EDF5")):
        bloque(ax, x0, y(b), x1, y(a), color)
    for km in (2, 5, 7):
        linea(ax, [(x0, y(km)), (x1, y(km))], ESTRUCTURA, 1.5, .8, ls=(0, (5, 3)), solid_capstyle="butt")
    linea(ax, [(x1, y(13)), (x1, y(0))], ESTRUCTURA, 1.8, .8, ls=(0, (4, 2.5)), solid_capstyle="butt")
    linea(ax, [(x0, y(13)), (x0, y(0)), (1268, y(0))], ESTRUCTURA, 2.0, 3)
    pegar_arte(ax, "03-cap04-familias-nubes-perfil", z=2)
    for km in (0, 2, 5, 7, 10, 13):
        linea(ax, [(x0 - 12, y(km)), (x0, y(km))], ESTRUCTURA, 1.8, 3)
        rotulo(ax, x0 - 18, y(km), str(km), ha="right", fontsize=CUERPO)
    negrita(ax, 82, 400, t("Altura (km)", "Height (km)"), rotation=90, fontsize=CUERPO, color=TEXTO)
    negrita(ax, x0, 62, t("Latitudes medias", "Middle latitudes"), 420, ha="left", fontsize=CUERPO + 2)
    negrita(ax, 1085, 62, t("Desarrollo vertical", "Vertical development"), 370, fontsize=CUERPO + 2)
    for km, texto in ((12.55, t("Piso alto (5–13 km)", "High étage (5–13 km)")),
                      (6.55, t("Piso medio (2–7 km)", "Middle étage (2–7 km)")),
                      (1.62, t("Piso bajo (superficie–2 km)", "Low étage (surface–2 km)"))):
        negrita(ax, x0 + 14, y(km), texto, 420, ha="left", color=TEXTO)
    for x, yy, texto in (
            (303, 262, t("Cirros (Ci)", "Cirrus (Ci)")), (537, 262, t("Cirrocúmulos (Cc)", "Cirrocumulus (Cc)")),
            (750, 332, t("Cirroestratos (Cs)", "Cirrostratus (Cs)")),
            (300, 552, t("Altocúmulos (Ac)", "Altocumulus (Ac)")), (520, 548, t("Altoestratos (As)", "Altostratus (As)")),
            (300, 681, t("Estratos (St)", "Stratus (St)")), (520, 681, t("Estratocúmulos (Sc)", "Stratocumulus (Sc)"))):
        rotulo(ax, x, yy, texto, 235)
    negrita(ax, 747, 506, t("Nimboestratos (Ns)", "Nimbostratus (Ns)"), 235, color=TEXTO)
    rotulo(ax, 978, 532, t("Cúmulos\n(Cu)", "Cumulus\n(Cu)"), 130)
    caja_redonda(ax, 1030, 356, 1233, 437, FONDO, NARANJA, 1.8)
    rotulo(ax, 1131, 397, t("Cumulonimbos\n(Cb)", "Cumulonimbus\n(Cb)"), 192, fontsize=CUERPO)
    return guardar_svg(fig, destino("03-cap04-familias-nubes-perfil.svg"), decimales=1)


# --------------------------------------------------------------------------
# cap04 — Onda de montaña
# --------------------------------------------------------------------------
def onda_montana():
    """Perfil de viento y temperatura, y sistema de onda a sotavento.

    Fuente: FAA Glider Flying Handbook (FAA-H-8083-13B, 2024), cap. 9;
    `cap04-nubes-y-niebla.qmd`.
    """
    fig, ax = lienzo_pixeles((30, 24, 1318, 772))
    pegar_arte(ax, "03-cap04-onda-montana")
    linea(ax, [(722, 630), (768, 680)], "#4D3E33", 1.2, 2)
    # Panel izquierdo: la escala del modelo, 98 px cada 5.000 ft.
    bloque(ax, 104, 591, 396, 668, "#D3E2D3")
    bloque(ax, 104, 668, 396, 708, "#B3C9AF")
    linea(ax, curva((116, 707), (126, 655), (146, 602)), ESTRUCTURA, 2.4, 3)
    linea(ax, [(146, 602), (221, 496), (289, 200)], ESTRUCTURA, 2.4, 3)
    linea(ax, curva((289, 200), (293, 146), (240, 135)), ESTRUCTURA, 2.4, 3)
    linea(ax, curva((240, 135), (196, 126), (193, 96)), ESTRUCTURA, 2.4, 3)
    linea(ax, [(136, 96), (121, 158), (322, 508), (333, 616), (383, 707)], NARANJA, 2.4, 3)
    for a, b in ((104, 396), (411, 1303)):
        arriba = 96 if a == 104 else 38
        linea(ax, [(a, arriba), (b, arriba), (b, 708), (a, 708), (a, arriba)], ESTRUCTURA, 1.8, 5)
    for miles_ft, yy in ((5, 625), (10, 531), (15, 431), (20, 331), (25, 233), (30, 136)):
        linea(ax, [(92, yy), (104, yy)], ESTRUCTURA, 1.8, 5)
        rotulo(ax, 88, yy, str(miles_ft), ha="right")
    negrita(ax, 43, 400, t("Altitud (miles de pies)", "Altitude (thousands of feet)"), rotation=90)
    negrita(ax, 340, 262, t("Viento", "Wind"), 105)
    negrita(ax, 190, 226, t("Temperatura", "Temperature"), rotation=-60, color=NARANJA_TEXTO)
    for yy in (504, 576):
        linea(ax, [(286, yy), (316, yy)], ESTRUCTURA, 1.4, 4)
    flecha(ax, [(301, 508), (301, 572)], lw=1.4, punta=6, ambas=True)
    rotulo(ax, 283, 548, t("Capa\nestable", "Stable\nlayer"), 86, ha="right")
    negrita(ax, 210, 60, t("Viento", "Wind"), 120, fontsize=CUERPO)
    flecha(ax, [(270, 60), (386, 60)], lw=1.8, punta=8)

    # Panel derecho.
    negrita(ax, 426, 75, t("Lenticulares estacionarios: cirrocúmulos (CCSL)\ny altocúmulos (ACSL)",
                           "Stationary lenticulars: cirrocumulus (CCSL) and\naltocumulus (ACSL)"), 700, ha="left")
    negrita(ax, 772, 122, "CCSL", 70, ha="right")
    negrita(ax, 880, 177, t("Tropopausa", "Tropopause"), 190)
    negrita(ax, 878, 346, "ACSL", 66)
    negrita(ax, 1157, 352, t("Región de onda\na sotavento", "Lee wave\nregion"), 220, bbox=TAPA)
    rotulo(ax, 874, 592, t("Nube rodillo", "Rotor cloud"), 190)
    negrita(ax, 1140, 640, t("Zona turbulenta\ninferior", "Lower turbulent\nzone"), 230, ha="right")
    linea(ax, [(1157, 575), (1157, 645)], ESTRUCTURA, 1.4, 6)
    rotulo(ax, 560, 622, t("Nube de\ncasquete", "Cap\ncloud"), 130, color="#FFFFFF", fontweight="bold")
    flecha(ax, [(560, 584), (560, 528)], "#FFFFFF", 1.5, 6)
    negrita(ax, 908, 694, t("Distancia horizontal", "Horizontal distance"), 330, ha="right")
    for x, color, texto in ((411, NARANJA, t("Corriente descendente principal", "Main downdraught")),
                            (870, PURPURA, t("Corriente ascendente principal", "Main updraught"))):
        flecha(ax, [(x, 744), (x + 58, 744)], color, 5, 12)
        rotulo(ax, x + 70, 744, texto, 410, ha="left")
    return guardar_svg(fig, destino("03-cap04-onda-montana.svg"), decimales=1)


# --------------------------------------------------------------------------
# cap05 — Virga y microrráfaga
# --------------------------------------------------------------------------
def virga_microburst():
    """La lluvia se evapora, enfría el aire y la columna cae y se abre en el suelo."""
    fig, ax = lienzo_pixeles((0, 0, 1152, 846))
    pegar_arte(ax, "03-cap05-virga-microburst")
    k = dict(fontsize=CUERPO)
    negrita(ax, 576, 80, t("Base de la nube de tormenta", "Storm cloud base"), 460, **k)
    negrita(ax, 205, 228, t("Lluvia\n(virga)", "Rain\n(virga)"), 130, **k)
    negrita(ax, 576, 314, t("Evaporación", "Evaporation"), 190, **k)
    negrita(ax, 838, 452, t("Columna de\ndescenso masivo\n(microburst)", "Massive\ndowndraught\n(microburst)"), 250, **k)
    negrita(ax, 200, 558, t("Cizalladura\nviolenta", "Violent\nwind shear"), 200, **k)
    negrita(ax, 935, 566, t("Levantamiento\nde polvo", "Raised\ndust"), 220, **k)
    negrita(ax, 576, 818, t("Suelo llano", "Flat ground"), 300, **k)
    return guardar_svg(fig, destino("03-cap05-virga-microburst.svg"), decimales=1)


# --------------------------------------------------------------------------
# cap06 — Frentes
# --------------------------------------------------------------------------
def frente_frio_estructura():
    """Cuña de aire frío que levanta el cálido, y convección a ambos lados."""
    fig, ax = lienzo_pixeles((20, 24, 1473, 650))
    pegar_arte(ax, "03-cap06-frente-frio-estructura")
    grande = dict(fontsize=CUERPO + 1)
    negrita(ax, 432, 92, t("Avance del frente", "Direction of movement"), 400, ha="right", **grande)
    negrita(ax, 994, 88, t("Chubascos y Cb", "Showers and Cb"), 400, ha="left", **grande)
    negrita(ax, 260, 256, t("Aire frío\n(más denso)", "Cold air\n(denser)"), 330, **grande)
    rotulo(ax, 260, 328, t("Viento W-NW", "Wind W–NW"), 300, fontsize=CUERPO)
    negrita(ax, 1235, 300, t("Aire cálido\n(forzado a subir)", "Warm air\n(forced to rise)"), 400, **grande)
    rotulo(ax, 1235, 372, t("Viento S-SW", "Wind S–SW"), 300, fontsize=CUERPO)
    rotulo(ax, 40, 595, t("Zona postfrontal: aire frío sobre suelo\nmás cálido, térmicas y buena visibilidad",
                          "Post-frontal zone: cold air over warmer\nground, thermals and good visibility"),
           620, ha="left")
    negrita(ax, 805, 594, t("Frente frío", "Cold front"), 250, **grande)
    rotulo(ax, 1240, 580, t("Zona prefrontal", "Pre-frontal zone"), 300, fontsize=CUERPO)
    return guardar_svg(fig, destino("03-cap06-frente-frio-estructura.svg"), decimales=1)


def frente_calido_nubes():
    """Nubes que anuncian el frente cálido, de los cirros al nimboestrato."""
    fig, ax = lienzo_pixeles((20, 66, 1324, 726))
    pegar_arte(ax, "03-cap06-frente-calido-nubes")
    grande = dict(fontsize=CUERPO + 1)
    negrita(ax, 392, 117, t("Avance del frente", "Direction of movement"), 370, ha="right", **grande)
    # Símbolo del frente, en el rojo con que se dibuja en los mapas.
    linea(ax, [(340, 620), (610, 620)], ROJO_FRENTE, 3.4, 5, solid_capstyle="butt")
    for x in (363, 428, 493, 558):
        a = np.radians(np.linspace(-90, 90, 40))
        poligono(ax, np.c_[x + 27 * np.cos(a), 620 + 24 * np.sin(a)], ROJO_FRENTE, 5.1)
    rotulo(ax, 1104, 116, t("Cirros (Ci), unos 10.000 m:\nhoras o días antes",
                            "Cirrus (Ci), about 10,000 m:\nhours or days ahead"), 420)
    rotulo(ax, 800, 192, t("Cirroestratos (Cs),\nunos 6.000 m", "Cirrostratus (Cs),\nabout 6,000 m"), 300)
    rotulo(ax, 563, 264, t("Altoestratos (As),\nunos 3.000 m", "Altostratus (As),\nabout 3,000 m"), 280)
    rotulo(ax, 298, 332, t("Nimboestratos (Ns):\nlluvia continua", "Nimbostratus (Ns):\ncontinuous rain"), 300)
    negrita(ax, 168, 516, t("Aire cálido", "Warm air"), 240, **grande)
    negrita(ax, 1120, 492, t("Aire frío", "Cold air"), 240, **grande)
    rotulo(ax, 690, 588, t("Estratos y nieblas frontales", "Stratus and frontal fog"), 420, ha="left")
    negrita(ax, 475, 676, t("Frente cálido", "Warm front"), 280, **grande)
    rotulo(ax, 778, 680, t("Aire normalmente estable;\nsi es inestable, Cb embebidos",
                           "Air usually stable;\nif unstable, embedded Cb"), 520, ha="left")
    return guardar_svg(fig, destino("03-cap06-frente-calido-nubes.svg"), decimales=1)


def frente_ocluido():
    """Oclusión fría: el aire más frío alcanza al fresco y deja el cálido en altura."""
    fig, ax = lienzo_pixeles((20, 36, 1324, 740))
    pegar_arte(ax, "03-cap06-frente-ocluido")
    grande = dict(fontsize=CUERPO + 1)
    negrita(ax, 288, 132, t("Avance", "Movement"), 240, ha="right", **grande)
    negrita(ax, 986, 68, t("Cirroestratos (Cs)", "Cirrostratus (Cs)"), 340, fontsize=CUERPO)
    negrita(ax, 737, 170, t("Altoestratos (As)", "Altostratus (As)"), 330, fontsize=CUERPO)
    negrita(ax, 384, 256, t("Nimboestratos (Ns)", "Nimbostratus (Ns)"), 340, fontsize=CUERPO)
    negrita(ax, 878, 391, t("Aire cálido\nelevado", "Lifted\nwarm air"), 220, **grande)
    negrita(ax, 181, 491, t("Aire\nfrío", "Cold\nair"), 130, **grande)
    negrita(ax, 1127, 518, t("Aire fresco", "Cool air"), 260, **grande)
    rotulo(ax, 446, 676, t("Lluvia continua\ny techos bajos", "Continuous rain\nand low ceilings"), 290)
    negrita(ax, 756, 684, t("Frente ocluido\n(oclusión fría)", "Occluded front\n(cold occlusion)"), 320,
            fontsize=CUERPO)
    return guardar_svg(fig, destino("03-cap06-frente-ocluido.svg"), decimales=1)


# --------------------------------------------------------------------------
# cap09 — Peligros
# --------------------------------------------------------------------------
def ciclo_tormenta():
    """Las tres fases de una célula de tormenta. Fuente: NOAA JetStream, adaptada."""
    fig, ax = lienzo_pixeles((8, 26, 1336, 752))
    paneles = ((140, 498), (505, 863), (871, 1229))
    for a, b in paneles:
        bloque(ax, a, 36, b, 468, CIELO_CLARO)
        for k in range(4):
            linea(ax, [(a, 105 + 91 * k), (b, 105 + 91 * k)], "#A3B8C9", 1.0, .7, solid_capstyle="butt")
    pegar_arte(ax, "03-cap09-ciclo-tormenta")
    for a, b in paneles:
        bloque(ax, a, 468, b, 494, "#768F77", 3)
        linea(ax, [(a, 468), (b, 468)], ESTRUCTURA, 1.8, 4, solid_capstyle="butt")
    linea(ax, [(140, 36), (140, 494)], ESTRUCTURA, 1.8, 4)
    linea(ax, [(1229, 36), (1229, 494)], ESTRUCTURA, 1.8, 4)
    for k, (ft, km) in enumerate(((40000, "12,2"), (30000, "9,1"), (20000, "6,1"), (10000, "3,0"))):
        yy = 105 + 91 * k
        linea(ax, [(130, yy), (140, yy)], ESTRUCTURA, 1.6, 4)
        linea(ax, [(1229, yy), (1239, yy)], ESTRUCTURA, 1.6, 4)
        rotulo(ax, 126, yy, f"{miles(ft)} ft", 116, ha="right")
        rotulo(ax, 1243, yy, t(km, km.replace(",", ".")) + " km", 96, ha="left")
    rotulo(ax, 1243, 328, "0 °C", 80, ha="left", color=NARANJA_TEXTO, fontweight="bold")
    for (a, _), titulo, texto in zip(paneles, (
            t("1. Fase de cúmulo\n(desarrollo)", "1. Cumulus\n(developing) stage"),
            t("2. Fase de madurez", "2. Mature stage"), t("3. Fase de disipación", "3. Dissipating stage")), (
            t("Sólo ascendencias; sin\nprecipitación en el suelo", "Updraughts only; no\nprecipitation at the ground"),
            t("Ascendencias y\ndescendencias: lluvia,\ngranizo, frente de racha",
              "Updraughts and\ndowndraughts: rain,\nhail, gust front"),
            t("Dominan las descendencias;\nlluvia débil", "Downdraughts dominate;\nlight rain"))):
        negrita(ax, a + 4, 508, titulo, 350, ha="left", va="top", fontsize=CUERPO + 1)
        rotulo(ax, a + 4, 508 + 42 * (1 + titulo.count("\n")), texto, 362, ha="left", va="top")
    flecha(ax, [(140, 672), (1229, 672)], lw=2.0, punta=9)
    rotulo(ax, 684, 692, t("Unos 30 minutos", "About 30 minutes"), 300)
    for x, color, texto in ((400, NARANJA, t("Ascendencia", "Updraught")),
                            (730, ESTRUCTURA, t("Descendencia", "Downdraught"))):
        flecha(ax, [(x, 732), (x + 60, 732)], color, 2.4, 9)
        rotulo(ax, x + 72, 732, texto, 200, ha="left")
    return guardar_svg(fig, destino("03-cap09-ciclo-tormenta.svg"), decimales=1)


def flujo_crestas():
    """El viento sobre una cresta aislada (A), una meseta (B) y crestas sucesivas (C)."""
    # En el modelo los tres casos van apilados; aquí, A y B a la izquierda y C, mayor, a la derecha.
    escala = 784 / 560
    ancho = 756 + 14 + 756 * escala
    fig, ax = lienzo_pixeles((0, 0, ancho, 784))
    nombre = "03-cap09-flujo-crestas"
    pegar_arte(ax, nombre, (-2, -2, 760, 356))
    pegar_arte(ax, nombre, (-2, 356, 760, 788), (-2, 356))
    pegar_arte(ax, nombre, (-2, 788, 760, 1346), (770 - 2 * escala, 0), escala)
    bloque(ax, 757, 0, 769, 784, FONDO, 4)
    bloque(ax, 0, 353, 757, 361, FONDO, 4)
    for x, y, letra in ((58, 54, "A"), (58, 412, "B"), (830, 60, "C")):
        insignia(ax, x, y, letra, 36, CUERPO + 1)
    return guardar_svg(fig, destino("03-cap09-flujo-crestas.svg"), decimales=1)


def cizalladura():
    """El aire que cae se abre en el suelo: de cara a un lado y de cola al otro."""
    fig, ax = lienzo_pixeles((60, 30, 1330, 706))
    pegar_arte(ax, "03-cap09-cizalladura")
    negrita(ax, 672, 60, t("Microrráfaga descendente y cizalladura", "Microburst and wind shear"), 1100,
            fontsize=CUERPO + 4)
    for x, n, texto in ((102, 1, t("Corriente descendente", "Downdraught")), (535, 2, t("Impacto en el suelo", "Ground impact")),
                        (993, 3, t("Expansión horizontal", "Horizontal spread"))):
        insignia(ax, x, 116, str(n), 20, CUERPO)
        negrita(ax, x + 30, 116, texto, 330, ha="left", fontsize=CUERPO)
    flecha(ax, [(88, 668), (88, 698)], lw=2.0, punta=8)
    rotulo(ax, 104, 683, t("Flujo descendente / expansión", "Descending flow / outflow"), 390, ha="left")
    flecha(ax, [(520, 698), (520, 668)], NARANJA, 2.0, 8)
    rotulo(ax, 536, 683, t("Flujo ascendente interno", "Internal updraught"), 330, ha="left")
    a = np.radians(np.linspace(20, 300, 40))
    flecha(ax, np.c_[893 + 14 * np.cos(a), 683 + 14 * np.sin(a)], lw=1.8, punta=6)
    rotulo(ax, 918, 683, t("Circulación / rodillo en el borde", "Circulation / rotor at the edge"), 405, ha="left")
    return guardar_svg(fig, destino("03-cap09-cizalladura.svg"), decimales=1)


# --------------------------------------------------------------------------
# cap10 — Carta SIGWX
# --------------------------------------------------------------------------
def sigwx_anotado():
    """Mapa SWL oficial de AEMET íntegro con marcas A–F y clave de lectura debajo.

    Fuente:
      * AEMET, SIGWX 150/SFC LEVA (QGQE70LEMM), válido 12 UTC 11-12-2026
        (`03-meteorologia/prompts/aemet-swl-2026-12-11-12utc.png`).
        Nota impresa al pie: «© AEMET. Autorizado el uso de la información y
        su reproducción citando a AEMET como autora de la misma».
      * AIP España, GEN 3.5 §3.6.2 (especificación de los mapas SWL).

    La carta oficial no se recorta ni se redibuja: se coloca la copia ampliada
    con interpolación y enfoque suave (issue #156), conservando el original
    archivado y el espacio de coordenadas de las seis marcas A–F.
    """
    from PIL import Image

    carta = np.asarray(Image.open(RAIZ / "03-meteorologia" / "prompts" /
                                  "aemet-swl-2026-12-11-12utc-ampliada-3x.png").convert("RGB"))
    # Las marcas y la clave se diseñaron sobre los 1024 × 724 píxeles originales.
    # No usar las dimensiones de la copia ampliada como coordenadas del lienzo.
    alto, ancho = 724, 1024
    if carta.shape[:2] != (alto * 3, ancho * 3):
        raise ValueError("La copia ampliada de la carta SIGWX debe medir 3072 × 2172 px.")
    fig, ax = lienzo_pixeles((-8, -8, ancho + 8, alto + 452))
    ax.imshow(carta, extent=(0, ancho, alto, 0), interpolation="none", zorder=1)
    ax.set_xlim(-8, ancho + 8)
    ax.set_ylim(alto + 452, -8)
    linea(ax, [(0, 0), (ancho, 0), (ancho, alto), (0, alto), (0, 0)], ESTRUCTURA, 1.4, 2)
    for letra, x, y in (("A", 764, 92), ("B", 464, 152), ("C", 328, 232), ("D", 548, 540), ("E", 308, 184),
                        ("F", 955, 272)):
        disco(ax, x, y, 13.5, ESTRUCTURA, "#FFFFFF", 1.4)
        rotulo(ax, x, y + .5, letra, fontweight="bold", color="#FFFFFF")
    for k, (letra, titulo, detalle) in enumerate((
            ("A", t("Carta de niveles bajos (SWL), superficie (SFC) a FL150:",
                    "Low-level chart (SWL), surface (SFC) to FL150:"),
             t("frentes e isocero válidos a la hora HH; nubosidad y fenómenos de HH−3 a HH+3.",
               "fronts and 0 °C valid at HH; clouds and weather phenomena from HH−3 to HH+3.")),
            ("B", t("Festón azul: zona de nubosidad (no es un frente):",
                    "Blue scalloped line: cloud area (not a front):"),
             t("hectopiés AMSL: 030–080 = cimas de 3.000 a 8.000 ft; 005–040 = bases de 500 a 4.000 ft.",
               "hundreds of ft AMSL: 030–080 = tops 3,000–8,000 ft; 005–040 = bases 500–4,000 ft.")),
            ("C", t("Visibilidad reducida y niebla (LCA = local; 09/12 = horas UTC):",
                    "Reduced visibility and fog (LCA = local; 09/12 = UTC window):"),
             t("V1 < 1.000 m; V5 = 1.000 a < 5.000 m; «=» neblina, «≡» niebla; FZFG niebla engelante.",
               "V1 < 1,000 m; V5 = 1,000 to < 5,000 m; “=” mist, “≡” fog; FZFG freezing fog.")),
            ("D", t("Isoterma de 0 °C (en centenas de pies AMSL):", "0 °C isotherm (in hundreds of feet AMSL):"),
             t("0°: 100 equivale a 10.000 ft (referencia clave para el riesgo de engelamiento).",
               "0°: 100 means 10,000 ft (key reference for assessing icing risk).")),
            ("E", t("Montañas oscurecidas (doble pico azul «^^»):", "Mountains obscured (blue double peak “^^”):"),
             t("cumbres ocultas por nubes bajas o niebla (MON = en zonas de montaña).",
               "summits hidden by low cloud or fog (MON = over mountains).")),
            ("F", t("Zonas naranjas 1–4 y panel COMENTARIOS:", "Orange zones 1–4 and COMENTARIOS panel:"),
             t("turbulencia MOD/SEV (capa en hectopiés), onda de montaña (óvalo) y viento > 30 kt (35).",
               "MOD/SEV turbulence (layer in hundreds of ft), mountain wave (oval) and wind > 30 kt (35).")))):
        y = alto + 44 + 74 * k
        disco(ax, 22, y, 15, ESTRUCTURA)
        rotulo(ax, 22, y + .5, letra, fontweight="bold", color="#FFFFFF")
        negrita(ax, 50, y - 14, titulo, 960, ha="left")
        # El signo de niebla «≡» no está en la letra de las figuras: sale de DejaVu Sans.
        rotulo(ax, 50, y + 16, detalle, 968, ha="left", fontfamily=["Roboto Condensed", "DejaVu Sans"])
    return guardar_svg(fig, destino("03-cap10-sigwx.svg"))


# --------------------------------------------------------------------------
FIGURAS = {
    "03-cap01-atmosfera-isa": atmosfera_isa,
    "03-cap02-gradiente-isobaras": gradiente_isobaras,
    "03-cap02-ciclo-anabatico-catabatico": ciclo_anabatico_catabatico,
    "03-cap02-vuelo-ladera": vuelo_ladera,
    "03-cap02-fohn-stau": fohn_stau,
    "03-cap02-brisa-marina": brisa_marina,
    "03-cap02-calles-nubes": calles_nubes,
    "03-cap02-convergencia-topografica": convergencia_topografica,
    "03-cap03-estabilidad": estabilidad,
    "03-cap03-base-cumulos-dalr-nca": base_cumulos_dalr_nca,
    "03-cap03-modelo-burbuja": modelo_burbuja,
    "03-cap03-modelo-columna": modelo_columna,
    "03-cap03-ciclo-vida-termica": ciclo_vida_termica,
    "03-cap04-familias-nubes-perfil": familias_nubes_perfil,
    "03-cap04-onda-montana": onda_montana,
    "03-cap05-virga-microburst": virga_microburst,
    "03-cap06-frente-frio-estructura": frente_frio_estructura,
    "03-cap06-frente-calido-nubes": frente_calido_nubes,
    "03-cap06-frente-ocluido": frente_ocluido,
    "03-cap09-ciclo-tormenta": ciclo_tormenta,
    "03-cap09-flujo-crestas": flujo_crestas,
    "03-cap09-cizalladura": cizalladura,
    "03-cap10-sigwx": sigwx_anotado,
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
