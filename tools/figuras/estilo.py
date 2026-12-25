"""Estilo común de las figuras técnicas de la colección.

Recoge en un solo sitio lo que `GUIA_ILUSTRACIONES.md` fija como identidad
gráfica, para que dos figuras hechas con meses de diferencia salgan iguales:
fondo blanco y plano, estructura en azul navy, texto en gris, y la paleta
técnica cerrada (sustentación, resistencia, peso, tracción, zona segura,
atención).

⚠️ La tipografía es **Libertinus Sans**, salvo en los libros 01 a 09, que
llevan **Roboto Condensed**. Las dos se cargan desde `recursos/fonts/`. No se usa la
instalada en el sistema: matplotlib, igual que Typst, cae a otra fuente en silencio
si no la encuentra, y así el fallo sería invisible hasta ver el PDF publicado. `usar_estilo()` aborta si los ficheros no
están donde deben.

⚠️ El tamaño mínimo de texto es 9 pt **al tamaño final impreso**. Como estas
figuras se insertan a ~15 cm de ancho, se dibujan a esa medida en pulgadas y se
exporta a 220 ppp: lo que aquí se declara en puntos es lo que se lee en el papel.
"""

import re
from pathlib import Path

import matplotlib
matplotlib.use("Agg")

from matplotlib import font_manager
import matplotlib.pyplot as plt

RAIZ = Path(__file__).resolve().parent.parent.parent
FUENTES = RAIZ / "recursos" / "fonts"

# Identidad gráfica (GUIA_ILUSTRACIONES.md, «Identidad gráfica»).
FONDO = "#FFFFFF"
ESTRUCTURA = "#003366"
TEXTO = "#333333"

# Paleta técnica cerrada. Ámbar y naranja no coexisten en una misma figura.
SUSTENTACION = "#0066CC"
RESISTENCIA = "#CC0000"
PESO = "#333333"
TRACCION = "#FF6600"
SEGURA = "#2E7D32"
ATENCION = "#B26A00"

# El viento se dibuja en azul o con flecha hueca; aquí, azul.
VIENTO = SUSTENTACION

# Tema pictográfico (GUIA_ILUSTRACIONES.md, «Estilo pictográfico»): fondo blanco,
# siluetas rellenas y pocos colores planos. Lo usan los libros 01 a 09.
#
# `HOJA` es el color de la página. Lo llevan el fondo, los halos que separan una
# línea del dibujo y las zonas de una lámina que eran su papel: todo cambia a la vez.
#
# ⚠️ El naranja da 3,5:1 sobre el blanco: vale para flechas y rellenos, no para
# texto pequeño. Para una etiqueta naranja está `NARANJA_TEXTO` (5,2:1). Y la
# paleta no manda sobre un color reglamentario: una señal, una etiqueta de
# mercancías o una bandera llevan el suyo.
HOJA = FONDO
MARINO = "#18315F"
VERDE_AZULADO = "#157B6F"
ACERO = "#45698D"
PIZARRA = "#5C7F92"
AZUL_CLARO = "#B7C9DB"
AZUL_PALIDO = "#DBE7ED"
NARANJA = "#E75D03"
NARANJA_TEXTO = "#B84A00"

# Ancho de caja de la colección: A4 menos 2,5 cm de margen a cada lado = 16 cm.
# Las figuras se insertan con `width="100%"`, así que ése es su ancho impreso.
#
# ⚠️ El dibujo se compone a 15 cm y se publica a 16: el texto crece un 7 %, que
# es el lado bueno del error. Lo que no puede pasar es lo contrario, y pasa
# solo: `bbox_inches="tight"` **agranda** el lienzo cuando una etiqueta se sale
# de los límites de los ejes, y entonces la figura entera se comprime al entrar
# en la caja, encogiendo su texto por debajo del mínimo legible. `guardar()`
# aborta si eso ocurre.
ANCHO_PULGADAS = 15 / 2.54
ANCHO_CAJA_CM = 16.0
ANCHO_MAXIMO_PULGADAS = 6.3   # a partir de aquí, 9 pt caen por debajo de 9 pt

