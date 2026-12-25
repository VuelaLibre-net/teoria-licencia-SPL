---
schema: 1
figura: 05-cap04-hilo-lana-estados.svg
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
- el horizonte se inclina como en un giro a la izquierda
- 'resbale: hilo hacia fuera y bola hacia dentro'
- 'derrape: hilo hacia dentro y bola hacia fuera'
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/05_principios_vuelo.py
---

# 05-cap04-hilo-lana-estados

**Qué enseña.** Qué hacen el hilo de lana y la bola en un giro a la izquierda: resbale, coordinado y
derrape. Texto en `cap04-control.qmd`.

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Los relojes van sin cifras y hay
una sola bola, que se mueve al lado contrario del hilo. La anterior llevaba además un inclinómetro
siempre centrado. Sigue en `borrador`: falta la revisión técnica final.

## Procedencia actual

El dibujo es el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/05-cap04-hilo-lana-estados.svg` y lo
produce `tools/figuras/modelos_05.py`. Los textos, las fuerzas, las cotas y lo que tiene que ser
exacto los pone `hilo_lana()`, en `tools/figuras/05_principios_vuelo.py`, con matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/05_principios_vuelo.py [--lang en] 05-cap04-hilo-lana-estados
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Versión anterior

Imagen de mapa de bits. Esta figura no tenía ficha hasta ahora.
