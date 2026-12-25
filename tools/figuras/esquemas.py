"""Cajas, flechas, cotas y rótulos del estilo pictográfico.

Los usan los libros que siguen el «Estilo pictográfico» de
`GUIA_ILUSTRACIONES.md`. Todo se mide en el lienzo de `lienzo_cajas()`, de 100
unidades de ancho.
"""

import re
from pathlib import Path

import matplotlib.patches as mpatches
import numpy as np
from matplotlib.path import Path as Trazado

from estilo import CUERPO, HOJA, MARINO, MENOR, NARANJA, NARANJA_TEXTO, TEXTO, lienzo

ESTRUCTURA = MARINO
BLANCO = "#FFFFFF"       # interior de las cajas y blanco reglamentario


def fijar_cuerpos(cuerpo, menor):
    """Cambia los cuerpos por defecto de cajas, cotas y rótulos en este libro.

    Los de `estilo.py` están medidos para Libertinus Sans; una letra más estrecha
    admite más cuerpo en el mismo sitio.
    """
    global CUERPO, MENOR
    CUERPO, MENOR = cuerpo, menor


def lienzo_cajas(alto_relativo):
    """Lienzo de 100 unidades de ancho para diagramas de cajas.

    Las coordenadas van de 0 a 100 en horizontal y de 0 a 100·alto_relativo en
    vertical, así que una unidad mide lo mismo en los dos ejes y las cajas no se
    deforman al cambiar la proporción del lienzo.

    ⚠️ Los ejes ocupan el lienzo entero. Con los márgenes por defecto de
    matplotlib se quedan en el 77 % del ancho: las cajas encogen con ellos, pero
    el texto, que se mide en puntos, no, y se sale de las cajas.
    """
    fig, ax = lienzo(alto_relativo)
    fig.subplots_adjust(left=0, right=1, bottom=0, top=1)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100 * alto_relativo)
    return fig, ax


def rotulo(ax, x, y, texto, ancho=None, **kw):
    """Texto que aborta si no cabe en `ancho` unidades del lienzo.

    Los rótulos ingleses miden distinto que los españoles y un texto que invade
    la caja de al lado no da ningún aviso: aquí se mide al dibujarlo.
    """
    kw = {"ha": "left", "va": "center", "fontsize": MENOR, "color": TEXTO,
          "linespacing": 1.2, "zorder": 8, **kw}
    marca = ax.text(x, y, texto, **kw)
    if ancho is not None:
        medida = marca.get_window_extent(ax.figure.canvas.get_renderer())
        real = medida.transformed(ax.transData.inverted()).width
        if real > ancho:
            raise SystemExit(f"«{texto}» mide {real:.1f} y caben {ancho:.1f}")
    return marca


def caja(ax, cx, cy, ancho, alto, texto, borde=ESTRUCTURA, relleno=BLANCO,
         color_texto=TEXTO, tam=None, negrita=False, trazo=1.4, estilo="-",
         titulo=None):
    """Caja de esquinas redondeadas centrada en (cx, cy), con su texto.

    Con `titulo`, una primera línea en negrita encima del texto.
    """
    tam = tam or CUERPO
    ax.add_patch(mpatches.FancyBboxPatch(
        (cx - ancho / 2, cy - alto / 2), ancho, alto,
        boxstyle="round,pad=0,rounding_size=1.6",
        facecolor=relleno, edgecolor=borde, lw=trazo, ls=estilo, zorder=2))
    if titulo:
        # Un renglón, en unidades del lienzo: 100 unidades son el ancho del dibujo.
        renglon = tam * 1.25 * 100 / (72 * ax.figure.get_figwidth())
        ax.text(cx, cy + renglon * (texto.count("\n") + 1) / 2, titulo, ha="center",
                va="center", fontsize=tam, color=color_texto, fontweight="bold", zorder=3)
        cy -= renglon / 2
    ax.text(cx, cy, texto, ha="center", va="center", fontsize=tam,
            color=color_texto, fontweight="bold" if negrita else "normal",
            linespacing=1.25, zorder=3)


