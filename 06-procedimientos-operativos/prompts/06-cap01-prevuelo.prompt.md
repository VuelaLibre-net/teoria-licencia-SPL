---
schema: 1
figura: 06-cap01-prevuelo.svg
tipo: diagrama-conceptual
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
- referencia: texto de cap01-requisitos-generales.qmd
  licencia: texto propio
restricciones:
- siete paradas, de la cabina al ala derecha
- parada 2, ala izquierda; parada 7, ala derecha
- la ruta se cierra delante del morro
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/06_procedimientos.py
---

# 06-cap01-prevuelo

**Qué enseña.** El orden de la inspección prevuelo alrededor del planeador, en sentido antihorario.
Texto en `cap01-requisitos-generales.qmd`.

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Se quita el título, que repetía
el pie. La ruta lleva flechas y se cierra delante del morro, entre las paradas 7 y 1. El texto
alternativo confundía las alas: la parada 2 es el ala izquierda y la 7, la derecha. Sigue en
`borrador`: falta la revisión técnica final.

## Procedencia actual

El dibujo es el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/06-cap01-prevuelo.svg` y lo produce
`tools/figuras/modelos_06.py`. Los textos, las trayectorias, las cotas y lo que tiene que ser exacto
los pone `prevuelo()`, en `tools/figuras/06_procedimientos.py`, con matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/06_procedimientos.py [--lang en] 06-cap01-prevuelo
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="50%"`. El script agranda la letra para compensarlo.

## Versión anterior

Imagen de mapa de bits. Esta figura no tenía ficha hasta ahora.
