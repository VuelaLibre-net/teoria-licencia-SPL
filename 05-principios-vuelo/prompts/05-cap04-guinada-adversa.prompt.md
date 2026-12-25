---
schema: 1
figura: 05-cap04-guinada-adversa.svg
tipo: diagrama-conceptual
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
- referencia: el propio capítulo
  licencia: contenido propio del manual
restricciones:
- 'alabeo a la derecha: sube el alerón derecho y baja el izquierdo'
- la resistencia mayor es la del ala izquierda, con la flecha más larga
- el morro guiña a la izquierda
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/05_principios_vuelo.py
---

# 05-cap04-guinada-adversa

**Qué enseña.** Al alabear, el alerón que baja aumenta la resistencia de su ala y el morro guiña al
lado contrario del giro. Texto en `cap04-control.qmd`.

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Mismo dibujo, un alabeo a la
derecha. Se rotula el alabeo. El texto alternativo describía un alabeo a la izquierda y se ha
corregido. Sigue en `borrador`: falta la revisión técnica final.

## Procedencia actual

El dibujo es el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/05-cap04-guinada-adversa.svg` y lo produce
`tools/figuras/modelos_05.py`. Los textos, las fuerzas, las cotas y lo que tiene que ser exacto los
pone `guinada_adversa()`, en `tools/figuras/05_principios_vuelo.py`, con matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/05_principios_vuelo.py [--lang en] 05-cap04-guinada-adversa
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Versión anterior

Imagen de mapa de bits. Esta figura no tenía ficha hasta ahora.
