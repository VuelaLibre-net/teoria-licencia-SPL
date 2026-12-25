---
schema: 1
figura: 06-cap03-onda-esquema.svg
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
- viento de izquierda a derecha
- 'los rotores giran en sentido horario: arriba van con el viento'
- lenticulares en las crestas
- la región de onda sigue por encima de la tropopausa
- siglas CCSL y ACSL, como en el libro 03
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/06_procedimientos.py
---

# 06-cap03-onda-esquema

**Qué enseña.** Las zonas de una onda de montaña y los perfiles de viento y temperatura que la
favorecen. Texto en `cap03-tecnicas-de-planeo.qmd`.

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. La sigla de los cirrocúmulos es
CCSL, como en el libro 03; ponía CCLS. Se quitan el relieve verde, que ondulaba como si fuera
terreno, y una segunda leyenda de temperatura sin significado. Sigue en `borrador`: falta la
revisión técnica final.

## Procedencia actual

El dibujo es el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/06-cap03-onda-esquema.svg` y lo produce
`tools/figuras/modelos_06.py`. Los textos, las trayectorias, las cotas y lo que tiene que ser exacto
los pone `onda_esquema()`, en `tools/figuras/06_procedimientos.py`, con matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/06_procedimientos.py [--lang en] 06-cap03-onda-esquema
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Versión anterior

Imagen de mapa de bits. Esta figura no tenía ficha hasta ahora.
