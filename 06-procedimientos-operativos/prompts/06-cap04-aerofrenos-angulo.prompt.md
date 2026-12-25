---
schema: 1
figura: 06-cap04-aerofrenos-angulo.svg
tipo: diagrama-conceptual
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
- referencia: texto de cap04-circuitos-y-aterrizaje.qmd
  licencia: texto propio
restricciones:
- las tres trayectorias acaban en el mismo punto de toma
- alta, 100 %; correcta, 50 %; baja, cerrados
- ángulos exagerados, y se avisa
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/06_procedimientos.py
---

# 06-cap04-aerofrenos-angulo

**Qué enseña.** Cuánto aerofreno pide cada trayectoria de aproximación. Texto en
`cap04-circuitos-y-aterrizaje.qmd`.

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Las tres trayectorias son rectas
que acaban en el mismo punto de toma; antes sólo llegaba una. Se avisa de que los ángulos están
exagerados. Sin matrícula. Sigue en `borrador`: falta la revisión técnica final.

## Procedencia actual

El dibujo es el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/06-cap04-aerofrenos-angulo.svg` y lo
produce `tools/figuras/modelos_06.py`. Los textos, las trayectorias, las cotas y lo que tiene que
ser exacto los pone `aerofrenos_angulo()`, en `tools/figuras/06_procedimientos.py`, con matplotlib
3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/06_procedimientos.py [--lang en] 06-cap04-aerofrenos-angulo
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Versión anterior

Imagen de mapa de bits. Esta figura no tenía ficha hasta ahora.
