#!/usr/bin/env python3
"""Figuras del libro 07 — Planificación y Rendimiento de Vuelo.

⚠️ **Todas las cifras salen del propio capítulo.** Los casos de centrado son los que
calcula el cap01; la regla del 2 % por cada 300 m, la fineza 40 y las velocidades de
las polares, los del cap02; los márgenes de +300 m y +150 m, los del método de los
tres puntos del cap05. Si el texto cambia una cifra, hay que cambiarla aquí y
regenerar; por eso cada función anota su fuente. Las tangentes a las polares **se
calculan**: el punto que marcan es el de contacto de verdad.

Dos figuras llevan un dibujo de fondo sin rótulos, `arte/07-*.svg`, que calca
`modelos_07.py`; el resto se dibuja entero aquí.

Los rótulos van en los dos idiomas con `t(español, inglés)`; uno que no cabe en su
sitio detiene el script. Al tocar un rótulo, tócalo en los dos.

Uso:
    python3 tools/figuras/07_planificacion.py [--lang en] [--salida DIR] [nombre ...]

Con `--salida` escribe en `DIR/es` o `DIR/en` en lugar de en `imagenes/`, para
revisar antes de publicar.
"""

import sys
from math import acos, atan2, cos, pi, sin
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
AIRE_CLARO = "#D7E7EA"
NARANJA_CLARO = "#FBE3CF"
GRIS = "#5C7F92"
REJILLA = "#D5DDE0"
SIN_LINEA = dict(fc=FONDO, ec="none", pad=1.5)      # fondo de un rótulo de gráfica

