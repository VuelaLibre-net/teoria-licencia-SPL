---
schema: 1
figura: 06-cap02-torno-fases.svg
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
- rotación completa a 50–70 m
- ascenso a 40–45° y fase previa a la suelta a 20–25°, medidos desde la horizontal
- la trayectoria se calcula con esos ángulos
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/06_procedimientos.py
---

# 06-cap02-torno-fases

**Qué enseña.** Las cinco fases del lanzamiento por torno y la actitud del planeador en cada una.
Texto en `cap02-metodos-de-lanzamiento.qmd`.

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. La trayectoria se integra con los
ángulos del texto, así que los 40–45° y los 20–25° son los que forma de verdad con la horizontal, y
un arco los acota. Cada planeador lleva la actitud de su fase. Sigue en `borrador`: falta la
revisión técnica final.

## Procedencia actual

El dibujo es el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/06-cap02-torno.svg` y lo produce
`tools/figuras/modelos_06.py`. Los textos, las trayectorias, las cotas y lo que tiene que ser exacto
los pone `torno_fases()`, en `tools/figuras/06_procedimientos.py`, con matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/06_procedimientos.py [--lang en] 06-cap02-torno-fases
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Versión anterior

Imagen de mapa de bits. Esta figura no tenía ficha hasta ahora.
