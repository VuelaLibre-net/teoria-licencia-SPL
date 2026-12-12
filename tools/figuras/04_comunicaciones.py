#!/usr/bin/env python3
"""Figuras técnicas del libro 04 — Comunicaciones.

Se dibujan con matplotlib (`tools/figuras/estilo.py`) para garantizar exactitud
geométrica en rosas de rumbos, vectores de viento y referencias magnéticas.

Uso:
    python3 tools/figuras/04_comunicaciones.py [--lang en] [nombre ...]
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
    "es": RAIZ / "04-comunicaciones" / "imagenes",
    "en": RAIZ / "en" / "04-communications" / "imagenes",
}
IDIOMA = "es"


def t(es, en):
    return en if IDIOMA == "en" else es


def destino(nombre):
    return DESTINOS[IDIOMA] / nombre


def polar(grados_v, radio):
    """Coordenadas (x, y) para un acimut en grados (0° = Norte arriba, sentido horario)."""
    r = math.radians(grados_v)
    return np.array([math.sin(r), math.cos(r)]) * radio


def viento_mag_geo():
    """cap04 — Un mismo viento medido desde Norte Geográfico (NG) y Magnético (NM).

    Corrige TEC-02:
      * Rosa graduada exactamente cada 10° (000°–350°) sin omisiones ni duplicados.
      * Un único vector de viento entrando DESDE su dirección de procedencia
        (convención meteorológica aeronáutica).
      * Doble referencia NG / NM con arco de declinación acotado en el Norte.
      * Declinación exagerada (12° W) de forma explícita para legibilidad visual:
        viento de 228° V (METAR/VOLMET/mapas) = 240° M (Torre/ATIS, cap04:56).
    """
    decl_w = 12.0       # NM a 12° Oeste de NG (amplificada para legibilidad)
    viento_v = 228.0    # procedencia verdadera (desde 228° V = 240° M)

    # Lienzo amplio en coordenadas de datos: 1 unidad ≈ 0,92 pulgadas -> ~5,8 in total.
    fig, ax = lienzo(0.58)
    cx, cy = -1.35, -0.05
    centro = np.array([cx, cy])
    R = 1.00

    # Círculo exterior de la rosa (referencia geográfica 000°–350° cada 10°).
    circ = mpatches.Circle((cx, cy), R, facecolor="#FFFFFF", edgecolor=ESTRUCTURA,
                           lw=1.4, zorder=1)
    ax.add_patch(circ)

    # Marcas cada 10°, más largas cada 30°, y etiquetas cada 30° (000° va en NG).
    cardinales = {90: "E", 180: "S", 270: "W"}
    for deg in range(0, 360, 10):
        es_30 = (deg % 30 == 0)
        r_in = R - (0.08 if es_30 else 0.042)
        p0 = centro + polar(deg, r_in)
        p1 = centro + polar(deg, R)
        ax.plot([p0[0], p1[0]], [p0[1], p1[1]], color=ESTRUCTURA,
                lw=1.1 if es_30 else 0.65, alpha=0.85 if es_30 else 0.55, zorder=2)
        if es_30 and deg != 0:
            etq = cardinales.get(deg, f"{deg:03d}°")
            p_txt = centro + polar(deg, R + 0.16)
            ax.text(p_txt[0], p_txt[1], etq, fontsize=MENOR,
                    fontweight="bold" if deg in cardinales else "normal",
                    color=ESTRUCTURA if deg in cardinales else TEXTO,
                    ha="center", va="center", zorder=4)

    # Eje Norte Geográfico (NG, 000° V).
    p_ng = centro + polar(0, R + 0.28)
    ax.annotate("", xy=tuple(p_ng), xytext=tuple(centro),
                arrowprops=dict(arrowstyle="-|>", color=ESTRUCTURA, lw=2.0,
                                shrinkA=0, shrinkB=0, mutation_scale=13),
                zorder=3)
    ax.text(p_ng[0] + 0.05, p_ng[1] + 0.02, t("NG (000°)", "TN (000°)"),
            fontsize=MENOR, fontweight="bold", color=ESTRUCTURA,
            ha="left", va="center", zorder=5)

    # Eje Norte Magnético (NM, 12° W = 348° V).
    p_nm = centro + polar(-decl_w, R + 0.26)
    ax.annotate("", xy=tuple(p_nm), xytext=tuple(centro),
                arrowprops=dict(arrowstyle="-|>", color=ATENCION, lw=1.9,
                                ls=(0, (4, 2.5)), shrinkA=0, shrinkB=0,
                                mutation_scale=13),
                zorder=3)
    ax.text(p_nm[0] - 0.03, p_nm[1] + 0.06, t("NM", "MN"),
            fontsize=MENOR, fontweight="bold", color=ATENCION,
            ha="center", va="bottom", zorder=5)

    # Arco de declinación magnética acotado EN EL NORTE (entre NG y NM).
    r_decl = 0.78
    arco_decl = mpatches.Arc((cx, cy), 2 * r_decl, 2 * r_decl, angle=0,
                             theta1=90.0, theta2=90.0 + decl_w,
                             color=ATENCION, lw=1.8, zorder=4)
    ax.add_patch(arco_decl)
    ax.annotate(
        t("Declinación\nmagnética (W)*", "Magnetic\nvariation (W)*"),
        xy=tuple(centro + polar(-decl_w / 2.0, r_decl)),
        xytext=(cx - 1.48, cy + 1.24),
        fontsize=MENOR, fontweight="bold", color=ATENCION,
        ha="left", va="center",
        arrowprops=dict(arrowstyle="->", color=ATENCION, lw=1.0,
                        connectionstyle="arc3,rad=-0.22"),
        zorder=5,
    )

    # Vector del viento: ENTRA desde 228° V (= 240° M) hacia el centro.
    p_viento_ini = centro + polar(viento_v, R - 0.03)
    p_viento_fin = centro + polar(viento_v, 0.07)
    ax.annotate("", xy=tuple(p_viento_fin), xytext=tuple(p_viento_ini),
                arrowprops=dict(arrowstyle="-|>", color=VIENTO, lw=3.0,
                                shrinkA=0, shrinkB=0, mutation_scale=16),
                zorder=5)
    ax.plot(cx, cy, "o", color=ESTRUCTURA, ms=4.5, zorder=6)

    # Arcos de medición desde NG (228° V) y desde NM (240° M) en sentido horario.
    r_ng = 0.34
    arco_ng = mpatches.Arc((cx, cy), 2 * r_ng, 2 * r_ng, angle=0,
                           theta1=90.0 - viento_v, theta2=90.0,
                           color=ESTRUCTURA, lw=1.5, zorder=3)
    ax.add_patch(arco_ng)
    p_ang_v = centro + polar(95, r_ng)
    ax.text(p_ang_v[0] + 0.03, p_ang_v[1], t("228° V", "228° T"), fontsize=MENOR,
            fontweight="bold", color=ESTRUCTURA, ha="center", va="center",
            bbox=dict(facecolor="#FFFFFF", edgecolor="none", pad=1.2), zorder=5)

    r_nm = 0.64
    arco_nm = mpatches.Arc((cx, cy), 2 * r_nm, 2 * r_nm, angle=0,
                           theta1=90.0 - viento_v, theta2=90.0 + decl_w,
                           color=ATENCION, lw=1.5, ls=(0, (4, 2.5)), zorder=3)
    ax.add_patch(arco_nm)
    p_ang_m = centro + polar(148, r_nm)
    ax.text(p_ang_m[0], p_ang_m[1], "240° M", fontsize=MENOR,
            fontweight="bold", color=ATENCION, ha="center", va="center",
            bbox=dict(facecolor="#FFFFFF", edgecolor="none", pad=1.2), zorder=5)

    # Etiqueta del viento entrante fuera de la zona de 210°/240°.
    ax.annotate(
        t("Viento entrante\n(procede de aquí)", "Incoming wind\n(blows from here)"),
        xy=tuple(centro + polar(viento_v, R * 0.96)),
        xytext=(cx - 1.50, cy - 1.24),
        fontsize=MENOR, fontweight="bold", color=VIENTO,
        ha="left", va="center",
        arrowprops=dict(arrowstyle="->", color=VIENTO, lw=1.0,
                        connectionstyle="arc3,rad=-0.25"),
        zorder=5,
    )

    # Panel explicativo a la derecha: dos cajas amplias + nota al pie.
    x0 = 0.16
    w_box = 2.78

    ax.text(x0, 1.24,
            t("El mismo viento real, dos lecturas:", "The same real wind, two readings:"),
            fontsize=CUERPO, fontweight="bold", color=ESTRUCTURA,
            ha="left", va="center", zorder=5)

    # Caja 1: Viento magnético (Torre / ATIS)
    caja_m = mpatches.FancyBboxPatch(
        (x0, 0.34), w_box, 0.72,
        boxstyle="round,pad=0.05,rounding_size=0.06",
        facecolor="#FFF8EE", edgecolor=ATENCION, lw=1.3, zorder=2,
    )
    ax.add_patch(caja_m)
    ax.text(x0 + 0.08, 0.93, t("Por radio: Torre y ATIS", "By radio: Tower & ATIS"),
            fontsize=MENOR, fontweight="bold", color=ATENCION, ha="left", va="center")
    ax.text(x0 + 0.08, 0.59,
            t("Referido al Norte Magnético (NM)\n"
              "→ «Viento 240°, 15 kt»\n"
              "Coincide con la pista y la brújula.",
              "Referenced to Magnetic North (MN)\n"
              "→ \"Wind 240°, 15 kt\"\n"
              "Matches runway numbers & compass."),
            fontsize=MENOR, color=TEXTO, ha="left", va="center", linespacing=1.35)

    # Caja 2: Viento geográfico (METAR / VOLMET / mapas)
    caja_v = mpatches.FancyBboxPatch(
        (x0, -0.56), w_box, 0.72,
        boxstyle="round,pad=0.05,rounding_size=0.06",
        facecolor="#F2F6FA", edgecolor=ESTRUCTURA, lw=1.3, zorder=2,
    )
    ax.add_patch(caja_v)
    ax.text(x0 + 0.08, 0.03, t("Escrito: METAR, VOLMET y mapas", "Written: METAR, VOLMET & charts"),
            fontsize=MENOR, fontweight="bold", color=ESTRUCTURA, ha="left", va="center")
    ax.text(x0 + 0.08, -0.31,
            t("Referido al Norte Geográfico (NG)\n"
              "→ 228° V (ejemplo: 240° M − 12° W)\n"
              "El VOLMET lee los METAR (verdadero).",
              "Referenced to True North (TN)\n"
              "→ 228° T (example: 240° M − 12° W)\n"
              "VOLMET broadcasts METARs (true)."),
            fontsize=MENOR, color=TEXTO, ha="left", va="center", linespacing=1.35)

    # Nota al pie sobre declinación amplificada.
    ax.text(x0, -0.82,
            t("* Declinación amplificada (12° W) para visualización.\n"
              "  En la Península oscila entre ~1° W y ~2° E (AIP).",
              "* Variation exaggerated (12° W) for clarity.\n"
              "  Across mainland Spain it is ~1° W to ~2° E (AIP)."),
            fontsize=MENOR, color="#555555", ha="left", va="top",
            linespacing=1.35)

    ax.set_xlim(-2.90, 3.04)
    ax.set_ylim(-1.52, 1.50)

    nombre = "04-cap04-viento-mag-geo.png"
    return guardar(fig, destino(nombre))


FIGURAS = {
    "viento-mag-geo": viento_mag_geo,
}


def main(argv):
    global IDIOMA
    usar_estilo()
    args = list(argv)
    if "--lang" in args:
        i = args.index("--lang")
        IDIOMA = args[i + 1]
        del args[i : i + 2]
    objetivos = args or list(FIGURAS)
    for nombre in objetivos:
        if nombre not in FIGURAS:
            raise SystemExit(f"Figura desconocida: {nombre}. Opciones: {', '.join(FIGURAS)}")
        ruta = FIGURAS[nombre]()
        print(f"Generada: {ruta}")


if __name__ == "__main__":
    main(sys.argv[1:])
