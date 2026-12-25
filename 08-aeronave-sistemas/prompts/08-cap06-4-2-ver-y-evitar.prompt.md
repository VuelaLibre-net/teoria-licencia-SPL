---
schema: 1
figura: 08-cap06-4-2-ver-y-evitar.svg
tipo: diagrama-conceptual
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "texto de cap06-instrumentos.qmd, «Aviónica: comunicación y seguridad»"
    licencia: "texto propio"
restricciones:
  - coherente con el texto y el pie del capítulo
  - sin marcas comerciales ni rótulos corruptos
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/08_conocimiento_aeronave.py
---

# 08-cap06-4-2-ver-y-evitar

**Qué enseña.** Cómo presenta FLARM un tráfico: otro planeador abajo, «a las once». Texto en `cap06-instrumentos.qmd`, «Aviónica: comunicación y seguridad».

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. La foto de cabina pasa a dibujo.
Los relojes del panel van sin cifras, porque las de la foto no tenían sentido, y el FLARM, sin
logotipo. Está en `borrador`: falta la revisión técnica final.

## Procedencia actual

El dibujo es el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/08-cap06-flarm.svg` y
`tools/figuras/arte/08-cap06-veleros.svg` y lo produce `tools/figuras/modelos_08.py`. Los textos,
las flechas y lo que tiene que ser exacto los pone `flarm()`, en
`tools/figuras/08_conocimiento_aeronave.py`, con matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/08_conocimiento_aeronave.py [--lang en] 08-cap06-4-2-ver-y-evitar
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Procedencia de la versión anterior

La figura actual entró en la migración a Quarto del 15 de julio de 2026 sin procedencia documentada.

## Qué fallaba antes de diciembre de 2026

* Los diales de la foto de cabina, a la izquierda, tienen cifras sin sentido.
* El esquema del FLARM, a la derecha, está bien.

## Cómo se pidió rehacerla

Sustituir la foto de cabina por una limpia o recortarla, y conservar el esquema del FLARM.

## Edición inglesa de la versión anterior

Revisar si el esquema lleva texto; si lo lleva, hace falta versión inglesa.


## Sustitución del 2026-12-15

Imagen importada en el taller; pendiente de revisión técnica.
