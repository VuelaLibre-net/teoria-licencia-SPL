---
schema: 1
figura: 08-cap06-8-6-4-2-anemometro.svg
tipo: diagrama-tecnico
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "texto de cap06-instrumentos.qmd, «Los arcos de colores del anemómetro»"
    licencia: "texto propio"
restricciones:
  - coherente con el texto y el pie del capítulo
  - sin marcas comerciales ni rótulos corruptos
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/08_conocimiento_aeronave.py
---

# 08-cap06-8-6-4-2-anemometro

**Qué enseña.** Las marcas de color del anemómetro que explica el texto: arcos blanco, verde y amarillo, línea roja, triángulo amarillo y, en motorizados, línea azul. Texto en `cap06-instrumentos.qmd`, «Los arcos de colores del anemómetro».

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Mismas marcas y misma lectura que
el instrumento de la foto. La escala es lineal, 1,455° por km/h, medida en él. Se quita «60 fps»,
que son los fotogramas por segundo de la pantalla y no enseñan nada. Está en `borrador`: falta la
revisión técnica final.

## Procedencia actual

Dibujada entera con matplotlib 3.10.9 por `anemometro()`, en
`tools/figuras/08_conocimiento_aeronave.py`, con el aspecto de una lámina que hizo Ramón con el
generador de imágenes de Google en diciembre de 2026.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/08_conocimiento_aeronave.py [--lang en] 08-cap06-8-6-4-2-anemometro
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="70%"`. El script agranda la letra para compensarlo.

## Procedencia de la versión anterior

La figura actual entró en la migración a Quarto del 15 de julio de 2026 sin procedencia documentada.

## Revisión del 16 de diciembre de 2026

* El rótulo «60 fps» es de la propia pantalla, que muestra los fotogramas por segundo que está dibujando: no es un resto de la captura y se deja.
* Se conserva el indicador digital: el texto explica los arcos de color y dice que en los indicadores digitales se dibujan igual en la pantalla.

## Edición inglesa de la versión anterior

Si la esfera sólo lleva cifras, sirve la misma imagen.
