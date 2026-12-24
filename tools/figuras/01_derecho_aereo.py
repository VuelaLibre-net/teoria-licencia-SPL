#!/usr/bin/env python3
"""Figuras técnicas del libro 01 — Derecho Aéreo y Procedimientos ATC.

Dibujan los 27 diagramas del libro, en SVG y con el estilo pictográfico que
describe `GUIA_ILUSTRACIONES.md`. Cada función anota de dónde sale cada dato, y la ficha
`01-derecho-aereo-atc/prompts/<figura>.prompt.md` explica qué fallaba en la
versión anterior.

⚠️ **Todos los datos salen del propio capítulo**, que se corrigió y se cotejó con
la norma en la auditoría. Si el texto cambia una cifra o un plazo, hay que
cambiarlo aquí y regenerar. Se dibujan por código, no con un generador de
imágenes, por la razón que da `GUIA_ILUSTRACIONES.md`: un generador no garantiza
que el número o la regla dibujados coincidan con los del texto, y ningún
guardián detecta ese desajuste.

Los rótulos van en los dos idiomas, cada uno con `t(español, inglés)`: la
edición inglesa (en/) comparte los datos y sólo cambia el texto y el formato de
los números. Al tocar un rótulo, tócalo en los dos.

Uso:
    python3 tools/figuras/01_derecho_aereo.py [--lang en] [--salida DIR] [nombre ...]

Con `--salida`, las figuras se escriben en ese directorio y no en `imagenes/`:
es la forma de enseñarlas antes de sustituir nada.
"""

import sys
import textwrap
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import matplotlib.patches as mpatches
import numpy as np
from matplotlib.font_manager import FontProperties
from matplotlib.path import Path as Trazo
from matplotlib.textpath import TextPath
from matplotlib.transforms import Affine2D

import piezas
from estilo import (
    ACERO, AZUL_CLARO, AZUL_PALIDO, CREMA, CUERPO, MARINO, MENOR,
    NARANJA, NARANJA_TEXTO, PIZARRA, RESISTENCIA, TEXTO,
    VERDE_AZULADO, guardar_svg, lienzo, usar_estilo,
)

# Este libro usa el tema pictográfico: crema de fondo y navy en la estructura.
FONDO = CREMA
ESTRUCTURA = MARINO

# Tonos de un solo color para escalas de gravedad o de validez: se oscurecen a
# la vez que crece lo que miden, y siempre van con su rótulo escrito.
TONO_CLARO = AZUL_CLARO
TONO_MEDIO = ACERO
BANDA = AZUL_PALIDO      # fondo de notas y bandas al pie
SUELO = AZUL_PALIDO      # el terreno sobre el que se pintan las señales
BLANCO = "#FFFFFF"       # interior de las cajas y blanco reglamentario

RAIZ = Path(__file__).resolve().parent.parent.parent
DESTINOS = {
    "es": RAIZ / "01-derecho-aereo-atc" / "imagenes",
    "en": RAIZ / "en" / "01-air-law-atc" / "imagenes",
}
IDIOMA = "es"


def t(es, en):
    """El rótulo en el idioma que se está dibujando."""
    return en if IDIOMA == "en" else es


def destino(nombre):
    return DESTINOS[IDIOMA] / nombre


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
            raise SystemExit(f"[{IDIOMA}] «{texto}» mide {real:.1f} y caben {ancho:.1f}")
    return marca


# --------------------------------------------------------------------------
# Piezas comunes de los diagramas de cajas
# --------------------------------------------------------------------------
def caja(ax, cx, cy, ancho, alto, texto, borde=ESTRUCTURA, relleno=BLANCO,
         color_texto=TEXTO, tam=CUERPO, negrita=False, trazo=1.4, estilo="-",
         titulo=None):
    """Caja de esquinas redondeadas centrada en (cx, cy), con su texto.

    Con `titulo`, una primera línea en negrita encima del texto.
    """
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


# --------------------------------------------------------------------------
# cap06 — La regla semicircular española
# --------------------------------------------------------------------------
def regla_semicircular():
    """Semicírculo norte (pares + 500) y sur (impares + 500), por derrota magnética.

    Fuente (cap06…qmd, «Regla semicircular de niveles de crucero», que sigue el
    RD 1180/2018, art. 6 y anexo I, y el AIP España, ENR 1.7): por encima de
    3.000 ft AGL, derrotas de 270° a 089° → pares + 500 ft (4.500, 6.500 ft…;
    FL 65, FL 85…); de 090° a 269° → impares + 500 ft (3.500, 5.500 ft…; FL 75,
    FL 95…). Es la orientación Norte-Sur, no la Este-Oeste del apéndice 3 de SERA.
    """
    fig, ax = lienzo(0.86)
    r = 1.0
    ax.set_xlim(-1.75, 1.75)
    ax.set_ylim(-1.62, 1.39)

    # Los dos semicírculos se distinguen por el relleno y, además, por el rayado,
    # para que sigan siendo dos en escala de grises.
    ax.add_patch(mpatches.Wedge((0, 0), r, 0, 180, facecolor=AZUL_CLARO,
                                edgecolor="none", zorder=1))
    ax.add_patch(mpatches.Wedge((0, 0), r, 180, 360, facecolor=FONDO, hatch="////",
                                edgecolor=ESTRUCTURA, lw=0, alpha=0.4, zorder=1))
    ax.add_patch(mpatches.Circle((0, 0), r, fill=False, edgecolor=ESTRUCTURA,
                                 lw=1.8, zorder=3))

    # Marcas de rumbo cada 10°, más largas cada 30°. El rumbo se mide desde el
    # norte en sentido horario; en matplotlib el ángulo va desde el este en
    # sentido antihorario.
    for rumbo in range(0, 360, 10):
        a = np.radians(90 - rumbo)
        largo = 0.09 if rumbo % 30 == 0 else 0.045
        ax.plot([r * np.cos(a), (r - largo) * np.cos(a)],
                [r * np.sin(a), (r - largo) * np.sin(a)],
                color=ESTRUCTURA, lw=1.2 if rumbo % 30 == 0 else 0.8, zorder=4)
        if rumbo % 30 == 0 and rumbo not in (90, 270):
            ax.text(1.1 * r * np.cos(a), 1.1 * r * np.sin(a), f"{rumbo:03d}°",
                    ha="center", va="center", fontsize=MENOR, color=TEXTO, zorder=4)

    # Los cuatro puntos cardinales, por fuera de los grados.
    for rumbo, letra in ((0, "N"), (90, "E"), (180, "S"), (270, t("O", "W"))):
        a = np.radians(90 - rumbo)
        dist = 1.24 if rumbo in (0, 180) else 1.5
        ax.text(dist * r * np.cos(a), dist * r * np.sin(a), letra, ha="center",
                va="center", fontsize=CUERPO + 3, fontweight="bold",
                color=ESTRUCTURA, zorder=4)

    # La divisoria Este-Oeste, con el rumbo de cada lado: así se ve que 090° ya
    # es del sur y 270°, del norte.
    ax.plot([-1.32, 1.32], [0, 0], color=ESTRUCTURA, lw=2.0, zorder=5)
    for x, arriba, abajo in ((1.12, "089°", "090°"), (-1.12, "270°", "269°")):
        ax.text(x, 0.06, arriba, ha="center", va="bottom", fontsize=MENOR,
                color=TEXTO, fontweight="bold", zorder=5)
        ax.text(x, -0.06, abajo, ha="center", va="top", fontsize=MENOR,
                color=TEXTO, fontweight="bold", zorder=5)

    # Una flecha de derrota en cada semicírculo, en el sentido del vuelo.
    for y0, y1 in ((0.12, 0.88), (-0.12, -0.88)):
        ax.add_patch(mpatches.FancyArrow(-0.7, y0, 0, y1 * 0.76 - y0, width=0.05,
                                         head_width=0.13, head_length=0.12,
                                         length_includes_head=True, facecolor=NARANJA,
                                         edgecolor=ESTRUCTURA, lw=0.9, zorder=6))

    bloques = (
        (0.45, t("Derrotas de 270° a 089°", "Tracks 270° to 089°"),
         t("PARES + 500 ft", "EVEN + 500 ft"),
         t("4.500 · 6.500 ft…\nFL 65 · FL 85…", "4,500 · 6,500 ft…\nFL 65 · FL 85…")),
        (-0.48, t("Derrotas de 090° a 269°", "Tracks 090° to 269°"),
         t("IMPARES + 500 ft", "ODD + 500 ft"),
         t("3.500 · 5.500 ft…\nFL 75 · FL 95…", "3,500 · 5,500 ft…\nFL 75 · FL 95…")),
    )
    for y, cabecera, regla, ejemplos in bloques:
        # Bajo el texto del sur, el rayado se corta: si no, compite con las letras.
        halo = (dict(boxstyle="square,pad=0.12", facecolor=FONDO, edgecolor="none")
                if y < 0 else None)
        ax.text(0.02, y + 0.25, cabecera, ha="center", va="center",
                fontsize=CUERPO, color=TEXTO, zorder=5.5, bbox=halo)
        ax.text(0.02, y + 0.07, regla, ha="center", va="center",
                fontsize=CUERPO + 4, fontweight="bold", color=ESTRUCTURA,
                zorder=5.5, bbox=halo)
        ax.text(0.02, y - 0.2, ejemplos, ha="center", va="center",
                fontsize=MENOR, color=TEXTO, linespacing=1.3, zorder=5.5, bbox=halo)

    ax.text(0, -1.5,
            t("Derrota magnética, en vuelo VFR por encima de 3.000 ft AGL (España)",
              "Magnetic track, VFR flight above 3,000 ft AGL (Spain)"),
            ha="center", va="center", fontsize=CUERPO, color=TEXTO)
    return guardar_svg(fig, destino("01-cap06-regla-semicircular.svg"))


# --------------------------------------------------------------------------
# cap13 — A quién se notifica un suceso
# --------------------------------------------------------------------------
def flujo_notificacion():
    """Cap. 13. Dos preguntas independientes para un mismo suceso en España.

    Ley 2/2024, art. 9.1.c), y Reglamento 996/2010, art. 9 (investigación).
    Reglamento 376/2014, arts. 4 y 5, y Reglamento 2015/1018, anexo V,
    sección 2 (SNS). Una respuesta negativa en una vía no cierra la otra.
    """
    fig, ax = lienzo_cajas(0.70)
    caja(ax, 50, 64.5, 96, 7,
         t("Comprueba las dos vías de notificación en España",
           "Check both reporting channels in Spain"),
         relleno=ESTRUCTURA, color_texto=FONDO, negrita=True)

    for x, titulo, pregunta, accion in (
        (25, t("Autoridad de investigación", "Investigation authority"),
         t("¿Ha habido un accidente\no un incidente, aunque\nno sea grave?",
           "Was there an accident\nor an incident, even if it\nwas not serious?"),
         t("Avisa sin demora a la Autoridad\na través de su Secretaría General.",
           "Notify the authority without delay\nthrough its General Secretariat.")),
        (75, t("SNS de AESA", "AESA reporting system (SNS)"),
         t("¿Es un accidente, un incidente\ngrave o un suceso de la lista\nobligatoria para planeadores?",
           "Was it an accident, a serious incident\nor an occurrence on the mandatory\nreporting list for sailplanes?"),
         t("Notificación obligatoria en 72 horas\ndesde que lo sepas, salvo que te lo\nimpidan circunstancias excepcionales.",
           "Mandatory report within 72 hours\nof becoming aware of it, unless\nexceptional circumstances prevent it.")),
    ):
        ax.text(x, 56, titulo, ha="center", va="center", fontsize=CUERPO + 1,
                color=ESTRUCTURA, fontweight="bold")
        caja(ax, x, 45, 46, 14, pregunta, relleno=BANDA)
        flecha(ax, (x, 38), (x, 31.3), color=NARANJA, etiqueta=t("Sí", "Yes"))
        caja(ax, x, 24, 46, 14, accion, borde=NARANJA, trazo=2)

    # La notificación voluntaria sólo pertenece a la rama del SNS.
    codo(ax, [(98, 45), (99.5, 45), (99.5, 9), (96, 9)], color=VERDE_AZULADO)
    caja(ax, 74, 9, 44, 11,
         t("Si la respuesta es «no», puedes\nnotificarlo a AESA voluntariamente\nsi ayuda a mejorar la seguridad.",
           "If you answer ‘no’ for the SNS, you can\nstill send AESA a voluntary report\nif it could improve safety."),
         borde=VERDE_AZULADO, estilo=(0, (4, 2)))
    caja(ax, 25, 9, 46, 11,
         t("En incidentes no graves, la Autoridad\ndecide si investiga. Tú debes avisar.",
           "For other incidents, the authority\ndecides whether to investigate.\nYou must still report them."),
         relleno=BANDA, borde="none", trazo=0)
    return guardar_svg(fig, destino("01-cap13-flujo-notificacion.svg"))


# --------------------------------------------------------------------------
# cap14 — La gravedad depende de lo que provoca
# --------------------------------------------------------------------------
def escala_infracciones():
    """Leve, grave o muy grave según las consecuencias, con multas y licencia.

    Fuente (cap14…qmd, «Infracciones y sanciones», cotejado con la Ley 21/2003
    archivada en recursos/fuentes/espana/):
      * art. 44.1-3: el incumplimiento de las obligaciones de seguridad es leve
        salvo que cause un incidente grave, lesiones graves o daños de 5.000 a
        15.000 € (grave) o un accidente, una muerte o daños de más de 15.000 €
        (muy grave);
      * art. 50: conductas tipificadas aparte sobre notificación e investigación;
      * art. 55.1: multas para un particular;
      * art. 56.1: suspensión de hasta 5 años (grave) o revocación (muy grave),
        que «podrá imponerse».

    ⚠️ Sin la escala del art. 55.2, para actividades comerciales: si alcanza al
    titular de SPL que vuela con remuneración es una pregunta abierta (NOR-06).
    """
    alto = 0.88
    fig, ax = lienzo_cajas(alto)
    ax.set_ylim(10, 10 + 100 * alto)

    caja(ax, 50, 92, 98, 10,
         t("Incumples alguna obligación de seguridad (tener título válido, aptitud física y psíquica,\n"
           "aeronave aeronavegable, respetar las reglas operacionales, llevar la documentación\n"
           "requerida o contar con el seguro obligatorio)",
           "You breach a safety obligation (holding a valid licence, physical and mental fitness,\n"
           "an airworthy aircraft, following operating rules, carrying the required documents\n"
           "or holding compulsory insurance)"),
         trazo=1.8)

    xs = (17, 50, 83)
    ancho = 31
    base = 60
    # Escalones que suben con la gravedad; el tono se oscurece a la vez, y el
    # nombre va escrito: el color no es la única señal.
    escalones = (
        (t("LEVE", "MINOR"), 6, TONO_CLARO, ESTRUCTURA),
        (t("GRAVE", "SERIOUS"), 11, TONO_MEDIO, FONDO),
        (t("MUY GRAVE", "VERY SERIOUS"), 16, ESTRUCTURA, FONDO),
    )
    for x, (nombre, altura, relleno, color) in zip(xs, escalones):
        flecha(ax, (x, 86.6), (x, base + altura + 0.4))
        ax.add_patch(mpatches.FancyBboxPatch(
            (x - ancho / 2, base), ancho, altura,
            boxstyle="round,pad=0,rounding_size=1.2", facecolor=relleno,
            edgecolor=NARANJA if relleno == ESTRUCTURA else ESTRUCTURA, lw=1.6, zorder=2))
        ax.text(x, base + altura / 2, nombre, ha="center", va="center",
                fontsize=CUERPO + 2, fontweight="bold", color=color, zorder=3)

    filas = (
        (55, t("Si provoca… (art. 44)", "If it causes… (Art. 44)"), (
            t("nada más", "nothing else"),
            t("un incidente grave,\nlesiones graves o daños\nde 5.000 a 15.000 €",
              "a serious incident,\nserious injury or damage\nof €5,000 to €15,000"),
            t("un accidente, la muerte\nde una persona o daños\nde más de 15.000 €",
              "an accident, a person’s\ndeath or damage of\nmore than €15,000"),
        )),
        (41, t("Multa a un particular (art. 55.1)", "Fine for a private individual (Art. 55(1))"), (
            t("apercibimiento o\nde 60 a 45.000 €", "a warning or\n€60 to €45,000"),
            t("de 45.001 a 90.000 €", "€45,001 to €90,000"),
            t("de 90.001 a 225.000 €", "€90,001 to €225,000"),
        )),
        (30.5, t("Además, sobre tu licencia (art. 56)", "On top of that, your licence (Art. 56)"), (
            "—",
            t("puede suspenderse\nhasta 5 años", "may be suspended\nfor up to 5 years"),
            t("puede revocarse", "may be revoked"),
        )),
    )
    for y, cabecera, celdas in filas:
        ax.text(1, y, cabecera, ha="left", va="bottom", fontsize=MENOR,
                color=ESTRUCTURA, fontweight="bold")
        ax.plot([1, 99], [y - 0.6, y - 0.6], color=ESTRUCTURA, lw=0.6, alpha=0.5)
        for x, celda in zip(xs, celdas):
            ax.text(x, y - 1.6, celda, ha="center", va="top", fontsize=CUERPO,
                    color=TEXTO, linespacing=1.25)

    caja(ax, 50, 16, 98, 10,
         t("Tipificadas aparte (art. 50): no notificar un suceso es leve; no comunicar un incidente\n"
           "grave a la autoridad de investigación, grave; no comunicarle un accidente u\n"
           "obstaculizar su investigación, muy grave",
           "Defined separately (Art. 50): failing to report an occurrence is minor; failing to notify\n"
           "a serious incident to the investigation authority, serious; failing to notify it of an\n"
           "accident, or obstructing its investigation, very serious"),
         relleno=BANDA, borde="none", trazo=0)
    return guardar_svg(fig, destino("01-cap14-escala-infracciones.svg"))


# --------------------------------------------------------------------------
# cap06 — Mínimos VMC por franjas
# --------------------------------------------------------------------------
def minimos_vmc():
    """Visibilidad y distancia a nubes por franja de altitud y clase de espacio.

    Fuente (cap06…qmd, «Mínimos VFR: visibilidad y distancia a nubes», que sigue
    SERA.5001 y su tabla S5-1, y el RD 1180/2018, art. 30):
      * por encima de FL 100: 8 km, 1.500 m en horizontal, 1.000 ft en vertical;
      * de la franja inferior a FL 100: 5 km, 1.500 m, 1.000 ft, en cualquier clase;
      * franja inferior, hasta el MAYOR de 3.000 ft AMSL o 1.000 ft AGL: en B-E,
        5 km, 1.500 m y 1.000 ft; en F y G, 5 km, libre de nubes y con la
        superficie a la vista.
    ⚠️ Sin la visibilidad de 1.500 m: en España no vale para planeadores
    (RD 1180/2018, art. 30; hallazgo NOR-01).
    """
    alto = 0.98
    fig, ax = lienzo_cajas(alto)
    mil_pies, mil_quinientos = t("1.000 ft", "1,000 ft"), t("1.500 m", "1,500 m")

    def acota(p1, p2, texto, **kw):
        cota(ax, p1, p2, texto, color=NARANJA, **kw)

    def franja_completa(c, titulo, visibilidad):
        ax.text(1, c + 12.2, titulo, ha="left", va="center", fontsize=CUERPO,
                fontweight="bold", color=ESTRUCTURA)
        piezas.planeador_perfil(ax, 57, c, 13)
        piezas.nube(ax, 57, c + 10.2, 4.0)
        piezas.nube(ax, 57, c - 9.8, 4.0)
        piezas.nube(ax, 90, c + 0.5, 4.0)
        acota( (57, c + 3.2), (57, c + 7.4), mil_pies, dx=1.2, dy=0, ha="left", va="center")
        acota( (57, c - 1.6), (57, c - 7.0), mil_pies, dx=1.2, dy=0, ha="left", va="center")
        acota( (65.5, c), (84.5, c), mil_quinientos)
        acota( (6, c), (47.5, c), visibilidad)

    franja_completa(81.5, t("A y por encima de 10.000 ft AMSL · clases B a G",
                            "At and above 10,000 ft AMSL · classes B to G"),
                    t("Visibilidad 8 km", "Visibility 8 km"))
    franja_completa(47.0, t("Por debajo de 10.000 ft AMSL · clases B a G",
                            "Below 10,000 ft AMSL · classes B to G"),
                    t("Visibilidad 5 km", "Visibility 5 km"))

    for y, rotulo in ((65.0, t("10.000 ft AMSL (o FL 100 si la TA < 10.000 ft)",
                               "10,000 ft AMSL (or FL 100 if TA < 10,000 ft)")),
                      (30.5, t("3.000 ft AMSL o 1.000 ft AGL, el mayor de los dos",
                               "3,000 ft AMSL or 1,000 ft AGL, whichever is higher"))):
        ax.plot([0, 100], [y, y], color=ESTRUCTURA, lw=1.8, zorder=1)
        ax.text(50, y, rotulo, ha="center", va="center", fontsize=CUERPO,
                fontweight="bold", color=ESTRUCTURA, zorder=8,
                bbox=dict(boxstyle="square,pad=0.3", facecolor=FONDO, edgecolor="none"))
    ax.plot([50, 50], [0, 29], color=ESTRUCTURA, lw=1.2, ls=(0, (4, 3)), zorder=1)

    # Franja inferior, espacio controlado.
    ax.text(1, 27, t("Clases B, C, D y E", "Classes B, C, D and E"), ha="left", va="center",
            fontsize=CUERPO, fontweight="bold", color=ESTRUCTURA)
    piezas.planeador_perfil(ax, 26, 13, 10)
    piezas.nube(ax, 26, 22.5, 3.2)
    piezas.nube(ax, 26, 4, 3.2)
    piezas.nube(ax, 45, 13.5, 3.0)
    acota( (26, 15.6), (26, 19.6), mil_pies, dx=1.2, dy=0, ha="left", va="center")
    acota( (26, 11.6), (26, 7.0), mil_pies, dx=1.2, dy=0, ha="left", va="center")
    acota( (32.5, 13), (41, 13), mil_quinientos)
    acota( (2, 13), (19.5, 13), t("Visibilidad 5 km", "Visibility 5 km"))

    # Franja inferior, espacio no controlado.
    ax.text(52, 27, t("Clases F y G", "Classes F and G"), ha="left", va="center",
            fontsize=CUERPO, fontweight="bold", color=ESTRUCTURA)
    ax.text(52, 22.5, t("En España, 5 km también para planeadores\n(RD 1180/2018, art. 30)",
                        "In Spain, 5 km for gliders too\n(RD 1180/2018, art. 30)"),
            ha="left", va="center", fontsize=MENOR, color=TEXTO, linespacing=1.2)
    piezas.planeador_perfil(ax, 80, 13, 10)
    acota( (53, 13), (73.5, 13), t("Visibilidad 5 km", "Visibility 5 km"))
    ax.text(80, 5, t("Libre de nubes y con\nla superficie a la vista",
                     "Clear of cloud and in\nsight of the surface"),
            ha="center", va="center", fontsize=MENOR, color=TEXTO, linespacing=1.2)
    return guardar_svg(fig, destino("01-cap06-minimos-vmc.svg"))


