#!/usr/bin/env python3
"""Figuras técnicas del libro 05 — Principios de Vuelo.

Siguen el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`. Hay dos clases:

* **Por código** (perfil alar, las dos polares, factor de carga y diagrama V-n):
  se dibujan enteras con sus datos.
* **Dibujos**: el fondo es el calco de un modelo ilustrado (`arte/05-cap*.svg`, ver
  `modelos_05.py`) y aquí se añade lo que tiene que ser exacto: rótulos, fuerzas,
  curvas, cotas y relojes. Las coordenadas son píxeles del modelo, con el origen
  arriba a la izquierda.

⚠️ **De dónde sale cada cifra.**
* Factores de carga del V-n: CS 22.337 (mínimos de certificación, categoría U):
  n1 = +5,3, n2 = +4,0, n3 = −1,5, n4 = −2,65. Forma de la envolvente:
  CS 22.333(b), Figura 1. Ráfagas: CS 22.333(c), 15 m/s en V_B y 7,5 m/s en V_D.
* V_A = V_S1 · √n1 (CS 22.335(a)); V_B ≥ V_A (CS 22.335(c)); V_RA ≤ V_B
  (CS 22.1517); V_NE ≤ 0,9 · V_DF y V_DF ≤ V_D (CS 22.1505).
* Las velocidades del V-n son **de un planeador de ejemplo**: V_S1 = 70 km/h,
  la misma que usan el cap05 y el cap06 para la pérdida a 1 g. De ella sale
  V_A ≈ 161 km/h; V_B = V_RA = 180, V_D = 270 y V_NE = 240 se eligen dentro de
  lo que permite CS-22. La pendiente de las líneas de ráfaga depende de la
  carga alar y de la pendiente de sustentación de cada modelo: aquí es
  esquemática y se ha fijado para que caigan dentro de la envolvente de
  maniobra. El pie de la figura lo dice.
* La curva C_L–α es cualitativa: el eje vertical no lleva cifras. El ángulo de
  ataque crítico se sitúa en la horquilla de 15–18° que da el cap06.
* Las polares son de dos planeadores de ejemplo. Las tangentes **se calculan**: el
  punto que marcan es el de contacto de verdad (ver `polar` y `polar_viento`).

El libro 08 usa el mismo V-n (`08-cap02-diagrama-vn.svg`), que sale de esta función. Si
cambia un dato aquí, hay que regenerar también esa figura con `08_conocimiento_aeronave.py`.

Los rótulos van en los dos idiomas con `t(español, inglés)`; uno que no cabe en su
sitio detiene el script.

Uso:
    python3 tools/figuras/05_principios_vuelo.py [--lang en] [--salida DIR] [nombre ...]

Con `--salida` escribe en `DIR/es` o `DIR/en` en lugar de en `imagenes/`, para
revisar antes de publicar.
"""

import sys
from math import atan2, cos, degrees, radians, sin, sqrt
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
import numpy as np

from esquemas import BLANCO, disco, lienzo_pixeles, linea, pegar_arte, poligono
from esquemas import rotulo as rotulo_comun
from estilo import (
    ANCHO_PULGADAS, CREMA, MARINO, NARANJA, NARANJA_TEXTO, TEXTO, VERDE_AZULADO,
    guardar_svg, lienzo, usar_estilo,
)

FONDO = CREMA
ESTRUCTURA = MARINO
CUERPO, MENOR = 11, 9.5
AZUL = "#2767A8"
AIRE = "#437A9C"
AIRE_CLARO = "#D0E5EA"
NARANJA_CLARO = "#FCE9D9"
ROJO = "#B3261E"
GRIS = "#5C7F92"
REJILLA = "#D5DDE0"

RAIZ = Path(__file__).resolve().parent.parent.parent
DESTINOS = {
    "es": RAIZ / "05-principios-vuelo" / "imagenes",
    "en": RAIZ / "en" / "05-principles-of-flight" / "imagenes",
}
IDIOMA = "es"


def t(es, en):
    """El rótulo en el idioma que se está dibujando."""
    return en if IDIOMA == "en" else es


def num(valor, decimales=2):
    """Número con la coma decimal del español o el punto del inglés."""
    texto = f"{valor:.{decimales}f}"
    return texto if IDIOMA == "en" else texto.replace(".", ",")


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


def flecha_ancha(ax, a, b, ancho, color, z=6):
    """Flecha maciza de cuerpo recto, de `a` a `b`."""
    a, b = np.array(a, float), np.array(b, float)
    u = (b - a) / np.hypot(*(b - a))
    n = np.array([-u[1], u[0]]) * ancho / 2
    c = b - u * ancho * 1.05
    poligono(ax, [a + n, c + n, c + n * 1.9, b, c - n * 1.9, c - n, a - n], color, z)


def esfera(ax, cx, cy, r, aguja, relleno=MARINO, tinta=BLANCO, marcas=range(0, 360, 36), z=3):
    """Reloj sin cifras: a este tamaño no llegarían a 9 pt."""
    disco(ax, cx, cy, r, relleno, MARINO, 1.1, z)
    for g in marcas:
        s, c = sin(radians(g)), -cos(radians(g))
        linea(ax, [(cx + r * .74 * s, cy + r * .74 * c), (cx + r * .92 * s, cy + r * .92 * c)], tinta, .8, z + .1)
    s, c = sin(radians(aguja)), -cos(radians(aguja))
    linea(ax, [(cx - r * .2 * s, cy - r * .2 * c), (cx + r * .66 * s, cy + r * .66 * c)], tinta, 1.5, z + .2)
    disco(ax, cx, cy, r * .11, tinta, z=z + .3)


def ejes(ax, izquierda=.09, abajo=.11, derecha=.985, arriba=.985):
    """Ejes de gráfica sobre todo el ancho del lienzo."""
    ax.set_axis_on()
    ax.set_aspect("auto")
    ax.figure.subplots_adjust(left=izquierda, right=derecha, bottom=abajo, top=arriba)
    for lado in ("top", "right"):
        ax.spines[lado].set_visible(False)
    for lado in ("bottom", "left"):
        ax.spines[lado].set_linewidth(1.2)
    ax.tick_params(labelsize=MENOR, width=1.0)


def texto(ax, x, y, cadena, color=TEXTO, **kw):
    """Rótulo de gráfica, con fondo que lo separa de las líneas."""
    return ax.text(x, y, cadena, **{"color": color, "fontsize": MENOR, "ha": "center", "va": "center",
                                    "zorder": 8, "linespacing": 1.15, **kw})


def senala(ax, cadena, xy, xytext, color=TEXTO, **kw):
    """Rótulo de gráfica con línea guía."""
    return ax.annotate(cadena, xy=xy, xytext=xytext, zorder=8, **{
        "fontsize": MENOR, "color": color, "ha": "center", "va": "center", "linespacing": 1.15,
        "arrowprops": dict(arrowstyle="-", color=color, lw=.9, shrinkA=1, shrinkB=0), **kw})


# --------------------------------------------------------------------------
# cap01 — El perfil alar y la curva C_L–α
# --------------------------------------------------------------------------
def perfil_naca(m=0.04, p=0.4, espesor=0.15, n=200):
    """Perfil NACA de cuatro cifras (por defecto, 4415): extradós, intradós y
    línea media, con la cuerda de 0 a 1."""
    beta = np.linspace(0, np.pi, n)
    x = (1 - np.cos(beta)) / 2
    yt = 5 * espesor * (0.2969 * np.sqrt(x) - 0.1260 * x - 0.3516 * x**2
                        + 0.2843 * x**3 - 0.1036 * x**4)
    yc = np.where(x < p, m / p**2 * (2 * p * x - x**2),
                  m / (1 - p)**2 * ((1 - 2 * p) + 2 * p * x - x**2))
    dyc = np.where(x < p, 2 * m / p**2 * (p - x), 2 * m / (1 - p)**2 * (p - x))
    theta = np.arctan(dyc)
    xu, yu = x - yt * np.sin(theta), yc + yt * np.cos(theta)
    xl, yl = x + yt * np.sin(theta), yc - yt * np.cos(theta)
    return (xu, yu), (xl, yl), (x, yc)


