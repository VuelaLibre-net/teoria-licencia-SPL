---
schema: 1
figura: 08-cap07-conectores-mandos.svg
tipo: diagrama-tecnico
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
- referencia: texto de cap07-montaje-de-la-aeronave-conexion-de-superficies-de-control.qmd
  licencia: texto propio
restricciones:
- coherente con el texto y el pie del capítulo
- sin marcas comerciales ni rótulos corruptos
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/08_conocimiento_aeronave.py
---

# 08-cap07-conectores-mandos

**Qué enseña.** Cómo distinguir un conector L’Hotellier bien cerrado de uno que sólo lo parece.
Texto en `cap07-montaje-de-la-aeronave-conexion-de-superficies-de-control.qmd`.

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Era un montaje de fotos y pasa a
dibujo. **La señal de que la rótula ha entrado del todo es el pistón que asoma junto a ella**: se ve
en «Correcto» y falta en «Incorrecto». Por lo demás, la rótula se dibuja igual en los dos, porque
por fuera parece asentada. No hay que sacarla del alojamiento. Está en `borrador`: falta la revisión
técnica final.

## Procedencia actual

El dibujo es el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/08-cap07-conectores.svg` y lo produce
`tools/figuras/modelos_08.py`. Los textos, las flechas y lo que tiene que ser exacto los pone
`conectores()`, en `tools/figuras/08_conocimiento_aeronave.py`, con matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/08_conocimiento_aeronave.py [--lang en] 08-cap07-conectores-mandos
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Procedencia de la versión anterior

Entró en la migración a Quarto del 15 de julio de 2026 sin procedencia documentada.
