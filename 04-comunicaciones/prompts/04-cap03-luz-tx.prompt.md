---
schema: 1
figura: 04-cap03-luz-tx.svg
tipo: diagrama-operativo
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "cap03:110-112"
    licencia: "documentación oficial / contenido propio del manual"
hallazgo: "TEC-05"
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/04_comunicaciones.py
---

# 04-cap03-luz-tx

**Qué enseña.** Comprobación visual del indicador `TX` apagado tras soltar el PTT para detectar un micrófono bloqueado (`cap03`).

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. La flecha va de la radio que
emite a la misma radio después de soltar el PTT: estaba al revés. La frecuencia es 123.500, porque
123.450 es la de aire-aire. El texto tutea, los relojes van sin cifras y el piloto de la radio
apagada ya no aparece encendido. El TX encendido es un recuadro naranja lleno y el apagado, uno de
trazo discontinuo, para que se distingan también en gris. Sigue en `borrador`: falta la revisión
técnica final.

## Procedencia actual

El dibujo es el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/04-cap03-luz-tx.svg` y
`tools/figuras/arte/04-cap03-radio.svg` y lo produce `tools/figuras/modelos_04.py`. Los textos, los
relojes, las pantallas y lo que tiene que ser exacto los pone `luz_tx()`, en
`tools/figuras/04_comunicaciones.py`, con matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/04_comunicaciones.py [--lang en] 04-cap03-luz-tx
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Qué fallaba antes de diciembre de 2026

* Diales corruptos en el anemómetro (`0, 50, 100, 150, 150, 250`) y altímetro (`2, 3, 4, 3, 3, 5`).
* Texto incrustado en tratamiento de *usted* (`Suelte… verifique`) frente al tuteo del libro.

## Prompt de la versión anterior

```text
Genera una ilustración didáctica para un manual teórico de piloto de planeador SPL.

Tipo de figura: detalle limpio de panel de planeador.
Composición: panel minimalista centrado en la radio VHF (`123.500` activa, `122.600` standby) mostrando la comparación «Pulsando PTT → indicador TX encendido» vs. «Al soltar PTT → comprueba que TX se apaga». Si aparecen instrumentos vecinos (anemómetro, altímetro), sus escalas deben ser exactas y legibles sin cifras repetidas. Todo en tuteo.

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

«PTT pressed → TX on», «Release PTT → check TX is off (no stuck mic)».
