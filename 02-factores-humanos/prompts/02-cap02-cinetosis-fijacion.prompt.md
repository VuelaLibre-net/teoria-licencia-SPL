---
schema: 1
figura: 02-cap02-cinetosis-fijacion.svg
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

# 02-cap02-cinetosis-fijacion

**Qué enseña.** Que fijar la vista en el horizonte exterior previene la cinetosis. Texto en
`cap02-fisiologia-aeronautica-basica-y-mantenimiento-de-salud.qmd`.

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Las esferas del panel van sin
cifras y el horizonte artificial se ha redibujado. Sigue en `borrador`: falta la revisión técnica
final.

## Procedencia actual

El dibujo es el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/02-cap02-cinetosis-fijacion.svg` y lo
produce `tools/figuras/modelos_02.py`. Los textos, cajas, escalas y agujas los pone `cinetosis()`,
en `tools/figuras/02_factores_humanos.py`, con matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/02_factores_humanos.py [--lang en] 02-cap02-cinetosis-fijacion
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Procedencia de la versión anterior

Generada con ChatGPT (chatgpt.com) el 09-10-2026 y regenerada el 20-10-2026 con el prompt de esta
ficha, sin retoques posteriores. La figura anterior no tenía la procedencia documentada.

## Observaciones sobre la figura anterior

* Las esferas de los instrumentos llevan rótulos ilegibles o inventados. No enseñan nada; al
  rehacerla, mejor sin texto en el panel.

## Prompt de la versión anterior

```text
Genera una ilustración didáctica para un manual teórico de piloto de planeador SPL.

Tipo de figura: ilustración de escena (estilo plano, no fotográfico).
Objetivo didáctico: que levantar la vista y fijarla en el horizonte lejano previene el mareo, y que agachar la cabeza hacia una pantalla en un viraje lo provoca.
Composición: escena principal: piloto genérico (sin rasgos reconocibles) en la cabina de un planeador en viraje, con la barbilla levantada y una línea de mirada discontinua hasta un punto lejano del horizonte, marcado con un pequeño círculo verde. Viñeta pequeña aparte, tachada en ámbar: el mismo piloto con la cabeza agachada mirando una pantalla. Panel de instrumentos esquemático, sin texto, números ni rótulos en las esferas.
Etiquetas visibles exactas: «Mirada fija en un punto lejano del horizonte», en la viñeta tachada «Cabeza agachada sobre la pantalla». Título: «La mirada al horizonte previene la cinetosis».
Datos técnicos verificados: no aplica.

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
`en/terminologia.yml`. Quedaron en español «Correcto» y «Evitar»; el 20 de noviembre de 2026 se
regenera con ChatGPT pidiendo sólo ese cambio («Correct» y «Avoid») y se quitan la clase
`.corregir` y la marca *(FIX: …)* del pie inglés.