# --------------------------------------------------------------------------
# cap04 — Validez del certificado médico según la edad
# --------------------------------------------------------------------------
def validez_medical():
    """Validez del LAPL y de la Clase 2 sobre un eje de edad a escala.

    Fuente (cap04…qmd, «El certificado médico», que resume MED.A.045):
      * LAPL: 60 meses hasta los 40; 24 meses desde los 40; expedido antes de
        los 40, deja de valer a los 42.
      * Clase 2: 60 meses hasta los 40 (misma regla de los 42); 24 meses de 40
        a 50 (expedido antes de los 50, deja de valer a los 51); 12 meses desde
        los 50.
      * Ejemplo del texto: expedido a los 39, caduca a los 42, no a los 44.
    """
    alto = 0.52
    fig, ax = lienzo_cajas(alto)
    e0, e1, x0, x1 = 14, 70, 14, 97

    def x(edad):
        return x0 + (edad - e0) * (x1 - x0) / (e1 - e0)

    def barra(y, tramos, titulo):
        ax.text(1, y + 3, titulo, ha="left", va="center", fontsize=CUERPO,
                fontweight="bold", color=ESTRUCTURA)
        for a, b, rotulo, relleno, color in tramos:
            ax.add_patch(mpatches.Rectangle((x(a), y - 3), x(b) - x(a), 6,
                                            facecolor=relleno, edgecolor=ESTRUCTURA,
                                            lw=1.2, zorder=2))
            ax.text((x(a) + x(b)) / 2, y, rotulo, ha="center", va="center",
                    fontsize=CUERPO, fontweight="bold", color=color, zorder=3)

    def regla(y, a, b, texto, a_la_izquierda=False):
        """Corchete naranja sobre la barra, de la edad a a la b, con su texto.

        El texto sube un renglón y se alinea a la derecha del lienzo, unido al
        corchete por una guía: a continuación del corchete no cabría.
        """
        yc = y + 4.2
        ax.plot([x(a), x(a), x(b), x(b)], [yc - 0.9, yc, yc, yc - 0.9],
                color=NARANJA, lw=1.8, zorder=4)
        estilo = dict(ha="right", va="center", fontsize=MENOR, color=NARANJA_TEXTO,
                      fontweight="bold", zorder=4)
        if a_la_izquierda:
            ax.text(x(a) - 1, yc + 0.6, texto, **estilo)
        else:
            xm = (x(a) + x(b)) / 2
            ax.plot([xm, xm], [yc, yc + 2.2], color=NARANJA, lw=1.2, zorder=4)
            ax.text(99, yc + 3.2, texto, **estilo)

    meses = t("{} meses", "{} months")
    barra(41, ((e0, 40, meses.format(60), TONO_CLARO, ESTRUCTURA),
               (40, e1, meses.format(24), TONO_MEDIO, FONDO)), "LAPL")
    regla(41, 40, 42, t("Expedido antes de los 40: deja de valer a los 42",
                        "Issued before 40: no longer valid after 42"))
    barra(22, ((e0, 40, meses.format(60), TONO_CLARO, ESTRUCTURA),
               (40, 50, meses.format(24), TONO_MEDIO, FONDO),
               (50, e1, meses.format(12), ESTRUCTURA, FONDO)), t("Clase 2", "Class 2"))
    regla(22, 40, 42, t("Igual: deja de valer a los 42", "Same: no longer valid after 42"),
          a_la_izquierda=True)
    regla(22, 50, 51, t("Expedido antes de los 50: deja de valer a los 51",
                        "Issued before 50: no longer valid after 51"))

    # Eje de edad.
    ax.plot([x0, x1 + 1.5], [11, 11], color=ESTRUCTURA, lw=1.4)
    for edad in (14, 20, 30, 40, 42, 50, 51, 60, 70):
        ax.plot([x(edad)] * 2, [11, 9.8], color=ESTRUCTURA, lw=1.2)
        ha = "right" if edad in (40, 50) else "left" if edad in (42, 51) else "center"
        dx = -0.2 if ha == "right" else 0.2 if ha == "left" else 0
        ax.text(x(edad) + dx, 9.2, str(edad), ha=ha, va="top", fontsize=MENOR, color=TEXTO)
    ax.text((x0 + x1) / 2, 4.6, t("Edad del piloto (años)", "Pilot’s age (years)"),
            ha="center", va="center", fontsize=MENOR, color=TEXTO)
    ax.text(1, 0.8, t("Ejemplo: expedido a los 39, caduca a los 42, no a los 44.",
                      "Example: issued at 39, it expires at 42, not at 44."),
            ha="left", va="center", fontsize=MENOR, color=NARANJA_TEXTO, fontweight="bold")
    return guardar_svg(fig, destino("01-cap04-validez-medical.svg"))


# --------------------------------------------------------------------------
# cap02 — El ARC: un año y dos prórrogas
# --------------------------------------------------------------------------
def ciclo_arc():
    """Validez del ARC a escala de años.

    Fuente (cap02…qmd, «La "ITV" anual…», y ML.A.902 a), consolidado a
    07-08-2026): validez de un año, prorrogable por un año, con un máximo de dos
    prórrogas consecutivas, si la misma CAMO o CAO ha gestionado la
    aeronavegabilidad sin interrupción. Al cumplirse el tercer año, nueva
    revisión de la aeronavegabilidad.
    """
    alto = 0.46
    fig, ax = lienzo_cajas(alto)
    ax.set_ylim(-1, -1 + 100 * alto)
    xs = (8.6, 32.2, 55.8, 79.4)
    y0, y1 = 22, 29

    for a, b in zip(xs, xs[1:]):
        ax.add_patch(mpatches.Rectangle((a, y0), b - a, y1 - y0, facecolor=VERDE_AZULADO,
                                        edgecolor=FONDO, lw=1.5, zorder=2))
        ax.text((a + b) / 2, (y0 + y1) / 2, t("1 año", "1 year"), ha="center", va="center",
                fontsize=CUERPO, fontweight="bold", color=FONDO, zorder=3)
    ax.add_patch(mpatches.Rectangle((xs[-1], y0), 99 - xs[-1], y1 - y0, facecolor=FONDO,
                                    hatch="////", edgecolor=PIZARRA, lw=1.2, zorder=2))
    ax.text((xs[-1] + 99) / 2 + 1.2, (y0 + y1) / 2, t("sin revisión,\ncaducado", "no review:\nexpired"),
            ha="center", va="center", fontsize=MENOR, color=TEXTO, linespacing=1.1, zorder=3,
            bbox=dict(boxstyle="square,pad=0.15", facecolor=FONDO, edgecolor="none"))

    ax.plot([xs[0], xs[0], xs[-1], xs[-1]], [y1 + 6.2, y1 + 7.2, y1 + 7.2, y1 + 6.2],
            color=VERDE_AZULADO, lw=1.6)
    ax.text((xs[0] + xs[-1]) / 2, y1 + 8, t("ARC válido: hasta 3 años con dos prórrogas",
                                            "ARC valid: up to 3 years with two extensions"),
            ha="center", va="bottom", fontsize=CUERPO, fontweight="bold", color=VERDE_AZULADO)

    hitos = (
        t("Año 0", "Year 0"), t("Revisión de la\naeronavegabilidad:\nse expide el ARC",
                                "Airworthiness\nreview:\nARC issued"),
        t("Año 1", "Year 1"), t("1.ª prórroga", "1st extension"),
        t("Año 2", "Year 2"), t("2.ª prórroga", "2nd extension"),
        t("Año 3", "Year 3"), t("Nueva revisión de la\naeronavegabilidad",
                                "New airworthiness\nreview"),
    )
    for i, xh in enumerate(xs):
        ax.add_patch(mpatches.Circle((xh, (y0 + y1) / 2), 2.0, facecolor=FONDO,
                                     edgecolor=ESTRUCTURA, lw=1.8, zorder=4))
        ax.text(xh, y1 + 1.4, hitos[2 * i], ha="center", va="bottom", fontsize=MENOR,
                fontweight="bold", color=ESTRUCTURA)
        ax.text(xh, y0 - 1.6, hitos[2 * i + 1], ha="center", va="top", fontsize=MENOR,
                color=TEXTO, linespacing=1.15)

    ax.plot([xs[1], xs[1], xs[2], xs[2]], [11.4, 10.4, 10.4, 11.4], color=ESTRUCTURA, lw=1.2)
    ax.text((xs[1] + xs[2]) / 2, 9.4,
            t("Prórrogas: sólo si desde su expedición la misma CAMO o CAO ha gestionado la\n"
              "aeronavegabilidad sin interrupción y el mantenimiento lo ha hecho una organización\n"
              "aprobada (Parte 145 o CAO, salvo tareas de piloto-propietario) (ML.A.902 b))",
              "Extensions: only if since issue the same CAMO or CAO has managed continuing\n"
              "airworthiness without interruption and maintenance was performed by an approved\n"
              "organisation (Part-145 or CAO, except pilot-owner tasks) (ML.A.902(b))"),
            ha="center", va="top", fontsize=MENOR, color=TEXTO, linespacing=1.2)
    return guardar_svg(fig, destino("01-cap02-ciclo-arc.svg"))


# --------------------------------------------------------------------------
# cap10 — La manga de viento
# --------------------------------------------------------------------------
def manga_viento():
    """Cinco mangas, de una a cinco franjas llenas, con su viento aproximado.

    Fuente: la convención de unos 3 kt por franja (de origen FAA, no norma OACI ni
    EASA; hallazgo TEC-14). Conversiones calculadas con 1 kt = 1,852 km/h =
    0,5144 m/s: 3 kt = 5,6 km/h y 1,5 m/s; 6 kt = 11 y 3,1; 9 kt = 17 y 4,6;
    12 kt = 22 y 6,2; 15 kt = 28 y 7,7. La manga es roja y blanca, como la que
    describe el capítulo.
    """
    alto = 0.52
    fig, ax = lienzo_cajas(alto)
    datos = (
        (3, t("5,6 km/h · 1,5 m/s", "5.6 km/h · 1.5 m/s")),
        (6, t("11 km/h · 3,1 m/s", "11 km/h · 3.1 m/s")),
        (9, t("17 km/h · 4,6 m/s", "17 km/h · 4.6 m/s")),
        (12, t("22 km/h · 6,2 m/s", "22 km/h · 6.2 m/s")),
        (15, t("28 km/h · 7,7 m/s\no más", "28 km/h · 7.7 m/s\nor more")),
    )
    caja(ax, 50, 48.5, 99, 6.6, t("Manga de viento: velocidad del viento", "Windsock: wind speed"),
         relleno=ESTRUCTURA, color_texto=FONDO, tam=CUERPO + 2, negrita=True)
    piezas.flecha_hueca(ax, (12, 40), (31, 40), 1.7)
    caja(ax, 61, 40, 52, 4.8, t("Viento: la manga apunta hacia donde va",
                                "Wind: the sock points the way it is blowing"),
         relleno=BANDA, trazo=0, borde="none")
    for i, (nudos, conversion) in enumerate(datos):
        xc = 10 + 20 * i
        piezas.manga(ax, xc - 6, 31, 14.5, llenas=i + 1, mastil=15.5)
        caja(ax, xc, 12, 17.6, 4.6,
             f"≈ {nudos} kt" if i < 4 else t(f"≈ {nudos} kt o más", f"≈ {nudos} kt or more"),
             relleno=BANDA, trazo=0, borde="none", color_texto=ESTRUCTURA, negrita=True)
        rotulo(ax, xc, 8.4, conversion, 19, ha="center", va="top")
    rotulo(ax, 50, 1.2, t("Referencia orientativa: unos 3 kt por franja llena, no una norma",
                          "Rough guide: about 3 kt per filled band, not a rule"),
           98, ha="center", style="italic")
    return guardar_svg(fig, destino("01-cap10-manga-viento.svg"))


# --------------------------------------------------------------------------
# cap13 — Pirámide de gravedad de sucesos
# --------------------------------------------------------------------------
def piramide_sucesos():
    """Las tres categorías de suceso del Reglamento 996/2010, sin cifras.

    Fuente (cap13…qmd, «Definiciones clave»): accidente, incidente grave («casi
    pasa») e incidente («afecta o puede afectar a la seguridad»). La proporción
    de Heinrich (1931) —1 lesión grave, 29 leves, 300 sin lesión— es de accidentes
    laborales y sólo va como nota: no son las categorías del reglamento
    (hallazgo TEC-15).
    """
    alto = 0.6
    fig, ax = lienzo_cajas(alto)
    cima, base, izq, der = (50, 55), 9, 16, 84

    def ancho(y):
        return (der - izq) * (cima[1] - y) / (cima[1] - base)

    pisos = (
        (base, 24, TONO_CLARO, ESTRUCTURA, t("Incidente", "Incident"),
         t("afecta o puede afectar a la seguridad", "affects or could affect safety")),
        (24, 39, TONO_MEDIO, FONDO, t("Incidente grave", "Serious incident"),
         t("casi fue un accidente", "almost an accident")),
        (39, cima[1], NARANJA_TEXTO, FONDO, t("Accidente", "Accident"), None),
    )
    for y0, y1, relleno, color, nombre, glosa in pisos:
        w0, w1 = ancho(y0) / 2, ancho(y1) / 2
        ax.add_patch(mpatches.Polygon([(50 - w0, y0), (50 + w0, y0), (50 + w1, y1), (50 - w1, y1)],
                                      closed=True, facecolor=relleno, edgecolor=FONDO,
                                      lw=2.0, zorder=2))
        yt = y0 + (y1 - y0) * (0.3 if glosa is None else 0.6)
        ax.text(50, yt, nombre, ha="center", va="center", fontsize=CUERPO + 2,
                fontweight="bold", color=color, zorder=3)
        if glosa:
            ax.text(50, y0 + (y1 - y0) * 0.27, glosa, ha="center", va="center",
                    fontsize=MENOR, color=color, zorder=3)

    for xa, (ya, yb), rotulo in ((8, (12, 52), t("Más grave", "More serious")),
                                 (92, (52, 12), t("Más frecuente", "More frequent"))):
        ax.annotate("", xy=(xa, yb), xytext=(xa, ya),
                    arrowprops=dict(arrowstyle="-|>,head_length=0.6,head_width=0.3",
                                    color=ESTRUCTURA, lw=1.8))
        ax.text(xa + (-2 if xa < 50 else 2), 32, rotulo, ha="center", va="center",
                rotation=90, fontsize=CUERPO, fontweight="bold", color=ESTRUCTURA)

    ax.text(50, 3.2, t("Heinrich (1931), en accidentes laborales: por cada lesión grave, "
                       "29 leves y 300 sucesos sin lesión",
                       "Heinrich (1931), on industrial accidents: for every serious injury, "
                       "29 minor ones and 300 occurrences without injury"),
            ha="center", va="center", fontsize=MENOR, color=TEXTO, style="italic")
    return guardar_svg(fig, destino("01-cap13-piramide-sucesos.svg"))


# --------------------------------------------------------------------------
# cap04 — ¿Puedo volar hoy como piloto al mando?
# --------------------------------------------------------------------------
def recencia_requisitos():
    """Los tres filtros: médico, recencia general y recencia del método.

    Fuente (cap04…qmd, «Experiencia reciente: la regla de los 24 meses» y
    «Además, por cada método de lanzamiento»):
      * SFCL.160 a): en los últimos 24 meses, 5 h, 15 lanzamientos y 2 vuelos de
        entrenamiento con instructor; si falta algo, completarlo con instructor
        (doble mando o solo bajo supervisión) o pasar una verificación de
        competencia (SFCL.160 c));
      * SFCL.155: 5 lanzamientos en 24 meses con cada método, 2 con cable
        elástico; si faltan, completarlos en doble mando o solo bajo supervisión.
    Los TMG tienen otra recencia (SFCL.160 b)) y quedan fuera.
    """
    alto = 1.0
    fig, ax = lienzo_cajas(alto)
    xd, wd, xs, ws = 28, 54, 80.5, 37    # columna de preguntas y de salidas «No»

    caja(ax, xd, 95, 52, 6.5, t("¿Puedo volar hoy como piloto al mando?",
                                "Can I fly today as pilot-in-command?"),
         negrita=True, trazo=1.8)
    preguntas = (
        (79, 9, t("¿Certificado médico válido?", "Valid medical certificate?"),
         t("No puedes ejercer las\natribuciones de tu licencia",
           "You cannot exercise the\nprivileges of your licence"), False),
        (56, 13, t("En los últimos 24 meses, ¿5 h, 15 lanzamientos\n"
                   "y 2 vuelos de entrenamiento con instructor?\n(SFCL.160)",
                   "In the last 24 months: 5 h, 15 launches\n"
                   "and 2 training flights with an instructor?\n(SFCL.160)"),
         t("Completa lo que falte con\ninstructor, en doble mando o\nsolo "
           "bajo supervisión, o pasa\nuna verificación de competencia",
           "Complete what is missing with\nan instructor, dual or solo\nunder "
           "supervision, or pass a\nproficiency check"), True),
        (31, 13, t("Con el método de lanzamiento de hoy,\n¿5 lanzamientos en 24 meses\n"
                   "(2 si es cable elástico)? (SFCL.155)",
                   "With today’s launch method:\n5 launches in 24 months\n"
                   "(2 for bungee)? (SFCL.155)"),
         t("Completa los que falten en\ndoble mando o solo bajo\nsupervisión de un instructor",
           "Complete the missing ones\ndual or solo under an\ninstructor’s supervision"), True),
    )
    flecha(ax, (xd, 91.75), (xd, 79 + 9 / 2 + 0.3))
    for i, (y, h, pregunta, salida, vuelve) in enumerate(preguntas):
        caja(ax, xd, y, wd, h, pregunta, trazo=2.0)
        hs = 13 if vuelve else 9
        caja(ax, xs, y, ws, hs, salida, borde=NARANJA, trazo=2.0,
             estilo="-" if not vuelve else (0, (4, 2)))
        if vuelve:
            # La salida se recupera: ida en naranja, vuelta a la pregunta en navy.
            flecha(ax, (xd + wd / 2, y + 2), (xs - ws / 2, y + 2), color=NARANJA)
            ax.text((xd + wd / 2 + xs - ws / 2) / 2, y + 3.4, "No", ha="center",
                    va="bottom", fontsize=MENOR, color=NARANJA_TEXTO, fontweight="bold")
            flecha(ax, (xs - ws / 2, y - 2.5), (xd + wd / 2, y - 2.5))
            ax.text((xd + wd / 2 + xs - ws / 2) / 2, y - 3.6, t("hecho", "done"),
                    ha="center", va="top", fontsize=MENOR, color=ESTRUCTURA)
        else:
            flecha(ax, (xd + wd / 2, y), (xs - ws / 2, y), color=NARANJA)
            ax.text((xd + wd / 2 + xs - ws / 2) / 2, y + 1.4, "No", ha="center",
                    va="bottom", fontsize=MENOR, color=NARANJA_TEXTO, fontweight="bold")
        siguiente = preguntas[i + 1][0] + preguntas[i + 1][1] / 2 if i < 2 else 13 + 4
        flecha(ax, (xd, y - h / 2), (xd, siguiente + 0.3), color=VERDE_AZULADO)
        ax.text(xd + 1.2, (y - h / 2 + siguiente) / 2, t("Sí", "Yes"), ha="left",
                va="center", fontsize=MENOR, color=VERDE_AZULADO, fontweight="bold")

    caja(ax, xd, 13, 40, 8, t("Puedes volar", "You can fly"), borde=VERDE_AZULADO,
         color_texto=VERDE_AZULADO, tam=CUERPO + 2, negrita=True, trazo=2.4)
    ax.text(1, 3, t("Planeadores; los TMG tienen su propia recencia (SFCL.160 b)).",
                    "Sailplanes; TMGs have their own recency rules (SFCL.160(b))."),
            ha="left", va="center", fontsize=MENOR, color=TEXTO, style="italic")
    return guardar_svg(fig, destino("01-cap04-recencia-requisitos.svg"))