def flecha(ax, origen, fin, color=ESTRUCTURA, etiqueta=None, lado="left",
           desplazamiento=(1.2, 0)):
    """Flecha recta con punta clara y, si hace falta, su rótulo («Sí», «No»)."""
    ax.annotate("", xy=fin, xytext=origen, zorder=1,
                arrowprops=dict(arrowstyle="-|>,head_length=0.55,head_width=0.3",
                                color=color, lw=1.6, shrinkA=0, shrinkB=0))
    if etiqueta:
        mx, my = (origen[0] + fin[0]) / 2, (origen[1] + fin[1]) / 2
        dx, dy = desplazamiento
        ax.text(mx + dx, my + dy, etiqueta, ha=lado, va="center", fontsize=MENOR,
                color=NARANJA_TEXTO if color == NARANJA else color,
                fontweight="bold", zorder=3)


def codo(ax, puntos, color=ESTRUCTURA):
    """Línea quebrada que acaba en flecha: para conectores que doblan."""
    xs, ys = zip(*puntos[:-1])
    ax.plot(xs, ys, color=color, lw=1.6, solid_capstyle="butt", zorder=1)
    flecha(ax, puntos[-2], puntos[-1], color=color)


def cota(ax, p1, p2, texto, dx=0, dy=1.2, ha="center", va="bottom", color=ESTRUCTURA):
    """Cota con flecha en los dos extremos y su valor."""
    ax.annotate("", xy=p2, xytext=p1, zorder=4,
                arrowprops=dict(arrowstyle="<|-|>,head_length=0.45,head_width=0.22",
                                color=color, lw=1.3, shrinkA=0, shrinkB=0))
    mx, my = (p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2
    ax.text(mx + dx, my + dy, texto, ha=ha, va=va, fontsize=MENOR, color=TEXTO, zorder=5)


def linea(ax, puntos, color=ESTRUCTURA, lw=1.5, z=4, halo=None, **kw):
    """Línea quebrada; con `halo`, un borde del color de la hoja que la separa del dibujo."""
    if halo:
        ax.plot(*zip(*puntos), color=halo, lw=lw + 2.2, zorder=z - .01,
                solid_capstyle="butt", solid_joinstyle="round")
    ax.plot(*zip(*puntos), color=color, lw=lw, zorder=z,
            **{"solid_capstyle": "round", "solid_joinstyle": "round", **kw})


def filete(ax, x0, y0, x1, y1, parte=1.0, tapa=0):
    """Recuadro gris fino para una escena que el borde de la figura corta.

    Sobre página blanca, un fuselaje o un ala blancos que llegan al borde no se
    distinguen del papel. `parte` es la del ancho de caja que ocupa la figura en
    el libro, para que el trazo impreso mida lo mismo en todas. `tapa` borra esa
    franja por fuera, para un calco cuyo borde es irregular.
    """
    if tapa:
        for a, b, c, d in ((x0 - tapa, y0 - tapa, x1 + tapa, y0), (x0 - tapa, y1, x1 + tapa, y1 + tapa),
                           (x0 - tapa, y0, x0, y1), (x1, y0, x1 + tapa, y1)):
            ax.add_patch(mpatches.Rectangle((a, b), c - a, d - b, facecolor=HOJA, edgecolor="none", lw=0, zorder=19))
    ax.add_patch(mpatches.Rectangle((x0, y0), x1 - x0, y1 - y0, facecolor="none", edgecolor="#A9B4C0",
                                    lw=0.7 / parte, joinstyle="miter", zorder=20, clip_on=False))


def disco(ax, x, y, r, relleno=ESTRUCTURA, borde="none", lw=0, z=4):
    ax.add_patch(mpatches.Circle((x, y), r, facecolor=relleno, edgecolor=borde, lw=lw, zorder=z))


def poligono(ax, puntos, relleno, z=4, borde="none", lw=0):
    ax.add_patch(mpatches.Polygon(puntos, closed=True, facecolor=relleno, edgecolor=borde,
                                  lw=lw, joinstyle="round", zorder=z))


# --------------------------------------------------------------------------
# Dibujos calcados (`vectoriza.py`)
# --------------------------------------------------------------------------
ARTE = Path(__file__).resolve().parent / "arte"


def _trayecto(d):
    """Datos `M L C Z` absolutos de un `path` → `Path` de matplotlib."""
    puntos, codigos = [], []
    for orden, resto in re.findall(r"([MLCZ])([^MLCZ]*)", d):
        n = [float(v) for v in resto.split()]
        pares = list(zip(n[::2], n[1::2]))
        if orden == "Z":
            pares = [(0, 0)]
        puntos += pares
        codigos += [{"M": Trazado.MOVETO, "L": Trazado.LINETO, "C": Trazado.CURVE4,
                     "Z": Trazado.CLOSEPOLY}[orden]] * len(pares)
    return Trazado(puntos, codigos)


def pegar_arte(ax, nombre, zona=None, a=None, escala=1.0, z=1, color=None):
    """Pone el calco `arte/<nombre>.svg`, o sólo lo que cae entero en `zona`.

    `zona` es (x0, y0, x1, y1) en píxeles del modelo. `a` es el punto donde va la
    esquina superior izquierda de la zona y `escala`, su ampliación. Con `color`,
    todo el dibujo sale de ese color.
    """
    svg = (ARTE / f"{nombre}.svg").read_text(encoding="utf-8")
    zona_x, zona_y = zona[:2] if zona else (0, 0)
    destino = np.array(a if a else (zona_x, zona_y), float)
    for tono, d in re.findall(r'<path fill="(\S+)" d="([^"]*)"', svg):
        puntos, codigos = [], []
        for trozo in re.findall(r"M[^M]*", d):
            t = _trayecto(trozo)
            if zona:
                b = Trazado(t.vertices[:-1], t.codes[:-1]).get_extents()
                if b.x0 < zona[0] or b.y0 < zona[1] or b.x1 > zona[2] or b.y1 > zona[3]:
                    continue
            puntos.append((t.vertices - (zona_x, zona_y)) * escala + destino)
            codigos.append(t.codes)
        if puntos:
            ax.add_patch(mpatches.PathPatch(
                Trazado(np.concatenate(puntos), np.concatenate(codigos)),
                facecolor=color or tono, lw=0, zorder=z))


def pegar_pieza(ax, nombre, zona, centro, escala=1.0, giro=0, espejo=False, z=6, relleno=None,
                lw=0, sin=()):
    """Pone una pieza suelta del calco `arte/<nombre>.svg`, girada donde haga falta.

    `centro` es el punto del lienzo donde va el centro de la `zona`; `giro`, en grados
    y en sentido antihorario; `espejo` la invierte de izquierda a derecha. `relleno`
    pinta por debajo su silueta, para que tape lo que tiene detrás; `lw` engorda los
    trazos de una pieza muy reducida; y `sin` quita los tonos que sobren.
    """
    svg = (ARTE / f"{nombre}.svg").read_text(encoding="utf-8")
    medio = np.array([(zona[0] + zona[2]) / 2, (zona[1] + zona[3]) / 2])
    a = np.radians(-giro)
    gira = np.array([[np.cos(a), np.sin(a)], [-np.sin(a), np.cos(a)]])
    signo = np.array([-1 if espejo else 1, 1])
    capas = []
    for tono, d in re.findall(r'<path fill="(\S+)" d="([^"]*)"', svg):
        if tono in sin:
            continue
        trozos = []
        for trozo in re.findall(r"M[^M]*", d):
            t = _trayecto(trozo)
            b = Trazado(t.vertices[:-1], t.codes[:-1]).get_extents()
            if b.x0 >= zona[0] and b.y0 >= zona[1] and b.x1 <= zona[2] and b.y1 <= zona[3]:
                puntos = ((t.vertices - medio) * signo * escala) @ gira + np.array(centro, float)
                trozos.append((b.width * b.height, Trazado(puntos, t.codes)))
        if trozos:
            capas.append((tono, trozos))
    if relleno:
        silueta = max((t for _, trozos in capas for t in trozos), key=lambda t: t[0])[1]
        ax.add_patch(mpatches.PathPatch(silueta, facecolor=relleno, lw=0, zorder=z - .02))
    for n, (tono, trozos) in enumerate(capas):
        ax.add_patch(mpatches.PathPatch(
            Trazado.make_compound_path(*(t for _, t in trozos)),
            facecolor=tono, edgecolor=tono if lw else "none", lw=lw, zorder=z + n * .001))


def lienzo_pixeles(marco):
    """Lienzo medido en píxeles del modelo, con el origen arriba a la izquierda.

    `marco` (x0, y0, x1, y1) es la parte del modelo que ocupa el ancho impreso.
    """
    x0, y0, x1, y1 = marco
    fig, ax = lienzo((y1 - y0) / (x1 - x0))
    fig.subplots_adjust(left=0, right=1, bottom=0, top=1)
    ax.set_xlim(x0, x1)
    ax.set_ylim(y1, y0)
    return fig, ax
