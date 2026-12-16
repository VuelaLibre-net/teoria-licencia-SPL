---
schema: 1
figura: 05-cap02-curva-polar-viento-de-cara.png
tipo: grafico-cuantitativo
estado: borrador
fecha: '2026-12-16'
herramienta:
  nombre: Importación local
  version: ''
fuentes:
  - referencia: "FAA, Glider Flying Handbook, FAA-H-8083-13B, 2024 (recursos/fuentes/faa/faa-h-8083-13b-glider-flying-handbook-2024.pdf), cap. 5, figura 5-12 «Best speed to fly in a 20-knot headwind»"
    licencia: "dominio público (obra del Gobierno de EE. UU.)"
restricciones:
  - la llave superior se rotula «Viento de cara (40 km/h)»
  - el eje vertical va de 0,5 en 0,5 sin saltos
revision:
  persona: ''
  fecha: ''
master_editable: ""
---

# 05-cap02-curva-polar-viento-de-cara

**Qué enseña.** Con viento de cara, la tangente sale de un punto desplazado a la derecha tantos km/h como mide el viento, y la velocidad de mejor planeo sobre el suelo sube. Texto en `cap02-mecanica-de-vuelo.qmd`, «La curva polar».

**Estado.** Marcada con `.corregir` el 13 de diciembre de 2026 (auditoría dic. 2026, TEC-10, hallazgo medio). Pendiente de rehacer en el lote de ilustraciones (issue #90).

## Procedencia

La figura actual entró en la migración a Quarto del 15 de julio de 2026 sin procedencia documentada. Es una adaptación a km/h de la figura 5-12 del GFH (dominio público).

## Qué falla en la figura actual

* La llave superior dice «Cambio de viento de cara», calco de *headwind change*.
* El eje vertical salta de 5,5 a 6,5 m/s: falta 6,0.

## Cómo rehacerla

Cambiar el rótulo de la llave por «Viento de cara (40 km/h)» y corregir la escala vertical
(última marca 6,0, o seguir de 0,5 en 0,5 hasta 6,5). Si la polar del cap02 se rehace por código,
conviene hacer ésta con el mismo script y la misma curva.

## Edición inglesa

Llave «Headwind (40 km/h)», ejes «Indicated airspeed (km/h)» y «Sink rate (m/s)», recuadro «Best glide speed».


## Sustitución del 2026-12-16

Imagen importada en el taller; pendiente de revisión técnica.
