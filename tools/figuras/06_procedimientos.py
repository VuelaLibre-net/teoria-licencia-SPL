#!/usr/bin/env python3
"""Figuras técnicas del libro 06 — Procedimientos Operativos.

`06-cap07-emergencia-altura`: franjas de decisión tras una rotura de cable, en
torno y en remolque por avión (TEC-09 de la auditoría de diciembre de 2026). La
anterior sólo cubría el remolque y ordenaba aterrizar con viento de cola a
800 ft. Es un esquema sin datos medidos, pero sus cifras tienen que coincidir
con el texto, y eso sólo se garantiza dibujándola por código.

⚠️ **De dónde sale cada cifra.** `cap07`, «Rotura de cable o fallo de
remolque» (torno: 150 y 200 m; remolque: 70 y 150 m; alabeos de 30° y 45°).
Son valores formativos, no normativos, y dos de ellos esperan la respuesta de
un FI(S) (TEC-13, issue #91): si cambian en el texto, cambian aquí.
Pies: 70 m ≈ 230 ft, 150 m ≈ 490 ft, 200 m ≈ 660 ft (× 3,2808).

Los rótulos van en los dos idiomas, cada uno con `t(español, inglés)`. Al tocar
un rótulo, tócalo en los dos.

Uso:
    python3 tools/figuras/06_procedimientos.py [--lang en] [nombre ...]
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

from estilo import (
    ANCHO_PULGADAS, ATENCION, CUERPO, ESTRUCTURA, MENOR, PESO, RESISTENCIA,
    SEGURA, TEXTO, guardar, usar_estilo,
)

RAIZ = Path(__file__).resolve().parent.parent.parent
DESTINOS = {
    "es": RAIZ / "06-procedimientos-operativos" / "imagenes",
    "en": RAIZ / "en" / "06-operational-procedures" / "imagenes",
}
IDIOMA = "es"


def t(es, en):
    """El rótulo en el idioma que se está dibujando."""
    return en if IDIOMA == "en" else es


def destino(nombre):
    return DESTINOS[IDIOMA] / nombre


# --------------------------------------------------------------------------
# cap07 — Franjas de decisión tras una rotura de cable
# --------------------------------------------------------------------------
def emergencia_altura():
    """Dos columnas de franjas de altura AGL: torno y remolque por avión."""
    fig, ax = plt.subplots(figsize=(ANCHO_PULGADAS, ANCHO_PULGADAS * 0.80))
    ax.set_xlim(0, 10)
    ax.set_ylim(-40, 300)
    for lado in ("top", "right", "bottom"):
        ax.spines[lado].set_visible(False)
    ax.set_xticks([])
    ax.set_yticks([0, 50, 70, 100, 150, 200, 250])
    ax.set_yticklabels(["0", "50", "70", "100", "150", "200", "250"])
    ax.set_ylabel(t("altura sobre el terreno (m AGL)", "height above ground (m AGL)"))

    franjas = {
        "torno": [
            (0, 150, RESISTENCIA, t("Recto por delante,\nen la pista restante\no en campo libre.\nNunca virar de vuelta.",
                                    "Straight ahead, on\nthe remaining runway\nor a clear field.\nNever turn back.")),
            (150, 200, ATENCION, t("Circuito abreviado muy\nrecortado (alabeo ≤ 30°)",
                                   "Very short circuit\n(bank ≤ 30°)")),
            (200, 280, SEGURA, t("Circuito abreviado\nestándar", "Standard short\ncircuit")),
        ],
        "remolque": [
            (0, 70, RESISTENCIA, t("Recto por delante\n(cambios de rumbo ≤ 30°)", "Straight ahead\n(heading changes ≤ 30°)")),
            (70, 150, ATENCION, t("Retorno con viraje hacia\nel viento cruzado (≈ 45°)\no aproximación recortada\na un campo alternativo",
                                  "Turn back into the\ncrosswind (≈ 45° bank)\nor short approach\nto another field")),
            (150, 280, SEGURA, t("Circuito recortado o normal,\naterrizando de cara al viento",
                                 "Short or normal circuit,\nlanding into wind")),
        ],
    }
    columnas = {"torno": (0.4, 4.4), "remolque": (5.4, 9.4)}
    titulos = {"torno": t("Lanzamiento por torno", "Winch launch"),
               "remolque": t("Remolque por avión", "Aerotow")}
    for clave, (x0, x1) in columnas.items():
        for y0, y1, color, texto in franjas[clave]:
            ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, facecolor=color, alpha=0.14,
                                   edgecolor=color, lw=1.2))
            ax.text((x0 + x1) / 2, (y0 + y1) / 2, texto, fontsize=MENOR, color=TEXTO,
                    ha="center", va="center", linespacing=1.2)
        ax.text((x0 + x1) / 2, 290, titulos[clave], fontsize=CUERPO, color=ESTRUCTURA,
                ha="center", va="center", fontweight="bold")
    # Cotas en pies, al lado de cada límite.
    for y, pies, x in ((150, "≈ 490 ft", 4.45), (200, "≈ 660 ft", 4.45),
                       (70, "≈ 230 ft", 9.45), (150, "≈ 490 ft", 9.45)):
        ax.plot([x - 0.05, x + 0.05], [y, y], color=TEXTO, lw=0.8)
        ax.text(x + 0.08, y, pies, fontsize=MENOR, color=TEXTO, ha="left", va="center")
    ax.text(5.0, -22, t("Primero, siempre: bajar el morro y recuperar velocidad. "
                        "Valores formativos: mandan el AFM y las instrucciones del campo.",
                        "First, always: lower the nose and regain speed. "
                        "Training values: the AFM and local instructions prevail."),
            fontsize=MENOR, color=TEXTO, ha="center", va="center", style="italic")
    ax.axhline(0, color=PESO, lw=1.2)
    ax.spines["left"].set_bounds(0, 280)
    return guardar(fig, destino("06-cap07-emergencia-altura.png"))


FIGURAS = {
    "06-cap07-emergencia-altura": emergencia_altura,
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
