---
schema: 1
figura: 06-cap03-centrado-termica.svg
tipo: diagrama-conceptual
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
- referencia: texto de cap03-tecnicas-de-planeo.qmd
  licencia: texto propio
restricciones:
- viraje a la derecha, con el ala alta hacia fuera del círculo
- el planeador, en el punto en que el ala alta mira al lago
- el círculo nuevo, centrado en el núcleo
- se habla de ascenso, no de sustentación
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/06_procedimientos.py
---

# 06-cap03-centrado-termica

**Qué enseña.** Cómo se desplaza el círculo hacia el núcleo de la térmica. Texto en
`cap03-tecnicas-de-planeo.qmd`.

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. El círculo de trazos queda
centrado en el núcleo; en la anterior, el núcleo caía fuera de él. Las curvas son de igual ascenso y
las dibuja el código. El rótulo dice «ascenso», no «sustentación», y la rosa lleva la O del oeste en
español. Sigue en `borrador`: falta la revisión técnica final.

## Procedencia actual

El dibujo es el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/06-cap03-centrado-termica.svg` y lo produce
`tools/figuras/modelos_06.py`. Los textos, las trayectorias, las cotas y lo que tiene que ser exacto
los pone `centrado_termica()`, en `tools/figuras/06_procedimientos.py`, con matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/06_procedimientos.py [--lang en] 06-cap03-centrado-termica
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="70%"`. El script agranda la letra para compensarlo.

## Versión anterior

Imagen de mapa de bits. Esta figura no tenía ficha hasta ahora.
