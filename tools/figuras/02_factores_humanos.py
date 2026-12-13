#!/usr/bin/env python3
"""Figuras técnicas del libro 02 — Factores Humanos.

⚠️ **Todas las cifras salen del propio capítulo y de su fuente.** La tabla del
tiempo útil de conciencia es la de la FAA (FAA-H-8083-25C, cap. 17, fig. 17-1),
la misma que cita `cap04-uso-de-oxigeno.qmd`, y el descenso de 7.000 a 3.000 m a
5 m/s es el ejemplo de ese capítulo. Si el texto cambia una cifra, hay que
cambiarla aquí y regenerar.

Se dibuja por código y no con un generador de imágenes porque es un gráfico
cuantitativo (`GUIA_ILUSTRACIONES.md`): la versión hecha con IA en octubre de
2026 tenía las cifras bien rotuladas, pero las barras y el eje de altitud sin
escala (auditoría de diciembre de 2026, TEC-01).

Los rótulos van en los dos idiomas, cada uno con `t(español, inglés)`.

Uso:
    python3 tools/figuras/02_factores_humanos.py [--lang en] [nombre ...]
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import matplotlib.pyplot as plt
from matplotlib.ticker import FixedLocator, NullLocator

from estilo import (
    ANCHO_PULGADAS, ATENCION, ESTRUCTURA, MENOR, RESISTENCIA, SUSTENTACION,
    TEXTO, guardar, usar_estilo,
)

RAIZ = Path(__file__).resolve().parent.parent.parent
DESTINOS = {
    "es": RAIZ / "02-factores-humanos" / "imagenes",
    "en": RAIZ / "en" / "02-human-performance" / "imagenes",
}
IDIOMA = "es"


def t(es, en):
    """El rótulo en el idioma que se está dibujando."""
    return en if IDIOMA == "en" else es


def destino(nombre):
    return DESTINOS[IDIOMA] / nombre


def miles(n):
    """20000 -> «20.000» en español y «20,000» en inglés."""
    s = f"{n:,}"
    return s if IDIOMA == "en" else s.replace(",", ".")


# --------------------------------------------------------------------------
# cap04 — Tiempo útil de conciencia según la altitud
# --------------------------------------------------------------------------
# FAA-H-8083-25C (2023), cap. 17, fig. 17-1. Altitud en ft; TUC en minutos
# (mínimo, máximo). A 20.000 ft la FAA da «30 min o más»: sin máximo.
TUC_FAA = (
    (20000, 30.0, None),
    (22000, 5.0, 10.0),
    (25000, 3.0, 5.0),
    (28000, 2.5, 3.0),
    (30000, 1.0, 2.0),
    (35000, 0.5, 1.0),
)

# cap04: «Un descenso desde 7.000 m hasta 3.000 m a 5 m/s […] más de 13 minutos».
DESCENSO_MIN = (7000 - 3000) / 5 / 60      # 13,33 min
DESCENSO_FT = 7000 / 0.3048                # 22.966 ft, punto de partida
DESCENSO_FIN_FT = 3000 / 0.3048            # 9.843 ft, punto de llegada


def rotulo_tuc(minimo, maximo):
    if maximo is None:
        return t(f"{minimo:.0f} min o más", f"{minimo:.0f} min or more")
    if maximo <= 1:
        return t(f"{minimo * 60:.0f} a {maximo * 60:.0f} s",
                 f"{minimo * 60:.0f} to {maximo * 60:.0f} s")

    def num(x):
        if x == 2.5:
            return "2½"
        return f"{x:.0f}"
    return t(f"{num(minimo)} a {num(maximo)} min", f"{num(minimo)} to {num(maximo)} min")


def hipoxia_tiempo_conciencia():
    """El TUC de la FAA con los dos ejes a escala real.

    Eje vertical: altitud de presión en ft, lineal, de 0 a 36.000 ft, con los
    metros en el eje derecho. Eje horizontal: tiempo en escala logarítmica,
    porque el TUC cae dos órdenes de magnitud entre 20.000 y 35.000 ft. Cada
    altitud lleva una barra del mínimo al máximo de la FAA. La flecha vertical
    es el descenso del capítulo: sale de 7.000 m, llega a 3.000 m y está en la
    abscisa de los 13,3 min que dura, más que el TUC a la altitud de partida.
    """
    fig, ax = plt.subplots(figsize=(ANCHO_PULGADAS, ANCHO_PULGADAS * 0.74))

    x_min, x_max = 0.3, 90.0
    ax.set_xscale("log")
    ax.set_xlim(x_min, x_max)
    ax.set_ylim(0, 37500)

    # Franja por encima de 10.000 ft: regla por defecto del AMC1 SAO.OP.150.
    ax.axhspan(10000, 37500, color=ATENCION, alpha=0.07, lw=0, zorder=0)
    ax.axhline(10000, color=ATENCION, lw=1.3, ls=(0, (5, 4)), zorder=2)
    ax.text(x_min * 1.12, 10500,
            t("Por encima de 10.000 ft: oxígeno\npor defecto (AMC1 SAO.OP.150)",
              "Above 10,000 ft: oxygen by\ndefault (AMC1 SAO.OP.150)"),
            fontsize=MENOR, color=ATENCION, fontweight="bold", ha="left", va="bottom")
    ax.text(x_min * 1.12, 9400,
            t("Por debajo, la visión nocturna ya\nse degrada desde unos 5.000 ft",
              "Below it, night vision already\ndegrades from about 5,000 ft"),
            fontsize=MENOR, color=TEXTO, ha="left", va="top")

    # Barras mínimo–máximo de la FAA.
    grosor = 900
    for alt, minimo, maximo in TUC_FAA:
        fin = maximo if maximo is not None else x_max
        ax.barh(alt, fin - minimo, left=minimo, height=grosor,
                color=SUSTENTACION, alpha=0.9 if maximo else 0.45,
                edgecolor=SUSTENTACION, lw=0.8, zorder=3)
        if maximo is None:
            # Sin máximo: la barra se abre hacia la derecha.
            ax.annotate("", xy=(x_max * 0.98, alt), xytext=(x_max * 0.7, alt),
                        arrowprops=dict(arrowstyle="-|>", color=SUSTENTACION, lw=1.2),
                        zorder=4)
        etiqueta = rotulo_tuc(minimo, maximo)
        if maximo is None:
            # Encima de la barra, para no cruzar la flecha del descenso.
            ax.text(minimo * 1.03, alt + grosor * 0.75, etiqueta, fontsize=MENOR,
                    color=TEXTO, fontweight="bold", ha="left", va="bottom", zorder=5)
        elif alt == 22000:
            # A la izquierda: a la derecha pasa la flecha del descenso.
            ax.text(minimo / 1.08, alt, etiqueta, fontsize=MENOR, color=TEXTO,
                    fontweight="bold", ha="right", va="center", zorder=5)
        else:
            ax.text(fin * 1.08, alt, etiqueta, fontsize=MENOR, color=TEXTO,
                    fontweight="bold", ha="left", va="center", zorder=5)

    # Descenso del capítulo: 7.000 m -> 3.000 m a 5 m/s.
    ax.annotate("", xy=(DESCENSO_MIN, DESCENSO_FIN_FT), xytext=(DESCENSO_MIN, DESCENSO_FT),
                arrowprops=dict(arrowstyle="-|>", color=RESISTENCIA, lw=1.6,
                                linestyle=(0, (3, 2)), shrinkA=0, shrinkB=0),
                zorder=6)
    ax.plot(DESCENSO_MIN, DESCENSO_FT, "o", ms=6, color=RESISTENCIA, zorder=7)
    ax.text(DESCENSO_MIN * 1.07, 16500,
            t("Descenso de 7.000\na 3.000 m a 5 m/s:\n800 s ≈ 13,3 min",
              "Descent from 7,000\nto 3,000 m at 5 m/s:\n800 s ≈ 13.3 min"),
            fontsize=MENOR, color=RESISTENCIA, fontweight="bold", ha="left", va="center")

    # Eje horizontal: marcas legibles, no potencias de diez.
    marcas = [0.5, 1, 2, 3, 5, 10, 30, 60]
    ax.xaxis.set_major_locator(FixedLocator(marcas))
    ax.xaxis.set_minor_locator(NullLocator())
    ax.set_xticklabels(["30 s", "1 min", "2", "3", "5", "10", "30", "60"])
    ax.set_xlabel(t("tiempo útil de conciencia (escala logarítmica, minutos)",
                    "time of useful consciousness (logarithmic scale, minutes)"))

    # Eje vertical a escala real: ft a la izquierda, m a la derecha.
    pies = [0, 5000, 10000, 15000, 20000, 25000, 30000, 35000]
    ax.set_yticks(pies)
    ax.set_yticklabels([miles(p) for p in pies])
    ax.set_ylabel(t("altitud de presión (ft)", "pressure altitude (ft)"))
    metros = ax.secondary_yaxis(
        "right", functions=(lambda ft: ft * 0.3048, lambda m: m / 0.3048))
    metros.set_yticks([0, 2000, 4000, 6000, 8000, 10000])
    metros.set_yticklabels([miles(m) for m in (0, 2000, 4000, 6000, 8000, 10000)])
    metros.set_ylabel(t("altitud (m)", "altitude (m)"))
    metros.spines["right"].set_color(ESTRUCTURA)

    ax.spines["top"].set_visible(False)
    ax.grid(axis="x", color=ESTRUCTURA, alpha=0.12, lw=0.6, zorder=1)

    ax.text(x_min, -6800,
            t("Valores medios de la FAA (FAA-H-8083-25C, cap. 17): varían mucho entre personas\n"
              "y se acortan con el esfuerzo; la tabla de la OACI da cifras algo menores.",
              "FAA average values (FAA-H-8083-25C, ch. 17): they vary widely between individuals\n"
              "and shorten with exertion; the ICAO table gives somewhat lower figures."),
            fontsize=MENOR, color=TEXTO, ha="left", va="top")
    return guardar(fig, destino("02-cap04-hipoxia-tiempo-conciencia.png"))


FIGURAS = {
    "02-cap04-hipoxia-tiempo-conciencia": hipoxia_tiempo_conciencia,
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
