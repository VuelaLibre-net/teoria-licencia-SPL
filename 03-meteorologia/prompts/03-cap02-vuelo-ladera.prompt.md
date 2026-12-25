---
schema: 1
figura: 03-cap02-vuelo-ladera.svg
tipo: diagrama-conceptual
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
- referencia: el propio capítulo, sin fuente gráfica documentada
  licencia: obra propia
restricciones:
- las líneas de corriente suben al acercarse al escarpe y no bajan en el borde
- la zona de ascendencia queda a barlovento
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/03_meteorologia.py
---

# 03-cap02-vuelo-ladera

**Qué enseña.** Dónde está la ascendencia de ladera: delante y por encima del borde, inclinada hacia
el viento, con un remolino al pie. Texto en `cap02-viento.qmd`, «Brisas locales: el motor en la
montaña».

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Las líneas de corriente y el
contorno de la zona de ascendencia se dibujan por código, porque en la lámina salían cortadas y
bajaban tras la cresta. Sigue en `borrador`: falta la revisión técnica final.

## Procedencia actual

El dibujo es el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/03-cap02-vuelo-ladera.svg` y lo produce
`tools/figuras/modelos_03.py`. Los textos, las escalas y lo que tiene que ser exacto los pone
`vuelo_ladera()`, en `tools/figuras/03_meteorologia.py`, con matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/03_meteorologia.py [--lang en] 03-cap02-vuelo-ladera
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Versión anterior

Imagen de mapa de bits sin procedencia documentada. Esta figura no tenía ficha hasta ahora.
