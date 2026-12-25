---
schema: 1
figura: 08-cap11-lastre-agua.svg
tipo: diagrama-tecnico
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "texto de cap11-sistemas-de-lastre-con-agua.qmd, «Componentes del sistema»"
    licencia: "texto propio"
restricciones:
  - coherente con el texto y el pie del capítulo
  - sin marcas comerciales ni rótulos corruptos
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/08_conocimiento_aeronave.py
---

# 08-cap11-lastre-agua

**Qué enseña.** Las palancas del sistema de lastre compartimentado y la posición de las válvulas. Texto en `cap11-sistemas-de-lastre-con-agua.qmd`, «Componentes del sistema».

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Eran dos fotos y pasan a dibujo,
con los rótulos «Válvula cerrada» y «Válvula abierta». Está en `borrador`: falta la revisión técnica
final.

## Procedencia actual

El dibujo es el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/08-cap11-lastre.svg` y lo produce
`tools/figuras/modelos_08.py`. Los textos, las flechas y lo que tiene que ser exacto los pone
`lastre()`, en `tools/figuras/08_conocimiento_aeronave.py`, con matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/08_conocimiento_aeronave.py [--lang en] 08-cap11-lastre-agua
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Procedencia de la versión anterior

La figura actual entró en la migración a Quarto del 15 de julio de 2026 sin procedencia documentada.

## Qué fallaba antes de diciembre de 2026

* Las cartelas están en inglés: «Drain valve closed» y «Drain valve open».

## Cómo se pidió rehacerla

Traducir las cartelas a «Válvula cerrada» y «Válvula abierta» en la edición española. El texto ya explica las dos palancas y el pie está corregido.

## Edición inglesa de la versión anterior

La imagen actual, con las cartelas en inglés, sirve tal cual para la edición inglesa; allí no lleva marca de revisión.


## Sustitución del 2026-12-15

Imagen importada en el taller; pendiente de revisión técnica.