# 330 ppp sobre ~5,5 pulgadas de recorte dan ~1.800 px, holgadamente por encima
# del mínimo que pide la guía para 15 cm (ancho_mm / 25,4 x 220 ≈ 1.300 px).
PPP = 330

# Cuerpo base. 9 pt es el mínimo legible al tamaño final; las etiquetas
# secundarias no bajan de ahí.
CUERPO = 10
MENOR = 9


def usar_estilo(fondo=FONDO, estructura=ESTRUCTURA, familia="Libertinus Sans"):
    """Registra la letra de `recursos/fonts/` y fija los valores por defecto de matplotlib."""
    caras = sorted(FUENTES.glob(familia.replace(" ", "") + "-*.[ot]tf"))
    if not caras:
        raise SystemExit(
            f"No hay ninguna {familia} en {FUENTES}. "
            "Sin ella la figura saldría en otra fuente sin avisar."
        )
    # Fuera las copias instaladas en el sistema: podrían ser de otra versión.
    font_manager.fontManager.ttflist[:] = [
        f for f in font_manager.fontManager.ttflist if f.name != familia]
    for cara in caras:
        font_manager.fontManager.addfont(str(cara))

    plt.rcParams.update({
        "font.family": familia,
        "font.size": CUERPO,
        "text.color": TEXTO,
        "axes.labelcolor": TEXTO,
        "axes.edgecolor": estructura,
        "xtick.color": TEXTO,
        "ytick.color": TEXTO,
        "figure.facecolor": fondo,
        "axes.facecolor": fondo,
        "savefig.facecolor": fondo,
        "figure.dpi": PPP,
        "savefig.dpi": PPP,
        # Plano: ni sombras, ni degradados, ni texturas.
        "axes.grid": False,
        "legend.frameon": False,
    })


def lienzo(alto_relativo=0.62):
    """Figura del ancho impreso estándar, sin ejes ni marco.

    La mayoría de estos diagramas son esquemas, no gráficas: no llevan ejes
    cartesianos y se componen en coordenadas de datos libres.
    """
    fig, ax = plt.subplots(
        figsize=(ANCHO_PULGADAS, ANCHO_PULGADAS * alto_relativo)
    )
    ax.set_axis_off()
    ax.set_aspect("equal")
    return fig, ax


