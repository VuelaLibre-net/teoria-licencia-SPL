"""Siluetas vectoriales del estilo pictográfico.

Cada pieza se define una vez, en coordenadas propias, y se coloca con posición,
tamaño y giro. Así el mismo planeador es el mismo en todas las figuras.

Los trazados usan la sintaxis de `d` de SVG, con el eje Y **hacia arriba**, como
en matplotlib.
"""

import matplotlib.patches as mpatches
import numpy as np
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.svgLib.path import parse_path
from matplotlib.path import Path
from matplotlib.transforms import Affine2D

from estilo import ACERO, AZUL_CLARO, CREMA, MARINO, PIZARRA, VERDE_AZULADO


def trazado(d):
    """Convierte el atributo `d` de un trazado SVG en un `Path` de matplotlib."""
    pluma = DecomposingRecordingPen({})
    parse_path(d, pluma)
    puntos, codigos = [], []
    for orden, args in pluma.value:
        if orden == "closePath":
            puntos.append((0, 0))
            codigos.append(Path.CLOSEPOLY)
        elif orden != "endPath":
            codigo = {"moveTo": Path.MOVETO, "lineTo": Path.LINETO,
                      "qCurveTo": Path.CURVE3, "curveTo": Path.CURVE4}[orden]
            puntos.extend(args)
            codigos.extend([codigo] * len(args))
    return Path(puntos, codigos)


def poner(ax, d, x, y, tam, giro=0, relleno=MARINO, borde="none", lw=0, z=6, espejo=False):
    """Coloca un trazado: `tam` es lo que mide su unidad, `giro` va en grados
    en sentido antihorario y `espejo` lo invierte de izquierda a derecha."""
    camino = trazado(d) if isinstance(d, str) else d
    t = Affine2D().scale(-tam if espejo else tam, tam).rotate_deg(giro).translate(x, y)
    ax.add_patch(mpatches.PathPatch(t.transform_path(camino), facecolor=relleno,
                                    edgecolor=borde, lw=lw, joinstyle="round", zorder=z))


# --------------------------------------------------------------------------
# Planeadores. La unidad es la longitud del fuselaje.
# --------------------------------------------------------------------------
# En planta, con el morro hacia arriba. La envergadura es el doble del largo: un
# velero de 15 m mide unos 7 m, y acortarle las alas lo convierte en una avioneta.
_PLANTA_FUSELAJE = ("M0 .5 C.03 .49 .05 .42 .05 .33 C.05 .22 .036 .12 .028 .03 "
                    "L.013 -.46 C.012 -.49 -.012 -.49 -.013 -.46 L-.028 .03 "
                    "C-.036 .12 -.05 .22 -.05 .33 C-.05 .42 -.03 .49 0 .5 Z")
_PLANTA_ALAS = ("M0 .185 L.55 .16 L.93 .115 C.98 .108 1 .09 1 .078 L.55 .058 L0 .035 "
                "L-.55 .058 L-1 .078 C-1 .09 -.98 .108 -.93 .115 L-.55 .16 Z")
_PLANTA_COLA = ("M0 -.395 L.17 -.415 C.19 -.42 .19 -.455 .175 -.458 L0 -.475 "
                "L-.175 -.458 C-.19 -.455 -.19 -.42 -.17 -.415 Z")
_PLANTA_CABINA = "M0 .43 C.022 .42 .031 .37 .031 .32 C.031 .27 .02 .235 0 .23 C-.02 .235 -.031 .27 -.031 .32 C-.031 .37 -.022 .42 0 .43 Z"

# De perfil, con el morro a la izquierda y cola en T.
_PERFIL = ("M-.5 -.012 C-.485 .02 -.43 .05 -.37 .068 C-.3 .088 -.22 .086 -.15 .062 "
           "L-.04 .036 L.385 .018 L.43 .165 L.405 .172 L.405 .19 L.555 .19 L.55 .172 "
           "L.51 .165 L.5 -.004 L.03 -.022 C-.08 -.05 -.2 -.066 -.3 -.062 "
           "C-.4 -.058 -.48 -.045 -.5 -.012 Z")
