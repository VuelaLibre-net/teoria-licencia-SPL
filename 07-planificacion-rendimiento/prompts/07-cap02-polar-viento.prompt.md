---
schema: 1
figura: 07-cap02-polar-viento.svg
tipo: gráfico cuantitativo
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "texto de cap02-polar-de-velocidades-de-planeadores-o-velocidad-de-crucero.qmd, «El efecto del viento y del aire descendente»"
    licencia: "texto propio"
restricciones:
  - la tangente sale del punto del eje desplazado tanto como el viento
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/07_planificacion.py
---

# 07-cap02-polar-viento

**Qué enseña.** Por qué con viento de cara se vuela más rápido: la tangente sale 40 km/h a la derecha del origen y toca la polar a más velocidad. Texto en `cap02-polar-de-velocidades-de-planeadores-o-velocidad-de-crucero.qmd`, «El efecto del viento y del aire descendente».

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. La polar es la misma que la de la
figura equivalente del libro 05 y los puntos de contacto se calculan: 99 km/h en calma y 113 km/h
con viento de cara. Se añade la tangente en calma. El eje vertical de la anterior saltaba de 5,5 a
6,5. Está en `borrador`: falta la revisión técnica final.

## Procedencia actual

Dibujada entera con matplotlib 3.10.9 por `polar_viento()`, en `tools/figuras/07_planificacion.py`,
con el aspecto de una lámina que hizo Ramón con el generador de imágenes de Google en diciembre de
2026. Las cifras salen del capítulo y están anotadas en el docstring de la función. Si el texto
cambia un número, hay que cambiarlo ahí y regenerar: ningún guardián detecta la divergencia.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/07_planificacion.py [--lang en] 07-cap02-polar-viento
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Procedencia de la versión anterior

La figura actual entró en la migración a Quarto del 15 de julio de 2026 sin procedencia documentada.

## Edición inglesa de la versión anterior

Labels «headwind 40 km/h», «best glide speed», «sink rate (m/s)», «IAS (km/h)».
