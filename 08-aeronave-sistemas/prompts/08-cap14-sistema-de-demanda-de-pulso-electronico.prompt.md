---
schema: 1
figura: 08-cap14-sistema-de-demanda-de-pulso-electronico.svg
tipo: ilustracion-realista
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "texto de cap14-equipo-de-evacuacion-de-emergencia.qmd, «Equipos de oxígeno»"
    licencia: "texto propio"
restricciones:
  - coherente con el texto y el pie del capítulo
  - sin marcas comerciales ni rótulos corruptos
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/08_conocimiento_aeronave.py
---

# 08-cap14-sistema-de-demanda-de-pulso-electronico

**Qué enseña.** Las piezas de un sistema de oxígeno con regulador electrónico a demanda (EDS): botella, regulador, unidad EDS y cánula o mascarilla. Texto en `cap14-equipo-de-evacuacion-de-emergencia.qmd`, «Equipos de oxígeno».

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Mismo montaje. La manguera de
conexión es naranja y el rombo de comburente, amarillo, que es su color normalizado. Está en
`borrador`: falta la revisión técnica final.

## Procedencia actual

El dibujo es el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/08-cap14-oxigeno.svg` y lo produce
`tools/figuras/modelos_08.py`. Los textos, las flechas y lo que tiene que ser exacto los pone
`oxigeno()`, en `tools/figuras/08_conocimiento_aeronave.py`, con matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/08_conocimiento_aeronave.py [--lang en] 08-cap14-sistema-de-demanda-de-pulso-electronico
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="70%"`. El script agranda la letra para compensarlo.

## Procedencia de la versión anterior

La figura actual entró en la migración a Quarto del 15 de julio de 2026 sin procedencia documentada.

## Qué fallaba antes de diciembre de 2026

* Rótulos corruptos, propios de una imagen generada.
* La manguera no va bien conectada.

## Cómo se pidió rehacerla

Rehacer sin rótulos, o con rótulos limpios, y con la manguera de la botella al regulador y del regulador a la cánula.

## Edición inglesa de la versión anterior

Si se rehace sin texto, sirve para las dos ediciones.


## Sustitución del 2026-12-15

Imagen importada en el taller; pendiente de revisión técnica.


## Sustitución del 2026-12-16

Imagen importada en el taller; pendiente de revisión técnica. Herramienta anterior: Importación local.
