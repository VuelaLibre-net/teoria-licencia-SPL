---
schema: 1
figura: 03-cap09-cizalladura.svg
tipo: diagrama-conceptual
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "FAA, Aviation Weather (AC 00-6B), 2016 (recursos/fuentes/faa/faa-ac-00-6b-aviation-weather-2016.pdf), microrráfagas"
    licencia: "dominio público (obra del Gobierno de EE. UU.)"
restricciones:
  - texto visible en español, con la ortografía de la RAE
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/03_meteorologia.py
---

# 03-cap09-cizalladura

**Qué enseña.** Cómo evoluciona un reventón o microrráfaga: la columna descendente dentro del Cb, el
impacto contra el suelo y la expansión horizontal con el rodillo del borde, en perfil y en planta.
Texto en `cap09-peligros-para-el-vuelo.qmd`, «Cizalladura (Windshear) en el circuito final».

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Se quita el recuadro inferior,
que repetía el pie palabra por palabra. Sigue en `borrador`: falta la revisión técnica final.

## Procedencia actual

El dibujo es el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/03-cap09-cizalladura.svg` y lo produce
`tools/figuras/modelos_03.py`. Los textos, las escalas y lo que tiene que ser exacto los pone
`cizalladura()`, en `tools/figuras/03_meteorologia.py`, con matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/03_meteorologia.py [--lang en] 03-cap09-cizalladura
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Procedencia de la versión anterior

La figura actual entró en la migración a Quarto sin procedencia documentada.

## Qué fallaba antes de diciembre de 2026

* El título escribe «Micro ráfaga descendente y cizalladura», con «Micro ráfaga» en dos palabras. La
  forma correcta es «microrráfaga», en una sola palabra y con doble erre.

## Cómo se rehízo la versión anterior

Editar sólo el título: «Microrráfaga descendente y cizalladura». El resto de la figura no cambia.

## Edición inglesa de la versión anterior

«Microburst and wind shear», «Downdraft», «Ground impact», «Horizontal outflow», «Downflow /
outflow», «Internal updraft», «Circulation / roll at the edge».


## Sustitución del 2026-12-15

Imagen importada en el taller; pendiente de revisión técnica.


## Sustitución del 2026-12-16

Imagen importada en el taller; pendiente de revisión técnica. Herramienta anterior: Importación local.
