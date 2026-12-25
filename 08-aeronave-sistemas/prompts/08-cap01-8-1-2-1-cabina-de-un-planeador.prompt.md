---
schema: 1
figura: 08-cap01-8-1-2-1-cabina-de-un-planeador.svg
tipo: diagrama-tecnico
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "texto de cap01-estructura.qmd, «La cúpula»"
    licencia: "texto propio"
restricciones:
  - coherente con el texto y el pie del capítulo
  - sin marcas comerciales ni rótulos corruptos
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/08_conocimiento_aeronave.py
---

# 08-cap01-8-1-2-1-cabina-de-un-planeador

**Qué enseña.** Dónde están los mandos de una cabina de planeador, con la leyenda numerada y el código de colores de CS 22.780. Texto en `cap01-estructura.qmd`, «La cúpula».

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Mismos 18 mandos y mismos
colores: aerofrenos en azul, compensador en verde, suelta en amarillo y apertura de emergencia en
rojo. Se conserva la advertencia «Tirar de 16 y 3 hacia atrás». Está en `borrador`: falta la
revisión técnica final.

## Procedencia actual

El dibujo es el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/08-cap01-cabina.svg` y lo produce
`tools/figuras/modelos_08.py`. Los textos, las flechas y lo que tiene que ser exacto los pone
`cabina()`, en `tools/figuras/08_conocimiento_aeronave.py`, con matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/08_conocimiento_aeronave.py [--lang en] 08-cap01-8-1-2-1-cabina-de-un-planeador
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Procedencia de la versión anterior

La figura actual entró en la migración a Quarto del 15 de julio de 2026 sin procedencia documentada.

## Qué fallaba antes de diciembre de 2026

* La leyenda numerada no nombra el anemómetro, que sí aparece en el panel.
* El compensador (1) no está pintado de verde.
* Los dos mandos de cúpula son rojos: si uno de ellos también la abre normalmente, debe ser blanco con banda roja (AMC 22.780).

## Cómo se pidió rehacerla

Conservar la lámina y corregir sólo los colores y la leyenda: compensador verde, aerofrenos azul, suelta amarilla, desprendimiento de cúpula rojo y, si procede, el mando de apertura normal blanco con banda roja. Añadir el anemómetro a la leyenda.

## Edición inglesa de la versión anterior

La leyenda va en español. Hace falta una versión con la leyenda en inglés; el pie inglés ya lleva *(FIX: …)*.


## Sustitución del 2026-12-15

Imagen importada en el taller; pendiente de revisión técnica.
