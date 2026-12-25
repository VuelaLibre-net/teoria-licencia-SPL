---
schema: 1
figura: 02-cap02-escaneo-visual.svg
tipo: diagrama-conceptual
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "Sin identificar: hay que confirmar si está adaptada de material ajeno y con qué licencia"
    licencia: "por confirmar"
restricciones:
  - sin logotipos, marcas ni reproducción de documentos oficiales
  - texto visible en español, breve
  - sin personas reconocibles
revision:
  persona: ""
  fecha: ""
master_editable: tools/figuras/02_factores_humanos.py
---

# 02-cap02-escaneo-visual

**Qué enseña.** Los sectores de vigilancia exterior alrededor del planeador, con la banda del
horizonte como zona prioritaria, y que en viraje se vigila a lo largo del horizonte y no bajo el
ala. Texto en `cap02-fisiologia-aeronautica-basica-y-mantenimiento-de-salud.qmd`, «Técnicas de
escaneo visual».

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Conserva el método del reloj y el
ciclo «mirar fuera, actitud, instrumentos». Sigue en `borrador`: falta la revisión técnica final.

## Procedencia actual

El dibujo es el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/02-cap02-escaneo-visual.svg` y lo produce
`tools/figuras/modelos_02.py`. Los textos, cajas, escalas y agujas los pone `escaneo_visual()`, en
`tools/figuras/02_factores_humanos.py`, con matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/02_factores_humanos.py [--lang en] 02-cap02-escaneo-visual
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Procedencia de la versión anterior

Generada con ChatGPT (chatgpt.com) el 09-10-2026 con el prompt de esta ficha, sin retoques
posteriores. La figura anterior no tenía la procedencia documentada.

## Observaciones sobre la figura anterior

* El título dice «Mirar fuera – Actitud – Instrumentos», y el pie del libro también, pero la
  figura sólo muestra los sectores de vigilancia exterior; no aparecen ni la actitud ni los
  instrumentos.
* «45º» y «90º» usan el ordinal (º) en vez del signo de grado (°).
* Si resulta ser una adaptación sin licencia, se redibuja desde cero con el método del reloj del
  texto (12 en punto en el morro, barridos de atrás por la izquierda a atrás por la derecha, y por
  encima).

## Prompt de la versión anterior

```text
Genera una ilustración didáctica para un manual teórico de piloto de planeador SPL.

Tipo de figura: diagrama conceptual (vista en planta).
Objetivo didáctico: aprender el método del reloj para vigilar el cielo por sectores, y que la vigilancia exterior es parte de un ciclo con la actitud y los instrumentos.
Composición: planeador genérico visto desde arriba en el centro, con el morro hacia arriba, dentro de la esfera de un reloj con las horas 12, 3, 6 y 9 marcadas. Sectores en abanico alrededor, numerados en el orden del barrido: empieza atrás por la izquierda, pasa por las 9, las 12 y las 3, y termina atrás por la derecha; una flecha curva indica el sentido. Un símbolo pequeño de «también por encima». A la derecha, un ciclo pequeño de tres pasos unidos por flechas.
Etiquetas visibles exactas: «12 en punto: el morro», «9», «3», «6», «Inicio: atrás por la izquierda», «Fin: atrás por la derecha», «También por encima». Ciclo: «Mirar fuera», «Actitud», «Instrumentos». Título: «Escaneo visual: el método del reloj».
Datos técnicos verificados: si aparece algún ángulo, usa el signo de grado (°), nunca el ordinal (º).

Estilo: ilustración técnica vectorial plana sobre fondo blanco puro #FFFFFF. Líneas
limpias y uniformes; estructura, ejes y líneas guía en azul navy #003366; etiquetas
en gris oscuro #333333, con tipografía sans-serif legible. Sin sombras realistas,
degradados decorativos, texturas, efectos 3D, fondos fotográficos, marcas de agua,
logotipos ni texto ornamental. Las zonas seguras usan verde #2E7D32 y un estado de
atención usa ámbar #B26A00. Todo el texto va en gris #333333. No dependas solo del
color: añade etiquetas, tipos de línea o formas distintivas.

Restricciones: todo el texto debe estar en español y ser breve. No inventes cifras,
escalas, símbolos aeronáuticos, procedimientos, logotipos ni detalles técnicos. No
incluyas texto de placeholder, palabras como MOCKUP o ToDo, ni referencias a archivos.
Entrega una composición apaisada, con espacio suficiente para que las etiquetas se
lean a 9 pt al imprimirse.
```

## Edición inglesa de la versión anterior

`en/02-human-performance/imagenes/` lleva desde el 20 de octubre de 2026 la figura española con los
textos traducidos al inglés, editada con ChatGPT a partir de ella (issue #60); la traducción sigue
`en/terminologia.yml`. Se quita la marca *(FIX: …)* del pie inglés, si la tenía.
