---
schema: 1
figura: 02-cap03-vision-tunel.svg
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

# 02-cap03-vision-tunel

**Qué enseña.** Que bajo estrés extremo la atención se concentra en un solo detalle —aquí, el
variómetro— y se pierde todo lo demás. Texto en `cap03-psicologia-aeronautica-basica.qmd`: el
cerebro «pone toda la atención que le queda en un solo detalle del vuelo».

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. El variómetro tiene la escala
regular y la aguja en −4 m/s. Las demás esferas van sin cifras. Sigue en `borrador`: falta la
revisión técnica final.

## Procedencia actual

El dibujo es el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/02-cap03-vision-tunel.svg` y lo produce
`tools/figuras/modelos_02.py`. Los textos, cajas, escalas y agujas los pone `vision_tunel()`, en
`tools/figuras/02_factores_humanos.py`, con matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/02_factores_humanos.py [--lang en] 02-cap03-vision-tunel
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Procedencia de la versión anterior

Generada con ChatGPT (chatgpt.com) el 09-10-2026 con el prompt de esta ficha, sin retoques
posteriores. La figura anterior no tenía la procedencia documentada.

## Qué fallaba en la figura anterior

* El rótulo dice «El estrés extremo reduce drásticamente el campo visual periférico». El texto
  describe una fijación de la atención, y el examen da por incorrecto el distractor de la visión
  periférica.
* La escala del variómetro es incoherente: el «−4» aparece dos veces.

## Prompt de la versión anterior

```text
Genera una ilustración didáctica para un manual teórico de piloto de planeador SPL.

Tipo de figura: diagrama conceptual.
Objetivo didáctico: que el pánico concentra la atención en un solo instrumento y deja fuera el resto de la cabina y el exterior.
Composición: vista de cabina desde el asiento: el variómetro nítido en el centro; el resto del panel, la palanca y el exterior, desvaídos hacia los bordes en anillos concéntricos grises.
Etiquetas visibles exactas: título «Visión de túnel: el estrés extremo estrecha la atención». En la esfera, sólo «m/s» y los números de la escala.
Datos técnicos verificados: escala del variómetro de −5 a +5 m/s, con el 0 a las 9 en punto, los positivos hacia arriba y los negativos hacia abajo; cada número aparece una sola vez. Aguja en −4.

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
