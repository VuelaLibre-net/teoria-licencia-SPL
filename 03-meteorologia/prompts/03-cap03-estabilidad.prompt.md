---
schema: 1
figura: 03-cap03-estabilidad.svg
tipo: diagrama-conceptual
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "FAA, Glider Flying Handbook, FAA-H-8083-13B, 2024 (recursos/fuentes/faa/faa-h-8083-13b-glider-flying-handbook-2024.pdf), cap. 9, estabilidad de una burbuja seca"
    licencia: "dominio público (obra del Gobierno de EE. UU.)"
restricciones:
  - burbuja seca que sube de 20 °C a 11 °C en 3.000 ft (DALR)
  - ambiente a 9 °C (A, inestable) y a 13 °C (B, estable) a esa altura
  - miles con punto: «3.000 ft»
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/03_meteorologia.py
---

# 03-cap03-estabilidad

**Qué enseña.** Que la estabilidad se decide comparando la temperatura de una burbuja que sube con
la del aire que la rodea: si la burbuja queda más caliente, sigue subiendo (A); si queda más fría,
vuelve a bajar (B). Texto en `cap03-termodinamica.qmd`, «Estabilidad atmosférica: el combustible
del vuelo a vela».

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Las etiquetas de 9 °C y 13 °C
llevan el rótulo «Ambiente», y el texto dice que es la burbuja la que queda más caliente o más fría.
Sigue en `borrador`: falta la revisión técnica final.

## Procedencia actual

El dibujo es el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/03-cap03-estabilidad.svg` y lo produce
`tools/figuras/modelos_03.py`. Los textos, las escalas y lo que tiene que ser exacto los pone
`estabilidad()`, en `tools/figuras/03_meteorologia.py`, con matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/03_meteorologia.py [--lang en] 03-cap03-estabilidad
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Procedencia de la versión anterior

La figura actual entró en la migración a Quarto del 15 de julio de 2026 sin procedencia
documentada.

## Qué fallaba antes de diciembre de 2026

* Rotula «3,000 ft», con la coma de millar inglesa, en los dos paneles. En la edición española es
  «3.000 ft».
* No es un error, pero conviene saberlo: el panel B (ambiente de 20 a 13 °C en 3.000 ft, unos
  2,3 °C/1.000 ft) es estable para una burbuja **seca**; para una saturada sería condicionalmente
  inestable. Por eso el pie del capítulo dice que la burbuja es seca.

## Cómo se rehízo la versión anterior

Editar sólo los dos rótulos «3,000 ft» → «3.000 ft» en la edición española. La inglesa conserva
«3,000 ft».

## Edición inglesa de la versión anterior

Misma figura con «3,000 ft». Pie: «Unstable (A) and stable (B) air for a dry parcel that rises about
3,000 ft (about 1,000 m) from 20 °C and reaches 11 °C. In A the surrounding air cools faster than the
parcel, which stays warmer and keeps rising; in B it cools more slowly, and the parcel ends up colder
and sinks back.»


## Sustitución del 2026-12-15

Imagen importada en el taller; pendiente de revisión técnica.


## Sustitución del 2026-12-16

Imagen importada en el taller; pendiente de revisión técnica. Herramienta anterior: Importación local.