_PERFIL_CABINA = "M-.425 .038 C-.38 .064 -.32 .076 -.27 .074 C-.23 .072 -.2 .062 -.175 .048 L-.2 .022 L-.41 .022 Z"
_PERFIL_ALA = "M-.2 .034 C-.19 .052 -.13 .052 .0 .03 C-.08 .022 -.17 .018 -.2 .034 Z"

# En perspectiva, visto desde arriba y con el morro hacia abajo a la derecha.
_PERSPECTIVA_ALAS = ("M-.5 -.155 L-.485 -.13 L-.02 .045 L.48 .2 C.5 .205 .505 .195 .49 .185 "
                     "L.06 -.02 Z")
_PERSPECTIVA_FUSELAJE = ("M-.155 .15 L-.13 .04 C-.08 .01 .0 -.04 .06 -.085 "
                         "C.09 -.1 .115 -.105 .118 -.095 C.12 -.06 .09 -.015 .05 .012 "
                         "C.02 .03 -.04 .04 -.105 .062 L-.125 .15 Z")
_PERSPECTIVA_COLA = "M-.255 .115 L-.25 .13 L-.02 .205 L-.012 .19 Z"
_PERSPECTIVA_CABINA = "M.03 .005 C.055 -.005 .085 -.035 .1 -.07 C.07 -.06 .035 -.035 .012 -.012 Z"


def planeador_planta(ax, x, y, largo, rumbo=0, color=MARINO, cabina=CREMA, z=6):
    """Planeador visto desde arriba. `rumbo` en grados, en sentido horario
    desde el norte (arriba), como en una carta."""
    for d in (_PLANTA_ALAS, _PLANTA_COLA, _PLANTA_FUSELAJE):
        poner(ax, d, x, y, largo, giro=-rumbo, relleno=color, z=z)
    poner(ax, _PLANTA_CABINA, x, y, largo, giro=-rumbo, relleno=cabina, z=z + 0.1)


def planeador_perfil(ax, x, y, largo, color=MARINO, cabina=CREMA, z=6, espejo=False):
    """Planeador de perfil, con el morro a la izquierda (o a la derecha, en espejo)."""
    poner(ax, _PERFIL, x, y, largo, relleno=color, z=z, espejo=espejo)
    poner(ax, _PERFIL_CABINA, x, y, largo, relleno=cabina, z=z + 0.1, espejo=espejo)
    poner(ax, _PERFIL_ALA, x, y, largo, relleno=color, borde=cabina, lw=0.5,
          z=z + 0.2, espejo=espejo)


def planeador_perspectiva(ax, x, y, envergadura, color=MARINO, cabina=CREMA, z=6):
    """Planeador en perspectiva; la unidad es aquí la envergadura."""
    for d in (_PERSPECTIVA_COLA, _PERSPECTIVA_ALAS, _PERSPECTIVA_FUSELAJE):
        poner(ax, d, x, y, envergadura, relleno=color, z=z)
    poner(ax, _PERSPECTIVA_CABINA, x, y, envergadura, relleno=cabina, z=z + 0.1)


# --------------------------------------------------------------------------
# Entorno
# --------------------------------------------------------------------------
_NUBE = ("M-.82 -.38 C-1.08 -.38 -1.1 -.02 -.84 .02 C-.86 .3 -.56 .42 -.38 .28 "
         "C-.28 .62 .24 .64 .36 .26 C.58 .4 .82 .22 .78 .0 C1.08 -.02 1.06 -.38 .8 -.38 Z")


def nube(ax, x, y, s, color=PIZARRA, z=3):
    """Nube plana de base recta; mide unas dos veces `s` de ancho."""
    poner(ax, _NUBE, x, y, s, relleno=color, z=z)


def flecha_curva(ax, puntos, color, lw=2.2, z=5, punta=1.5):
    """Trayectoria suave con punta. `puntos` son los de una curva de Bézier
    cúbica encadenada: inicio y, por tramo, dos controles y el final."""
    puntos = np.array(puntos, dtype=float)
    fin, tangente = puntos[-1].copy(), puntos[-1] - puntos[-2]
    tangente = tangente / np.hypot(*tangente)
    normal = np.array([-tangente[1], tangente[0]])
    puntos[-1] = fin - tangente * punta * 0.8     # la línea acaba dentro de la punta
    codigos = [Path.MOVETO] + [Path.CURVE4] * (len(puntos) - 1)
    ax.add_patch(mpatches.PathPatch(Path(puntos, codigos), fill=False, edgecolor=color,
                                    lw=lw, capstyle="butt", zorder=z))
    base = fin - tangente * punta
    ax.add_patch(mpatches.Polygon(
        [fin, base + normal * punta * 0.5, base - normal * punta * 0.5],
        closed=True, facecolor=color, edgecolor="none", zorder=z + 0.1))


