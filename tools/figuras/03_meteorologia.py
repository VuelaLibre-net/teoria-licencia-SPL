#!/usr/bin/env python3
"""Figuras técnicas del libro 03 — Meteorología.

Rehacen por código las figuras cuantitativas y de perfil/escala que la auditoría
del 21 de noviembre de 2026 marcó con `.corregir` (issue #75). Cada función
anota la fuente de sus datos, y su ficha `03-meteorologia/prompts/<figura>.prompt.md`
explica qué fallaba en la versión anterior.

⚠️ **Todas las cifras salen del propio capítulo y sus fuentes verificadas.**
Si el texto cambia una cifra o un umbral, hay que cambiarlo aquí y regenerar.
Se dibujan por código con `estilo.py` (Libertinus Sans, fondo blanco, paleta
técnica cerrada y ancho fijo de 15 cm a 330 ppp para garantizar ≥ 9 pt al
imprimirse con `width="100%"`).

Los rótulos van en los dos idiomas con `t(español, inglés)`: la edición inglesa
(`en/03-meteorology/`) comparte datos y geometría y sólo cambia el texto y el
formato de los números (punto decimal y coma de millar).

Uso:
    python3 tools/figuras/03_meteorologia.py [--lang en|all] [nombre ...]
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import matplotlib.patches as mpatches
import numpy as np

from estilo import (
    CUERPO, ESTRUCTURA, FONDO, MENOR, RESISTENCIA, SEGURA,
    SUSTENTACION, TEXTO, guardar, lienzo, usar_estilo,
)

# Tonos planos de apoyo sobre blanco (coherentes con 01_derecho_aereo.py).
BANDA_CLARA = "#F2F6FA"
BANDA_MEDIA = "#E6EFF8"
BANDA_SOLAPE = "#D4E3F2"
NUBE_CLARA = "#E8F0F8"
NUBE_MEDIA = "#CFDCEB"
NUBE_OSCURA = "#9EB4CC"
AMBIENTE = "#64748B"
REJILLA = "#E2E8F0"
SUELO = "#E3E6EA"

RAIZ = Path(__file__).resolve().parent.parent.parent
DESTINOS = {
    "es": RAIZ / "03-meteorologia" / "imagenes",
    "en": RAIZ / "en" / "03-meteorology" / "imagenes",
}
IDIOMA = "es"


def t(es, en):
    """Devuelve el rótulo en el idioma activo."""
    return en if IDIOMA == "en" else es


def destino(nombre):
    return DESTINOS[IDIOMA] / nombre


def fmt_int(n):
    """Formatea un entero con separador de millar según idioma."""
    s = f"{int(n):,}"
    return s if IDIOMA == "en" else s.replace(",", ".")


# --------------------------------------------------------------------------
# Helpers gráficos reutilizables
# --------------------------------------------------------------------------
def dibujar_cumulo(ax, cx, base_y, ancho, alto, relleno=NUBE_CLARA,
                   borde=ESTRUCTURA, lw=1.1, zorder=4):
    """Dibuja un cúmulo plano de base recta mediante cúpulas unidas."""
    xs_top = np.linspace(-0.5, 0.5, 200)
    dome1 = 0.56 * np.sqrt(np.clip(1 - ((xs_top + 0.30) / 0.21) ** 2, 0, 1))
    dome2 = 1.00 * np.sqrt(np.clip(1 - ((xs_top + 0.01) / 0.27) ** 2, 0, 1))
    dome3 = 0.66 * np.sqrt(np.clip(1 - ((xs_top - 0.28) / 0.23) ** 2, 0, 1))
    ys_top = np.maximum.reduce([dome1, dome2, dome3])
    xs = cx + xs_top * ancho
    ys = base_y + ys_top * alto
    poly_x = np.concatenate([[xs[0]], xs, [xs[-1]]])
    poly_y = np.concatenate([[base_y], ys, [base_y]])
    ax.fill(poly_x, poly_y, facecolor=relleno, edgecolor=borde,
            lw=lw, joinstyle="round", zorder=zorder)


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
    fig, ax = lienzo(0.68)
    ax.set_axis_on()
    ax.set_aspect("auto")

    ax.axhspan(11000, 20000, facecolor=BANDA_CLARA, zorder=0)
    ax.grid(True, which="major", color=REJILLA, lw=0.7, zorder=1)
    ax.axhline(11000, color=ESTRUCTURA, lw=1.3, ls=(0, (5, 3)), zorder=2)

    temps = [15.0, -56.5, -56.5]
    alts = [0, 11000, 20000]
    ax.plot(temps, alts, color=ESTRUCTURA, lw=2.5, zorder=4)
    ax.plot([15.0, -56.5], [0, 11000], "o", color=ESTRUCTURA, ms=6.8,
            mfc=FONDO, mew=2.0, clip_on=False, zorder=6)

    ax.text(-16, 16200, t("Estratosfera", "Stratosphere"),
            fontsize=CUERPO + 0.5, fontweight="bold", color=ESTRUCTURA,
            ha="center", va="center", zorder=5)

    ax.annotate(
        t("Tropopausa: 11.000 m (36.090 ft), −56,5 °C",
          "Tropopause: 11,000 m (36,090 ft), −56.5 °C"),
        xy=(-56.5, 11000),
        xytext=(-45, 12150),
        fontsize=MENOR, color=TEXTO, fontweight="bold",
        ha="left", va="bottom",
        arrowprops=dict(arrowstyle="-|>,head_length=0.45,head_width=0.25",
                        color=ESTRUCTURA, lw=1.1, shrinkA=2, shrinkB=5),
        bbox=dict(boxstyle="round,pad=0.22", fc=BANDA_CLARA, ec="none"),
        zorder=6,
    )

    ax.annotate(
        t("Troposfera:\n−6,5 °C por cada 1.000 m",
          "Troposphere:\n−6.5 °C per 1,000 m"),
        xy=(-20.75, 5500),
        xytext=(-4, 6700),
        fontsize=MENOR, color=TEXTO,
        ha="left", va="center",
        arrowprops=dict(arrowstyle="-|>,head_length=0.45,head_width=0.25",
                        color=ESTRUCTURA, lw=1.1, shrinkA=2, shrinkB=4),
        bbox=dict(boxstyle="round,pad=0.22", fc=FONDO, ec="none", alpha=0.92),
        zorder=6,
    )

    ax.annotate(
        t("Nivel del mar:\n15 °C, 1013,25 hPa",
          "Sea level:\n15 °C, 1013.25 hPa"),
        xy=(15.0, 0),
        xytext=(-13, 2100),
        fontsize=MENOR, color=TEXTO, fontweight="bold",
        ha="right", va="bottom",
        arrowprops=dict(arrowstyle="-|>,head_length=0.45,head_width=0.25",
                        color=ESTRUCTURA, lw=1.1, shrinkA=2, shrinkB=6),
        bbox=dict(boxstyle="round,pad=0.22", fc=FONDO, ec="none", alpha=0.92),
        zorder=6,
    )

    ax.set_xlim(-70, 22)
    ax.set_ylim(0, 20000)

    xticks = list(range(-70, 21, 10))
    ax.set_xticks(xticks)
    ax.set_xticklabels([f"−{abs(v)}" if v < 0 else str(v) for v in xticks],
                       fontsize=MENOR)

    yticks = list(range(0, 20001, 2000))
    ax.set_yticks(yticks)
    ax.set_yticklabels([fmt_int(v) for v in yticks], fontsize=MENOR)

    ax.set_xlabel(t("Temperatura (°C)", "Temperature (°C)"),
                  fontsize=CUERPO, fontweight="bold", labelpad=6)
    ax.set_ylabel(t("Altitud (m)", "Altitude (m)"),
                  fontsize=CUERPO, fontweight="bold", labelpad=6)

    for lado in ("top", "right"):
        ax.spines[lado].set_visible(False)
    for lado in ("left", "bottom"):
        ax.spines[lado].set_linewidth(1.1)

    return guardar(fig, destino("03-cap01-atmosfera-isa.png"))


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


def _flecha_viento_hueca(ax, x, y, ux, uy, longitud, color=SUSTENTACION, zorder=7):
    """Flecha azul hueca (relleno blanco, borde azul) para el viento en superficie."""
    dx, dy = ux * longitud, uy * longitud
    flecha = mpatches.FancyArrow(
        x - dx * 0.45, y - dy * 0.45, dx, dy,
        width=0.13, head_width=0.33, head_length=0.32,
        length_includes_head=True,
        facecolor=FONDO, edgecolor=color, linewidth=1.6,
        joinstyle="miter", zorder=zorder,
    )
    ax.add_patch(flecha)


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
            fontsize=MENOR, fontweight="bold", color=ESTRUCTURA,
            ha="center", va="center",
            bbox=dict(boxstyle="round,pad=0.14", fc=FONDO, ec="none"),
            zorder=4,
        )


def gradiente_isobaras():
    """Mapa isobárico esquemático (hemisferio norte) sin costas.

    Fuente: FAA AC 00-6B (2016), §7.4–7.5; `cap02-viento.qmd`.
      * Isobaras cada 4 hPa: 1024, 1020, 1016, 1012, 1008, 1004, 1000.
      * Fuerza del gradiente: perpendicular a las isobaras, de A a B (discontinua navy).
      * Viento en superficie (HN): casi paralelo a las isobaras, sentido horario
        alrededor de A y antihorario alrededor de B, cruzando ~25° hacia B.
    """
    fig, ax = lienzo(0.66)
    ax.set_xlim(0.0, 10.6)
    ax.set_ylim(-0.75, 6.25)

    mapa_x0, mapa_x1 = 0.15, 10.45
    mapa_y0, mapa_y1 = 0.25, 6.15
    ax.add_patch(mpatches.Rectangle(
        (mapa_x0, mapa_y0), mapa_x1 - mapa_x0, mapa_y1 - mapa_y0,
        facecolor=FONDO, edgecolor=ESTRUCTURA, lw=1.0, zorder=1))

    xs = np.linspace(mapa_x0 + 0.04, mapa_x1 - 0.04, 340)
    ys = np.linspace(mapa_y0 + 0.04, mapa_y1 - 0.04, 240)
    X, Y = np.meshgrid(xs, ys)
    P = _presion_campo(X, Y)

    niveles = [1000, 1004, 1008, 1012, 1016, 1020, 1024]
    cs = ax.contour(X, Y, P, levels=niveles, colors=ESTRUCTURA,
                    linewidths=1.15, zorder=2)

    # Exactamente un rótulo por isobara, en posiciones despejadas y monótonas.
    objetivos_rotulo = {
        1024: (2.15, 4.45),
        1020: (2.15, 5.20),
        1016: (3.45, 0.90),
        1012: (4.35, 0.90),
        1008: (6.30, 5.65),
        1004: (6.30, 4.95),
        1000: (6.30, 4.25),
    }
    for idx, val in enumerate(niveles):
        _rotular_isobara(ax, cs, idx, val, objetivos_rotulo[val])

    # Centros A (H) y B (L).
    ax.text(2.15, 3.25, t("A", "H"), fontsize=16, fontweight="bold",
            color=ESTRUCTURA, ha="center", va="center", zorder=6)
    ax.text(6.25, 3.15, t("B", "L"), fontsize=16, fontweight="bold",
            color=RESISTENCIA, ha="center", va="center", zorder=6)

    # Flechas de fuerza del gradiente de presión (-grad p, perpendiculares a isobaras).
    # Ubicadas sin solapar ninguna flecha de viento.
    puntos_grad = [
        (4.02, 2.20, 0.96),   # zona central (isobaras juntas)
        (8.75, 3.65, 0.72),   # este de B (isobaras separadas)
    ]
    for px, py, largo in puntos_grad:
        gx, gy = _gradiente_numerico(px, py)
        mag = np.hypot(gx, gy)
        ux, uy = -gx / mag, -gy / mag
        ax.annotate(
            "",
            xy=(px + ux * largo * 0.55, py + uy * largo * 0.55),
            xytext=(px - ux * largo * 0.45, py - uy * largo * 0.45),
            arrowprops=dict(arrowstyle="-|>,head_length=0.5,head_width=0.28",
                            color=ESTRUCTURA, lw=1.45, ls=(0, (4, 2.5)),
                            shrinkA=0, shrinkB=0),
            zorder=5,
        )

    # Flechas de viento en superficie (HN: 65° horario desde -grad p, es decir
    # casi paralelas a las isobaras y cruzándolas ~25° hacia la baja).
    theta = np.deg2rad(65.0)
    cos_t, sin_t = np.cos(theta), np.sin(theta)

    puntos_viento = [
        (4.52, 3.50, 1.32),   # zona de isobaras juntas: flecha larga (viento fuerte)
        (6.40, 1.35, 1.00),   # sur de B: giro antihorario hacia el E-NE
        (9.15, 2.45, 0.76),   # este de B: isobaras separadas, flecha corta (flojo)
        (0.95, 2.15, 0.76),   # suroeste de A: giro horario (sube hacia NW)
    ]
    for px, py, largo in puntos_viento:
        gx, gy = _gradiente_numerico(px, py)
        mag = np.hypot(gx, gy)
        ux, uy = -gx / mag, -gy / mag
        vx = ux * cos_t + uy * sin_t
        vy = -ux * sin_t + uy * cos_t
        _flecha_viento_hueca(ax, px, py, vx, vy, largo, color=SUSTENTACION, zorder=7)

    # Anotaciones de zonas: isobaras juntas vs. isobaras separadas.
    ax.annotate(
        t("Isobaras juntas:\nviento fuerte", "Isobars close together:\nstrong wind"),
        xy=(4.02, 4.35),
        xytext=(4.15, 5.55),
        fontsize=MENOR, color=TEXTO, fontweight="bold",
        ha="center", va="center",
        bbox=dict(boxstyle="round,pad=0.28", fc=BANDA_CLARA, ec=ESTRUCTURA, lw=0.9),
        arrowprops=dict(arrowstyle="-|>,head_length=0.45,head_width=0.25",
                        color=ESTRUCTURA, lw=1.1, shrinkA=2, shrinkB=2),
        zorder=8,
    )

    ax.annotate(
        t("Isobaras separadas:\nviento flojo", "Isobars far apart:\nlight wind"),
        xy=(9.25, 3.85),
        xytext=(8.95, 5.30),
        fontsize=MENOR, color=TEXTO, fontweight="bold",
        ha="center", va="center",
        bbox=dict(boxstyle="round,pad=0.28", fc=BANDA_CLARA, ec=ESTRUCTURA, lw=0.9),
        arrowprops=dict(arrowstyle="-|>,head_length=0.45,head_width=0.25",
                        color=ESTRUCTURA, lw=1.1, shrinkA=2, shrinkB=2),
        zorder=8,
    )

    # Leyenda inferior.
    ly = -0.28
    ax.annotate(
        "", xy=(1.35, ly), xytext=(0.45, ly),
        arrowprops=dict(arrowstyle="-|>,head_length=0.5,head_width=0.28",
                        color=ESTRUCTURA, lw=1.5, ls=(0, (4, 2.5)),
                        shrinkA=0, shrinkB=0),
        zorder=6,
    )
    ax.text(1.55, ly, t("Fuerza del gradiente de presión", "Pressure gradient force"),
            fontsize=MENOR, color=TEXTO, va="center", ha="left")

    _flecha_viento_hueca(ax, 6.65, ly, 1.0, 0.0, 0.90, color=SUSTENTACION, zorder=6)
    ax.text(7.30, ly, t("Viento en superficie", "Surface wind"),
            fontsize=MENOR, color=TEXTO, va="center", ha="left")

    return guardar(fig, destino("03-cap02-gradiente-isobaras.png"))


# --------------------------------------------------------------------------
# cap02 — Circulación a través de una calle de nubes
# --------------------------------------------------------------------------
def _rodillo(ax, cx, cy, rx, ry, horario, color, lw=2.0, zorder=4):
    """Dibuja un rodillo convectivo como dos arcos con punta en el sentido de giro.

    Visto en corte, con el viento entrando en el plano del dibujo. `horario`
    indica el sentido de giro tal como lo ve el lector.
    """
    from matplotlib.path import Path as MPath

    # Cada arco cubre ~160° y deja un hueco para que se lea la punta.
    tramos = [(96, 254), (276, 434)]
    for a0, a1 in tramos:
        ang = np.radians(np.linspace(a0, a1, 60))
        if horario:
            ang = ang[::-1]
        xs = cx + rx * np.cos(ang)
        ys = cy + ry * np.sin(ang)
        camino = MPath(np.column_stack([xs, ys]))
        ax.add_patch(mpatches.FancyArrowPatch(
            path=camino,
            arrowstyle="-|>,head_length=5.5,head_width=3.2",
            color=color, lw=lw, zorder=zorder,
        ))


def _flecha_vertical(ax, x, y0, y1, color, zorder=6):
    ax.annotate(
        "", xy=(x, y1), xytext=(x, y0),
        arrowprops=dict(arrowstyle="-|>,head_length=0.7,head_width=0.38",
                        color=color, lw=3.0, shrinkA=0, shrinkB=0),
        zorder=zorder,
    )


def calles_nubes():
    """Corte transversal de dos calles de nubes: cuatro rodillos contrarrotatorios.

    Fuente: FAA Glider Flying Handbook (FAA-H-8083-13B, 2024), cap. 9,
    fig. 9-12 «Circulation across a cloud street»; `cap02-viento.qmd`.
      * La capa convectiva tiene una altura H, limitada por una inversión.
      * Entre dos calles hay unas 3H.
      * Los rodillos alternan giro antihorario–horario–antihorario–horario:
        suben juntos bajo cada hilera de cúmulos y bajan juntos en el claro.
      * El viento sopla a lo largo de las calles (perpendicular al dibujo).
    """
    fig, ax = lienzo(0.52)
    ax.set_aspect("auto")

    H = 1.0
    x_min, x_max = -0.62, 6.25
    y_min, y_max = -0.40, 1.66

    # Suelo y capa de inversión (techo de la capa convectiva).
    ax.add_patch(mpatches.Rectangle(
        (0, -0.12), 6.0, 0.12, facecolor=SUELO, edgecolor="none", zorder=1))
    ax.plot([0, 6.0], [0, 0], color=ESTRUCTURA, lw=1.4, zorder=2)
    ax.add_patch(mpatches.Rectangle(
        (0, H), 6.0, 0.16, facecolor=BANDA_MEDIA, edgecolor="none", zorder=1))
    ax.plot([0, 6.0], [H, H], color=ESTRUCTURA, lw=1.3, ls=(0, (5, 3)),
            zorder=2)
    ax.text(6.0, H + 0.08, t("Inversión: techo de la capa convectiva",
                             "Inversion: top of the convective layer"),
            fontsize=MENOR, color=ESTRUCTURA, fontweight="bold",
            ha="right", va="center", zorder=6)

    # Cúmulos de cada calle, con la cima frenada por la inversión.
    for cx in (1.5, 4.5):
        dibujar_cumulo(ax, cx=cx, base_y=0.80, ancho=1.15, alto=0.19,
                       relleno=NUBE_CLARA, borde=ESTRUCTURA, lw=1.1, zorder=5)

    # Cuatro rodillos: antihorario, horario, antihorario, horario.
    for i, cx in enumerate((0.75, 2.25, 3.75, 5.25)):
        _rodillo(ax, cx, 0.40, 0.60, 0.30, horario=bool(i % 2),
                 color=SUSTENTACION, lw=1.8, zorder=4)

    # Ascendencia bajo los cúmulos; descendencia en el claro y en los bordes.
    for x in (1.5, 4.5):
        _flecha_vertical(ax, x, 0.14, 0.70, SEGURA)
    for x in (3.0,):
        _flecha_vertical(ax, x, 0.70, 0.14, RESISTENCIA)
    for x, etiqueta, color in (
        (1.5, t("Ascendencia", "Lift"), SEGURA),
        (3.0, t("Descendencia", "Sink"), RESISTENCIA),
        (4.5, t("Ascendencia", "Lift"), SEGURA),
    ):
        ax.text(x, -0.24, etiqueta, fontsize=MENOR, fontweight="bold",
                color=color, ha="center", va="center", zorder=6)

    # Cota H (altura de la capa convectiva).
    ax.annotate("", xy=(-0.22, H), xytext=(-0.22, 0),
                arrowprops=dict(arrowstyle="<|-|>,head_length=0.45,head_width=0.22",
                                color=ESTRUCTURA, lw=1.2, shrinkA=0, shrinkB=0))
    ax.text(-0.36, H / 2, "H", fontsize=CUERPO + 2, fontweight="bold",
            color=ESTRUCTURA, ha="center", va="center")

    # Cota ≈ 3H entre calles.
    y_cota = H + 0.36
    for x in (1.5, 4.5):
        ax.plot([x, x], [H + 0.22, y_cota + 0.06], color=ESTRUCTURA, lw=0.9,
                zorder=3)
    ax.annotate("", xy=(4.5, y_cota), xytext=(1.5, y_cota),
                arrowprops=dict(arrowstyle="<|-|>,head_length=0.45,head_width=0.22",
                                color=ESTRUCTURA, lw=1.2, shrinkA=0, shrinkB=0))
    ax.text(3.0, y_cota, t("≈ 3H entre calles", "≈ 3H between streets"),
            fontsize=CUERPO, fontweight="bold", color=ESTRUCTURA,
            ha="center", va="center",
            bbox=dict(boxstyle="round,pad=0.22", fc=FONDO, ec="none"),
            zorder=6)

    # Viento entrando en el plano del dibujo (cola de flecha: ⊗).
    # Se dibuja con marcadores, en puntos de pantalla, para que el círculo no
    # se deforme con la escala distinta de los dos ejes.
    vx, vy = -0.08, y_cota
    ax.plot([vx], [vy], "o", ms=15, mfc=FONDO, mec=ESTRUCTURA, mew=1.4,
            zorder=6)
    ax.plot([vx], [vy], "x", ms=9, mec=ESTRUCTURA, mew=1.4, zorder=7)
    ax.text(vx + 0.21, vy, t("Viento a lo largo\nde las calles",
                             "Wind along\nthe streets"),
            fontsize=MENOR, color=TEXTO, ha="left", va="center", zorder=6)

    ax.set_xlim(x_min, x_max)
    ax.set_ylim(y_min, y_max)

    return guardar(fig, destino("03-cap02-calles-nubes.png"))


# --------------------------------------------------------------------------
# cap03 — Cálculo gráfico de la base de los cúmulos (DALR, Td, NCA)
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
        → (2 °C, 7.000). Corregido el 13-12-2026 (auditoría dic. 2026, PED-04): antes
        partía de 24 °C, 2 °C por debajo de la T del ejemplo, sin explicarlo.
    """
    fig, ax = lienzo(0.72)
    ax.set_axis_on()
    ax.set_aspect("auto")

    ax.grid(True, which="major", color=REJILLA, lw=0.7, zorder=0)
    ax.axhline(4000, color=ESTRUCTURA, lw=1.35, ls=(0, (5, 3)), zorder=2)

    # Cúmulo apoyado en 4.000 ft (despejado a la derecha).
    dibujar_cumulo(ax, cx=24.8, base_y=4000, ancho=6.6, alto=1550,
                   relleno=NUBE_CLARA, borde=ESTRUCTURA, lw=1.2, zorder=3)

    # Curvas exactas.
    ax.plot([26.0, 22.0, 10.0, 2.0], [0, 600, 4000, 7000],
            color=AMBIENTE, lw=1.9, ls="-.", zorder=3)
    ax.plot([16.0, 14.0], [0, 4000],
            color=SEGURA, lw=2.3, ls=(0, (5, 2.5)), zorder=4)
    ax.plot([26.0, 14.0], [0, 4000],
            color=RESISTENCIA, lw=2.6, ls="-", zorder=5)
    ax.plot([14.0, 9.5], [4000, 7000],
            color=RESISTENCIA, lw=2.6, ls="-", zorder=5)

    # Puntos marcados (clip_on=False para no cortar los de y = 0).
    ax.plot([26.0], [0], "o", color=RESISTENCIA, ms=6.2, mfc=FONDO, mew=2.0,
            clip_on=False, zorder=7)
    ax.plot([16.0], [0], "o", color=SEGURA, ms=6.2, mfc=FONDO, mew=2.0,
            clip_on=False, zorder=7)
    ax.plot([14.0], [4000], "o", color=ESTRUCTURA, ms=7.0, mfc=FONDO, mew=2.2,
            zorder=7)

    # Etiqueta de la base del cúmulo (justo bajo la línea de 4.000 ft, sin pisar la nube).
    ax.text(24.8, 3820, t("Base del cúmulo (NCA)", "Cumulus base (LCL)"),
            fontsize=MENOR, fontweight="bold", color=ESTRUCTURA,
            ha="center", va="top",
            bbox=dict(boxstyle="round,pad=0.16", fc=FONDO, ec="none", alpha=0.92),
            zorder=7)

    # Valor 14 °C en el cruce NCA, en el cuadrante superior izquierdo libre.
    ax.text(13.3, 4180, "14 °C", fontsize=MENOR, fontweight="bold",
            color=ESTRUCTURA, ha="right", va="bottom",
            bbox=dict(boxstyle="round,pad=0.14", fc=FONDO, ec="none", alpha=0.9),
            zorder=7)

    # Recuadro del cálculo (esquina superior derecha, totalmente libre).
    recuadro = t(
        "T = 26 °C, Td = 16 °C\n(26 − 16) × 400 = 4.000 ft",
        "T = 26 °C, Td = 16 °C\n(26 − 16) × 400 = 4,000 ft",
    )
    ax.text(29.5, 6950, recuadro, fontsize=MENOR, color=TEXTO, fontweight="bold",
            ha="right", va="top",
            bbox=dict(boxstyle="round,pad=0.35", fc=BANDA_CLARA, ec=ESTRUCTURA, lw=1.0),
            zorder=8)

    # Etiqueta: Burbuja saturada (SALR) — entre la curva roja y el recuadro.
    ax.annotate(
        t("Burbuja saturada:\nunos −1,5 °C por\ncada 1.000 ft (SALR)",
          "Saturated parcel:\nabout −1.5 °C per\n1,000 ft (SALR)"),
        xy=(11.3, 5800),
        xytext=(13.2, 6250),
        fontsize=MENOR, color=TEXTO,
        ha="left", va="center",
        arrowprops=dict(arrowstyle="-|>,head_length=0.45,head_width=0.25",
                        color=RESISTENCIA, lw=1.2, shrinkA=2, shrinkB=4),
        bbox=dict(boxstyle="round,pad=0.18", fc=FONDO, ec="none", alpha=0.92),
        zorder=7,
    )

    # Etiqueta: Burbuja (DALR).
    ax.annotate(
        t("Burbuja:\n−3 °C por cada 1.000 ft (DALR)",
          "Parcel:\n−3 °C per 1,000 ft (DALR)"),
        xy=(20.9, 1700),
        xytext=(21.5, 2600),
        fontsize=MENOR, color=TEXTO,
        ha="left", va="center",
        arrowprops=dict(arrowstyle="-|>,head_length=0.45,head_width=0.25",
                        color=RESISTENCIA, lw=1.2, shrinkA=2, shrinkB=4),
        bbox=dict(boxstyle="round,pad=0.18", fc=FONDO, ec="none", alpha=0.92),
        zorder=7,
    )

    # Etiqueta: Punto de rocío.
    ax.annotate(
        t("Punto de rocío:\n−0,5 °C por cada 1.000 ft",
          "Dew point:\n−0.5 °C per 1,000 ft"),
        xy=(15.0, 2000),
        xytext=(0.7, 2550),
        fontsize=MENOR, color=TEXTO,
        ha="left", va="center",
        arrowprops=dict(arrowstyle="-|>,head_length=0.45,head_width=0.25",
                        color=SEGURA, lw=1.2, shrinkA=2, shrinkB=4),
        bbox=dict(boxstyle="round,pad=0.18", fc=FONDO, ec="none", alpha=0.92),
        zorder=7,
    )

    # Etiqueta: Ambiente (arriba a la izquierda, sin solapes).
    ax.annotate(
        t("Ambiente", "Environment"),
        xy=(5.5, 5680),
        xytext=(0.8, 5200),
        fontsize=MENOR, color=TEXTO, fontweight="bold",
        ha="left", va="center",
        arrowprops=dict(arrowstyle="-|>,head_length=0.45,head_width=0.25",
                        color=AMBIENTE, lw=1.2, shrinkA=2, shrinkB=4),
        bbox=dict(boxstyle="round,pad=0.18", fc=FONDO, ec="none", alpha=0.92),
        zorder=7,
    )

    # Convergencia entre punto de rocío y burbuja a 1.000 ft.
    ax.annotate(
        "", xy=(22.8, 1000), xytext=(15.7, 1000),
        arrowprops=dict(arrowstyle="<->,head_length=0.35,head_width=0.2",
                        color=ESTRUCTURA, lw=1.05, shrinkA=0, shrinkB=0),
        zorder=6,
    )
    ax.text(14.3, 980,
            t("Se acercan 2,5 °C\npor cada 1.000 ft",
              "They close by 2.5 °C\nper 1,000 ft"),
            fontsize=MENOR, color=ESTRUCTURA, ha="right", va="center",
            bbox=dict(boxstyle="round,pad=0.18", fc=FONDO, ec="none", alpha=0.92),
            zorder=7)

    ax.set_xlim(0, 30)
    ax.set_ylim(0, 7100)

    ax.set_xticks(range(0, 31, 5))
    ax.set_xticklabels([str(v) for v in range(0, 31, 5)], fontsize=MENOR)

    yticks = list(range(0, 7001, 1000))
    ax.set_yticks(yticks)
    ax.set_yticklabels([fmt_int(v) for v in yticks], fontsize=MENOR)

    ax.set_xlabel(t("Temperatura (°C)", "Temperature (°C)"),
                  fontsize=CUERPO, fontweight="bold", labelpad=6)
    ax.set_ylabel(t("Altura sobre el aeródromo (ft)", "Height above the aerodrome (ft)"),
                  fontsize=CUERPO, fontweight="bold", labelpad=6)

    for lado in ("top", "right"):
        ax.spines[lado].set_visible(False)
    for lado in ("left", "bottom"):
        ax.spines[lado].set_linewidth(1.1)

    return guardar(fig, destino("03-cap03-base-cumulos-dalr-nca.png"))


