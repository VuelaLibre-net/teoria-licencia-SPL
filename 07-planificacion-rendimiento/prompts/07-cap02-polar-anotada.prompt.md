---
schema: 1
figura: 07-cap02-polar-anotada.svg
tipo: gráfico cuantitativo
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "texto de cap02-polar-de-velocidades-de-planeadores-o-velocidad-de-crucero.qmd, «La polar: tu curva de rendimiento»"
    licencia: "texto propio"
restricciones:
  - ningún rótulo atravesado por una línea
  - mismas velocidades que el texto
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/07_planificacion.py
---

# 07-cap02-polar-anotada

**Qué enseña.** La curva polar y sus tres velocidades clave: pérdida, mínimo descenso y máximo planeo, con la tangente desde el origen. Texto en `cap02-polar-de-velocidades-de-planeadores-o-velocidad-de-crucero.qmd`, «La polar: tu curva de rendimiento».

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. La curva pasa ahora por los
puntos que lee el capítulo: unos 0,8 m/s a 95 km/h y 2 m/s a 140 km/h, donde la anterior marcaba
unos 1,7. La tangente toca justo en 95 km/h. Los números 1, 2 y 3 son los del pie. Está en
`borrador`: falta la revisión técnica final.

## Procedencia actual

Dibujada entera con matplotlib 3.10.9 por `polar_anotada()`, en `tools/figuras/07_planificacion.py`,
con el aspecto de una lámina que hizo Ramón con el generador de imágenes de Google en diciembre de
2026. Las cifras salen del capítulo y están anotadas en el docstring de la función. Si el texto
cambia un número, hay que cambiarlo ahí y regenerar: ningún guardián detecta la divergencia.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/07_planificacion.py [--lang en] 07-cap02-polar-anotada
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Procedencia de la versión anterior

La figura actual entró en la migración a Quarto del 15 de julio de 2026 sin procedencia documentada.

## Qué fallaba antes de diciembre de 2026

* Las líneas discontinuas verticales y la marca 80 del eje superior atraviesan los rótulos girados «Vi: pérdida», «Vi: mín. desc.» y «Vi: máx. planeo».

## Cómo se pidió rehacerla

Editar la lámina: desplazar los tres rótulos a un lado de su línea, o cortar la línea a su paso, y separarlos de la marca 80. Las curvas y las velocidades (pérdida hacia 70 km/h, mínimo descenso hacia 85 km/h con 0,8 m/s, máximo planeo hacia 95 km/h) no cambian: el capítulo calcula la fineza a partir de esta figura.

Si se rehace entera, por código (`tools/figuras/07_planificacion.py`), con la misma polar que `07-cap02-polar-peso` en seco.

## Edición inglesa de la versión anterior

Labels «IAS: stall», «IAS: min. sink», «IAS: best glide», «glide angle».


## Sustitución del 2026-12-15

Imagen importada en el taller; pendiente de revisión técnica.


## Sustitución del 2026-12-15

Imagen importada en el taller; pendiente de revisión técnica. Herramienta anterior: Importación local.
