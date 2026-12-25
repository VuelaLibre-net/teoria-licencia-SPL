---
schema: 1
figura: 08-cap14-1-11-2-equipos-de-emergencia-a-bordo.svg
tipo: diagrama-tecnico
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "texto de cap14-equipo-de-evacuacion-de-emergencia.qmd, «Balizas de localización: ELT y PLB»"
    licencia: "texto propio"
restricciones:
  - coherente con el texto y el pie del capítulo
  - sin marcas comerciales ni rótulos corruptos
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/08_conocimiento_aeronave.py
---

# 08-cap14-1-11-2-equipos-de-emergencia-a-bordo

**Qué enseña.** Qué aspecto tiene una baliza personal de 406 MHz (PLB). Texto en `cap14-equipo-de-evacuacion-de-emergencia.qmd`, «Balizas de localización: ELT y PLB».

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Mismo comunicador y misma
aplicación. Se quitan las horas y los textos minúsculos, y se imprime más ancha. Está en `borrador`:
falta la revisión técnica final.

## Procedencia actual

El dibujo es el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/08-cap14-mensajero.svg` y lo produce
`tools/figuras/modelos_08.py`. Los textos, las flechas y lo que tiene que ser exacto los pone
`mensajero()`, en `tools/figuras/08_conocimiento_aeronave.py`, con matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/08_conocimiento_aeronave.py [--lang en] 08-cap14-1-11-2-equipos-de-emergencia-a-bordo
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="80%"`. El script agranda la letra para compensarlo.

## Procedencia de la versión anterior

La figura actual entró en la migración a Quarto del 15 de julio de 2026 sin procedencia documentada.

## Qué fallaba antes de diciembre de 2026

* Es un comunicador satelital comercial (SPOT X) con su app, no una baliza de 406 MHz.
* Lleva marcas comerciales.
* El texto ya separa las balizas de 406 MHz de los mensajeros comerciales, y el pie actual lo dice.

## Cómo se pidió rehacerla

Sustituir por una PLB de 406 MHz genérica, con su antena y su etiqueta de registro, sin marcas comerciales.

## Edición inglesa de la versión anterior

Si no lleva texto, la misma imagen sirve para las dos ediciones.


## Sustitución del 2026-12-15

Imagen importada en el taller; pendiente de revisión técnica.
