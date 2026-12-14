#!/usr/bin/env python3
"""Figuras técnicas del libro 05 — Principios de Vuelo.

Tres figuras que la auditoría de diciembre de 2026 pidió dibujar por código
porque son cuantitativas o casi: `GUIA_ILUSTRACIONES.md` prohíbe la IA en los
gráficos que «se construyen desde datos verificables».

* `05-cap01-perfil-alar`: anatomía del perfil y curva C_L–α (PED-01, SYL-01).
* `05-cap02-factor-de-carga-alabeo`: n = 1/cos φ (TEC-02). La figura anterior
  ponía los 2 g en 54° y llegaba a 100°.
* `05-cap05-diagrama-vn`: envolvente CS-22, categoría U (TEC-05). La anterior
  era la Fig. 5-17 del FAA Glider Flying Handbook, en mph y con erratas. El
  libro 08 la usa también, en su cap02 (TEC-02 de su auditoría de diciembre de
  2026, que tenía la misma lámina de la FAA): el script deja una copia con el
  nombre `08-cap02-diagrama-vn.png` (ver `COPIAS`), para que las dos no se
  separen nunca.

⚠️ **De dónde sale cada cifra.**
* Factores de carga del V-n: CS 22.337 (mínimos de certificación, categoría U):
  n1 = +5,3, n2 = +4,0, n3 = −1,5, n4 = −2,65. Forma de la envolvente:
  CS 22.333(b), Figura 1. Ráfagas: CS 22.333(c), 15 m/s en V_B y 7,5 m/s en V_D.
* V_A = V_S1 · √n1 (CS 22.335(a)); V_B ≥ V_A (CS 22.335(c)); V_RA ≤ V_B
  (CS 22.1517); V_NE ≤ 0,9 · V_DF y V_DF ≤ V_D (CS 22.1505).
* Las velocidades del V-n son **de un planeador de ejemplo**: V_S1 = 70 km/h,
  la misma que usan el cap05 y el cap06 para la pérdida a 1 g. De ella sale
  V_A ≈ 161 km/h; V_B = V_RA = 180, V_D = 270 y V_NE = 240 se eligen dentro de
  lo que permite CS-22. La pendiente de las líneas de ráfaga depende de la
  carga alar y de la pendiente de sustentación de cada modelo: aquí es
  esquemática y se ha fijado para que caigan dentro de la envolvente de
  maniobra. El pie de la figura lo dice.
* La curva C_L–α es cualitativa: el eje vertical no lleva cifras. El ángulo de
  ataque crítico se sitúa en la horquilla de 15–18° que da el cap06.

Los rótulos van en los dos idiomas, cada uno con `t(español, inglés)`. Al tocar
un rótulo, tócalo en los dos.

Uso:
    python3 tools/figuras/05_principios_vuelo.py [--lang en] [nombre ...]
"""

import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import matplotlib.pyplot as plt
import numpy as np

from estilo import (
    ANCHO_PULGADAS, ATENCION, CUERPO, ESTRUCTURA, MENOR, RESISTENCIA, SEGURA,
    SUSTENTACION, TEXTO, VIENTO, guardar, lienzo, usar_estilo,
)

RAIZ = Path(__file__).resolve().parent.parent.parent
DESTINOS = {
    "es": RAIZ / "05-principios-vuelo" / "imagenes",
    "en": RAIZ / "en" / "05-principles-of-flight" / "imagenes",
}
IDIOMA = "es"

# Figuras que otro libro usa tal cual. Se copian al guardarlas: editar sólo aquí.
COPIAS = {
    "05-cap05-diagrama-vn.png": {
        "es": RAIZ / "08-aeronave-sistemas" / "imagenes" / "08-cap02-diagrama-vn.png",
        "en": RAIZ / "en" / "08-aircraft-general-knowledge" / "imagenes" / "08-cap02-diagrama-vn.png",
    },
}


def t(es, en):
    """El rótulo en el idioma que se está dibujando."""
    return en if IDIOMA == "en" else es


def num(valor, decimales=2):
    """Número con la coma decimal del español o el punto del inglés."""
    texto = f"{valor:.{decimales}f}"
    return texto if IDIOMA == "en" else texto.replace(".", ",")


def destino(nombre):
    return DESTINOS[IDIOMA] / nombre


def ejes_limpios(ax):
    ax.set_axis_on()
    ax.set_aspect("auto")
    for lado in ("top", "right"):
        ax.spines[lado].set_visible(False)