# --------------------------------------------------------------------------
# cap04 — Los diez géneros de nubes por pisos OMM (perfil vertical)
# --------------------------------------------------------------------------
def _dibujar_cirro(ax, x, y, w=1.4):
    """Trazos filamentosos suaves para cirros (Ci)."""
    for dy, scale in ((0.34, 1.0), (0.0, 0.85), (-0.30, 0.72)):
        u = np.linspace(0, 1, 40)
        xs = x - w * 0.45 * scale + u * w * scale
        ys = y + dy + 0.15 * np.sin(u * np.pi) + 0.14 * (u ** 2)
        ax.plot(xs, ys, color=ESTRUCTURA, lw=1.3, solid_capstyle="round", zorder=4)


def _dibujar_cirrocumulo(ax, x, y, w=1.45):
    """Pequeños grumos alineados para cirrocúmulos (Cc)."""
    for row, (dy, n) in enumerate(((0.20, 5), (-0.14, 4))):
        offsets = np.linspace(-w * 0.36, w * 0.36, n)
        for ox in offsets:
            ax.add_patch(mpatches.Ellipse(
                (x + ox + (0.05 if row else 0), y + dy), 0.23, 0.20,
                facecolor=NUBE_CLARA, edgecolor=ESTRUCTURA, lw=0.85, zorder=4))


