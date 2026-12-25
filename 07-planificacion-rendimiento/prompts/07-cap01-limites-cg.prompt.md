---
schema: 1
figura: 07-cap01-limites-cg.svg
tipo: diagrama-cuantitativo
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "texto de cap01-masa-y-centro-de-gravedad.qmd, «Centrado en biplaza»"
    licencia: "texto propio"
restricciones:
  - rotular todas las cifras de los ejes
  - ninguna línea sin rótulo
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/07_planificacion.py
---

# 07-cap01-limites-cg

**Qué enseña.** El diagrama de carga de un biplaza: qué combinaciones de peso delante y detrás quedan dentro de límites. Texto en `cap01-masa-y-centro-de-gravedad.qmd`, «Centrado en biplaza».

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Misma zona y mismo punto de
ejemplo. Los rótulos van dentro de la gráfica, en lugar de una leyenda, y se inserta más ancha para
que se lean. Está en `borrador`: falta la revisión técnica final.

## Procedencia actual

Dibujada entera con matplotlib 3.10.9 por `limites_cg()`, en `tools/figuras/07_planificacion.py`,
con el aspecto de una lámina que hizo Ramón con el generador de imágenes de Google en diciembre de
2026. Las cifras salen del capítulo y están anotadas en el docstring de la función. Si el texto
cambia un número, hay que cambiarlo ahí y regenerar: ningún guardián detecta la divergencia.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/07_planificacion.py [--lang en] 07-cap01-limites-cg
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="70%"`. El script agranda la letra para compensarlo.

## Procedencia de la versión anterior

La figura actual entró en la migración a Quarto del 15 de julio de 2026 sin procedencia documentada.

## Qué fallaba antes de diciembre de 2026

* El 60 de los dos ejes no está rotulado.
* Hay dos líneas discontinuas sin rótulo, en torno a 96 kg delante y 84 kg detrás, que el texto no explica.

## Cómo se pidió rehacerla

Editar la lámina actual: rotular el 60 en los dos ejes y explicar con un rótulo breve las líneas discontinuas, o retirarlas. El resto de la zona verde (al menos 70 kg delante, o 60 kg con 70 kg o más detrás; máximo 110 kg por asiento y 100 kg detrás con 110 delante) no cambia.

## Edición inglesa de la versión anterior

Axes «front seat (kg)», «rear seat (kg)»; zone «within limits».


## Sustitución del 2026-12-15

Imagen importada en el taller; pendiente de revisión técnica.


## Sustitución del 2026-12-16

Imagen importada en el taller; pendiente de revisión técnica. Herramienta anterior: Importación local.