# --------------------------------------------------------------------------
# cap01 — El perfil alar y la curva C_L–α
# --------------------------------------------------------------------------
def perfil_naca(m=0.04, p=0.4, espesor=0.15, n=200):
    """Perfil NACA de cuatro cifras (por defecto, 4415): extradós, intradós y
    línea media, con la cuerda de 0 a 1."""
    beta = np.linspace(0, np.pi, n)
    x = (1 - np.cos(beta)) / 2
    yt = 5 * espesor * (0.2969 * np.sqrt(x) - 0.1260 * x - 0.3516 * x**2
                        + 0.2843 * x**3 - 0.1036 * x**4)
    yc = np.where(x < p, m / p**2 * (2 * p * x - x**2),
                  m / (1 - p)**2 * ((1 - 2 * p) + 2 * p * x - x**2))
    dyc = np.where(x < p, 2 * m / p**2 * (p - x), 2 * m / (1 - p)**2 * (p - x))
    theta = np.arctan(dyc)
    xu, yu = x - yt * np.sin(theta), yc + yt * np.cos(theta)
    xl, yl = x + yt * np.sin(theta), yc - yt * np.cos(theta)
    return (xu, yu), (xl, yl), (x, yc)


def girar(x, y, grados):
    """Gira el perfil `grados` morro arriba alrededor del borde de ataque (0, 0):
    con el viento llegando por la izquierda, es girar en sentido horario."""
    a = np.radians(grados)
    x, y = np.asarray(x), np.asarray(y)
    return x * np.cos(a) + y * np.sin(a), -x * np.sin(a) + y * np.cos(a)


