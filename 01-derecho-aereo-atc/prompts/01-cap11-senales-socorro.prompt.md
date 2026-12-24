---
schema: 1
figura: 01-cap11-senales-socorro.svg
tipo: diagrama-conceptual
estado: borrador
fecha: '2026-12-24'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "AIP España GEN 3.6; OACI Anexo 12 (código de señales visuales tierra-aire)"
    licencia: "documento operacional oficial"
restricciones:
  - incluir las 5 señales oficiales completas: V, X, N, Y y →
  - subtítulo coherente con el texto (señales construidas en tierra para ser vistas desde la aeronave de búsqueda, mínimo 2,5 m)
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/01_derecho_aereo.py
---

# 01-cap11-senales-socorro

**Qué enseña.** Las cinco señales visuales tierra-aire oficiales (V, X, N, Y y →) que un piloto en tierra forma con telas, piedras o surcos para comunicarse sin radio con una aeronave de búsqueda. Texto en `cap11-busqueda-y-salvamento.qmd`.

**Estado.** Redibujada el 24 de diciembre de 2026 en SVG, en ES y EN. Mismos datos y rótulos; sólo
cambia el estilo. Sigue en `borrador`: falta la revisión técnica final.

## Procedencia actual

Dibujada con matplotlib 3.10.9 por `senales_socorro()`, en `tools/figuras/01_derecho_aereo.py`, que
es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/01_derecho_aereo.py [--lang en] 01-cap11-senales-socorro
```

Sigue el «Estilo pictográfico (libro 01)» de `GUIA_ILUSTRACIONES.md`. El modelo visual es una
propuesta de Ramón hecha con Gemini en diciembre de 2026: sirvió de referencia de estilo y no se ha
copiado ningún trazo. SVG insertado con `width="100%"`.

## Prompt de la versión anterior

```text
Genera una ilustración didáctica para un manual teórico de piloto de planeador SPL.

Tipo de figura: lámina de referencia con 5 paneles ordenados.
Objetivo didáctico: enseñar las 5 señales visuales tierra-aire oficiales de búsqueda y salvamento (V, X, N, Y y flecha →) construidas en el suelo con alto contraste (mínimo 2,5 m).
Composición: título limpio arriba «Código de señales visuales tierra-aire (mínimo 2,5 m, alto contraste)» y subtítulo «Formadas en el suelo para la aeronave de búsqueda». Cinco tarjetas limpias alineadas (en una fila de 5 o en dos filas 3 + 2), cada una con el símbolo grande en azul navy #003366 bien contrastado y su significado debajo:
- «V» → «Necesito ayuda»
- «X» → «Necesito ayuda médica»
- «N» → «No / Negativo»
- «Y» → «Sí / Afirmativo»
- «→» → «Procedemos en esta dirección»
Al pie, una línea breve: «Confirmación desde el aire: de día, alabeo de alas; de noche, dos destellos de luces».

Estilo: ilustración técnica vectorial plana sobre fondo blanco puro #FFFFFF. Líneas limpias y uniformes en azul navy #003366; etiquetas en gris oscuro #333333 con tipografía sans-serif legible. Sin sombras realistas, degradados decorativos, efectos 3D ni logotipos.

Restricciones: todo el texto debe estar en español y ser breve. No escribas «Vistas desde el planeador». Composición apaisada legible a 9 pt en impresión.
```

## Edición inglesa

«Ground-to-air visual signals code (at least 2.5 m, high contrast)», «Laid out on the ground for the search aircraft», «V — Require assistance», «X — Require medical assistance», «N — No / Negative», «Y — Yes / Affirmative», «→ — Proceeding in this direction», «Confirmation from the air: by day, rocking wings; by night, flashing lights twice».


## Sustitución del 2026-12-15

Imagen importada en el taller; pendiente de revisión técnica.


## Sustitución del 2026-12-16

Imagen importada en el taller; pendiente de revisión técnica. Herramienta anterior: Importación local.
