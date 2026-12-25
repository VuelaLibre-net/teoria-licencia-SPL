---
schema: 1
figura: 02-cap04-pulsioximetro.svg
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

# 02-cap04-pulsioximetro

**Qué enseña.** Un pulsioxímetro de dedo con la lectura de saturación (SpO₂) y de frecuencia
del pulso. Texto en `cap04-uso-de-oxigeno.qmd`, «Pulsioxímetro».

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Mismas lecturas: SpO₂ del 97 % y
72 latidos por minuto. Sin marca comercial. Sigue en `borrador`: falta la revisión técnica final.

## Procedencia actual

El dibujo es el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/02-cap04-pulsioximetro.svg` y lo produce
`tools/figuras/modelos_02.py`. Los textos, cajas, escalas y agujas los pone `pulsioximetro()`, en
`tools/figuras/02_factores_humanos.py`, con matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/02_factores_humanos.py [--lang en] 02-cap04-pulsioximetro
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Procedencia de la versión anterior

Generada con ChatGPT (chatgpt.com) el 09-10-2026 con el prompt de esta ficha. Una primera versión
añadía dos rótulos sin sentido («Zona segura / Pantalla» y «Atención / Pinza»); la definitiva, del
mismo día, no los lleva. La figura anterior no tenía la procedencia documentada.

## Qué fallaba en la figura anterior

* Muestra la marca comercial de un fabricante en la pantalla. La guía excluye logotipos y marcas.
* El rótulo «SpO2%» de la pantalla está mal compuesto: el 2 queda pegado al signo de porcentaje.

## Prompt de la versión anterior

```text
Genera una ilustración didáctica para un manual teórico de piloto de planeador SPL.

Tipo de figura: ilustración de un objeto (estilo plano, no fotográfico).
Objetivo didáctico: reconocer un pulsioxímetro de dedo y sus dos lecturas.
Composición: un pulsioxímetro de pinza genérico colocado en un dedo índice, visto de tres cuartos, con la pantalla legible. Ningún nombre, marca ni logotipo en la carcasa ni en la pantalla. Sin rótulos, flechas ni recuadros explicativos alrededor del aparato: el único texto es el de la pantalla.
Etiquetas visibles exactas: en la pantalla, «SpO₂ %» con «97» y «PR lpm» con «72».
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