def girar(x, y, grados):
    """Gira el perfil `grados` morro arriba alrededor del borde de ataque (0, 0):
    con el viento llegando por la izquierda, es girar en sentido horario."""
    a = np.radians(grados)
    x, y = np.asarray(x), np.asarray(y)
    return x * np.cos(a) + y * np.sin(a), -x * np.sin(a) + y * np.cos(a)


def perfil_alar():
    """Dos paneles: el perfil con sus partes y la curva C_L–α.

    El perfil se gira 10° morro arriba frente a un viento relativo horizontal,
    para que el ángulo de ataque se vea sin tener que inclinar el viento.
    """
    alfa = 10.0
    fig, (arriba, abajo) = plt.subplots(
        2, 1, figsize=(ANCHO_PULGADAS, ANCHO_PULGADAS * .98),
        gridspec_kw={"height_ratios": [.62, 1.0], "hspace": .06})
    fig.subplots_adjust(left=.07, right=.985, bottom=.085, top=.99)

    # --- Panel superior: anatomía -------------------------------------------
    ax = arriba
    ax.set_axis_off()
    ax.set_aspect("equal")
    (xu, yu), (xl, yl), (xc, yc) = perfil_naca()
    xu, yu = girar(xu, yu, alfa)
    xl, yl = girar(xl, yl, alfa)
    xc, yc = girar(xc, yc, alfa)
    ax.fill(np.r_[xu, xl[::-1]], np.r_[yu, yl[::-1]], color="#DDE7ED", lw=0)
    ax.plot(xu, yu, color=MARINO, lw=2.2, solid_capstyle="round")
    ax.plot(xl, yl, color=MARINO, lw=2.2, solid_capstyle="round")
    ax.plot(xc, yc, color=NARANJA, lw=1.6, ls=(0, (4, 2)))
    bs = girar([1.0], [0.0], alfa)
    ax.plot([0, bs[0][0]], [0, bs[1][0]], color=MARINO, lw=1.3, ls=(0, (1.5, 1.5)))

    for y in (.10, 0, -.10):
        ax.annotate("", xy=(-.10, y), xytext=(-.40, y),
                    arrowprops=dict(arrowstyle="-|>,head_length=.6,head_width=.28", color=AZUL, lw=1.8))
    texto(ax, -.42, .165, t("viento relativo", "relative airflow"), AZUL, ha="left", fontweight="bold")

    # Ángulo de ataque: entre la prolongación del viento (horizontal) y la cuerda.
    ax.plot([0, 1.08], [0, 0], color=AZUL, lw=1.1, ls=(0, (4, 3)))
    arco = np.linspace(0, -np.radians(alfa), 30)
    r = .80
    ax.plot(r * np.cos(arco), r * np.sin(arco), color=NARANJA, lw=2)
    texto(ax, r + .055, -.068, "α", NARANJA_TEXTO, fontsize=CUERPO + 4, fontweight="bold")
    texto(ax, 1.10, 0, t("dirección del\nviento relativo", "direction of the\nrelative airflow"), AZUL, ha="left")

    senala(ax, t("borde de ataque", "leading edge"), (0, 0), (-.13, -.25))
    senala(ax, t("borde de salida", "trailing edge"), (bs[0][0], bs[1][0]), (1.17, -.29))
    senala(ax, t("extradós", "upper surface"), (xu[80], yu[80]), (.64, .20))
    senala(ax, t("intradós", "lower surface"), (xl[112], yl[112]), (.36, -.31))
    senala(ax, t("cuerda", "chord"), (.62 * bs[0][0], .62 * bs[1][0]), (.76, -.31))
    senala(ax, t("línea media (curvatura)", "mean camber line"), (xc[56], yc[56]), (.13, .25), NARANJA_TEXTO)
    ax.set_xlim(-.45, 1.40)
    ax.set_ylim(-.35, .29)

    # --- Panel inferior: C_L frente a α -------------------------------------
    ax = abajo
    for lado in ("top", "right"):
        ax.spines[lado].set_visible(False)
    a = np.linspace(-6, 22, 400)

    def curva_cl(a0, pendiente, critico, cl_max, k=.05):
        """Recta que se redondea al acercarse a C_L máx. y cae tras el crítico."""
        lineal = pendiente * (a - a0)
        cl = -k * np.logaddexp(-lineal / k, -cl_max / k)
        tope = -k * np.logaddexp(-pendiente * (critico - a0) / k, -cl_max / k)
        caida = a > critico
        cl[caida] = tope - .09 * (a[caida] - critico) ** 1.3
        return cl

    critico = 16.0
    ax.axvspan(15, 18, color="#FBD9B5", lw=0, zorder=0)
    ax.axhline(0, color=MARINO, lw=.9)
    ax.plot([0, 0], [-.75, 1.15], color=MARINO, lw=.9)
    ax.plot(a, curva_cl(-3.0, .088, critico, 1.55), color=VERDE_AZULADO, lw=3)
    ax.plot(a, curva_cl(0.0, .088, critico - 1, 1.32), color=AZUL, lw=2, ls=(0, (4, 2)))
    senala(ax, t("$C_L$ máximo", "maximum $C_L$"), (critico, 1.545), (9.2, 1.72), VERDE_AZULADO)
    texto(ax, 16.5, .30, t("ángulo\nde ataque\ncrítico\n(≈ 15–18°):\npérdida", "critical\nangle of\nattack\n(≈ 15–18°):\nstall"),
          NARANJA_TEXTO, fontweight="bold")
    senala(ax, t("perfil con curvatura:\nsustenta ya con α = 0", "cambered aerofoil:\nlift already at α = 0"),
           (0, .264), (-5.7, 1.45), VERDE_AZULADO, ha="left")
    senala(ax, t("perfil simétrico:\nsólo sustenta con α > 0", "symmetrical aerofoil:\nlift only with α > 0"),
           (8, .704), (9.6, -.40), AZUL)
    ax.set_xlim(-6, 22)
    ax.set_ylim(-.75, 1.9)
    ax.set_xticks([-5, 0, 5, 10, 15, 20])
    ax.set_xticklabels([f"{v}°".replace("-", "−") for v in (-5, 0, 5, 10, 15, 20)], fontsize=MENOR)
    ax.set_yticks([])
    ax.set_xlabel(t("ángulo de ataque α", "angle of attack α"), fontsize=CUERPO)
    ax.set_ylabel(t("coeficiente de sustentación $C_L$", "lift coefficient $C_L$"), fontsize=CUERPO)
    return guardar_svg(fig, destino("05-cap01-perfil-alar.svg"))


# --------------------------------------------------------------------------
# cap01 — La capa límite
# --------------------------------------------------------------------------
def _perfil_velocidad(ax, x0, base, alto, ancho, forma, color):
    """Velocidad media frente a la distancia a la pared: nula en la superficie."""
    eta = np.linspace(0, 1, 60)
    linea(ax, list(zip(x0 + ancho * forma(eta), base - alto * eta)), color, 2.4, 5)
    for h in (.12, .28, .46, .64, .82, 1.0):
        flecha(ax, [(x0, base - alto * h), (x0 + ancho * forma(h), base - alto * h)], color, 1.4, 5.5)
    linea(ax, [(x0, base), (x0, base - alto * 1.06)], MARINO, 1.8, 6)
    linea(ax, [(x0 - 30, base), (x0 + ancho + 55, base)], MARINO, 2, 6)
    disco(ax, x0, base, 4, MARINO, z=7)


