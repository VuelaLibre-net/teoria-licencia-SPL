---
schema: 1
figura: 04-cap04-atis-escucha.svg
tipo: diagrama-operativo
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "cap04:9-21"
    licencia: "documentación oficial / contenido propio del manual"
hallazgo: "TEC-05"
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/04_comunicaciones.py
---

# 04-cap04-atis-escucha

**Qué enseña.** Secuencia de escucha del ATIS antes del contacto inicial con la Torre para incluir el código de información (`Información Bravo`) en la primera llamada (`cap04`).

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Las pantallas dicen «ATIS» y
«TWR»: el capítulo no da la frecuencia del ATIS de Jerez y 118.905 no tenía fuente. Se rehace el
borde del tablero de la segunda viñeta, que acababa en un corte recto, y se quitan los trazos de
voz. Sigue en `borrador`: falta la revisión técnica final.

## Procedencia actual

El dibujo es el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/04-cap04-atis-escucha.svg` y lo produce
`tools/figuras/modelos_04.py`. Los textos, los relojes, las pantallas y lo que tiene que ser exacto
los pone `atis_escucha()`, en `tools/figuras/04_comunicaciones.py`, con matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/04_comunicaciones.py [--lang en] 04-cap04-atis-escucha
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Qué fallaba antes de diciembre de 2026

* Panel inferior de avión multimotor con palancas de gases y dos radios duplicadas a `118.90 MHz` (2 decimales).
* Bocadillo de llamada duplicado dos veces e indicativo `EC-ABC` ajeno a `EC-DPE`.

## Prompt de la versión anterior

```text
Genera una ilustración didáctica para un manual teórico de piloto de planeador SPL.

Tipo de figura: secuencia didáctica de 2 pasos.
Composición: (1) cabina de planeador (sin palancas de motor) con una sola radio VHF sintonizada en ATIS (`118.905`), piloto tomando nota en pernera («Pista 02 · Viento 040°/10 kt · QNH 1018 · Información BRAVO»); (2) cambio a frecuencia de Torre y llamada única sin duplicar: «Jerez Torre, velero EC-DPE, a 10 millas al norte, con información Bravo, solicito…».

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

«1. Listen to ATIS (118.905) and note: RWY 02 · Wind 040°/10 kt · QNH 1018 · Info BRAVO», «2. Call Tower: Jerez Tower, glider EC-DPE, 10 miles north, with Information Bravo, request…».
