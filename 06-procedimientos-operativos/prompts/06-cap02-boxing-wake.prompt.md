---
schema: 1
figura: 06-cap02-boxing-wake.svg
tipo: diagrama-conceptual
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
- referencia: texto de cap02-metodos-de-lanzamiento.qmd
  licencia: texto propio
restricciones:
- vista desde detrás del remolcador
- la posición B queda por debajo de la estela
- 'sentido del recorrido: B, C, D, E, F y B'
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/06_procedimientos.py
---

# 06-cap02-boxing-wake

**Qué enseña.** El rectángulo que recorre el planeador alrededor de la estela. Texto en
`cap02-metodos-de-lanzamiento.qmd`.

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. La posición baja queda por debajo
de la estela; en la anterior, la cuña llegaba al borde inferior y el planeador B volaba dentro de
ella. El recorrido es una sola línea, con flechas en el sentido que da el texto: B, C, D, E, F y B.
Sigue en `borrador`: falta la revisión técnica final.

## Procedencia actual

El dibujo es el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/06-cap02-boxing-wake.svg` y lo produce
`tools/figuras/modelos_06.py`. Los textos, las trayectorias, las cotas y lo que tiene que ser exacto
los pone `boxing_wake()`, en `tools/figuras/06_procedimientos.py`, con matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/06_procedimientos.py [--lang en] 06-cap02-boxing-wake
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Versión anterior

Imagen de mapa de bits. Esta figura no tenía ficha hasta ahora.
