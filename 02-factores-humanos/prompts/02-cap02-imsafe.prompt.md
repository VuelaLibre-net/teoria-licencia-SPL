---
schema: 1
figura: 02-cap02-imsafe.svg
tipo: infografia
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "AMC1 SAO.GEN.130(f) & SAO.GEN.135(b), ED Decision 2019/001/R (8 h sin alcohol)"
    licencia: "texto oficial de la UE; cita"
  - referencia: "FAA, *Pilot's Handbook of Aeronautical Knowledge*, FAA-H-8083-25C (2023), cap. 2 (IMSAFE)"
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

# 02-cap02-imsafe

**Qué enseña.** La lista personal IMSAFE antes de cada vuelo. Texto en
`cap02-fisiologia-aeronautica-basica-y-mantenimiento-de-salud.qmd`: el libro usa la E de
*Eating* (alimentación) y avisa de que la FAA usa *Emotion*.

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Mismas seis preguntas. El aviso
final pasa a «no vueles», de tú, como el resto del libro. Sigue en `borrador`: falta la revisión
técnica final.

## Procedencia actual

El dibujo es el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/02-cap02-imsafe.svg` y lo produce
`tools/figuras/modelos_02.py`. Los textos, cajas, escalas y agujas los pone `imsafe()`, en
`tools/figuras/02_factores_humanos.py`, con matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/02_factores_humanos.py [--lang en] 02-cap02-imsafe
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Procedencia de la versión anterior

Generada con ChatGPT (chatgpt.com) el 09-10-2026 y regenerada el 20-10-2026 con el prompt de esta
ficha, sin retoques posteriores. La figura anterior no tenía la procedencia documentada.

## Qué fallaba en la figura anterior

* El alcohol rotula «24 h mín. antes del vuelo». El AMC de EASA, el texto, Anki y el banco dicen
  8 h; las 12-24 h de la FAA son una recomendación de otra jurisdicción.
* El recuadro «Si alguna respuesta es "NO", no vuele» se invierte en dos preguntas formuladas en
  positivo: la S («¿Tengo preocupaciones…?») y la A («¿He consumido alcohol?»). Con ellas, responder
  «no» es justo lo que permite volar.

## Prompt de la versión anterior

Las seis preguntas van con la misma polaridad: «sí» es favorable, y la regla final funciona en
todas.

```text
Genera una ilustración didáctica para un manual teórico de piloto de planeador SPL.

Tipo de figura: infografía (lista de comprobación).
Objetivo didáctico: repasar las seis comprobaciones personales antes de cada vuelo y cancelar si alguna sale desfavorable.
Composición: columna izquierda con las seis letras I-M-S-A-F-E en grande, cada una con su palabra, su pregunta y un icono simple; a la derecha, un piloto genérico (sin rasgos reconocibles) junto a un planeador, repasando la lista; abajo a la derecha, recuadro con la regla.
Etiquetas visibles exactas: «I Enfermedad: ¿Estoy libre de enfermedad y de síntomas?», «M Medicación: ¿Estoy libre de efectos de medicamentos?», «S Estrés: ¿Estoy libre de preocupaciones que me distraigan?», «A Alcohol: ¿Llevo al menos 8 h sin beber?», «F Fatiga: ¿Estoy descansado y alerta?», «E Alimentación: ¿He comido y bebido lo suficiente?». Recuadro: «Si alguna respuesta es NO, no vuele». Título: «Lista IMSAFE».
Datos técnicos verificados: 8 h entre la última copa y el vuelo (AMC1 SAO.GEN.130(f)).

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
