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
    python3 tools/figuras/09_navegacion.py [--lang en] [nombre ...]

Sin argumentos las genera todas; en español, en `09-navegacion/imagenes/`, y con
`--lang en`, en `en/09-navigation/imagenes/`.
"""

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import matplotlib.patches as mpatches
import numpy as np

from estilo import (
    ATENCION, CUERPO, ESTRUCTURA, MENOR, RESISTENCIA, SEGURA, SUSTENTACION,
    TEXTO, VIENTO, guardar, lienzo, usar_estilo,
)

RAIZ = Path(__file__).resolve().parent.parent.parent
DESTINOS = {
    "es": RAIZ / "09-navegacion" / "imagenes",
    "en": RAIZ / "en" / "09-navigation" / "imagenes",
}
IDIOMA = "es"


def t(es, en):
    """El rótulo en el idioma que se está dibujando."""
    return en if IDIOMA == "en" else es


def destino(nombre):
    return DESTINOS[IDIOMA] / nombre


def rumbo(grados, longitud=1.0):
    """Vector cartesiano de un rumbo en grados (0º = norte, sentido horario)."""
    r = math.radians(grados)
    return np.array([math.sin(r), math.cos(r)]) * longitud


def flecha(ax, origen, vector, color, ancho=2.2, estilo="-|>", zorder=3, **kw):
    ax.annotate(
        "", xy=tuple(np.asarray(origen) + np.asarray(vector)), xytext=tuple(origen),
        arrowprops=dict(arrowstyle=estilo, color=color, lw=ancho,
                        shrinkA=0, shrinkB=0, mutation_scale=16),
        zorder=zorder, **kw,
    )


def rotulo(ax, punto, texto, color=TEXTO, tam=MENOR, peso="normal", **kw):
    ax.text(punto[0], punto[1], texto, color=color, fontsize=tam,
            fontweight=peso, zorder=5, **kw)


# --------------------------------------------------------------------------
# cap04 — El triángulo de velocidades, acotado en km/h y en nudos
# --------------------------------------------------------------------------
def triangulo_velocidades():
    """Reemplaza la ilustración provisional `09-cap04-triangulo-viento`.

    El informe de auditoría pedía expresamente un triángulo **acotado en km/h y
    nudos**: la versión anterior no llevaba ni una cifra, y el capítulo enseña a
    calcularlas.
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

    fig, ax = lienzo(0.60)
    escala = 1 / 100.0
    origen = np.array([0.0, 0.0])
    v_tas = rumbo(th, tas * escala)
    v_wind = rumbo(viento_de + 180, v_viento * escala)
    v_gs = rumbo(tc, gs * escala)

    # Trayectoria deseada, de fondo y discontinua: es la línea sobre el suelo.
    fin = rumbo(tc, 1.02)
    ax.plot([0, fin[0]], [0, fin[1]], ls=(0, (6, 4)), lw=1.2,
            color=ESTRUCTURA, alpha=0.55, zorder=1)
    rotulo(ax, fin + np.array([0.03, 0.0]), t("trayectoria deseada", "desired track"),
           color=ESTRUCTURA, ha="left", va="center")

    flecha(ax, origen, v_tas, ESTRUCTURA, 2.6)
    flecha(ax, v_tas, v_wind, VIENTO, 2.6)
    flecha(ax, origen, v_gs, SEGURA, 2.6)

    rotulo(ax, v_tas * 0.50 + np.array([-0.02, 0.06]),
           t("rumbo y TAS", "heading and TAS")
           + f"\n{tas:.0f} km/h ({tas / 1.852:.0f} kt)",
           color=ESTRUCTURA, peso="bold", ha="center", va="bottom")
    rotulo(ax, v_tas + np.array([0.05, 0.02]),
           t("viento", "wind") + f" {viento_de:03.0f}º / {v_viento:.0f} km/h "
           f"({v_viento / 1.852:.0f} kt)",
           color=VIENTO, peso="bold", ha="left", va="bottom")
    rotulo(ax, v_gs * 0.50 + np.array([0.0, -0.06]),
           t("ruta y GS", "track and GS")
           + f"\n{gs:.0f} km/h ({gs / 1.852:.0f} kt)",
           color=SEGURA, peso="bold", ha="center", va="top")

    # El ángulo de corrección, marcado como arco entre los dos vectores.
    radio = 0.30
    arco = mpatches.Arc((0, 0), 2 * radio, 2 * radio, angle=0,
                        theta1=90 - tc, theta2=90 - th, lw=1.6,
                        color=ATENCION, zorder=4)
    ax.add_patch(arco)
    rotulo(ax, rumbo((tc + th) / 2, radio) + np.array([0.05, 0.0]),
           f"WCA {wca:.0f}º", color=ATENCION, peso="bold",
           ha="left", va="center")

    ax.text(-0.02, -0.30,
            t("El viento entra por la izquierda: el morro se mete al viento "
              f"{wca:.0f}º y la velocidad\nsuelo baja de {tas:.0f} a {gs:.0f} km/h. "
              "Los tres vectores están a la misma escala.",
              f"The wind comes from the left: the nose goes {wca:.0f}º into wind "
              f"and the ground\nspeed drops from {tas:.0f} to {gs:.0f} km/h. "
              "All three vectors are to the same scale."),
            fontsize=MENOR, color=TEXTO, ha="left", va="top")

    ax.set_xlim(-0.06, 1.55)
    ax.set_ylim(-0.46, 0.40)
    return guardar(fig, destino("09-cap04-triangulo-velocidades.png"))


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
    fig, ax = lienzo(0.52)
    salida = np.array([0.0, 0.0])
    llegada = np.array([8.0, 0.0])
    posicion = np.array([4.0, -0.62])   # 4 de 8 recorridas, desviado a la dcha.

    ax.plot([salida[0], llegada[0]], [salida[1], llegada[1]],
            ls=(0, (6, 4)), lw=1.3, color=ESTRUCTURA, alpha=0.6, zorder=1)
    ax.plot([salida[0], posicion[0]], [salida[1], posicion[1]],
            lw=2.2, color=RESISTENCIA, zorder=3)
    ax.plot([posicion[0], llegada[0]], [posicion[1], llegada[1]],
            lw=2.2, color=SEGURA, zorder=3)
    ax.plot([posicion[0], posicion[0]], [0, posicion[1]],
            lw=1.1, color=ATENCION, ls=(0, (2, 2)), zorder=2)

    for punto, txt, ha in ((salida, t("salida", "departure"), "right"),
                           (llegada, t("destino", "destination"), "left")):
        ax.plot(*punto, "o", ms=7, color=ESTRUCTURA, zorder=4)
        rotulo(ax, punto + np.array([0.18 if ha == "left" else -0.18, 0.0]),
               txt, color=ESTRUCTURA, peso="bold", ha=ha, va="center")
    ax.plot(*posicion, "o", ms=7, color=RESISTENCIA, zorder=4)
    rotulo(ax, posicion + np.array([0.0, -0.16]), t("posición real", "actual position"),
           color=RESISTENCIA, peso="bold", ha="center", va="top")

    # El rótulo del desvío, en una línea y en el hueco entre el trazo
    # discontinuo y la línea roja, lejos de la verde.
    rotulo(ax, np.array([3.88, -0.17]), t("desvío 2 NM", "2 NM off"), color=ATENCION,
           ha="right", va="center")

    # Las distancias, por encima de la ruta prevista.
    ax.annotate("", xy=(3.9, 0.17), xytext=(0.1, 0.17),
                arrowprops=dict(arrowstyle="<->", color=RESISTENCIA, lw=1.1))
    ax.annotate("", xy=(7.9, 0.17), xytext=(4.1, 0.17),
                arrowprops=dict(arrowstyle="<->", color=SEGURA, lw=1.1))
    rotulo(ax, np.array([2.0, 0.27]), t("recorrido 20 NM", "20 NM flown"), color=RESISTENCIA,
           ha="center", va="bottom")
    rotulo(ax, np.array([6.0, 0.27]), t("restante 20 NM", "20 NM to go"), color=SEGURA,
           ha="center", va="bottom")

    # Los ángulos se rotulan por debajo de su lado. Nada de arcos: el desvío va
    # exagerado en vertical (2 NM en 20 no se verían) y un arco daría a entender
    # una escala angular que la figura no tiene.
    rotulo(ax, np.array([1.15, -0.36]), t("error 6º", "error 6º"), color=RESISTENCIA,
           peso="bold", ha="center", va="top")
    rotulo(ax, np.array([6.85, -0.36]), t("cierre 6º", "closing 6º"), color=SEGURA,
           peso="bold", ha="center", va="top")

    ax.text(0.0, -1.20,
            t("Error = desvío × 60 / recorrido.  Cierre = desvío × 60 / restante.\n"
              "La corrección total es la suma: aquí 12º a la izquierda. «Doblar el "
              "error»\nsólo coincide porque se ha recorrido justo la mitad del tramo.\n"
              "El desvío va exagerado en vertical: 2 NM en 20 no se verían.",
              "Error = distance off × 60 / flown.  Closing = distance off × 60 / to go.\n"
              "The total correction is the sum: here 12º to the left. “Double the "
              "error”\nonly matches because exactly half the leg has been flown.\n"
              "The offset is exaggerated vertically: 2 NM in 20 would not show."),
            fontsize=MENOR, color=TEXTO, ha="left", va="top")

    ax.set_xlim(-1.3, 9.3)
    ax.set_ylim(-1.95, 0.65)
    return guardar(fig, destino("09-cap04-regla-1-en-60.png"))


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

    fig, ax = lienzo(0.95)
    ojal = np.array([0.0, gs])
    marca = ojal + np.array([dx, dy])
    radio_disco = 46.0

    # La regleta: un rectángulo con los arcos de velocidad (círculos con centro
    # en el cero, fuera de la figura) y las radiales de deriva que salen de él.
    x0, x1, y0, y1 = -60.0, 60.0, 30.0, 140.0
    ax.add_patch(mpatches.Rectangle((x0, y0), x1 - x0, y1 - y0, fill=True,
                                    fc="#F4F6F9", ec=ESTRUCTURA, lw=1.4,
                                    zorder=0))
    barrido = np.linspace(-math.radians(60), math.radians(60), 600)
    for v in range(40, 150, 10):
        xs, ys = v * np.sin(barrido), v * np.cos(barrido)
        dentro = (xs > x0) & (xs < x1) & (ys > y0) & (ys < y1)
        ax.plot(xs[dentro], ys[dentro], lw=1.3 if v % 50 == 0 else 0.7,
                color=ESTRUCTURA, alpha=0.55, zorder=1)
        # Cada arco se rotula donde corta el borde derecho de la regleta.
        if v > x1 and y0 < math.sqrt(v ** 2 - x1 ** 2) < y1 - 3:
            rotulo(ax, np.array([x1 - 1.0, math.sqrt(v ** 2 - x1 ** 2) + 0.8]),
                   f"{v}", tam=MENOR - 1, color=ESTRUCTURA, ha="right",
                   va="bottom")
    for d in (-20, -15, -10, -5, 5, 10, 15, 20):
        c, sn = math.cos(math.radians(d)), math.sin(math.radians(d))
        ax.plot([y0 / c * sn, y1 / c * sn], [y0, y1], lw=0.7, ls=(0, (4, 3)),
                color=ESTRUCTURA, alpha=0.5, zorder=1)
        rotulo(ax, np.array([(y1 - 7) / c * sn, y1 - 7]), f"{abs(d)}º",
               tam=MENOR - 1, color=ESTRUCTURA, ha="center", va="center",
               bbox=dict(boxstyle="square,pad=0.1", fc="#F4F6F9", ec="none"))
    ax.plot([0, 0], [y0, y1], lw=1.0, color=ESTRUCTURA, alpha=0.6, zorder=1)
    # La radial por la que pasa la marca: ahí se lee el WCA.
    ang_marca = math.degrees(math.atan2(dx, gs + dy))   # negativa: a la izquierda
    c, sn = math.cos(math.radians(ang_marca)), math.sin(math.radians(ang_marca))
    ax.plot([y0 / c * sn, (y1 - 12) / c * sn], [y0, y1 - 12], lw=1.6,
            color=ATENCION, zorder=2)

    # El disco giratorio, transparente, centrado en el ojal: trayectoria al índice.
    ax.add_patch(mpatches.Circle(ojal, radio_disco, fill=False, lw=2.0,
                                 color=ESTRUCTURA, zorder=3))
    for grados in range(0, 360, 30):
        rel_g = grados - tc
        p1 = ojal + rumbo(rel_g, radio_disco)
        p2 = ojal + rumbo(rel_g, radio_disco - 3.0)
        ax.plot([p1[0], p2[0]], [p1[1], p2[1]], lw=1.0, color=ESTRUCTURA,
                zorder=3)
        if grados != tc:
            rotulo(ax, ojal + rumbo(rel_g, radio_disco + 4.5), f"{grados:03d}",
                   tam=MENOR - 1, color=ESTRUCTURA, ha="center", va="center",
                   bbox=dict(boxstyle="square,pad=0.1", fc="#F4F6F9", ec="none"))
    ax.plot([0, 0], [gs + radio_disco, y1 + 4], lw=2.6, color=ATENCION, zorder=4)
    rotulo(ax, np.array([0.0, y1 + 5]),
           t("índice: la trayectoria", "index: the track") + f", {tc:03.0f}º", color=ATENCION, peso="bold",
           ha="center", va="bottom")

    # La marca del viento, trazada hacia arriba desde el ojal cuando la
    # dirección del viento estaba en el índice; al girar el disco, gira con él.
    ax.plot([ojal[0], marca[0]], [ojal[1], marca[1]], lw=1.6,
            color=VIENTO, zorder=5)
    ax.plot(*marca, "x", ms=11, mew=2.6, color=VIENTO, zorder=6)
    ax.annotate(t(f"marca del viento\n{viento_de:03.0f}º / {v_viento:.0f} km/h,\n"
                  f"en el arco de\nla TAS ({tas:.0f})",
                  f"wind mark\n{viento_de:03.0f}º / {v_viento:.0f} km/h,\n"
                  f"on the TAS\narc ({tas:.0f})"),
                xy=tuple(marca), xytext=(-66, marca[1]), fontsize=MENOR,
                color=VIENTO, fontweight="bold", ha="right", va="center",
                arrowprops=dict(arrowstyle="-", color=VIENTO, lw=1.0), zorder=6)
    rotulo(ax, np.array([-66, 52]), t(f"la marca cae en\nla radial de "
             f"{abs(wca):.0f}º:\nWCA {abs(wca):.0f}º a la\nizquierda",
             f"the mark falls on\nthe {abs(wca):.0f}º drift\nline: WCA "
             f"{abs(wca):.0f}º\nleft"),
           color=ATENCION, peso="bold", ha="right", va="center")
    ax.plot(*ojal, "o", ms=8, color=ESTRUCTURA, zorder=6)
    ax.annotate(t("ojal: velocidad\nsuelo", "eyelet: ground\nspeed")
                + f", {gs:.0f} km/h",
                xy=tuple(ojal), xytext=(66, 59), fontsize=MENOR,
                color=ESTRUCTURA, fontweight="bold", ha="left", va="center",
                arrowprops=dict(arrowstyle="-", color=ESTRUCTURA, lw=1.0),
                zorder=6)
    rotulo(ax, np.array([x1 + 6, y0 + 2]), t("regleta: arcos de\nvelocidad y "
             "radiales\nde deriva", "slide: speed\narcs and\ndrift lines"), tam=MENOR - 1, color=ESTRUCTURA,
           ha="left", va="bottom")

    ax.text(-112, 22,
            t(f"Datos del triángulo de velocidades: trayectoria {tc:03.0f}º, TAS "
              f"{tas:.0f} km/h, viento {viento_de:03.0f}º / {v_viento:.0f} km/h.\n"
              "1) Viento en el índice y marca de 30 hacia arriba desde el ojal.  "
              "2) Trayectoria en el índice.\n3) Regleta hasta que la marca caiga en "
              f"el arco 100.  4) Bajo el ojal, GS {gs:.0f} km/h; la marca,\n"
              f"en la radial de {abs(wca):.0f}º a la izquierda: rumbo verdadero "
              f"{tc - abs(wca):03.0f}º.",
              f"Data of the triangle of velocities: track {tc:03.0f}º, TAS "
              f"{tas:.0f} km/h, wind {viento_de:03.0f}º / {v_viento:.0f} km/h.\n"
              "1) Wind at the index and mark 30 upwards from the eyelet.  "
              "2) Track at the index.\n3) Slide until the mark falls on the "
              f"100 arc.  4) Under the eyelet, GS {gs:.0f} km/h; the mark,\n"
              f"on the {abs(wca):.0f}º left drift line: true heading "
              f"{tc - abs(wca):03.0f}º."),
            fontsize=MENOR, color=TEXTO, ha="left", va="top")

    ax.set_xlim(-114, 114)
    ax.set_ylim(-10, y1 + 14)
    return guardar(fig, destino("09-cap04-computador-cara-viento.png"))