# --------------------------------------------------------------------------
# cap08 — Las tres fases del servicio de alerta
# --------------------------------------------------------------------------
def fases_emergencia():
    """INCERFA, ALERFA y DETRESFA, con lo que dispara cada una.

    Fuente (cap08…qmd, «Servicio de alerta (ALRS)», corregido en la auditoría
    según ATS.TR.405 del Reglamento de Ejecución (UE) 2017/373): los criterios de
    cada fase; los medios de búsqueda y salvamento salen en DETRESFA; en DETRESFA
    basta un peligro grave e inminente O necesitar asistencia inmediata; el RCC
    está informado desde la fase de incertidumbre.
    """
    alto = 0.57
    fig, ax = lienzo_cajas(alto)
    ax.set_ylim(7, 7 + 100 * alto)
    xs, ancho = (16, 50, 84), 28
    fases = (
        ("1", "INCERFA", t("Incertidumbre", "Uncertainty"), TONO_CLARO, ESTRUCTURA,
         t("Sin comunicación 30 min\ndespués de lo previsto,\no sin llegar 30 min después\n"
           "de su hora prevista",
           "No communication 30 min\nafter it was due, or not\narrived 30 min after its\n"
           "expected arrival time"),
         t("Se recaba información", "Information is gathered")),
        ("2", "ALERFA", t("Alerta", "Alert"), TONO_MEDIO, FONDO,
         t("Siguen sin noticias; o no\naterriza 5 min después de\nlo previsto tras ser "
           "autorizada;\no su eficiencia operativa\nestá afectada",
           "Still no news; or not landed\n5 min after the expected\ntime once cleared; or its\n"
           "operating efficiency\nis impaired"),
         t("Aumenta la preocupación", "Concern grows")),
        ("3", "DETRESFA", t("Peligro", "Distress"), ESTRUCTURA, FONDO,
         t("Peligro grave e inminente\no necesidad de asistencia\ninmediata (p. ej., "
           "aterrizaje\nforzoso)",
           "Grave and imminent danger\nor need for immediate\nassistance (e.g. a forced\n"
           "landing)"),
         t("Salen los medios de\nbúsqueda y salvamento", "Search and rescue\nunits are dispatched")),
    )
    for x, (num, nombre, glosa, relleno, color, criterio, accion) in zip(xs, fases):
        ax.add_patch(mpatches.FancyBboxPatch((x - ancho / 2, 50), ancho, 13,
                                             boxstyle="round,pad=0,rounding_size=1.6",
                                             facecolor=relleno, edgecolor=ESTRUCTURA,
                                             lw=1.4, zorder=2))
        ax.text(x, 59, f"{num} · {nombre}", ha="center", va="center", fontsize=CUERPO + 2,
                fontweight="bold", color=color, zorder=3)
        ax.text(x, 53.6, glosa, ha="center", va="center", fontsize=CUERPO, color=color, zorder=3)
        caja(ax, x, 35, ancho, 27, "", trazo=1.4)
        ax.text(x, 46.5, criterio, ha="center", va="top", fontsize=MENOR, color=TEXTO,
                linespacing=1.25, zorder=3)
        ax.text(x, 25.5, accion, ha="center", va="center", fontsize=MENOR, color=ESTRUCTURA,
                fontweight="bold", linespacing=1.2, zorder=3)
    for a, b in zip(xs, xs[1:]):
        flecha(ax, (a + ancho / 2 + 0.3, 56.5), (b - ancho / 2 - 0.3, 56.5), color=NARANJA)

    ax.add_patch(mpatches.FancyArrow(xs[0] - ancho / 2, 13, 99 - (xs[0] - ancho / 2), 0,
                                     width=7, head_width=9.5, head_length=2.5,
                                     length_includes_head=True, facecolor=VERDE_AZULADO,
                                     edgecolor="none", zorder=1))
    ax.text(48, 13, t("Desde INCERFA, el ATS informa al centro coordinador\n"
                     "de salvamento (RCC) (ATS.TR.405)",
                     "From INCERFA, ATS informs the rescue coordination\n"
                     "centre (RCC) (ATS.TR.405)"),
            ha="center", va="center", fontsize=MENOR, color=BLANCO, linespacing=1.2, zorder=2)
    return guardar_svg(fig, destino("01-cap08-fases-emergencia.svg"))


# --------------------------------------------------------------------------
# cap01 — Normativa vinculante y estándares no vinculantes
# --------------------------------------------------------------------------
def estructura_normativa_easa():
    """Las capas del sistema normativo de EASA, con las CS aparte.

    Fuente (cap01…qmd, «Estructura normativa…»): Reglamento base (UE) 2018/1139;
    reglamentos de ejecución, p. ej. el 2018/1976 (Part-SFCL y Part-SAO); AMC,
    GM y CS como estándares no vinculantes. Las CS son especificaciones para
    certificar aeronaves y productos (CS-22, planeadores), no medios de
    cumplimiento (hallazgo PED-04).
    """
    alto = 0.6
    fig, ax = lienzo_cajas(alto)
    izq = 12

    ax.annotate("", xy=(7, 54.5), xytext=(7, 7.5),
                arrowprops=dict(arrowstyle="-|>,head_length=0.8,head_width=0.45",
                                color=ESTRUCTURA, lw=2.4))
    ax.text(7, 56.5, t("Mayor", "Higher"), ha="center", va="bottom",
            fontsize=MENOR, fontweight="bold", color=ESTRUCTURA)
    ax.text(7, 5.5, t("Menor", "Lower"), ha="center", va="top",
            fontsize=MENOR, fontweight="bold", color=ESTRUCTURA)
    ax.text(2.6, 31, t("Fuerza legal", "Legal force"), ha="center", va="center",
            rotation=90, fontsize=CUERPO, fontweight="bold", color=ESTRUCTURA)

    ax.add_patch(mpatches.FancyBboxPatch((izq, 32), 99 - izq, 27,
                                         boxstyle="round,pad=0,rounding_size=2",
                                         facecolor=ESTRUCTURA, edgecolor=ESTRUCTURA, zorder=1))
    ax.text(izq + 2, 55.5, t("Normativa vinculante: QUÉ debes cumplir",
                             "Binding rules: WHAT you must comply with"),
            ha="left", va="center", fontsize=CUERPO + 1, fontweight="bold", color=FONDO)
    caja(ax, 33, 42, 38, 12, t("Reglamento (UE) 2018/1139", "Regulation (EU) 2018/1139"),
         titulo=t("Reglamento base", "Basic Regulation"),
         borde=FONDO, trazo=0)
    caja(ax, 77, 42, 38, 12, t("p. ej., 2018/1976:\nPart-SFCL y Part-SAO",
                               "e.g. 2018/1976:\nPart-SFCL and Part-SAO"),
         titulo=t("Reglamentos de ejecución (IR)", "Implementing Rules (IR)"),
         borde=FONDO, trazo=0)
    flecha(ax, (52.3, 42), (57.7, 42), color=NARANJA)

    ax.add_patch(mpatches.FancyBboxPatch((izq, 1), 99 - izq, 28,
                                         boxstyle="round,pad=0,rounding_size=2",
                                         facecolor=FONDO, edgecolor=ESTRUCTURA, lw=1.8, zorder=1))
    ax.text(izq + 2, 25.5, t("Estándares no vinculantes", "Non-binding standards"),
            ha="left", va="center", fontsize=CUERPO + 1, fontweight="bold", color=ESTRUCTURA)
    caja(ax, 26, 12, 24, 15, t("CÓMO cumplir\nde forma reconocida",
                               "HOW to comply\nin a recognised way"), titulo="AMC")
    caja(ax, 52, 12, 24, 15, t("explicaciones\ny ejemplos", "explanations\nand examples"),
         titulo="GM")
    ax.plot([66, 66], [3, 22], color=ESTRUCTURA, lw=1.0, ls=(0, (3, 3)))
    caja(ax, 82, 12, 28, 15, t("especificaciones para\ncertificar aeronaves\n(p. ej., CS-22)",
                               "specifications for\ncertifying aircraft\n(e.g. CS-22)"),
         estilo=(0, (4, 2)), titulo="CS")
    ax.text(39, 21.5, t("ayudan a cumplir los IR", "help you comply with the IR"),
            ha="center", va="center", fontsize=MENOR, color=TEXTO, style="italic")
    ax.text(82, 21.5, t("certificación de diseño", "design certification"),
            ha="center", va="center", fontsize=MENOR, color=TEXTO, style="italic")
    return guardar_svg(fig, destino("01-cap01-estructura-normativa-easa.svg"))


# --------------------------------------------------------------------------
# cap09 — Los campos de un NOTAM
# --------------------------------------------------------------------------
def ejemplo_notam():
    """Extracto de NOTAM con los campos A, B, C y E que explica el texto.

    Fuente (cap09…qmd, «Noticias urgentes: NOTAM»): el ejemplo de LEZG con
    B) 2310250800 = 25-10-2023 08:00 UTC. Las pistas de Zaragoza son 12L/30R y
    12R/30L (AIP España, AD 2 LEZG, archivado en recursos/fuentes/aip/), y
    «cerrada» se abrevia CLSD (OACI, Doc 8400).

    ⚠️ El NOTAM va en DejaVu Sans Mono, la monoespaciada que trae matplotlib: así
    se lee como un NOTAM impreso. Es la única excepción a Libertinus Sans, y no
    depende de las fuentes del sistema.
    """
    alto = 0.46
    fig, ax = lienzo_cajas(alto)
    ax.text(1, 43, t("Extracto de un NOTAM (ejemplo)", "Extract of a NOTAM (example)"),
            ha="left", va="center", fontsize=CUERPO + 1, fontweight="bold", color=ESTRUCTURA)
    ax.add_patch(mpatches.FancyBboxPatch((2, 4), 47, 33, boxstyle="round,pad=0,rounding_size=1.6",
                                         facecolor=BANDA, edgecolor=ESTRUCTURA, lw=1.4))
    lineas = (
        ("A) LEZG", t("Lugar: aeropuerto de Zaragoza", "Location: Zaragoza airport")),
        ("B) 2310250800", t("Inicio: 25-10-2023, 08:00 UTC", "Start: 25-10-2023, 08:00 UTC")),
        ("C) 2310252000", t("Fin: 25-10-2023, 20:00 UTC", "End: 25-10-2023, 20:00 UTC")),
        ("E) RWY 12R/30L CLSD", t("Texto: pista 12R/30L cerrada", "Text: runway 12R/30L closed")),
    )
    for i, (campo, llamada) in enumerate(lineas):
        y = 31 - 7.5 * i
        ax.text(5, y, campo, ha="left", va="center", fontsize=CUERPO + 1,
                family="DejaVu Sans Mono", color=TEXTO)
        ax.plot([49, 55], [y, y], color=ESTRUCTURA, lw=1.2)
        ax.plot(55, y, "o", ms=5, color=NARANJA, mec=ESTRUCTURA, mew=0.8)
        letra, resto = llamada.split(":", 1)
        ax.text(57, y, f"{campo[0]} · {letra}:{resto}", ha="left", va="center",
                fontsize=CUERPO, color=TEXTO)
    return guardar_svg(fig, destino("01-cap09-ejemplo-notam.svg"))


# --------------------------------------------------------------------------
# cap02 — El formulario EASA 25
# --------------------------------------------------------------------------
def certificado_aeronavegabilidad():
    """Modelo del certificado de aeronavegabilidad de un planeador, sin validez.

    Fuente: Reglamento (UE) 748/2012, anexo I (Parte 21), apéndice VI,
    «Certificado de aeronavegabilidad. Formulario EASA 25», edición 3 (pág. 130
    del consolidado de 07-08-2026, en recursos/fuentes/ue/). Los textos de las
    casillas 5 y 6 y del pie son los del reglamento, palabra por palabra.

    ⚠️ Decisiones de Ramón (20-11-2026): la casilla 4, «Categorías», va en blanco,
    porque no se ha cotejado con un CofA real de planeador; y la línea final, que
    pide llevarlo a bordo, se conserva y la explica el pie (SAO.GEN.155 c)
    permite tenerlo en el aeródromo). Sin escudo, logotipo, sello ni firma: la
    guía no permite imitar documentos oficiales (hallazgo COH-07).

    La versión inglesa del formulario no está archivada; sus textos son los de la
    versión inglesa del reglamento y están por cotejar en EUR-Lex.
    """
    alto = 0.78
    fig, ax = lienzo_cajas(alto)
    ax.set_ylim(-6, -6 + 100 * alto)
    ancho_linea = 92

    def marco(x0, y0, x1, y1):
        ax.add_patch(mpatches.Rectangle((x0, y0), x1 - x0, y1 - y0, fill=False,
                                        edgecolor=ESTRUCTURA, lw=1.2, zorder=2))

    def etiqueta(x, y, texto, tam=MENOR):
        ax.text(x, y, texto, ha="left", va="top", fontsize=tam, color=TEXTO,
                linespacing=1.2, zorder=3)

    marco(2, 2, 98, 70)
    ax.text(48, 66, t("CERTIFICADO DE AERONAVEGABILIDAD", "CERTIFICATE OF AIRWORTHINESS"),
            ha="center", va="center", fontsize=CUERPO + 3, fontweight="bold", color=ESTRUCTURA)
    ax.text(48, 62, t("[Estado miembro de matrícula]", "[Member State of registry]"),
            ha="center", va="center", fontsize=CUERPO, color=TEXTO)
    ax.text(48, 58.6, t("[AUTORIDAD COMPETENTE DEL ESTADO MIEMBRO]",
                        "[COMPETENT AUTHORITY OF THE MEMBER STATE]"),
            ha="center", va="center", fontsize=CUERPO, color=TEXTO)
    for x in (5, 77):
        ax.text(x, 62, "(*)", ha="center", va="center", fontsize=MENOR, color=TEXTO)
    ax.add_patch(mpatches.Rectangle((80, 56.5), 17, 12, fill=False, edgecolor=VERDE_AZULADO,
                                    lw=1.0, ls=(0, (3, 2))))
    ax.text(88.5, 62.5, t("Logotipo de la\nautoridad\ncompetente", "Competent\nauthority\nlogo"),
            ha="center", va="center", fontsize=MENOR, color=TEXTO, linespacing=1.1)

    # Casillas 1 a 3, con los datos del ejemplo; la 4, en blanco.
    marco(2, 43, 28, 55); marco(28, 43, 74, 55); marco(74, 43, 98, 55)
    etiqueta(3, 54.3, t("1. Nacionalidad y marcas\nde matrícula", "1. Nationality and\nregistration marks"))
    etiqueta(29, 54.3, t("2. Fabricante y designación del fabricante\nde la aeronave",
                         "2. Manufacturer and manufacturer’s\ndesignation of aircraft"))
    etiqueta(75, 54.3, t("3. Número de serie de\nla aeronave", "3. Aircraft serial\nnumber"))
    for x, valor in ((15, "EC-ABC"),
                     (51, t("Ejemplo · planeador biplaza PE-2",
                            "Example · PE-2 two-seat glider")),
                     (86, "001")):
        ax.text(x, 46.3, valor, ha="center", va="center", fontsize=CUERPO,
                fontweight="bold", color=ESTRUCTURA)
    marco(2, 37, 98, 43)
    etiqueta(3, 42.3, t("4. Categorías", "4. Categories"))

    # Casilla 5: base jurídica, limitaciones, fecha y firma.
    marco(2, 15, 98, 37)
    texto5 = t("5. El presente certificado de aeronavegabilidad se expide con arreglo al Convenio sobre "
               "Aviación Civil Internacional de 7 de diciembre de 1944 y el Reglamento (UE) 2018/1139 "
               "del Parlamento Europeo y del Consejo respecto a la aeronave anteriormente mencionada, "
               "que se considera aeronavegable cuando se mantiene y se opera con arreglo a lo "
               "precedente y a las limitaciones de operación pertinentes.",
               "5. This Certificate of Airworthiness is issued pursuant to the Convention on "
               "International Civil Aviation dated 7 December 1944 and Regulation (EU) 2018/1139 of "
               "the European Parliament and of the Council in respect of the above-mentioned aircraft "
               "which is considered to be airworthy when maintained and operated in accordance with "
               "the foregoing and the pertinent operating limitations.")
    etiqueta(3, 36.2, textwrap.fill(texto5, ancho_linea))
    etiqueta(3, 24.2, t("Limitaciones/Observaciones:", "Limitations/Remarks:"))
    etiqueta(3, 19.4, t("Fecha de expedición:", "Date of issue:"))
    etiqueta(55, 19.4, t("Firma:", "Signature:"))

    # Casilla 6: validez y ARC.
    marco(2, 5, 98, 15)
    texto6 = t("6. El presente certificado de aeronavegabilidad es válido a menos que sea revocado por la "
               "autoridad competente del Estado miembro de matrícula. Se adjuntará al presente "
               "certificado un certificado de revisión de la aeronavegabilidad actualizado.",
               "6. This Certificate of Airworthiness is valid unless revoked by the competent authority "
               "of the Member State of registry. A current Airworthiness Review Certificate shall be "
               "attached to this Certificate.")
    etiqueta(3, 14.2, textwrap.fill(texto6, ancho_linea))
    ax.text(3, 3.5, t("Formulario EASA 25, edición 3", "EASA Form 25 Issue 3"),
            ha="left", va="center", fontsize=MENOR, color=TEXTO)
    ax.text(97, 3.5, t("(*) Para uso del Estado de matrícula.", "(*) For use by the State of registry."),
            ha="right", va="center", fontsize=MENOR, color=TEXTO)
    ax.text(50, -2.5, t("El presente certificado de aeronavegabilidad deberá llevarse a bordo durante "
                        "todos los vuelos.",
                        "This Certificate of Airworthiness shall be carried on board during all flights."),
            ha="center", va="center", fontsize=MENOR, color=TEXTO, style="italic")

    ax.text(50, 30, t("EJEMPLO", "EXAMPLE"), ha="center", va="center", fontsize=64,
            fontweight="bold", color=ESTRUCTURA, alpha=0.13, rotation=22, zorder=1)
    return guardar_svg(fig, destino("01-cap02-certificado-aeronavegabilidad.svg"))


# --------------------------------------------------------------------------
# cap10 — Las señales del área de señales
# --------------------------------------------------------------------------
AMARILLO = "#FFD200"   # el amarillo de los paneles de SERA, sólo en esta figura
PISTA = "#6B7280"


def silueta(ax, formas, relleno=BLANCO, borde=ESTRUCTURA):
    """Une varias formas en una silueta con un solo contorno: primero todos los
    bordes, luego todos los rellenos encima, que tapan los bordes interiores."""
    for f in formas:
        f.set(facecolor=borde, edgecolor=borde, lw=2.6, zorder=4)
        ax.add_patch(f)
    for f in formas:
        ax.add_patch(mpatches.PathPatch(f.get_path().transformed(f.get_patch_transform()),
                                        facecolor=relleno, edgecolor="none", zorder=5))


def senales_aerodromo():
    """Nueve señales del área de señales, con su significado.

    Fuente: Reglamento de Ejecución (UE) 923/2012 (SERA), apéndice 1, 3.2, y sus
    figuras A1-1 a A1-11 (págs. 96-97 del consolidado de 01-05-2025, en
    recursos/fuentes/ue/). Las formas copian las de esas figuras: la T con el
    travesaño a un lado y el brazo hacia el otro, la flecha acodada, las cruces
    en aspa y la doble cruz. La manga tiene su propia figura y no se repite.

    Corrige (hallazgo TEC-06): las pesas no exigen pistas pavimentadas, sino
    usar sólo pistas y calles de rodaje; el aspa amarilla prohíbe aterrizar, sin
    que el aeródromo tenga por qué estar cerrado.
    """
    alto = 0.92
    fig, ax = lienzo_cajas(alto)
    R = mpatches.Rectangle

    def panel_rojo(c, diagonales):
        x, y = c
        ax.add_patch(R((x - 5.5, y - 5.5), 11, 11, facecolor=RESISTENCIA, edgecolor=ESTRUCTURA,
                       lw=1.2, zorder=4))
        tramos = [((-4.7, -4.7), (4.7, 4.7)), ((-4.7, 4.7), (4.7, -4.7))][:diagonales]
        for (x0, y0), (x1, y1) in tramos:
            ax.plot([x + x0, x + x1], [y + y0, y + y1], color=AMARILLO, lw=7,
                    solid_capstyle="butt", zorder=5)

    def pesas(c, barras):
        x, y = c
        silueta(ax, [mpatches.Circle((x - 4, y), 2.6), mpatches.Circle((x + 4, y), 2.6),
                     R((x - 4, y - 0.8), 8, 1.6)])
        if barras:
            for xb in (x - 4, x + 4):
                ax.add_patch(R((xb - 0.55, y - 2.6), 1.1, 5.2, facecolor="black",
                               edgecolor="none", zorder=6))

    def cruz_pista(c):
        x, y = c
        ax.add_patch(R((x - 8.5, y - 3.8), 17, 7.6, facecolor=PISTA, edgecolor="none", zorder=4))
        for d in (1, -1):
            ax.plot([x - 2.8, x + 2.8], [y - 2.8 * d, y + 2.8 * d], color=BLANCO, lw=5,
                    solid_capstyle="butt", zorder=5)

    def te(c):
        x, y = c
        silueta(ax, [R((x - 5.5, y - 4), 1.6, 8), R((x - 4.2, y - 0.8), 9.5, 1.6)])
        ax.annotate("", xy=(x - 2.5, y - 4.4), xytext=(x + 5.5, y - 4.4), zorder=6,
                    arrowprops=dict(arrowstyle="-|>,head_length=0.5,head_width=0.25",
                                    color=NARANJA, lw=1.6))

    def flecha_derecha(c):
        x, y = c
        puntos = [(-4, -5), (-2.4, -5), (-2.4, 1.2), (2.5, 1.2), (2.5, -0.6), (5.5, 2.0),
                  (2.5, 4.6), (2.5, 2.8), (-4, 2.8)]
        ax.add_patch(mpatches.Polygon([(x + px, y + py) for px, py in puntos], closed=True,
                                      facecolor=AMARILLO, edgecolor=ESTRUCTURA, lw=1.4, zorder=4))

    def letra_c(c):
        x, y = c
        ax.add_patch(R((x - 4.5, y - 5), 9, 10, facecolor=AMARILLO, edgecolor=ESTRUCTURA,
                       lw=1.2, zorder=4))
        ax.text(x, y, "C", ha="center", va="center", fontsize=22, fontweight="bold",
                color="black", zorder=5)

    def doble_cruz(c):
        x, y = c
        silueta(ax, [R((x - 6, y - 0.8), 12, 1.6), R((x - 3.3, y - 3.5), 1.6, 7),
                     R((x + 1.7, y - 3.5), 1.6, 7)])

    celdas = (
        (lambda c: panel_rojo(c, 2), t("Prohibido aterrizar", "Landing prohibited"),
         t("la prohibición puede\nprolongarse", "the prohibition may\nbe prolonged")),
        (lambda c: panel_rojo(c, 1), t("Precaución", "Special precautions"),
         t("al aproximar y aterrizar", "on approach and landing")),
        (te, t("T de aterrizaje", "Landing T"),
         t("aterriza paralelo al brazo,\nhacia el travesaño", "land parallel to the stem,\ntowards the cross-arm")),
        (lambda c: pesas(c, False), t("Pesas", "Dumb-bell"),
         t("aterrizar, despegar y rodar sólo\nen pistas y calles de rodaje",
           "land, take off and taxi only\non runways and taxiways")),
        (lambda c: pesas(c, True), t("Pesas con barras negras", "Dumb-bell with black bars"),
         t("aterrizar y despegar sólo en\npistas; lo demás, libre",
           "land and take off only on\nrunways; other manoeuvres free")),
        (cruz_pista, t("Cruces en pista o calle", "Crosses on runway or taxiway"),
         t("zona no utilizable (blancas en\npista, amarillas en calle)",
           "area unusable (white on\nrunways, yellow on taxiways)")),
        (flecha_derecha, t("Flecha a la derecha", "Right-hand arrow"),
         t("virajes a la derecha antes de\naterrizar y tras despegar",
           "turn right before landing\nand after take-off")),
        (letra_c, t("Letra C", "Letter C"),
         t("oficina de notificación\nde los servicios ATS", "ATS reporting\noffice")),
        (doble_cruz, t("Doble cruz blanca", "Double white cross"),
         t("planeadores en vuelo", "gliders flying")),
    )
    for i, (dibujo, nombre, significado) in enumerate(celdas):
        fila, columna = divmod(i, 3)
        xc, ytop = 17 + 33 * columna, 90 - 30.5 * fila
        centro = (xc, ytop - 8.5)
        ax.add_patch(mpatches.FancyBboxPatch((xc - 10, ytop - 16.5), 20, 16,
                                             boxstyle="round,pad=0,rounding_size=1.2",
                                             facecolor=SUELO, edgecolor="none", zorder=1))
        dibujo(centro)
        ax.text(xc, ytop - 19, nombre, ha="center", va="center", fontsize=CUERPO,
                fontweight="bold", color=ESTRUCTURA)
        ax.text(xc, ytop - 21, significado, ha="center", va="top", fontsize=MENOR,
                color=TEXTO, linespacing=1.2)
    return guardar_svg(fig, destino("01-cap10-senales-aerodromo.svg"))


