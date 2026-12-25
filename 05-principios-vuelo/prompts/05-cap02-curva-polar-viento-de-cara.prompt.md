---
schema: 1
figura: 05-cap02-curva-polar-viento-de-cara.svg
tipo: grafico-cuantitativo
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "FAA, Glider Flying Handbook, FAA-H-8083-13B, 2024 (recursos/fuentes/faa/faa-h-8083-13b-glider-flying-handbook-2024.pdf), cap. 5, figura 5-12 «Best speed to fly in a 20-knot headwind»"
    licencia: "dominio público (obra del Gobierno de EE. UU.)"
restricciones:
  - la banda de 0 a 40 km/h se rotula «viento de cara: 40 km/h»
  - el eje vertical va de 0,5 en 0,5 sin saltos
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/05_principios_vuelo.py
---

# 05-cap02-curva-polar-viento-de-cara

**Qué enseña.** Con viento de cara, la tangente sale de un punto desplazado a la derecha tantos km/h como mide el viento, y la velocidad de mejor planeo sobre el suelo sube. Texto en `cap02-mecanica-de-vuelo.qmd`, «La curva polar».

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Dibujada con sus datos, con las
dos escalas regulares: en la anterior, el tramo de 0 a 40 km/h llevaba otro paso. La polar es de
otro planeador de ejemplo, con mínimo descenso de 0,9 m/s a 75 km/h. Los contactos se calculan: 99
km/h en calma y 113 km/h con 40 km/h de cara. La tangente en calma es nueva. Sigue en `borrador`:
falta la revisión técnica final.

## Procedencia actual

Dibujada entera con matplotlib 3.10.9 por `polar_viento_de_cara()`, en
`tools/figuras/05_principios_vuelo.py`, con el aspecto de la lámina que hizo Ramón con el generador
de imágenes de Google en diciembre de 2026.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/05_principios_vuelo.py [--lang en] 05-cap02-curva-polar-viento-de-cara
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Procedencia de la versión anterior

La figura actual entró en la migración a Quarto del 15 de julio de 2026 sin procedencia documentada. Es una adaptación a km/h de la figura 5-12 del GFH (dominio público).

## Qué fallaba antes de diciembre de 2026

* La llave superior dice «Cambio de viento de cara», calco de *headwind change*.
* El eje vertical salta de 5,5 a 6,5 m/s: falta 6,0.

## Cómo se pidió rehacerla

Cambiar el rótulo de la llave por «Viento de cara (40 km/h)» y corregir la escala vertical
(última marca 6,0, o seguir de 0,5 en 0,5 hasta 6,5). Si la polar del cap02 se rehace por código,
conviene hacer ésta con el mismo script y la misma curva.

## Edición inglesa de la versión anterior

Llave «Headwind (40 km/h)», ejes «Indicated airspeed (km/h)» y «Sink rate (m/s)», recuadro «Best glide speed».


## Sustitución del 2026-12-16

Imagen importada en el taller; pendiente de revisión técnica.