# --------------------------------------------------------------------------
# cap01 — El minuto de latitud es una milla náutica
# --------------------------------------------------------------------------
def minuto_de_latitud():
    """De dónde sale la equivalencia que sostiene medio capítulo.

    La regla «1 minuto de latitud = 1 NM» se enuncia en todos los manuales y
    casi nunca se dibuja. Aquí se ve por qué vale sobre el meridiano y por qué
    NO vale sobre los paralelos.
    """
    fig, ax = lienzo(0.72)
    r = 1.0
    ax.add_patch(mpatches.Circle((0, 0), r, fill=False, lw=1.8,
                                 color=ESTRUCTURA, zorder=3))
    # Ecuador y eje.
    ax.plot([-r, r], [0, 0], lw=1.1, ls=(0, (5, 4)), color=ESTRUCTURA, alpha=0.6)
    rotulo(ax, np.array([r * 1.03, 0.0]), t("ecuador", "equator"), color=ESTRUCTURA,
           ha="left", va="center")
    ax.plot([0, 0], [-r * 1.12, r * 1.12], lw=1.0, ls=(0, (2, 3)),
            color=ESTRUCTURA, alpha=0.5)

    # El arco de latitud, exagerado para que se vea.
    lat0, lat1 = 38.0, 52.0
    arco = np.linspace(math.radians(lat0), math.radians(lat1), 60)
    ax.plot(r * np.cos(arco), r * np.sin(arco), lw=4.0, color=SEGURA, zorder=4,
            solid_capstyle="butt")
    for lat in (lat0, lat1):
        p = np.array([r * math.cos(math.radians(lat)), r * math.sin(math.radians(lat))])
        ax.plot([0, p[0]], [0, p[1]], lw=1.1, color=ATENCION, zorder=2)
        ax.plot(*p, "o", ms=5, color=SEGURA, zorder=5)

    medio = math.radians((lat0 + lat1) / 2)
    p_medio = np.array([r * math.cos(medio), r * math.sin(medio)])
    ax.annotate(t("1' de latitud = 1 NM", "1' of latitude = 1 NM"),
                xy=tuple(p_medio), xytext=(0.98, 1.02), fontsize=MENOR,
                color=SEGURA, fontweight="bold", ha="left", va="center",
                arrowprops=dict(arrowstyle="-", color=SEGURA, lw=1.0), zorder=6)
    ax.annotate(t("1' de ángulo\nen el centro", "1' of angle\nat the centre"),
                xy=(0.36, 0.36), xytext=(0.98, 0.42), fontsize=MENOR - 1,
                color=ATENCION, ha="left", va="center",
                arrowprops=dict(arrowstyle="-", color=ATENCION, lw=0.9),
                zorder=6)

    # Un paralelo, para el contraste.
    lat_p = math.radians(41)
    rp = r * math.cos(lat_p)
    ax.plot([-rp, rp], [r * math.sin(lat_p)] * 2, lw=1.4, color=RESISTENCIA,
            ls=(0, (4, 3)), zorder=3)
    ax.annotate(t("paralelo 41º N:\n1' de longitud = 0,75 NM",
                  "parallel 41º N:\n1' of longitude = 0.75 NM"),
                xy=(-rp * 0.55, r * math.sin(lat_p)), xytext=(-0.98, 1.02),
                fontsize=MENOR, color=RESISTENCIA, fontweight="bold",
                ha="right", va="center",
                arrowprops=dict(arrowstyle="-", color=RESISTENCIA, lw=1.0),
                zorder=6)

    ax.text(-1.72, -1.30,
            t("La milla náutica se definió como el minuto de arco de meridiano, y de ahí "
              "que\nun grado de latitud sean 60 NM. Los meridianos convergen hacia los "
              "polos,\nasí que la equivalencia no se traslada a la longitud: sobre un "
              "paralelo, un\nminuto vale menos, y tanto menos cuanto más al norte.",
              "The nautical mile was defined as the minute of arc of a meridian, hence\n"
              "a degree of latitude is 60 NM. The meridians converge towards the poles,\n"
              "so the equivalence does not carry over to longitude: along a parallel a\n"
              "minute is shorter, and the further north the shorter it gets."),
            fontsize=MENOR, color=TEXTO, ha="left", va="top")

    ax.set_xlim(-1.75, 1.75)
    ax.set_ylim(-2.05, 1.30)
    return guardar(fig, destino("09-cap01-minuto-de-latitud.png"))


