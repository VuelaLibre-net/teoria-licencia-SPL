---
schema: 1
figura: 04-cap05-senales-luces.svg
tipo: diagrama-operativo
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
- referencia: el propio capítulo y SERA, apéndice 1, señales con luz
  licencia: documentación oficial / contenido propio del manual
restricciones:
- un solo haz, verde y fijo, de la torre a la cabina
- la aeronave está en vuelo, hacia la pista
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/04_comunicaciones.py
---

# 04-cap05-senales-luces

**Qué enseña.** Cómo se ve desde la cabina una señal hecha con la pistola de luces de la torre: un
haz de color dirigido a la aeronave. La lista de señales y su significado está en el texto,
`cap05-acciones-ante-fallo-de-comunicaciones.qmd`.

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Sigue sin rótulos. Los relojes
del panel van sin cifras. Sigue en `borrador`: falta la revisión técnica final.

## Procedencia actual

El dibujo es el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/04-cap05-senales-luces.svg` y lo produce
`tools/figuras/modelos_04.py`. Los textos, los relojes, las pantallas y lo que tiene que ser exacto
los pone `senales_luces()`, en `tools/figuras/04_comunicaciones.py`, con matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/04_comunicaciones.py [--lang en] 04-cap05-senales-luces
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Versión anterior

Imagen de mapa de bits. Esta figura no tenía ficha hasta ahora.
