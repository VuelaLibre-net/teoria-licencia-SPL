---
schema: 1
figura: 02-cap03-decide.svg
tipo: diagrama-conceptual
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "FAA, *Pilot's Handbook of Aeronautical Knowledge*, FAA-H-8083-25C (2023), cap. 2, «The DECIDE Model»"
    licencia: "dominio público (EE. UU.)"
restricciones:
  - sin logotipos, marcas ni reproducción de documentos oficiales
  - texto visible en español, breve
  - sin personas reconocibles
revision:
  persona: ""
  fecha: ""
master_editable: tools/figuras/02_factores_humanos.py
---

# 02-cap03-decide

**Qué enseña.** El modelo DECIDE de toma de decisiones como ciclo de seis pasos. Texto en
`cap03-psicologia-aeronautica-basica.qmd` (seis viñetas) y en el glosario.

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Mismos seis pasos, en ciclo.
Sigue en `borrador`: falta la revisión técnica final.

## Procedencia actual

El dibujo es el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/02-cap03-decide.svg` y lo produce
`tools/figuras/modelos_02.py`. Los textos, cajas, escalas y agujas los pone `modelo_decide()`, en
`tools/figuras/02_factores_humanos.py`, con matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/02_factores_humanos.py [--lang en] 02-cap03-decide
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Procedencia de la versión anterior

Generada con ChatGPT (chatgpt.com) el 09-10-2026 con el prompt de esta ficha, sin retoques
posteriores. La figura anterior no tenía la procedencia documentada.

## Qué fallaba en la figura anterior

* Los pasos no siguen el modelo: pone «Estudiar», «Considerar», «Implementar» y «Determinar
  resultados». El orden es Detectar, Estimar, Elegir, Identificar, Hacer y Evaluar.
* Lleva la palabra «TURBULENCE», en inglés.

## Prompt de la versión anterior

Las iniciales españolas no forman «DECIDE», así que cada paso lleva la letra y la palabra inglesa
del modelo y debajo la española, como las viñetas del capítulo.

```text
Genera una ilustración didáctica para un manual teórico de piloto de planeador SPL.

Tipo de figura: diagrama de flujo circular.
Objetivo didáctico: los seis pasos del modelo DECIDE en su orden, como un ciclo que se repite.
Composición: seis círculos dispuestos en anillo, unidos por flechas en el sentido de las agujas del reloj, empezando arriba a la izquierda. En el centro, un planeador en vuelo. Cada círculo: letra grande, palabra inglesa, palabra española y una frase corta.
Etiquetas visibles exactas: «D Detect — Detectar: algo ha cambiado», «E Estimate — Estimar: ¿hace falta reaccionar?», «C Choose — Elegir: el resultado que se busca», «I Identify — Identificar: las acciones que lo consiguen», «D Do — Hacer: ejecutar la acción», «E Evaluate — Evaluar: comprobar el resultado». Título: «El modelo DECIDE».
Datos técnicos verificados: orden del modelo según la FAA (PHAK, cap. 2).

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