# --------------------------------------------------------------------------
# cap02 — Los tres nortes y la cadena de correcciones
# --------------------------------------------------------------------------
def tres_nortes():
    """Norte verdadero, magnético y de brújula, con la cadena de signos.

    El capítulo explica variación y desvío por separado; la figura los pone
    juntos, que es como aparecen en el cálculo.
    """
    fig, ax = lienzo(0.66)
    largo = 1.0
    # ⚠️ Los ángulos van EXAGERADOS a propósito: 6º y 3º reales no se
    # distinguirían en el papel y la figura no enseñaría nada. El pie y el
    # rótulo dicen las cifras verdaderas, que es lo que el lector debe retener.
    v_verdadero, v_magnetico, v_brujula = 0.0, -24.0, -38.0

    for ang, color, etq, ha in (
        (v_verdadero, ESTRUCTURA, t("Norte verdadero\n(geográfico)", "True north\n(geographic)"), "left"),
        (v_magnetico, SUSTENTACION, t("Norte magnético", "Magnetic north"), "center"),
        (v_brujula, RESISTENCIA, t("Norte de la brújula", "Compass north"), "right"),
    ):
        v = rumbo(ang, largo)
        flecha(ax, (0, 0), v, color, 2.4)
        rotulo(ax, rumbo(ang, largo * 1.06), etq, color=color, peso="bold",
               ha=ha, va="bottom")

    # La variación se rotula a la derecha del norte verdadero y el desvío a la
    # izquierda de la flecha de la brújula: así ningún texto pisa una flecha.
    for a1, a2, radio, color, etq, punto, ha in (
        (v_magnetico, v_verdadero, 0.66, SUSTENTACION, t("variación 3º W", "variation 3º W"),
         np.array([0.06, 0.62]), "left"),
        (v_brujula, v_magnetico, 0.42, RESISTENCIA, t("desvío 2º W", "deviation 2º W"),
         rumbo((v_brujula + v_magnetico) / 2, 0.42) + np.array([-0.16, 0.0]),
         "right"),
    ):
        ax.add_patch(mpatches.Arc((0, 0), 2 * radio, 2 * radio,
                                  theta1=90 - a2, theta2=90 - a1,
                                  lw=1.8, color=color, zorder=4))
        rotulo(ax, punto, etq, color=color, peso="bold", ha=ha, va="center")

    ax.plot(0, 0, "o", ms=7, color=ESTRUCTURA, zorder=5)

    ax.text(-1.55, -0.22,
            t("Ángulos muy exagerados para que se vean. Hoy la variación en la Península "
              "es muy\npequeña: ronda 1º W en Galicia, 0º en el oeste de la Meseta\n"
              "y 2º E en Cataluña y Baleares; en Canarias, 2,5º-4,5º W. El desvío\n"
              "no suele llegar a 5º. Al Oeste, los nortes caen a la izquierda del verdadero\n"
              "y los rumbos SUMAN: verdadero 100º → magnético 103º → de brújula 105º.\n"
              "Al Este, al revés. Es la convención (W −) / (E +).",
              "Angles greatly exaggerated so that they show. Today variation in mainland Spain\n"
              "is very small: about 1º W in Galicia, 0º in the west of the meseta\n"
              "and 2º E in Catalonia and the Balearics; in the Canaries, 2.5º-4.5º W. Deviation\n"
              "is usually under 5º. Westerly, the norths fall to the left of true north\n"
              "and headings ADD: true 100º → magnetic 103º → compass 105º.\n"
              "Easterly, the reverse. This is the (W −) / (E +) convention."),
            fontsize=MENOR, color=TEXTO, ha="left", va="top")

    ax.set_xlim(-1.58, 1.58)
    ax.set_ylim(-1.15, 1.30)
    return guardar(fig, destino("09-cap02-tres-nortes.png"))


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

    fig, ax = lienzo(0.66)
    ax.add_patch(mpatches.Circle((0, 0), r_calma, fill=False, lw=1.6,
                                 ls=(0, (5, 4)), color=ESTRUCTURA, zorder=3))
    ax.add_patch(mpatches.Circle((deriva, 0), r_calma, fc=SEGURA, alpha=0.13,
                                 ec="none", zorder=1))
    ax.add_patch(mpatches.Circle((deriva, 0), r_calma, fill=False, lw=2.4,
                                 color=SEGURA, zorder=4))

    ax.plot(0, 0, "o", ms=9, color=ESTRUCTURA, zorder=6)
    ax.annotate(t("posición actual,\n1.000 m sobre el campo",
                  "present position,\n1,000 m above the field"),
                xy=(0, 0), xytext=(46, -36), fontsize=MENOR, color=ESTRUCTURA,
                fontweight="bold", ha="left", va="center",
                arrowprops=dict(arrowstyle="-", color=ESTRUCTURA, lw=1.0),
                zorder=6)
    ax.plot(deriva, 0, "+", ms=10, mew=1.8, color=SEGURA, zorder=6)

    flecha(ax, (-56, 48), (18, 0), VIENTO, 2.6)
    rotulo(ax, np.array([-36, 48]), t("viento 30 km/h", "wind 30 km/h"), color=VIENTO,
           peso="bold", ha="left", va="center")

    ax.annotate("", xy=(-r_calma + deriva, 0), xytext=(0, 0),
                arrowprops=dict(arrowstyle="<->", color=SEGURA, lw=1.3))
    ax.annotate("", xy=(r_calma + deriva, 0), xytext=(0, 0),
                arrowprops=dict(arrowstyle="<->", color=SEGURA, lw=1.3))
    ax.annotate("", xy=(0, lateral), xytext=(0, 0),
                arrowprops=dict(arrowstyle="<->", color=SEGURA, lw=1.3))
    ax.annotate(t("20 km contra\nel viento", "20 km into\nwind"), xy=(-10, 0), xytext=(-58, -18),
                fontsize=MENOR, color=SEGURA, fontweight="bold", ha="left",
                va="center",
                arrowprops=dict(arrowstyle="-", color=SEGURA, lw=1.0), zorder=6)
    ax.annotate(t("40 km a favor", "40 km downwind"), xy=(30, 0), xytext=(46, -12),
                fontsize=MENOR, color=SEGURA, fontweight="bold", ha="left",
                va="center",
                arrowprops=dict(arrowstyle="-", color=SEGURA, lw=1.0), zorder=6)
    ax.annotate(t("28,3 km\nde costado", "28.3 km\nacross\nwind"), xy=(0, lateral * 0.62), xytext=(-58, 8),
                fontsize=MENOR, color=SEGURA, fontweight="bold", ha="left",
                va="center",
                arrowprops=dict(arrowstyle="-", color=SEGURA, lw=1.0), zorder=6)
    ax.annotate(t("30 km en aire\nen calma", "30 km in\nstill air"),
                xy=(-r_calma * math.cos(math.radians(30)),
                    r_calma * math.sin(math.radians(30))),
                xytext=(-58, 30), fontsize=MENOR,
                color=ESTRUCTURA, fontweight="bold", ha="left", va="center",
                arrowprops=dict(arrowstyle="-", color=ESTRUCTURA, lw=1.0),
                zorder=6)
    ax.annotate(t("con viento: el mismo\ncírculo, 10 km a favor", "with wind: the same\ncircle, 10 km downwind"),
                xy=(deriva + r_calma * math.cos(math.radians(40)),
                    r_calma * math.sin(math.radians(40))),
                xytext=(46, 34), fontsize=MENOR, color=SEGURA,
                fontweight="bold", ha="left", va="center",
                arrowprops=dict(arrowstyle="-", color=SEGURA, lw=1.0), zorder=6)

    ax.text(-58, -52,
            t("Fineza 30 a 90 km/h de TAS: el planeo dura 20 min, y en ese tiempo el "
              "aire se\ndesplaza 10 km. El círculo conserva su radio y se corre a favor "
              "del viento:\npierdes alcance de cara y de costado, y sólo lo ganas a favor. "
              "Todavía sin\ndescontar el margen de llegada ni la fineza degradada.",
              "Glide ratio 30 at 90 km/h TAS: the glide lasts 20 min, and in that time the air\n"
              "moves 10 km. The circle keeps its radius and shifts downwind:\n"
              "you lose range into wind and across wind, and only gain it downwind. Still\n"
              "without taking off the arrival margin or degrading the glide ratio."),
            fontsize=MENOR, color=TEXTO, ha="left", va="top")

    ax.set_xlim(-58, 80)
    ax.set_ylim(-70, 56)
    return guardar(fig, destino("09-cap05-cono-de-alcance.png"))


