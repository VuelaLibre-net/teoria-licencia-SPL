---
schema: 1
figura: 03-cap03-ciclo-vida-termica.svg
tipo: diagrama-conceptual
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
- referencia: el propio capítulo, sin fuente gráfica documentada
  licencia: obra propia
restricciones:
- el tiempo avanza de izquierda a derecha y el viento inclina la térmica
- bajo la nube que se deshace el aire desciende
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/03_meteorologia.py
---

# 03-cap03-ciclo-vida-termica

**Qué enseña.** La vida de una térmica con cúmulo: nace una burbuja, crece, forma la nube, se corta
su alimentación y la nube se deshace con aire descendente debajo. Texto en
`cap03-termodinamica.qmd`, «Convección: el transporte vertical de calor».

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Misma secuencia; «Viento» es el
único rótulo. Sigue en `borrador`: falta la revisión técnica final.

## Procedencia actual

El dibujo es el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/03-cap03-ciclo-vida-termica.svg` y lo
produce `tools/figuras/modelos_03.py`. Los textos, las escalas y lo que tiene que ser exacto los
pone `ciclo_vida_termica()`, en `tools/figuras/03_meteorologia.py`, con matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/03_meteorologia.py [--lang en] 03-cap03-ciclo-vida-termica
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Versión anterior

Imagen de mapa de bits sin procedencia documentada. Esta figura no tenía ficha hasta ahora.
