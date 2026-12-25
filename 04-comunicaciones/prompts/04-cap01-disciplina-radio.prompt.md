---
schema: 1
figura: 04-cap01-disciplina-radio.svg
tipo: diagrama-operativo
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "cap01:59,105, cap03:133-135"
    licencia: "documentación oficial / contenido propio del manual"
hallazgo: "TEC-05"
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/04_comunicaciones.py
---

# 04-cap01-disciplina-radio

**Qué enseña.** Uso correcto del PTT (pulsar, contar uno, hablar, soltar y verificar que se apaga TX) y posición lateral del micrófono a ~1 cm de la comisura (`cap01` y `cap03`).

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Los relojes van sin cifras y la
radio sólo lleva los mandos VOL y SQL: en la lámina salían cifras repetidas y rótulos sin sentido.
El indicador TX es naranja, como en la figura de la luz TX, y su explicación va fuera de la radio
para llegar a 9 pt. Sigue en `borrador`: falta la revisión técnica final.

## Procedencia actual

El dibujo es el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/04-cap01-disciplina-radio.svg` y lo produce
`tools/figuras/modelos_04.py`. Los textos, los relojes, las pantallas y lo que tiene que ser exacto
los pone `disciplina_radio()`, en `tools/figuras/04_comunicaciones.py`, con matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/04_comunicaciones.py [--lang en] 04-cap01-disciplina-radio
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Qué fallaba antes de diciembre de 2026

* Rótulos IA corruptos en la radio (`OPR/IMP SOL`, `PUSH SOL`, `SOL` en lugar de `SQL`).
* Micrófono dibujado de frente a la boca en lugar de ligeramente ladeado en la comisura (`cap03:134`).

## Prompt de la versión anterior

```text
Genera una ilustración didáctica para un manual teórico de piloto de planeador SPL.

Tipo de figura: secuencia didáctica de 3 viñetas planas.
Composición: (1) mano pulsando botón PTT en la palanca de mando («Pulsa PTT y cuenta uno»); (2) perfil de piloto con micrófono de perilla colocado a ~1 cm junto a la comisura lateral de los labios sin tocarlos («Habla a volumen normal, micrófono ladeado»); (3) radio de panel limpia (`123.500`, `STBY`, `SQL`, indicador `TX` apagado) («Suelta el PTT y comprueba que TX se apaga»).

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

«1. Press PTT and count one», «2. Normal volume, mic to the side (~1 cm)», «3. Release PTT and check TX goes out».