# --------------------------------------------------------------------------
# cap05 — El error deliberado
# --------------------------------------------------------------------------
def error_deliberado():
    """Por qué conviene apuntar mal a propósito."""
    fig, ax = lienzo(0.56)
    objetivo = np.array([7.0, 1.1])
    salida = np.array([0.0, 0.0])

    # La referencia lineal que pasa por el objetivo (una carretera, un río).
    ax.plot([4.2, 9.4], [-1.5, 2.6], lw=3.0, color=ATENCION, alpha=0.55,
            zorder=1, solid_capstyle="round")
    rotulo(ax, np.array([9.0, 2.3]), t("referencia lineal\n(carretera, río, vía)", "linear feature\n(road, river, railway)"),
           color=ATENCION, ha="right", va="bottom")

    # Ruta directa: al llegar, no sabes hacia qué lado está.
    ax.plot([salida[0], objetivo[0]], [salida[1], objetivo[1]], lw=2.0,
            ls=(0, (5, 4)), color=RESISTENCIA, zorder=3)
    rotulo(ax, np.array([3.3, 0.72]), t("ruta directa: al llegar,\n¿izquierda o derecha?", "direct route: on arrival,\nleft or right?"),
           color=RESISTENCIA, peso="bold", ha="center", va="bottom")

    # Ruta con error deliberado.
    corte = np.array([5.55, -0.60])
    ax.plot([salida[0], corte[0]], [salida[1], corte[1]], lw=2.4, color=SEGURA,
            zorder=3)
    flecha(ax, corte, objetivo - corte, SEGURA, 2.4)
    rotulo(ax, np.array([2.9, -0.75]), t("error deliberado: apunta a un lado", "deliberate error:\naim to one side"),
           color=SEGURA, peso="bold", ha="center", va="top")
    rotulo(ax, np.array([7.4, -0.35]), t("y al cortar la referencia,\ngira sin dudar", "and on crossing the feature,\nturn without hesitation"),
           color=SEGURA, peso="bold", ha="left", va="center")

    ax.plot(*objetivo, "o", ms=8, color=ESTRUCTURA, zorder=5)
    rotulo(ax, objetivo + np.array([0.0, 0.18]), t("objetivo pequeño", "small target"),
           color=ESTRUCTURA, peso="bold", ha="center", va="bottom")
    ax.plot(*salida, "o", ms=8, color=ESTRUCTURA, zorder=5)
    rotulo(ax, salida + np.array([-0.15, 0.0]), t("salida", "departure"), color=ESTRUCTURA,
           peso="bold", ha="right", va="center")

    ax.text(-0.6, -2.2,
            t("Diez o quince grados de error intencionado cuestan un rodeo pequeño y\n"
              "eliminan la duda: al alcanzar la referencia sabes con certeza de qué lado\n"
              "estás. Buscar a ciegas cuesta altura, y la altura no se recupera.",
              "Ten or fifteen degrees of intentional error cost a small detour and\n"
              "remove the doubt: on reaching the feature you know for certain which side\n"
              "you are on. Searching blindly costs height, and height is not recovered."),
            fontsize=MENOR, color=TEXTO, ha="left", va="top")

    ax.set_xlim(-1.0, 10.2)
    ax.set_ylim(-3.6, 3.0)
    return guardar(fig, destino("09-cap05-error-deliberado.png"))


