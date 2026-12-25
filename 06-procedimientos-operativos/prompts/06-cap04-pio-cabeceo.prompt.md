---
schema: 1
figura: 06-cap04-pio-cabeceo.svg
tipo: diagrama-conceptual
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "texto de cap04-circuitos-y-aterrizaje.qmd, «Oscilaciones inducidas por el piloto (*PIO*) en cabeceo»"
    licencia: "texto propio"
restricciones:
  - PIO en la recogida y la toma
  - trayectoria que oscila con amplitud creciente
  - la corrección: congelar la palanca
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/06_procedimientos.py
---

# 06-cap04-pio-cabeceo

**Qué enseña.** Cómo las correcciones de profundidad desfasadas amplifican la oscilación en la recogida y la toma, y cómo se corta. Texto en `cap04-circuitos-y-aterrizaje.qmd`, «Oscilaciones inducidas por el piloto (*PIO*) en cabeceo».

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Se quitan el título y el texto
inferior, que repetían el pie. Sigue en `borrador`: falta la revisión técnica final.

## Procedencia actual

El dibujo es el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/06-cap04-pio-cabeceo.svg` y lo produce
`tools/figuras/modelos_06.py`. Los textos, las trayectorias, las cotas y lo que tiene que ser exacto
los pone `pio_cabeceo()`, en `tools/figuras/06_procedimientos.py`, con matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/06_procedimientos.py [--lang en] 06-cap04-pio-cabeceo
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Procedencia de la versión anterior

La figura actual entró en la migración a Quarto del 15 de julio de 2026 sin procedencia documentada.

## Qué fallaba antes de diciembre de 2026

* Ilustra el PIO en un despegue prematuro; el capítulo lo trata sobre todo en la recogida y la toma.
* El título de la lámina, en mayúsculas, queda oculto o recortado en el PDF y su texto repite el párrafo.

## Cómo se pidió rehacerla

Perfil de una recogida con la trayectoria del planeador ondulando sobre la pista con amplitud creciente, y una segunda trayectoria que se estabiliza al congelar la palanca. Sin bloque de texto.

## Prompt de la versión anterior

```text
Genera una ilustración didáctica para un manual teórico de piloto de planeador SPL.

Tipo de figura: diagrama de perfil, vista lateral, de la recogida y la toma de un planeador.
Objetivo didáctico: una corrección de profundidad que llega tarde se suma a la oscilación siguiente y la amplifica; si el piloto congela la palanca, la oscilación se amortigua.
Composición: la pista como línea horizontal abajo. Arriba, una trayectoria que baja hacia la pista y empieza a ondular con amplitud creciente, con cuatro siluetas de planeador alternando morro arriba y morro abajo y pequeñas flechas de palanca desfasadas. Abajo, la misma situación con la palanca quieta: la onda se amortigua y el planeador toca suave.
Etiquetas visibles exactas: «Correcciones desfasadas: la oscilación crece», «Palanca congelada: la oscilación se amortigua», «pista».
Datos técnicos verificados: descripción del PIO y de su corrección en cap04.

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

Labels «Out-of-phase corrections: the oscillation grows», «Stick frozen: the oscillation dies out», «runway».


## Sustitución del 2026-12-15

Imagen importada en el taller; pendiente de revisión técnica.