# --------------------------------------------------------------------------
# cap05 — Prioridades de paso
# --------------------------------------------------------------------------
def prioridades_paso():
    """Quién cede y qué maniobra hace: de frente, convergencia y alcance.

    Fuente (cap05…qmd, «Situaciones de conflicto», que sigue SERA.3210 c)):
      * de frente, los dos viran a su derecha;
      * en convergencia cede quien tiene al otro a su derecha, y no pasa por
        delante: aquí, por detrás;
      * en el alcance se aparta el que alcanza y rebasa por la derecha. Entre
        planeadores también vale por la izquierda; eso lo cuenta el texto.
    La maniobra es la trayectoria por el aire, así que va continua.
    """
    alto = 0.6
    fig, ax = lienzo_cajas(alto)
    cede, sigue = NARANJA, VERDE_AZULADO
    ancho, hueco, base, techo, cabecera = 32.2, 1.5, 9.5, 59.5, 11.0
    largo = 7.4

    def rumbo(x, y, grados, color):
        """Flecha corta delante del morro: hacia dónde vuela."""
        a = np.radians(grados)
        d = np.array([np.sin(a), np.cos(a)])
        o = np.array([x, y]) + d * (largo * 0.5 + 1.0)
        piezas.flecha_recta(ax, o, o + d * 4.6, color)

    titulos = (
        (t("De frente", "Head-on"), t("los dos viran a su derecha", "both turn right")),
        (t("Convergencia", "Converging"),
         t("cede quien tiene al otro\na su derecha", "the one that has the other\non its right gives way")),
        (t("Alcance", "Overtaking"),
         t("el que alcanza se aparta", "the overtaking glider\nkeeps clear")),
    )
    centros = []
    for n, (situacion, regla) in enumerate(titulos):
        x0 = 0.2 + n * (ancho + hueco)
        cx = x0 + ancho / 2
        centros.append(cx)
        ax.add_patch(mpatches.Rectangle((x0, base), ancho, techo - base, fill=False,
                                        edgecolor=ESTRUCTURA, lw=1.4, zorder=2))
        ax.plot([x0, x0 + ancho], [techo - cabecera] * 2, color=ESTRUCTURA, lw=1.4, zorder=2)
        rotulo(ax, cx, techo - 2.6, situacion, ancho - 1, ha="center",
               fontsize=CUERPO, fontweight="bold", color=ESTRUCTURA)
        rotulo(ax, cx, techo - 4.6, regla, ancho - 1, ha="center", va="top")

    # De frente: los dos ceden, cada uno hacia su derecha.
    cx = centros[0]
    for y, grados, s in ((15.5, 0, 1), (43, 180, -1)):
        piezas.planeador_planta(ax, cx, y, largo, grados, cede)
        rumbo(cx, y, grados, cede)
        m = y + s * largo * 0.42
        piezas.flecha_curva(ax, [(cx + s * 1.5, m), (cx + s * 1.8, m + s * 5.0),
                                 (cx + s * 5.0, m + s * 7.6), (cx + s * 11.5, m + s * 8.2)], cede)

    # Convergencia: el que va al norte tiene al otro a su derecha y le pasa por detrás.
    cx = centros[1]
    piezas.planeador_planta(ax, cx - 7.8, 16.0, largo, 0, cede)
    rumbo(cx - 7.8, 16.0, 0, cede)
    piezas.planeador_planta(ax, cx + 3.0, 33.5, largo, 270, sigue)
    rumbo(cx + 3.0, 33.5, 270, sigue)
    piezas.flecha_curva(ax, [(cx - 6.2, 19.2), (cx - 5.0, 24.2), (cx + 11.0, 18.0),
                             (cx + 11.6, 30.0), (cx + 11.8, 35.0), (cx + 11.6, 39.5),
                             (cx + 10.6, 45.5)], cede)

    # Alcance: el de detrás se abre a la derecha, rebasa y sigue.
    cx = centros[2] - 3.0
    piezas.planeador_planta(ax, cx, 36.5, largo, 0, sigue)
    rumbo(cx, 36.5, 0, sigue)
    piezas.planeador_planta(ax, cx, 15.5, largo, 0, cede)
    rumbo(cx, 15.5, 0, cede)
    piezas.flecha_curva(ax, [(cx + 1.6, 18.7), (cx + 2.4, 25.0), (cx + 11.4, 23.0),
                             (cx + 11.6, 34.0), (cx + 11.7, 39.0), (cx + 11.6, 42.0),
                             (cx + 11.0, 46.5)], cede)

    # Leyenda. El que cede lleva además su flecha curva: no depende sólo del color.
    ax.add_patch(mpatches.Rectangle((0.2, 0.3), 100 - 0.4, 7.4, fill=False,
                                    edgecolor=ESTRUCTURA, lw=1.4, zorder=2))
    piezas.planeador_planta(ax, 6.4, 3.9, 4.4, 0, sigue)
    rotulo(ax, 12.0, 4.0, t("Verde: tiene prioridad, mantiene rumbo y velocidad",
                            "Green: has right of way, maintains heading and speed"), 53)
    piezas.planeador_planta(ax, 71.0, 3.9, 4.4, 0, cede)
    piezas.flecha_curva(ax, [(71.9, 5.2), (72.4, 6.6), (73.4, 6.9), (75.6, 6.9)], cede,
                        lw=1.6, punta=1.2)
    rotulo(ax, 77.0, 4.0, t("Naranja: cede el paso", "Orange: gives way"), 22.4)
    ax.set_ylim(0, 100 * alto)
    return guardar_svg(fig, destino("01-cap05-prioridades-paso.svg"))


# --------------------------------------------------------------------------
# cap07 — Clases de espacio aéreo en España
# --------------------------------------------------------------------------
# Cada clase, con el tono de su círculo, el de su volumen y el de su costado.
# Sólo la A lleva trama: es la única en la que un planeador en VFR no puede
# entrar, y así no depende del color para distinguirse de la D.
CLASES = {
    "A": ("#A8201A", "#F2C9C2", "#CF7F75"),
    "C": ("#24569E", "#C5DCEB", "#8DB4D2"),
    "D": ("#8A5300", "#F8DDA8", "#DDAE57"),
    "E": ("#5B4590", "#DCD5EA", "#B5A8D2"),
    "G": ("#157B6F", "#F7F3EB", "#D5E7E1"),
}


def clases_espacio_aereo():
    """Bloque en corte con las clases A, C, D, E y G, y tabla de servicios.

    Fuente (cap07…qmd, «Clases de espacio aéreo», que sigue SERA.6001 y su
    apéndice 4, SERA.5005 d) y el AIP España, ENR 1.2, 1.4, 1.6, 2.1, 2.2, 3.2 y
    AD 2, consultado el 15-12-2026). Rótulos y datos son los de la figura
    publicada en la 1.0.0-rc.2; aquí sólo cambian el dibujo y la distribución.
    Los niveles FL145 y FL195 están a escala entre sí; lo demás, no.
    """
    alto = 1.22
    fig, ax = lienzo_cajas(alto)
    x0, x1 = 11.5, 93.5              # cara frontal
    dx, dy = 6.0, 4.4                # profundidad del bloque
    suelo = 44.0
    fl145, fl195, cima = suelo + 37.5, suelo + 50.4, suelo + 64.0
    marco = dict(edgecolor=ESTRUCTURA, lw=1.0, joinstyle="round")

    def pol(puntos, color, z, **kw):
        ax.add_patch(mpatches.Polygon(puntos, closed=True, facecolor=color,
                                      zorder=z, **{**marco, **kw}))

    def costado(xa, ya, xb, yb, clase, z):
        """Cara lateral entre dos puntos de la frontal, hacia el fondo."""
        pol([(xa, ya), (xb, yb), (xb + dx, yb + dy), (xa + dx, ya + dy)],
            CLASES[clase][2], z)

    def volumen(perfil, clase, z):
        pol(perfil, CLASES[clase][1], z)

    def titulo(x, y, clase, texto, ancho, centro=False):
        """Círculo con la letra de la clase y el nombre del volumen."""
        r = 1.55
        marca = rotulo(ax, x + 2 * r + 0.8, y, texto, ancho - 2 * r - 0.8,
                       fontsize=CUERPO, fontweight="bold")
        if centro:
            medida = marca.get_window_extent(fig.canvas.get_renderer())
            real = medida.transformed(ax.transData.inverted()).width
            x = x + (ancho - (2 * r + 0.8 + real)) / 2
            marca.set_x(x + 2 * r + 0.8)
        ax.add_patch(mpatches.Circle((x + r, y), r, facecolor=CLASES[clase][0],
                                     edgecolor="none", zorder=8))
        ax.text(x + r, y - 0.05, clase, ha="center", va="center_baseline", fontsize=MENOR,
                fontweight="bold", color="white", zorder=9)

    rotulo(ax, 0.5, 120.0, t("Clases de espacio aéreo en España", "Airspace classes in Spain"),
           99, fontsize=CUERPO + 5, fontweight="bold", color=ESTRUCTURA)
    rotulo(ax, 0.5, 116.4, t("Bloque en corte, visto desde un planeador en VFR",
                             "Cutaway block, seen from a sailplane flying VFR"),
           99, fontsize=CUERPO, color=ACERO)

    # Fondo: el aire de la clase G, con el relieve en la pared de atrás.
    ax.add_patch(mpatches.Polygon([(x0, suelo), (x0 + dx, suelo + dy), (x0 + dx, fl145 + dy),
                                   (x0, fl145)], facecolor="#DDE9E5", edgecolor="none", zorder=0.5))
    ax.add_patch(mpatches.Rectangle((x0 + dx, suelo + dy), x1 - x0, fl145 - suelo,
                                    facecolor="#EDF3F1", edgecolor="none", zorder=0.4))
    lejos = [(0, 3.4), (5, 5.6), (9, 4.0), (15, 7.2), (21, 4.6), (27, 6.2), (34, 3.8), (41, 5.4),
             (48, 3.6), (54, 4.6), (60, 3.6), (66, 6.8), (72, 4.2), (78, 6.0), (x1 - x0, 4.2)]
    ax.add_patch(mpatches.Polygon(
        [(x0 + dx, suelo + dy)] + [(x0 + dx + a, suelo + dy + b) for a, b in lejos]
        + [(x1 + dx, suelo + dy)], facecolor="#A9C6C0", edgecolor="none", zorder=0.6))
    pol([(x0, suelo), (x1, suelo), (x1 + dx, suelo + dy), (x0 + dx, suelo + dy)],
        "#8DB8A4", 1, lw=0.8)
    pol([(x0, suelo - 1.8), (x1, suelo - 1.8), (x1, suelo), (x0, suelo)], "#6F8F80", 1, lw=0.8)
    pol([(x1, suelo - 1.8), (x1 + dx, suelo + dy - 1.8), (x1 + dx, suelo + dy), (x1, suelo)],
        "#587568", 1, lw=0.8)
    for a, b, largo, color in ((5, 0.5, 9, "#C9D9B4"), (16, 0.5, 11, "#6FA08B"),
                               (9, 2.4, 10, "#6FA08B"), (21, 2.4, 11, "#C9D9B4"),
                               (30, 0.5, 9, "#A9CBB8"), (62, 0.5, 8, "#C9D9B4"),
                               (72, 0.5, 8, "#6FA08B"), (68, 2.4, 11, "#A9CBB8")):
        s = dx / dy
        ax.add_patch(mpatches.Polygon(
            [(x0 + a + b * s, suelo + b), (x0 + a + largo + b * s, suelo + b),
             (x0 + a + largo + (b + 1.5) * s, suelo + b + 1.5),
             (x0 + a + (b + 1.5) * s, suelo + b + 1.5)],
            facecolor=color, edgecolor="none", zorder=1.1))

    # De izquierda a derecha: Pirineos, resto de la FIR, TMA con D y C, TMA con A.
    xe, xt0, xt1, xa = 29.8, 51.8, 73.8, 75.8

    # CTR: cilindro que nace en el suelo y termina bajo el TMA.
    cx, rx, ry = 66.6, 5.4, 1.5
    fondo_tma = suelo + 16.4
    arco = [(cx + rx * np.cos(a), suelo + 2.3 + ry * np.sin(a))
            for a in np.linspace(np.pi, 2 * np.pi, 30)]
    pol([(cx - rx, fondo_tma + 5)] + arco + [(cx + rx, fondo_tma + 5)], CLASES["D"][1], 2)
    ax.plot([cx + rx * np.cos(a) for a in np.linspace(0, np.pi, 30)],
            [suelo + 2.3 + ry * np.sin(a) for a in np.linspace(0, np.pi, 30)],
            color=ESTRUCTURA, lw=0.7, ls=(0, (3, 2)), zorder=2.1)
    pol([(cx - 4.2, suelo + 1.6), (cx + 3.0, suelo + 1.6), (cx + 3.9, suelo + 2.5),
         (cx - 3.3, suelo + 2.5)], "#5A6B78", 2.2, lw=0.5)
    ax.plot([cx - 3.4, cx + 3.1], [suelo + 2.05] * 2, color="white", lw=0.8,
            ls=(0, (3, 2)), zorder=2.3)
    pol([(cx - 3.0, suelo + 3.1), (cx + 0.6, suelo + 3.1), (cx + 0.6, suelo + 5.0),
         (cx - 3.0, suelo + 5.0)], CREMA, 2.4, lw=0.7)
    pol([(cx + 1.5, suelo + 3.1), (cx + 2.7, suelo + 3.1), (cx + 2.7, suelo + 7.2),
         (cx + 1.5, suelo + 7.2)], CREMA, 2.4, lw=0.7)
    pol([(cx + 1.0, suelo + 7.2), (cx + 3.2, suelo + 7.2), (cx + 3.7, suelo + 8.9),
         (cx + 0.5, suelo + 8.9)], ACERO, 2.5, lw=0.7)
    titulo(cx - rx + 0.7, suelo + 13.2, "D", "CTR", 2 * rx - 1)

    # Clase D: aerovía y TMA escalonado, colgados de FL145.
    costado(48.6, fl145 - 13.2, 48.6, fl145, "D", 2.6)
    volumen([(31.8, fl145), (48.6, fl145), (48.6, fl145 - 13.2), (31.8, fl145 - 13.2)], "D", 3)
    e1, e2 = fl145 - 11.2, fl145 - 16.6
    costado(xt1, e1, xt1, fl145, "D", 2.7)
    costado(xt1 - 3, e1, xt1, e1, "D", 2.65)
    costado(xt1 - 3, e2, xt1 - 3, e1, "D", 2.6)
    costado(xt1 - 6, e2, xt1 - 3, e2, "D", 2.55)
    costado(xt1 - 6, fondo_tma, xt1 - 6, e2, "D", 2.5)
    volumen([(xt0, fl145), (xt1, fl145), (xt1, e1), (xt1 - 3, e1), (xt1 - 3, e2),
             (xt1 - 6, e2), (xt1 - 6, fondo_tma), (xt0 + 6, fondo_tma), (xt0 + 6, e2),
             (xt0 + 3, e2), (xt0 + 3, e1), (xt0, e1)], "D", 3)

    # Clase C (y E en Pirineos) entre FL145 y FL195, y C por encima.
    volumen([(xe, fl145), (x1, fl145), (x1, fl195), (xe, fl195)], "C", 3.1)
    volumen([(x0, fl145), (xe, fl145), (xe, fl195), (x0, fl195)], "E", 3.1)
    volumen([(x0, fl195), (x1, fl195), (x1, cima), (x0, cima)], "C", 3.1)
    pol([(x0, cima), (x1, cima), (x1 + dx, cima + dy), (x0 + dx, cima + dy)], "#E2EDF3", 3)
    costado(x1, fl195, x1, cima, "C", 3)

    # Clase A: sectores de TMA, con trama porque el VFR no entra.
    fondo_a = fl145 - 19.0
    ea = fl145 - 13.4
    costado(x1, ea, x1, fl195, "A", 3)
    costado(x1 - 3.4, fondo_a, x1 - 3.4, ea, "A", 2.4)
    perfil = [(xa, fl195), (x1, fl195), (x1, ea), (x1 - 3.4, ea), (x1 - 3.4, fondo_a),
              (xa + 3.4, fondo_a), (xa + 3.4, ea), (xa, ea)]
    volumen(perfil, "A", 3.3)
    recorte = mpatches.Polygon(perfil, closed=True, transform=ax.transData)
    for c in np.arange(-40, 60, 1.7):
        linea, = ax.plot([xa, xa + 40], [fondo_a + c, fondo_a + c + 40], color="#DB8F86",
                         lw=0.6, zorder=3.4)
        linea.set_clip_path(recorte)

    # Los TMA siguen por encima de FL195: sólo su contorno.
    techo = cima - 3.6
    for a, b in ((xt0, xt1), (xa, x1)):
        ax.plot([a, a, b, b], [fl195, techo, techo, fl195], color=ESTRUCTURA, lw=1.0, zorder=3.5)
    ax.plot([x1, x1 + dx], [techo, techo + dy], color=ESTRUCTURA, lw=1.0, zorder=3.5)
    ax.plot([xt0, xt0], [fl145, fl195], color=ESTRUCTURA, lw=1.0, zorder=3.5)
    ax.plot([xt1, xt1], [fl145, fl195], color=ESTRUCTURA, lw=1.0, zorder=3.5)
    for y in (fl145, fl195):
        ax.plot([x0 - 0.9, x1], [y, y], color=ESTRUCTURA, lw=1.8, zorder=3.6)

    # Eje de niveles.
    ax.plot([x0, x0], [suelo - 1.8, cima + 1], color=ESTRUCTURA, lw=1.8, zorder=3.7)
    ax.add_patch(mpatches.Polygon([(x0, cima + 3.0), (x0 - 0.9, cima + 0.8), (x0 + 0.9, cima + 0.8)],
                                  facecolor=ESTRUCTURA, edgecolor="none", zorder=3.7))
    ax.plot([x0 - 0.9, x0], [suelo, suelo], color=ESTRUCTURA, lw=1.8, zorder=3.7)
    for y, nivel, metros in ((fl195, "FL195", t("≈ 5.950 m", "≈ 5,950 m")),
                             (fl145, "FL145", t("≈ 4.400 m", "≈ 4,400 m"))):
        rotulo(ax, x0 - 1.5, y + 0.7, nivel, 10, ha="right", fontsize=CUERPO, fontweight="bold")
        rotulo(ax, x0 - 1.5, y - 2.0, metros, 10, ha="right", color=ACERO)
    rotulo(ax, x0 - 1.5, suelo, "SFC", 10, ha="right", fontsize=CUERPO, fontweight="bold")

    # Rótulos de los volúmenes.
    atc = t("Con autorización ATC", "With ATC clearance")
    atc2 = t("Con autorización\nATC", "With ATC\nclearance")
    titulo(x0 + 1, fl195 + 10.6, "C", t("Por encima de FL195", "Above FL195"), 38)
    rotulo(ax, x0 + 1, fl195 + 4.6, t("VFR solo en espacio reservado o,\nhasta FL285, si lo autoriza el ATS",
                                      "VFR only in reserved airspace or,\nup to FL285, if ATS approves"), 39)
    rotulo(ax, (xt0 + xt1) / 2, techo - 3.6, t("Techo del TMA\n(p. ej., FL245)", "TMA ceiling\n(e.g. FL245)"),
           xt1 - xt0 - 1, ha="center")
    titulo(x0 + 0.8, fl195 - 3.0, "E", t("Pirineos", "Pyrenees"), xe - x0 - 1)
    rotulo(ax, x0 + 0.8, fl145 + 4.2, t("Navarra y Huesca\nSin autorización", "Navarre, Huesca\nNo clearance"),
           xe - x0 - 1)
    titulo(xe + 0.9, fl195 - 3.0, "C", "FL145–FL195", xt0 - xe - 1)
    rotulo(ax, xe + 0.9, fl145 + 4.2, t("Resto de la FIR\n", "Rest of the FIR\n") + atc, xt0 - xe - 1)
    for y, y2, clase in ((fl195 - 3.0, fl145 + 5.4, "C"), (fl145 - 3.0, fl145 - 7.2, "D")):
        titulo(xt0 + 0.5, y, clase, t("TMA tipo", "Typical TMA"), xt1 - xt0 - 1, centro=True)
        rotulo(ax, (xt0 + xt1) / 2, y2, atc, xt1 - xt0 - 0.6, ha="center")
    titulo(32.2, fl145 - 3.0, "D", t("Aerovía", "Airway"), 16, centro=True)
    rotulo(ax, 40.2, fl145 - 8.4, atc2, 16, ha="center")
    halo = dict(boxstyle="round,pad=0.12", facecolor=CLASES["A"][1], edgecolor="none")
    titulo(xa + 0.5, fl195 - 3.0, "A", "TMA", x1 - xa - 1, centro=True)
    rotulo(ax, (xa + x1) / 2, fl145 + 5.4, t("VFR prohibido", "VFR prohibited"), x1 - xa - 0.6,
           ha="center", fontweight="bold", bbox=halo)
    rotulo(ax, (xa + x1) / 2, fl145 - 6.6,
           t("En sectores de\nlos TMA de\nMadrid, Palma\ny Barcelona",
             "In parts of the\nMadrid, Palma\nand Barcelona\nTMAs"),
           x1 - xa - 2, ha="center", bbox=halo)
    piezas.planeador_perspectiva(ax, 21.6, fl145 - 7.2, 17)
    titulo(x0 + 1, suelo + 20.0, "G", t("Hasta FL145", "Up to FL145"), 40)
    rotulo(ax, x0 + 1, suelo + 15.2, t("Fuera de CTR, TMA, CTA y aerovías\nSin autorización ATC",
                                       "Outside CTR, TMA, CTA and airways\nNo ATC clearance"), 42)

    # Tabla: qué servicio recibe un planeador en cada clase.
    columnas = (0.5, 8.6, 41.0, 67.0)
    y = 39.2
    for x, cabecera in zip(columnas, t(
            ("Clase", "Planeador en VFR", "El ATC separa", "Información al planeador"),
            ("Class", "Sailplane on VFR", "ATC separates", "Information to the sailplane"))):
        rotulo(ax, x, y, cabecera, fontweight="bold")
    ax.plot([0.3, 99.7], [y - 1.9] * 2, color=ESTRUCTURA, lw=1.4)
    autorizado = t("Con autorización ATC y radio", "With ATC clearance and radio")
    libre = t("Sin autorización; radio en RMZ", "No clearance; radio in RMZ")
    solo_ifr = t("Solo IFR de IFR", "IFR from IFR only")
    filas = (
        ("A", t("No permitido", "Not permitted"), t("IFR de IFR", "IFR from IFR"), "—"),
        ("C", autorizado, t("IFR de IFR · IFR de VFR", "IFR from IFR · IFR from VFR"),
         t("Tránsito VFR", "VFR traffic")),
        ("D", autorizado, solo_ifr, t("Tránsito IFR y VFR", "IFR and VFR traffic")),
        ("E", libre, solo_ifr, t("Tránsito, siempre que sea posible", "Traffic, as far as practicable")),
        ("G", libre, t("A nadie", "Nobody"), t("Información de vuelo, a petición",
                                              "Flight information, on request")),
    )
    for n, (clase, vfr, separa, informa) in enumerate(filas):
        yf = y - 4.0 - n * 3.7
        ax.add_patch(mpatches.Circle((2.2, yf), 1.45, facecolor=CLASES[clase][0],
                                     edgecolor="none", zorder=8))
        ax.text(2.2, yf - 0.05, clase, ha="center", va="center_baseline", fontsize=MENOR,
                fontweight="bold", color="white", zorder=9)
        rotulo(ax, columnas[1], yf, vfr, 31.5, fontweight="bold")
        rotulo(ax, columnas[2], yf, separa, 25.5)
        rotulo(ax, columnas[3], yf, informa, 32.8)
        ultima = n == len(filas) - 1
        ax.plot([0.3, 99.7], [yf - 1.85] * 2, color=ESTRUCTURA if ultima else AZUL_CLARO,
                lw=1.4 if ultima else 0.8)

    notas = t(
        "La clase, la forma y los límites cambian en cada TMA, CTA y CTR. Hay CTR cilíndricos y CTR poligonales.\n"
        "También hay clase E por debajo de FL145, en partes de los TMA de Sevilla, Zaragoza y Canarias.\n"
        "Transpondedor obligatorio, salvo excepciones, desde FL145, en las TMZ y en varios TMA a\n"
        "cualquier nivel (ENR 1.6). Respeta siempre las zonas P, R y D. Metros según atmósfera estándar.",
        "Class, shape and limits differ for each TMA, CTA and CTR. There are cylindrical and polygonal CTRs.\n"
        "There is also class E below FL145, in parts of the Seville, Zaragoza and Canary Islands TMAs.\n"
        "Transponder mandatory, with exceptions, from FL145, in TMZs and in several TMAs at any level\n"
        "(ENR 1.6). Always respect P, R and D areas. Metres based on the standard atmosphere.")
    rotulo(ax, 0.5, 17.2, notas, 99.3, va="top", linespacing=1.25)
    rotulo(ax, 0.5, 5.2, t("No a escala ni apto para navegar.", "Not to scale; not for navigation."),
           99, fontweight="bold")
    rotulo(ax, 0.5, 2.6, t("Fuente: AIP España, ENR 1.2, 1.4, 1.6, 2.1, 2.2, 3.2 y AD 2. Consulta: 15-12-2026.",
                           "Source: AIP España, ENR 1.2, 1.4, 1.6, 2.1, 2.2, 3.2 and AD 2. Accessed: 15-12-2026."), 99)
    return guardar_svg(fig, destino("01-cap07-clases-espacio-aereo.svg"))


