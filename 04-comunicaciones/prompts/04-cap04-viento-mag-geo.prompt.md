---
schema: 1
figura: 04-cap04-viento-mag-geo.svg
tipo: grafico-cuantitativo
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "AIP España GEN 2.1-1 y Reglamento (UE) 2017/373 (MET.TR.205)"
    licencia: "documentación oficial / contenido propio del manual"
hallazgo: "TEC-02"
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/04_comunicaciones.py
---

# 04-cap04-viento-mag-geo

**Qué enseña.** Cómo un mismo viento físico real se expresa respecto al Norte Magnético en Torre/ATIS y respecto al Norte Geográfico (verdadero) en METAR, VOLMET y mapas (`cap04-terminos-de-informacion-meteorologica-relevantes-vfr.qmd`).

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Mismos datos: 228° V, 240° M y
12° W exagerados. Sólo cambia el estilo. Sigue en `borrador`: falta la revisión técnica final.

## Procedencia actual

Dibujada entera con matplotlib 3.10.9 por `viento_mag_geo()`, en
`tools/figuras/04_comunicaciones.py`, con el aspecto de la lámina que hizo Ramón con el generador de
imágenes de Google en diciembre de 2026.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/04_comunicaciones.py [--lang en] 04-cap04-viento-mag-geo
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Qué fallaba antes de diciembre de 2026

* Graduación de la rosa corrupta (faltaban 70, 190, 210 y 220; 240 duplicado).
* Flechas desalineadas respecto a sus rótulos y saliendo del centro en lugar de entrar desde la dirección de procedencia.
* Arco de declinación magnética colocado en el cuadrante sur en lugar de entre NG y NM en el Norte.

## Prompt de la versión anterior

```text
Genera una ilustración didáctica para un manual teórico de piloto de planeador SPL.

Tipo de figura: diagrama técnico geométrico.
Objetivo didáctico: distinguir viento magnético (Torre/ATIS) y viento geográfico/verdadero (METAR/VOLMET/mapas).
Composición: a la izquierda, rosa de rumbos graduada exactamente cada 10° (000°–350°), ejes NG (000°) y NM (12° W amplificados para visualización) con arco de declinación acotado en el Norte, y un único vector de viento entrante desde 228° V (= 240° M) hacia el centro. A la derecha, dos cajas explicativas comparando radio (Torre/ATIS, NM) y texto/mapas (METAR/VOLMET, NG), con nota de declinación peninsular real (~1° W a ~2° E).

Estilo: ilustración técnica vectorial plana sobre fondo blanco puro #FFFFFF. Líneas
limpias y uniformes; estructura, ejes y líneas guía en azul navy #003366; etiquetas
en gris oscuro #333333, con tipografía sans-serif legible. Sin sombras realistas,
degradados decorativos, texturas, efectos 3D, fondos fotográficos, marcas de agua,
logotipos ni texto ornamental.

Restricciones: todo el texto debe estar en español y ser breve. Los miles se separan
con punto y los decimales con coma. No inventes cifras, escalas, símbolos aeronáuticos,
procedimientos, logotipos ni detalles técnicos. No incluyas texto de placeholder,
palabras como MOCKUP o ToDo, ni referencias a archivos. Deja espacio suficiente para
que las etiquetas se lean a 9 pt al imprimirse.
```

## Edición inglesa de la versión anterior

«TN (000°)», «MN», «Magnetic variation (W)*», «228° T», «240° M», «Incoming wind (blows from here)», «By radio: Tower & ATIS», «Written: METAR, VOLMET & charts».
