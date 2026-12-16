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
    tinta = SUSTENTACION              # azul bolígrafo: lo que escribe el piloto
    tachado = RESISTENCIA
    fondo_form = "#F4F7FB"

    W, H = 150, 186                   # en milímetros del ancho impreso
    fig, ax = lienzo(H / W)
    fig.subplots_adjust(0, 0, 1, 1)   # sin márgenes: una unidad, un milímetro
    ax.set_xlim(0, W)
    ax.set_ylim(0, H)

    FX0, FX1 = 1, 98                  # formulario a la izquierda; llamadas a la derecha
    L, R = 5, 52                      # columnas del formulario
    ax.add_patch(mpatches.Rectangle((FX0, 1), FX1 - FX0, H - 2, facecolor=fondo_form,
                                    edgecolor=ESTRUCTURA, lw=1.0))
    ax.text((FX0 + FX1) / 2, H - 7, t("PLAN DE VUELO", "FLIGHT PLAN"), ha="center",
            va="center", fontsize=12, fontweight="bold", color=ESTRUCTURA)

    def rotulo(x, y, txt):
        ax.text(x, y + 8, txt, fontsize=MENOR, color=ESTRUCTURA, va="bottom", ha="left")

    def casilla(x, y, w, valor="", rot=None, h=7, cuerpo=10.5):
        ax.add_patch(mpatches.Rectangle((x, y), w, h, facecolor="white",
                                        edgecolor=ESTRUCTURA, lw=0.8))
        if valor:
            ax.text(x + 1.5, y + h / 2, valor, fontsize=cuerpo, family=mono, color=tinta,
                    va="center", ha="left", fontweight="bold")
        if rot:
            rotulo(x, y + h - 7, rot)

    def numero(x, y, n):
        ax.text(x, y, f"{n}", fontsize=MENOR, fontweight="bold", color="white",
                ha="center", va="center", zorder=5,
                bbox=dict(boxstyle="circle,pad=0.22", facecolor=ATENCION, edgecolor="none"))

    def letras(x, y, prefijo, celdas, rot):
        """Letras impresas del formulario; las tachadas, con un trazo de bolígrafo."""
        rotulo(x, y, rot)
        ax.text(x, y + 3.5, prefijo, fontsize=10.5, family=mono, color=ESTRUCTURA,
                fontweight="bold", va="center")
        cx = x + 8
        for letra, tachar in celdas:
            ax.add_patch(mpatches.Rectangle((cx, y), 6.5, 7, facecolor="white",
                                            edgecolor=ESTRUCTURA, lw=0.7))
            ax.text(cx + 3.25, y + 3.5, letra, fontsize=10.5, family=mono, color=ESTRUCTURA,
                    ha="center", va="center", fontweight="bold")
            if tachar:
                ax.plot([cx + 0.6, cx + 5.9], [y + 0.6, y + 6.4], color=tachado, lw=1.8)
            cx += 7.5
        return cx

    paso = 15.5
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
    rotulo(L, y + 8, t("18  OTROS DATOS", "18  OTHER INFORMATION"))
    for dy, txt in ((11, "DEP/CAMPO DE SANTOS 4035N00407W"),
                    (4, "DEST/CAMPO DE SANTOS 4035N00407W")):
        ax.text(L + 1.5, y + dy, txt, fontsize=10, family=mono, color=tinta,
                fontweight="bold", va="center")
    numero(L + 88, y + 15, 1)

    y -= 10
    ax.add_patch(mpatches.Rectangle((FX0, y), FX1 - FX0, 6.5, facecolor="#DCE6F2",
                                    edgecolor=ESTRUCTURA, lw=0.8))
    ax.text((FX0 + FX1) / 2, y + 3.25,
            t("19  INFORMACIÓN SUPLEMENTARIA (no se transmite)",
              "19  SUPPLEMENTARY INFORMATION (not transmitted)"),
            ha="center", va="center", fontsize=MENOR, fontweight="bold", color=ESTRUCTURA)

    y -= paso
    casilla(L, y, 24, autonomia, t("E/  AUTONOMÍA", "E/  ENDURANCE"))
    numero(L + 24, y + 7, 4)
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
    rotulo(R, y, t("BOTES", "DINGHIES"))
    ax.text(R, y + 3.5, "D/", fontsize=10.5, family=mono, color=ESTRUCTURA,
            fontweight="bold", va="center")
    ax.add_patch(mpatches.Rectangle((R + 8, y), 30, 7, facecolor="white",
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

    return guardar(fig, destino("07-cap04-fpl-casillas.png"))


FIGURAS = {
    "07-cap01-envolvente-centrado": envolvente_centrado,
    "07-cap02-ias-tas-altitud": ias_tas_altitud,
    "07-cap02-polar-peso": polar_peso,
    "07-cap04-fpl-casillas": fpl_casillas,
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