def capa_limite():
    """Capa laminar, transición y turbulenta; perfiles de velocidad y separación.

    Perfiles de velocidad esquemáticos: parábola en la laminar y ley de 1/7 en la
    turbulenta, más llena junto a la pared.
    """
    fig, ax = lienzo_pixeles((14, 88, 1192, 826))
    pegar_arte(ax, "05-cap01-capa-limite")
    for x, texto_ in ((335, t("Capa laminar", "Laminar layer")), (625, t("Transición", "Transition")),
                      (964, t("Capa turbulenta", "Turbulent layer"))):
        negrita(ax, x, 116, texto_, 270, fontsize=CUERPO)
    negrita(ax, 32, 176, t("Flujo libre", "Free stream"), 130, ha="left")
    negrita(ax, 34, 400, t("Borde de ataque", "Leading edge"), 190, ha="left")
    rotulo(ax, 34, 442, t("Los restos de insectos pueden adelantar la transición.",
                          "Insect remains can bring the transition forward."), 620, ha="left")
    rotulo(ax, 34, 476, t("El espesor de la capa está exagerado.", "The layer thickness is exaggerated."),
           620, ha="left")
    linea(ax, [(34, 512), (1170, 512)], GRIS, 1.2)
    linea(ax, [(591, 534), (591, 806)], GRIS, 1.2)
    negrita(ax, 34, 549, t("Velocidad media junto a la superficie", "Mean velocity next to the surface"),
            545, ha="left", fontsize=CUERPO)
    negrita(ax, 155, 594, t("Laminar", "Laminar"), 200)
    negrita(ax, 420, 594, t("Turbulenta", "Turbulent"), 200)
    _perfil_velocidad(ax, 80, 744, 118, 140, lambda h: 2 * h - h ** 2, AIRE)
    _perfil_velocidad(ax, 346, 744, 118, 140, lambda h: h ** (1 / 7), NARANJA)
    rotulo(ax, 34, 786, t("En la superficie, la velocidad relativa al ala es nula.",
                          "At the surface, velocity relative to the wing is zero."), 550, ha="left")
    negrita(ax, 622, 549, t("Separación del flujo en la pérdida", "Flow separation at the stall"),
            545, ha="left", fontsize=CUERPO)
    negrita(ax, 1172, 588, t("Flujo separado", "Separated flow"), 200, ha="right", bbox=dict(fc=FONDO, ec="none", pad=1))
    negrita(ax, 624, 730, t("Separación", "Separation"), 130, ha="left")
    rotulo(ax, 624, 796, t("Mayor ángulo de ataque", "Higher angle of attack"), 260, ha="left")
    return guardar_svg(fig, destino("05-cap01-capa-limite.svg"), decimales=1)


# --------------------------------------------------------------------------
# cap01 — Resistencia inducida
# --------------------------------------------------------------------------
def vortices_punta_ala():
    """Del rebufo en la punta a la resistencia inducida (FAA-H-8083-13B, fig. 3-6).

    En el intradós el aire va hacia las puntas y en el extradós, hacia el fuselaje.
    La sustentación total es perpendicular al viento relativo medio.
    """
    fig, ax = lienzo_pixeles((0, 0, 1152, 880))
    # El panel 1 baja un poco para quedar centrado en su cuadro.
    baja = 48
    pegar_arte(ax, "05-cap01-vortices-punta-ala", (0, 100, 578, 300), (0, 100 + baja))
    pegar_arte(ax, "05-cap01-vortices-punta-ala", (579, 0, 1152, 440))
    pegar_arte(ax, "05-cap01-vortices-punta-ala", (0, 443, 1152, 880))
    linea(ax, [(581, 10), (581, 870)], GRIS, 1.1)
    linea(ax, [(10, 442), (1142, 442)], GRIS, 1.1)
    for n, x, y, cadena in (
            (1, 30, 32, t("El aire de alta presión rodea la punta\ndel ala hacia la zona de baja presión.",
                          "High-pressure air flows round the wingtip\ntowards the low-pressure side.")),
            (2, 612, 32, t("Se desarrollan vórtices de punta de ala.", "Wingtip vortices develop.")),
            (3, 30, 474, t("El flujo descendente aumenta detrás del ala.", "Downwash increases behind the wing.")),
            (4, 612, 474, t("El viento relativo medio se inclina hacia abajo\ny la sustentación, hacia atrás. "
                            "Su componente\ntrasera es la resistencia inducida.",
                            "The mean relative airflow is inclined down,\nso the lift is tilted back. Its rearward\n"
                            "component is the induced drag."))):
        insignia(ax, x, y, str(n), 19, CUERPO + 1)
        rotulo(ax, x + 30, y - 13, cadena, 512, ha="left", va="top")

    # Panel 1 — el aire alrededor del ala, vista de frente.
    for s in (-1, 1):
        def m(x, y):
            return 295.5 + s * (x - 295.5), y + baja
        lobulo = [m(538, 190), *(m(538 - 244 * u, 190 - 34 * sin(np.pi * u) ** .6 + 8 * u) for u in np.linspace(0, .92, 30)),
                  m(314, 205)]
        poligono(ax, lobulo, AIRE_CLARO, .9)
        flecha(ax, [m(478, 183), m(352, 187)], AIRE, 2.6, 9)
        flecha(ax, [m(340, 223), m(466, 210)], NARANJA, 2.6, 9)
        # Un solo sentido: sale por debajo, rodea la punta y entra por encima.
        anillo = [m(536 + 26 * cos(radians(g)), 193 - 48 * sin(radians(g))) for g in range(-105, 116, 5)]
        corte = 24
        linea(ax, anillo[:corte], NARANJA, 3, 5, solid_capstyle="butt")
        flecha(ax, anillo[corte - 1:], AIRE, 3, 10)
        rotulo(ax, *m(420, 137), t("Baja presión", "Low pressure"), 180, color=AIRE, fontweight="bold")
        rotulo(ax, *m(415, 254), t("Alta presión", "High pressure"), 180, color=NARANJA_TEXTO, fontweight="bold")

    # Panel 2 — vista en planta.
    rotulo(ax, 872, 76, t("Viento relativo", "Relative airflow"), 260, color=MARINO)
    flecha(ax, [(872, 92), (872, 128)], MARINO, 2.2, 8)

    # Panel 3 — estela.
    texto(ax, 382, 731, t("Flujo descendente\n(downwash)", "Downwash"), MARINO, fontweight="bold")

    # Panel 4 — triángulo de fuerzas.
    eps = 16.0                                      # inclinación del viento medio, exagerada
    (xu, yu), (xl, yl), _ = perfil_naca(m=.03, espesor=.13)
    cx0, cy0, cuerda = 742, 716, 262
    def ala(x, y):
        x, y = girar(x, y, 14)
        return list(zip(cx0 + cuerda * x, cy0 - cuerda * y))
    poligono(ax, ala(np.r_[xu, xl[::-1]], np.r_[yu, yl[::-1]]), "#C9D7E0", 5, MARINO, 1.8)
    for p in (((612, 704), (700, 704), (735, 664), (830, 688), (1138, 792)),
              ((612, 690), (690, 690), (735, 640), (840, 664), (1138, 766)),
              ((612, 732), (720, 734), (760, 758), (880, 782), (1138, 836))):
        s = np.linspace(0, 1, 80)
        q = np.array(p, float)
        from math import comb
        b = sum(comb(4, i) * s[:, None] ** i * (1 - s[:, None]) ** (4 - i) * q[i] for i in range(5))
        linea(ax, b, AIRE, 2, 4)
    o = np.array((830.0, 716.0))
    alto = 142
    vertical = o + (0, -alto)
    total = o + (alto * np.tan(radians(eps)), -alto)
    flecha(ax, [o, vertical], AIRE, 2.6, 9, 7, halo=FONDO)
    flecha(ax, [o, total], MARINO, 2.6, 9, 7, halo=FONDO)
    flecha(ax, [vertical, total], NARANJA, 2.6, 8, 7.2)
    rotulo(ax, 814, 618, t("Sustentación\nvertical", "Vertical\nlift"), 150, ha="right", color=AIRE, fontweight="bold")
    rotulo(ax, 872, 634, t("Sustentación\ntotal", "Total\nlift"), 150, ha="left", color=MARINO, fontweight="bold")
    rotulo(ax, 882, 575, t("Resistencia inducida", "Induced drag"), 240, ha="left", color=NARANJA_TEXTO, fontweight="bold")
    rotulo(ax, 606, 800, t("Viento relativo\nde la trayectoria", "Flight path\nrelative airflow"), 190, ha="left")
    flecha(ax, [(606, 846), (744, 846)], MARINO, 2.4, 9)
    a = np.array((790.0, 792.0))
    u = np.array((cos(radians(eps)), sin(radians(eps))))
    flecha_ancha(ax, a, a + u * 256, 36, AIRE, 6)
    c = a + u * 118
    rotulo(ax, c[0], c[1], t("Viento relativo medio", "Mean relative airflow"), 230, color=BLANCO,
           rotation=-eps, fontweight="bold", rotation_mode="anchor")
    return guardar_svg(fig, destino("05-cap01-vortices-punta-ala.svg"), decimales=1)