# --------------------------------------------------------------------------
# cap06 — La geometría de los satélites y la DOP
# --------------------------------------------------------------------------
def dilucion_precision():
    """Buena y mala geometría, con el error resultante en cifras."""
    fig, ax = lienzo(0.56)

    def escena(cx, angulos, titulo, color, dop):
        r = 2.6
        # Horizonte y bóveda.
        arco = np.linspace(0, math.pi, 80)
        ax.plot(cx + r * np.cos(arco), r * np.sin(arco), lw=1.2,
                color=ESTRUCTURA, alpha=0.45, zorder=2)
        ax.plot([cx - r, cx + r], [0, 0], lw=1.6, color=ESTRUCTURA, zorder=2)
        ax.plot(cx, 0, "o", ms=8, color=ESTRUCTURA, zorder=5)
        for a in angulos:
            p = np.array([cx + r * math.cos(math.radians(a)),
                          r * math.sin(math.radians(a))])
            ax.plot([cx, p[0]], [0, p[1]], lw=0.9, ls=(0, (2, 3)),
                    color=color, alpha=0.8, zorder=3)
            ax.plot(*p, "o", ms=8, color=color, zorder=4)
        rotulo(ax, np.array([cx, r + 0.35]), titulo, color=color, peso="bold",
               ha="center", va="bottom")
        rotulo(ax, np.array([cx, -0.45]), dop, color=color, peso="bold",
               ha="center", va="top")

    escena(-3.3, [18, 68, 112, 162], t("satélites bien repartidos", "satellites well spread"), SEGURA,
           t("DOP ≈ 1,5   →   error ≈ 4,5 m", "DOP ≈ 1.5   →   error ≈ 4.5 m"))
    escena(3.3, [58, 72, 88, 102], t("satélites agrupados", "satellites bunched"), RESISTENCIA,
           t("DOP ≈ 6   →   error ≈ 18 m", "DOP ≈ 6   →   error ≈ 18 m"))

    ax.text(-6.4, -1.35,
            t("Con el mismo receptor y el mismo error de medida sobre cada satélite (unos "
              "3 m),\nla geometría multiplica el error final. El equipo no da ninguna "
              "alarma: sigue\nfuncionando y sigue mostrando una posición.",
              "With the same receiver and the same measurement error on each satellite (about\n"
              "3 m), the geometry multiplies the final error. The equipment gives no alarm:\n"
              "it carries on working and carries on showing a position."),
            fontsize=MENOR, color=TEXTO, ha="left", va="top")

    ax.set_xlim(-6.5, 6.5)
    ax.set_ylim(-2.9, 3.6)
    return guardar(fig, destino("09-cap06-dilucion-precision.png"))


