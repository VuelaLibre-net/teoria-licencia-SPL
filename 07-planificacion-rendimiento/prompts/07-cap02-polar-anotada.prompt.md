---
schema: 1
figura: 07-cap02-polar-anotada.png
tipo: gráfico cuantitativo
estado: borrador
fecha: '2026-12-15'
herramienta:
  nombre: Importación local
  version: ''
fuentes:
  - referencia: "texto de cap02-polar-de-velocidades-de-planeadores-o-velocidad-de-crucero.qmd, «La polar: tu curva de rendimiento»"
    licencia: "texto propio"
restricciones:
  - ningún rótulo atravesado por una línea
  - mismas velocidades que el texto
revision:
  persona: ''
  fecha: ''
master_editable: ""
---

# 07-cap02-polar-anotada

**Qué enseña.** La curva polar y sus tres velocidades clave: pérdida, mínimo descenso y máximo planeo, con la tangente desde el origen. Texto en `cap02-polar-de-velocidades-de-planeadores-o-velocidad-de-crucero.qmd`, «La polar: tu curva de rendimiento».

**Estado.** Marcada con `.corregir` el 14 de diciembre de 2026 (auditoría dic. 2026, PED-02). Pendiente de editar en el lote de ilustraciones.

## Procedencia

La figura actual entró en la migración a Quarto del 15 de julio de 2026 sin procedencia documentada.

## Qué falla en la figura actual

* Las líneas discontinuas verticales y la marca 80 del eje superior atraviesan los rótulos girados «Vi: pérdida», «Vi: mín. desc.» y «Vi: máx. planeo».

## Cómo rehacerla

Editar la lámina: desplazar los tres rótulos a un lado de su línea, o cortar la línea a su paso, y separarlos de la marca 80. Las curvas y las velocidades (pérdida hacia 70 km/h, mínimo descenso hacia 85 km/h con 0,8 m/s, máximo planeo hacia 95 km/h) no cambian: el capítulo calcula la fineza a partir de esta figura.

Si se rehace entera, por código (`tools/figuras/07_planificacion.py`), con la misma polar que `07-cap02-polar-peso` en seco.

## Edición inglesa

Labels «IAS: stall», «IAS: min. sink», «IAS: best glide», «glide angle».


## Sustitución del 2026-12-15

Imagen importada en el taller; pendiente de revisión técnica.


## Sustitución del 2026-12-15

Imagen importada en el taller; pendiente de revisión técnica. Herramienta anterior: Importación local.