# --------------------------------------------------------------------------
# cap01 — El efecto suelo
# --------------------------------------------------------------------------
def efecto_suelo():
    """El mismo planeador lejos y cerca del suelo. La escala es la envergadura b."""
    fig, ax = lienzo_pixeles((0, 0, 1344, 776))
    pegar_arte(ax, "05-cap01-efecto-suelo")
    # Tramo de línea de corriente que se borró con la flecha del rótulo.
    linea(ax, [(466, 292), (478, 289), (490, 286.4), (502, 283.8), (514, 281.4)], "#42697E", 1.35, 2)
    negrita(ax, 30, 26, t("Fuera del efecto suelo (h > b)", "Out of ground effect (h > b)"), 700,
            ha="left", fontsize=CUERPO + 2)
    negrita(ax, 30, 418, t("En efecto suelo (h < b)", "In ground effect (h < b)"), 500, ha="left", fontsize=CUERPO + 2)
    rotulo(ax, 30, 454, t("Más intenso si h < b/2", "Stronger if h < b/2"), 400, ha="left")
    linea(ax, [(0, 390), (1344, 390)], GRIS, 1.1)
    rotulo(ax, 190, 88, t("Torbellinos de punta\nde ala grandes", "Large wingtip\nvortices"), 300, color=NARANJA_TEXTO, fontweight="bold")
    rotulo(ax, 186, 510, t("Torbellinos débiles\ny aplastados", "Weak, flattened\nvortices"), 300, color=NARANJA_TEXTO, fontweight="bold")
    rotulo(ax, 690, 330, t("Flujo descendente marcado", "Strong downwash"), 420, color=AIRE, fontweight="bold")
    rotulo(ax, 570, 484, t("Flujo descendente\nreducido", "Reduced\ndownwash"), 260, color=AIRE, fontweight="bold")
    flecha(ax, [(600, 518), (622, 556)], AIRE, 1.4, 6)
    flecha(ax, [(520, 326), (462, 300)], AIRE, 1.4, 6)
    for y, cadena in ((225, t("Resistencia\ninducida alta", "High induced\ndrag")),
                      (602, t("Resistencia\ninducida baja", "Low induced\ndrag"))):
        negrita(ax, 1232, y, cadena, 200)
    flecha_ancha(ax, (762, 540), (762, 452), 26, VERDE_AZULADO)
    rotulo(ax, 800, 494, t("Mejora la eficiencia\naerodinámica (L/D)", "Better aerodynamic\nefficiency (L/D)"), 330,
           ha="left", color=VERDE_AZULADO, fontweight="bold")
    rotulo(ax, 1328, 352, t("Suelo lejano", "Ground far away"), 240, ha="right")
    rotulo(ax, 1328, 686, t("Suelo próximo", "Ground close"), 240, ha="right")
    rotulo(ax, 672, 748, t("h: altura sobre el suelo; b: envergadura", "h: height above the ground; b: wingspan"), 800)
    return guardar_svg(fig, destino("05-cap01-efecto-suelo.svg"), decimales=1)


# --------------------------------------------------------------------------
# cap02 — Las polares
# --------------------------------------------------------------------------
def _marco_polar(ax, xs, ys, dec):
    """Velocidad arriba y descenso hacia abajo, como en los manuales de vuelo."""
    ejes(ax, .095, .03, .985, .86)
    ax.set_xlim(xs[0], xs[-1])
    ax.set_ylim(ys[-1], ys[0])
    ax.xaxis.tick_top()
    ax.xaxis.set_label_position("top")
    ax.set_xticks(xs)
    ax.set_yticks(ys)
    ax.set_yticklabels([num(y, dec) if y else "0" for y in ys])
    ax.grid(True, color=REJILLA, lw=.8)
    ax.set_axisbelow(True)
    for lado in ax.spines.values():
        lado.set_visible(True)
        lado.set_linewidth(1.2)
    ax.set_ylabel(t("tasa de descenso (m/s)", "rate of sink (m/s)"), fontsize=CUERPO)


def _con_perdida(v, w, desde, hasta, caida):
    """Hunde el extremo lento de la polar: cerca de la pérdida el descenso se dispara."""
    return w + caida * (np.clip(hasta - v, 0, None) / (hasta - desde)) ** 2.5