# --------------------------------------------------------------------------
# cap01 — Las cinco primeras libertades del aire
# --------------------------------------------------------------------------
def libertades_aire():
    """Una fila por libertad, con el país de origen en navy y los demás en gris.

    Fuente (cap01…qmd, «El origen de las normas»): en Chicago se definieron las
    cinco primeras en acuerdos anejos al Convenio, no en el Convenio mismo, y por
    eso la figura no lleva pie que se las atribuya.
    La ruta que da nombre a cada libertad va en naranja; en la quinta, el tramo
    desde el país de origen va en navy, porque el derecho es el del tramo B-C.
    """
    alto = 1.09
    fig, ax = lienzo_cajas(alto)
    ajeno = PIZARRA

    def pais(x, y, propio, nombre, letra=None):
        """Isla con bandera o con cartel; (x, y) es el centro de la isla."""
        color = ESTRUCTURA if propio else ajeno
        for dy, c in ((-0.9, "#0E2145" if propio else "#41606F"), (0, color)):
            piezas.poner(ax, "M-1 .05 C-1.02 .42 -.62 .3 -.45 .42 C-.2 .58 .1 .36 .32 .44 "
                             "C.62 .52 .98 .34 .98 .02 C.98 -.3 .66 -.26 .46 -.4 "
                             "C.2 -.54 -.06 -.34 -.36 -.44 C-.66 -.5 -.98 -.3 -1 .05 Z",
                         x, y + dy, 5.4, relleno=c, borde=FONDO if dy == 0 else "none",
                         lw=0.6, z=3 + (dy == 0) * 0.1)
        ax.plot([x, x], [y, y + 6.2], color=ESTRUCTURA, lw=1.4, zorder=3.4)
        if letra:
            ax.add_patch(mpatches.FancyBboxPatch((x - 1.6, y + 4.4), 3.2, 3.2,
                                                 boxstyle="round,pad=0,rounding_size=0.5",
                                                 facecolor=color, edgecolor=FONDO, lw=0.8, zorder=3.5))
            ax.text(x, y + 5.95, letra, ha="center", va="center_baseline", fontsize=CUERPO,
                    fontweight="bold", color=BLANCO, zorder=3.6)
        else:
            piezas.poner(ax, "M0 0 C.3 .16 .6 -.1 1 .04 L1 .62 C.6 .48 .3 .74 0 .58 Z",
                         x, y + 3.6, 4.2, relleno=color, z=3.5)
        rotulo(ax, x, y - 5.2, nombre, 21, ha="center")

    def ruta(x0, x1, y, alza=6.0, color=NARANJA, lw=2.2):
        """Arco de un país a otro. La punta queda junto a la costa del destino."""
        s = 1 if x1 > x0 else -1
        a, b = x0 + 5.2 * s, x1 - 5.0 * s
        piezas.flecha_curva(ax, [(a, y + 2.2), (a + (b - a) * 0.25, y + 2.2 + alza),
                                 (a + (b - a) * 0.75, y + 2.2 + alza), (b, y + 2.0)], color, lw=lw)
        return (a + b) / 2, y + 2.2 + alza * 0.75

    def frontera(x, y0, y1):
        """Línea ondulada: la frontera entre dos países."""
        ys = np.linspace(y0, y1, 60)
        ax.plot(x + 0.7 * np.sin((ys - y0) * 1.25), ys, color=PIZARRA, lw=1.6, zorder=2)

    origen, extranjero = t("País de origen", "Home country"), t("País extranjero", "Foreign country")
    rotulo(ax, 50, 105.6, t("Las cinco primeras libertades del aire", "The first five freedoms of the air"),
           98, ha="center", fontsize=CUERPO + 5, fontweight="bold", color=ESTRUCTURA)
    filas = (
        (91.5, t("Sobrevolar\nsin aterrizar", "Overfly\nwithout landing")),
        (71.5, t("Escala técnica,\nsin fines\ncomerciales", "Technical stop,\nnon-commercial\npurposes")),
        (52.0, t("Transporte del\npaís de origen\na un país extranjero",
                 "Carriage from\nthe home country\nto a foreign country")),
        (33.5, t("Transporte de\nun país extranjero\nal país de origen",
                 "Carriage from\na foreign country\nto the home country")),
        (14.0, t("Transporte entre\ndos países extranjeros,\nen un vuelo que\nempieza o acaba en\nel país de origen",
                 "Carriage between\ntwo foreign countries,\non a flight starting\nor ending in the\nhome country")),
    )
    for n, (y, texto) in enumerate(filas, 1):
        caja(ax, 3.6, y, 6.4, 6.4, str(n), relleno=ESTRUCTURA, color_texto=BLANCO,
             tam=CUERPO + 6, negrita=True)
        rotulo(ax, 8.4, y, texto, 23.5, fontweight="bold")
    for y in (81.5, 61.5, 43.2, 24.7):
        ax.plot([0.5, 99.5], [y, y], color=AZUL_CLARO, lw=1.2, zorder=1)

    y = 89.0
    pais(41, y, True, origen); pais(65, y, False, extranjero); pais(89, y, False, t("Tercer país", "Third country"))
    piezas.flecha_curva(ax, [(45.5, y + 2.2), (54, y + 13), (76, y + 13), (84.6, y + 2.4)], NARANJA)
    piezas.avion(ax, 65, y + 10.8, 11.5)

    y = 70.0
    pais(41, y, True, origen)
    frontera(51.5, 62.8, 80.2)
    ax.add_patch(mpatches.Rectangle((54.5, y - 3.2), 45, 2.6, facecolor="#5A6B78", edgecolor="none", zorder=2))
    ax.plot([56, 98.5], [y - 1.9] * 2, color=BLANCO, lw=1.0, ls=(0, (6, 4)), zorder=2.1)
    piezas.avion(ax, 64, y + 1.55, 15, ruedas=True)
    # Surtidor.
    pol = lambda pts, c, z=3, **kw: ax.add_patch(mpatches.Polygon(pts, closed=True, facecolor=c, zorder=z,
                                                                **{"edgecolor": "none", **kw}))
    pol([(76, y - 0.6), (79.4, y - 0.6), (79.4, y + 5.4), (76, y + 5.4)], ACERO)
    pol([(76.6, y + 3.2), (78.8, y + 3.2), (78.8, y + 4.8), (76.6, y + 4.8)], FONDO, 3.1)
    piezas.poner(ax, "M0 1 C.1 .6 .55 .25 .55 -.15 C.55 -.75 -.55 -.75 -.55 -.15 C-.55 .25 -.1 .6 0 1 Z",
                 77.7, y + 1.3, 1.1, relleno=NARANJA, z=3.2)
    ax.plot([79.4, 80.6, 80.6, 81.2, 81.2], [y + 0.8, y + 0.8, y + 3.6, y + 4.2, y + 5.0], color=ACERO, lw=1.3, zorder=3)
    # Hangar.
    arco = [(91.5 + 6.6 * np.cos(a), y + 3.4 + 3.6 * np.sin(a)) for a in np.linspace(0, np.pi, 30)]
    pol([(98.1, y - 0.6)] + arco + [(84.9, y - 0.6)], ESTRUCTURA)
    pol([(87.3, y - 0.6), (95.7, y - 0.6), (95.7, y + 3.4), (87.3, y + 3.4)], AZUL_CLARO, 3.1)
    for k in (0.4, 1.4, 2.4):
        ax.plot([87.3, 95.7], [y + k] * 2, color=ESTRUCTURA, lw=0.7, zorder=3.2)
    rotulo(ax, 77, y - 5.2, extranjero, 21, ha="center")

    for y, ida in ((50.0, True), (31.5, False)):
        pais(41, y, True, origen + " (A)", "A"); pais(87, y, False, extranjero + " (B)", "B")
        x, h = ruta(41, 87, y, 8.4) if ida else ruta(87, 41, y, 8.4)
        piezas.avion(ax, x, h, 11.5, espejo=not ida)
        frontera(64, y - 4, y + 4.6)

    y = 13.0
    pais(38.5, y, True, origen + " (A)", "A"); pais(63.5, y, False, extranjero + " (B)", "B")
    pais(88.5, y, False, extranjero + " (C)", "C")
    for a, b, color in ((38.5, 63.5, ESTRUCTURA), (63.5, 88.5, NARANJA)):
        x, h = ruta(a, b, y, 8.0, color)
        piezas.avion(ax, x, h + 0.6, 8.6)
    ax.plot([63.5, 63.5, 88.5, 88.5], [5.4, 4.4, 4.4, 5.4], color=NARANJA, lw=1.6)
    rotulo(ax, 76, 2.4, t("Pasajeros y carga entre B y C", "Passengers and cargo between B and C"),
           48, ha="center", fontweight="bold")
    return guardar_svg(fig, destino("01-cap01-libertades-chicago.svg"))


# --------------------------------------------------------------------------
# cap03 — Dónde van las marcas en un planeador
# --------------------------------------------------------------------------
def ubicacion_matricula():
    """Vista desde abajo y de perfil, con las marcas a escala.

    Fuente: Orden FOM/1687/2015, anexo II, A) 2 y B): una vez en la mitad
    izquierda del intradós, con la parte superior de las letras hacia el borde de
    ataque y 50 cm de alto como mínimo; y a cada lado del fuselaje, entre el ala
    y la cola, o en la mitad superior de la deriva, con 30 cm como mínimo.

    ⚠️ Vista desde abajo y con el morro arriba, el ala izquierda del planeador
    queda a la derecha del dibujo. Las dos vistas representan un biplaza de
    8,35 m de largo y 17 m de envergadura, y las letras están a esa escala.
    """
    alto = 0.80
    fig, ax = lienzo_cajas(alto)
    metros = 8.35

    def marcas(x, y, altura):
        """«EC-ABC» con las mayúsculas de `altura` unidades, desde (x, y), que
        es su esquina inferior izquierda. Devuelve los límites de EC y de ABC."""
        letra = FontProperties(family="Libertinus Sans", weight="bold")
        ref = TextPath((0, 0), "E", size=10, prop=letra).get_extents().height
        cuerpo = 10 * altura / ref
        def ancho_de(cadena):
            return TextPath((0, 0), cadena, size=cuerpo, prop=letra).get_extents()
        ax.add_patch(mpatches.PathPatch(TextPath((x, y), "EC-ABC", size=cuerpo, prop=letra),
                                        facecolor="black", edgecolor="none", zorder=9))
        return (x, x + ancho_de("EC").x1), (x + ancho_de("EC-").x1 + 0.2, x + ancho_de("EC-ABC").x1)

    def llave(x0, x1, y, arriba=True):
        d = 0.7 if arriba else -0.7
        ax.plot([x0, x0, x1, x1], [y - d, y, y, y - d], color=NARANJA, lw=1.5, zorder=9)

    def nota(x, y, titulo, texto, ancho, **kw):
        rotulo(ax, x, y, titulo, ancho, fontweight="bold", color=ESTRUCTURA, fontsize=CUERPO, **kw)
        rotulo(ax, x, y - 1.6, texto, ancho, va="top", **kw)

    def guia(*puntos):
        ax.plot(*zip(*puntos), color=ESTRUCTURA, lw=1.0, zorder=8.5)

    # Vista desde abajo. Planeador blanco con contorno, para que las letras contrasten.
    largo, cx, cy = 38.0, 40.0, 57.5
    e = largo / metros
    for z, borde in ((3, ESTRUCTURA), (3.2, "none")):
        for d in (piezas._PLANTA_ALAS, piezas._PLANTA_COLA, piezas._PLANTA_FUSELAJE):
            piezas.poner(ax, d, cx, cy, largo, relleno=BLANCO, borde=borde, lw=2.2 if borde != "none" else 0, z=z)
    ax.add_patch(mpatches.Ellipse((cx, cy + largo * 0.13), 0.7, 2.0, facecolor=ESTRUCTURA, zorder=4))
    y = cy + largo * 0.11 - 0.25 * e
    (a0, a1), (b0, b1) = marcas(cx + largo * 0.33, y, 0.5 * e)
    rotulo(ax, 0.5, 78.2, t("Vista desde abajo", "Seen from below"), 40, fontsize=CUERPO,
           fontweight="bold", color=ACERO)
    nota(0.5, 73.6, t("Borde de ataque", "Leading edge"),
         t("La parte superior de las letras\nmira hacia él", "The top of the letters\npoints towards it"), 33)
    guia((t(18.6, 15.4), 73.6), (28, 73.6), (28, cy + largo * 0.163))
    llave(a0, a1, y + 0.5 * e + 0.8)
    llave(b0, b1, y - 0.8, arriba=False)
    nota(57, 76.4, t("NACIONALIDAD", "NATIONALITY"), t("Prefijo EC de la matrícula", "EC prefix of the registration"), 42)
    guia(((a0 + a1) / 2, y + 0.5 * e + 0.8), ((a0 + a1) / 2, 76.4), (56.4, 76.4))
    nota(63, 52.0, t("MATRÍCULA", "REGISTRATION"),
         t("Identificación única\nasignada a la aeronave", "Unique identification\nassigned to the aircraft"), 36)
    guia(((b0 + b1) / 2, y - 0.8), ((b0 + b1) / 2, 52.0), (62.4, 52.0))
    xc = b1 + 1.6
    ax.plot([b1 + 0.3, xc + 0.8], [y, y], color=NARANJA, lw=0.9, zorder=9)
    ax.plot([b1 + 0.3, xc + 0.8], [y + 0.5 * e] * 2, color=NARANJA, lw=0.9, zorder=9)
    guia((xc, y + 0.25 * e), (xc + 4, 70.2), (xc + 5, 70.2))
    ax.plot([xc, xc], [y, y + 0.5 * e], color=NARANJA, lw=1.6, zorder=9)
    nota(xc + 5.6, 70.2, t("Ala izquierda", "Left wing"), t("50 cm de alto\ncomo mínimo", "at least 50 cm\nhigh"), 24)

    # De perfil. Fuselaje de biplaza: el cono de cola tiene sitio para 30 cm.
    ax.plot([0.5, 99.5], [35.6] * 2, color=AZUL_CLARO, lw=1.2, zorder=1)
    rotulo(ax, 0.5, 32.8, t("De perfil", "Side view"), 40, fontsize=CUERPO, fontweight="bold", color=ACERO)
    largo, cx, cy = 66.0, 37.0, 13.6
    e = largo / metros
    perfil = ("M-.5 -.01 C-.485 .03 -.43 .062 -.37 .08 C-.3 .1 -.2 .1 -.13 .075 L-.03 .045 L.37 .024 "
              "L.415 .165 L.505 .165 L.5 -.012 L.04 -.034 C-.08 -.062 -.2 -.072 -.3 -.066 C-.4 -.06 -.48 -.045 -.5 -.01 Z")
    piezas.poner(ax, perfil, cx, cy, largo, relleno=BLANCO, borde=ESTRUCTURA, lw=1.5, z=3)
    piezas.poner(ax, "M.39 .165 L.56 .165 L.555 .182 L.4 .182 Z", cx, cy, largo, relleno=BLANCO, borde=ESTRUCTURA, lw=1.5, z=3.1)
    piezas.poner(ax, "M-.43 .046 C-.38 .076 -.3 .09 -.23 .088 C-.18 .086 -.14 .074 -.115 .062 L-.14 .03 L-.415 .03 Z",
                 cx, cy, largo, relleno=AZUL_CLARO, borde=ESTRUCTURA, lw=1.1, z=3.2)
    ax.plot([cx - 0.275 * largo] * 2, [cy + 0.03 * largo, cy + 0.09 * largo], color=ESTRUCTURA, lw=1.1, zorder=3.3)
    piezas.poner(ax, "M-.16 .036 C-.15 .056 -.06 .056 .06 .036 C-.02 .026 -.13 .02 -.16 .036 Z", cx, cy, largo,
                 relleno=ESTRUCTURA, z=3.4)
    ax.add_patch(mpatches.Circle((cx - 0.17 * largo, cy - 0.073 * largo), 1.5, facecolor=ESTRUCTURA, zorder=2.9))
    ax.add_patch(mpatches.Circle((cx + 0.46 * largo, cy - 0.016 * largo), 0.8, facecolor=ESTRUCTURA, zorder=2.9))
    y = cy - 0.15 * e + 0.05
    (a0, a1), (b0, b1) = marcas(cx + 0.095 * largo, y, 0.3 * e)
    guia((b0, y - 0.3), (b0, 3.6), (44.6, 3.6))
    rotulo(ax, 44, 3.6, t("Fuselaje o cola, a los dos lados:\n30 cm de alto como mínimo",
                          "Fuselage or tail, on both sides:\nat least 30 cm high"), 36, ha="right")
    # Bandera: roja, amarilla de doble ancho y roja.
    fx, fy, fw, fh = cx + 0.424 * largo, cy + 0.118 * largo, 4.4, 2.4
    for dy, h, c in ((0, 0.25, "#AA151B"), (0.25, 0.5, "#F1BF00"), (0.75, 0.25, "#AA151B")):
        ax.add_patch(mpatches.Rectangle((fx, fy + dy * fh), fw, h * fh, facecolor=c, edgecolor="none", zorder=4))
    ax.text(cx + 0.457 * largo, cy + 0.066 * largo, "BC", ha="center", va="center", fontsize=CUERPO + 3,
            fontweight="bold", color="black", zorder=4)
    nota(77, 14.0, t("Indicativo\nde competición", "Competition ID"), "", 23)
    rotulo(ax, 77, 11.0 if IDIOMA == "es" else 12.2, t("Identifica al planeador\nen competición", "Identifies the sailplane\nin competitions"), 23, va="top")
    guia((cx + 0.485 * largo, cy + 0.066 * largo), (76.4, 14.6))
    return guardar_svg(fig, destino("01-cap03-ubicacion-matricula.svg"))


