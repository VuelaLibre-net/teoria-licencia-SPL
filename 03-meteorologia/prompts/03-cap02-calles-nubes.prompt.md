---
schema: 1
figura: 03-cap02-calles-nubes.svg
tipo: diagrama-conceptual
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "FAA, Glider Flying Handbook, FAA-H-8083-13B, 2024 (recursos/fuentes/faa/faa-h-8083-13b-glider-flying-handbook-2024.pdf), cap. 9, fig. 9-12 «Circulation across a cloud street», p. 9-11"
    licencia: "dominio público (obra del Gobierno de EE. UU.)"
restricciones:
  - cuatro rodillos que giran en sentidos alternos (antihorario, horario, antihorario, horario)
  - ascendencia bajo cada hilera de cúmulos; descendencia en el claro intermedio
  - capa convectiva de altura H limitada por una inversión; unas 3H entre calles
  - viento a lo largo de las calles, perpendicular al dibujo
revision:
  persona: ""
  fecha: ""
master_editable: tools/figuras/03_meteorologia.py
---

# 03-cap02-calles-nubes

**Qué enseña.** Por qué bajo cada calle de nubes hay ascendencia y entre dos calles descendencia: la
capa convectiva se organiza en rodillos que giran en sentidos opuestos, y la separación entre calles
es del orden de tres veces su altura. Texto en `cap02-viento.qmd`, «Calles de nubes y convergencias
del relieve».

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Mismos giros y misma proporción
entre la altura H y la separación de 3H; sólo cambia el estilo. Sigue en `borrador`: falta la
revisión técnica final.

## Procedencia actual

Dibujada con matplotlib 3.10.9 por `calles_nubes()`, en `tools/figuras/03_meteorologia.py`, a partir
de sus datos, con el aspecto de la lámina que hizo Ramón con el generador de imágenes de Google en
diciembre de 2026.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/03_meteorologia.py [--lang en] 03-cap02-calles-nubes
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Procedencia de la versión anterior

Dibujada por código con `tools/figuras/03_meteorologia.py` (`calles-nubes`) y
`tools/figuras/estilo.py` (Libertinus Sans, 330 ppp, ancho fijo 15 cm). Composición tomada de la
figura 9-12 del *Glider Flying Handbook*: corte transversal de dos calles, con el viento entrando en
el plano del dibujo. La figura anterior entró en la migración a Quarto del 15 de julio de 2026 sin
procedencia documentada.

## Qué fallaba antes de diciembre de 2026

* Cada semicírculo de los cuatro rodillos llevaba dos puntas de flecha enfrentadas: los arcos
  superiores apuntaban hacia abajo por los dos extremos y los inferiores hacia arriba. Ningún rodillo
  giraba, y las flechas chocaban bajo los cúmulos y en el claro, al revés de lo que explica el texto.
* Rotulaba `H`, `3H` e «Inversión» sin que el capítulo explicara qué eran.

## Cómo se rehízo la versión anterior

Se dibuja por código: el sentido de giro de cada rodillo es la idea que enseña la figura, y un
generador de imágenes no garantiza que las flechas giren en el sentido correcto. Regenerar con
`python3 tools/figuras/03_meteorologia.py --lang all calles-nubes`.

## Edición inglesa de la versión anterior

«Wind along the streets», «≈ 3H between streets», «Inversion: top of the convective layer», «Lift»,
«Sink». Pie: «Circulation across two cloud streets, seen in cross-section with the wind blowing into
the page: four rolls turning in alternate directions rise together under each row of cumulus and
sink together in the clear gap between them.»