def flecha_recta(ax, origen, fin, color, lw=2.2, z=5, punta=1.5):
    """Flecha recta con la misma punta que `flecha_curva`."""
    o, f = np.array(origen, float), np.array(fin, float)
    flecha_curva(ax, [o, o + (f - o) / 3, o + (f - o) * 2 / 3, f], color, lw, z, punta)


def flecha_hueca(ax, origen, fin, ancho=1.6, color=ACERO, relleno=CREMA, lw=1.6, z=5):
    """El viento: flecha de contorno, para que no se tome por una trayectoria."""
    (x0, y0), (x1, y1) = origen, fin
    ax.add_patch(mpatches.FancyArrow(
        x0, y0, x1 - x0, y1 - y0, width=ancho, head_width=ancho * 2.4,
        head_length=ancho * 2, length_includes_head=True, facecolor=relleno,
        edgecolor=color, lw=lw, joinstyle="round", zorder=z))


# Visto de frente (o por detrás), con cola en T. La unidad es la envergadura.
_FRENTE_ALAS = "M-.5 .04 L-.05 .006 L.05 .006 L.5 .04 L.5 .03 L.05 -.018 L-.05 -.018 L-.5 .03 Z"
_FRENTE_COLA = "M-.1 .15 L.1 .15 L.1 .138 L.012 .134 L.012 .02 L-.012 .02 L-.012 .134 L-.1 .138 Z"


def planeador_frente(ax, x, y, envergadura, giro=0, color=MARINO, z=6):
    """Planeador que se aleja o se acerca: ala, fuselaje de canto y cola en T."""
    for d in (_FRENTE_ALAS, _FRENTE_COLA):
        poner(ax, d, x, y, envergadura, giro=giro, relleno=color, z=z)
    ax.add_patch(mpatches.Ellipse((x, y), envergadura * 0.075, envergadura * 0.095,
                                  angle=giro, facecolor=color, edgecolor="none", zorder=z))


# Avión comercial de perfil, con el morro a la derecha. La unidad es su longitud.
_AVION = ("M.5 -.004 C.49 .03 .44 .056 .38 .058 L-.27 .058 L-.385 .215 L-.46 .215 L-.425 .052 "
          "L-.5 .034 C-.42 -.012 -.3 -.046 -.2 -.05 L.38 -.05 C.45 -.048 .5 -.032 .5 -.004 Z")
_AVION_ALA = "M.1 -.018 L-.07 -.018 L-.27 -.125 L-.2 -.128 Z"
_AVION_ESTAB = "M-.33 .03 L-.42 .03 L-.545 -.004 L-.49 -.008 Z"
_AVION_MOTOR = "M-.08 -.055 L.045 -.055 C.065 -.06 .065 -.105 .045 -.11 L-.08 -.1 Z"
_AVION_CABINA = "M.402 .04 L.44 .036 L.468 .015 L.402 .015 Z"
_AVION_VENTANAS = " ".join(f"M{x / 1000:.3f} .032 h.018 v-.018 h-.018 Z" for x in range(-250, 370, 42))


def avion(ax, x, y, largo, giro=0, espejo=False, color=MARINO, detalle=CREMA, z=6,
          ruedas=False):
    """Avión de línea. `giro` en grados antihorarios; `espejo`, con el morro a la izquierda."""
    comun = dict(giro=giro, espejo=espejo)
    if ruedas:
        for rx in (0.33, -0.06, -0.11):
            poner(ax, f"M{rx - .008} -.05 h.016 v-.07 h-.016 Z", x, y, largo, relleno=color,
                  z=z - 0.1, **comun)
            s = -1 if espejo else 1
            ax.add_patch(mpatches.Circle((x + s * rx * largo, y - 0.13 * largo), 0.022 * largo,
                                         facecolor=color, edgecolor="none", zorder=z - 0.1))
    poner(ax, _AVION, x, y, largo, relleno=color, z=z, **comun)
    for d in (_AVION_CABINA, _AVION_VENTANAS):
        poner(ax, d, x, y, largo, relleno=detalle, z=z + 0.1, **comun)
    for d in (_AVION_ESTAB, _AVION_MOTOR, _AVION_ALA):
        poner(ax, d, x, y, largo, relleno=ACERO, borde=detalle, lw=0.6, z=z + 0.2, **comun)


