---
schema: 1
figura: 09-cap02-tablilla-desvios.svg
tipo: diagrama-tecnico
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: tablilla de desvíos de la brújula de un ASK 21, fotografía aportada por el autor
    licencia: pendiente de confirmar (se presume la de la obra)
restricciones: sin matrícula ni datos que identifiquen al propietario
revision:
  persona:
  fecha:
master_editable: tools/figuras/09_navegacion.py
---

# 09-cap02-tablilla-desvios

**Qué enseña.** La tablilla de desvíos de un ASK 21, redibujada de la real y rotulada en inglés: filas *For* con los rumbos magnéticos de 30 en 30 grados y filas *Steer* con la corrección que se suma a la brújula (0 en casi todos, +5 en 090º y 120º, +3 en 240º). Abajo, la fecha en que se levantó (27/03/19) y la marca de la brújula (Airpath).

**Por qué existe.** Sustituye el 15 de diciembre de 2026 (auditoría dic. 2026, COH-02) a una tablilla en alemán que no casaba con la tabla del texto y tenía un salto de +9º entre dos filas. El texto avisa de que hay tablillas que dan sólo la corrección, como ésta, y otras que dan el rumbo de brújula, como la tabla del capítulo.

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Era una foto y pasa a dibujo.
Mismas correcciones, misma fecha y misma marca de brújula, cotejadas con la foto. Las cifras
manuscritas son un calco de la lámina; la rejilla y los rótulos impresos los dibuja el código. Es
igual en las dos ediciones, porque la tablilla va en inglés. Está en `borrador`: falta la revisión
técnica final.

## Procedencia actual

El modelo es una lámina que hizo Ramón con el generador de imágenes de OpenAI en diciembre de 2026.
De ella se calcan sólo las cifras manuscritas, que están en
`tools/figuras/arte/09-cap02-tablilla.svg` y las produce `tools/figuras/modelos_09.py`. El resto lo
dibuja `tablilla_desvios()`, en `tools/figuras/09_navegacion.py`, con matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/09_navegacion.py [--lang en] 09-cap02-tablilla-desvios
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="80%"`.

## Procedencia de la versión anterior

Fotografía aportada por el autor.

## Pendiente

El paso de 0 a +5 entre 060º y 090º roza lo que el recuadro de airmanship llama «salto brusco». Si
se cambia, mejor una tablilla con desvíos que varíen de forma más suave.