def _dibujar_velo(ax, x, y, w=1.48, h=0.38, relleno=NUBE_CLARA):
    """Velo/capa estratiforme para Cs, As o St."""
    ax.add_patch(mpatches.FancyBboxPatch(
        (x - w / 2, y - h / 2), w, h,
        boxstyle="round,pad=0,rounding_size=0.14",
        facecolor=relleno, edgecolor=ESTRUCTURA, lw=0.95, zorder=4))


def _dibujar_altocumulo(ax, x, y):
    """Glóbulos medianos para altocúmulos (Ac)."""
    for ox, oy, rx, ry in ((-0.42, 0.08, 0.40, 0.30), (0.0, 0.16, 0.48, 0.34),
                           (0.42, 0.05, 0.40, 0.28), (-0.20, -0.17, 0.42, 0.26),
                           (0.22, -0.17, 0.42, 0.26)):
        ax.add_patch(mpatches.Ellipse(
            (x + ox, y + oy), rx, ry,
            facecolor=NUBE_CLARA, edgecolor=ESTRUCTURA, lw=0.95, zorder=4))


def _dibujar_lluvia(ax, x0, x1, y_top, y_bot, n=6, color=SUSTENTACION):
    """Líneas inclinadas de precipitación bajo Ns o Cb."""
    for x in np.linspace(x0, x1, n):
        ax.plot([x, x - 0.13], [y_top, y_bot], color=color, lw=0.9,
                ls=(0, (3, 2)), zorder=3)