def guardar(fig, destino):
    """Escribe el PNG, sin metadatos y sin margen sobrante.

    Comprueba después que el lienzo recortado no se ha ido de ancho. Es la única
    forma de garantizar el mínimo de 9 pt sobre el papel: si una etiqueta se sale
    de los límites de los ejes, `bbox_inches="tight"` ensancha la figura, ésta se
    comprime al ajustarse a la caja de texto y su tipografía encoge en la misma
    proporción. No da ningún aviso, y sólo se ve midiendo el PDF.
    """
    destino = Path(destino)
    destino.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(
        destino,
        format="png",
        bbox_inches="tight",
        pad_inches=0.08,
        metadata={"Software": None},
    )
    plt.close(fig)

    # Y se rellena hasta un ancho de lienzo FIJO, con blanco y centrado.
    #
    # Sin esto, cada figura sale con el ancho que le deje el recorte —de 4,0 a
    # 4,9 pulgadas en esta colección— y, al publicarlas todas a `width="100%"`,
    # cada una se amplía en una proporción distinta: la misma etiqueta de 10 pt
    # acabaría midiendo 13 pt en una figura y 16 en la de al lado. Es el tipo de
    # incoherencia que no se ve figura a figura y salta al hojear el libro.
    from PIL import Image

    objetivo = round(ANCHO_PULGADAS * PPP)
    with Image.open(destino) as im:
        ancho, alto = im.size
        if ancho > ANCHO_MAXIMO_PULGADAS * PPP:
            cuerpo_final = CUERPO * (ANCHO_CAJA_CM / (ancho / PPP * 2.54))
            raise SystemExit(
                f"{destino.name}: el lienzo mide {ancho / PPP:.2f} pulgadas "
                f"({ancho} px) y el máximo son {ANCHO_MAXIMO_PULGADAS}. "
                f"Al entrar en la caja de {ANCHO_CAJA_CM} cm, el cuerpo de "
                f"{CUERPO} pt quedaría en {cuerpo_final:.1f} pt. "
                "Mete las etiquetas dentro de los límites de los ejes o amplía "
                "xlim/ylim para que el recorte no ensanche la figura."
            )
        if ancho < objetivo:
            lienzo_fijo = Image.new("RGB", (objetivo, alto), FONDO)
            lienzo_fijo.paste(im.convert("RGB"), ((objetivo - ancho) // 2, 0))
            lienzo_fijo.save(destino, format="png", optimize=True)
    return destino


# Margen que rodea al dibujo en las figuras SVG. Con fondo de color, un dibujo
# pegado al borde se ve cortado.
MARGEN_SVG = 0.08


def guardar_svg(fig, destino, decimales=2):
    """Escribe el SVG a un ancho de lienzo fijo, reproducible byte a byte.

    El texto se guarda como trazos (`svg.fonttype: path`): un SVG insertado como
    imagen no puede cargar fuentes, así que con texto vivo cada lector de EPUB y
    cada navegador pondría la suya, y las etiquetas se saldrían de sus cajas.

    El ancho es el mismo en todas, por la razón que explica `guardar()`: si no,
    cada figura se ampliaría en una proporción distinta al ajustarse a la caja.
    """
    from matplotlib.transforms import Bbox

    destino = Path(destino)
    destino.parent.mkdir(parents=True, exist_ok=True)
    fig.canvas.draw()
    justo = fig.get_tightbbox(fig.canvas.get_renderer())
    if justo.width > ANCHO_PULGADAS + 0.02:
        raise SystemExit(
            f"{destino.name}: el dibujo mide {justo.width:.2f} pulgadas y el "
            f"máximo son {ANCHO_PULGADAS:.2f}. Algo se sale de los límites de los "
            "ejes: el lienzo es fijo y quedaría cortado."
        )
    centro = (justo.x0 + justo.x1) / 2
    medio = ANCHO_PULGADAS / 2 + MARGEN_SVG
    caja = Bbox.from_extents(centro - medio, justo.y0 - MARGEN_SVG,
                             centro + medio, justo.y1 + MARGEN_SVG)
    with plt.rc_context({"svg.fonttype": "path", "svg.hashsalt": destino.stem}):
        fig.savefig(destino, format="svg", bbox_inches=caja,
                    metadata={"Date": None, "Creator": None})
    plt.close(fig)
    destino.write_text(_adelgazar(destino.read_text(encoding="utf-8"), decimales), encoding="utf-8")
    return destino


def _adelgazar(svg, decimales=2):
    """Quita del SVG de matplotlib lo que no se ve.

    Las coordenadas van en puntos y con seis decimales; con dos, el error es de
    unas milésimas de milímetro. En un dibujo calcado basta con uno. El DOCTYPE apunta a una DTD externa, que en un
    EPUB sobra: ningún lector debe ir a la red para pintar una figura.
    """
    svg = re.sub(r"<!DOCTYPE[^>]*>\s*", "", svg)
    svg = re.sub(r"\s*<metadata>.*?</metadata>", "", svg, flags=re.S)
    # El espacio es un glifo sin trazo: matplotlib lo escribe sin «d» y EPUBCheck lo rechaza.
    svg = re.sub(r"<path (?![^>]*\bd=)", '<path d="M0 0" ', svg)

    def redondear(atributo):
        return re.sub(r"-?\d+\.\d{3,}",
                      lambda n: f"{float(n[0]):.{decimales}f}".rstrip("0").rstrip("."), atributo[0])

    svg = re.sub(r'\s(?:d|x|y|width|height)="[^"]*"', redondear, svg)
    return re.sub(r"\n\s*", "\n", svg)
