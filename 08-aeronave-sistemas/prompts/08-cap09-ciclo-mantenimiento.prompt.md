---
schema: 1
figura: 08-cap09-ciclo-mantenimiento.svg
tipo: diagrama-de-flujo
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "texto de cap09-aeronavegabilidad-y-mantenimiento.qmd, «AD y SB: directivas y boletines»"
    licencia: "texto propio"
restricciones:
  - coherente con el texto y el pie del capítulo
  - sin marcas comerciales ni rótulos corruptos
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/08_conocimiento_aeronave.py
---

# 08-cap09-ciclo-mantenimiento

**Qué enseña.** El ciclo de la aeronavegabilidad: AMP, mantenimiento, revisión y ARC. Texto en `cap09-aeronavegabilidad-y-mantenimiento.qmd`, «AD y SB: directivas y boletines».

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Mismas tres etapas alrededor del
AMP. Se recompone, se quita el título y se imprime más ancha. Está en `borrador`: falta la revisión
técnica final.

## Procedencia actual

Los iconos son el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/08-cap09-iconos.svg` y lo produce
`tools/figuras/modelos_08.py`. Los textos, las flechas y lo que tiene que ser exacto los pone
`ciclo()`, en `tools/figuras/08_conocimiento_aeronave.py`, con matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/08_conocimiento_aeronave.py [--lang en] 08-cap09-ciclo-mantenimiento
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="80%"`. El script agranda la letra para compensarlo.

## Procedencia de la versión anterior

La figura actual entró en la migración a Quarto del 15 de julio de 2026 sin procedencia documentada.

## Qué fallaba antes de diciembre de 2026

* Dice «CoA» en vez de «CofA».
* No refleja las dos prórrogas del ARC (ML.A.902).
* Las flechas del tramo inferior izquierdo están enfrentadas.
* Lleva un logotipo borroso.

## Cómo se pidió rehacerla

Rehacer el ciclo en vectorial con los rótulos correctos y las dos prórrogas antes de la revisión completa. Se puede generar por código, como `01-cap02-ciclo-arc.png` del libro 01.

## Edición inglesa de la versión anterior

Los rótulos van en español. Hace falta una versión inglesa.


## Sustitución del 2026-12-15

Imagen importada en el taller; pendiente de revisión técnica.


## Sustitución del 2026-12-16

Imagen importada en el taller; pendiente de revisión técnica. Herramienta anterior: Importación local.