def curva_polar():
    """Polar de ejemplo: pérdida a 70 km/h, mínimo descenso de 0,8 m/s a 84.

    ⚠️ El ejercicio 2.1 lee en ella 95 km/h y 0,84 m/s: la curva pasa por ese punto
    y su pendiente ahí es la de la recta desde el origen, así que la tangente toca
    justo donde debe. Hasta 95, w = 0,8 + a |v − 84|^p; desde 95, una parábola con la
    misma pendiente que llega a 3,4 m/s a 185 km/h.
    """
    vs, vz, wz, vm, wm = 70.0, 84.0, .8, 95.0, .84
    m = wm / vm
    p = m * (vm - vz) / (wm - wz)
    a = (wm - wz) / (vm - vz) ** p
    c = (3.4 - wm - m * (185 - vm)) / (185 - vm) ** 2
    v = np.linspace(vs, 185, 600)
    w = np.where(v < vm, wz + a * np.abs(v - vz) ** p, wm + m * (v - vm) + c * (v - vm) ** 2)
    w = _con_perdida(v, w, vs, 77, .14)
    fig, ax = lienzo(.62)
    _marco_polar(ax, range(0, 201, 20), [i * .4 for i in range(10)], 1)
    ax.set_xlabel(t("velocidad (km/h)", "airspeed (km/h)"), fontsize=CUERPO, labelpad=6)
    puntos = ((vs, w[0], NARANJA), (vz, wz, NARANJA), (vm, wm, VERDE_AZULADO))
    for x, y, color in puntos:
        ax.plot([x, x], [0, y], color=AIRE, lw=1.1, ls=(0, (4, 3)), zorder=2)
    ax.plot([0, vz], [wz, wz], color=AIRE, lw=1.1, ls=(0, (4, 3)), zorder=2)
    ax.plot([0, 150], [0, 150 * wm / vm], color=VERDE_AZULADO, lw=2.2, zorder=4)
    ax.plot(v, w, color=MARINO, lw=3, zorder=5)
    for n, ((x, y, color), dx, dy) in enumerate(zip(puntos, (-5, -1, 5), (.17, .2, .19)), 1):
        ax.plot(x, y, "o", ms=6, color=color, mec=FONDO, mew=1, zorder=6)
        ax.plot(x + dx, y + dy, "o", ms=14, color=color, zorder=6)
        texto(ax, x + dx, y + dy + .005, str(n), BLANCO, fontweight="bold", zorder=9)
    fondo = dict(fc=FONDO, ec="none", pad=1.5)
    texto(ax, 3, .69, t("mínimo descenso: 0,8 m/s", "minimum sink: 0.8 m/s"), ha="left", bbox=fondo)
    # Ángulo de planeo, entre la horizontal y la tangente.
    r = 38
    ax.annotate("", xy=(r - .6, (r - .6) * wm / vm), xytext=(r, 0), zorder=6,
                arrowprops=dict(arrowstyle="<|-|>,head_length=.4,head_width=.18", color=VERDE_AZULADO, lw=1.3,
                                shrinkA=0, shrinkB=0, connectionstyle="arc3,rad=-.14"))
    texto(ax, r + 3, .185, t("ángulo\nde planeo", "glide\nangle"), VERDE_AZULADO, ha="left", fontweight="bold")
    for n, (y, color, cadena) in enumerate((
            (1.72, NARANJA, t("Velocidad de pérdida", "Stall speed")),
            (2.12, NARANJA, t("Velocidad de mínimo descenso", "Minimum sink speed")),
            (2.52, VERDE_AZULADO, t("Velocidad de máximo planeo", "Best glide speed"))), 1):
        ax.plot(8, y, "o", ms=14, color=color, zorder=6)
        texto(ax, 8, y + .005, str(n), BLANCO, fontweight="bold", zorder=9)
        texto(ax, 14, y, cadena, ha="left", bbox=fondo)
    return guardar_svg(fig, destino("05-cap02-curva-polar.svg"))


def polar_viento_de_cara():
    """La tangente parte de la velocidad del viento de cara, no del origen.

    Polar de ejemplo w = A v³ + B/v (resistencia parásita e inducida), con mínimo
    descenso de 0,9 m/s a 75 km/h. Los puntos de contacto se resuelven, no se tantean.
    """
    vz, wz, viento = 75.0, .9, 40.0
    A = wz / (4 * vz ** 3)
    B = 3 * A * vz ** 4

    def polar(v):
        return A * v ** 3 + B / v

    def tangente(origen):
        v = np.linspace(vz, 200, 200001)
        return v[np.argmin(polar(v) / (v - origen))]
    calma, cara = tangente(0), tangente(viento)
    v = np.linspace(50, 215, 500)
    w = _con_perdida(v, polar(v), 50, 63, 1.3)
    fig, ax = lienzo(.52)
    _marco_polar(ax, range(0, 221, 20), [i * .5 for i in range(11)], 1)
    ax.set_xlabel(t("velocidad indicada (km/h)", "indicated airspeed (km/h)"), fontsize=CUERPO, labelpad=6)
    ax.axvspan(0, viento, color="#FBD9B5", lw=0, zorder=0)
    ax.annotate("", xy=(viento, .32), xytext=(0, .32), zorder=6,
                arrowprops=dict(arrowstyle="<|-|>,head_length=.5,head_width=.22", color=NARANJA_TEXTO, lw=1.6,
                                shrinkA=0, shrinkB=0))
    texto(ax, viento / 2, .74, t("viento de cara:\n40 km/h", "headwind:\n40 km/h"), NARANJA_TEXTO, fontweight="bold")
    ax.plot([0, 215], [0, 215 * polar(calma) / calma], color=GRIS, lw=1.5, ls=(0, (5, 3)), zorder=3)
    m = polar(cara) / (cara - viento)
    ax.plot([viento, 215], [0, m * (215 - viento)], color=VERDE_AZULADO, lw=2.4, zorder=4)
    ok = w <= 5
    ax.plot(v[ok], w[ok], color=MARINO, lw=3, zorder=5)
    for x, color in ((calma, GRIS), (cara, VERDE_AZULADO)):
        ax.plot(x, polar(x), "o", ms=8, color=color, mec=FONDO, mew=1.2, zorder=6)
    fondo = dict(fc=FONDO, ec="none", pad=1.5)
    senala(ax, t("mejor planeo\nen calma", "best glide\nin still air"), (calma, polar(calma) + .1), (88, 2.35), GRIS,
           bbox=fondo, fontweight="bold")
    senala(ax, t("mejor planeo\ncon viento de cara", "best glide\ninto the headwind"), (cara, polar(cara) + .1),
           (118, 3.2), VERDE_AZULADO, bbox=fondo, fontweight="bold")
    return guardar_svg(fig, destino("05-cap02-curva-polar-viento-de-cara.svg"))


# --------------------------------------------------------------------------
# cap02 — El factor de carga en viraje
# --------------------------------------------------------------------------
def factor_de_carga():
    """n = 1/cos φ en viraje coordinado y estabilizado, con el aumento de V_S (√n)."""
    phi = np.linspace(0, np.degrees(np.arccos(1 / 7.3)), 500)
    fig, ax = lienzo(.64)
    ejes(ax, .085, .12)
    ax.plot(phi, 1 / np.cos(np.radians(phi)), color=MARINO, lw=3.2, zorder=4)
    ax.axvline(90, color=NARANJA, lw=1.6, ls=(0, (4, 3)))
    texto(ax, 89, 1.3, t("asíntota\nen 90°", "asymptote\nat 90°"), NARANJA_TEXTO, ha="right")
    for grados in (30, 45, 60, 75):
        valor = 1 / np.cos(np.radians(grados))
        aumento = (np.sqrt(valor) - 1) * 100
        ax.plot([grados, grados], [0, valor], color=AIRE, lw=1.1, ls=(0, (1.5, 1.5)))
        ax.plot(grados, valor, "o", ms=9, color=NARANJA, mec=FONDO, mew=1.2, zorder=5)
        texto(ax, grados - 1.8, valor + .16,
              f"{grados}°: {num(valor)} g\n" + t(f"$\\mathbf{{V_S}}$ +{aumento:.0f} %", f"$\\mathbf{{V_S}}$ +{aumento:.0f}%"),
              MARINO, ha="right", va="bottom", fontweight="bold")
    texto(ax, 2.5, 6.6, "$n = 1\\,/\\,\\cos\\,φ$", MARINO, fontsize=CUERPO + 4, ha="left")
    texto(ax, 2.5, 5.9, t("viraje coordinado y estabilizado", "steady coordinated turn"), ha="left")
    ax.set_xlim(0, 92)
    ax.set_ylim(0, 7.4)
    ax.set_xticks([0, 15, 30, 45, 60, 75, 90])
    ax.set_xticklabels([f"{v}°" for v in (0, 15, 30, 45, 60, 75, 90)])
    ax.set_yticks(range(0, 8))
    ax.set_xlabel(t("ángulo de alabeo φ", "bank angle φ"), fontsize=CUERPO)
    ax.set_ylabel(t("factor de carga n (g)", "load factor n (g)"), fontsize=CUERPO)
    return guardar_svg(fig, destino("05-cap02-factor-de-carga-alabeo.svg"))


