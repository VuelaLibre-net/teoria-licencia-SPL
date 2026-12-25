---
schema: 1
figura: 03-cap02-brisa-marina.svg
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
- la línea de convergencia está donde se encuentran los dos aires, no en la costa
- el aire marítimo entra a ras de suelo y parte de él regresa por arriba
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/03_meteorologia.py
---

# 03-cap02-brisa-marina

**Qué enseña.** Cómo entra la brisa marina y por qué en su frente hay ascendencia: el aire marítimo,
más frío, se mete bajo el del interior y los dos suben en la línea de convergencia. Texto en
`cap02-viento.qmd`, «Brisas marinas y líneas de convergencia: el frente que no aparece en el mapa».

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. «Línea de convergencia» va en
horizontal, bajo la línea discontinua que señala. Sigue en `borrador`: falta la revisión técnica
final.

## Procedencia actual

El dibujo es el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/03-cap02-brisa-marina.svg` y lo produce
`tools/figuras/modelos_03.py`. Los textos, las escalas y lo que tiene que ser exacto los pone
`brisa_marina()`, en `tools/figuras/03_meteorologia.py`, con matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/03_meteorologia.py [--lang en] 03-cap02-brisa-marina
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Versión anterior

Imagen de mapa de bits sin procedencia documentada. Esta figura no tenía ficha hasta ahora.
