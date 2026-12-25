---
schema: 1
figura: 05-cap03-efecto-veleta.svg
tipo: diagrama-conceptual
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "FAA, Pilot's Handbook of Aeronautical Knowledge, FAA-H-8083-25C, 2023 (recursos/fuentes/faa/faa-h-8083-25c-phak-2023.pdf), cap. 5, «Directional Stability (Yawing)», figura 5-32"
    licencia: "dominio público (obra del Gobierno de EE. UU.)"
restricciones:
  - planeador en vuelo libre, visto en planta, sin pista ni remolcador
  - el giro se hace alrededor del CG
  - sin abreviaturas («der.», «izq.»)
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/05_principios_vuelo.py
---

# 05-cap03-efecto-veleta

**Qué enseña.** La estabilidad direccional: ante una guiñada, el viento relativo empuja de lado la deriva, que está lejos por detrás del CG, y el momento devuelve el morro al viento relativo. Texto en `cap03-estabilidad.qmd`, «Estabilidad direccional».

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Mismo dibujo y mismos rótulos.
Sigue en `borrador`: falta la revisión técnica final.

## Procedencia actual

El dibujo es el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/05-cap03-efecto-veleta.svg` y lo produce
`tools/figuras/modelos_05.py`. Los textos, las fuerzas, las cotas y lo que tiene que ser exacto los
pone `efecto_veleta()`, en `tools/figuras/05_principios_vuelo.py`, con matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/05_principios_vuelo.py [--lang en] 05-cap03-efecto-veleta
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Procedencia de la versión anterior

La figura actual entró en la migración a Quarto del 15 de julio de 2026 sin procedencia documentada. Su estilo de viñetas con texto debajo recuerda a los apuntes de instrucción del club; no consta su origen.

## Qué fallaba antes de diciembre de 2026

* Dibuja un despegue en remolque con viento cruzado: la deriva actúa en tierra pivotando sobre la
  rueda. Es materia del Libro 6, no la estabilidad direccional en vuelo que explica el capítulo.
* En el tercer panel, el texto dice que el velero se desplaza a la izquierda por el viento, pero el
  dibujo lo pone a la derecha del eje de pista.
* Abreviaturas («der.», «izq.»), doble espacio y puntos suspensivos al final.

## Cómo se pidió rehacerla

Sustituirla por un esquema nuevo, en planta y en vuelo libre, de un solo panel o de dos
(guiñada inicial y recuperación). Si se quiere conservar la figura actual para el Libro 6, hay que
corregir antes el tercer panel y las abreviaturas.

## Prompt de la versión anterior

```text
Genera una ilustración didáctica para un manual teórico de piloto de planeador SPL.

Tipo de figura: diagrama conceptual en dos paneles lado a lado, planeador visto en planta (desde arriba), en vuelo libre, sin suelo, pista ni remolcador.
Objetivo didáctico: si el planeador guiña, el viento relativo le llega oblicuo y empuja de lado la deriva, que está lejos por detrás del centro de gravedad; esa fuerza por ese brazo crea un momento que gira el planeador alrededor del CG y devuelve el morro hacia el viento relativo, como una veleta.
Composición: panel izquierdo, el planeador con el morro guiñado unos 15° a la derecha respecto a unas flechas paralelas de viento relativo que llegan desde arriba de la imagen; un punto marcado en el fuselaje como CG; una flecha de fuerza lateral sobre la deriva; una cota con el brazo de palanca entre el CG y la deriva; una flecha curva alrededor del CG que indica el giro del morro de vuelta. Panel derecho, el planeador ya alineado con el viento relativo.
Etiquetas visibles exactas: «Viento relativo», «CG», «Fuerza lateral sobre la deriva», «Brazo de palanca», «Momento que corrige la guiñada», panel derecho «Morro alineado con el viento relativo».
Datos técnicos verificados: la superficie lateral situada por detrás del CG, sobre todo la deriva, es la que da la estabilidad direccional (FAA-H-8083-25C, cap. 5, «Directional Stability (Yawing)»).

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

«Relative wind», «CG», «Side force on the fin», «Moment arm», «Restoring yaw moment», panel derecho «Nose aligned with the relative wind».


## Sustitución del 2026-12-16

Imagen importada en el taller; pendiente de revisión técnica.