def perfil_alar():
    """Dos paneles: el perfil con sus partes y la curva C_L–α.

    El perfil se gira 10° morro arriba frente a un viento relativo horizontal,
    para que el ángulo de ataque se vea sin tener que inclinar el viento.
    """
    alfa = 10.0
    fig, (arriba, abajo) = plt.subplots(
        2, 1, figsize=(ANCHO_PULGADAS, ANCHO_PULGADAS * 1.02),
        gridspec_kw={"height_ratios": [0.82, 1.0], "hspace": 0.12})

    # --- Panel superior: anatomía -------------------------------------------
    ax = arriba
    ax.set_axis_off()
    ax.set_aspect("equal")
    (xu, yu), (xl, yl), (xc, yc) = perfil_naca()
    # El perfil gira alrededor del borde de ataque: morro arriba es girar el
    # borde de salida hacia abajo.
    xu, yu = girar(xu, yu, alfa)
    xl, yl = girar(xl, yl, alfa)
    xc, yc = girar(xc, yc, alfa)
    ax.fill(np.r_[xu, xl[::-1]], np.r_[yu, yl[::-1]], color=ESTRUCTURA, alpha=0.10, lw=0)
    ax.plot(xu, yu, color=ESTRUCTURA, lw=1.6)
    ax.plot(xl, yl, color=ESTRUCTURA, lw=1.6)
    ax.plot(xc, yc, color=ATENCION, lw=1.2, ls=(0, (4, 2)))
    bs = girar([1.0], [0.0], alfa)
    ax.plot([0, bs[0][0]], [0, bs[1][0]], color=TEXTO, lw=1.0, ls=(0, (1.5, 1.5)))

    # Viento relativo: horizontal, de izquierda a derecha, por delante del perfil.
    for y in (0.10, -0.02, -0.14):
        ax.annotate("", xy=(-0.08, y), xytext=(-0.42, y),
                    arrowprops=dict(arrowstyle="-|>", color=VIENTO, lw=1.4))
    ax.text(-0.44, 0.16, t("viento relativo", "relative wind"), color=VIENTO,
            fontsize=MENOR, ha="left", va="bottom", fontweight="bold")

    # Ángulo de ataque: entre la prolongación del viento (horizontal) y la cuerda.
    ax.plot([0, 1.08], [0, 0], color=VIENTO, lw=0.9, ls=(0, (4, 3)))
    arco = np.linspace(0, -np.radians(alfa), 30)
    r = 0.78
    ax.plot(r * np.cos(arco), r * np.sin(arco), color=RESISTENCIA, lw=1.3)
    ax.text(r + 0.04, -0.07, "α", color=RESISTENCIA, fontsize=CUERPO + 3,
            ha="left", va="center", fontweight="bold")
    ax.text(1.10, 0.0, t("dirección del viento relativo", "relative wind direction"),
            color=VIENTO, fontsize=MENOR, ha="left", va="center")

    # Rótulos de las partes.
    def rotulo(xy, xytext, texto, color=TEXTO, ha="center"):
        ax.annotate(texto, xy=xy, xytext=xytext, fontsize=MENOR, color=color,
                    ha=ha, va="center",
                    arrowprops=dict(arrowstyle="-", color=color, lw=0.7))

    rotulo((0.0, 0.0), (-0.10, -0.30), t("borde de ataque", "leading edge"))
    rotulo((bs[0][0], bs[1][0]), (1.12, -0.33), t("borde de salida", "trailing edge"), ha="left")
    rotulo((xu[70], yu[70]), (0.62, 0.22), t("extradós", "upper surface"), ha="left")
    rotulo((xl[120], yl[120]), (0.50, -0.34), t("intradós", "lower surface"))
    rotulo((0.62 * bs[0][0], 0.62 * bs[1][0]), (0.84, -0.30), t("cuerda", "chord"), ha="left")
    rotulo((xc[60], yc[60]), (0.02, 0.27),
           t("línea media (curvatura)", "mean camber line"), color=ATENCION)
    ax.set_xlim(-0.46, 1.62)
    ax.set_ylim(-0.42, 0.34)

    # --- Panel inferior: C_L frente a α -------------------------------------
    ax = abajo
    ejes_limpios(ax)
    a = np.linspace(-6, 22, 400)

    def curva(a0, pendiente, critico, cl_max, k=0.05):
        """Recta que se redondea al acercarse a C_L máx. y cae tras el crítico."""
        lineal = pendiente * (a - a0)
        cl = -k * np.logaddexp(-lineal / k, -cl_max / k)
        tope = -k * np.logaddexp(-pendiente * (critico - a0) / k, -cl_max / k)
        caida = a > critico
        cl[caida] = tope - 0.09 * (a[caida] - critico) ** 1.3
        return cl

    critico = 16.0
    curvado = curva(-3.0, 0.088, critico, 1.55)
    simetrico = curva(0.0, 0.088, critico - 1.0, 1.32)
    ax.axhline(0, color=TEXTO, lw=0.7)
    ax.plot([0, 0], [-0.75, 1.15], color=TEXTO, lw=0.7)
    ax.plot(a, curvado, color=SUSTENTACION, lw=2.0)
    ax.plot(a, simetrico, color=SUSTENTACION, lw=1.4, ls=(0, (4, 2)))
    ax.axvspan(15, 18, color=RESISTENCIA, alpha=0.08, lw=0)
    ax.annotate(t("C_L máximo", "maximum C_L").replace("C_L", "$C_L$"),
                xy=(critico, 1.55), xytext=(8.5, 1.72), fontsize=MENOR, color=SUSTENTACION,
                ha="center", va="center",
                arrowprops=dict(arrowstyle="-", color=SUSTENTACION, lw=0.7))
    ax.text(16.5, 0.35, t("ángulo de ataque\ncrítico (≈ 15–18°):\npérdida",
                          "critical angle\nof attack (≈ 15–18°):\nstall"),
            color=RESISTENCIA, fontsize=MENOR, ha="center", va="center")
    ax.annotate(t("perfil con curvatura:\nsustenta ya con α = 0", "cambered aerofoil:\nlift already at α = 0"),
                xy=(0, 0.264), xytext=(-5.6, 1.45), fontsize=MENOR, color=SUSTENTACION,
                ha="left", va="center", bbox=dict(facecolor="white", edgecolor="none", pad=1.5),
                arrowprops=dict(arrowstyle="-", color=SUSTENTACION, lw=0.7))
    ax.annotate(t("perfil simétrico:\nsólo sustenta con α > 0", "symmetrical aerofoil:\nlift only with α > 0"),
                xy=(8, 0.704), xytext=(8.6, -0.40), fontsize=MENOR, color=SUSTENTACION,
                ha="left", va="center",
                arrowprops=dict(arrowstyle="-", color=SUSTENTACION, lw=0.7))
    ax.set_xlim(-6, 22)
    ax.set_ylim(-0.75, 1.9)
    ax.set_xticks([-5, 0, 5, 10, 15, 20])
    ax.set_xticklabels([f"{v}°".replace("-", "−") for v in (-5, 0, 5, 10, 15, 20)])
    ax.set_yticks([])
    ax.set_xlabel(t("ángulo de ataque α", "angle of attack α"))
    ax.set_ylabel(t("coeficiente de sustentación $C_L$", "lift coefficient $C_L$"))
    return guardar(fig, destino("05-cap01-perfil-alar.png"))


