#!/usr/bin/env python3
"""Figuras técnicas del libro 09 — Navegación.

Se dibujan con matplotlib y no con un generador de imágenes por dos razones que
`GUIA_ILUSTRACIONES.md` deja claras: los gráficos cuantitativos se construyen
**desde los datos**, no se generan ni se retocan; y las etiquetas tienen que
decir cifras exactas, que es justo lo que una IA no garantiza.

Cada función devuelve el nombre de archivo que le corresponde. El ID de la
figura en el `.qmd` es `fig-` + ese nombre sin extensión, como manda la guía
para toda figura nueva.

Los rótulos van en los dos idiomas, cada uno con `t(español, inglés)`: la
edición inglesa (en/) comparte las cifras y sólo cambia el texto y el formato
de los números. Al tocar un rótulo, tócalo en los dos.

Uso:
    python3 tools/figuras/09_navegacion.py [--lang en] [--salida DIR] [nombre ...]

Sin argumentos las genera todas; en español, en `09-navegacion/imagenes/`, y con
`--lang en`, en `en/09-navigation/imagenes/`. Con `--salida`, en `DIR/es` o
`DIR/en`, para verlas antes de cambiar las del libro.
"""

import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import matplotlib.patches as mpatches
import numpy as np

from esquemas import disco, lienzo_pixeles, linea, pegar_arte, poligono
from estilo import (
    ACERO, ANCHO_PULGADAS, CREMA, MARINO, NARANJA, NARANJA_TEXTO, TEXTO, VERDE_AZULADO,
    guardar_svg, lienzo, usar_estilo,
)

AZUL = "#2767A8"
MAR, TIERRA = "#D9EAF2", "#9CC3AE"
LETRA, LETRA_MENOR = 11, 9.5      # Roboto Condensed

RAIZ = Path(__file__).resolve().parent.parent.parent
DESTINOS = {
    "es": RAIZ / "09-navegacion" / "imagenes",
    "en": RAIZ / "en" / "09-navigation" / "imagenes",
}
IDIOMA = "es"
COSTAS = Path(__file__).resolve().parent / "datos" / "costas.json"


def t(es, en):
    """El rótulo en el idioma que se está dibujando."""
    return en if IDIOMA == "en" else es


def destino(nombre):
    return DESTINOS[IDIOMA] / nombre


def rumbo(grados, longitud=1.0):
    """Vector cartesiano de un rumbo en grados (0º = norte, sentido horario)."""
    r = math.radians(grados)
    return np.array([math.sin(r), math.cos(r)]) * longitud


# --------------------------------------------------------------------------
# Estilo pictográfico: lienzo, trazos y globo
# --------------------------------------------------------------------------
def lienzo_datos(x0, x1, y0, y1):
    """Lienzo sin márgenes, medido en las unidades de la figura."""
    fig, ax = lienzo((y1 - y0) / (x1 - x0))
    fig.subplots_adjust(left=0, right=1, bottom=0, top=1)
    ax.set_xlim(x0, x1)
    ax.set_ylim(y0, y1)
    return fig, ax


def etiqueta(ax, punto, texto, color=MARINO, tam=LETRA, peso="bold", **kw):
    ax.text(*punto, texto, color=color, fontsize=tam, fontweight=peso,
            **{"ha": "center", "va": "center", "linespacing": 1.15, "zorder": 9, **kw})


def parrafo(ax, x, y, texto):
    etiqueta(ax, (x, y), texto, TEXTO, LETRA_MENOR + .5, "normal", ha="left", va="top", linespacing=1.3)


def maciza(ax, origen, fin, color, lw=3.0, punta=11.0, z=6):
    """Flecha de punta maciza; grosor y punta, en puntos de imprenta."""
    x0, x1 = ax.get_xlim()
    e = abs(x1 - x0) / (72 * ANCHO_PULGADAS)
    origen, fin = np.array(origen, float), np.array(fin, float)
    u = (fin - origen) / np.hypot(*(fin - origen))
    n = np.array([-u[1], u[0]]) * punta * 0.42 * e
    base = fin - u * punta * e
    linea(ax, [origen, fin - u * punta * e * 0.8], color, lw, z, solid_capstyle="butt")
    poligono(ax, [fin, base + n, base - n], color, z + .1)


def proyecta(puntos, lat0, lon0):
    """(latitud, longitud) → (x, y, z) en proyección ortográfica; z < 0 es la cara oculta."""
    lat, lon = np.radians(np.array(puntos, float)).T
    f0, lon = math.radians(lat0), lon - math.radians(lon0)
    return (np.cos(lat) * np.sin(lon),
            math.cos(f0) * np.sin(lat) - math.sin(f0) * np.cos(lat) * np.cos(lon),
            math.sin(f0) * np.sin(lat) + math.cos(f0) * np.cos(lat) * np.cos(lon))