def _dibujar_cb_suave(ax, cx, base_y=1.0, top_y=12.0, zorder=4):
    """Cumulonimbo de silueta orgánica (torre convectiva + yunque cerca de 12 km)."""
    # Lado izquierdo (subiendo desde base_y hasta base del yunque)
    y_izq = np.linspace(base_y, top_y - 2.3, 90)
    x_izq = cx - 0.56 - 0.10 * np.sin((y_izq - base_y) * 2.1) - 0.05 * np.sin((y_izq - base_y) * 4.7)
    # Transición al yunque por la izquierda y tope plano ligeramente abombado
    u_anv = np.linspace(0, 1, 45)
    x_anv_l = x_izq[-1] - 0.42 * np.sin(u_anv * np.pi / 2)
    y_anv_l = (top_y - 2.3) + (top_y - 0.18 - (top_y - 2.3)) * (u_anv ** 0.75)

    x_top = np.linspace(x_anv_l[-1], cx + 1.15, 70)
    u_top = np.linspace(-1, 1, 70)
    y_top = top_y - 0.18 + 0.18 * (1 - u_top ** 2)

    # Lado derecho bajando hasta base_y (empalmado sin muesca con el yunque)
    y_der = np.linspace(top_y - 2.33, base_y, 90)
    x_der_base = cx + 0.53 + 0.09 * np.sin((y_der - base_y) * 2.1)
    # Empalme suave al extremo inferior del yunque derecho
    x_anv_r = np.linspace(cx + 1.15, x_der_base[0], 45)
    u_r = np.linspace(0, 1, 45)
    y_anv_r = (top_y - 0.18) - 2.15 * (u_r ** 0.75)

    px = np.concatenate([x_izq, x_anv_l, x_top, x_anv_r, x_der_base, [x_izq[0]]])
    py = np.concatenate([y_izq, y_anv_l, y_top, y_anv_r, y_der, [base_y]])
    ax.fill(px, py, facecolor=NUBE_MEDIA, edgecolor=ESTRUCTURA,
            lw=1.15, joinstyle="round", zorder=zorder)