# --------------------------------------------------------------------------
# cap05 — Preferencia de paso en ladera
# --------------------------------------------------------------------------
def preferencias_ladera():
    """Dos planeadores de frente en una ladera, vistos desde arriba.

    Fuente (cap05…qmd, «Situaciones de conflicto»): tiene preferencia el que
    lleva la montaña a su derecha y el otro se separa de la ladera. Es una
    convención del vuelo a vela, no una regla de SERA.
    """
    alto = 0.66
    fig, ax = lienzo_cajas(alto)
    # La ladera: tres tonos, más oscuros hacia arriba, como en un mapa de relieve.
    bordes = (
        (AZUL_CLARO, [(83, 66), (81.5, 60), (82.5, 54), (79.5, 48), (80.5, 42), (77.5, 35), (78.5, 28),
                      (80.5, 21), (79.5, 14), (82.5, 7), (81.5, 0)]),
        (PIZARRA, [(87, 66), (85.5, 59), (86.5, 52), (83, 45), (84.5, 37), (81.5, 31), (84, 23),
                   (83.5, 15), (86.5, 8), (85, 0)]),
        (ESTRUCTURA, [(93, 66), (90.5, 58), (92, 50), (88, 43), (90, 35), (87, 28), (90, 20),
                      (89, 12), (92, 5), (91, 0)]),
    )
    for z, (color, linea) in enumerate(bordes):
        ax.add_patch(mpatches.Polygon([(100, 66)] + linea + [(100, 0)], closed=True, facecolor=color,
                                      edgecolor="none", zorder=1 + z * 0.1))
    ax.text(95.6, 33, t("LADERA", "SLOPE"), rotation=90, ha="center", va="center", fontsize=CUERPO + 3,
            fontweight="bold", color=BLANCO, zorder=3)

    piezas.flecha_hueca(ax, (3, 33), (25, 33), 1.9)
    ax.text(13, 37.4, t("VIENTO", "WIND"), ha="center", va="center", fontsize=CUERPO + 1,
            fontweight="bold", color=ACERO)

    piezas.planeador_planta(ax, 53, 55, 12.5, 180, NARANJA)
    piezas.flecha_curva(ax, [(53, 47.4), (53, 38), (41.5, 36), (39.5, 22.5)], NARANJA, lw=3.2, punta=2.6)
    ax.text(52.6, 32.6, t("CEDE EL PASO", "GIVE WAY"), rotation=52, ha="center", va="center",
            fontsize=CUERPO + 1, fontweight="bold", color=NARANJA_TEXTO)
    piezas.planeador_planta(ax, 66, 9, 12.5, 0, VERDE_AZULADO)
    piezas.flecha_recta(ax, (66, 17), (66, 49), VERDE_AZULADO, lw=3.2, punta=2.6)
    ax.text(62.6, 32, t("PREFERENCIA", "RIGHT OF WAY"), rotation=90, ha="center", va="center",
            fontsize=CUERPO + 1, fontweight="bold", color=VERDE_AZULADO)
    return guardar_svg(fig, destino("01-cap05-preferencias-paso-ladera.svg"))


# --------------------------------------------------------------------------
# cap05 — Alturas mínimas
# --------------------------------------------------------------------------
def alturas_minimas():
    """Las dos alturas mínimas VFR y la excepción de ladera.

    Fuente: SERA.5005 f): 1) sobre aglomeraciones, 300 m (1.000 ft) sobre el
    obstáculo más alto situado en un radio de 600 m **desde la aeronave**; 2) en
    cualquier otra parte, 150 m (500 ft) sobre tierra o agua, o sobre el
    obstáculo más alto en un radio de 150 m desde la aeronave. RD 1180/2018,
    art. 33.1 a): excepción para los planeadores en ladera.

    El radio sale del planeador y la banda es el círculo visto de perfil: un
    edificio más alto que queda fuera de ella no cuenta. En cada panel, la altura
    y el radio guardan su proporción (300/600 y 150/150); los edificios, no.
    """
    alto = 0.87
    fig, ax = lienzo_cajas(alto)
    suelo = 45.0
    pol = lambda pts, c, z=3: ax.add_patch(mpatches.Polygon(pts, closed=True, facecolor=c, edgecolor="none", zorder=z))

    def bloque(x, ancho, altura, color=ESTRUCTURA, columnas=2, antena=0):
        pol([(x, suelo), (x + ancho, suelo), (x + ancho, suelo + altura), (x, suelo + altura)], color)
        paso = ancho / (columnas + 0.6)
        for i in range(columnas):
            for yv in np.arange(suelo + altura - 1.7, suelo + 0.8, -1.7):
                ax.add_patch(mpatches.Rectangle((x + paso * (0.5 + i), yv), paso * 0.6, 0.8,
                                                facecolor=FONDO, edgecolor="none", zorder=3.1))
        if antena:
            pol([(x + ancho / 2 - 0.25, suelo + altura), (x + ancho / 2 + 0.25, suelo + altura),
                 (x + ancho / 2, suelo + altura + antena)], color)

    def regla(xp, radio, xo, techo, altura, texto_v, texto_r):
        """Planeador en `xp`, banda de ±`radio` y cota vertical sobre el
        obstáculo de `xo`, cuya cima está en `techo`."""
        y = techo + altura
        ax.add_patch(mpatches.Rectangle((xp - radio, suelo), 2 * radio, y - suelo, facecolor=AZUL_PALIDO,
                                        edgecolor="none", zorder=0.5))
        for lado in (-1, 1):
            ax.plot([xp + lado * radio] * 2, [suelo, y + 4.6], color=ACERO, lw=1.0, ls=(0, (4, 3)), zorder=1)
        ax.plot([xp - radio, xp + radio], [y, y], color=VERDE_AZULADO, lw=1.8, zorder=2)
        piezas.planeador_perfil(ax, xp, y + 0.6, 7.5, espejo=True, z=7)
        cota(ax, (xo, techo + 0.2), (xo, y - 0.1), "", color=NARANJA)
        rotulo(ax, xo + 1.0, techo + altura * 0.5, texto_v, 16)
        cota(ax, (xp, y + 4.0), (xp + radio, y + 4.0), "", color=NARANJA)
        ax.plot([xp, xp], [y + 1.6, y + 4.8], color=NARANJA, lw=1.0, zorder=6)
        rotulo(ax, xp + radio / 2, y + 5.8, texto_r, ha="center")

    rotulo(ax, 0.5, 83.0, t("Sobre aglomeraciones: 300 m (1.000 ft)", "Over congested areas: 300 m (1,000 ft)"), 56,
           fontsize=CUERPO, fontweight="bold", color=ESTRUCTURA)
    rotulo(ax, 0.5, 81.0, t("sobre el obstáculo más alto en un radio\nde 600 m desde la aeronave",
                            "above the highest obstacle within a radius\nof 600 m from the aircraft"), 56, va="top")
    rotulo(ax, 61, 83.0, t("En cualquier otra parte: 150 m (500 ft)", "Elsewhere: 150 m (500 ft)"), 39,
           fontweight="bold", color=ESTRUCTURA)
    rotulo(ax, 61, 81.0, t("sobre el suelo o el obstáculo más alto en\nun radio de 150 m desde la aeronave",
                           "above the ground or the highest obstacle\nwithin a radius of 150 m from the aircraft"), 39.4, va="top")

    ax.plot([0, 58], [suelo, suelo], color=ESTRUCTURA, lw=1.8, zorder=4)
    for x, ancho, altura, columnas in ((2.0, 3.4, 4.0, 1), (5.8, 5.0, 7.0, 3), (17.2, 4.2, 5.4, 2),
                                       (21.8, 5.0, 8.0, 3), (28.2, 4.0, 4.6, 2), (33.6, 5.2, 6.2, 3), (40.2, 3.6, 3.8, 1)):
        bloque(x, ancho, altura, ACERO, columnas)
    bloque(11.6, 5.0, 9.6, ESTRUCTURA, 3)
    regla(24.0, 22.0, 14.1, suelo + 9.6, 11.0, "300 m (1.000 ft)" if IDIOMA == "es" else "300 m (1,000 ft)", "600 m")
    bloque(48.6, 4.6, 13.0, PIZARRA, 3, antena=2.4)
    rotulo(ax, 52.4, suelo + 21.6, t("Más alto,\npero fuera\ndel radio:\nno cuenta", "Taller, but\noutside the\nradius: does\nnot count"), 16, ha="center")

    xs = np.linspace(61, 100, 60)
    ys = suelo + 0.5 * np.sin((xs - 61) / 5.0)
    ax.fill_between(xs, suelo - 1.2, ys, facecolor="#8DB8A4", edgecolor="none", zorder=2.5)
    ax.plot(xs, ys, color=ESTRUCTURA, lw=1.6, zorder=4)
    piezas.arbol(ax, 72, suelo + 0.2, 4.6)
    regla(78.0, 10.5, 72.0, suelo + 4.8, 10.5, t("150 m (500 ft)", "150 m (500 ft)"), "150 m")
    piezas.arbol(ax, 93.5, suelo, 8.4, color=PIZARRA)
    rotulo(ax, 94.4, suelo + 12.6, t("No cuenta", "Does not\ncount"), 11, ha="center")

    ax.plot([0, 100], [41.6] * 2, color=AZUL_CLARO, lw=1.2, zorder=1)

    # La ladera, con el viento de izquierda a derecha.
    def monte(x):
        return 2.0 + 21.5 * np.exp(-((x - 52) / (21.0 if x < 52 else 17.0)) ** 2)
    xs = np.linspace(0, 100, 160)
    ys = np.array([monte(x) for x in xs])
    ax.fill_between(xs, 0, ys, facecolor="#8DB8A4", edgecolor="none", zorder=2)
    ax.plot(xs, ys, color=ESTRUCTURA, lw=2.0, zorder=3)
    for x in (4.0, 14.0, 24.0):
        x1 = x + 7.4
        piezas.flecha_hueca(ax, (x, monte(x) + 3.0), (x1, monte(x1) + 3.4), 1.2, lw=1.3)
    piezas.flecha_hueca(ax, (68.0, monte(68) + 4.0), (75.0, monte(75) + 3.6), 1.2, lw=1.3)
    rotulo(ax, 2.0, 12.2, t("Viento", "Wind"), fontweight="bold", color=ACERO)
    piezas.planeador_frente(ax, 32.0, 25.4, 16)
    rotulo(ax, 0.5, 37.6, t("Barlovento: el aire sube", "Windward side: the air rises"), 34, fontweight="bold", color=ESTRUCTURA)
    rotulo(ax, 99.5, 37.6, t("Sotavento: el aire baja", "Leeward side: the air sinks"), 34, ha="right", fontweight="bold", color=ESTRUCTURA)
    rotulo(ax, 25.0, 32.2, t("vuelo paralelo a la ladera", "flight parallel to the slope"), 30, ha="center")
    caja(ax, 51, 6.2, 33, 7.6, t("Excepción: vuelo de ladera\n(RD 1180/2018, art. 33)", "Exception: ridge soaring\n(RD 1180/2018, art. 33)"),
         negrita=True, color_texto=ESTRUCTURA)
    return guardar_svg(fig, destino("01-cap05-alturas-minimas.svg"))


# --------------------------------------------------------------------------
# cap10 — El circuito de tránsito
# --------------------------------------------------------------------------
def circuito_transito():
    """Circuito a la izquierda visto desde arriba, con incorporación a 45°.

    Fuente (cap10…qmd, «El circuito de tránsito», que sigue SERA.3225 d)):
    virajes a la izquierda salvo indicación en contra. Se aterriza contra el
    viento, de izquierda a derecha del dibujo, así que el viento en cola va hacia
    la izquierda y la manga apunta también a la izquierda.
    """
    alto = 0.56
    fig, ax = lienzo_cajas(alto)
    y_cola, y_final, x_base, r = 38.0, 17.0, 19.0, 4.5
    x_union = 84.0
    M, L, C = Trazo.MOVETO, Trazo.LINETO, Trazo.CURVE3
    puntos = [(98.5, y_cola + 14.5), (x_union + 1.2, y_cola + 1.2), (x_union, y_cola), (x_union - 1.8, y_cola),
              (x_base + r, y_cola), (x_base, y_cola), (x_base, y_cola - r),
              (x_base, y_final + r), (x_base, y_final), (x_base + r, y_final), (42.5, y_final)]
    ax.add_patch(mpatches.PathPatch(Trazo(puntos, [M, L, C, C, L, C, C, L, C, C, L]), fill=False,
                                    edgecolor=ESTRUCTURA, lw=3.0, joinstyle="round", zorder=3))
    for x, y, a in ((92.6, y_cola + 8.6, 225), (77, y_cola, 180), (32, y_cola, 180), (x_base, 25.0, 270), (43.8, y_final, 0)):
        d = np.array([np.cos(np.radians(a)), np.sin(np.radians(a))])
        n = np.array([-d[1], d[0]])
        c = np.array([x, y])
        ax.add_patch(mpatches.Polygon([c + d * 1.4, c - d * 1.2 + n * 1.25, c - d * 1.2 - n * 1.25], closed=True,
                                      facecolor=NARANJA, edgecolor="none", zorder=4))
    ax.plot([x_union + 0.5, x_union + 12], [y_cola] * 2, color=VERDE_AZULADO, lw=1.3, ls=(0, (4, 3)), zorder=2)
    ax.add_patch(mpatches.Arc((x_union, y_cola), 15, 15, theta1=0, theta2=45, color=VERDE_AZULADO, lw=1.5, zorder=2))
    rotulo(ax, x_union + 8.4, y_cola + 3.4, "45°", fontsize=CUERPO, fontweight="bold", color=VERDE_AZULADO)
    piezas.planeador_planta(ax, 67, y_cola, 9.0, 270)

    ax.add_patch(mpatches.Rectangle((45.4, y_final - 2.2), 50, 4.4, facecolor="#5A6B78", edgecolor="none", zorder=2))
    ax.plot([47.5, 94], [y_final] * 2, color=BLANCO, lw=1.6, ls=(0, (6, 4)), zorder=2.1)
    piezas.manga(ax, 58, 27.0, 8.0, llenas=5, espejo=True, mastil=19.2)
    piezas.flecha_hueca(ax, (95, 27), (78, 27), 2.9)
    ax.text(88.5, 27, t("Viento", "Wind"), ha="center", va="center", fontsize=MENOR, fontweight="bold", color=ACERO, zorder=8)

    def llamada(cx, cy, ancho, alto_caja, texto, desde, punto):
        ax.plot(*zip(desde, punto), color=ESTRUCTURA, lw=1.0, zorder=3.5)
        ax.plot(*punto, "o", ms=5, color=NARANJA, mec=FONDO, mew=0.8, zorder=5)
        caja(ax, cx, cy, ancho, alto_caja, texto, tam=MENOR, negrita=True, color_texto=ESTRUCTURA, trazo=1.2)

    llamada(76, 52.6, 23, 4.8, t("Incorporación a 45°", "45° joining leg"), (84, 50.4), (89.4, y_cola + 5.4))
    llamada(41, 47.4, 42, 4.8, t("Viento en cola: chequeo preaterrizaje", "Downwind: pre-landing checks"), (44, 45), (44, y_cola))
    llamada(7.8, 30, 15.2, 9.6, t("Base: ajuste\nde altura y\nvelocidad", "Base: adjust\nheight and\nspeed"), (15.4, 30), (x_base, 30))
    llamada(26, 9.6, 38, 4.8, t("Final: senda controlada con frenos", "Final: path controlled with airbrakes"), (28, 12), (30, y_final))
    caja(ax, 71, 6.4, 34, 5.6, t("Virajes a la izquierda", "Left-hand turns"), relleno=ESTRUCTURA, color_texto=BLANCO,
         tam=CUERPO + 1, negrita=True)
    return guardar_svg(fig, destino("01-cap10-circuito-transito.svg"))


# --------------------------------------------------------------------------
# cap08 — Dependencias ATC
# --------------------------------------------------------------------------
def _antena(ax, x, y, tam, z=4):
    """Antena parabólica orientada arriba y a la derecha; (x, y) es su pie."""
    piezas.poner(ax, "M-.16 0 L.16 0 L.04 .42 L-.04 .42 Z", x, y, tam, relleno=ESTRUCTURA, z=z)
    piezas.poner(ax, "M-.42 0 C-.42 -.3 .42 -.3 .42 0 C.3 .1 -.3 .1 -.42 0 Z", x, y + 0.6 * tam, tam,
                 giro=-52, relleno=AZUL_CLARO, borde=ESTRUCTURA, lw=1.4, z=z + 0.1)
    c, s = np.cos(np.radians(38)), np.sin(np.radians(38))
    ax.plot([x, x + 0.34 * tam * c], [y + 0.6 * tam, y + 0.6 * tam + 0.34 * tam * s],
            color=ESTRUCTURA, lw=1.4, zorder=z + 0.2)
    ax.add_patch(mpatches.Circle((x + 0.36 * tam * c, y + 0.6 * tam + 0.36 * tam * s), 0.05 * tam,
                                 facecolor=NARANJA, edgecolor="none", zorder=z + 0.3))


def dependencias_atc():
    """ACC, APP y TWR, de la ruta al aeródromo.

    Fuente (cap08…qmd, «Servicio de control (ATC)», y AIP España, GEN 3.3). La
    línea discontinua es la comunicación con cada avión; la continua, la
    trayectoria. El avión del circuito vuela en el sentido de las flechas.
    """
    alto = 1.12
    fig, ax = lienzo_cajas(alto)
    rect = lambda x, y, w, h, c, z=3, **kw: ax.add_patch(
        mpatches.Rectangle((x, y), w, h, facecolor=c, zorder=z, **{"edgecolor": "none", **kw}))

    def radio(o, f):
        ax.annotate("", xy=f, xytext=o, zorder=2, arrowprops=dict(
            arrowstyle="-|>,head_length=0.5,head_width=0.25", color=NARANJA, lw=1.4, ls=(0, (4, 2.5)),
            shrinkA=0, shrinkB=0))

    for y, texto in ((109.2, t("**Centro de control de área (ACC):** vuelos en ruta",
                               "**Area control centre (ACC):** en-route flights")),
                     (74.6, t("**Control de aproximación (APP):** entradas y salidas de la zona del aeropuerto",
                              "**Approach control (APP):** arrivals and departures around the airport")),
                     (42.6, t("**Torre (TWR):** aeródromo y circuito, despegues, aterrizajes y rodaje",
                              "**Tower (TWR):** aerodrome and circuit, take-offs, landings and taxiing"))):
        negrita, resto = texto[2:].split(":** ")
        marca = rotulo(ax, 1, y, negrita + ":", 60, fontsize=CUERPO, fontweight="bold", color=ESTRUCTURA)
        fin = marca.get_window_extent(fig.canvas.get_renderer()).transformed(ax.transData.inverted()).x1
        rotulo(ax, fin + 1.1, y, resto, 99.5 - fin - 1.1, fontsize=CUERPO)
    for y in (78.6, 46.6):
        ax.plot([0.5, 99.5], [y, y], color=AZUL_CLARO, lw=1.2, zorder=1)

    # ACC: la sala de control y dos vuelos en ruta.
    ax.plot([1, 44], [82, 82], color=ESTRUCTURA, lw=1.8, zorder=4)
    rect(3, 82, 28, 13, ESTRUCTURA); rect(1.8, 95, 30.4, 1.8, ESTRUCTURA); rect(12, 96.8, 9, 2.2, ACERO)
    rect(5, 82, 4, 8.4, AZUL_CLARO, 3.1)
    rect(11, 84.6, 18, 8, AZUL_CLARO, 3.1)
    for x in (12.4, 16.6, 20.8, 25.0):
        rect(x, 88.6, 3.2, 2.6, ESTRUCTURA, 3.2)
    for x in (16.0, 24.2):
        ax.add_patch(mpatches.Circle((x, 88.0), 1.0, facecolor=NARANJA, edgecolor=AZUL_CLARO, lw=0.7, zorder=3.4))
        ax.add_patch(mpatches.Wedge((x, 84.6), 2.0, 0, 180, facecolor=NARANJA, edgecolor=AZUL_CLARO, lw=0.7, zorder=3.3))
    _antena(ax, 38, 82, 13)
    piezas.avion(ax, 82, 102, 21); piezas.avion(ax, 86, 88, 21)
    radio((44.5, 93.6), (70, 100.6)); radio((44.5, 92.4), (74, 88.6))

    # APP: una salida y una llegada.
    ax.plot([1, 99], [51, 51], color=ESTRUCTURA, lw=1.8, zorder=4)
    rect(40, 51, 17, 4, ACERO); piezas.torre(ax, 60, 51, 10)
    for x in (41.4, 45.4, 49.4, 53.4):
        rect(x, 52.2, 2.6, 1.6, AZUL_CLARO, 3.1)
    for x in (31, 34, 90, 93):
        piezas.arbol(ax, x, 51, 4.4)
    piezas.nube(ax, 11, 68, 7.5); piezas.nube(ax, 55, 67, 6.5)
    piezas.avion(ax, 13, 57.4, 17, giro=20)
    piezas.flecha_curva(ax, [(21.5, 61.2), (27, 66), (32, 70), (41, 70.4)], NARANJA)
    piezas.avion(ax, 87, 68, 17, giro=12, espejo=True)
    piezas.flecha_curva(ax, [(80, 64.4), (75.5, 60), (73, 55), (65.2, 52.6)], NARANJA)
    for x, y, texto in ((31, 63.4, t("Salida", "Departure")), (83.6, 58.4, t("Llegada", "Arrival"))):
        rotulo(ax, x, y, texto, 14, fontweight="bold", color=NARANJA_TEXTO)

    # TWR: circuito, despegue y rodaje.
    rect(0.5, 1.2, 99, 7.4, "#8DB8A4", 1.5)
    rect(48, 2.6, 51.5, 4.6, "#5A6B78", 2)
    ax.plot([50, 98], [4.9, 4.9], color=BLANCO, lw=1.4, ls=(0, (6, 4)), zorder=2.1)
    rect(17, 3.8, 31, 2.2, "#5A6B78", 2)
    ax.plot([17, 48], [4.9, 4.9], color="#F1BF00", lw=1.2, zorder=2.1)
    rect(1.5, 5, 15, 5.6, ACERO); piezas.torre(ax, 9, 5, 27)
    for x in (2.8, 12.6):
        rect(x, 6.6, 2.6, 2, AZUL_CLARO, 3.1)
    x0, x1, y0, y1, r = 34, 97, 21, 37, 3.5
    ax.add_patch(mpatches.FancyBboxPatch((x0, y0), x1 - x0, y1 - y0, boxstyle=f"round,pad=0,rounding_size={r}",
                                         facecolor="none", edgecolor=ESTRUCTURA, lw=2.2, zorder=3))
    for x, y, a in ((44, y1, 180), (86, y1, 180), (x0, 28, 270), (52, y0, 0), (80, y0, 0), (x1, 30, 90)):
        d = np.array([np.cos(np.radians(a)), np.sin(np.radians(a))]); n = np.array([-d[1], d[0]])
        c = np.array([x, y])
        ax.add_patch(mpatches.Polygon([c + d * 1.3, c - d * 1.1 + n * 1.15, c - d * 1.1 - n * 1.15], closed=True,
                                      facecolor=ESTRUCTURA, edgecolor="none", zorder=3.5))
    piezas.avion(ax, 65, y1 + 0.2, 13, espejo=True)
    rotulo(ax, 65.5, 28.6, t("Circuito de tránsito", "Traffic circuit"), 40, ha="center", fontsize=CUERPO + 1,
           fontweight="bold", color=ESTRUCTURA)
    piezas.avion(ax, 32, 8.0, 14, ruedas=True)
    piezas.avion(ax, 78, 12.4, 15, giro=14)
    radio((14.6, 26.4), (57.6, 36.0)); radio((14.4, 23.6), (69, 13.6)); radio((13.6, 22.4), (27, 11.6))
    return guardar_svg(fig, destino("01-cap08-dependencias-atc.svg"))


