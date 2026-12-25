---
schema: 1
figura: 04-cap02-cambio-frecuencia.svg
tipo: diagrama-operativo
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "cap02:246-251"
    licencia: "documentación oficial / contenido propio del manual"
hallazgo: "TEC-05"
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/04_comunicaciones.py
---

# 04-cap02-cambio-frecuencia

**Qué enseña.** Transición ordenada entre dependencias (pedir permiso bajo ATC, avisar en FIS y colacionar la nueva frecuencia antes de cambiar el dial).

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. El controlador da una frecuencia
concreta, 123,500, sin el corchete de plantilla, y se escribe «autoinformación». Sigue en
`borrador`: falta la revisión técnica final.

## Procedencia actual

El dibujo es el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/04-cap02-cambio-frecuencia.svg` y lo
produce `tools/figuras/modelos_04.py`. Los textos, los relojes, las pantallas y lo que tiene que ser
exacto los pone `cambio_frecuencia()`, en `tools/figuras/04_comunicaciones.py`, con matplotlib
3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/04_comunicaciones.py [--lang en] 04-cap02-cambio-frecuencia
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Qué fallaba antes de diciembre de 2026

* Contiene texto de plantilla sin rellenar `[123.500 / la que corresponda en la zona]`.
* Guion impropio en `auto-información` (debe ser `autoinformación`).

## Prompt de la versión anterior

```text
Genera una ilustración didáctica para un manual teórico de piloto de planeador SPL.

Editar o rehacer el esquema de transición entre dependencias sustituyendo los corchetes de plantilla por una frecuencia concreta (`123,500`) y corrigiendo `auto-información` → `autoinformación`, manteniendo el indicativo `EC-DPE`.

Estilo: ilustración técnica vectorial plana sobre fondo blanco puro #FFFFFF. Líneas
limpias y uniformes; estructura, ejes y líneas guía en azul navy #003366; etiquetas
en gris oscuro #333333, con tipografía sans-serif legible. Sin sombras realistas,
degradados decorativos, texturas, efectos 3D, fondos fotográficos, marcas de agua,
logotipos ni texto ornamental.

Restricciones: todo el texto debe estar en español y ser breve. Los miles se separan
con punto y los decimales con coma. No inventes cifras, escalas, símbolos aeronáuticos,
procedimientos, logotipos ni detalles técnicos. No incluyas texto de placeholder,
palabras como MOCKUP o ToDo, ni referencias a archivos. Deja espacio suficiente para
que las etiquetas se lean a 9 pt al imprimirse.
```

## Edición inglesa de la versión anterior

Localise labels to English: «Request frequency change (ATC)», «Report leaving frequency (FIS)», «Read back 123.500 before switching», «Blind broadcast on 123.500».