def familias_nubes_perfil():
    """Perfil vertical de los diez géneros de nubes en los tres pisos de la OMM.

    Fuente: OMM, Atlas Internacional de Nubes (OMM-N.º 407, 2017), §2.2.1.2 y tabla 6;
    `cap04-nubes-y-niebla.qmd`.
      * Latitudes medias:
        - Piso alto: 5–13 km (Ci, Cc, Cs)
        - Piso medio: 2–7 km (Ac, As, Ns) — solape con alto entre 5 y 7 km
        - Piso bajo: superficie–2 km (St, Sc)
      * Desarrollo vertical (columna aparte): Cu (base ~1 km) y Cb (base ~1 km, yunque ~12 km).
    """
    fig, ax = lienzo(0.76)
    ax.set_axis_on()
    ax.set_aspect("auto")

    x_sep = 7.15
    x_max = 10.75

    # Franjas horizontales de los tres pisos OMM.
    ax.add_patch(mpatches.Rectangle(
        (0, 0), x_sep, 2.0, facecolor="#EDF4EA", edgecolor="none", zorder=0))
    ax.add_patch(mpatches.Rectangle(
        (0, 2.0), x_sep, 3.0, facecolor=BANDA_MEDIA, edgecolor="none", zorder=0))
    # Solape 5–7 km con sombreado claramente diferenciable.
    ax.add_patch(mpatches.Rectangle(
        (0, 5.0), x_sep, 2.0, facecolor=BANDA_SOLAPE, edgecolor="none",
        zorder=0))
    ax.add_patch(mpatches.Rectangle(
        (0, 7.0), x_sep, 6.0, facecolor=BANDA_CLARA, edgecolor="none", zorder=0))

    # Columna de desarrollo vertical.
    ax.add_patch(mpatches.Rectangle(
        (x_sep, 0), x_max - x_sep, 13.0, facecolor=FONDO, edgecolor="none", zorder=0))
    ax.plot([x_sep, x_sep], [0, 13.0], color=ESTRUCTURA, lw=1.2, ls=(0, (4, 3)), zorder=2)

    # Límites de pisos (2, 5 y 7 km).
    for h, ls in ((2.0, "-"), (5.0, (0, (4, 2.5))), (7.0, (0, (4, 2.5)))):
        ax.plot([0, x_sep], [h, h], color=ESTRUCTURA, lw=0.95, ls=ls, zorder=2)

    # Suelo continuo a 0 km.
    ax.add_patch(mpatches.Rectangle(
        (0, -0.35), x_max, 0.35, facecolor=SUELO, edgecolor="none", zorder=2))
    ax.axhline(0, color=ESTRUCTURA, lw=1.2, zorder=3)

    # Cabeceras.
    ax.text(0.18, 13.22, t("Latitudes medias", "Middle latitudes"),
            fontsize=MENOR, color=ESTRUCTURA, fontweight="bold",
            ha="left", va="bottom")
    ax.text((x_sep + x_max) / 2, 13.22,
            t("Desarrollo vertical", "Vertical development"),
            fontsize=MENOR, color=ESTRUCTURA, fontweight="bold",
            ha="center", va="bottom")

    # Rótulos de los tres pisos OMM.
    ax.text(0.18, 12.65, t("Piso alto (5–13 km)", "High étage (5–13 km)"),
            fontsize=MENOR, fontweight="bold", color=ESTRUCTURA,
            ha="left", va="top", zorder=6)
    ax.text(0.18, 6.68, t("Piso medio (2–7 km)", "Middle étage (2–7 km)"),
            fontsize=MENOR, fontweight="bold", color=ESTRUCTURA,
            ha="left", va="top", zorder=6)
    ax.text(0.18, 1.88, t("Piso bajo (superficie–2 km)", "Low étage (surface–2 km)"),
            fontsize=MENOR, fontweight="bold", color=ESTRUCTURA,
            ha="left", va="top", zorder=6)

    # --- Piso alto (Ci, Cc, Cs) ---
    _dibujar_cirro(ax, 1.35, 10.65, w=1.45)
    ax.text(1.35, 9.72, t("Cirros (Ci)", "Cirrus (Ci)"),
            fontsize=MENOR, color=TEXTO, ha="center", va="top", zorder=6)

    _dibujar_cirrocumulo(ax, 3.65, 10.65, w=1.50)
    ax.text(3.65, 9.72, t("Cirrocúmulos (Cc)", "Cirrocumulus (Cc)"),
            fontsize=MENOR, color=TEXTO, ha="center", va="top", zorder=6)

    _dibujar_velo(ax, 5.75, 8.85, w=1.65, h=0.42, relleno=NUBE_CLARA)
    ax.text(5.75, 8.35, t("Cirroestratos (Cs)", "Cirrostratus (Cs)"),
            fontsize=MENOR, color=TEXTO, ha="center", va="top", zorder=6)

    # --- Piso medio (Ac, As, Ns) ---
    # Ac y As bien dentro del piso medio (sin tocar la raya de 5 km).
    _dibujar_altocumulo(ax, 1.30, 4.15)
    ax.text(1.30, 3.45, t("Altocúmulos (Ac)", "Altocumulus (Ac)"),
            fontsize=MENOR, color=TEXTO, ha="center", va="top", zorder=6)

    _dibujar_velo(ax, 3.42, 4.15, w=1.50, h=0.56, relleno=NUBE_MEDIA)
    ax.text(3.42, 3.60, t("Altoestratos (As)", "Altostratus (As)"),
            fontsize=MENOR, color=TEXTO, ha="center", va="top", zorder=6)

    # Nimboestratos: rotulado en el piso medio (debajo de 5 km), base baja con lluvia.
    # Capa gruesa, gris y difusa, de techo casi plano: es estratiforme, no
    # cumuliforme (auditoría dic. 2026, COH-05: antes tenía silueta de cúmulo).
    ax.add_patch(mpatches.FancyBboxPatch(
        (4.80, 1.45), 1.70, 2.08,
        boxstyle="round,pad=0,rounding_size=0.32",
        facecolor=NUBE_OSCURA, edgecolor=ESTRUCTURA, lw=1.1, zorder=4))
    _dibujar_lluvia(ax, 5.05, 6.25, 1.42, 0.12, n=6, color=SUSTENTACION)
    ax.text(5.65, 3.80, t("Nimboestratos\n(Ns)", "Nimbostratus\n(Ns)"),
            fontsize=MENOR, color=TEXTO, fontweight="bold",
            ha="center", va="bottom",
            bbox=dict(boxstyle="round,pad=0.12", fc=BANDA_MEDIA, ec="none", alpha=0.88),
            zorder=6)

    # --- Piso bajo (St, Sc) ---
    _dibujar_velo(ax, 1.30, 1.05, w=1.52, h=0.38, relleno=NUBE_MEDIA)
    ax.text(1.30, 0.68, t("Estratos (St)", "Stratus (St)"),
            fontsize=MENOR, color=TEXTO, ha="center", va="top", zorder=6)

    dibujar_cumulo(ax, cx=3.45, base_y=0.88, ancho=1.52, alto=0.54,
                   relleno=NUBE_CLARA, borde=ESTRUCTURA, lw=1.0, zorder=4)
    ax.text(3.45, 0.68, t("Estratocúmulos (Sc)", "Stratocumulus (Sc)"),
            fontsize=MENOR, color=TEXTO, ha="center", va="top", zorder=6)

    # --- Columna de desarrollo vertical (Cu, Cb) ---
    dibujar_cumulo(ax, cx=7.95, base_y=1.0, ancho=1.08, alto=1.75,
                   relleno=NUBE_CLARA, borde=ESTRUCTURA, lw=1.1, zorder=4)
    ax.text(7.95, 2.98, t("Cúmulos\n(Cu)", "Cumulus\n(Cu)"),
            fontsize=MENOR, color=TEXTO, ha="center", va="bottom", zorder=6)

    _dibujar_cb_suave(ax, cx=9.38, base_y=1.0, top_y=12.0, zorder=4)
    _dibujar_lluvia(ax, 8.88, 9.88, 0.98, 0.10, n=5, color=SUSTENTACION)
    ax.text(9.38, 6.40, t("Cumulonimbos\n(Cb)", "Cumulonimbus\n(Cb)"),
            fontsize=MENOR, color=TEXTO, fontweight="bold",
            ha="center", va="center",
            bbox=dict(boxstyle="round,pad=0.18", fc=FONDO, ec=ESTRUCTURA, lw=0.7, alpha=0.94),
            zorder=6)

    ax.set_xlim(0, x_max)
    ax.set_ylim(-0.35, 13.0)
    ax.set_xticks([])
    ax.set_yticks([0, 2, 5, 7, 10, 13])
    ax.set_yticklabels(["0", "2", "5", "7", "10", "13"], fontsize=MENOR)
    ax.set_ylabel(t("Altura (km)", "Height (km)"),
                  fontsize=CUERPO, fontweight="bold", labelpad=6)

    for lado in ("top", "right", "bottom"):
        ax.spines[lado].set_visible(False)
    ax.spines["left"].set_linewidth(1.1)

    return guardar(fig, destino("03-cap04-familias-nubes-perfil.png"))


