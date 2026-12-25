---
schema: 1
figura: 02-cap03-memoria-tipos.svg
tipo: diagrama-conceptual
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "Elaboración propia a partir del texto del capítulo"
    licencia: "misma que la obra"
restricciones:
  - sin logotipos, marcas ni reproducción de documentos oficiales
  - texto visible en español, breve
  - sin personas reconocibles
revision:
  persona: ""
  fecha: ""
master_editable: tools/figuras/02_factores_humanos.py
---

# 02-cap03-memoria-tipos

**Qué enseña.** El recorrido de la información por las memorias sensorial, a corto plazo y a
largo plazo, y la división de esta en declarativa y procedimental. Texto en
`cap03-psicologia-aeronautica-basica.qmd`.

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Mismo recorrido y mismos datos
que el texto del capítulo. Sigue en `borrador`: falta la revisión técnica final.

## Procedencia actual

El dibujo es el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/02-cap03-memoria-tipos.svg` y lo produce
`tools/figuras/modelos_02.py`. Los textos, cajas, escalas y agujas los pone `tipos_memoria()`, en
`tools/figuras/02_factores_humanos.py`, con matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/02_factores_humanos.py [--lang en] 02-cap03-memoria-tipos
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Procedencia de la versión anterior

Generada con ChatGPT (chatgpt.com) el 09-10-2026 con el prompt de esta ficha, sin retoques
posteriores. La figura anterior no tenía la procedencia documentada.

## Observaciones sobre la figura anterior

* La memoria sensorial dice «Muy breve (milisegundos)»; el texto, «menos de un segundo la visual y
  unos segundos la auditiva».
* «Amarrarse los zapatos»: en el español de España, «atarse».
* El rótulo «Información» aparece dos veces a la entrada.

## Prompt de la versión anterior

```text
Genera una ilustración didáctica para un manual teórico de piloto de planeador SPL.

Tipo de figura: diagrama de flujo.
Objetivo didáctico: el recorrido de la información por las memorias sensorial, a corto plazo y a largo plazo, y la división de esta última.
Composición: de izquierda a derecha: una única entrada con iconos de ojo y oído, tres cajas unidas por flechas y, a la derecha, la caja de largo plazo dividida en dos. Cada caja con un icono simple y una línea de ejemplo.
Etiquetas visibles exactas: entrada «Información de los sentidos»; «Memoria sensorial: menos de 1 s la visual, unos segundos la auditiva»; flecha «Atención»; «Memoria a corto plazo: unos 30 s, unos 7 elementos»; flecha «Repaso»; «Memoria a largo plazo»; ramas «Declarativa: las velocidades del manual, experiencias pasadas» y «No declarativa (procedimental): el tacto de la palanca, atarse los zapatos». Título: «Tipos de memoria».
Datos técnicos verificados: duraciones y capacidad según el capítulo 3 del libro.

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
