---
schema: 1
figura: 08-cap06-un-sistema-de-variometro-de-energia-tota.svg
tipo: diagrama-tecnico
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "texto de cap06-instrumentos.qmd, «Variómetro de energía total (TE)»"
    licencia: "texto propio"
restricciones:
  - coherente con el texto y el pie del capítulo
  - sin marcas comerciales ni rótulos corruptos
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/08_conocimiento_aeronave.py
---

# 08-cap06-un-sistema-de-variometro-de-energia-tota

**Qué enseña.** Cómo se instala un variómetro de energía total: pitot y estática al anemómetro y al altímetro, y el variómetro con su botella de capacidad conectado a la sonda TE de la deriva. Texto en `cap06-instrumentos.qmd`, «Variómetro de energía total (TE)».

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Mismo circuito. Los nombres de
los instrumentos van en el idioma del libro, en lugar de «ASI» y «ALT», y la esfera ampliada lleva
una escala de 0, ±5 y ±10 m/s. Está en `borrador`: falta la revisión técnica final.

## Procedencia actual

El dibujo es el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/08-cap06-variometro.svg` y lo produce
`tools/figuras/modelos_08.py`. Los textos, las flechas y lo que tiene que ser exacto los pone
`variometro()`, en `tools/figuras/08_conocimiento_aeronave.py`, con matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/08_conocimiento_aeronave.py [--lang en] 08-cap06-un-sistema-de-variometro-de-energia-tota
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Procedencia de la versión anterior

La figura actual entró en la migración a Quarto del 15 de julio de 2026 sin procedencia documentada.

## Qué fallaba antes de diciembre de 2026

* La esfera ampliada del variómetro tiene la escala corrupta: un 2 en lugar del 0 y cifras repetidas o ilegibles.
* El rótulo de la sonda dice que «regula» la presión estática; debe decir que sustituye a la toma estática del variómetro y da presión estática menos dinámica.

## Cómo se pidió rehacerla

Redibujar en vectorial: esfera simétrica (0, ±2, ±4… m/s, o ±5 m/s), circuitos de pitot, estática y TE separados por color, y rótulo correcto de la sonda.

## Edición inglesa de la versión anterior

Los rótulos van en español. Hace falta una versión inglesa.


## Sustitución del 2026-12-15

Imagen importada en el taller; pendiente de revisión técnica.


## Sustitución del 2026-12-16

Imagen importada en el taller; pendiente de revisión técnica. Herramienta anterior: Importación local.


## Sustitución del 2026-12-16

Imagen importada en el taller; pendiente de revisión técnica. Herramienta anterior: Importación local.