# --------------------------------------------------------------------------
# cap03 — Estabilidad
# --------------------------------------------------------------------------
def estabilidad_dinamica():
    """Misma perturbación inicial y mismo periodo; sólo cambia la amplitud."""
    fig, ax = lienzo_pixeles((24, 6, 1160, 770))
    s = np.linspace(0, 1, 500)
    x0, x1 = 420, 1140
    for n, (titulo, nota, color, amplitud) in enumerate((
            (t("Neutra", "Neutral"), t("la oscilación se mantiene", "the oscillation stays the same"), AZUL,
             lambda u: 58 + 0 * u),
            (t("Positiva", "Positive"), t("la oscilación se apaga", "the oscillation dies away"), VERDE_AZULADO,
             lambda u: 88 * np.exp(-3.6 * u)),
            (t("Negativa", "Negative"), t("la oscilación crece", "the oscillation grows"), NARANJA,
             lambda u: 12 * np.exp(2.0 * u)))):
        y = 146 + n * 250
        caja(ax, 40, y - 128, 300, y - 82, color, "none", 0, 4, 8)
        rotulo(ax, 170, y - 104, titulo, 240, color=BLANCO, fontweight="bold", fontsize=CUERPO + 2)
        rotulo(ax, 316, y - 104, nota, 330, ha="left")
        pegar_arte(ax, "05-cap03-planeador-perfil", (30, 100, 391, 200), (30, y - 65), 1.0, 5)
        flecha(ax, [(396, y), (1150, y)], MARINO, 1.4, 7)
        linea(ax, [(x0, y - 90), (x0, y + 90)], GRIS, 1.0, 3)
        linea(ax, list(zip(x0 + (x1 - x0 - 30) * s, y - amplitud(s) * np.sin(2 * np.pi * 4 * s))), color, 3.2, 6)
        rotulo(ax, x0 - 8, y - 76, t("actitud", "attitude"), 110, ha="right", color=GRIS)
        rotulo(ax, 1150, y - 22, t("tiempo", "time"), 100, ha="right", color=GRIS)
        if n:
            linea(ax, [(34, y - 143), (1150, y - 143)], "#C9D3D8", 1.1, 2)
    return guardar_svg(fig, destino("05-cap03-estabilidad-dinamica.svg"), decimales=1)


def efecto_diedro():
    """El diedro, acotado con un arco entre la horizontal y el eje del ala."""
    fig, ax = lienzo_pixeles((20, 226, 1328, 480))
    pegar_arte(ax, "05-cap03-efecto-diedro", z=3)
    for s in (-1, 1):
        def m(x, y):
            return 674 + s * (x - 674), y
        linea(ax, [m(722, 377), m(1320, 377)], MARINO, 1.8, 2, ls=(0, (5, 3)))
        # La línea inferior del ala va de la raíz (718, 373) a la punta (1300, 303).
        g = atan2(70, 582)
        r = 500
        arco = [m(718 + r * cos(a), 377 - r * sin(a)) for a in np.linspace(.012, g - .012, 20)]
        linea(ax, arco[1:-1], NARANJA, 2, 6)
        flecha(ax, arco[8:], NARANJA, 2, 6)
        flecha(ax, arco[11::-1], NARANJA, 2, 6)
        rotulo(ax, *m(1212, 412), t("Ángulo diedro", "Dihedral angle"), 330, color=NARANJA_TEXTO, fontweight="bold",
               fontsize=CUERPO + 1)
    rotulo(ax, 850, 402, t("Horizontal", "Horizontal"), 200)
    return guardar_svg(fig, destino("05-cap03-efecto-diedro.svg"), decimales=1)


def efecto_veleta():
    """Tras la guiñada, la fuerza sobre la deriva, por su brazo al CG, realinea el morro."""
    fig, ax = lienzo_pixeles((14, 8, 1426, 692))
    pegar_arte(ax, "05-cap03-efecto-veleta")
    linea(ax, [(719, 20), (719, 680)], GRIS, 1.2)
    for n, x, cadena in ((1, 58, t("Tras la guiñada", "After the yaw")),
                         (2, 777, t("El morro se realinea", "The nose realigns"))):
        insignia(ax, x, 50, str(n), 25, CUERPO + 2)
        negrita(ax, x + 42, 51, cadena, 500, ha="left", fontsize=CUERPO + 2)
    for x in (420, 1148):
        rotulo(ax, x, 151, t("viento relativo", "relative airflow"), 260, ha="left", color=MARINO, fontweight="bold")
    negrita(ax, 246, 353, "CG", 60, ha="right")
    negrita(ax, 1154, 341, "CG", 60, ha="left")
    rotulo(ax, 492, 432, t("brazo", "arm"), 120, ha="left", color=AIRE, fontweight="bold", fontsize=CUERPO)
    rotulo(ax, 30, 616, t("fuerza sobre\nla deriva", "force on\nthe fin"), 260, ha="left", color=NARANJA_TEXTO, fontweight="bold")
    rotulo(ax, 936, 262, t("momento\nrestaurador", "restoring\nmoment"), 190, ha="right", color=NARANJA_TEXTO, fontweight="bold")
    return guardar_svg(fig, destino("05-cap03-efecto-veleta.svg"), decimales=1)


# --------------------------------------------------------------------------
# cap04 — Guiñada adversa y coordinación
# --------------------------------------------------------------------------
def guinada_adversa():
    """Alabeo a la derecha: baja el alerón izquierdo, frena esa ala y el morro va a la izquierda."""
    fig, ax = lienzo_pixeles((0, 6, 1088, 890))
    pegar_arte(ax, "05-cap04-guinada-adversa")
    linea(ax, [(415, 60), (415, 428)], MARINO, 1.7, 3)
    rotulo(ax, 415, 34, t("Eje vertical", "Vertical axis"), 260, color=MARINO, fontsize=CUERPO)
    # Vista desde arriba, el morro (a la izquierda del dibujo) gira hacia abajo.
    arco = [(415 + 78 * cos(radians(g)), 300 - 34 * sin(radians(g))) for g in range(40, 262, 6)]
    flecha(ax, arco, NARANJA, 3.6, 12, halo=FONDO)
    rotulo(ax, 322, 300, t("Guiñada\nadversa", "Adverse\nyaw"), 190, ha="right", color=NARANJA_TEXTO, fontweight="bold",
           fontsize=CUERPO + 2)
    linea(ax, [(20, 385), (232, 426)], MARINO, 1.7, .9)
    # Alabeo a la derecha: el ala cercana sube y la lejana baja.
    flecha(ax, [(88 + 30 * cos(radians(g)), 400 - 42 * sin(radians(g))) for g in range(222, 48, -6)], NARANJA, 3, 9,
           halo=FONDO)
    rotulo(ax, 20, 330, t("Alabeo", "Roll"), 120, ha="left", color=NARANJA_TEXTO, fontweight="bold")
    rotulo(ax, 712, 74, t("El alerón derecho sube:\nla resistencia baja", "The right aileron goes up:\ndrag decreases"),
           370, ha="left", fontsize=CUERPO)
    rotulo(ax, 232, 846, t("El alerón izquierdo baja:\nla resistencia aumenta", "The left aileron goes down:\ndrag increases"),
           460, ha="left", fontsize=CUERPO)
    rotulo(ax, 950, 578, t("Eje longitudinal", "Longitudinal axis"), 260, color=MARINO, fontsize=CUERPO, rotation=-9.8)
    return guardar_svg(fig, destino("05-cap04-guinada-adversa.svg"), decimales=1)


