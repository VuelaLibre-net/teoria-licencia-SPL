---
schema: 1
figura: 03-cap03-modelo-columna.svg
tipo: diagrama-conceptual
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "FAA, Glider Flying Handbook, FAA-H-8083-13B, 2024, cap. 9, fig. 9-7"
    licencia: "dominio público (obra del Gobierno de EE. UU.)"
restricciones:
  - la misma composición que la figura del GFH
  - sin rótulos ni elementos que no estén en el original o en el texto
revision:
  persona: ""
  fecha: ""
master_editable: tools/figuras/03_meteorologia.py
---

# 03-cap03-modelo-columna

**Qué enseña.** El modelo de columna (pluma) de la térmica. Texto en `cap03-termodinamica.qmd`, «Convección: el transporte vertical de calor».

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Sigue sin rótulos. Sigue en
`borrador`: falta la revisión técnica final.

## Procedencia actual

El dibujo es el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/03-cap03-modelo-columna.svg` y lo produce
`tools/figuras/modelos_03.py`. Los textos, las escalas y lo que tiene que ser exacto los pone
`modelo_columna()`, en `tools/figuras/03_meteorologia.py`, con matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/03_meteorologia.py [--lang en] 03-cap03-modelo-columna
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Procedencia de la versión anterior

Edición directa sobre la figura anterior (adaptación de FAA, *Glider Flying Handbook*, FAA-H-8083-13B, 2024, fig. 9-7, dominio público): se eliminan la curva azul oscura, la línea vertical con punto negro y la raya discontinua horizontal ajenas al original, conservando la columna térmica y las flechas. Al no llevar texto, la misma imagen (JPEG sRGB sin EXIF) sirve para las dos ediciones. Sin desviaciones respecto al encargo.

## Qué fallaba antes de diciembre de 2026

* Lleva una curva, una línea con punto y una raya discontinua que no están en el original del Glider Flying Handbook (fig. 9-7) ni los explica el texto.

## Cómo se rehízo la versión anterior

Basta con editar la figura actual y quitar la curva, la línea con punto y la raya discontinua que no están en el original; el resto se conserva. Si se rehace, se parte de la fig. 9-7 del Glider Flying Handbook, que es de dominio público, y se rotula en español.

## Prompt de la versión anterior

```text
Genera una ilustración didáctica para un manual teórico de piloto de planeador SPL.

Tipo de figura: edición de la imagen adjunta.
Objetivo didáctico: el mismo de la figura actual.
Composición: conserva la composición, los colores y los rótulos de la imagen adjunta, y quita la curva, la línea con punto y la raya discontinua que no están en el original. No añadas nada.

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
