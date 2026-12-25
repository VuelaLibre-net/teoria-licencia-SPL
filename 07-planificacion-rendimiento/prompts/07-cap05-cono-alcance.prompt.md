---
schema: 1
figura: 07-cap05-cono-alcance.svg
tipo: ilustración
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "texto de cap05-monitoreo-del-vuelo-y-replanificacion-en-vuelo.qmd, «El cono de alcance: tu burbuja de seguridad»"
    licencia: "texto propio"
restricciones:
  - el cono baja desde el planeador hasta el terreno
  - cifras del texto: fineza 1:30 desde 1.000 m, 30 km de radio
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/07_planificacion.py
---

# 07-cap05-cono-alcance

**Qué enseña.** El cono de alcance: desde 1.000 m con fineza 1:30, todo lo que está a menos de 30 km queda al alcance. Texto en `cap05-monitoreo-del-vuelo-y-replanificacion-en-vuelo.qmd`, «El cono de alcance: tu burbuja de seguridad».

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Un recuadro avisa de que la
altura está muy exagerada; sustituye a un texto que repetía el pie. Las cifras llevan punto de
millar y el rótulo dice «cono de alcance», como el capítulo. Las generatrices son tangentes a la
base. Está en `borrador`: falta la revisión técnica final.

## Procedencia actual

El dibujo es el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/07-cap05-cono-alcance.svg` y
`07-cap05-planeador.svg` y lo produce `tools/figuras/modelos_07.py`. Los textos, las cotas y lo que
tiene que ser exacto los pone `cono_alcance()`, en `tools/figuras/07_planificacion.py`, con
matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/07_planificacion.py [--lang en] 07-cap05-cono-alcance
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Procedencia de la versión anterior

La figura actual entró en la migración a Quarto del 15 de julio de 2026 sin procedencia documentada.

## Edición inglesa de la versión anterior

Labels «glide ratio 1:30», «1,000 m × 30 = 30 km».
