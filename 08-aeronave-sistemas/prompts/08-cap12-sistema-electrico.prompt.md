---
schema: 1
figura: 08-cap12-sistema-electrico.svg
tipo: diagrama-tecnico
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "texto de cap12-baterias.qmd, «Protección del sistema: fusibles»"
    licencia: "texto propio"
restricciones:
  - coherente con el texto y el pie del capítulo
  - sin marcas comerciales ni rótulos corruptos
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/08_conocimiento_aeronave.py
---

# 08-cap12-sistema-electrico

**Qué enseña.** Cómo se reparte la corriente desde la batería: fusible principal, interruptor, bus y fusible por equipo, y dónde va la batería. Texto en `cap12-baterias.qmd`, «Protección del sistema: fusibles».

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Mismo esquema. La flecha
«Batería, detrás del asiento» señala la batería. Las pantallas van sin frecuencias ni altitudes y se
dibuja el borne negativo a masa. Está en `borrador`: falta la revisión técnica final.

## Procedencia actual

El dibujo es el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/08-cap12-esquema.svg` y
`tools/figuras/arte/08-cap12-velero.svg` y lo produce `tools/figuras/modelos_08.py`. Los textos, las
flechas y lo que tiene que ser exacto los pone `electrico()`, en
`tools/figuras/08_conocimiento_aeronave.py`, con matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/08_conocimiento_aeronave.py [--lang en] 08-cap12-sistema-electrico
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Procedencia de la versión anterior

La figura actual entró en la migración a Quarto del 15 de julio de 2026 sin procedencia documentada.

## Qué fallaba antes de diciembre de 2026

* El bus positivo va directo a masa junto a cada instrumento: un cortocircuito.
* Cada equipo debe ir entre su fusible y masa.
* La radio marca frecuencias fuera de la banda aeronáutica, como 170.00 y 152.00.
* Las flechas del mazo van al revés.

## Cómo se pidió rehacerla

Diagrama vectorial: batería → fusible principal junto al borne → interruptor general → bus → fusible de cada equipo → equipo → masa. Radio con una frecuencia de la banda aeronáutica (por ejemplo, 123.500).

## Edición inglesa de la versión anterior

Los rótulos van en español. Hace falta una versión inglesa.


## Sustitución del 2026-12-15

Imagen importada en el taller; pendiente de revisión técnica.


## Sustitución del 2026-12-16

Imagen importada en el taller; pendiente de revisión técnica. Herramienta anterior: Importación local.