# --------------------------------------------------------------------------
# cap09 — Las tres partes del AIP
# --------------------------------------------------------------------------
def estructura_aip():
    """Tres tomos apilados: GEN, ENR y AD.

    Fuente (cap09…qmd, «El manual AIP»). Cada tomo se dibuja con dos vectores: el
    del lomo, que baja hacia la derecha, y el del corte, que sube. Los rótulos se
    inclinan con el lomo.
    """
    alto = 0.80
    fig, ax = lienzo_cajas(alto)
    lomo, corte, h = np.array([-38.0, 13.5]), np.array([44.0, 15.5]), 13.0

    def cara(f, vector, puntos):
        """Lleva (s, t) —fracción del vector y altura— al lienzo."""
        return [np.array(f) + vector * s + np.array([0, v]) for s, v in puntos]

    def pol(puntos, relleno, z, borde="none", lw=0):
        ax.add_patch(mpatches.Polygon(puntos, closed=True, facecolor=relleno, edgecolor=borde, lw=lw,
                                      joinstyle="round", zorder=z))

    def linea(puntos, color=ESTRUCTURA, lw=1.4, z=5, **kw):
        ax.plot(*zip(*puntos), color=color, lw=lw, zorder=z, solid_capstyle="round", **kw)

    tomos = (
        ((47.0, 2.5), ESTRUCTURA, t("AD - Aeródromos", "AD - Aerodromes")),
        ((48.5, 17.2), VERDE_AZULADO, t("ENR - En Ruta", "ENR - En-route")),
        ((46.5, 31.9), ESTRUCTURA, t("GEN - Generalidades", "GEN - General")),
    )
    letra = FontProperties(family="Libertinus Sans", weight="bold")
    for k, (f, color, texto) in enumerate(tomos):
        z = 2 + k * 3
        f = np.array(f)
        tapa = [f + [0, h], f + lomo + [0, h], f + lomo + corte + [0, h], f + corte + [0, h]]
        pol(cara(f, lomo, [(0, 0), (1, 0), (1, h), (0, h)]), color, z, FONDO, 1.2)
        pol(cara(f, corte, [(0, 0), (1, 0), (1, h), (0, h)]), color, z, FONDO, 1.2)
        pol(cara(f, corte, [(0.02, 1.3), (0.97, 1.3), (0.97, h - 1.3), (0.02, h - 1.3)]), BLANCO, z + 0.1)
        for v in np.arange(2.4, h - 1.5, 1.35):
            linea(cara(f, corte, [(0.02, v), (0.97, v)]), AZUL_PALIDO, 0.7, z + 0.2)
        pol(tapa, color, z + 0.3, FONDO, 1.2)
        # Tejuelo y rótulo inclinado: 1 unidad del lienzo son 72·ancho/100 pt.
        pol(cara(f, lomo, [(0.07, 2.4), (0.93, 2.4), (0.93, h - 2.4), (0.07, h - 2.4)]), BLANCO, z + 0.4)
        pt = 100 / (72 * fig.get_figwidth())
        ruta = TextPath((0, 0), texto, size=(CUERPO + 2) * pt, prop=letra)
        caja_texto = ruta.get_extents()
        largo = np.hypot(*lomo)
        u = -lomo / largo
        if caja_texto.width > largo * 0.82:
            raise SystemExit(f"[{IDIOMA}] «{texto}» no cabe en el lomo")
        centro = f + lomo * 0.5 + np.array([0, h / 2])
        matriz = Affine2D().translate(-caja_texto.x0 - caja_texto.width / 2, -(CUERPO + 2) * pt * 0.33)
        matriz += Affine2D(np.array([[u[0], 0, centro[0]], [u[1], 1, centro[1]], [0, 0, 1]]))
        ax.add_patch(mpatches.PathPatch(matriz.transform_path(ruta), facecolor=ESTRUCTURA, edgecolor="none",
                                        zorder=z + 0.5))

        def en(*puntos):
            return cara(f, corte, puntos)
        zi = z + 0.6
        if k == 2:  # GEN: un libro abierto y el sol (salida y puesta).
            for a, b in ((0.16, 0.30), (0.44, 0.30)):
                pol(en((a, 3.4), (b, 2.6), (b, 9.4), (a, 10.2)), BLANCO, zi, ESTRUCTURA, 1.5)
                for v in (5.0, 6.6, 8.2):
                    linea(en((a + (b - a) * 0.2, v + 0.05), (a + (b - a) * 0.8, v - 0.35)), ESTRUCTURA, 0.9, zi + 0.1)
            linea(en((0.56, 2.8), (0.56, 10.2)), ACERO, 1.2, zi)
            c = en((0.76, 6.5))[0]
            ax.add_patch(mpatches.Circle(c, 1.9, facecolor=FONDO, edgecolor=NARANJA, lw=1.7, zorder=zi))
            for a in np.radians(np.arange(0, 360, 45)):
                d = np.array([np.cos(a), np.sin(a)])
                linea([c + d * 2.6, c + d * 3.8], NARANJA, 1.7, zi)
        elif k == 1:  # ENR: una carta de rutas.
            pol(en((0.14, 2.6), (0.86, 2.6), (0.80, 10.4), (0.20, 10.4)), FONDO, zi, ESTRUCTURA, 1.4)
            nodos = en((0.24, 4.2), (0.36, 8.6), (0.50, 5.0), (0.64, 8.8), (0.76, 4.6))
            for a, b in ((0, 1), (1, 2), (2, 3), (3, 4), (1, 3), (0, 2), (2, 4)):
                linea([nodos[a], nodos[b]], VERDE_AZULADO if (a, b) != (1, 3) else ACERO, 1.3, zi + 0.1,
                      ls="-" if (a, b) != (1, 3) else (0, (3, 2)))
            for n in nodos:
                ax.add_patch(mpatches.Circle(n, 0.75, facecolor=BLANCO, edgecolor=ESTRUCTURA, lw=1.4, zorder=zi + 0.2))
        else:  # AD: manga, pista y torre.
            pol(en((0.20, 1.5), (0.46, 1.5), (0.60, 9.6), (0.55, 9.6)), "#5A6B78", zi)
            linea(en((0.345, 2.2), (0.57, 9.2)), BLANCO, 1.2, zi + 0.1, ls=(0, (4, 3)))
            b = en((0.12, 2.4))[0]
            piezas.manga(ax, b[0] + 0.7, b[1] + 6.0, 6.0, llenas=5, mastil=b[1], z=zi)
            b = en((0.80, 2.0))[0]
            piezas.torre(ax, b[0], b[1], 8.4, z=zi)
    # En la tapa del primer tomo, el libro abierto dentro de un óvalo.
    c = np.array(tomos[2][0]) + (lomo + corte) / 2 + [0, h]
    ax.add_patch(mpatches.Ellipse(c, 22, 11.5, facecolor=ACERO, edgecolor=BLANCO, lw=1.6, zorder=9))
    for s in (-1, 1):
        pol([c + [0, -2.4], c + [s * 6.4, -1.0], c + [s * 6.4, 3.2], c + [0, 1.8]], BLANCO, 9.1, ESTRUCTURA, 1.3)
        for v in (-0.2, 1.0):
            linea([c + [s * 1.3, v - 0.7], c + [s * 5.2, v + 0.2]], ACERO, 0.9, 9.2)
    piezas.planeador_perspectiva(ax, 85, 71, 25)
    return guardar_svg(fig, destino("01-cap09-estructura-aip.svg"))


# --------------------------------------------------------------------------
# cap11 — Del accidente al rescate
# --------------------------------------------------------------------------
def _ondas(ax, x, y, radios, desde, hasta, color=NARANJA, z=5):
    for r in radios:
        ax.add_patch(mpatches.Arc((x, y), 2 * r, 2 * r, theta1=desde, theta2=hasta, color=color, lw=1.7, zorder=z))


def actuacion_accidente():
    """La cadena con baliza, en cinco pasos, y debajo la vía sin baliza.

    Fuente (cap11…qmd, «Las fases de emergencia» y «Balizas de emergencia»; AIP
    España, GEN 3.6). Las dos vías acaban en el mismo sitio: el despegue de los
    medios SAR.
    """
    alto = 0.80
    fig, ax = lienzo_cajas(alto)
    rotulo(ax, 50, 77.0, t("CADENA DE SUPERVIVENCIA EN CASO DE ACCIDENTE", "SURVIVAL CHAIN AFTER AN ACCIDENT"), 99,
           ha="center", fontsize=CUERPO + 3, fontweight="bold", color=ESTRUCTURA)
    rotulo(ax, 50, 72.6, t("Procedimiento de búsqueda y salvamento", "Search and rescue procedure"), 98,
           ha="center", fontsize=CUERPO)
    pasos = (
        t("Accidente o\naterrizaje\nforzoso", "Accident\nor forced\nlanding"),
        t("Activación\nde la baliza\nPLB", "PLB beacon\nactivated"),
        t("Recepción\npor satélite\n(Cospas-Sarsat)", "Received\nby satellite\n(Cospas-Sarsat)"),
        t("Alerta\nal RCC\n(DETRESFA)", "Alert to\nthe RCC\n(DETRESFA)"),
        t("Despegue\nde los\nmedios SAR", "SAR units\ntake off"),
    )
    xs = [9.4 + 20.3 * i for i in range(5)]
    for i, (x, texto) in enumerate(zip(xs, pasos)):
        ax.add_patch(mpatches.FancyBboxPatch((x - 8.7, 32), 17.4, 37, boxstyle="round,pad=0,rounding_size=1.6",
                                             facecolor=BLANCO, edgecolor=ESTRUCTURA, lw=1.4, zorder=2))
        ax.add_patch(mpatches.Rectangle((x - 8.55, 44.2), 17.1, 4.4, facecolor=NARANJA_TEXTO, edgecolor="none", zorder=3))
        rotulo(ax, x, 46.3, t(f"PASO {i + 1}", f"STEP {i + 1}"), 16, ha="center", va="center", fontsize=CUERPO,
               fontweight="bold", color=BLANCO)
        rotulo(ax, x, 38.2, texto, 16.8, ha="center", fontweight="bold")
        if i < 4:
            piezas.flecha_recta(ax, (x + 8.9, 59), (x + 11.5, 59), NARANJA, lw=2.6, punta=1.7)

    # 1. El planeador en tierra, con el ala apoyada.
    x = xs[0]
    ax.plot([x - 7, x + 7], [52.4, 52.4], color=VERDE_AZULADO, lw=2.0, zorder=3)
    piezas.planeador_perfil(ax, x, 54.4, 14.0, z=5)
    piezas.poner(ax, "M-.5 .02 L.5 .09 L.5 .06 L-.4 -.03 Z", x + 0.6, 54.8, 9.5, giro=-14, relleno=ESTRUCTURA, z=5.5)
    for dx, dy in ((-3.4, 2.6), (0, 3.6), (3.4, 2.6)):
        ax.plot([x + dx * 0.9, x + dx * 1.5], [59.4 + dy * 0.5, 59.4 + dy * 1.3], color=NARANJA, lw=2.0, zorder=5,
                solid_capstyle="round")
    # 2. La baliza personal.
    x = xs[1]
    ax.add_patch(mpatches.FancyBboxPatch((x - 2.4, 51.6), 4.8, 8.4, boxstyle="round,pad=0,rounding_size=0.8",
                                         facecolor=ESTRUCTURA, edgecolor="none", zorder=4))
    ax.add_patch(mpatches.Rectangle((x - 1.4, 56.2), 2.8, 2.2, facecolor=NARANJA, edgecolor="none", zorder=4.1))
    for v in (52.8, 54.2):
        ax.plot([x - 1.4, x + 1.4], [v, v], color=AZUL_CLARO, lw=1.2, zorder=4.1)
    ax.plot([x, x], [60, 64], color=ESTRUCTURA, lw=2.2, zorder=4)
    for a, b in ((-38, 38), (142, 218)):
        _ondas(ax, x, 64, (2.2, 3.9, 5.6), a, b)
    # 3. El satélite.
    x = xs[2]
    for d, c in (("M-.5 -.11 h.32 v.22 h-.32 Z M.18 -.11 h.32 v.22 h-.32 Z", VERDE_AZULADO),
                 ("M-.13 -.13 h.26 v.26 h-.26 Z", ESTRUCTURA),
                 ("M-.18 -.015 h.36 v.03 h-.36 Z", ESTRUCTURA)):
        piezas.poner(ax, d, x + 1.2, 61.6, 13.5, giro=-42, relleno=c, borde=BLANCO, lw=0.7, z=4)
    piezas.poner(ax, "M-.1 0 C-.1 -.09 .1 -.09 .1 0 Z", x - 1.0, 59.0, 17, giro=-42, relleno=ACERO, z=4.2)
    _ondas(ax, x - 1.4, 58.6, (2.4, 4.0, 5.6), 195, 260)
    # 4. El centro coordinador.
    x = xs[3]
    ax.plot([x - 7.4, x + 7.4], [51.6, 51.6], color=ESTRUCTURA, lw=1.6, zorder=4)
    ax.add_patch(mpatches.Rectangle((x - 7, 51.6), 6.4, 4.4, facecolor=ACERO, edgecolor="none", zorder=4))
    for dx in (-6.1, -3.4):
        ax.add_patch(mpatches.Rectangle((x + dx, 53), 1.8, 1.6, facecolor=AZUL_CLARO, edgecolor="none", zorder=4.1))
    _antena(ax, x + 2.6, 51.6, 10)
    _ondas(ax, x + 5.6, 60.4, (2.0, 3.6, 5.2), 62, 118)
    # 5. El helicóptero, con el morro a la izquierda.
    x = xs[4]
    piezas.poner(ax, "M-.46 -.04 C-.44 .1 -.32 .17 -.14 .17 L.06 .17 C.14 .16 .18 .08 .22 .06 L.47 .1 "
                     "L.5 .22 L.545 .22 L.53 .03 L.24 -.05 C.18 -.13 .1 -.16 -.02 -.16 L-.26 -.16 "
                     "C-.38 -.15 -.45 -.12 -.46 -.04 Z", x - 0.2, 57.4, 12.6, relleno=ESTRUCTURA, z=4)
    piezas.poner(ax, "M-.42 -.02 C-.4 .08 -.32 .125 -.22 .125 L-.22 -.02 Z M-.17 .12 h.13 v-.13 h-.13 Z",
                 x - 0.2, 57.4, 12.6, relleno=AZUL_CLARO, z=4.1)
    ax.plot([x - 1.0, x - 1.0], [59.4, 61.4], color=ESTRUCTURA, lw=2.2, zorder=4)
    ax.plot([x - 7.2, x + 5.2], [61.4, 61.4], color=ESTRUCTURA, lw=2.2, zorder=4, solid_capstyle="round")
    ax.add_patch(mpatches.Circle((x + 6.4, 60.0), 1.15, facecolor="none", edgecolor=ESTRUCTURA, lw=1.4, zorder=4))
    ax.plot([x - 6.2, x + 2.4], [53.8, 53.8], color=ESTRUCTURA, lw=1.8, zorder=4, solid_capstyle="round")
    for dx in (-4.0, 0.4):
        ax.plot([x + dx, x + dx], [53.8, 55.8], color=ESTRUCTURA, lw=1.4, zorder=3.9)
    for dx in (-4.4, -1.8, 0.8):
        ax.plot([x + dx, x + dx - 0.9], [52.4, 50.0], color=NARANJA, lw=1.7, zorder=4, solid_capstyle="round")

    rotulo(ax, 49, 26.6, t("EJEMPLO SIN BALIZA · ACTUACIÓN DEL ATC O DEL RCC", "EXAMPLE WITHOUT A BEACON · ACTION BY ATC OR RCC"),
           72, ha="center", fontsize=CUERPO, fontweight="bold", color=ESTRUCTURA)
    fases = (
        (t("SIN NOTICIAS", "NO NEWS"), t("El planeador\nno llega a\nsu destino", "The sailplane\ndoes not reach\nits destination")),
        ("INCERFA", t("El RCC\nrecaba\ninformación", "The RCC\ngathers\ninformation")),
        ("ALERFA", t("Se preparan\nlos equipos\nSAR", "SAR teams\nget ready")),
        ("DETRESFA", t("Se necesita\nayuda\ninmediata", "Immediate\nhelp is\nneeded")),
    )
    for i, (x, (titulo, texto)) in enumerate(zip(xs, fases)):
        ax.add_patch(mpatches.FancyBboxPatch((x - 8.7, 3), 17.4, 17, boxstyle="round,pad=0,rounding_size=1.6",
                                             facecolor=AZUL_PALIDO, edgecolor=ESTRUCTURA, lw=1.4, zorder=2))
        rotulo(ax, x, 16.8, titulo, 16.4, ha="center", fontsize=MENOR, fontweight="bold", color=ESTRUCTURA)
        rotulo(ax, x, 9.2, texto, 16.4, ha="center")
        if i < 3:
            piezas.flecha_recta(ax, (x + 8.9, 11.5), (x + 11.5, 11.5), NARANJA, lw=2.6, punta=1.7)
    piezas.flecha_recta(ax, (xs[0], 32), (xs[0], 20.6), ESTRUCTURA, lw=2.0)
    ax.plot([xs[3] + 8.7, xs[4], xs[4]], [11.5, 11.5, 29], color=ESTRUCTURA, lw=2.0, zorder=3)
    piezas.flecha_recta(ax, (xs[4], 26), (xs[4], 31.6), ESTRUCTURA, lw=2.0)
    return guardar_svg(fig, destino("01-cap11-actuacion-accidente.svg"))


# --------------------------------------------------------------------------
# cap11 — Señales tierra-aire
# --------------------------------------------------------------------------
def senales_socorro():
    """Las cinco señales de los supervivientes, en un claro del bosque.

    Fuente: AIP España, GEN 3.6, 6.2.2 («Para uso de los supervivientes»): V,
    necesitamos ayuda; X, necesitamos ayuda médica; N, no; Y, sí; flecha,
    avanzamos en esta dirección.
    """
    alto = 0.96
    fig, ax = lienzo_cajas(alto)
    rotulo(ax, 50, 92.8, t("SEÑALES TIERRA-AIRE", "GROUND-TO-AIR SIGNALS"), 98, ha="center", fontsize=CUERPO + 5,
           fontweight="bold", color=ESTRUCTURA)
    rotulo(ax, 50, 88.0, t("Se hacen en el suelo para que se vean desde el aire", "Laid out on the ground to be seen from the air"),
           98, ha="center", fontsize=CUERPO)
    claro = mpatches.Rectangle((1, 1), 98, 84, facecolor="#D5E6DE", edgecolor="none", zorder=1)
    ax.add_patch(claro)
    # El bosque: copas alternas en el borde, recortadas al claro.
    copas = [(x, y) for x in np.arange(1, 100, 5.4) for y in (1.6, 84.4)] + \
            [(x, y) for y in np.arange(6, 84, 5.4) for x in (1.2, 98.8)]
    for k, (x, y) in enumerate(copas):
        for r, c, z in ((3.9 + 0.7 * (k % 3 == 0), "#0F5C53", 1.2), (2.9 + 0.5 * (k % 3 == 1), VERDE_AZULADO, 1.3)):
            disco = mpatches.Circle((x + 0.5 * (k % 2), y), r, facecolor=c, edgecolor="none", zorder=z)
            ax.add_patch(disco); disco.set_clip_path(claro)

    def senal(cx, cy, tam, trazos, titulo, texto, borde):
        """Tarjeta con la señal hecha de tiras blancas; (cx, cy) es el centro de la señal."""
        lado = tam * 1.55
        ax.add_patch(mpatches.FancyBboxPatch((cx - lado / 2, cy - lado / 2), lado, lado,
                                             boxstyle="round,pad=0,rounding_size=1.4", facecolor="#B9D5C8",
                                             edgecolor=borde, lw=2.2, zorder=2))
        for lw, c, z in ((10.5, ESTRUCTURA, 3), (8.0, BLANCO, 3.1)):
            for trazo in trazos:
                ax.plot([cx + a * tam for a, _ in trazo], [cy + b * tam for _, b in trazo], color=c, lw=lw,
                        solid_capstyle="round", solid_joinstyle="round", zorder=z)
        renglones = titulo.count("\n") + 1
        h = 1.8 + 3.0 * renglones
        y = cy - lado / 2 - 1.2 - h / 2
        caja(ax, cx, y, 26.6, h, titulo, relleno=ESTRUCTURA, borde="none", color_texto=BLANCO, tam=MENOR, negrita=True)
        rotulo(ax, cx, y - h / 2 - 1.2, texto, 27.4, ha="center", va="top")

    v, d = 0.42, 0.34
    senal(30, 68.0, 13.5, [[(-d, v), (0, -v), (d, v)]], t("V – Necesito ayuda", "V – I need help"),
          t("Requiere asistencia\ninmediata", "Requires immediate\nassistance"), NARANJA)
    senal(70, 68.0, 13.5, [[(-d, v), (d, -v)], [(d, v), (-d, -v)]], t("X – Ayuda médica", "X – Medical help"),
          t("Heridos,\nnecesita médico", "Injured,\ndoctor needed"), NARANJA)
    senal(20.5, 33.5, 12, [[(-d, -v), (-d, v), (d, -v), (d, v)]], t("N – No / negativo", "N – No / negative"),
          t("Respuesta o\ncondición negativa", "Negative answer\nor condition"), ESTRUCTURA)
    senal(50, 33.5, 12, [[(-d, v), (0, 0), (d, v)], [(0, 0), (0, -v)]], t("Y – Sí / afirmativo", "Y – Yes / affirmative"),
          t("Respuesta o\ncondición afirmativa", "Affirmative answer\nor condition"), ESTRUCTURA)
    senal(79.5, 33.5, 12, [[(-0.45, 0), (0.42, 0)], [(0.14, 0.26), (0.42, 0), (0.14, -0.26)]],
          t("→ – Procedemos\nen esta dirección", "→ – Proceeding\nin this direction"),
          t("Flecha indicando\nrumbo", "Arrow showing\nheading"), ESTRUCTURA)
    return guardar_svg(fig, destino("01-cap11-senales-socorro.svg"))