def arbol(ax, x, y, alto, color=VERDE_AZULADO, tronco=MARINO, z=4):
    """Árbol de copa redonda; (x, y) es el pie."""
    ax.add_patch(mpatches.Rectangle((x - alto * 0.05, y), alto * 0.1, alto * 0.5,
                                    facecolor=tronco, edgecolor="none", zorder=z))
    for dx, dy, r in ((-0.2, 0.55, 0.22), (0.2, 0.55, 0.22), (0, 0.72, 0.28)):
        ax.add_patch(mpatches.Circle((x + dx * alto, y + dy * alto), r * alto,
                                     facecolor=color, edgecolor="none", zorder=z + 0.1))


def torre(ax, x, y, alto, color=MARINO, cristal=AZUL_CLARO, z=4):
    """Torre de control; (x, y) es el centro de su base."""
    a = alto
    for d, c in (("M-.07 0 L.07 0 L.055 .6 L-.055 .6 Z", color),
                 ("M-.1 .6 L.1 .6 L.13 .66 L-.13 .66 Z", color),
                 ("M-.13 .66 L.13 .66 L.18 .84 L-.18 .84 Z", cristal),
                 ("M-.2 .84 L.2 .84 L.15 .9 L-.15 .9 Z", color),
                 ("M-.008 .9 L.008 .9 L.008 1 L-.008 1 Z", color)):
        poner(ax, d, x, y, a, relleno=c, borde=color, lw=0.9, z=z)
    for px in (-0.05, 0.05):
        ax.plot([x + px * a, x + px * 1.35 * a], [y + 0.66 * a, y + 0.84 * a], color=color,
                lw=0.9, zorder=z + 0.1)


def manga(ax, x, y, largo, llenas=5, espejo=False, mastil=None, z=5):
    """Manga de viento de cinco franjas, roja y blanca, con `llenas` infladas.

    (x, y) es el centro de la boca, junto al mástil. Las franjas llenas van
    casi horizontales y las demás cuelgan, cada una más que la anterior.
    """
    s = -1 if espejo else 1
    r0, r1 = largo * 0.155, largo * 0.075
    angulos = [np.radians(-3 if k < llenas else -3 - min(76, 30 * (k - llenas + 1)))
               for k in range(5)]
    if llenas == 5:
        angulos = [0.0] * 5
    # La línea central, muestreada: el ángulo pasa de una franja a otra sin saltos.
    n = 12
    t = np.linspace(0, 5, 5 * n + 1)
    a = np.interp(t, np.arange(5) + 0.5, angulos)
    paso = largo / (5 * n)
    centro = np.vstack([[0, 0], np.cumsum(np.c_[np.cos(a[:-1]), np.sin(a[:-1])] * paso, axis=0)])
    radio = r0 + (r1 - r0) * t / 5
    normal = np.c_[-np.sin(a), np.cos(a)]
    arriba, abajo = centro + normal * radio[:, None], centro - normal * radio[:, None]
    if mastil is not None:
        ax.plot([x - s * largo * 0.09] * 2, [mastil, y + r0 * 1.5], color=MARINO, lw=2.2,
                solid_capstyle="round", zorder=z - 0.2)
        for yy in (y + r0 * 0.9, y - r0 * 0.9):
            ax.plot([x - s * largo * 0.09, x], [yy, yy], color=MARINO, lw=0.9, zorder=z - 0.1)
    for k in range(5):
        tramo = slice(k * n, (k + 1) * n + 1)
        borde = np.vstack([arriba[tramo], abajo[tramo][::-1]])
        ax.add_patch(mpatches.Polygon(np.c_[x + s * borde[:, 0], y + borde[:, 1]], closed=True,
                                      facecolor="#CC0000" if k % 2 == 0 else "white",
                                      edgecolor=MARINO, lw=0.9, joinstyle="round", zorder=z))
