#!/usr/bin/env python3
"""Figuras técnicas del libro 07 — Planificación y Rendimiento de Vuelo.

⚠️ **Todas las cifras salen del propio capítulo.** No hay ni un dato inventado
ni redondeado a ojo: los cuatro casos de centrado son los que el cap01 calcula,
la regla del 2 % por 300 m, la fineza 40 y el máximo planeo a 95 y 110 km/h son
los que enuncia el cap02 y los márgenes de +300 m
y +150 m son los del método de los tres puntos del cap05. Si el texto cambia una
cifra, hay que cambiarla aquí y regenerar; por eso van juntas en un solo fichero
y con la fuente anotada en cada función.

Es también la razón de dibujarlas por código y no con un generador de imágenes:
`GUIA_ILUSTRACIONES.md` reserva la IA para los diagramas conceptuales y la
prohíbe en los gráficos cuantitativos, que «se construyen desde datos
verificables». Estos cuatro lo son.

Los rótulos van en los dos idiomas, cada uno con `t(español, inglés)`: la
edición inglesa (en/) comparte las cifras y sólo cambia el texto y el formato
de los números. Al tocar un rótulo, tócalo en los dos.

Uso:
    python3 tools/figuras/07_planificacion.py [--lang en] [nombre ...]
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import matplotlib.patches as mpatches
import numpy as np

from estilo import (
    ATENCION, ESTRUCTURA, MENOR, RESISTENCIA, SEGURA, SUSTENTACION, TEXTO,
    guardar, lienzo, usar_estilo,
)

RAIZ = Path(__file__).resolve().parent.parent.parent
DESTINOS = {
    "es": RAIZ / "07-planificacion-rendimiento" / "imagenes",
    "en": RAIZ / "en" / "07-flight-performance-planning" / "imagenes",
}
IDIOMA = "es"


def t(es, en):
    """El rótulo en el idioma que se está dibujando."""
    return en if IDIOMA == "en" else es


def destino(nombre):
    return DESTINOS[IDIOMA] / nombre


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
    limite_adelante, limite_atras = 0.25, 0.38
    # Cada caso lleva su propio desplazamiento de rótulo: los cuatro puntos
    # caen en dos parejas muy juntas y, colocados todos igual, se pisan.
    casos = [
        (0.31, 350, t("piloto 85 kg", "85 kg pilot"), SEGURA, (0, 8), "center", "bottom"),
        (0.37, 325, t("piloto 60 kg", "60 kg pilot"), ATENCION, (0, -8), "center", "top"),
        (0.335, 460, t("alas con agua,\nsin lastre de cola", "wing water,\nno fin ballast"), SEGURA, (0, -9), "center", "top"),
        (0.373, 465, t("con 5 L en la cola", "with 5 L in the fin"), ATENCION, (0.003, 9), "right", "bottom"),
    ]

    fig, ax = lienzo(0.62)
    ax.set_axis_on()
    ax.set_aspect("auto")

    # El rango se dibuja abierto por arriba: el capítulo no da cifra de MTOW
    # para este planeador, y un techo sin rótulo parecería un límite más.
    y0, y1 = 300, 490
    ax.add_patch(mpatches.Rectangle(
        (limite_adelante, y0), limite_atras - limite_adelante, y1 + 34 - y0,
        facecolor=SEGURA, alpha=0.10, edgecolor=SEGURA, lw=1.6, zorder=1))
    for x, etq in ((limite_adelante, t("límite\nadelantado", "forward\nlimit")), (limite_atras, t("límite\natrasado", "aft\nlimit"))):
        ax.axvline(x, color=SEGURA, lw=1.6, zorder=2)
        ax.text(x, y1 + 4, etq, fontsize=MENOR - 1, color=SEGURA, fontweight="bold",
                ha="center", va="bottom", zorder=3,
                bbox=dict(facecolor="white", edgecolor="none", pad=1.5))

    for x, y, etq, color, (dx, dy), ha, va in casos:
        ax.plot(x, y, "o", ms=9, color=color, zorder=5)
        ax.text(x + dx, y + dy, etq, fontsize=MENOR, color=color, fontweight="bold",
                ha=ha, va=va, zorder=6)

    # Las dos parejas se unen para que se vea el sentido del movimiento.
    for a, b in ((0, 1), (2, 3)):
        ax.annotate("", xy=(casos[b][0], casos[b][1]), xytext=(casos[a][0], casos[a][1]),
                    arrowprops=dict(arrowstyle="->", color=TEXTO, lw=1.1,
                                    ls=(0, (3, 2))), zorder=4)

    ax.set_xlabel(t("posición del centro de gravedad tras el datum (m)", "centre of gravity position aft of datum (m)"))
    ax.set_ylabel(t("masa total (kg)", "total mass (kg)"))
    ax.set_xlim(0.225, 0.405)
    ax.set_ylim(y0, y1 + 34)
    ax.set_xticks([0.25, 0.28, 0.31, 0.34, 0.37, 0.40])
    ax.set_xticklabels(t(["0,25", "0,28", "0,31", "0,34", "0,37", "0,40"],
                         ["0.25", "0.28", "0.31", "0.34", "0.37", "0.40"]))
    for lado in ("top", "right"):
        ax.spines[lado].set_visible(False)

    return guardar(fig, destino("07-cap01-envolvente-centrado.png"))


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
    alturas = np.linspace(0, 4000, 200)
    tas = ias * (1 + 0.02 * alturas / 300)
    tas_isa = ias / np.sqrt((1 - 2.25577e-5 * alturas) ** 4.2559)

    fig, ax = lienzo(0.62)
    ax.set_axis_on()
    ax.set_aspect("auto")

    ax.plot(tas, alturas, lw=2.4, color=SUSTENTACION, zorder=4)
    ax.plot(tas_isa, alturas, lw=1.4, ls=(0, (4, 3)), color=SUSTENTACION, alpha=0.75, zorder=3)
    h_isa = 3100
    ax.text(float(np.interp(h_isa, alturas, tas_isa)) - 2.2, h_isa,
            t("TAS en la\natmósfera\nestándar (ISA)", "TAS in the\nstandard\natmosphere (ISA)"),
            fontsize=MENOR - 1, color=SUSTENTACION, ha="right", va="center")
    ax.axvline(ias, lw=1.6, ls=(0, (5, 4)), color=ESTRUCTURA, zorder=3)
    ax.text(ias - 1.6, 2150, t("IAS\nlo que marca\nel anemómetro", "IAS\nwhat the\nASI shows"),
            fontsize=MENOR, color=ESTRUCTURA, fontweight="bold", ha="right", va="center")
    ax.text(tas[-1] + 1.2, 2150, t("TAS\ncon la regla\ndel 2 %", "TAS\nby the\n2 % rule"),
            fontsize=MENOR, color=SUSTENTACION, fontweight="bold", ha="left", va="center")

    for h, etq, dy in ((1000, t("meseta española:\naeródromos a ~1.000 m", "Spanish meseta:\naerodromes at ~1,000 m"), -230),
                       (4000, t("techo de onda", "wave ceiling"), -230)):
        v = ias * (1 + 0.02 * h / 300)
        ax.plot([ias, v], [h, h], lw=1.2, color=ATENCION, zorder=5)
        ax.plot(v, h, "o", ms=7, color=ATENCION, zorder=6)
        ax.text(v + 0.9, h + dy, f"+{v - ias:.0f} %  {etq}", fontsize=MENOR - 1,
                color=ATENCION, fontweight="bold", ha="left", va="top")

    ax.set_xlabel(t("velocidad (km/h) para una IAS de 100 km/h", "speed (km/h) for an IAS of 100 km/h"), labelpad=8)
    ax.set_ylabel(t("altitud (m)", "altitude (m)"))
    ax.set_xlim(88, 136)
    ax.set_xticks([95, 100, 105, 110, 115, 120, 125, 130, 135])
    ax.set_ylim(0, 4300)
    for lado in ("top", "right"):
        ax.spines[lado].set_visible(False)

    return guardar(fig, destino("07-cap02-ias-tas-altitud.png"))


# --------------------------------------------------------------------------
# cap02 — La polar se desplaza con el peso
# --------------------------------------------------------------------------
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

    fig, ax = lienzo(0.62)
    ax.set_axis_on()
    ax.set_aspect("auto")

    curvas = (
        (1.0, t("en seco", "dry"), SUSTENTACION, (152, 1.78), "right"),
        (k, t("con lastre\nde agua", "with water\nballast"), RESISTENCIA, (152, 1.12), "left"),
    )
    for escala, etq, color, (xe, ye), ha in curvas:
        v = np.linspace(65 * escala, 175, 300)
        w = polar(v, escala)
        ax.plot(v, w, lw=2.4, color=color, zorder=4)
        ax.text(xe, ye, etq, fontsize=MENOR, color=color,
                fontweight="bold", ha=ha, va="center")
        # Mínimo descenso y máximo planeo de cada curva.
        vm, wm = v0 * escala, w_min * escala
        ax.plot(vm, wm, "o", ms=7, color=color, zorder=6)
        vp = v_mp * escala
        ax.plot(vp, float(polar(vp, escala)), "o", ms=7, color=color, zorder=6)

    vt = np.linspace(0, 140, 10)
    ax.plot(vt, vt / (3.6 * fineza), lw=1.3, ls=(0, (5, 4)), color=TEXTO, zorder=3)
    ax.text(40, 0.04,
            t("la misma tangente desde el origen:\nfineza 40 en los dos casos",
              "the same tangent from the origin:\nglide ratio 40 in both cases"),
            fontsize=MENOR - 1, color=TEXTO, ha="left", va="top")

    ax.annotate("", xy=(v_mp * k, float(polar(v_mp * k, k))), xytext=(v_mp, float(polar(v_mp, 1))),
                arrowprops=dict(arrowstyle="->", color=ATENCION, lw=1.3), zorder=5)
    ax.text(112, 0.42,
            t("máximo planeo:\n95 → 110 km/h", "best glide:\n95 → 110 km/h"),
            fontsize=MENOR - 1, color=ATENCION, fontweight="bold", ha="left", va="top")
    ax.annotate("", xy=(v0 * k, w_min * k), xytext=(v0, w_min),
                arrowprops=dict(arrowstyle="->", color=ATENCION, lw=1.3), zorder=5)
    ax.text(70, 0.80,
            t("el mínimo\ndescenso empeora", "minimum sink\ngets worse"),
            fontsize=MENOR - 1, color=ATENCION, fontweight="bold", ha="right", va="top")

    ax.set_xlabel(t("velocidad indicada (km/h)", "indicated airspeed (km/h)"))
    ax.set_ylabel(t("tasa de descenso (m/s)", "sink rate (m/s)"))
    ax.set_xlim(0, 180)
    ax.set_ylim(2.2, 0)              # el descenso crece hacia abajo, como en el manual
    ax.set_xticks([0, 20, 40, 60, 80, 100, 120, 140, 160, 180])
    ax.set_yticks([0, 0.5, 1.0, 1.5, 2.0])
    ax.set_yticklabels(t(["0", "0,5", "1,0", "1,5", "2,0"], ["0", "0.5", "1.0", "1.5", "2.0"]))
    for lado in ("top", "right"):
        ax.spines[lado].set_visible(False)
    return guardar(fig, destino("07-cap02-polar-peso.png"))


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
    x = np.linspace(0, tramo, 200)
    sana = 300 + 0 * x
    degradada = 300 - 150 * (x / (tramo / 2))          # 300 → 150 en el punto medio
    degradada = np.where(x <= tramo / 2, degradada, 150 - 150 * (x - tramo / 2) / (tramo / 2))

    fig, ax = lienzo(0.58)
    ax.set_axis_on()
    ax.set_aspect("auto")

    ax.axhspan(0, 300, color=ATENCION, alpha=0.08, zorder=0)
    ax.axhline(300, lw=1.4, ls=(0, (5, 4)), color=SEGURA, zorder=2)
    ax.text(0.4, 312, t("margen de llegada previsto: +300 m", "planned arrival margin: +300 m"), fontsize=MENOR,
            color=SEGURA, fontweight="bold", ha="left", va="bottom")

    ax.plot(x, sana, lw=2.6, color=SEGURA, zorder=4)
    ax.plot(x, degradada, lw=2.6, color=RESISTENCIA, zorder=4)

    for xp, etq in ((0, t("1. al iniciar\nel planeo final", "1. at the start of\nthe final glide")),
                    (tramo / 2, t("2. en el punto medio", "2. at the midpoint")),
                    (tramo - 5, t("3. a 5 km\ndel destino", "3. 5 km from\nthe destination"))):
        ax.axvline(xp, lw=1.0, ls=(0, (2, 3)), color=ESTRUCTURA, alpha=0.6, zorder=1)
        ax.text(xp + 0.25, 412, etq, fontsize=MENOR - 1, color=ESTRUCTURA,
                ha="left", va="top")
    for xp in (0, tramo / 2, tramo - 5):
        ax.plot(xp, 300, "o", ms=7, color=SEGURA, zorder=6)
        ax.plot(xp, float(np.interp(xp, x, degradada)), "o", ms=7, color=RESISTENCIA, zorder=6)

    ax.text(tramo * 0.60, 322, t("el margen aguanta:\nsigues adelante", "margin holds:\ncarry on"), fontsize=MENOR,
            color=SEGURA, fontweight="bold", ha="left", va="bottom")
    ax.text(tramo / 2 + 0.5, 150, t("+150 m y cayendo:\nbusca alternativa ya", "+150 m and falling:\nfind an alternative now"),
            fontsize=MENOR, color=RESISTENCIA, fontweight="bold", ha="left", va="bottom")

    ax.set_xlabel(t("distancia recorrida del planeo final (km)", "distance flown on the final glide (km)"), labelpad=8)
    ax.set_ylabel(t("margen de llegada previsto (m)", "planned arrival margin (m)"))
    ax.set_xlim(0, tramo)
    ax.set_ylim(-60, 420)
    ax.set_xticks([0, 5, 10, 15, 20])
    for lado in ("top", "right"):
        ax.spines[lado].set_visible(False)

    return guardar(fig, destino("07-cap05-metodo-tres-puntos.png"))


FIGURAS = {
    "07-cap01-envolvente-centrado": envolvente_centrado,
    "07-cap02-ias-tas-altitud": ias_tas_altitud,
    "07-cap02-polar-peso": polar_peso,
    "07-cap05-metodo-tres-puntos": metodo_tres_puntos,
}


def main(argv):
    global IDIOMA
    argv = list(argv[1:])
    if argv[:1] == ["--lang"]:
        IDIOMA = argv[1] if len(argv) > 1 else ""
        argv = argv[2:]
    if IDIOMA not in DESTINOS:
        raise SystemExit(f"Idioma desconocido «{IDIOMA}». Disponibles: {', '.join(DESTINOS)}")
    DESTINOS[IDIOMA].mkdir(parents=True, exist_ok=True)
    usar_estilo()
    for nombre in (argv or list(FIGURAS)):
        if nombre not in FIGURAS:
            raise SystemExit(f"No conozco «{nombre}». Disponibles: {', '.join(FIGURAS)}")
        ruta = FIGURAS[nombre]()
        print(f"✓ {ruta.name} ({ruta.stat().st_size / 1024:.0f} KB)")


if __name__ == "__main__":
    main(sys.argv)