# --------------------------------------------------------------------------
# cap12 — Safety y security
# --------------------------------------------------------------------------
def safety_security():
    """Dos columnas: lo que evita accidentes y lo que evita actos ilícitos.

    Fuente (cap12…qmd, «Safety vs security» y «Tu responsabilidad en aviación
    general»; Reglamento (CE) n.º 300/2008, art. 3).
    """
    alto = 0.96
    fig, ax = lienzo_cajas(alto)
    A, B = ESTRUCTURA, NARANJA
    ax.plot([50, 50], [2, 94], color=ACERO, lw=1.6, zorder=1)

    def linea(puntos, color, lw=2.0, z=4, **kw):
        ax.plot(*zip(*puntos), color=color, lw=lw, zorder=z, solid_capstyle="round", solid_joinstyle="round", **kw)

    def rect(x, y, w, h, color, relleno=BLANCO, lw=2.0, z=3, radio=0.8):
        ax.add_patch(mpatches.FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={radio}",
                                             facecolor=relleno, edgecolor=color, lw=lw, zorder=z))

    def candado(x, y, w, color=B, z=6):
        """Candado con su cuerpo centrado en (x, y)."""
        ax.add_patch(mpatches.Arc((x, y + w * 0.38), w * 0.62, w * 0.84, theta1=0, theta2=180, color=color, lw=2.4, zorder=z))
        rect(x - w / 2, y - w * 0.4, w, w * 0.8, FONDO, color, 1.0, z + 0.1, w * 0.1)
        ax.add_patch(mpatches.Circle((x, y + w * 0.06), w * 0.1, facecolor=BLANCO, edgecolor="none", zorder=z + 0.2))
        linea([(x, y), (x, y - w * 0.18)], BLANCO, 1.8, z + 0.2)

    for x, titulo, texto, color in (
            (24.5, t("Safety: seguridad\noperacional", "Safety"), t("Evitar accidentes no intencionados", "Avoiding unintended accidents"), ESTRUCTURA),
            (75.5, t("Security: seguridad\nde la aviación", "Security"), t("Protegerse de actos ilícitos", "Protection against unlawful acts"), NARANJA_TEXTO)):
        rotulo(ax, x, 90.0, titulo, 47, ha="center", fontsize=CUERPO + t(4, 8), fontweight="bold", color=color)
        rotulo(ax, x, 83.0, texto, 47, ha="center")
    for x, y, texto in (
            (12, 60.0, t("Inspección\nprevuelo", "Pre-flight\ninspection")), (37, 60.0, t("Mantenimiento", "Maintenance")),
            (12, 8.4, t("Ver y evitar", "See and avoid")), (37, 8.4, t("Notificar\nsucesos", "Reporting\noccurrences")),
            (63, 60.0, t("Control de\nacceso", "Access\ncontrol")), (88, 60.0, t("Planeador\ncerrado", "Glider\nlocked")),
            (63, 8.4, t("¿Lo ha tocado\nalguien?", "Has anyone\ntampered\nwith it?")), (88, 8.4, t("Artículos\nprohibidos", "Prohibited\narticles"))):
        rotulo(ax, x, y, texto, 23, ha="center", va="top", fontweight="bold")

    # Inspección prevuelo: la lista de comprobación.
    rect(6, 62.6, 12, 15, A)
    rect(9.6, 76.2, 4.8, 2.6, A, A, 1.0, 4, 0.6)
    for v in (73.4, 69.8, 66.2):
        linea([(7.6, v), (8.5, v - 0.9), (10.0, v + 1.0)], VERDE_AZULADO, 2.0)
        linea([(11.4, v), (16.2, v)], A, 1.7)
    # Mantenimiento: la llave sobre el ala.
    piezas.poner(ax, "M-.5 -.17 C-.52 -.06 -.47 0 -.4 .02 L.44 .24 C.5 .24 .52 .16 .47 .12 L-.3 -.24 C-.4 -.28 -.48 -.26 -.5 -.17 Z",
                 37, 70.6, 22, relleno=AZUL_PALIDO, borde=A, lw=2.0, z=3)
    linea([(30.4, 69.4), (33.4, 65.6)], A, 1.4, 3.1)
    piezas.poner(ax, "M-.06 -.5 C-.1 -.56 .1 -.56 .06 -.5 L.06 .16 C.2 .22 .24 .4 .14 .52 L.06 .34 L-.06 .34 L-.14 .52 "
                     "C-.24 .4 -.2 .22 -.06 .16 Z", 38.6, 68.4, 12.5, giro=38, relleno=A, borde=FONDO, lw=1.4, z=5)
    piezas.planeador_perspectiva(ax, 25, 44, 42)
    # Ver y evitar: el ojo y dos planeadores.
    piezas.poner(ax, "M-.5 0 C-.25 .32 .25 .32 .5 0 C.25 -.32 -.25 -.32 -.5 0 Z", 12, 24, 16, relleno=BLANCO, borde=A, lw=2.2, z=3)
    ax.add_patch(mpatches.Circle((12, 24), 3.1, facecolor=VERDE_AZULADO, edgecolor=A, lw=1.4, zorder=4))
    ax.add_patch(mpatches.Circle((12, 24), 1.4, facecolor=A, edgecolor="none", zorder=4.1))
    piezas.planeador_perfil(ax, 6.4, 13.4, 10); piezas.planeador_perfil(ax, 18, 15.6, 10, espejo=True)
    # Notificar: el parte que se envía.
    piezas.poner(ax, "M-.36 -.5 L.36 -.5 L.36 .28 L.14 .5 L-.36 .5 Z", 35.4, 19.4, 17, relleno=BLANCO, borde=A, lw=2.0, z=3)
    piezas.poner(ax, "M.14 .5 L.14 .28 L.36 .28", 35.4, 19.4, 17, relleno="none", borde=A, lw=2.0, z=3.1)
    for v, w in ((23.4, 5.6), (20.6, 9.2), (17.8, 9.2), (15.0, 4.6)):
        linea([(31.0, v), (31.0 + w, v)], A, 1.7)
    piezas.flecha_recta(ax, (37.0, 14.4), (45.6, 14.4), VERDE_AZULADO, lw=4.0, punta=3.0)

    # Control de acceso: la valla, la puerta y la acreditación.
    for x in (52.4, 58.4, 66.6, 72.6):
        linea([(x, 63.0), (x, 78.2)], B, 2.2)
    for x0, x1 in ((52.4, 58.4), (66.6, 72.6)):
        for v in np.arange(63.6, 76.2, 3.0):
            linea([(x0, v), (x1, v + 3.0)], B, 0.9, 3); linea([(x0, v + 3.0), (x1, v)], B, 0.9, 3)
    rect(58.4, 63.0, 8.2, 14.0, B, FONDO, 2.0, 3.2, 0.1)
    ax.add_patch(mpatches.Circle((60.0, 70), 0.55, facecolor=B, edgecolor="none", zorder=3.4))
    rect(64.2, 61.8, 10, 6.6, B, BLANCO, 2.0, 5)
    ax.add_patch(mpatches.Circle((66.8, 66.1), 0.95, facecolor=B, edgecolor="none", zorder=5.1))
    ax.add_patch(mpatches.Wedge((66.8, 63.2), 1.7, 0, 180, facecolor=B, edgecolor="none", zorder=5.1))
    for v in (66.2, 64.2):
        linea([(69.6, v), (72.6, v)], B, 1.4, 5.1)
    # Planeador cerrado: el morro con la cabina y el candado.
    piezas.poner(ax, "M-.5 -.06 C-.44 .08 -.26 .2 -.04 .2 C.16 .19 .3 .1 .5 .09 L.5 -.1 C.2 -.16 -.1 -.2 -.32 -.17 C-.44 -.15 -.52 -.12 -.5 -.06 Z",
                 87.4, 71, 23, relleno=BLANCO, borde=B, lw=2.2, z=3)
    piezas.poner(ax, "M-.36 .04 C-.26 .14 -.14 .17 -.03 .165 C.06 .16 .14 .12 .2 .09 L.12 .02 L-.3 .01 Z",
                 87.4, 71, 23, relleno="#F9D3B8", borde=B, lw=1.6, z=3.1)
    candado(92.4, 66.2, 6.4)
    # El hangar cerrado.
    ax.add_patch(mpatches.Polygon([(55, 30.6), (55, 44), (75.5, 53), (96, 44), (96, 30.6)], closed=True, facecolor="#FBE6D8",
                                  edgecolor=B, lw=2.4, joinstyle="round", zorder=3))
    for x in (57.6, 60.2, 90.8, 93.4):
        linea([(x, 31), (x, 44.6)], B, 1.0, 3.1)
    rect(62.6, 30.6, 25.8, 13.0, B, BLANCO, 2.2, 3.2, 0.1)
    for v in (33.8, 37.0, 40.2):
        linea([(62.8, v), (88.2, v)], B, 0.9, 3.3)
    candado(75.5, 36.0, 7.6)
    linea([(53, 30.6), (98, 30.6)], B, 2.4)
    # ¿Lo ha tocado alguien?: un cable cortado bajo la lupa.
    linea([(68.0, 14.2), (71.8, 10.6)], B, 5.0, 4)
    ax.add_patch(mpatches.Circle((63.4, 18.8), 6.2, facecolor=BLANCO, edgecolor=B, lw=2.6, zorder=4.1))
    linea([(52.6, 19.6), (61.4, 19.0)], B, 2.4, 4.3); linea([(65.4, 18.6), (74.2, 18.0)], B, 2.4, 4.3)
    for x0, y0, s in ((61.4, 19.0, 1), (65.4, 18.6, -1)):
        for dy in (1.3, 0, -1.3):
            linea([(x0, y0), (x0 + 1.4 * s, y0 + dy)], B, 1.2, 4.3)
    # Artículos prohibidos: la maleta y la navaja tachada.
    rect(80, 11.6, 16, 12.6, B, BLANCO, 2.2, 3)
    linea([(85, 24.4), (85, 26.4), (91, 26.4), (91, 24.4)], B, 2.2)
    piezas.poner(ax, "M-.5 .06 L.02 .1 L.02 -.1 C-.2 -.1 -.4 -.06 -.5 .06 Z M.05 .1 L.46 .1 C.52 .08 .52 -.08 .46 -.1 L.05 -.1 Z",
                 88, 17.9, 8.2, giro=-28, relleno=ESTRUCTURA, z=4)
    ax.add_patch(mpatches.Circle((88, 17.9), 4.9, facecolor="none", edgecolor=B, lw=2.4, zorder=5))
    c = 4.9 * np.cos(np.pi / 4)
    linea([(88 - c, 17.9 + c), (88 + c, 17.9 - c)], B, 2.4, 5)
    return guardar_svg(fig, destino("01-cap12-safety-security.svg"))


# --------------------------------------------------------------------------
# cap12 — Etiquetas de mercancías peligrosas
# --------------------------------------------------------------------------
def mercancias_peligrosas():
    """Las etiquetas de las clases 3, 6.1, 8 y 9, con sus colores reglamentarios.

    Fuente: Reglamentación Modelo de la ONU, 24.ª ed. revisada, 5.2.2.2.2, que
    recogen el ADR y las Instrucciones Técnicas de la OACI. Clase 3: llama negra o
    blanca sobre rojo. Clase 6.1: calavera y tibias negras sobre blanco y la cifra
    «6». Clase 8: líquidos que caen de dos tubos sobre una mano y un metal; mitad
    superior blanca, inferior negra con reborde blanco. Clase 9: siete franjas
    verticales en la mitad superior y el «9» subrayado, el único que lo lleva.

    ⚠️ Aquí no manda la paleta: el naranja es de los explosivos (clase 1).
    """
    alto = 1.0
    fig, ax = lienzo_cajas(alto)
    NEGRO, ROJO = "#000000", "#D0101C"
    R, r = 24.0, 21.4

    def rombo(cx, cy, relleno, tinta):
        """Etiqueta en blanco y su línea interior; devuelve el rombo interior."""
        for radio, fondo, borde, lw, z in ((R, relleno, NEGRO, 1.0, 2), (r, "none", tinta, 1.7, 6)):
            pieza = mpatches.Polygon([(cx, cy + radio), (cx + radio, cy), (cx, cy - radio), (cx - radio, cy)], closed=True,
                                     facecolor=fondo, edgecolor=borde, lw=lw, joinstyle="miter", zorder=z)
            ax.add_patch(pieza)
        return pieza

    def cifra(cx, cy, n, color):
        ax.text(cx, cy, n, ha="center", va="center", fontsize=CUERPO + 9, fontweight="bold", color=color, zorder=7)

    letrero = lambda x, y, s, ancho, color, tam=CUERPO + 2: rotulo(ax, x, y, s, ancho, ha="center", fontsize=tam,
                                                                 fontweight="bold", color=color)
    # Clase 3.
    x, y = 25.5, 75
    rombo(x, y, ROJO, BLANCO)
    piezas.poner(ax, "M-.1 -.5 C-.42 -.44 -.5 -.12 -.36 .1 C-.34 0 -.3 -.06 -.24 -.08 C-.3 .16 -.2 .34 -.02 .54 "
                     "C-.04 .38 .02 .3 .1 .22 C.12 .3 .1 .34 .08 .4 C.28 .26 .34 .06 .3 -.08 C.36 -.06 .38 0 .38 .06 "
                     "C.52 -.18 .4 -.44 .1 -.5 C.2 -.4 .2 -.28 .12 -.2 C.12 -.28 .08 -.32 .04 -.34 C.06 -.2 -.02 -.12 -.08 -.02 "
                     "C-.1 -.14 -.14 -.18 -.18 -.22 C-.24 -.34 -.2 -.44 -.1 -.5 Z", x, y + 8.6, 13.5, relleno=BLANCO, z=4)
    ax.plot([x - 5.6, x + 5.6], [y + 0.9] * 2, color=BLANCO, lw=2.4, zorder=4)
    letrero(x, y - 3.6, t("LÍQUIDO\nINFLAMABLE", "FLAMMABLE\nLIQUID"), 30, BLANCO)
    cifra(x, y - 13.8, "3", BLANCO)
    # Clase 6.1.
    x, y = 74.5, 75
    rombo(x, y, BLANCO, NEGRO)
    for a in (24, -24):
        d = np.array([np.cos(np.radians(a)), np.sin(np.radians(a))]); n = np.array([-d[1], d[0]])
        c = np.array([x, y + 4.4])
        ax.plot(*zip(c - d * 7.2, c + d * 7.2), color=NEGRO, lw=4.0, zorder=3)
        for s in (-1, 1):
            for m in (-1, 1):
                ax.add_patch(mpatches.Circle(c + d * 7.6 * s + n * 0.85 * m, 1.05, facecolor=NEGRO, edgecolor="none", zorder=3))
    piezas.poner(ax, "M-.36 .02 C-.52 .46 -.22 .62 0 .62 C.22 .62 .52 .46 .36 .02 C.32 -.06 .24 -.08 .22 -.12 L.2 -.34 "
                     "C.1 -.4 -.1 -.4 -.2 -.34 L-.22 -.12 C-.24 -.08 -.32 -.06 -.36 .02 Z", x, y + 9.0, 11.0,
                 relleno=NEGRO, borde=BLANCO, lw=1.6, z=4)
    for s in (-1, 1):
        ax.add_patch(mpatches.Ellipse((x + 1.75 * s, y + 10.4), 2.3, 2.6, facecolor=BLANCO, edgecolor="none", zorder=4.1))
    piezas.poner(ax, "M0 .12 L.07 -.03 L-.07 -.03 Z", x, y + 8.3, 11.0, relleno=BLANCO, z=4.1)
    for dx in (-1.1, 0, 1.1):
        ax.plot([x + dx] * 2, [y + 5.4, y + 6.9], color=BLANCO, lw=1.0, zorder=4.1)
    letrero(x, y - 3.6, t("TÓXICO", "TOXIC"), 30, NEGRO, CUERPO + 5)
    cifra(x, y - 13.8, "6", NEGRO)
    # Clase 8.
    x, y = 25.5, 25
    rombo(x, y, BLANCO, NEGRO)
    ax.add_patch(mpatches.Polygon([(x - r + 0.35, y - 0.2), (x + r - 0.35, y - 0.2), (x, y - r + 0.15)], closed=True,
                                  facecolor=NEGRO, edgecolor="none", zorder=3))
    for s in (-1, 1):
        # Tubos de ensayo con la boca hacia fuera, que gotean.
        comun = dict(giro=-24 * s, espejo=s < 0)
        piezas.poner(ax, "M-.44 .15 L.5 .15 L.5 -.15 L-.44 -.15 C-.56 -.12 -.56 .12 -.44 .15 Z", x + 4.4 * s, y + 13.0, 7.0,
                     relleno=BLANCO, borde=NEGRO, lw=1.5, z=4, **comun)
        piezas.poner(ax, "M-.42 -.12 L.48 -.12 L-.1 .06 L-.45 .03 Z", x + 4.4 * s, y + 13.0, 7.0, relleno=NEGRO, z=4.1, **comun)
        for v in (9.6, 7.0):
            piezas.poner(ax, "M0 .6 C.08 .3 .36 .1 .36 -.14 C.36 -.6 -.36 -.6 -.36 -.14 C-.36 .1 -.08 .3 0 .6 Z",
                         x + 8.0 * s, y + v, 1.5, relleno=NEGRO, z=4)
        for dx in (-2.0, 2.0):
            xs = np.linspace(0, 2.6, 20)
            ax.plot(x + 8.0 * s + dx + 0.35 * np.sin(xs * 3.2), y + 5.2 + xs, color=NEGRO, lw=1.0, zorder=4)
    # El metal, mordido por el líquido, y la mano.
    piezas.poner(ax, "M-13 1.3 L-13 4.2 L-9.6 4.2 L-9.0 3.2 L-8.2 3.6 L-7.6 2.7 L-6.8 3.5 L-6.2 4.2 L-3 4.2 L-3 1.3 Z",
                 x, y, 1, relleno=NEGRO, z=4)
    piezas.poner(ax, "M2.6 1.7 L5.4 1.3 L10.0 1.3 C11.4 1.4 13.4 2.2 14.4 3.1 C14.8 3.7 14.0 4.0 13.4 3.7 L11.4 2.9 "
                     "L13.2 4.5 C13.5 5.1 12.8 5.3 12.3 5.0 L9.9 3.5 L9.0 4.0 L8.0 3.1 L7.0 4.2 L4.6 4.3 L2.6 3.9 Z",
                 x, y, 1, relleno=NEGRO, z=4)
    letrero(x, y - 4.0, t("CORROSIVO", "CORROSIVE"), 30, BLANCO, CUERPO + 3)
    cifra(x, y - 12.6, "8", BLANCO)
    # Clase 9.
    x, y = 74.5, 25
    dentro = rombo(x, y, BLANCO, NEGRO)
    w = 2 * r / 14.4
    for k in range(-3, 4):
        franja = mpatches.Rectangle((x + 2 * w * k - w / 2, y), w, r, facecolor=NEGRO, edgecolor="none", zorder=3)
        ax.add_patch(franja)
        franja.set_clip_path(mpatches.Polygon(dentro.get_xy(), closed=True, transform=ax.transData))
    ax.plot([x - r, x + r], [y, y], color=NEGRO, lw=1.0, zorder=3)
    letrero(x, y - 5.6, t("MATERIAS PELIGROSAS\nDIVERSAS\nMISCELÁNEO", "DANGEROUS GOODS\nMISCELLANEOUS"), 31, NEGRO, MENOR)
    cifra(x, y - 13.8, "9", NEGRO)
    ax.plot([x - 1.5, x + 1.5], [y - 15.9] * 2, color=NEGRO, lw=1.8, zorder=7)
    return guardar_svg(fig, destino("01-cap12-mercancias-peligrosas.svg"))


FIGURAS = {
    "01-cap08-dependencias-atc": dependencias_atc,
    "01-cap09-estructura-aip": estructura_aip,
    "01-cap11-actuacion-accidente": actuacion_accidente,
    "01-cap11-senales-socorro": senales_socorro,
    "01-cap12-safety-security": safety_security,
    "01-cap12-mercancias-peligrosas": mercancias_peligrosas,
    "01-cap01-libertades-chicago": libertades_aire,
    "01-cap03-ubicacion-matricula": ubicacion_matricula,
    "01-cap05-preferencias-paso-ladera": preferencias_ladera,
    "01-cap05-alturas-minimas": alturas_minimas,
    "01-cap10-circuito-transito": circuito_transito,
    "01-cap05-prioridades-paso": prioridades_paso,
    "01-cap07-clases-espacio-aereo": clases_espacio_aereo,
    "01-cap02-certificado-aeronavegabilidad": certificado_aeronavegabilidad,
    "01-cap10-senales-aerodromo": senales_aerodromo,
    "01-cap01-estructura-normativa-easa": estructura_normativa_easa,
    "01-cap04-recencia-requisitos": recencia_requisitos,
    "01-cap08-fases-emergencia": fases_emergencia,
    "01-cap09-ejemplo-notam": ejemplo_notam,
    "01-cap02-ciclo-arc": ciclo_arc,
    "01-cap04-validez-medical": validez_medical,
    "01-cap06-minimos-vmc": minimos_vmc,
    "01-cap10-manga-viento": manga_viento,
    "01-cap13-piramide-sucesos": piramide_sucesos,
    "01-cap06-regla-semicircular": regla_semicircular,
    "01-cap13-flujo-notificacion": flujo_notificacion,
    "01-cap14-escala-infracciones": escala_infracciones,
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
    usar_estilo(FONDO, ESTRUCTURA)
    for nombre in (argv or list(FIGURAS)):
        if nombre not in FIGURAS:
            raise SystemExit(f"No conozco «{nombre}». Disponibles: {', '.join(FIGURAS)}")
        ruta = FIGURAS[nombre]()
        print(f"✓ {ruta.name} ({ruta.stat().st_size / 1024:.0f} KB)")


if __name__ == "__main__":
    main(sys.argv)
