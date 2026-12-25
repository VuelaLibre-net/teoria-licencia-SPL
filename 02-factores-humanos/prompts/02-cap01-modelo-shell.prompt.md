---
schema: 1
figura: 02-cap01-modelo-shell.svg
tipo: diagrama-conceptual
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "OACI, Doc 9683, *Human Factors Training Manual*, cap. 2 (modelo SHELL)"
    licencia: "cita y referencia; no se reproduce el diagrama de la OACI"
restricciones:
  - sin logotipos, marcas ni reproducción de documentos oficiales
  - texto visible en español, breve
  - sin personas reconocibles
revision:
  persona: ""
  fecha: ""
master_editable: tools/figuras/02_factores_humanos.py
---

# 02-cap01-modelo-shell

**Qué enseña.** Las cinco piezas del modelo SHELL encajadas como un rompecabezas, con el
piloto (Liveware) en el centro. La cita `@fig-02-cap01-modelo-shell` está en
`cap01-factores-humanos-conceptos-basicos.qmd`.

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Las cuatro uniones con el piloto
llevan el rótulo «Interfaz: zona de atención», que en la lámina salía con las palabras al revés.
Sigue en `borrador`: falta la revisión técnica final.

## Procedencia actual

El dibujo es el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/02-cap01-modelo-shell.svg` y lo produce
`tools/figuras/modelos_02.py`. Los textos, cajas, escalas y agujas los pone `modelo_shell()`, en
`tools/figuras/02_factores_humanos.py`, con matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/02_factores_humanos.py [--lang en] 02-cap01-modelo-shell
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Procedencia de la versión anterior

Generada con ChatGPT (chatgpt.com) el 09-10-2026 con el prompt de esta ficha, sin retoques
posteriores. La figura anterior no tenía la procedencia documentada.

## Observaciones sobre la figura anterior

* Las piezas S, H y E sólo llevan el término inglés; las dos L, en cambio, llevan glosa española
  («Liveware - Piloto»). El glosario del libro da la glosa de las cinco: Software (procedimientos),
  Hardware (la aeronave), Environment (el entorno). Conviene unificar.
* El relieve 3D y las sombras se apartan de la identidad gráfica (`GUIA_ILUSTRACIONES.md`): se
  normaliza cuando se rehaga, no sólo por eso.

## Prompt de la versión anterior

```text
Genera una ilustración didáctica para un manual teórico de piloto de planeador SPL.

Tipo de figura: diagrama conceptual (piezas de rompecabezas, planas).
Objetivo didáctico: que el piloto está en el centro y los problemas aparecen en las juntas entre él y cada uno de los otros cuatro elementos.
Composición: cinco piezas de rompecabezas planas encajadas en cruz: en el centro la L del piloto; arriba S, a la izquierda H, a la derecha E y abajo la otra L. Bordes algo irregulares para sugerir que las juntas pueden no encajar del todo. Cada pieza con su letra grande, el término inglés y la glosa española. Sin relieve 3D ni sombras.
Etiquetas visibles exactas: «S Software: procedimientos, listas, normas», «H Hardware: el planeador y sus instrumentos», «E Environment: el entorno», «L Liveware: otras personas», en el centro «L Liveware: el piloto». Título: «El modelo SHELL».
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
`en/terminologia.yml`. Se quita la marca *(FIX: …)* del pie inglés, si la tenía.