def globo(ax, lat0, lon0, cada=15, red=0.7):
    """Globo de radio 1 visto desde (lat0, lon0), con costas y red cada `cada` grados.

    Las costas se proyectan desde sus coordenadas, no se dibujan a ojo: la línea de
    41º N tiene que cruzar España, y el ecuador, Gabón. Devuelve la función que
    lleva (latitud, longitud) al lienzo, sólo para puntos de la cara visible.
    """
    def ver(puntos):
        x, y, z = proyecta(puntos, lat0, lon0)
        return [(a, b) for a, b, c in zip(x, y, z) if c >= -1e-9]

    disco(ax, 0, 0, 1, MAR, z=1)
    costas = json.loads(COSTAS.read_text(encoding="utf-8"))
    for contorno, color in [(c, TIERRA) for c in costas["contornos"]] + [(c, MAR) for c in costas["mares"]]:
        denso = [np.linspace(a, b, max(2, int(np.hypot(*np.subtract(a, b)) // 2) + 1))[:-1]
                 for a, b in zip(contorno, contorno[1:] + contorno[:1])]
        x, y, z = proyecta(np.concatenate(denso)[:, ::-1], lat0, lon0)
        if (z > 0).sum() < 2:
            continue
        # Lo que queda detrás se lleva al contorno: así la tierra se corta en el borde.
        k = np.where(z < 0, np.maximum(np.hypot(x, y), 1e-6), 1)
        borde = np.c_[x / k, y / k]
        # Sin los puntos que en papel caen uno encima de otro: sólo darían peso.
        fino = [borde[0]]
        for punto in borde[1:]:
            if np.hypot(*(punto - fino[-1])) > 0.004:
                fino.append(punto)
        if len(fino) < 3:
            continue
        poligono(ax, fino, color, 2 if color == TIERRA else 2.1)
    for lat in range(-(89 // cada) * cada, 90, cada):
        x, y, z = proyecta([(lat, l) for l in range(-180, 181, 2)], lat0, lon0)
        ax.plot(np.where(z > 0, x, np.nan), np.where(z > 0, y, np.nan), color=ACERO, lw=red, alpha=.8, zorder=3)
    for lon in range(-180, 180, cada):
        x, y, z = proyecta([(l, lon) for l in range(-90, 91, 2)], lat0, lon0)
        ax.plot(np.where(z > 0, x, np.nan), np.where(z > 0, y, np.nan), color=ACERO, lw=red, alpha=.8, zorder=3)
    ax.add_patch(mpatches.Circle((0, 0), 1, fill=False, ec=MARINO, lw=2.6, zorder=6))
    return ver


# --------------------------------------------------------------------------
# cap04 — El triángulo de velocidades, acotado en km/h y en nudos
# --------------------------------------------------------------------------
def triangulo_velocidades():
    """El triángulo de velocidades, a escala y acotado en km/h y en nudos.

    Las cifras no se escriben: salen de la trayectoria, la TAS y el viento, que
    son los del capítulo.
    """
    tc = 90.0          # trayectoria verdadera deseada
    tas = 100.0        # km/h
    viento_de = 40.0   # el viento sopla DESDE este rumbo
    v_viento = 30.0    # km/h

    alfa = math.radians(tc - viento_de)
    cruzado = v_viento * math.sin(alfa)
    frente = v_viento * math.cos(alfa)
    wca = math.degrees(math.asin(cruzado / tas))
    th = tc - wca
    gs = tas * math.cos(math.radians(wca)) - frente

    fig, ax = lienzo_datos(-0.03, 1.40, -0.26, 0.27)
    escala = 1 / 100.0
    v_tas = rumbo(th, tas * escala)
    v_wind = rumbo(viento_de + 180, v_viento * escala)
    v_gs = rumbo(tc, gs * escala)

    # Trayectoria deseada, de fondo y discontinua: es la línea sobre el suelo.
    fin = rumbo(tc, 1.04)
    linea(ax, [(0, 0), fin], ACERO, 1.4, 1, ls=(0, (6, 4)))
    etiqueta(ax, fin + (0.025, 0), t("trayectoria deseada", "desired track"), ACERO, ha="left")

    maciza(ax, (0, 0), v_tas, MARINO)
    maciza(ax, v_tas, v_tas + v_wind, AZUL, z=5)
    maciza(ax, (0, 0), v_gs, VERDE_AZULADO)

    etiqueta(ax, v_tas * 0.50 + (-0.03, 0.045), t("rumbo y TAS", "heading and TAS")
             + f"\n{tas:.0f} km/h ({tas / 1.852:.0f} kt)", MARINO, va="bottom")
    etiqueta(ax, v_tas + (0.035, 0.0), t("viento", "wind") + f" {viento_de:03.0f}°\n{v_viento:.0f} km/h "
             f"({v_viento / 1.852:.0f} kt)", AZUL, ha="left")
    etiqueta(ax, v_gs * 0.50 + (0, -0.04), t("ruta y GS", "track and GS")
             + f"\n{gs:.0f} km/h ({gs / 1.852:.0f} kt)", VERDE_AZULADO, va="top")

    # El ángulo de corrección, marcado como arco entre los dos vectores.
    radio = 0.30
    ax.add_patch(mpatches.Arc((0, 0), 2 * radio, 2 * radio, theta1=90 - tc, theta2=90 - th,
                              lw=1.8, color=NARANJA, zorder=4))
    etiqueta(ax, rumbo((tc + th) / 2, radio) + (0.03, 0), f"WCA {wca:.0f}°", NARANJA_TEXTO, ha="left")

    parrafo(ax, 0, -0.19,
            t("El viento entra por la izquierda: el morro se mete al viento "
              f"{wca:.0f}° y la velocidad suelo\nbaja de {tas:.0f} a {gs:.0f} km/h. "
              "Los tres vectores están a la misma escala.",
              f"The wind comes from the left: the nose goes {wca:.0f}° into wind "
              f"and the ground speed\ndrops from {tas:.0f} to {gs:.0f} km/h. "
              "All three vectors are to the same scale."))
    return guardar_svg(fig, destino("09-cap04-triangulo-velocidades.svg"))


# --------------------------------------------------------------------------
# cap04 — La regla del 1 en 60 y el ángulo de cierre
# --------------------------------------------------------------------------
def regla_1_en_60():
    """El error cometido y el ángulo de cierre, que es lo que se olvida.

    La regla popular «dobla el error» sólo vale a mitad de tramo, y la figura
    lo enseña con las dos distancias marcadas por separado. El desvío va a la
    derecha de la ruta, como en el Ejercicio 4.5: volando hacia el Este, la
    derecha queda abajo.
    """
    desvio, recorrido, restante = 2, 20, 20      # NM
    error, cierre = desvio * 60 / recorrido, desvio * 60 / restante

    fig, ax = lienzo_datos(-1.48, 9.62, -3.05, 0.72)
    salida, llegada, posicion = (0.0, 0.0), (8.0, 0.0), (4.0, -0.86)
    linea(ax, [salida, llegada], ACERO, 1.5, 2, ls=(0, (6, 4)))
    linea(ax, [salida, posicion], NARANJA, 2.8, 3)
    linea(ax, [posicion, llegada], VERDE_AZULADO, 2.8, 3)
    linea(ax, [(4, -.02), posicion], MARINO, 1.4, 2, ls=(0, (2, 2)))
    for centro, color in ((salida, MARINO), (llegada, MARINO), (posicion, NARANJA)):
        disco(ax, *centro, 0.12, color, z=5)

    etiqueta(ax, (-0.22, 0), t("salida", "departure"), MARINO, ha="right")
    etiqueta(ax, (8.22, 0), t("destino", "destination"), MARINO, ha="left")
    etiqueta(ax, (4, -1.08), t("posición real", "actual position"), NARANJA_TEXTO, va="top")
    etiqueta(ax, (3.88, -0.24), t(f"desvío {desvio} NM", f"{desvio} NM off"), MARINO, ha="right")

    for x0, x1, color, tono, texto in (
            (0, 4, NARANJA, NARANJA_TEXTO, t(f"recorrido {recorrido} NM", f"{recorrido} NM flown")),
            (4, 8, VERDE_AZULADO, VERDE_AZULADO, t(f"restante {restante} NM", f"{restante} NM to go"))):
        ax.annotate("", xy=(x1 - .06, 0.26), xytext=(x0 + .06, 0.26), zorder=4,
                    arrowprops=dict(arrowstyle="<|-|>,head_length=0.45,head_width=0.2", color=color,
                                    lw=1.4, shrinkA=0, shrinkB=0))
        etiqueta(ax, ((x0 + x1) / 2, 0.36), texto, tono, va="bottom")

    # Los ángulos se rotulan por debajo de su lado. Nada de arcos: el desvío va
    # exagerado en vertical (2 NM en 20 no se verían) y un arco daría a entender
    # una escala angular que la figura no tiene.
    etiqueta(ax, (1.35, -0.50), t(f"error {error:.0f}°", f"error {error:.0f}°"), NARANJA_TEXTO, va="top")
    etiqueta(ax, (6.65, -0.50), t(f"cierre {cierre:.0f}°", f"closing {cierre:.0f}°"), VERDE_AZULADO, va="top")

    parrafo(ax, -1.38, -1.72,
            t("Error = desvío × 60 / recorrido.  Cierre = desvío × 60 / restante.\n"
              f"La corrección total es la suma: aquí {error + cierre:.0f}° a la izquierda. «Doblar el "
              "error»\nsólo coincide porque se ha recorrido justo la mitad del tramo.\n"
              "El desvío va exagerado en vertical: 2 NM en 20 no se verían.",
              "Error = distance off × 60 / flown.  Closing = distance off × 60 / to go.\n"
              f"The total correction is the sum: here {error + cierre:.0f}° to the left. “Double the "
              "error” only matches\nbecause exactly half the leg has been flown.\n"
              "The offset is exaggerated vertically: 2 NM in 20 would not show."))
    return guardar_svg(fig, destino("09-cap04-regla-1-en-60.svg"))


# --------------------------------------------------------------------------
# cap04 — La cara del viento del computador circular
# --------------------------------------------------------------------------
def computador_cara_viento():
    """La cara del viento como es de verdad: disco giratorio sobre una regleta.

    Los arcos de velocidad y las radiales de deriva pertenecen a la regleta y
    tienen su centro muy por debajo del disco, en el «cero» de velocidades: por
    eso, al deslizarla, el ojal recorre la escala y bajo él se lee la velocidad
    suelo. Método «marca arriba» (*wind-up*), el de los cinco pasos del capítulo,
    con los mismos datos que el triángulo de velocidades: TC 090º, TAS 100 km/h
    y viento 040º / 30 km/h, que dan GS 78 km/h y WCA 13º a la izquierda.
    """
    tc, tas, viento_de, v_viento = 90.0, 100.0, 40.0, 30.0
    rel = math.radians(viento_de - tc)          # el viento, girado con el disco
    dx, dy = v_viento * math.sin(rel), v_viento * math.cos(rel)
    gs = math.sqrt(tas ** 2 - dx ** 2) - dy     # la marca cae en el arco de la TAS
    wca = math.degrees(math.atan2(-dx, gs + dy))

    regleta, chica = "#E6EEF3", 9
    fig, ax = lienzo_datos(-100, 100, -5, 156)
    ojal = np.array([0.0, gs])
    marca = ojal + (dx, dy)
    radio_disco = 46.0

    # La regleta: un rectángulo con los arcos de velocidad (círculos con centro
    # en el cero, fuera de la figura) y las radiales de deriva que salen de él.
    x0, x1, y0, y1 = -60.0, 60.0, 28.0, 142.0
    ax.add_patch(mpatches.Rectangle((x0, y0), x1 - x0, y1 - y0, fc=regleta, ec=MARINO, lw=1.8, zorder=1))
    fondo = dict(boxstyle="square,pad=0.12", fc=regleta, ec="none")
    barrido = np.linspace(-math.radians(80), math.radians(80), 900)
    for v in range(30, 160, 10):
        xs, ys = v * np.sin(barrido), v * np.cos(barrido)
        dentro = (xs > x0) & (xs < x1) & (ys > y0) & (ys < y1)
        # Un arco que se sale por arriba deja dos trozos: con NaN no se unen.
        ax.plot(np.where(dentro, xs, np.nan), np.where(dentro, ys, np.nan),
                lw=1.6 if v == tas else 0.8, color=ACERO, alpha=1 if v == tas else 0.75, zorder=2)
        # Cada arco se rotula donde corta el borde derecho de la regleta.
        if x1 < v <= 140 and y0 + 4 < math.sqrt(v ** 2 - x1 ** 2) < y1 - 4:
            etiqueta(ax, (x1 - 1.5, math.sqrt(v ** 2 - x1 ** 2) + 1.0), f"{v}", MARINO, peso="normal",
                     tam=chica, ha="right", va="center", bbox=fondo)
    for d in (-20, -15, -10, -5, 5, 10, 15, 20):
        tg = math.tan(math.radians(d))
        ax.plot([y0 * tg, y1 * tg], [y0, y1], lw=0.8, ls=(0, (4, 3)), color=ACERO, alpha=0.8, zorder=2)
        etiqueta(ax, ((y1 - 6) * tg, y1 - 6), f"{abs(d)}°", MARINO, peso="normal", tam=chica, bbox=fondo)
    ax.plot([0, 0], [y0, y1], lw=1.1, color=ACERO, zorder=2)
    # La radial por la que pasa la marca: ahí se lee el WCA.
    tg = dx / (gs + dy)
    linea(ax, [(y0 * tg, y0), ((y1 - 12) * tg, y1 - 12)], NARANJA, 2.0, 3, solid_capstyle="butt")

    # El disco giratorio, transparente, centrado en el ojal: trayectoria al índice.
    ax.add_patch(mpatches.Circle(ojal, radio_disco, fill=False, lw=2.6, ec=MARINO, zorder=4))
    for grados in range(0, 360, 10):
        largo = 3.6 if grados % 30 == 0 else 1.8
        linea(ax, [ojal + rumbo(grados - tc, radio_disco), ojal + rumbo(grados - tc, radio_disco - largo)],
              MARINO, 1.3 if grados % 30 == 0 else 0.8, 4, solid_capstyle="butt")
        if grados % 30 == 0 and grados != tc:
            etiqueta(ax, ojal + rumbo(grados - tc, radio_disco - 8), f"{grados:03d}", MARINO, tam=chica,
                     bbox=dict(fondo, pad=0.1))
    linea(ax, [(0, gs + radio_disco), (0, y1 + 4)], NARANJA, 3.4, 5, solid_capstyle="butt")
    etiqueta(ax, (0, y1 + 5.5), t("índice: la trayectoria", "index: the track") + f", {tc:03.0f}°",
             NARANJA_TEXTO, va="bottom")

    # La marca del viento, trazada hacia arriba desde el ojal cuando la
    # dirección del viento estaba en el índice; al girar el disco, gira con él.
    linea(ax, [ojal, marca], AZUL, 2.2, 6)
    ax.plot(*marca, "x", ms=11, mew=3.0, color=AZUL, zorder=7)
    linea(ax, [(-63, marca[1]), marca - (3.5, 0)], AZUL, 1.2, 6)
    etiqueta(ax, (-64, marca[1]),
             t(f"marca del viento\n{viento_de:03.0f}° / {v_viento:.0f} km/h,\n"
               f"en el arco de\nla TAS ({tas:.0f})",
               f"wind mark\n{viento_de:03.0f}° / {v_viento:.0f} km/h,\n"
               f"on the TAS\narc ({tas:.0f})"), AZUL, ha="right")
    linea(ax, [(-63, 52), (52 * tg, 52)], NARANJA, 1.2, 3)
    etiqueta(ax, (-64, 52),
             t(f"la marca cae en\nla radial de {wca:.0f}°:\nWCA {wca:.0f}° a la\nizquierda",
               f"the mark falls on\nthe {wca:.0f}° drift line:\nWCA {wca:.0f}° left"),
             NARANJA_TEXTO, ha="right")
    disco(ax, *ojal, 2.6, MARINO, z=7)
    linea(ax, [ojal, (63, 62)], MARINO, 1.2, 6)
    etiqueta(ax, (64, 62), t("ojal: velocidad\nsuelo", "eyelet: ground\nspeed") + f", {gs:.0f} km/h",
             MARINO, ha="left")
    etiqueta(ax, (64, 29), t("regleta: arcos\nde velocidad\ny radiales de\nderiva", "slide: speed arcs\nand drift lines"),
             TEXTO, peso="normal", ha="left", va="bottom")

    parrafo(ax, -98, 20,
            t(f"Datos del triángulo de velocidades: trayectoria {tc:03.0f}°, TAS "
              f"{tas:.0f} km/h, viento {viento_de:03.0f}° / {v_viento:.0f} km/h.\n"
              f"1) Viento en el índice y marca de {v_viento:.0f} hacia arriba desde el ojal.  "
              "2) Trayectoria en el índice.\n3) Regleta hasta que la marca caiga en "
              f"el arco {tas:.0f}.  4) Bajo el ojal, GS {gs:.0f} km/h; la marca, en la\n"
              f"radial de {wca:.0f}° a la izquierda: rumbo verdadero {tc - wca:03.0f}°.",
              f"Data of the triangle of velocities: track {tc:03.0f}°, TAS "
              f"{tas:.0f} km/h, wind {viento_de:03.0f}° / {v_viento:.0f} km/h.\n"
              f"1) Wind at the index and mark {v_viento:.0f} upwards from the eyelet.  "
              "2) Track at the index.\n3) Slide until the mark falls on the "
              f"{tas:.0f} arc.  4) Under the eyelet, GS {gs:.0f} km/h; the mark, on the\n"
              f"{wca:.0f}° left drift line: true heading {tc - wca:03.0f}°."))
    return guardar_svg(fig, destino("09-cap04-computador-cara-viento.svg"))


# --------------------------------------------------------------------------
# cap01 — El minuto de latitud es una milla náutica
# --------------------------------------------------------------------------
def minuto_de_latitud():
    """De dónde sale la equivalencia que sostiene medio capítulo.

    La regla «1 minuto de latitud = 1 NM» se enuncia en todos los manuales y
    casi nunca se dibuja. Aquí se ve por qué vale sobre el meridiano y por qué
    NO vale sobre los paralelos.

    El globo se mira desde el ecuador: así los paralelos salen rectos, el contorno
    es un meridiano y el ángulo en el centro se lee en verdadera magnitud.
    """
    fig, ax = lienzo_datos(-1.95, 1.95, -1.70, 1.10)
    globo(ax, lat0=0, lon0=-20)
    linea(ax, [(-1, 0), (1, 0)], MARINO, 1.3, 5, ls=(0, (5, 4)))
    linea(ax, [(0, -1.07), (0, 1.07)], MARINO, 1.1, 5, ls=(0, (2, 3)))
    etiqueta(ax, (1.04, 0), t("ecuador", "equator"), MARINO, ha="left")

    # El arco de latitud, exagerado para que se vea.
    lat0, lat1 = 38.0, 52.0
    arco = np.radians(np.linspace(lat0, lat1, 40))
    linea(ax, list(zip(np.cos(arco), np.sin(arco))), VERDE_AZULADO, 5.0, 8, solid_capstyle="butt")
    for lat in np.radians((lat0, lat1)):
        linea(ax, [(0, 0), (np.cos(lat), np.sin(lat))], MARINO, 1.8, 7, halo=CREMA)
        disco(ax, np.cos(lat), np.sin(lat), 0.032, VERDE_AZULADO, z=9)
    disco(ax, 0, 0, 0.026, MARINO, z=9)

    medio = np.radians((lat0 + lat1) / 2)
    linea(ax, [(1.10, 0.92), (np.cos(medio), np.sin(medio))], VERDE_AZULADO, 1.3, 7)
    etiqueta(ax, (1.13, 0.92), t("1′ de latitud = 1 NM", "1′ of latitude = 1 NM"), VERDE_AZULADO, ha="left")
    dentro = 0.52 * np.array([np.cos(medio), np.sin(medio)])
    linea(ax, [(1.10, 0.40), dentro], MARINO, 1.3, 7, halo=CREMA)
    etiqueta(ax, (1.13, 0.40), t("1′ de ángulo en\nel centro (muy\nexagerado)", "1′ of angle at\nthe centre (greatly\nexaggerated)"),
             MARINO, ha="left")

    # Un paralelo, para el contraste.
    lat_p = math.radians(41)
    rp, yp = math.cos(lat_p), math.sin(lat_p)
    linea(ax, [(-rp, yp), (rp, yp)], NARANJA, 2.6, 6, ls=(0, (4, 2)), solid_capstyle="butt")
    linea(ax, [(-1.02, 0.86), (-rp * 0.62, yp)], NARANJA, 1.3, 6)
    etiqueta(ax, (-1.05, 0.90), t("paralelo 41° N:\n1′ de longitud\n= 0,75 NM", "parallel 41° N:\n1′ of longitude\n= 0.75 NM"),
             NARANJA_TEXTO, ha="right")

    parrafo(ax, -1.88, -1.17,
            t("La milla náutica se definió como el minuto de arco de meridiano, y de ahí que un grado\n"
              "de latitud sean 60 NM. Los meridianos convergen hacia los polos, así que la equivalencia\n"
              "no se traslada a la longitud: sobre un paralelo, un minuto vale menos, y tanto menos\n"
              "cuanto más cerca del polo.",
              "The nautical mile was defined as the minute of arc of a meridian, hence a degree of\n"
              "latitude is 60 NM. The meridians converge towards the poles, so the equivalence does not\n"
              "carry over to longitude: along a parallel a minute is shorter, and the nearer the pole,\n"
              "the shorter it gets."))
    return guardar_svg(fig, destino("09-cap01-minuto-de-latitud.svg"))


# --------------------------------------------------------------------------
# cap02 — Los tres nortes y la cadena de correcciones
# --------------------------------------------------------------------------
def tres_nortes():
    """Norte verdadero, magnético y de brújula, con la cadena de signos.

    El capítulo explica variación y desvío por separado; la figura los pone
    juntos, que es como aparecen en el cálculo.
    """
    fig, ax = lienzo_datos(-1.42, 1.42, -0.62, 1.22)
    # ⚠️ Los ángulos van EXAGERADOS a propósito: 3º y 2º reales no se
    # distinguirían en el papel y la figura no enseñaría nada. El pie y el
    # rótulo dicen las cifras verdaderas, que es lo que el lector debe retener.
    verdadero, magnetico, brujula = 0.0, -24.0, -40.0
    for ang, color, tono, nombre, ha, dx in (
            (verdadero, MARINO, MARINO, t("Norte verdadero\n(geográfico)", "True north\n(geographic)"), "left", -.03),
            (magnetico, VERDE_AZULADO, VERDE_AZULADO, t("Norte magnético", "Magnetic north"), "right", .06),
            (brujula, NARANJA, NARANJA_TEXTO, t("Norte de la brújula", "Compass north"), "right", .04)):
        maciza(ax, (0, 0), rumbo(ang, 1.0), color, lw=3.4, punta=12)
        etiqueta(ax, rumbo(ang, 1.05) + (dx, 0), nombre, tono, ha=ha, va="bottom")

    # La variación se rotula a la derecha del norte verdadero y el desvío a la
    # izquierda de la flecha de la brújula: así ningún texto pisa una flecha.
    for a1, a2, radio, color, tono, nombre, punto, ha in (
            (magnetico, verdadero, 0.66, VERDE_AZULADO, VERDE_AZULADO, t("variación 3° W", "variation 3° W"),
             (0.06, 0.62), "left"),
            (brujula, magnetico, 0.46, NARANJA, NARANJA_TEXTO, t("desvío 2° W", "deviation 2° W"),
             rumbo(brujula, 0.46) + (-0.06, 0.0), "right")):
        ax.add_patch(mpatches.Arc((0, 0), 2 * radio, 2 * radio, theta1=90 - a2, theta2=90 - a1,
                                  lw=2.0, color=color, zorder=5))
        etiqueta(ax, punto, nombre, tono, ha=ha)
    disco(ax, 0, 0, 0.04, MARINO, z=8)

    parrafo(ax, -1.36, -0.14,
            t("Ángulos muy exagerados para que se vean. Hoy la variación en la Península es muy\n"
              "pequeña: ronda 1° W en Galicia, 0° en el oeste de la Meseta y 2° E en Cataluña y\n"
              "Baleares; en Canarias, 2,5°-4,5° W. El desvío no suele llegar a 5°.\n"
              "Al Oeste, los nortes caen a la izquierda del verdadero y los rumbos SUMAN:\n"
              "verdadero 100°, magnético 103°, de brújula 105°.\n"
              "Al Este, al revés. Es la convención (W −) / (E +).",
              "Angles greatly exaggerated so that they show. Today variation in mainland Spain is\n"
              "very small: about 1° W in Galicia, 0° in the west of the meseta and 2° E in Catalonia\n"
              "and the Balearics; in the Canaries, 2.5°-4.5° W. Deviation is usually under 5°.\n"
              "Westerly, the norths fall to the left of true north and headings ADD:\n"
              "true 100°, magnetic 103°, compass 105°.\n"
              "Easterly, the reverse. This is the (W −) / (E +) convention."))
    return guardar_svg(fig, destino("09-cap02-tres-nortes.svg"))


# --------------------------------------------------------------------------
# cap02 — La tablilla de desvíos
# --------------------------------------------------------------------------
def tablilla_desvios():
    """La tablilla de un ASK 21: rejilla e impreso por código, cifras a mano calcadas.

    Va igual en los dos idiomas, porque la tablilla real está en inglés.
    """
    azul = "#D3E3EF"
    fig, ax = lienzo_pixeles((52, 86, 1722, 826))
    xs, ys = (84, 251, 483, 724, 960, 1197, 1442, 1690), (116, 251, 411, 536, 684, 795)
    for arriba, abajo in ((ys[0], ys[1]), (ys[2], ys[3])):
        poligono(ax, [(xs[0], arriba), (xs[-1], arriba), (xs[-1], abajo), (xs[0], abajo)], azul, 1)
    for y in ys[1:-1]:
        linea(ax, [(xs[0], y), (xs[-1], y)], MARINO, 1.6, 3, solid_capstyle="butt")
    for x in xs[1:-1]:
        linea(ax, [(x, ys[0]), (x, ys[4])], MARINO, 1.6, 3, solid_capstyle="butt")
    ax.add_patch(mpatches.Rectangle((xs[0], ys[0]), xs[-1] - xs[0], ys[-1] - ys[0], fill=False,
                                    ec=MARINO, lw=2.8, zorder=4))
    for fila, rumbos in ((0, ("N", "30", "60", "E", "120", "150")),
                         (2, ("S", "210", "240", "W", "300", "330"))):
        etiqueta(ax, ((xs[0] + xs[1]) / 2, (ys[fila] + ys[fila + 1]) / 2), "For", tam=15)
        etiqueta(ax, ((xs[0] + xs[1]) / 2, (ys[fila + 1] + ys[fila + 2]) / 2), "Steer", tam=15)
        for k, nombre in enumerate(rumbos, 1):
            etiqueta(ax, ((xs[k] + xs[k + 1]) / 2, (ys[fila] + ys[fila + 1]) / 2), nombre, tam=20)
    etiqueta(ax, (118, 740), "DATE", tam=18, ha="left")
    etiqueta(ax, (1336, 740), "A I R P A T H", tam=18)
    pegar_arte(ax, "09-cap02-tablilla", z=5)
    return guardar_svg(fig, destino("09-cap02-tablilla-desvios.svg"))


# --------------------------------------------------------------------------
# cap05 — El cono de alcance y su deformación por el viento
# --------------------------------------------------------------------------
def cono_de_alcance():
    """El círculo de alcance con viento: el mismo radio, desplazado a favor.

    A TAS constante el planeo dura lo mismo en cualquier dirección (h / tasa de
    descenso), y durante ese tiempo la masa de aire se mueve entera con el
    viento. Los puntos alcanzables forman, por tanto, un círculo exacto del radio
    de aire en calma, desplazado viento × tiempo. Se dibuja con las cifras del
    capítulo: fineza 30, 1.000 m de altura, TAS 90 km/h y 30 km/h de viento.
    """
    fineza, altura, tas, viento = 30, 1000, 90.0, 30.0
    r_calma = altura * fineza / 1000.0            # 30 km
    deriva = viento * r_calma / tas               # 10 km en los 20 min de planeo
    lateral = math.sqrt(r_calma ** 2 - deriva ** 2)   # 28,3 km de costado

    fig, ax = lienzo_datos(-66, 86, -62, 53)
    ax.add_patch(mpatches.Circle((deriva, 0), r_calma, fc="#D8EBE0", ec=VERDE_AZULADO, lw=2.8, zorder=2))
    ax.add_patch(mpatches.Circle((0, 0), r_calma, fill=False, lw=2.0, ls=(0, (5, 4)), ec=MARINO, zorder=3))
    for fin in ((deriva - r_calma, 0), (deriva + r_calma, 0), (0, lateral)):
        maciza(ax, (0, 0), fin, VERDE_AZULADO, 2.0, 9, 5)
    linea(ax, [(deriva - 2, 0), (deriva + 2, 0)], VERDE_AZULADO, 2.0, 5)
    linea(ax, [(deriva, -2), (deriva, 2)], VERDE_AZULADO, 2.0, 5)
    # El triángulo que explica la pérdida de costado: el radio sigue siendo de
    # 30 km, pero sale del centro desplazado, no de la posición del planeador.
    linea(ax, [(deriva, 0), (0, lateral)], VERDE_AZULADO, 1.6, 4, ls=(0, (3, 2)))
    etiqueta(ax, (7.2, 15), f"{r_calma:.0f} km", VERDE_AZULADO, ha="left")
    etiqueta(ax, (deriva / 2 + .6, -5), f"{deriva:.0f} km", VERDE_AZULADO)

    maciza(ax, (-60, 46), (-43, 46), AZUL, 3.4, 12)
    etiqueta(ax, (-40, 46), t("viento 30 km/h", "wind 30 km/h"), AZUL, ha="left")

    # Cada rótulo, con su línea hasta el punto que nombra.
    calma = r_calma * rumbo(-60)
    con_viento = np.array([deriva, 0]) + r_calma * rumbo(50)
    for x, y, ha, color, sale, llega, texto in (
            (-60, 29, "left", MARINO, (t(-37, -45), 27), calma, t("30 km en aire\nen calma", "30 km in\nstill air")),
            (-60, 9, "left", VERDE_AZULADO, (-40, 10.5), (0, 16), t("28,3 km\nde costado", "28.3 km\nacross wind")),
            (-60, -17, "left", VERDE_AZULADO, (t(-38, -44), -15), (-10, 0), t("20 km contra\nel viento", "20 km\ninto wind")),
            (47, 33, "left", VERDE_AZULADO, (45.5, 31), con_viento,
             t("con viento: el mismo\ncírculo, 10 km a favor", "with wind: the same\ncircle, 10 km downwind")),
            (47, -10, "left", VERDE_AZULADO, (45.5, -9), (29, 0), t("40 km a favor", "40 km downwind")),
            (-60, -32, "left", MARINO, (-31, -28.5), (0, 0),
             t("posición actual,\n1.000 m sobre el campo", "present position,\n1,000 m above the field"))):
        linea(ax, [sale, llega], color, 1.3, 6)
        etiqueta(ax, (x, y), texto, color, ha=ha)
    disco(ax, 0, 0, 2.2, MARINO, CREMA, 1.0, 8)

    parrafo(ax, -60, -41,
            t("Fineza 30 a 90 km/h de TAS: el planeo dura 20 min, y en ese tiempo el aire se desplaza\n"
              "10 km. El círculo conserva su radio y se corre a favor del viento: pierdes alcance de cara\n"
              "y de costado, y sólo lo ganas a favor. Todavía sin descontar el margen de llegada ni la\n"
              "fineza degradada.",
              "Glide ratio 30 at 90 km/h TAS: the glide lasts 20 min, and in that time the air moves\n"
              "10 km. The circle keeps its radius and shifts downwind: you lose range into wind and\n"
              "across wind, and only gain it downwind. Still without taking off the arrival margin or\n"
              "degrading the glide ratio."))
    return guardar_svg(fig, destino("09-cap05-cono-de-alcance.svg"))


# --------------------------------------------------------------------------
# cap05 — El error deliberado
# --------------------------------------------------------------------------
def iglesia(ax, centro, giro, e, z=6):
    """Iglesia en planta, vista desde muy arriba: cubiertas a dos aguas, ábside y torre.

    `e` es el largo de la nave; `giro`, hacia dónde mira la cabecera, en grados.
    """
    c, s = math.cos(math.radians(giro)), math.sin(math.radians(giro))

    def pon(puntos, color, sube=0.0, sombra=(0, 0)):
        q = np.array(puntos, float) * e @ np.array([[c, s], [-s, c]]) + centro + np.array(sombra) * e
        poligono(ax, q, color, z + sube)

    claro, oscuro = "#D98A5F", "#B4623B"
    arco = np.radians(np.linspace(90, -90, 16))
    abside = np.c_[.5 + .15 * np.cos(arco), .15 * np.sin(arco)]
    nave = [(-.5, .17), (.5, .17), (.5, -.17), (-.5, -.17)]
    crucero = [(.12, .38), (.40, .38), (.40, -.38), (.12, -.38)]
    torre = [(-.72, .15), (-.42, .15), (-.42, -.15), (-.72, -.15)]
    for forma in (nave, crucero, torre, abside):
        pon(forma, "#8FA58A", 0, (.09, -.09))
    pon(abside, claro, .1)
    pon([(-.5, .17), (.5, .17), (.5, 0), (-.5, 0)], claro, .2)
    pon([(-.5, 0), (.5, 0), (.5, -.17), (-.5, -.17)], oscuro, .2)
    pon([(.12, .38), (.26, .38), (.26, .14), (.12, 0)], oscuro, .3)
    pon([(.12, -.38), (.26, -.38), (.26, -.14), (.12, 0)], oscuro, .3)
    pon([(.40, .38), (.26, .38), (.26, .14), (.40, 0)], claro, .3)
    pon([(.40, -.38), (.26, -.38), (.26, -.14), (.40, 0)], claro, .3)
    cima = (-.57, 0)
    for k, color in enumerate(("#F0C3A0", "#C9774C", "#8E4A2B", "#E2A27B")):
        pon([torre[k], torre[(k + 1) % 4], cima], color, .4)


def error_deliberado():
    """Por qué conviene apuntar mal a propósito, visto desde muy arriba.

    El objetivo es una iglesia en la orilla izquierda de un río, que hace de
    referencia lineal. El punto de corte se calcula sobre el eje del río con 15°
    de error, el máximo de los «diez o quince grados» del texto.
    """
    salida, objetivo = np.array([0.0, 0.0]), np.array([6.45, 1.30])
    guia, orilla = rumbo(50), rumbo(140)          # aguas arriba, y hacia la derecha del río
    paso = np.linspace(-5.5, 5.5, 160)
    eje = (objetivo + 0.62 * orilla + paso[:, None] * guia
           + (0.17 * np.sin(paso * 1.9 + 1.3) + 0.07 * np.sin(paso * 4.3))[:, None] * orilla)
    ruta = rumbo(math.degrees(math.atan2(*objetivo)) + 15)
    lado = eje @ np.array([-ruta[1], ruta[0]])    # cambia de signo donde el río corta la ruta
    k = int(np.flatnonzero(np.diff(np.sign(lado)))[0])
    corte = eje[k] + (eje[k + 1] - eje[k]) * lado[k] / (lado[k] - lado[k + 1])

    suelo, techo = -1.95, 3.45
    fig, ax = lienzo_datos(-1.75, 10.25, -3.45, techo)
    poligono(ax, [(-1.75, suelo), (10.25, suelo), (10.25, techo), (-1.75, techo)], "#E6E2D0", 0.4)
    # Parcelas, muy claras para que se lean los rótulos, con los caminos entre ellas.
    for color, puntos in (
            ("#F3F4E7", [(-1.75, 3.45), (1.35, 3.45), (0.95, 1.75), (-1.75, 1.35)]),
            ("#F8F2E3", [(1.45, 3.45), (4.65, 3.45), (4.25, 2.15), (1.05, 1.77)]),
            ("#EEF3E5", [(4.75, 3.45), (10.25, 3.45), (10.25, 1.0), (6.9, 0.55), (4.75, 0.45), (4.35, 2.1)]),
            ("#F7F1E1", [(-1.75, 1.25), (0.95, 1.65), (1.35, -0.35), (-1.75, -0.55)]),
            ("#F0F4E8", [(1.05, 1.67), (4.25, 2.05), (4.65, 0.45), (4.4, -0.1), (1.45, -0.35)]),
            ("#F2F3E5", [(-1.75, -0.65), (1.35, -0.45), (1.6, suelo), (-1.75, suelo)]),
            ("#F8F3E5", [(1.45, -0.45), (4.4, -0.2), (5.0, suelo), (1.7, suelo)]),
            ("#F0F3E6", [(4.75, 0.35), (6.9, 0.45), (7.3, suelo), (5.1, suelo), (4.5, -0.15)]),
            ("#F7F2E2", [(7.0, 0.46), (10.25, 0.9), (10.25, suelo), (7.4, suelo)])):
        poligono(ax, puntos, color, 0.5)
    recorte = mpatches.Rectangle((-1.75, suelo), 12, techo - suelo, transform=ax.transData)
    for color, lw, z in (("#5F93B8", 13.5, 1), ("#8DBBD8", 11.0, 1.1)):
        linea(ax, eje, color, lw, z)
        ax.lines[-1].set_clip_path(recorte)
    # Arboleda de ribera, a los dos lados.
    for i, d in ((18, .42), (24, -.40), (31, .40), (36, .44), (84, .42), (91, .43),
                 (106, -.40), (112, .42), (121, .40), (127, -.42)):
        x, y = eje[i] + d * orilla
        if suelo + .15 < y < techo - .15:
            disco(ax, x + .04, y - .04, .11, "#8FA58A", z=1.2)
            disco(ax, x, y, .11, "#6E9B6B", z=1.3)
    iglesia(ax, objetivo, 40, 0.74)

    cerca = objetivo - 0.45 * rumbo(math.degrees(math.atan2(*objetivo)))
    linea(ax, [salida, cerca], NARANJA, 2.6, 3, ls=(0, (5, 3)))
    linea(ax, [salida, corte], VERDE_AZULADO, 3.2, 4, solid_capstyle="round")
    llega = (objetivo - corte) / np.hypot(*(objetivo - corte))
    maciza(ax, corte, objetivo - 0.52 * llega, VERDE_AZULADO, 3.2, 13, 5)
    disco(ax, *salida, 0.15, MARINO, CREMA, 1.0, 8)

    etiqueta(ax, (8.55, 2.95), t("referencia lineal\n(aquí, un río)", "linear feature\n(here, a river)"), "#2C5A7D", ha="right")
    etiqueta(ax, (5.95, 2.08), t("objetivo pequeño\n(una iglesia)", "small target\n(a church)"), MARINO, ha="right")
    etiqueta(ax, (2.35, 1.17), t("ruta directa: al llegar,\n¿izquierda o derecha?", "direct route: on arrival,\nleft or right?"),
             NARANJA_TEXTO)
    etiqueta(ax, (-0.25, 0), t("salida", "departure"), MARINO, ha="right")
    etiqueta(ax, (2.3, -0.72), t("error deliberado:\napunta a un lado", "deliberate error:\naim to one side"), VERDE_AZULADO)
    etiqueta(ax, (6.45, -0.35), t("y al cortar la referencia,\ngira sin dudar", "and on crossing the feature,\nturn without hesitation"),
             VERDE_AZULADO, ha="left")

    parrafo(ax, -1.5, -2.25,
            t("Diez o quince grados de error intencionado cuestan un rodeo pequeño y eliminan la\n"
              "duda: al alcanzar la referencia sabes con certeza de qué lado estás. Buscar a ciegas\n"
              "cuesta altura, y la altura no se recupera.",
              "Ten or fifteen degrees of intentional error cost a small detour and remove the doubt:\n"
              "on reaching the feature you know for certain which side you are on. Searching blindly\n"
              "costs height, and height is not recovered."))
    return guardar_svg(fig, destino("09-cap05-error-deliberado.svg"))


# --------------------------------------------------------------------------
# cap06 — La geometría de los satélites y la DOP
# --------------------------------------------------------------------------
def dilucion_precision():
    """Buena y mala geometría, con el error resultante en cifras."""
    medida = 3                                    # m de error sobre cada satélite
    fig, ax = lienzo_datos(-6.5, 6.5, -2.75, 3.45)

    def escena(cx, angulos, titulo, color, tono, dop):
        r = 2.55
        arco = np.linspace(0, math.pi, 80)
        poligono(ax, np.c_[cx + r * np.cos(arco), r * np.sin(arco)], "#D9EAF2", 1)
        linea(ax, np.c_[cx + r * np.cos(arco), r * np.sin(arco)], ACERO, 2.0, 2)
        linea(ax, [(cx - r, 0), (cx + r, 0)], MARINO, 2.8, 3)
        for a in angulos:
            p = np.array([cx, 0]) + r * rumbo(90 - a)
            linea(ax, [(cx, 0), p], color, 1.6, 3, ls=(0, (2, 2)))
            disco(ax, *p, 0.17, color, CREMA, 1.0, 5)
        disco(ax, cx, 0, 0.17, MARINO, CREMA, 1.0, 6)
        etiqueta(ax, (cx, r + 0.52), titulo, tono, LETRA + 1)
        cifra = lambda v: t(f"{v:g}".replace(".", ","), f"{v:g}")
        etiqueta(ax, (cx - 0.55, -0.55), f"DOP ≈ {cifra(dop)}", tono, ha="right")
        maciza(ax, (cx - 0.35, -0.55), (cx + 0.25, -0.55), color, 2.0, 8)
        etiqueta(ax, (cx + 0.45, -0.55), f"error ≈ {cifra(dop * medida)} m", tono, ha="left")

    escena(-3.25, [18, 68, 112, 162], t("satélites bien repartidos", "satellites well spread"),
           VERDE_AZULADO, VERDE_AZULADO, 1.5)
    escena(3.25, [58, 72, 88, 102], t("satélites agrupados", "satellites bunched"),
           NARANJA, NARANJA_TEXTO, 6)

    parrafo(ax, -5.8, -1.15,
            t(f"Con el mismo receptor y el mismo error de medida sobre cada satélite (unos {medida} m), la\n"
              "geometría multiplica el error final. El equipo no da ninguna alarma: sigue funcionando y\n"
              "sigue mostrando una posición.",
              f"With the same receiver and the same measurement error on each satellite (about {medida} m),\n"
              "the geometry multiplies the final error. The equipment gives no alarm: it carries on\n"
              "working and carries on showing a position."))
    return guardar_svg(fig, destino("09-cap06-dilucion-precision.svg"))


# --------------------------------------------------------------------------
# cap01 — La red de paralelos y meridianos
# --------------------------------------------------------------------------
def coordenadas():
    """La red de paralelos y meridianos sobre el globo.

    Nombra las dos familias de líneas, sus orígenes (ecuador y meridiano de
    Greenwich) y el sentido en que crecen, que es lo que el lector necesita para
    leer unas coordenadas. El globo se mira desde 15º N, con Greenwich de frente.
    """
    fig, ax = lienzo_datos(-1.95, 1.95, -1.52, 1.06)
    ver = globo(ax, lat0=15, lon0=0, cada=20, red=0.9)
    linea(ax, ver([(0, lon) for lon in range(-90, 91, 2)]), VERDE_AZULADO, 3.0, 6)
    linea(ax, ver([(lat, 0) for lat in range(-75, 91, 2)]), NARANJA, 3.0, 7)

    # Cada rótulo señala una línea que se ve entera en ese punto.
    for sitio, donde, nombre, color, tono, ha in (
            ((50, -40), (-1.12, 0.80), t("meridianos: miden\nlongitud, de 0° a\n180° E o W", "meridians: measure\nlongitude, from 0°\nto 180° E or W"),
             MARINO, MARINO, "right"),
            ((40, 50), (1.12, 0.80), t("paralelos: miden\nlatitud, de 0° a\n90° N o S", "parallels: measure\nlatitude, from 0°\nto 90° N or S"),
             MARINO, MARINO, "left"),
            ((0, -60), (-1.12, -0.30), t("ecuador:\nlatitud 0°", "equator:\nlatitude 0°"),
             VERDE_AZULADO, VERDE_AZULADO, "right"),
            ((-40, 0), (1.12, -0.72), t("meridiano de\nGreenwich:\nlongitud 0°", "Greenwich\nmeridian:\nlongitude 0°"),
             NARANJA, NARANJA_TEXTO, "left")):
        p = ver([sitio])[0]
        linea(ax, [donde, p], color, 1.3, 8, halo=CREMA)
        disco(ax, *p, 0.035, color, borde=CREMA, lw=1.0, z=9)
        etiqueta(ax, (donde[0] + (-.03 if ha == "right" else .03), donde[1]), nombre, tono, ha=ha)

    parrafo(ax, -1.88, -1.13,
            t("Toda posición se da con dos ángulos y siempre en el mismo orden: primero la latitud con\n"
              "su letra N o S, después la longitud con la suya E o W.\n"
              "Ejemplo: 41° 06′ 30″ N   004° 33′ 45″ W.",
              "Every position is given by two angles, always in the same order: first latitude with its\n"
              "letter N or S, then longitude with its E or W.\n"
              "Example: 41° 06′ 30″ N   004° 33′ 45″ W."))
    return guardar_svg(fig, destino("09-cap01-coordenadas.svg"))


# --------------------------------------------------------------------------
# cap05 — Triangulación con dos líneas de posición
# --------------------------------------------------------------------------
def triangulacion():
    """El ángulo de corte decide la calidad del punto.

    La elipse de incertidumbre se calcula: con el mismo error en las dos líneas,
    sus semiejes valen σ/(√2·sen(θ/2)) y σ/(√2·cos(θ/2)), con el largo sobre la
    bisectriz del ángulo agudo θ.
    """
    sigma = 0.44
    fig, ax = lienzo_datos(-7.5, 7.5, -5.1, 3.5)

    def escena(cx, corte, color, tono, relleno, titulo, nota):
        for ang in (0.0, corte):
            d = rumbo(90 - ang, 2.5)
            linea(ax, [(cx - d[0], -d[1]), (cx + d[0], d[1])], ACERO, 3.0, 3)
        medio = math.radians(corte / 2)
        ax.add_patch(mpatches.Ellipse((cx, 0), math.sqrt(2) * sigma / math.sin(medio),
                                      math.sqrt(2) * sigma / math.cos(medio), angle=corte / 2,
                                      fc=relleno, ec=color, lw=1.4, zorder=2))
        disco(ax, cx, 0, 0.19, color, CREMA, 1.0, 6)
        etiqueta(ax, (cx, 3.05), titulo, tono, LETRA + 1)
        etiqueta(ax, (cx, -2.95), nota, tono)

    escena(-3.65, 80.0, VERDE_AZULADO, VERDE_AZULADO, "#BFDDCF", t("corte casi perpendicular", "nearly perpendicular cut"),
           t("posición fiable", "reliable position"))
    escena(3.65, 22.0, NARANJA, NARANJA_TEXTO, "#F8CFAE", t("corte muy agudo", "very acute cut"),
           t("posición imprecisa a lo largo de la línea", "imprecise position along the line"))
    etiqueta(ax, (-6.15, 0.32), t("carretera", "road"), ACERO, LETRA_MENOR + .5, ha="left")
    etiqueta(ax, (-3.05, 1.95), t("río", "river"), ACERO, LETRA_MENOR + .5, ha="left")

    parrafo(ax, -6.9, -3.6,
            t("Dos líneas de posición fijan un punto, pero la calidad del punto depende del ángulo con\n"
              "que se cortan. Busca referencias que se crucen francamente: dos casi paralelas dejan la\n"
              "duda repartida a lo largo de varios kilómetros.",
              "Two lines of position fix a point, but the quality of the fix depends on the angle at which\n"
              "they cross. Look for features that cross cleanly: two nearly parallel ones leave the doubt\n"
              "spread over several kilometres."))
    return guardar_svg(fig, destino("09-cap05-triangulacion.svg"))


FIGURAS = {
    "09-cap01-coordenadas": coordenadas,
    "09-cap01-minuto-de-latitud": minuto_de_latitud,
    "09-cap02-tres-nortes": tres_nortes,
    "09-cap02-tablilla-desvios": tablilla_desvios,
    "09-cap04-triangulo-velocidades": triangulo_velocidades,
    "09-cap04-regla-1-en-60": regla_1_en_60,
    "09-cap04-computador-cara-viento": computador_cara_viento,
    "09-cap05-cono-de-alcance": cono_de_alcance,
    "09-cap05-error-deliberado": error_deliberado,
    "09-cap05-triangulacion": triangulacion,
    "09-cap06-dilucion-precision": dilucion_precision,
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
    usar_estilo(CREMA, MARINO, "Roboto Condensed")
    for nombre in (argv or list(FIGURAS)):
        if nombre not in FIGURAS:
            raise SystemExit(f"No conozco la figura «{nombre}». "
                             f"Disponibles: {', '.join(FIGURAS)}")
        ruta = FIGURAS[nombre]()
        print(f"✓ {ruta.name} ({ruta.stat().st_size / 1024:.0f} KB)")


if __name__ == "__main__":
    main(sys.argv)