# --------------------------------------------------------------------------
# cap10 — Mapa SIGWX de niveles bajos (SWL) de AEMET con guía de lectura
# --------------------------------------------------------------------------
def sigwx_anotado():
    """Mapa SWL oficial de AEMET íntegro con marcas A–F y clave de lectura debajo.

    Fuente:
      * AEMET, SIGWX 150/SFC LEVA (QGQE70LEMM), válido 12 UTC 11-12-2026
        (`03-meteorologia/prompts/aemet-swl-2026-12-11-12utc.png`).
        Nota impresa al pie: «© AEMET. Autorizado el uso de la información y
        su reproducción citando a AEMET como autora de la misma».
      * AIP España, GEN 3.5 §3.6.2 (especificación de los mapas SWL).

    La carta oficial no se recorta ni se altera: se coloca íntegra a ancho de
    caja y se superponen únicamente seis distintivos discretos (A–F) en espacios
    libres junto a cada elemento, con su clave en dos columnas debajo.
    """
    from PIL import Image

    ruta_orig = RAIZ / "03-meteorologia" / "prompts" / "aemet-swl-2026-12-11-12utc.png"
    carta = np.asarray(Image.open(ruta_orig).convert("RGB"))
    h_px, w_px = carta.shape[:2]

    # Coordenadas del lienzo: ancho = 10,0; la carta ocupa exactamente la parte superior
    # manteniendo su relación de aspecto nativa (1024 x 724 -> 10,0 x 7,0703).
    # La clave va en una sola columna debajo, dentro de [0 .. 10,0], para que la carta
    # ocupe el 100 % del ancho de caja (16 cm) y el texto mantenga ≥ 9 pt.
    ancho_u = 10.0
    alto_carta = ancho_u * (h_px / w_px)
    y_carta_inf = 4.65
    y_carta_sup = y_carta_inf + alto_carta

    fig, ax = lienzo(y_carta_sup / ancho_u)
    ax.set_xlim(0.0, ancho_u)
    ax.set_ylim(0.0, y_carta_sup)

    # Insertar la carta oficial íntegra sin interpolar ni alterar símbolos.
    ax.imshow(
        carta,
        extent=(0.0, ancho_u, y_carta_inf, y_carta_sup),
        interpolation="nearest",
        zorder=1,
    )

    # Conversor de coordenadas de píxel de la carta (0..1024, 0..724 desde arriba)
    # a coordenadas del lienzo.
    def px(x_img, y_img):
        return (x_img / w_px) * ancho_u, y_carta_sup - (y_img / h_px) * alto_carta

    # Seis marcas A–F (letras para no confundir con las zonas 1–4 de AEMET),
    # colocadas en huecos blancos junto a cada elemento sin tapar ningún símbolo.
    marcas = [
        ("A", 764,  92),   # Cabecera SIGWX 150/SFC y validez 12 UTC
        ("B", 464, 152),   # Festón azul + BKN/OVC ST SC CU 030-080 / 005-040
        ("C", 328, 232),   # LCA V1 V5 = / ≡ y FZFG
        ("D", 548, 540),   # Isoterma 0°: 100 (zona despejada en el SE)
        ("E", 308, 184),   # Montañas oscurecidas (^^ azul en la Cantábrica)
        ("F", 955, 272),   # Panel COMENTARIOS (turbulencia, onda, viento 35 kt)
    ]

    for letra, xi, yi in marcas:
        ux, uy = px(xi, yi)
        # Halo blanco + disco rojo #CC0000 con letra blanca en negrita (legible en gris).
        ax.plot(ux, uy, "o", ms=11.0, mfc=FONDO, mec=FONDO, zorder=4)
        ax.plot(ux, uy, "o", ms=9.2, mfc=RESISTENCIA, mec=ESTRUCTURA, mew=0.8, zorder=5)
        ax.text(ux, uy - 0.012, letra, fontsize=MENOR - 1.0, fontweight="bold",
                color=FONDO, ha="center", va="center", zorder=6)

    # Separador discreto bajo la carta y clave en una sola columna (Libertinus Sans 9 pt).
    ax.plot([0.05, ancho_u - 0.05], [y_carta_inf - 0.08, y_carta_inf - 0.08],
            color=REJILLA, lw=1.0, zorder=2)

    entradas = [
        ("A",
         t("Carta de niveles bajos (SWL), superficie (SFC) a FL150:",
           "Low-level chart (SWL), surface (SFC) to FL150:"),
         t("frentes e isocero válidos a la hora HH; nubosidad y fenómenos de HH−3 a HH+3.",
           "fronts and 0 °C valid at HH; clouds and weather phenomena from HH−3 to HH+3.")),
        ("B",
         t("Festón azul — zona de nubosidad (no es un frente):",
           "Blue scalloped line — cloud area (not a front):"),
         t("hectopiés AMSL: 030–080 = cimas de 3.000 a 8.000 ft; 005–040 = bases de 500 a 4.000 ft.",
           "hundreds of ft AMSL: 030–080 = tops 3,000–8,000 ft; 005–040 = bases 500–4,000 ft.")),
        ("C",
         t("Visibilidad reducida y niebla (LCA = local; 09/12 = horas UTC):",
           "Reduced visibility and fog (LCA = local; 09/12 = UTC window):"),
         t("V1 < 1.000 m; V5 = 1.000 a < 5.000 m; «=» neblina, «≡» niebla; FZFG niebla engelante.",
           "V1 < 1,000 m; V5 = 1,000 to < 5,000 m; “=” mist, “≡” fog; FZFG freezing fog.")),
        ("D",
         t("Isoterma de 0 °C (en centenas de pies AMSL):",
           "0 °C isotherm (in hundreds of feet AMSL):"),
         t("0°: 100 equivale a 10.000 ft (referencia clave para el riesgo de engelamiento).",
           "0°: 100 means 10,000 ft (key reference for assessing icing risk).")),
        ("E",
         t("Montañas oscurecidas (doble pico azul «^^»):",
           "Mountains obscured (blue double peak “^^”):"),
         t("cumbres ocultas por nubes bajas o niebla (MON = en zonas de montaña).",
           "summits hidden by low cloud or fog (MON = over mountains).")),
        ("F",
         t("Zonas naranjas 1–4 y panel COMENTARIOS:",
           "Orange zones 1–4 and COMENTARIOS panel:"),
         t("turbulencia MOD/SEV (capa en hectopiés), onda de montaña (óvalo) y viento > 30 kt (35).",
           "MOD/SEV turbulence (layer in hundreds of ft), mountain wave (oval) and wind > 30 kt (35).")),
    ]

    ys_filas = [4.22, 3.44, 2.66, 1.88, 1.10, 0.32]
    col_x = 0.24
    for y_fila, (letra, titulo, detalle) in zip(ys_filas, entradas):
        ax.plot(col_x, y_fila, "o", ms=9.2, mfc=RESISTENCIA, mec=ESTRUCTURA,
                mew=0.8, zorder=5)
        ax.text(col_x, y_fila - 0.012, letra, fontsize=MENOR - 1.0,
                fontweight="bold", color=FONDO, ha="center", va="center", zorder=6)
        ax.text(col_x + 0.28, y_fila + 0.14, titulo, fontsize=MENOR,
                fontweight="bold", color=ESTRUCTURA, ha="left", va="center", zorder=5)
        ax.text(col_x + 0.28, y_fila - 0.16, detalle, fontsize=MENOR,
                color=TEXTO, ha="left", va="center", zorder=5)

    return guardar(fig, destino("03-cap10-sigwx.png"))


