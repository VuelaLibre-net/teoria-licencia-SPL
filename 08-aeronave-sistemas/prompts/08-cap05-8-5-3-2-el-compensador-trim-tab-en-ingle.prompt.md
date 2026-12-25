---
schema: 1
figura: 08-cap05-8-5-3-2-el-compensador-trim-tab-en-ingle.svg
tipo: diagrama-tecnico
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
- referencia: texto de cap05-mandos-de-vuelo.qmd
  licencia: texto propio
restricciones:
- coherente con el texto y el pie del capítulo
- sin marcas comerciales ni rótulos corruptos
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/08_conocimiento_aeronave.py
---

# 08-cap05-8-5-3-2-el-compensador-trim-tab-en-ingle

**Qué enseña.** Dónde está la pestaña del compensador, en el borde de salida del timón de
profundidad. Texto en `cap05-mandos-de-vuelo.qmd`.

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Era una foto y pasa a dibujo. Se
quita un emblema con texto ilegible. Está en `borrador`: falta la revisión técnica final.

## Procedencia actual

El dibujo es el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/08-cap05-compensador.svg` y lo produce
`tools/figuras/modelos_08.py`. Los textos, las flechas y lo que tiene que ser exacto los pone
`compensador()`, en `tools/figuras/08_conocimiento_aeronave.py`, con matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/08_conocimiento_aeronave.py [--lang en] 08-cap05-8-5-3-2-el-compensador-trim-tab-en-ingle
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="60%"`. El script agranda la letra para compensarlo.

## Procedencia de la versión anterior

Entró en la migración a Quarto del 15 de julio de 2026 sin procedencia documentada.