# --------------------------------------------------------------------------
# cap01 — La red de paralelos y meridianos
# --------------------------------------------------------------------------
def coordenadas():
    """Reemplaza la ilustración provisional `09-cap01-coordenadas`.

    La anterior era un placeholder sin rótulos. Ésta nombra las dos familias de
    líneas, sus orígenes (ecuador y meridiano de Greenwich) y el sentido en que
    crecen, que es lo que el lector necesita para leer unas coordenadas.
    """
    fig, ax = lienzo(0.82)
    r = 1.0
    ax.add_patch(mpatches.Circle((0, 0), r, fill=False, lw=1.8,
                                 color=ESTRUCTURA, zorder=4))

    # Paralelos: elipses cada 20º de latitud.
    for lat in range(-60, 61, 20):
        y = r * math.sin(math.radians(lat))
        ancho = 2 * r * math.cos(math.radians(lat))
        alto = ancho * 0.22
        es_ecuador = lat == 0
        ax.add_patch(mpatches.Ellipse(
            (0, y), ancho, alto, fill=False,
            lw=2.0 if es_ecuador else 0.9,
            color=SEGURA if es_ecuador else ESTRUCTURA,
            alpha=1.0 if es_ecuador else 0.40, zorder=3))

    # Meridianos: elipses verticales cada 30º de longitud. El globo se mira con
    # Greenwich de frente, así que ése es la recta vertical central (anchura 0)
    # y el de 90º coincide con el contorno.
    ax.plot([0, 0], [-r, r], lw=2.0, color=RESISTENCIA, zorder=5)
    for lon in range(30, 180, 30):
        ancho = 2 * r * abs(math.sin(math.radians(lon)))
        ax.add_patch(mpatches.Ellipse(
            (0, 0), ancho, 2 * r, fill=False, lw=0.9,
            color=ESTRUCTURA, alpha=0.40, zorder=3))

    ax.annotate(t("ecuador: latitud 0º", "equator:\nlatitude 0º"),
                xy=(-r * 0.86, 0.02), xytext=(-1.95, 0.20), fontsize=MENOR,
                color=SEGURA, fontweight="bold", ha="left", va="center",
                arrowprops=dict(arrowstyle="-", color=SEGURA, lw=1.0), zorder=6)
    ax.annotate(t("meridiano de Greenwich:\nlongitud 0º", "Greenwich meridian:\nlongitude 0º"),
                xy=(0.0, -r * 0.72), xytext=(1.02, -0.92), fontsize=MENOR,
                color=RESISTENCIA, fontweight="bold", ha="left", va="center",
                arrowprops=dict(arrowstyle="-", color=RESISTENCIA, lw=1.0),
                zorder=6)
    ax.annotate(t("paralelos: miden latitud,\nde 0º a 90º N o S", "parallels: measure latitude,\nfrom 0º to 90º N or S"),
                xy=(r * 0.62, r * 0.66), xytext=(1.10, 0.86), fontsize=MENOR,
                color=ESTRUCTURA, fontweight="bold", ha="left", va="center",
                arrowprops=dict(arrowstyle="-", color=ESTRUCTURA, lw=1.0),
                zorder=6)
    ax.annotate(t("meridianos: miden longitud,\nde 0º a 180º E o W", "meridians: measure\nlongitude, from 0º\nto 180º E or W"),
                xy=(-r * 0.50, r * 0.60), xytext=(-1.95, 0.92), fontsize=MENOR,
                color=ESTRUCTURA, fontweight="bold", ha="left", va="center",
                arrowprops=dict(arrowstyle="-", color=ESTRUCTURA, lw=1.0),
                zorder=6)

    ax.text(-1.95, -1.30,
            t("Toda posición se da con dos ángulos y siempre en el mismo orden: primero\n"
              "la latitud con su letra N o S, después la longitud con la suya E o W.\n"
              "Ejemplo: 41º 06' 30\" N   004º 33' 45\" W.",
              "Every position is given by two angles, always in the same order: first\n"
              "latitude with its letter N or S, then longitude with its E or W.\n"
              "Example: 41º 06' 30\" N   004º 33' 45\" W."),
            fontsize=MENOR, color=TEXTO, ha="left", va="top")

    ax.set_xlim(-1.98, 2.30)
    ax.set_ylim(-1.85, 1.32)
    return guardar(fig, destino("09-cap01-coordenadas.png"))