# --------------------------------------------------------------------------
# cap02 — El factor de carga en viraje
# --------------------------------------------------------------------------
def factor_de_carga():
    """n = 1/cos φ en viraje coordinado y estabilizado, con el aumento de V_S (√n)."""
    phi = np.linspace(0, 85, 500)
    n = 1 / np.cos(np.radians(phi))

    fig, ax = lienzo(0.66)
    ejes_limpios(ax)
    ax.plot(phi, n, color=SUSTENTACION, lw=2.2)
    ax.axvline(90, color=RESISTENCIA, lw=1.0, ls=(0, (4, 3)))
    ax.text(89, 7.0, t("asíntota en 90°", "asymptote at 90°"), color=RESISTENCIA,
            fontsize=MENOR, ha="right", va="center",
            bbox=dict(facecolor="white", edgecolor="none", pad=1.5))

    for grados in (30, 45, 60, 75):
        valor = 1 / np.cos(np.radians(grados))
        aumento = (np.sqrt(valor) - 1) * 100
        ax.plot([grados, grados], [0, valor], color=TEXTO, lw=0.7, ls=(0, (1.5, 1.5)))
        ax.plot(grados, valor, "o", ms=6, color=ESTRUCTURA, zorder=5)
        ax.text(grados - 1.5, valor + 0.18,
                f"{grados}° → {num(valor)} g\n" + t(f"$V_S$ +{aumento:.0f} %", f"$V_S$ +{aumento:.0f}%"),
                fontsize=MENOR, color=ESTRUCTURA, ha="right", va="bottom", fontweight="bold")

    ax.text(2, 6.55, "$n = 1\\,/\\,\\cos\\,φ$", fontsize=CUERPO + 2, color=SUSTENTACION,
            ha="left", va="center")
    ax.text(2, 5.85, t("viraje coordinado y estabilizado", "steady coordinated turn"),
            fontsize=MENOR, color=TEXTO, ha="left", va="center")
    ax.set_xlim(0, 92)
    ax.set_ylim(0, 7.4)
    ax.set_xticks([0, 15, 30, 45, 60, 75, 90])
    ax.set_xticklabels([f"{v}°" for v in (0, 15, 30, 45, 60, 75, 90)])
    ax.set_yticks(range(0, 8))
    ax.set_xlabel(t("ángulo de alabeo φ", "bank angle φ"))
    ax.set_ylabel(t("factor de carga n (g)", "load factor n (g)"))
    return guardar(fig, destino("05-cap02-factor-de-carga-alabeo.png"))


