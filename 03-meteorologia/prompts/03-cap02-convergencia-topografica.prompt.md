---
schema: 1
figura: 03-cap02-convergencia-topografica.svg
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
- 'es una vista en planta: los relieves llevan curvas de nivel'
- la convergencia se forma a sotavento del relieve
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/03_meteorologia.py
---

# 03-cap02-convergencia-topografica

**Qué enseña.** Que el viento, al rodear un relieve por los dos lados, vuelve a juntarse detrás y
crea una línea de convergencia. Vista desde arriba. Texto en `cap02-viento.qmd`, «Calles de nubes y
convergencias del relieve».

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Los casos A y B van uno al lado
del otro, para que la figura no ocupe una página entera. Sigue en `borrador`: falta la revisión
técnica final.

## Procedencia actual

El dibujo es el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/03-cap02-convergencia-topografica.svg` y lo
produce `tools/figuras/modelos_03.py`. Los textos, las escalas y lo que tiene que ser exacto los
pone `convergencia_topografica()`, en `tools/figuras/03_meteorologia.py`, con matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/03_meteorologia.py [--lang en] 03-cap02-convergencia-topografica
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Versión anterior

Imagen de mapa de bits sin procedencia documentada. Esta figura no tenía ficha hasta ahora.
