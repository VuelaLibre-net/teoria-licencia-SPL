---
schema: 1
figura: 02-cap04-cianosis.svg
tipo: diagrama-conceptual
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "FAA, *Pilot's Handbook of Aeronautical Knowledge*, FAA-H-8083-25C (2023), cap. 17 (síntomas de hipoxia)"
    licencia: "dominio público (EE. UU.)"
restricciones:
  - sin logotipos, marcas ni reproducción de documentos oficiales
  - texto visible en español, breve
  - sin personas reconocibles
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/02_factores_humanos.py
---

# 02-cap04-cianosis

**Qué enseña.** La cianosis: coloración azulada de labios y uñas por falta de oxígeno, en la
cara y la mano de un piloto. La cita `@fig-02-cap04-cianosis` está en
`cap04-uso-de-oxigeno.qmd`.

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Sólo los labios y las uñas son
azules, como en la versión del 15 de diciembre, que resolvió PED-04. El texto de la figura dice «en
labios y uñas», no «en extremidades». La redacción del pie sigue pendiente del médico aeronáutico.
Sigue en `borrador`: falta la revisión técnica final.

## Procedencia actual

El dibujo es el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/02-cap04-cianosis.svg` y lo produce
`tools/figuras/modelos_02.py`. Los textos, cajas, escalas y agujas los pone `cianosis()`, en
`tools/figuras/02_factores_humanos.py`, con matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/02_factores_humanos.py [--lang en] 02-cap04-cianosis
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Qué fallaba en la versión de octubre de 2026 (auditoría de diciembre de 2026, PED-04)

* No es un dibujo plano: tiene sombreado semifotográfico, justo lo que la ficha quería evitar.
* La escena es imposible en vuelo: el piloto vuela sobre las nubes **con la cúpula abierta**, con
  las dos manos levantadas fuera de los mandos y el estabilizador en T justo detrás del
  reposacabezas. Distrae a cualquier lector que vuele y resta credibilidad al libro.
* El pie del capítulo dice «en extremidades», mientras que el texto y los rótulos de la figura
  dicen «labios» y «uñas».

## Procedencia de la versión anterior

Generada con ChatGPT (chatgpt.com) el 09-10-2026 y regenerada el 20-10-2026 con el prompt de esta
ficha, sin retoques posteriores. La figura anterior no tenía la procedencia documentada.

## Observaciones sobre la figura anterior

* Si es una imagen generada, no debe poder confundirse con la fotografía de un caso real
  (`GUIA_ILUSTRACIONES.md`, principios). Valorar un dibujo o una nota en el pie.
* El pie dice «coloración azulada en extremidades»; la figura muestra también los labios, que es
  donde la cianosis central se ve primero. Confirmar la redacción con el médico aeronáutico.

## Prompt de la versión anterior

```text
Genera una ilustración didáctica para un manual teórico de piloto de planeador SPL.

Tipo de figura: ilustración médica didáctica, claramente dibujada (estilo plano, no fotográfico, que no pueda confundirse con la foto de un caso real).
Objetivo didáctico: reconocer la cianosis, la coloración azulada de labios y uñas por falta de oxígeno.
Composición: busto de un piloto genérico (sin rasgos reconocibles), sonriente, con los labios azulados, sobre fondo blanco liso; al lado, una mano ampliada con los lechos de las uñas azulados. Líneas guía finas hacia cada zona. Sin cabina, sin planeador, sin cielo ni nubes: sólo el busto y la mano.
Etiquetas visibles exactas: «Labios azulados», «Uñas azuladas». Título: «Cianosis».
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


## Sustitución del 2026-12-15

Imagen importada en el taller; pendiente de revisión técnica. Herramienta anterior: ChatGPT (chatgpt.com).