def hilo_lana():
    """Giro a la izquierda. El hilo y la bola se van a lados contrarios.

    Los relojes van sin cifras y la bola se dibuja aquí para que diga lo mismo que
    el hilo: hacia dentro del giro en el resbale y hacia fuera en el derrape.
    """
    fig, ax = lienzo_pixeles((0, 60, 1729, 566))
    pegar_arte(ax, "05-cap04-hilo-lana-estados")
    for dx, titulo, bola, color in ((0, t("Resbale", "Slip"), -1, NARANJA_TEXTO),
                                    (545, t("Coordinado", "Coordinated"), 0, VERDE_AZULADO),
                                    (1103, t("Derrape", "Skid"), 1, NARANJA_TEXTO)):
        x = 318 + dx
        rotulo(ax, {0: 150, 545: 1010, 1103: 1600}[dx], 96, titulo, 260, color=color, fontweight="bold", fontsize=CUERPO + 1)
        for k, (cx, cy, aguja) in enumerate(((x - 88, 352, -100), (x, 352, -80), (x + 88, 352, 40),
                                             (x - 128, 446, 150), (x + 128, 446, -30))):
            esfera(ax, cx, cy, 36, aguja, "#EAF1F4", MARINO)
        # Inclinómetro: tubo curvo con la bola.
        def tubo(a, r):
            return x + r * sin(radians(a)), 446 - 150 + r * cos(radians(a))
        borde = [tubo(a, 172) for a in range(-28, 29, 4)] + [tubo(a, 128) for a in range(28, -29, -4)]
        poligono(ax, borde, "#EAF1F4", 3, MARINO, 1.2)
        for a in (-7, 7):
            linea(ax, [tubo(a, 128), tubo(a, 172)], MARINO, 1, 3.2)
        disco(ax, *tubo(19 * bola, 150), 17, VERDE_AZULADO if not bola else NARANJA, MARINO, 1, 3.4)
    return guardar_svg(fig, destino("05-cap04-hilo-lana-estados.svg"), decimales=1)


def coordinacion_viraje():
    """Viraje a la izquierda: derrapando, coordinado y resbalando."""
    fig, ax = lienzo_pixeles((14, 4, 1290, 762))
    pegar_arte(ax, "05-cap04-coordinacion-viraje")
    for dx, titulo, color in ((0, t("Viraje derrapando", "Skidding turn"), NARANJA_TEXTO),
                              (434, t("Viraje coordinado", "Coordinated turn"), VERDE_AZULADO),
                              (868, t("Viraje resbalando", "Slipping turn"), NARANJA_TEXTO)):
        x = 217 + dx
        rotulo(ax, x, 28, titulo, 400, color=color, fontweight="bold", fontsize=CUERPO + 1)
        rotulo(ax, x + 149, 463, t("Horizonte", "Horizon"), 130, rotation=-13)
        if dx != 434:
            caja(ax, x - 186, 678, x + 186, 752, NARANJA_CLARO, NARANJA, 1.4, 4, 8)
            rotulo(ax, x, 715, t("Corrección: pisa el pedal\ndel lado de la bola",
                                 "Correction: apply rudder\non the side of the ball"), 356)
    return guardar_svg(fig, destino("05-cap04-coordinacion-viraje.svg"), decimales=1)


# --------------------------------------------------------------------------
# cap05 — El diagrama V-n de CS-22, categoría U
# --------------------------------------------------------------------------
def diagrama_vn(archivo="05-cap05-diagrama-vn.svg"):
    """Envolvente de maniobra CS-22 (cat. U) con líneas de ráfaga esquemáticas."""
    n1, n2, n3, n4 = 5.3, 4.0, -1.5, -2.65
    vs1 = 70.0
    va = vs1 * sqrt(n1)               # ≈ 161 km/h
    vb = vra = 180.0
    vne, vd = 240.0, 270.0
    vg = vs1 * sqrt(-n4)              # donde la pérdida negativa alcanza n4

    fig, ax = lienzo(.72)
    ejes(ax, .085, .11, .985, .99)

    # Curvas de pérdida (n proporcional a V²).
    v = np.linspace(0, va, 200)
    pos = (v / vs1) ** 2
    vneg = np.linspace(0, vg, 200)
    neg = -(vneg / vs1) ** 2
    ax.fill(np.r_[v, [vd, vd], vg, vneg[::-1]], np.r_[pos, [n2, n3], n4, neg[::-1]], color="#DCE9EB", lw=0, zorder=.5)
    ax.plot(v, pos, color=AZUL, lw=2.8, zorder=4)
    ax.plot(vneg, neg, color=AZUL, lw=2.8, zorder=4)
    ax.plot([va, vd, vd, vg], [n1, n2, n3, n4], color=MARINO, lw=3.2, zorder=4, solid_joinstyle="round")
    ax.axhline(0, color=MARINO, lw=.9)
    ax.axhline(1, color=GRIS, lw=.8, ls=(0, (1.5, 1.5)))

    # Ráfagas: rectas desde (0, 1). Pendiente esquemática (ver la cabecera).
    pendiente15 = 3.0 / vb
    for signo in (1, -1):
        ax.plot([0, vb], [1, 1 + signo * pendiente15 * vb], color=NARANJA, lw=1.6, ls=(0, (5, 3)), zorder=3)
        ax.plot([0, vd], [1, 1 + signo * pendiente15 / 2 * vd], color=NARANJA, lw=1.6, ls=(0, (1.6, 1.6)), zorder=3)
    for y, trazo, cadena in ((5.72, (0, (5, 3)), t("ráfaga ±15 m/s, hasta $V_B$", "±15 m/s gust, up to $V_B$")),
                             (5.22, (0, (1.6, 1.6)), t("ráfaga ±7,5 m/s, hasta $V_D$", "±7.5 m/s gust, up to $V_D$"))):
        ax.plot([5, 21], [y, y], color=NARANJA, lw=1.6, ls=trazo)
        texto(ax, 25, y, cadena, NARANJA_TEXTO, ha="left", bbox=dict(fc=FONDO, ec="none", pad=1))

    # V_A y V_B caen muy juntas: una se rotula a la izquierda de su línea y otra a la derecha.
    for vel, tope, etq, color, ha in ((vs1, 4.2, "$V_{S1}$", MARINO, "center"), (va, 6.0, "$V_A$", MARINO, "right"),
                                      (vra, 6.0, "$V_B = V_{RA}$", VERDE_AZULADO, "left"),
                                      (vne, 6.0, "$V_{NE}$", ROJO, "center"), (vd, 6.0, "$V_D$", MARINO, "center")):
        ax.plot([vel, vel], [-3.0, tope], color=color, lw=1.1, ls=(0, (1.5, 1.5)), zorder=2)
        texto(ax, vel + {"right": -1, "left": 1, "center": 0}[ha], tope + .06, etq, color, ha=ha, va="bottom",
              fontsize=CUERPO)

    for vel, n, dx, dy, ha, va_txt in ((va, n1, -3, .08, "right", "bottom"), (vd, n2, 4, 0, "left", "center"),
                                       (vd, n3, 4, 0, "left", "center"), (vg, n4, 0, -.12, "center", "top")):
        texto(ax, vel + dx, n + dy, f"{'+' if n > 0 else '−'}{num(abs(n), 2 if n == n4 else 1)} g", MARINO, ha=ha,
              va=va_txt, fontweight="bold")
    texto(ax, 34, 3.4, t("pérdida\npositiva", "positive\nstall"), AZUL, fontweight="bold")
    texto(ax, 34, -2.0, t("pérdida\nnegativa", "negative\nstall"), AZUL, fontweight="bold")
    texto(ax, 210, 1.75, t("envolvente\nde maniobra", "manoeuvring\nenvelope"), VERDE_AZULADO, fontweight="bold")
    ax.set_xlim(0, 300)
    ax.set_ylim(-3.2, 6.6)
    ax.set_xticks([0, 50, 100, 150, 200, 250, 300])
    ax.set_yticks(range(-3, 7))
    ax.set_yticklabels([f"{v}".replace("-", "−") for v in range(-3, 7)])
    ax.set_xlabel(t("velocidad (km/h)", "airspeed (km/h)"), fontsize=CUERPO)
    ax.set_ylabel(t("factor de carga n (g)", "load factor n (g)"), fontsize=CUERPO)
    return guardar_svg(fig, destino(archivo))