# --------------------------------------------------------------------------
# cap05 — Triangulación con dos líneas de posición
# --------------------------------------------------------------------------
def triangulacion():
    """Reemplaza la ilustración provisional `09-cap05-triangulacion`.

    Añade lo que la anterior no decía: que el ángulo de corte importa. Dos
    líneas casi paralelas dan un punto pésimo, y eso se ve mejor dibujado que
    explicado.
    """
    fig, ax = lienzo(0.56)

    def escena(cx, ang2, color, titulo, nota, semieje):
        # Dos líneas de posición que se cortan en el mismo punto.
        for ang in (0.0, ang2):
            d = rumbo(90 - ang, 2.5)
            ax.plot([cx - d[0], cx + d[0]], [-d[1], d[1]], lw=2.0,
                    color=ESTRUCTURA, alpha=0.75, zorder=3)
        # Elipse de incertidumbre: se estira cuanto más agudo es el corte.
        ax.add_patch(mpatches.Ellipse((cx, 0), semieje, 0.55, angle=ang2 / 2,
                                      color=color, alpha=0.30, zorder=4))
        ax.plot(cx, 0, "o", ms=8, color=color, zorder=6)
        rotulo(ax, np.array([cx, 2.80]), titulo, color=color, peso="bold",
               ha="center", va="bottom")
        rotulo(ax, np.array([cx, -2.80]), nota, color=color, peso="bold",
               ha="center", va="top")

    escena(-3.6, 80.0, SEGURA, t("corte casi perpendicular", "nearly perpendicular cut"),
           t("posición fiable", "reliable position"), 0.75)
    escena(3.6, 22.0, RESISTENCIA, t("corte muy agudo", "very acute cut"),
           t("posición imprecisa a lo largo de la línea", "imprecise position along the line"), 3.10)

    rotulo(ax, np.array([-6.05, 0.16]), t("carretera", "road"), color=ESTRUCTURA,
           ha="left", va="bottom", tam=MENOR - 1)
    rotulo(ax, np.array([-3.02, 1.95]), t("río", "river"), color=ESTRUCTURA,
           ha="left", va="center", tam=MENOR - 1)

    ax.text(-7.4, -3.75,
            t("Dos líneas de posición fijan un punto, pero la calidad del punto depende "
              "del\nángulo con que se cortan. Busca referencias que se crucen francamente:\n"
              "dos casi paralelas dejan la duda repartida a lo largo de varios kilómetros.",
              "Two lines of position fix a point, but the quality of the fix depends on the\n"
              "angle at which they cross. Look for features that cross cleanly: two nearly\n"
              "parallel ones leave the doubt spread over several kilometres."),
            fontsize=MENOR, color=TEXTO, ha="left", va="top")

    ax.set_xlim(-7.5, 7.5)
    ax.set_ylim(-6.1, 3.7)
    return guardar(fig, destino("09-cap05-triangulacion.png"))


