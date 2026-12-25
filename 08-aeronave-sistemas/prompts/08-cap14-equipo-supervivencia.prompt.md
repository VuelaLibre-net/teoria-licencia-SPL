---
schema: 1
figura: 08-cap14-equipo-supervivencia.svg
tipo: ilustracion-realista
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "texto de cap14-equipo-de-evacuacion-de-emergencia.qmd, «Kit de supervivencia esencial»"
    licencia: "texto propio"
restricciones:
  - coherente con el texto y el pie del capítulo
  - sin marcas comerciales ni rótulos corruptos
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/08_conocimiento_aeronave.py
---

# 08-cap14-equipo-supervivencia

**Qué enseña.** Qué lleva el kit de supervivencia básico del texto: agua, espejo de señales, silbato, manta térmica, móvil y batería externa, y la PLB. Texto en `cap14-equipo-de-evacuacion-de-emergencia.qmd`, «Kit de supervivencia esencial».

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Mismos ocho elementos. El
botiquín va en verde con cruz blanca, el color normalizado de primeros auxilios. Está en `borrador`:
falta la revisión técnica final.

## Procedencia actual

El dibujo es el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
OpenAI en diciembre de 2026. Está en `tools/figuras/arte/08-cap14-supervivencia.svg` y lo produce
`tools/figuras/modelos_08.py`. Los textos, las flechas y lo que tiene que ser exacto los pone
`supervivencia()`, en `tools/figuras/08_conocimiento_aeronave.py`, con matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/08_conocimiento_aeronave.py [--lang en] 08-cap14-equipo-supervivencia
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="70%"`. El script agranda la letra para compensarlo.

## Procedencia de la versión anterior

La figura actual entró en la migración a Quarto del 15 de julio de 2026 sin procedencia documentada.

## Qué fallaba antes de diciembre de 2026

* La PLB parece una emisora VHF portátil.
* Faltan el silbato, el móvil y la batería externa que cita el texto.
* Lleva un botiquín que el texto no menciona.

## Cómo se pidió rehacerla

Alinear el dibujo con la lista del texto: PLB con aspecto de baliza, silbato, móvil, batería externa; quitar el botiquín o añadirlo al texto.

## Edición inglesa de la versión anterior

Si no lleva texto, sirve para las dos ediciones.


## Sustitución del 2026-12-15

Imagen importada en el taller; pendiente de revisión técnica.
