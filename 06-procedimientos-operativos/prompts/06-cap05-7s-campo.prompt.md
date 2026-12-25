---
schema: 1
figura: 06-cap05-7s-campo.svg
tipo: infografia
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
- referencia: texto de cap05-aterrizaje-fuera-de-campo.qmd
  licencia: texto propio
restricciones:
- el término inglés va entre paréntesis en la edición española
- 'regla 1:10: un obstáculo de 10 m consume 100 m de campo'
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/06_procedimientos.py
---

# 06-cap05-7s-campo

**Qué enseña.** Las siete S para elegir un campo. Texto en `cap05-aterrizaje-fuera-de-campo.qmd`.

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. El icono de alrededores enseña la
regla 1:10 del capítulo: desde la copa de un árbol de 10 m se consumen 100 m de campo. Antes el
árbol estaba al pie de una cuesta. Se quita el título, que repetía el pie. Sigue en `borrador`:
falta la revisión técnica final.

## Procedencia actual

El dibujo es el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/06-cap05-7s-campo.svg` y lo produce
`tools/figuras/modelos_06.py`. Los textos, las trayectorias, las cotas y lo que tiene que ser exacto
los pone `siete_s()`, en `tools/figuras/06_procedimientos.py`, con matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/06_procedimientos.py [--lang en] 06-cap05-7s-campo
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Versión anterior

Imagen de mapa de bits. Esta figura no tenía ficha hasta ahora.
