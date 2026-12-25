---
schema: 1
figura: 03-cap03-modelo-burbuja.svg
tipo: diagrama-conceptual
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "FAA, Glider Flying Handbook, FAA-H-8083-13B, 2024, cap. 9, fig. 9-6"
    licencia: "dominio público (obra del Gobierno de EE. UU.)"
restricciones:
  - la misma composición que la figura del GFH
  - sin rótulos ni elementos que no estén en el original o en el texto
revision:
  persona: ""
  fecha: ""
master_editable: tools/figuras/03_meteorologia.py
---

# 03-cap03-modelo-burbuja

**Qué enseña.** El modelo de burbuja (anillo de vórtice) de la térmica. Texto en `cap03-termodinamica.qmd`, «Convección: el transporte vertical de calor».

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Mismos rótulos y mismo sentido de
giro. Sigue en `borrador`: falta la revisión técnica final.

## Procedencia actual

El dibujo es el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/03-cap03-modelo-burbuja.svg` y lo produce
`tools/figuras/modelos_03.py`. Los textos, las escalas y lo que tiene que ser exacto los pone
`modelo_burbuja()`, en `tools/figuras/03_meteorologia.py`, con matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/03_meteorologia.py [--lang en] 03-cap03-modelo-burbuja
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Procedencia de la versión anterior

Edición directa sobre la figura anterior (adaptación de FAA, *Glider Flying Handbook*, FAA-H-8083-13B, 2024, fig. 9-6, dominio público): en la versión española se borran los rótulos «Ascensor» e «Inversión térmica (Nivel de convergencia)» conservando intacto el resto; en la edición inglesa se sustituyen los rótulos españoles restantes por su traducción en Libertinus Sans («Descending air», «Suction zone», «Updraught (thermal)», «Inflow», «Converging ambient air»). Guardadas en JPEG sRGB sin EXIF. Sin desviaciones respecto al encargo.

## Qué fallaba antes de diciembre de 2026

* Lleva el rótulo «Ascensor», mala traducción de *lift*, y «Inversión térmica (nivel de convergencia)», que no están en el original del Glider Flying Handbook (fig. 9-6) ni los explica el texto.

## Cómo se rehízo la versión anterior

Basta con editar la figura actual y quitar los rótulos «Ascensor» e «Inversión térmica (nivel de convergencia)»; el resto se conserva. Si se rehace, se parte de la fig. 9-6 del Glider Flying Handbook, que es de dominio público, y se rotula en español.

## Prompt de la versión anterior

```text
Genera una ilustración didáctica para un manual teórico de piloto de planeador SPL.

Tipo de figura: edición de la imagen adjunta.
Objetivo didáctico: el mismo de la figura actual.
Composición: conserva la composición, los colores y los rótulos de la imagen adjunta, y quita los rótulos «Ascensor» e «Inversión térmica (nivel de convergencia)». No añadas nada.

Estilo: ilustración técnica vectorial plana sobre fondo blanco puro #FFFFFF. Líneas
limpias y uniformes; estructura, ejes y líneas guía en azul navy #003366; etiquetas
en gris oscuro #333333, con tipografía sans-serif legible. Sin sombras realistas,
degradados decorativos, texturas, efectos 3D, fondos fotográficos, marcas de agua,
logotipos ni texto ornamental.

Restricciones: todo el texto debe estar en español y ser breve. Los miles se separan
con punto (10.000 m) y los decimales con coma (−56,5 °C). No inventes cifras,
escalas, símbolos aeronáuticos, procedimientos, logotipos ni detalles técnicos. No
incluyas texto de placeholder, palabras como MOCKUP o ToDo, ni referencias a archivos.
Deja espacio suficiente para que las etiquetas se lean a 9 pt al imprimirse.
```

## Edición inglesa de la versión anterior

Los mismos rótulos de la figura, traducidos; ninguno nuevo.
