---
schema: 1
figura: 04-cap06-interceptacion-serie1.svg
tipo: diagrama-operativo
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
- referencia: SERA.11015, tabla S11-1, serie 1
  licencia: documentación oficial / contenido propio del manual
restricciones:
- el interceptor va por delante y a la izquierda del planeador
- los dos alabean; el interceptor, además, enciende y apaga las luces
- viraje horizontal y lento hacia el rumbo deseado
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/04_comunicaciones.py
---

# 04-cap06-interceptacion-serie1

**Qué enseña.** Qué hace el interceptor en la serie 1, «Ha sido interceptado. Sígame», y cómo
responde el planeador. Texto en `cap06-procedimientos-de-socorro-y-urgencia.qmd`.

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Mismas señales de la serie 1. En
español, «squawk 7700» pasa a «selecciona 7700». Sigue en `borrador`: falta la revisión técnica
final.

## Procedencia actual

El dibujo es el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/04-cap06-interceptacion-serie1.svg` y lo
produce `tools/figuras/modelos_04.py`. Los textos, los relojes, las pantallas y lo que tiene que ser
exacto los pone `interceptacion_serie1()`, en `tools/figuras/04_comunicaciones.py`, con matplotlib
3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/04_comunicaciones.py [--lang en] 04-cap06-interceptacion-serie1
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Versión anterior

Imagen de mapa de bits. Esta figura no tenía ficha hasta ahora.