# --------------------------------------------------------------------------
# Punto de entrada CLI
# --------------------------------------------------------------------------
FIGURAS = {
    "atmosfera-isa": atmosfera_isa,
    "gradiente-isobaras": gradiente_isobaras,
    "calles-nubes": calles_nubes,
    "base-cumulos": base_cumulos_dalr_nca,
    "familias-nubes": familias_nubes_perfil,
    "sigwx": sigwx_anotado,
}


def main():
    global IDIOMA
    usar_estilo()

    args = sys.argv[1:]
    idiomas = ["es"]
    if "--lang" in args:
        i = args.index("--lang")
        valor = args[i + 1]
        if valor == "all":
            idiomas = ["es", "en"]
        elif valor in DESTINOS:
            idiomas = [valor]
        else:
            raise SystemExit(f"Idioma no reconocido: {valor} (usa es, en o all)")
        args = args[:i] + args[i + 2:]

    seleccion = args if args else list(FIGURAS)
    for nombre in seleccion:
        if nombre not in FIGURAS:
            raise SystemExit(
                f"Figura desconocida: {nombre}. Disponibles: {', '.join(FIGURAS)}"
            )

    for idioma in idiomas:
        IDIOMA = idioma
        for nombre in seleccion:
            ruta = FIGURAS[nombre]()
            print(f"[{idioma}] {ruta.relative_to(RAIZ)}")


if __name__ == "__main__":
    main()