# --------------------------------------------------------------------------
# cap05 — El diagrama V-n de CS-22, categoría U
# --------------------------------------------------------------------------
def diagrama_vn():
    """Envolvente de maniobra CS-22 (cat. U) con líneas de ráfaga esquemáticas."""
    n1, n2, n3, n4 = 5.3, 4.0, -1.5, -2.65
    vs1 = 70.0
    va = vs1 * np.sqrt(n1)            # ≈ 161 km/h
    vb = vra = 180.0
    vne, vd = 240.0, 270.0
    vg = vs1 * np.sqrt(-n4)           # donde la pérdida negativa alcanza n4

    fig, ax = lienzo(0.70)
    ejes_limpios(ax)

    # Curvas de pérdida (n proporcional a V²).
    v = np.linspace(0, va, 200)
    pos = (v / vs1) ** 2
    vneg = np.linspace(0, vg, 200)
    neg = -(vneg / vs1) ** 2
    borde_v = np.r_[v, [vd, vd], vg, vneg[::-1]]
    borde_n = np.r_[pos, [n2, n3], n4, neg[::-1]]
    ax.fill(borde_v, borde_n, color=SEGURA, alpha=0.09, lw=0)
    ax.plot(v, pos, color=SUSTENTACION, lw=1.8)
    ax.plot(vneg, neg, color=SUSTENTACION, lw=1.8)
    ax.plot([va, vd, vd, vg], [n1, n2, n3, n4], color=ESTRUCTURA, lw=2.0)
    ax.axhline(0, color=TEXTO, lw=0.7)
    ax.axhline(1, color=TEXTO, lw=0.6, ls=(0, (1.5, 1.5)))

    # Ráfagas: rectas desde (0, 1). Pendiente esquemática (ver la cabecera).
    pendiente15 = 3.0 / vb
    for signo in (1, -1):
        vv = np.array([0, vb])
        ax.plot(vv, 1 + signo * pendiente15 * vv, color=ATENCION, lw=1.1, ls=(0, (5, 3)),
                label=t("ráfaga ±15 m/s, hasta $V_B$", "±15 m/s gust, up to $V_B$") if signo > 0 else None)
        vv = np.array([0, vd])
        ax.plot(vv, 1 + signo * pendiente15 / 2 * vv, color=ATENCION, lw=1.1, ls=(0, (2, 2)),
                label=t("ráfaga ±7,5 m/s, hasta $V_D$", "±7.5 m/s gust, up to $V_D$") if signo > 0 else None)
    leyenda = ax.legend(loc="upper left", bbox_to_anchor=(0.02, 0.92), fontsize=MENOR,
                        handlelength=2.6, borderaxespad=0)
    for texto in leyenda.get_texts():
        texto.set_color(ATENCION)

    # Velocidades de referencia, rotuladas encima del gráfico. V_A y V_B caen
    # muy juntas: una se rotula a la izquierda de su línea y otra a la derecha.
    for vel, etq, color, ha in ((vs1, "$V_{S1}$", TEXTO, "center"),
                                (va, "$V_A$", ESTRUCTURA, "right"),
                                (vra, "$V_B = V_{RA}$", SEGURA, "left"),
                                (vne, "$V_{NE}$", RESISTENCIA, "center"),
                                (vd, "$V_D$", ESTRUCTURA, "center")):
        ax.plot([vel, vel], [-3.0, 6.0], color=color, lw=0.8, ls=(0, (1.5, 1.5)))
        dx = {"right": -2, "left": 2, "center": 0}[ha]
        ax.text(vel + dx, 6.1, etq, color=color, fontsize=MENOR, ha=ha, va="bottom")

    # Factores de carga en las esquinas.
    for vel, n, dx, dy, ha, va_txt in ((va, n1, -3, 0.1, "right", "bottom"),
                                       (vd, n2, 4, 0, "left", "center"),
                                       (vd, n3, 4, 0, "left", "center"),
                                       (vg, n4, 0, -0.18, "center", "top")):
        signo = "+" if n > 0 else "−"
        ax.text(vel + dx, n + dy, f"{signo}{num(abs(n), 2 if n == n4 else 1)} g",
                color=ESTRUCTURA, fontsize=MENOR, ha=ha, va=va_txt, fontweight="bold")

    ax.text(18, 3.6, t("pérdida\npositiva", "positive\nstall"), color=SUSTENTACION,
            fontsize=MENOR, ha="left", va="center")
    ax.text(18, -1.9, t("pérdida\nnegativa", "negative\nstall"), color=SUSTENTACION,
            fontsize=MENOR, ha="left", va="center")
    ax.text(210, 1.9, t("envolvente\nde maniobra", "manoeuvring\nenvelope"), color=SEGURA,
            fontsize=MENOR, ha="center", va="center", fontweight="bold")

    ax.set_xlim(0, 300)
    ax.set_ylim(-3.2, 6.6)
    ax.set_xticks([0, 50, 100, 150, 200, 250, 300])
    ax.set_yticks([-3, -2, -1, 0, 1, 2, 3, 4, 5, 6])
    ax.set_yticklabels([f"{v}".replace("-", "−") for v in range(-3, 7)])
    ax.set_xlabel(t("velocidad (km/h)", "airspeed (km/h)"))
    ax.set_ylabel(t("factor de carga n (g)", "load factor n (g)"))
    return guardar(fig, destino("05-cap05-diagrama-vn.png"))


FIGURAS = {
    "05-cap01-perfil-alar": perfil_alar,
    "05-cap02-factor-de-carga-alabeo": factor_de_carga,
    "05-cap05-diagrama-vn": diagrama_vn,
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
    # Las fórmulas ($V_A$, $C_L$) en la misma Libertinus Sans que el resto del
    # texto: con el juego de mathtext por defecto saldrían en DejaVu.
    plt.rcParams.update({
        "mathtext.fontset": "custom",
        "mathtext.rm": "Libertinus Sans",
        "mathtext.it": "Libertinus Sans:italic",
        "mathtext.bf": "Libertinus Sans:bold",
    })
    for nombre in (argv or list(FIGURAS)):
        if nombre not in FIGURAS:
            raise SystemExit(f"No conozco «{nombre}». Disponibles: {', '.join(FIGURAS)}")
        ruta = FIGURAS[nombre]()
        print(f"✓ {ruta.name} ({ruta.stat().st_size / 1024:.0f} KB)")
        copia = COPIAS.get(ruta.name, {}).get(IDIOMA)
        if copia:
            shutil.copyfile(ruta, copia)
            print(f"  ↳ copia en {copia.relative_to(RAIZ)}")


if __name__ == "__main__":
    main(sys.argv)