RAIZ = Path(__file__).resolve().parent.parent.parent
DESTINOS = {
    "es": RAIZ / "07-planificacion-rendimiento" / "imagenes",
    "en": RAIZ / "en" / "07-flight-performance-planning" / "imagenes",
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


def caja(ax, x0, y0, x1, y1, relleno=FONDO, borde=ESTRUCTURA, lw=1.6, z=5, radio=12):
    ax.add_patch(mpatches.FancyBboxPatch(
        (x0, y0), x1 - x0, y1 - y0, boxstyle=f"round,pad=0,rounding_size={radio}",
        facecolor=relleno, edgecolor=borde, lw=lw, zorder=z))


def insignia(ax, x, y, texto, r=25, tam=CUERPO + 3, relleno=ESTRUCTURA, z=7):
    disco(ax, x, y, r, relleno, z=z)
    rotulo(ax, x, y + r * .04, texto, fontsize=tam, fontweight="bold", color=BLANCO, zorder=z + 1)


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


def cota(ax, x0, x1, y, cadena, color, ancho, dy=-22):
    """Cota horizontal con punta en los dos extremos y su valor encima."""
    m = (x0 + x1) / 2
    flecha(ax, [(m, y), (x0, y)], color, 1.6)
    flecha(ax, [(m, y), (x1, y)], color, 1.6)
    negrita(ax, m, y + dy, cadena, ancho, color=NARANJA_TEXTO if color == NARANJA else color)


# --------------------------------------------------------------------------
# cap01 — Datum, brazo y momento
# --------------------------------------------------------------------------
def datum_momento():
    """El planeador de perfil, a escala en horizontal: 176 píxeles por metro.

    Fuente (cap01…qmd, «Cálculo de masa y centrado»): el datum en el borde de ataque
    del ala, en el encastre; brazo negativo hacia el morro y positivo hacia la cola.
    Los pesos son un ejemplo propio de la figura, y la suma se hace aquí.
    """
    datum, metro = 457, 176
    pesos = (  # nombre, kg, brazo, altura del punto, centro del rótulo
        (t("Lastre de morro", "Nose ballast"), 5, -2.0, 331, 118),
        (t("Piloto", "Pilot"), 80, -.8, 313, 300),
        (t("Planeador vacío", "Empty glider"), 300, .6, 303, 722),
        (t("Lastre de cola", "Fin ballast"), 5, 4.5, 307, 1010))
    masa = sum(p[1] for p in pesos)
    momento = sum(p[1] * p[2] for p in pesos)
    cg = momento / masa

    def signo(v, dec):
        return ("+" if v > 0 else "−") + num(abs(v), dec)

    fig, ax = lienzo_pixeles((20, -26, 1388, 704))
    pegar_arte(ax, "07-cap01-datum-momento", z=2)
    rotulo(ax, 1376, -4, t("Ejemplo didáctico · Datos ficticios", "Teaching example · Fictitious data"), 420,
           ha="right", color=GRIS)
    linea(ax, [(datum, 172), (datum, 556)], MARINO, 1.8, 5, ls=(0, (4, 2.5)))
    negrita(ax, datum + 12, 60, "DATUM · 0 m", 180)
    rotulo(ax, datum + 12, 112, t("borde de ataque\nen el encastre", "leading edge\nat the root"), 200)
    for nombre, kg, brazo, y, x in pesos:
        color = NARANJA if brazo < 0 else VERDE_AZULADO
        tinta = NARANJA_TEXTO if brazo < 0 else VERDE_AZULADO
        px = datum + brazo * metro
        negrita(ax, x, 60, nombre, 210)
        negrita(ax, x, 98, f"{kg} kg", 150, color=tinta, fontsize=CUERPO + 3)
        m = kg * brazo
        rotulo(ax, x, 138, signo(m, 0 if m == round(m) else 1) + " kg·m", 190, color=tinta)
        codo = [(x, 160), (px, 190)] if brazo < 0 else [(x, 160), (x, 184), (px, 262)] if kg > 5 else \
            [(x, 160), (x, 196)]
        linea(ax, [*codo, (px, y)], color, 1.5, 6)
        linea(ax, [(px, y), (px, 452 if abs(brazo) < 1 else 540)], color, 1.3, 5, ls=(0, (3, 2.5)))
        disco(ax, px, y, 10, color, FONDO, 1, 7)
    for brazo, y in ((-.8, 443), (.6, 443), (-2.0, 530), (4.5, 530)):
        x0, x1 = sorted((datum, datum + brazo * metro))
        # El valor de la cota corta no cabe entre sus dos líneas: va al lado.
        corta = brazo == .6
        cota(ax, x0, x1, y, "" if corta else signo(brazo, 2) + " m", NARANJA if brazo < 0 else VERDE_AZULADO, 200)
        if corta:
            negrita(ax, x1 + 10, y, signo(brazo, 2) + " m", 130, ha="left", color=VERDE_AZULADO)
    # El centro de gravedad, con su símbolo.
    x, y, r = datum + cg * metro, 341, 13
    disco(ax, x, y, r, BLANCO, z=8)
    for a in (90, 270):
        ax.add_patch(mpatches.Wedge((x, y), r, a, a + 90, facecolor=MARINO, lw=0, zorder=8.1))
    ax.add_patch(mpatches.Circle((x, y), r, facecolor="none", edgecolor=MARINO, lw=1.4, zorder=8.2))
    linea(ax, [(x + 16, y + 5), (690, 398), (722, 398)], MARINO, 1.4, 7)
    negrita(ax, 734, 398, t("CG con piloto y lastres", "CG with pilot and ballast"), 420, ha="left")
    negrita(ax, 734, 442, t(f"{signo(cg, 2)} m, detrás del datum", f"{signo(cg, 2)} m, aft of the datum"), 480, ha="left",
            color=NARANJA_TEXTO, fontsize=CUERPO + 2)
    # Las cuentas.
    caja(ax, 30, 578, 1378, 694, AIRE_CLARO, MARINO, 1.4, 4, 14)
    negrita(ax, 52, 618, t("Momento = masa × brazo", "Moment = mass × arm"), 340, ha="left")
    rotulo(ax, 52, 658, "kg·m = kg × m", 340, ha="left")
    linea(ax, [(404, 596), (404, 676)], MARINO, 1.2, 5)
    negrita(ax, 460, 637, "CG =", 80, fontsize=CUERPO)
    for cx, ancho, arriba, abajo in ((656, 290, t("suma de los momentos", "sum of the moments"), t("masa total", "total mass")),
                                     (928, 160, num(momento, 1) + " kg·m", f"{masa} kg")):
        rotulo(ax, cx, 612, arriba, ancho)
        linea(ax, [(cx - ancho / 2, 637), (cx + ancho / 2, 637)], MARINO, 1.2, 5)
        rotulo(ax, cx, 663, abajo, ancho)
    negrita(ax, 818, 637, "=", fontsize=CUERPO)
    negrita(ax, 1190, 637, f"≈ {signo(cg, 2)} m", 260, color=NARANJA_TEXTO, fontsize=CUERPO + 4)
    return guardar_svg(fig, destino("07-cap01-datum-momento.svg"), decimales=1)


# --------------------------------------------------------------------------
# cap01 — La envolvente de centrado
# --------------------------------------------------------------------------
def envolvente_centrado():
    """Masa contra posición del CG, con los cuatro casos que calcula el cap01.

    Fuente de cada dato (cap01-masa-y-centro-de-gravedad.qmd):
      * Rango permitido +0,25 a +0,38 m, «Ejemplo práctico de hoja de centrado».
      * Piloto de 85 kg: 350 kg y CG +0,31 m, misma sección.
      * Piloto de 60 kg: 325 kg y CG +0,37 m, misma sección.
      * Ejercicio 1, sin lastre de cola: 460 kg y CG +0,335 m.
      * Ejercicio 1, con 5 litros en la cola: 465 kg y CG +0,373 m.
    """
    delante, detras = .25, .38
    casos = [
        (.31, 350, t("piloto 85 kg", "85 kg pilot"), VERDE_AZULADO, (0, 9), "center", "bottom"),
        (.37, 325, t("piloto 60 kg", "60 kg pilot"), NARANJA, (-.003, -7), "right", "top"),
        (.335, 460, t("alas con agua,\nsin lastre de cola", "wing water,\nno fin ballast"), VERDE_AZULADO, (0, -9), "center", "top"),
        (.373, 465, t("con 5 L en la cola", "with 5 L in the fin"), NARANJA, (.002, 9), "right", "bottom")]
    fig, ax = lienzo(.6)
    ejes(ax, .095, .13)
    # El rango se dibuja abierto por arriba: el capítulo no da cifra de MTOW para este
    # planeador, y un techo sin rótulo parecería un límite más.
    y0, y1 = 300, 520
    ax.axvspan(delante, detras, color=AIRE_CLARO, lw=0, zorder=0)
    for x, etq in ((delante, t("límite\nadelantado", "forward\nlimit")), (detras, t("límite\natrasado", "aft\nlimit"))):
        ax.axvline(x, color=VERDE_AZULADO, lw=2.2, zorder=2)
        texto(ax, x, 505, etq, VERDE_AZULADO, fontweight="bold", bbox=SIN_LINEA)
    for x, y, etq, color, (dx, dy), ha, va in casos:
        ax.plot(x, y, "o", ms=10, color=color, mec=FONDO, mew=1, zorder=5)
        texto(ax, x + dx, y + dy, etq, NARANJA_TEXTO if color == NARANJA else color, fontweight="bold", ha=ha, va=va)
    # Las dos parejas se unen para que se vea el sentido del movimiento.
    for a, b in ((0, 1), (2, 3)):
        ax.annotate("", xy=casos[b][:2], xytext=casos[a][:2], zorder=4,
                    arrowprops=dict(arrowstyle="-|>,head_length=.55,head_width=.25", color=MARINO, lw=1.5,
                                    ls=(0, (4, 2.5)), shrinkA=5, shrinkB=6))
    ax.set_xlabel(t("posición del centro de gravedad tras el datum (m)", "centre of gravity position aft of datum (m)"),
                  fontsize=CUERPO)
    ax.set_ylabel(t("masa total (kg)", "total mass (kg)"), fontsize=CUERPO)
    ax.set_xlim(.225, .405)
    ax.set_ylim(y0, y1)
    ax.set_xticks([.25, .28, .31, .34, .37, .40])
    ax.set_xticklabels([num(x) for x in ax.get_xticks()])
    ax.set_yticks(range(300, 501, 25))
    return guardar_svg(fig, destino("07-cap01-envolvente-centrado.svg"))


# --------------------------------------------------------------------------
# cap01 — El diagrama de carga del biplaza
# --------------------------------------------------------------------------
def limites_cg():
    """Qué pesos, delante y detrás, dejan un biplaza dentro de límites.

    Fuente (cap01…qmd, «Centrado en biplaza»): al menos 70 kg delante, o 60 kg con
    70 kg o más detrás; 110 kg como máximo por asiento, y 100 kg detrás con 110
    delante. Se imprime al 70 % del ancho de caja: los cuerpos van divididos por .7.
    """
    k = 1 / .7
    fig, ax = lienzo(.9)
    ejes(ax, .155, .135, .98, .98)
    ax.tick_params(labelsize=MENOR * k, width=1.2, length=6)
    ax.set_facecolor(AIRE_CLARO)
    ax.grid(True, color=FONDO, lw=1.6)
    ax.set_axisbelow(True)
    zona = [(60, 70), (60, 110), (90, 110), (110, 100), (110, 50), (70, 50), (70, 70)]
    ax.add_patch(mpatches.Polygon(zona, closed=True, facecolor="#B9DDCB", edgecolor=VERDE_AZULADO, lw=3.2,
                                  joinstyle="miter", zorder=3))
    ax.plot([50, 96, 96], [84, 84, 50], color=MARINO, lw=1.6, ls=(0, (4, 3)), zorder=4)
    ax.plot(96, 84, "o", ms=14, color=NARANJA, mec=FONDO, mew=1.4, zorder=6)
    grande = dict(fontsize=MENOR * k)
    texto(ax, 86, 97, t("dentro de límites", "within limits"), VERDE_AZULADO, fontweight="bold", fontsize=CUERPO * k)
    texto(ax, 59.5, 59, t("fuera de\nlímites", "outside\nlimits"), MARINO, fontweight="bold", fontsize=CUERPO * k)
    texto(ax, 94, 77, t("96 kg delante\n84 kg detrás", "96 kg in front\n84 kg behind"), NARANJA_TEXTO, ha="right",
          fontweight="bold", **grande)
    ax.set_xlim(50, 113)
    ax.set_ylim(50, 113)
    ax.set_xticks(range(50, 111, 10))
    ax.set_yticks(range(50, 111, 10))
    ax.set_xlabel(t("peso en el asiento delantero (kg)", "weight in the front seat (kg)"), fontsize=CUERPO * k)
    ax.set_ylabel(t("peso en el asiento trasero (kg)", "weight in the rear seat (kg)"), fontsize=CUERPO * k)
    return guardar_svg(fig, destino("07-cap01-limites-cg.svg"))


# --------------------------------------------------------------------------
# cap02 — Las polares
# --------------------------------------------------------------------------
def _marco_polar(ax, xs, ys, dec, abajo=.03, arriba=.86):
    """Velocidad arriba y descenso hacia abajo, como en los manuales de vuelo."""
    ejes(ax, .095, abajo, .985, arriba)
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


def polar_anotada():
    """Las tres velocidades que se leen en la polar.

    Fuente (cap02…qmd, «La polar: tu curva de rendimiento»): a 95 km/h la curva marca
    unos 0,8 m/s (fineza ≈ 33) y a 140 km/h, unos 2 m/s (fineza ≈ 19). Hasta 95 km/h,
    w = 0,8 + a |v − 84|^p, con la pendiente de la recta desde el origen en 95; desde
    ahí, una parábola con la misma pendiente que pasa por 2 m/s a 140 km/h.
    """
    vs, vz, wz, vm, wm = 70.0, 84.0, .8, 95.0, .84
    m = wm / vm
    p = m * (vm - vz) / (wm - wz)
    a = (wm - wz) / (vm - vz) ** p
    c = (2.0 - wm - m * (140 - vm)) / (140 - vm) ** 2
    v = np.linspace(vs, 166, 600)
    w = np.where(v < vm, wz + a * np.abs(v - vz) ** p, wm + m * (v - vm) + c * (v - vm) ** 2)
    w = _con_perdida(v, w, vs, 77, .14)
    fig, ax = lienzo(.66)
    _marco_polar(ax, range(0, 201, 20), [i * .4 for i in range(10)], 1, .15, .87)
    ax.set_xlabel(t("velocidad de vuelo (km/h)", "airspeed (km/h)"), fontsize=CUERPO, labelpad=6)
    puntos = ((vs, w[0], MARINO), (vz, wz, VERDE_AZULADO), (vm, wm, NARANJA))
    for x, y, color in puntos:
        ax.plot([x, x], [0, y], color=color, lw=1.3, ls=(0, (4, 3)), zorder=2)
    ax.plot([0, vz], [wz, wz], color=VERDE_AZULADO, lw=1.3, ls=(0, (4, 3)), zorder=2)
    ax.plot([0, 190], [0, 190 * m], color=NARANJA, lw=2.2, zorder=4)
    ax.plot(v, w, color=MARINO, lw=3, zorder=5)
    for n, ((x, y, color), dx, dy) in enumerate(zip(puntos, (-3, 0, 2), (.27, .31, .33)), 1):
        ax.plot([x, x + dx], [y, y + dy], color=color, lw=1.3, zorder=5)
        ax.plot(x, y, "o", ms=7, color=color, mec=FONDO, mew=1, zorder=6)
        ax.plot(x + dx, y + dy, "o", ms=15, color=color, zorder=6)
        texto(ax, x + dx, y + dy + .005, str(n), BLANCO, fontweight="bold", zorder=9)
    texto(ax, 3, .92, t("mínimo descenso: 0,8 m/s", "minimum sink: 0.8 m/s"), VERDE_AZULADO, ha="left",
          fontweight="bold", bbox=SIN_LINEA)
    senala(ax, t("tangente desde el origen", "tangent from the origin"), (150, 150 * m), (168, .72), NARANJA_TEXTO,
           fontweight="bold", bbox=SIN_LINEA)
    for x, n, color, nombre, dato in (
            (.02, 1, MARINO, t("Velocidad de pérdida", "Stall speed"), "70 km/h"),
            (.33, 2, VERDE_AZULADO, t("Mínimo descenso", "Minimum sink"), t("84 km/h · máxima permanencia", "84 km/h · longest endurance")),
            (.69, 3, NARANJA, t("Máximo planeo", "Best glide"), t("95 km/h · máximo alcance", "95 km/h · longest range"))):
        fig.text(x + .012, .063, str(n), color=BLANCO, fontsize=CUERPO, fontweight="bold", ha="center", va="center",
                 bbox=dict(boxstyle="circle,pad=.25", fc=color, ec="none"))
        fig.text(x + .042, .083, nombre, color=NARANJA_TEXTO if color == NARANJA else color, fontsize=CUERPO,
                 fontweight="bold", va="center")
        fig.text(x + .042, .038, dato, color=TEXTO, fontsize=MENOR, va="center")
    return guardar_svg(fig, destino("07-cap02-polar-anotada.svg"))


def polar_peso():
    """Polar en seco y con lastre de agua, con la tangente común desde el origen.

    Fuente (cap02…qmd, «El efecto del peso: la polar se desplaza»): fineza 40
    con y sin agua; máximo planeo a 95 km/h en seco y a 110 km/h con lastre; el
    mínimo descenso empeora.

    Modelo: polar parabólica w = a·(V − V0)² + w_min (V en km/h, w en m/s). Con
    V0 = 75 km/h, la tangente desde el origen toca en V* = √(V0² + w_min/a); fijar
    V* = 95 y V*/(3,6·w(V*)) = 40 da a ≈ 1,736·10⁻⁴ y w_min ≈ 0,590 m/s. Con más
    masa, cada punto de la polar se escala por k = √(W₂/W₁) en velocidad y en
    descenso; k = 110/95 equivale a un 34 % más de masa. La fineza no cambia.
    """
    fineza, v0, v_mp = 40.0, 75.0, 95.0
    w_mp = v_mp / (3.6 * fineza)
    a = w_mp / (v_mp ** 2 - v0 ** 2 + (v_mp - v0) ** 2)
    w_min = a * (v_mp ** 2 - v0 ** 2)
    k = 110.0 / v_mp

    def polar(v, escala):
        return escala * (a * (v / escala - v0) ** 2 + w_min)

    fig, ax = lienzo(.62)
    _marco_polar(ax, range(0, 181, 20), [i * .4 for i in range(6)], 1)
    ax.set_xlabel(t("velocidad indicada (km/h)", "indicated airspeed (km/h)"), fontsize=CUERPO, labelpad=6)
    ax.set_ylim(2.2, 0)
    for escala, etq, color, (xe, ye), ha in (
            (1.0, t("en seco", "dry"), MARINO, (149, 1.85), "right"),
            (k, t("con lastre\nde agua", "with water\nballast"), NARANJA, (155, 1.1), "left")):
        v = np.linspace(65 * escala, 178, 300)
        w = polar(v, escala)
        ok = w <= 2.2
        ax.plot(v[ok], w[ok], lw=3, color=color, zorder=4)
        texto(ax, xe, ye, etq, NARANJA_TEXTO if color == NARANJA else color, fontsize=CUERPO, fontweight="bold", ha=ha,
              bbox=SIN_LINEA)
        for x in (v0 * escala, v_mp * escala):
            ax.plot(x, polar(x, escala), "o", ms=8, color=color, mec=FONDO, mew=1, zorder=6)
    ax.plot([0, 150], [0, 150 / (3.6 * fineza)], lw=1.8, ls=(0, (5, 3)), color=VERDE_AZULADO, zorder=3)
    senala(ax, t("la misma tangente:\nfineza 40 en los dos casos", "the same tangent:\nglide ratio 40 in both cases"),
           (40, 40 / 144), (31, .72), VERDE_AZULADO, fontweight="bold", bbox=SIN_LINEA)
    senala(ax, t("máximo planeo:\nde 95 a 110 km/h", "best glide:\nfrom 95 to 110 km/h"), (95, w_mp - .03), (122, .28),
           fontweight="bold", bbox=SIN_LINEA)
    ax.plot([114, 110], [.36, w_mp * k - .03], color=TEXTO, lw=.9, zorder=7)
    senala(ax, t("el mínimo descenso\nempeora", "minimum sink\ngets worse"), (v0, w_min + .03), (75, 1.12), fontweight="bold",
           bbox=SIN_LINEA)
    ax.plot([80, v0 * k], [1.04, w_min * k + .03], color=TEXTO, lw=.9, zorder=7)
    return guardar_svg(fig, destino("07-cap02-polar-peso.svg"))


def polar_viento():
    """La tangente parte de la velocidad del viento de cara, no del origen.

    Es la polar de ejemplo de la figura equivalente del libro 05: w = A v³ + B/v, con
    mínimo descenso de 0,9 m/s a 75 km/h. Los puntos de contacto se resuelven.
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
    v = np.linspace(50, 218, 500)
    w = _con_perdida(v, polar(v), 50, 63, 1.3)
    ok = w <= 5
    fig, ax = lienzo(.56)
    _marco_polar(ax, range(0, 221, 20), [i * .5 for i in range(11)], 1, .03, .79)
    ax.set_xlabel(t("velocidad indicada (km/h)", "indicated airspeed (km/h)"), fontsize=CUERPO, labelpad=4)
    ax.axvspan(0, viento, color=NARANJA_CLARO, lw=0, zorder=0)
    ax.add_patch(mpatches.Rectangle((0, 0), viento, .1, facecolor=NARANJA, lw=0, zorder=2))
    texto(ax, viento / 2, 1.5, t("viento de cara:\n40 km/h", "headwind:\n40 km/h"), NARANJA_TEXTO, fontweight="bold")
    ax.plot([0, 218], [0, 218 * polar(calma) / calma], color=GRIS, lw=1.6, ls=(0, (5, 3)), zorder=3)
    m = polar(cara) / (cara - viento)
    ax.plot([viento, 218], [0, m * (218 - viento)], color=NARANJA, lw=2.4, zorder=4)
    ax.plot(v[ok], w[ok], color=MARINO, lw=3, zorder=5)
    for x, color in ((calma, GRIS), (cara, NARANJA)):
        ax.plot(x, polar(x), "o", ms=9, color=color, mec=FONDO, mew=1.2, zorder=6)
    senala(ax, t("mejor planeo\nen calma", "best glide\nin still air"), (calma, polar(calma) + .1), (86, 2.4), GRIS,
           fontweight="bold", bbox=SIN_LINEA)
    senala(ax, t("mejor planeo con\nviento de cara", "best glide\ninto the headwind"), (cara, polar(cara) + .1), (120, 3.3),
           NARANJA_TEXTO, fontweight="bold", bbox=SIN_LINEA)
    return guardar_svg(fig, destino("07-cap02-polar-viento.svg"))


# --------------------------------------------------------------------------
# cap02 — Lo que separa la IAS de la TAS al subir
# --------------------------------------------------------------------------
def ias_tas_altitud():
    """La regla del 2 % por cada 300 m, dibujada.

    Fuente (cap02…qmd, «IAS y TAS: cuando el anemómetro te miente»): «la TAS
    supera a la IAS en un 2 % por cada 300 m de altitud», y el capítulo sitúa los
    aeródromos de la meseta en torno a 1.000 m y el vuelo de térmica o de onda
    entre 2.000 y 4.000 m. El capítulo añade que la regla peca por exceso frente a
    la atmósfera estándar (≈22 % a 4.000 m): la curva ISA discontinua es
    TAS = IAS·√(ρ0/ρ), con ρ/ρ0 = (1 − 2,25577·10⁻⁵·h)^4,2559 (troposfera ISA).
    """
    ias = 100.0                      # km/h indicados, valor de referencia
    h = np.linspace(0, 4000, 200)
    tas = ias * (1 + .02 * h / 300)
    isa = ias / np.sqrt((1 - 2.25577e-5 * h) ** 4.2559)
    fig, ax = lienzo(.62)
    ejes(ax, .105, .125)
    ax.plot(tas, h, lw=3, color=MARINO, zorder=4)
    ax.plot(isa, h, lw=1.8, ls=(0, (4, 3)), color=AIRE, zorder=3)
    texto(ax, float(np.interp(3050, h, isa)) - 1.6, 3150, t("TAS en la\natmósfera\nestándar (ISA)", "TAS in the\nstandard\natmosphere (ISA)"),
          AIRE, ha="right", fontweight="bold")
    ax.plot([ias, ias], [0, 4300], lw=2, ls=(0, (5, 3)), color=GRIS, zorder=3)
    texto(ax, ias - 1.2, 2150, t("IAS:\nlo que marca\nel anemómetro", "IAS:\nwhat the\nASI shows"), GRIS, ha="right", fontweight="bold")
    texto(ax, 118.5, 2150, t("TAS con la\nregla del 2 %", "TAS by the\n2% rule"), MARINO, ha="left", fontweight="bold")
    for alt, etq in ((1000, t("meseta española:\naeródromos a unos 1.000 m", "Spanish meseta:\naerodromes at about 1,000 m")),
                     (4000, t("techo de onda", "wave ceiling"))):
        v = ias * (1 + .02 * alt / 300)
        ax.plot([ias, v], [alt, alt], lw=2, color=NARANJA, zorder=5)
        ax.plot(v, alt, "o", ms=9, color=NARANJA, mec=FONDO, mew=1, zorder=6)
        ax.text(v + .8, alt - 130, f"+{v - ias:.0f}" + t(" % ", "% ") + etq, fontsize=MENOR, color=NARANJA_TEXTO,
                fontweight="bold", ha="left", va="top", linespacing=1.15, zorder=8)
    ax.set_xlabel(t("velocidad (km/h) para una IAS de 100 km/h", "speed (km/h) for an IAS of 100 km/h"), fontsize=CUERPO)
    ax.set_ylabel(t("altitud (m)", "altitude (m)"), fontsize=CUERPO)
    ax.set_xlim(90, 138)
    ax.set_xticks(range(90, 136, 5))
    ax.set_ylim(0, 4300)
    ax.set_yticks(range(0, 4001, 500))
    ax.set_yticklabels([f"{y:,}".replace(",", t(".", ",")) for y in range(0, 4001, 500)])
    return guardar_svg(fig, destino("07-cap02-ias-tas-altitud.svg"))


# --------------------------------------------------------------------------
# cap05 — El cono de alcance
# --------------------------------------------------------------------------
def cono_alcance():
    """El cono visto en perspectiva, con la altura muy exagerada.

    Fuente (cap05…qmd, «El cono de alcance: tu burbuja de seguridad»): fineza 1:30
    desde 1.000 m, 30 km de radio en aire en calma. Las generatrices son tangentes
    a la elipse de la base.
    """
    ax0, ay0, cx, cy, a, b = 553, 306, 551, 560, 412, 153.5
    pie = (553, 535)
    fig, ax = lienzo_pixeles((0, 34, 1152, 864))
    pegar_arte(ax, "07-cap05-cono-alcance", z=1)
    # Puntos de tangencia: en coordenadas de la elipse, a acos(1/d) del vértice.
    ux, uy = (ax0 - cx) / a, (ay0 - cy) / b
    eje, giro = atan2(uy, ux), acos(1 / np.hypot(ux, uy))
    s = np.linspace(eje + giro, eje - giro + 2 * pi, 120)       # el arco de delante
    ax.add_patch(mpatches.Polygon([(ax0, ay0), *zip(cx + a * np.cos(s), cy + b * np.sin(s))], closed=True,
                                  facecolor="#7FB4D6", alpha=.22, lw=0, zorder=2))
    ax.add_patch(mpatches.Ellipse((cx, cy), 2 * a, 2 * b, facecolor="none", edgecolor=FONDO, lw=4.4, zorder=3))
    ax.add_patch(mpatches.Ellipse((cx, cy), 2 * a, 2 * b, facecolor="none", edgecolor=MARINO, lw=2.4, zorder=3.1))
    for g in (eje + giro, eje - giro):
        linea(ax, [(ax0, ay0), (cx + a * cos(g), cy + b * sin(g))], MARINO, 1.8, 4, halo=FONDO)
    linea(ax, [(ax0, ay0), pie], MARINO, 2.2, 5, halo=FONDO)
    g = .25
    flecha(ax, [pie, (cx + (a - 6) * cos(g), cy + (b - 3) * sin(g))], NARANJA, 2.4, 9, halo=FONDO)
    disco(ax, *pie, 8, NARANJA, FONDO, 1.2, 7)
    disco(ax, ax0, ay0, 7, MARINO, FONDO, 1, 7)
    pegar_arte(ax, "07-cap05-planeador", z=6)

    def etiqueta(x0, y0, x1, y1, cadena, relleno=MARINO, borde="none", color=BLANCO, **kw):
        caja(ax, x0, y0, x1, y1, relleno, borde, 1.4 if borde != "none" else 0, 7, 8)
        negrita(ax, (x0 + x1) / 2, (y0 + y1) / 2 + 1, cadena, x1 - x0 - 8, color=color, zorder=9, **kw)
    etiqueta(584, 303, 732, 339, t("1.000 m AGL", "1,000 m AGL"))
    etiqueta(690, 502, 780, 540, "30 km", NARANJA_TEXTO)
    linea(ax, [(330, 282), (440, 388)], MARINO, 1.4, 6, halo=FONDO)
    disco(ax, 440, 388, 5, MARINO, FONDO, 1, 7)
    etiqueta(150, 240, 364, 286, t("Cono de alcance", "Glide cone"), FONDO, MARINO, MARINO, fontsize=CUERPO)
    # La fineza, en un triángulo.
    caja(ax, 866, 52, 1134, 250, FONDO, MARINO, 1.4, 6, 12)
    negrita(ax, 1000, 80, t("Fineza 1:30", "Glide ratio 1:30"), 250, fontsize=CUERPO + 1)
    pegar_arte(ax, "07-cap05-planeador", (465, 260, 665, 300), (886, 104), .62, 7)
    linea(ax, [(910, 142), (910, 200)], MARINO, 1.4, 7)
    flecha(ax, [(910, 200), (1112, 200)], MARINO, 1.4, 7)
    linea(ax, [(910, 142), (1106, 197)], MARINO, 1.2, 7, ls=(0, (3, 2.5)))
    rotulo(ax, 894, 172, "1")
    rotulo(ax, 968, 224, "30")
    rotulo(ax, 1122, 224, t("sin escala", "not to scale"), 130, ha="right", color=GRIS)
    # El alcance.
    caja(ax, 862, 262, 1134, 382, MARINO, "none", 0, 6, 12)
    rotulo(ax, 998, 304, t("Alcance teórico\nen aire en calma:", "Theoretical range\nin still air:"), 250, color=BLANCO, zorder=8)
    negrita(ax, 998, 356, "30 km", 200, color=BLANCO, fontsize=CUERPO + 5, zorder=8)
    caja(ax, 862, 394, 1134, 434, FONDO, MARINO, 1.4, 6, 10)
    rotulo(ax, 998, 415, t("1.000 m × 30 = 30 km", "1,000 m × 30 = 30 km"), 262, zorder=8)
    caja(ax, 230, 746, 820, 842, FONDO, MARINO, 1.4, 6, 12)
    insignia(ax, 270, 794, "i", 21, CUERPO + 2)
    rotulo(ax, 306, 795, t("La altura está muy exagerada: a escala, el cono\nsería casi plano, 1 m de bajada por cada 30 m.",
                           "The height is greatly exaggerated: to scale, the\ncone would be almost flat, 1 m down every 30 m."),
           504, ha="left", zorder=8)
    return guardar_svg(fig, destino("07-cap05-cono-alcance.svg"), decimales=1)


# --------------------------------------------------------------------------
# cap05 — El método de los tres puntos
# --------------------------------------------------------------------------
def metodo_tres_puntos():
    """Margen de llegada frente a distancia recorrida, con las dos trazas.

    Fuente (cap05…qmd, «Monitoreo del planeo final: el método de los 3 puntos»):
    llegada calculada con +300 m; en el punto medio, «si el margen se mantiene en
    torno a +300 m» la masa de aire se comporta como se esperaba, y «si ha bajado
    a +150 m y sigue cayendo» hay que buscar alternativa; tercera comprobación «a
    unos 5 km del destino». El texto pone como ejemplo una descendencia continua
    de 0,5 m/s: a 120 km/h, 10 km son 300 s y 150 m perdidos, así que el tramo de
    20 km hace que la caída a +150 m en el punto medio cuadre con esa cifra.
    """
    tramo = 20.0                     # km; a 120 km/h y 0,5 m/s, 150 m cada 10 km

    def degradada(x):
        return 300 - 300 * x / tramo
    fig, ax = lienzo(.6)
    ejes(ax, .095, .13)
    ax.axhspan(0, 300, color="#FBEEE2", lw=0, zorder=0)
    ax.plot([0, tramo], [300, 300], lw=3, color=VERDE_AZULADO, zorder=4, clip_on=False)
    ax.plot([0, tramo], [300, 0], lw=3, color=NARANJA, zorder=4, clip_on=False)
    for n, (x, etq) in enumerate(((0, t("al iniciar\nel planeo final", "at the start of\nthe final glide")),
                                  (tramo / 2, t("en el\npunto medio", "at the\nmidpoint")),
                                  (tramo - 5, t("a 5 km\ndel destino", "5 km from\nthe destination"))), 1):
        ax.plot([x, x], [0, 440], lw=1.2, ls=(0, (2, 2.5)), color=GRIS, zorder=1)
        ax.plot(x + .5, 418, "o", ms=15, color=MARINO, zorder=6)
        texto(ax, x + .5, 418.5, str(n), BLANCO, fontweight="bold", zorder=9)
        texto(ax, x + 1.05, 418, etq, MARINO, ha="left", bbox=SIN_LINEA)
        for y, color in ((300, VERDE_AZULADO), (degradada(x), NARANJA)):
            if x or color == VERDE_AZULADO:
                ax.plot(x, y, "o", ms=9, color=color, mec=FONDO, mew=1, zorder=6, clip_on=False)
    texto(ax, 5, 332, t("el margen aguanta: sigues adelante", "margin holds: carry on"), VERDE_AZULADO, fontweight="bold")
    texto(ax, 9.6, 118, t("+150 m y cayendo:\nbusca alternativa ya", "+150 m and falling:\nfind an alternative now"), NARANJA_TEXTO,
          ha="right", fontweight="bold")
    ax.set_xlabel(t("distancia recorrida del planeo final (km)", "distance flown on the final glide (km)"), fontsize=CUERPO)
    ax.set_ylabel(t("margen de llegada previsto (m)", "planned arrival margin (m)"), fontsize=CUERPO)
    ax.set_xlim(0, tramo)
    ax.set_ylim(0, 450)
    ax.set_xticks([0, 5, 10, 15, 20])
    ax.set_yticks([0, 100, 200, 300, 400])
    ax.set_yticklabels(["0", "+100", "+200", "+300", "+400"])
    return guardar_svg(fig, destino("07-cap05-metodo-tres-puntos.svg"))


# --------------------------------------------------------------------------
# cap04 — El plan de vuelo rellenado
# --------------------------------------------------------------------------
# Puntos del triángulo, tal como los escribe el capítulo en las casillas 15 y 18.
FPL_CAMPO = (40 + 35 / 60, -(4 + 7 / 60))        # DEP/ y DEST/ CAMPO DE SANTOS 4035N00407W
FPL_VIRAJES = [(40 + 50 / 60, -(4 + 5 / 60)),     # 4050N00405W
               (41 + 15 / 60, -(3 + 40 / 60))]    # 4115N00340W
FPL_MEDIA = 80          # km/h, media estimada de la tarea (casilla 15: K0080)
FPL_SALIDA = (10, 30)   # UTC, la hora del ejemplo de la casilla 13 (ZZZZ1030)
FPL_PUESTA = (19, 30)   # UTC, puesta de sol a finales de mayo en la Meseta


def _distancia_km(a, b):
    """Distancia ortodrómica entre dos puntos (lat, lon) en grados."""
    la1, lo1, la2, lo2 = map(np.radians, (*a, *b))
    h = (np.sin((la2 - la1) / 2) ** 2
         + np.cos(la1) * np.cos(la2) * np.sin((lo2 - lo1) / 2) ** 2)
    return 2 * 6371.0 * np.arcsin(np.sqrt(h))


def _hhmm(minutos):
    return f"{int(minutos) // 60:02d}{int(minutos) % 60:02d}"


def fpl_casillas():
    """Formulario OACI rellenado para un vuelo de distancia en planeador.

    Fuente (cap04-plan-de-vuelo-icao.qmd, «Casillas clave para planeadores»):
    matrícula sin guion, `V` y `G`, `GLID/L`, `VY/S`, `ZZZZ1030`, la ruta
    `DCT 4050N00405W 4115N00340W` y `DEP/` o `DEST/CAMPO DE SANTOS
    4035N00407W`, que es el caso «si piensas volver a él». En la casilla 19,
    tachado lo que no se lleva en R/, S/, J/ y D/, la PLB en lenguaje claro en
    N/ y, en E/, las horas de luz hasta la puesta de sol.

    El texto no da tres cifras y se derivan aquí: la duración total (casilla 16)
    sale del triángulo a la media de la tarea, redondeada a 5 minutos (169 km a
    80 km/h, 2 h 07 → 0205), y la autonomía, de la salida a la puesta de sol
    (1030 → 1930 UTC: 0900). La K0080 es una media de tarea realista; la K0120
    del texto sólo ilustra el formato.
    """
    puntos = [FPL_CAMPO, *FPL_VIRAJES, FPL_CAMPO]
    km = sum(_distancia_km(a, b) for a, b in zip(puntos, puntos[1:]))
    eet = _hhmm(5 * round(km / FPL_MEDIA * 60 / 5))
    autonomia = _hhmm((FPL_PUESTA[0] - FPL_SALIDA[0]) * 60 + FPL_PUESTA[1] - FPL_SALIDA[1])
    salida = f"{FPL_SALIDA[0]:02d}{FPL_SALIDA[1]:02d}"

    mono = "DejaVu Sans Mono"
    tinta = AZUL                      # azul bolígrafo: lo que escribe el piloto
    tachado = NARANJA

    W, H = 150, 186                   # en milímetros del ancho impreso
    fig, ax = lienzo(H / W)
    fig.subplots_adjust(0, 0, 1, 1)   # sin márgenes: una unidad, un milímetro
    ax.set_xlim(0, W)
    ax.set_ylim(0, H)

    FX0, FX1 = 1, 98                  # formulario a la izquierda; llamadas a la derecha
    L, R = 5, 52                      # columnas del formulario
    ax.add_patch(mpatches.Rectangle((FX0, 1), FX1 - FX0, H - 2, facecolor=FONDO,
                                    edgecolor=ESTRUCTURA, lw=1.0))
    ax.text((FX0 + FX1) / 2, H - 7, t("PLAN DE VUELO", "FLIGHT PLAN"), ha="center",
            va="center", fontsize=12, fontweight="bold", color=ESTRUCTURA)

    def titulo(x, y, txt):
        ax.text(x, y + 7.9, txt, fontsize=MENOR, color=ESTRUCTURA, va="bottom", ha="left")

    def casilla(x, y, w, valor="", rot=None, h=7, cuerpo=10.5):
        ax.add_patch(mpatches.Rectangle((x, y), w, h, facecolor=BLANCO,
                                        edgecolor=ESTRUCTURA, lw=0.8))
        if valor:
            ax.text(x + 1.5, y + h / 2, valor, fontsize=cuerpo, family=mono, color=tinta,
                    va="center", ha="left", fontweight="bold")
        if rot:
            titulo(x, y + h - 7, rot)

    def numero(x, y, n):
        ax.text(x, y, f"{n}", fontsize=MENOR, fontweight="bold", color=BLANCO,
                ha="center", va="center", zorder=5,
                bbox=dict(boxstyle="circle,pad=0.22", facecolor=NARANJA_TEXTO, edgecolor="none"))

    def letras(x, y, prefijo, celdas, rot):
        """Letras impresas del formulario; las tachadas, con un trazo de bolígrafo."""
        titulo(x, y, rot)
        ax.text(x, y + 3.5, prefijo, fontsize=10.5, family=mono, color=ESTRUCTURA,
                fontweight="bold", va="center")
        cx = x + 8
        for letra, tachar in celdas:
            ax.add_patch(mpatches.Rectangle((cx, y), 6.5, 7, facecolor=BLANCO,
                                            edgecolor=ESTRUCTURA, lw=0.7))
            ax.text(cx + 3.25, y + 3.5, letra, fontsize=10.5, family=mono, color=ESTRUCTURA,
                    ha="center", va="center", fontweight="bold")
            if tachar:
                ax.plot([cx + 0.6, cx + 5.9], [y + 0.6, y + 6.4], color=tachado, lw=1.8)
            cx += 7.5
        return cx

    paso = 15.3
    y = H - 24
    casilla(L, y, 36, "ECABC", t("7  IDENTIFICACIÓN", "7  IDENTIFICATION"))
    casilla(R, y, 14, "V", t("8  REGLAS", "8  RULES"))
    casilla(R + 20, y, 14, "G", t("TIPO", "TYPE"))

    y -= paso
    casilla(L, y, 36, "GLID/L", t("9  TIPO / ESTELA", "9  TYPE / WAKE"))
    casilla(R, y, 34, "VY/S", t("10  EQUIPO", "10  EQUIPMENT"))

    y -= paso
    casilla(L, y, 36, f"ZZZZ{salida}", t("13  SALIDA Y HORA", "13  DEPARTURE, TIME"))
    numero(L + 36, y + 7, 1)
    casilla(R, y, 36, f"ZZZZ{eet}", t("16  DESTINO Y EET", "16  DESTINATION, EET"))

    y -= paso
    casilla(L, y, 88, f"K{FPL_MEDIA:04d}VFR DCT 4050N00405W 4115N00340W",
            t("15  VELOCIDAD, NIVEL Y RUTA", "15  SPEED, LEVEL AND ROUTE"), cuerpo=10)
    numero(L + 23, y - 2.6, 2)
    numero(L + 64, y - 2.6, 3)

    y -= paso + 11
    casilla(L, y, 88, h=15)
    titulo(L, y + 8, t("18  OTROS DATOS", "18  OTHER INFORMATION"))
    for dy, txt in ((11, "DEP/CAMPO DE SANTOS 4035N00407W"),
                    (4, "DEST/CAMPO DE SANTOS 4035N00407W")):
        ax.text(L + 1.5, y + dy, txt, fontsize=10, family=mono, color=tinta,
                fontweight="bold", va="center")
    numero(L + 88, y + 15, 1)

    y -= 10
    ax.add_patch(mpatches.Rectangle((FX0, y), FX1 - FX0, 6.5, facecolor=MARINO,
                                    edgecolor=ESTRUCTURA, lw=0.8))
    ax.text((FX0 + FX1) / 2, y + 3.25,
            t("19  INFORMACIÓN SUPLEMENTARIA (no se transmite)",
              "19  SUPPLEMENTARY INFORMATION (not transmitted)"),
            ha="center", va="center", fontsize=MENOR, fontweight="bold", color=BLANCO)

    y -= paso
    casilla(L, y, 28, autonomia, t("E/  AUTONOMÍA", "E/  ENDURANCE"))
    numero(L + 28, y + 7, 4)
    casilla(R, y, 20, "001", t("P/  PERSONAS", "P/  PERSONS"))

    y -= paso
    letras(L, y, "R/", [("U", True), ("V", False), ("E", False)],
           t("RADIO DE EMERGENCIA", "EMERGENCY RADIO"))
    fin = letras(R, y, "S/", [("P", True), ("D", True), ("M", True), ("J", True)],
                 t("SUPERVIVENCIA", "SURVIVAL EQUIPMENT"))
    numero(fin, y + 7, 5)

    y -= paso
    letras(L, y, "J/", [("L", True), ("F", True), ("U", True), ("V", True)],
           t("CHALECOS", "JACKETS"))
    titulo(R, y, t("BOTES", "DINGHIES"))
    ax.text(R, y + 3.5, "D/", fontsize=10.5, family=mono, color=ESTRUCTURA,
            fontweight="bold", va="center")
    ax.add_patch(mpatches.Rectangle((R + 8, y), 30, 7, facecolor=BLANCO,
                                    edgecolor=ESTRUCTURA, lw=0.7))
    ax.plot([R + 8.8, R + 37.2], [y + 1.2, y + 5.8], color=tachado, lw=1.8)

    y -= paso
    casilla(L, y, 36, "WHITE", t("A/  COLOR Y MARCAS", "A/  COLOUR, MARKINGS"))
    casilla(R, y, 36, "ANA LOPEZ", t("C/  PILOTO AL MANDO", "C/  PILOT IN COMMAND"))

    y -= paso
    casilla(L, y, 88, "PLB 406 MHZ", t("N/  OBSERVACIONES", "N/  REMARKS"))
    numero(L + 88, y + 7, 6)

    # Llamadas: sólo las trampas, numeradas como en el formulario. El resto de
    # casillas las explica la lista del capítulo, y repetirlas aquí sobra.
    llamadas = [
        t("ZZZZ: el campo no tiene\nindicador OACI. El lugar\nva en la 18, con nombre\ny coordenadas.",
          "ZZZZ: the site has no\nICAO indicator. It goes\nin Item 18, with name\nand coordinates."),
        t(f"K{FPL_MEDIA:04d}: la media estimada\nde la tarea, en km/h,\npegada al nivel VFR.",
          f"K{FPL_MEDIA:04d}: the estimated\ntask average, in km/h,\nfollowed by VFR."),
        t("Puntos de viraje por\ncoordenadas: entre ellos\nno hace falta DCT.",
          "Turn points as\ncoordinates: no DCT is\nneeded between them."),
        t(f"E/ es autonomía de\ncombustible. En planeador\npuro, horas de luz hasta\nla puesta: {salida} + {autonomia}.",
          f"E/ is fuel endurance.\nIn a pure glider, hours\nof daylight to sunset:\n{salida} + {autonomia}."),
        t("Tacha lo que NO llevas:\nlo que queda es lo que\nel SAR cree que llevas.",
          "Strike out what you do\nNOT carry: what is left\nis what SAR expects."),
        t("La baliza personal (PLB),\nen lenguaje claro en N/.",
          "A personal locator\nbeacon (PLB), in plain\nlanguage in N/."),
    ]
    yy = H - 22
    for n, txt in enumerate(llamadas, start=1):
        numero(104, yy - 1.5, n)
        ax.text(108, yy, txt, fontsize=MENOR, color=TEXTO, va="top", ha="left", linespacing=1.2)
        yy -= 6 + 4.3 * txt.count("\n") + 8

    return guardar_svg(fig, destino("07-cap04-fpl-casillas.svg"), decimales=1)


FIGURAS = {
    "07-cap01-datum-momento": datum_momento,
    "07-cap01-envolvente-centrado": envolvente_centrado,
    "07-cap01-limites-cg": limites_cg,
    "07-cap02-polar-anotada": polar_anotada,
    "07-cap02-polar-peso": polar_peso,
    "07-cap02-polar-viento": polar_viento,
    "07-cap02-ias-tas-altitud": ias_tas_altitud,
    "07-cap04-fpl-casillas": fpl_casillas,
    "07-cap05-cono-alcance": cono_alcance,
    "07-cap05-metodo-tres-puntos": metodo_tres_puntos,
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
