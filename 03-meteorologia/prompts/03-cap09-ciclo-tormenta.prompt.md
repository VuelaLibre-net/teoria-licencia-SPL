---
schema: 1
figura: 03-cap09-ciclo-tormenta.svg
tipo: diagrama-conceptual
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "NOAA / National Weather Service, JetStream, «Life Cycle of a Thunderstorm» (https://www.noaa.gov/jetstream/thunderstorms/life-cycle-of-thunderstorm): toweringcu.png, mature.png y dissipate.png"
    licencia: "dominio público (obra del Gobierno de EE. UU.)"
  - referencia: "FAA, Aviation Weather, AC 00-6B, 2016 (recursos/fuentes/faa/faa-ac-00-6b-aviation-weather-2016.pdf), §19.3"
    licencia: "dominio público (obra del Gobierno de EE. UU.)"
restricciones:
  - tres fases, no cuatro
  - en la fase de cúmulo, sólo ascendencias y sin precipitación en el suelo
  - la madurez empieza cuando la precipitación llega al suelo
revision:
  persona: ""
  fecha: ""
master_editable: tools/figuras/03_meteorologia.py
---

# 03-cap09-ciclo-tormenta

**Qué enseña.** Las tres fases de la vida de una célula de tormenta. Texto en `cap09-peligros-para-el-vuelo.qmd`, «El ciclo de vida de la célula tormentosa».

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Las tres células pasan de
fotografía retocada a dibujo. La escala, la isoterma de 0 °C y los textos de cada fase no cambian.
Sigue en `borrador`: falta la revisión técnica final.

## Procedencia actual

El dibujo es el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/03-cap09-ciclo-tormenta.svg` y lo produce
`tools/figuras/modelos_03.py`. Los textos, las escalas y lo que tiene que ser exacto los pone
`ciclo_tormenta()`, en `tools/figuras/03_meteorologia.py`, con matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/03_meteorologia.py [--lang en] 03-cap09-ciclo-tormenta
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Procedencia de la versión anterior

No sale del prompt de abajo, sino de las tres viñetas de la página «Life Cycle of a Thunderstorm» de NOAA JetStream (425×550 px cada una), obra del Gobierno de EE. UU. en dominio público. Se borran sus rótulos ingleses (pies, kilómetros y temperaturas) y se prolongan las líneas de altura; se montan en fila y se rotulan con Libertinus Sans: escala en ft a la izquierda y en km a la derecha, la isoterma de 0 °C, las tres fases con las etiquetas de esta ficha, la flecha de tiempo y la leyenda. Las flechas rojas y azules, la isoterma y el frente de racha son los del original. Mide 1.591 px y va a `width="100%"` (253 ppp a 16 cm). La versión inglesa (11-12-2026) conserva exactamente el montaje y sustituye los rótulos españoles y el formato numérico (comas de millar en pies y punto decimal en kilómetros) en Libertinus Sans mediante Pillow (10.2.0). El script y las viñetas originales están fuera del repositorio, en la mesa de revisión de figuras del libro 03 (`adaptaciones/ciclo.py`).

## Qué fallaba antes de diciembre de 2026

* Rotula cuatro fases («cúmulo», «desarrollo», «madurez», «disipación») frente a las tres del texto y del pie.
* En la «fase de desarrollo» dibuja una corriente descendente hasta el suelo con «posibles precipitaciones moderadas»: en esa fase todavía no hay precipitación en el suelo.

## Cómo se rehízo la versión anterior

Con un generador; la escala de tiempo de la figura anterior (unos 30 minutos) es correcta y se conserva. Al final no hizo falta: la figura aceptada es la adaptación de NOAA JetStream descrita en «Procedencia», con las etiquetas de este prompt.

## Prompt de la versión anterior

```text
Genera una ilustración didáctica para un manual teórico de piloto de planeador SPL.

Tipo de figura: secuencia de tres viñetas, de izquierda a derecha, sobre una línea de tiempo.
Objetivo didáctico: cómo evolucionan las corrientes y la precipitación en una célula de tormenta, y cuál es la fase más peligrosa.
Composición: tres nubes sobre el mismo suelo. 1) Un cúmulo que crece, sólo con flechas rojas de ascendencia en su interior; nada de lluvia bajo la base. 2) Un cumulonimbo maduro con yunque, flechas rojas de ascendencia y azules de descendencia lado a lado, lluvia intensa y granizo hasta el suelo y, en la superficie, el aire frío que se expande hacia los lados: el frente de racha. 3) Una nube que se deshace, con un yunque residual, sólo flechas azules de descendencia débiles y lluvia ligera. Debajo, una flecha de tiempo de unos 30 minutos.
Etiquetas visibles exactas: «1. Fase de cúmulo (desarrollo)», «Sólo ascendencias; sin precipitación en el suelo», «2. Fase de madurez», «Ascendencias y descendencias; lluvia, granizo, frente de racha», «3. Fase de disipación», «Dominan las descendencias; lluvia débil», «Ascendencia», «Descendencia», «Unos 30 minutos».
Datos técnicos verificados: tres fases; la célula pasa a madurez cuando la precipitación llega a la superficie (FAA AC 00-6B, §19.3).

Estilo: ilustración técnica vectorial plana sobre fondo blanco puro #FFFFFF. Líneas
limpias y uniformes; estructura, ejes y líneas guía en azul navy #003366; etiquetas
en gris oscuro #333333, con tipografía sans-serif legible. Sin sombras realistas,
degradados decorativos, texturas, efectos 3D, fondos fotográficos, marcas de agua,
logotipos ni texto ornamental.

Restricciones: todo el texto debe estar en español y ser breve. Los miles se separan
con punto (10.000 m) y los decimales con coma (−56,5 °C). No inventes cifras,
escalas, símbolos aeronáuticos, procedimientos, logotipos ni detalles técnicos. No
incluyas texto de placeholder, palabras como MOCKUP o ToDo, ni referencias a archivos.
Deja espacio suficiente para que las etiquetas se lean a 9 pt al imprimirse.
```

## Edición inglesa de la versión anterior

«1. Cumulus (developing) stage», «Updraughts only; no precipitation at the ground», «2. Mature stage», «Updraughts and downdraughts; rain, hail, gust front», «3. Dissipating stage», «Downdraughts dominate; light rain», «Updraught», «Downdraught», «About 30 minutes».
