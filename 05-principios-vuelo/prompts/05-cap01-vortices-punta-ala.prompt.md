---
schema: 1
figura: 05-cap01-vortices-punta-ala.svg
tipo: diagrama-conceptual
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "FAA, Glider Flying Handbook, FAA-H-8083-13B, 2024 (recursos/fuentes/faa/faa-h-8083-13b-glider-flying-handbook-2024.pdf), cap. 3, figura 3-6 «Induced drag from the production of lift», p. 3-4"
    licencia: "dominio público (obra del Gobierno de EE. UU.)"
restricciones:
  - el flujo descendente tras el ala se rotula como tal, no como «presión atmosférica»
  - el triángulo de fuerzas aparece una sola vez, en el panel 4
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/05_principios_vuelo.py
---

# 05-cap01-vortices-punta-ala

**Qué enseña.** La sustentación del ala de envergadura finita genera torbellinos de punta y flujo descendente; el viento relativo medio se inclina y la sustentación también, y su componente hacia atrás es la resistencia inducida. Texto en `cap01-aerodinamica-flujo-de-aire.qmd`, «Tipos de resistencia y curva de resistencias».

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. En el panel 1, el aire de alta
presión va hacia las puntas y el de baja, hacia el fuselaje: en el intradós iba al revés. En el
panel 4, la sustentación total es perpendicular al viento relativo medio. Los dos los dibuja el
código, según la figura 3-6 del *Glider Flying Handbook* de la FAA (FAA-H-8083-13B). Sigue en
`borrador`: falta la revisión técnica final.

## Procedencia actual

El dibujo es el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/05-cap01-vortices-punta-ala.svg` y lo
produce `tools/figuras/modelos_05.py`. Los textos, las fuerzas, las cotas y lo que tiene que ser
exacto los pone `vortices_punta_ala()`, en `tools/figuras/05_principios_vuelo.py`, con matplotlib
3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/05_principios_vuelo.py [--lang en] 05-cap01-vortices-punta-ala
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Procedencia de la versión anterior

La figura actual entró en la migración a Quarto del 15 de julio de 2026 sin procedencia documentada. Es una versión redibujada en español, probablemente con IA, de la figura 3-6 del GFH (dominio público).

## Qué fallaba antes de diciembre de 2026

* En el panel 3, el flujo descendente que sale de detrás del ala está rotulado «Presión
  atmosférica». En el original de la FAA, «Atmospheric pressure» rotula el aire de alrededor del
  panel 1, no la estela.
* El panel 1 lleva otra «Presión atmosférica» en vertical en el margen izquierdo, suelta.
* El panel 2 repite el triángulo de fuerzas del panel 4, sin rotular el viento relativo, y adelanta
  una idea que el panel 4 explica mejor.

## Cómo se pidió rehacerla

Conservar los cuatro paneles y su texto. Panel 1, sin el rótulo vertical del margen. Panel 2,
sólo la vista en planta con los torbellinos, sin el perfil ni el triángulo de fuerzas. Panel 3,
rotular la estela «Flujo descendente (*downwash*)». Panel 4, sin cambios.

## Prompt de la versión anterior

```text
Genera una ilustración didáctica para un manual teórico de piloto de planeador SPL, a partir de la imagen adjunta.

Tipo de figura: diagrama conceptual en cuatro paneles numerados, en cuadrícula de dos por dos.
Objetivo didáctico: el aire de alta presión del intradós rodea la punta del ala hacia el extradós y forma los torbellinos de punta; detrás del ala aparece un flujo descendente; el viento relativo medio se inclina hacia abajo, la sustentación se inclina hacia atrás y su componente trasera es la resistencia inducida.
Composición: conserva los cuatro paneles, sus títulos numerados y sus dibujos, con estos cambios. Panel 1: elimina el rótulo vertical del margen izquierdo. Panel 2: deja sólo el planeador visto en planta con los torbellinos naranjas en las puntas y la estela; elimina el perfil y el triángulo de fuerzas de la parte inferior. Panel 3: el rótulo de la zona azul que sale hacia abajo y atrás del ala pasa a ser «Flujo descendente (downwash)». Panel 4: sin cambios.
Etiquetas visibles exactas: panel 1 «El aire de alta presión rodea la punta del ala hacia la zona de baja presión», «Baja presión», «Alta presión»; panel 2 «Se forman torbellinos en las puntas del ala»; panel 3 «Detrás del ala, el aire baja», «Flujo descendente (downwash)»; panel 4, sin cambios.
Datos técnicos verificados: «The average relative wind is inclined downward and rearward, and lift is inclined aft. The rearward component of lift is induced drag» (FAA-H-8083-13B, figura 3-6).

Estilo: ilustración técnica vectorial plana sobre fondo blanco puro #FFFFFF. Líneas
limpias y uniformes; estructura, ejes y líneas guía en azul navy #003366; etiquetas
en gris oscuro #333333, con tipografía sans-serif legible. Sin sombras realistas,
degradados decorativos, texturas, efectos 3D, fondos fotográficos, marcas de agua,
logotipos ni texto ornamental.

Restricciones: todo el texto debe estar en español y ser breve. No inventes cifras,
escalas, símbolos aeronáuticos, procedimientos, matrículas, logotipos ni detalles
técnicos. No incluyas texto de placeholder, palabras como MOCKUP o ToDo, ni
referencias a archivos. Deja espacio suficiente para que las etiquetas se lean a
9 pt al imprimirse.
```

## Edición inglesa de la versión anterior

Panel 1 «High-pressure air flows around the wingtip towards the low-pressure side», «Low pressure», «High pressure»; panel 2 «Wingtip vortices form»; panel 3 «Behind the wing, the air moves down», «Downwash»; panel 4 «Vertical lift», «Total lift», «Induced drag», «Flight path relative wind», «Average relative wind».


## Sustitución del 2026-12-15

Imagen importada en el taller; pendiente de revisión técnica.


## Sustitución del 2026-12-16

Imagen importada en el taller; pendiente de revisión técnica. Herramienta anterior: Importación local.
