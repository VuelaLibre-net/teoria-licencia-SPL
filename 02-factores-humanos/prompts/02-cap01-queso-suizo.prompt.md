---
schema: 1
figura: 02-cap01-queso-suizo.svg
tipo: diagrama-conceptual
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "Reason, J. (1990). *Human Error*. Cambridge University Press"
    licencia: "cita y referencia"
  - referencia: "OACI, Doc 9683, § 2.4 (fallos activos y latentes)"
    licencia: "cita y referencia"
restricciones:
  - sin logotipos, marcas ni reproducción de documentos oficiales
  - texto visible en español, breve
  - sin personas reconocibles
revision:
  persona: ""
  fecha: ""
master_editable: tools/figuras/02_factores_humanos.py
---

# 02-cap01-queso-suizo

**Qué enseña.** Las capas defensivas del sistema como lonchas de queso con agujeros: el
accidente ocurre cuando los agujeros de todas se alinean. El texto
(`cap01-factores-humanos-conceptos-basicos.qmd`, sección del error humano) nombra cuatro capas:
instrucción, procedimientos, listas de verificación y supervisión.

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. «Barrera que funciona» señala la
barrera verde, no la flecha, y «Peligro» abarca las dos flechas. Sigue en `borrador`: falta la
revisión técnica final.

## Procedencia actual

El dibujo es el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/02-cap01-queso-suizo.svg` y lo produce
`tools/figuras/modelos_02.py`. Los textos, cajas, escalas y agujas los pone `queso_suizo()`, en
`tools/figuras/02_factores_humanos.py`, con matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/02_factores_humanos.py [--lang en] 02-cap01-queso-suizo
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Procedencia de la versión anterior

Generada con ChatGPT (chatgpt.com) el 09-10-2026 con el prompt de esta ficha, sin retoques
posteriores. La figura anterior no tenía la procedencia documentada.

## Qué fallaba en la figura anterior

* Las capas dibujadas («Influencias organizacionales», «Supervisión insegura», «Precondiciones para
  actos inseguros», «Actos inseguros») son los cuatro niveles de HFACS (Shappell y Wiegmann, FAA,
  2000), no las capas que enumera el texto.
* Los ejemplos están en la capa equivocada: la planificación de ruta y el chequeo meteorológico son
  actos del piloto, no influencias organizacionales ni supervisión.
* «Aterrizaje fuera de aeródromo» aparece como acto inseguro, y es una maniobra normal del vuelo a
  vela.
* «Supervisión insegura» aparece dos veces.

## Prompt de la versión anterior

Los ejemplos de cada capa son una propuesta; el revisor técnico los confirma o los cambia.

```text
Genera una ilustración didáctica para un manual teórico de piloto de planeador SPL.

Tipo de figura: diagrama conceptual.
Objetivo didáctico: que el accidente necesita que fallen a la vez varias barreras, y que basta con que una funcione para detenerlo.
Composición: cuatro lonchas de queso en fila, de izquierda a derecha, cada una con su rótulo encima y un ejemplo breve debajo. Una flecha roja entra por la izquierda («Peligro»), atraviesa un agujero alineado en cada loncha y sale por la derecha («Accidente o incidente»). Una segunda flecha, más corta, choca contra la tercera loncha y se detiene («Barrera que funciona»). Sin planeador dibujado ni banderas.
Etiquetas visibles exactas: «Peligro», «Instrucción», «Procedimientos», «Listas de verificación», «Supervisión», «Accidente o incidente», «Barrera que funciona». Ejemplos bajo cada loncha: «Formación incompleta en tomas fuera de campo», «Montaje sin comprobación cruzada», «Lista de prevuelo omitida por prisa», «Briefing del día sin meteorología». Título: «Modelo del queso suizo (James Reason)».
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