# --------------------------------------------------------------------------
# cap06 — Salida de la barrena
# --------------------------------------------------------------------------
def recuperacion_barrena():
    """Barrena a la derecha: el orden de mandos de `cap06`, «Recuperación de la barrena»."""
    fig, ax = lienzo_pixeles((170, 84, 1010, 800))
    pegar_arte(ax, "05-cap06-recuperacion-barrena")
    pasos = (t("Alerones centrados\ny pedal izquierdo a fondo", "Ailerons neutral\nand full left rudder"),
             t("Palanca adelante\nhasta que cese la rotación", "Stick forward\nuntil rotation stops"),
             t("Al cesar la rotación, pedal\nal centro y alas niveladas", "When rotation stops, rudder\ncentral and wings level"),
             t("Recogida suave del picado\ncon las alas niveladas", "Ease out of the dive\nwith the wings level"))
    for n, cadena in enumerate(pasos):
        dx, dy = (n % 2) * 455.3, (n // 2) * 347.6
        insignia(ax, 203 + dx, 122 + dy, str(n + 1), 20, CUERPO + 2)
        negrita(ax, 234 + dx, 123 + dy, cadena, 320, ha="left", fontsize=CUERPO)
        ax.add_patch(mpatches.Rectangle((180.5 + dx, 160.5 + dy), 362, 240.5, fc="none", ec=MARINO, lw=1.6, zorder=5))
        # Anemómetro lento en la barrena y más rápido en el picado; altímetro que baja.
        for (cx, cy, r), aguja in zip(((327.6, 321.8, 25), (394.7, 321.8, 25), (339.4, 370.6, 17), (383, 370.6, 17)),
                                      ((50, 50, 130, 160)[n], (110, 80, 50, 30)[n], 200, 60)):
            esfera(ax, cx + dx, cy + dy, r, aguja)
        # El hilo: caído hacia la derecha sólo mientras gira.
        x0, y0 = 361 + dx, 238 + dy
        linea(ax, [(x0, y0), (x0 + (17 if n == 0 else 0), y0 - 28)], NARANJA, 2.6, 5)
    rotulo(ax, 590, 778, t("Consulta siempre el manual de vuelo de tu planeador.",
                           "Always follow your sailplane’s flight manual."), 700, color=NARANJA_TEXTO, fontweight="bold",
           fontsize=CUERPO)
    return guardar_svg(fig, destino("05-cap06-recuperacion-barrena.svg"), decimales=1)


# --------------------------------------------------------------------------
# cap07 — Lo que no hay que hacer en una espiral
# --------------------------------------------------------------------------
def espiral():
    """De la 4 a la 9, en rojo: el error de tirar de la palanca y sus consecuencias."""
    fig, ax = lienzo_pixeles((6, 8, 818, 1152))
    pegar_arte(ax, "05-cap07-espiral-vs-barrena")
    marcos = ((17, 69, 255, 378), (290, 69, 527, 378.5), (564, 69.5, 803, 379.5),
              (20, 467, 246, 752.5), (288, 467.5, 519, 752.5), (562, 467.5, 799.5, 753.5),
              (18, 852, 238, 1142), (286, 852, 511, 1142.5), (560, 860, 797, 1143))
    textos = (t("Entro en el viraje.", "I enter the turn."), t("El morro baja.", "The nose drops."),
              t("Aumenta la velocidad.", "Speed increases."),
              t("ERROR: tiro de la\npalanca para reducir\nla velocidad.", "ERROR: I pull on the\nstick to reduce\nspeed."),
              t("Consigo lo contrario:\nla velocidad aumenta\naún más.", "The opposite happens:\nspeed increases\neven more."),
              t("El giro se cierra más.", "The turn tightens."),
              t("El morro está muy bajo\ny la velocidad aumenta\nrápidamente.", "The nose is very low\nand speed increases\nrapidly."),
              t("Aumentan la velocidad\ny los g. El giro se\ncierra cada vez más.", "Speed and g increase.\nThe turn keeps on\ntightening."),
              t("En este caso, la\nsobrecarga rompe\nel ala.", "In this case, the\noverload breaks\nthe wing."))
    for n, ((x0, y0, x1, y1), cadena) in enumerate(zip(marcos, textos)):
        malo = n >= 3
        ax.add_patch(mpatches.Rectangle((x0, y0), x1 - x0, y1 - y0, fc="none", ec=ROJO if malo else MARINO,
                                        lw=3 if malo else 1.8, zorder=6))
        y = (38, 425, 808)[n // 3]
        insignia(ax, x0 + 15, y, str(n + 1), 16, CUERPO, ROJO if malo else MARINO)
        rotulo(ax, x0 + 39, y + 1, cadena, 210, ha="left", color=ROJO if n == 3 else TEXTO,
               fontweight="bold" if n == 3 else "normal")
    # Señal de advertencia en la viñeta del error.
    poligono(ax, [(203, 487), (229, 532), (177, 532)], "#FEC843", 7, ROJO, 3)
    linea(ax, [(203, 502), (203, 516)], MARINO, 3, 8)
    disco(ax, 203, 525, 2.6, MARINO, z=8)
    return guardar_svg(fig, destino("05-cap07-espiral-vs-barrena.svg"), decimales=1)


FIGURAS = {
    "05-cap01-perfil-alar": perfil_alar,
    "05-cap01-capa-limite": capa_limite,
    "05-cap01-vortices-punta-ala": vortices_punta_ala,
    "05-cap01-efecto-suelo": efecto_suelo,
    "05-cap02-curva-polar": curva_polar,
    "05-cap02-curva-polar-viento-de-cara": polar_viento_de_cara,
    "05-cap02-factor-de-carga-alabeo": factor_de_carga,
    "05-cap03-estabilidad-dinamica": estabilidad_dinamica,
    "05-cap03-efecto-diedro": efecto_diedro,
    "05-cap03-efecto-veleta": efecto_veleta,
    "05-cap04-guinada-adversa": guinada_adversa,
    "05-cap04-hilo-lana-estados": hilo_lana,
    "05-cap04-coordinacion-viraje": coordinacion_viraje,
    "05-cap05-diagrama-vn": diagrama_vn,
    "05-cap06-recuperacion-barrena": recuperacion_barrena,
    "05-cap07-espiral-vs-barrena": espiral,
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
    # Las fórmulas ($V_A$, $C_L$), en la misma letra que el resto: con el juego de
    # mathtext por defecto saldrían en DejaVu.
    plt.rcParams.update({"mathtext.fontset": "custom", "mathtext.rm": "Roboto Condensed",
                         "mathtext.it": "Roboto Condensed", "mathtext.bf": "Roboto Condensed:bold"})
    for nombre in (argv or list(FIGURAS)):
        if nombre not in FIGURAS:
            raise SystemExit(f"No conozco «{nombre}». Disponibles: {', '.join(FIGURAS)}")
        ruta = FIGURAS[nombre]()
        print(f"✓ {ruta.name} ({ruta.stat().st_size / 1024:.0f} KB)")


if __name__ == "__main__":
    main(sys.argv)