FIGURAS = {
    "09-cap01-coordenadas": coordenadas,
    "09-cap01-minuto-de-latitud": minuto_de_latitud,
    "09-cap05-triangulacion": triangulacion,
    "09-cap02-tres-nortes": tres_nortes,
    "09-cap04-triangulo-velocidades": triangulo_velocidades,
    "09-cap04-regla-1-en-60": regla_1_en_60,
    "09-cap04-computador-cara-viento": computador_cara_viento,
    "09-cap05-cono-de-alcance": cono_de_alcance,
    "09-cap05-error-deliberado": error_deliberado,
    "09-cap06-dilucion-precision": dilucion_precision,
}


def main(argv):
    global IDIOMA
    argv = list(argv[1:])
    if argv[:1] == ["--lang"]:
        IDIOMA = argv[1] if len(argv) > 1 else ""
        argv = argv[2:]
    if IDIOMA not in DESTINOS:
        raise SystemExit(f"Idioma desconocido «{IDIOMA}». Disponibles: {', '.join(DESTINOS)}")
    usar_estilo()
    for nombre in (argv or list(FIGURAS)):
        if nombre not in FIGURAS:
            raise SystemExit(f"No conozco la figura «{nombre}». "
                             f"Disponibles: {', '.join(FIGURAS)}")
        ruta = FIGURAS[nombre]()
        print(f"✓ {ruta.relative_to(RAIZ)} "
              f"({ruta.stat().st_size / 1024:.0f} KB)")


if __name__ == "__main__":
    main(sys.argv)
