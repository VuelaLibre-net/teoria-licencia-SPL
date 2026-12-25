---
schema: 1
figura: 06-cap08-paracaidas.svg
tipo: diagrama-conceptual
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "texto de cap08-uso-y-aterrizaje-con-paracaidas-de-emergencia.qmd, «La caída de aterrizaje»"
    licencia: "texto propio"
restricciones:
  - "Cinco apoyos por orden: antepiés, cara externa de la pantorrilla, cara externa del muslo, glúteo y dorsal ancho"
  - piernas juntas, rodillas flexionadas
  - el piloto con arnés y paracaídas
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/06_procedimientos.py
---

# 06-cap08-paracaidas

**Qué enseña.** La lámina muestra los cinco apoyos de la caída de aterrizaje (PLF) del capítulo 8.

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Mismo dibujo y mismos cinco
puntos. Se quita el título, que repetía el pie. Sigue en `borrador`: falta la revisión técnica
final.

## Procedencia actual

El dibujo es el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/06-cap08-paracaidas.svg` y lo produce
`tools/figuras/modelos_06.py`. Los textos, las trayectorias, las cotas y lo que tiene que ser exacto
los pone `paracaidas()`, en `tools/figuras/06_procedimientos.py`, con matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/06_procedimientos.py [--lang en] 06-cap08-paracaidas
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="80%"`. El script agranda la letra para compensarlo.

## Procedencia de la versión anterior

La figura anterior entró en la migración a Quarto del 15 de julio de 2026 sin procedencia documentada.

## Qué fallaba en la figura anterior

* Muestra a una persona saltando de un murete, sin arnés ni paracaídas.
* No rotula los cinco puntos de contacto que nombra el texto.

## Propuesta original de sustitución

Sustituirla por un diagrama de cuatro o cinco poses del PLF, con el piloto colgado del paracaídas al principio y los cinco puntos numerados.

## Prompt de la versión anterior a diciembre de 2026

```text
Genera una ilustración didáctica para un manual teórico de piloto de planeador SPL.

Tipo de figura: secuencia de poses de perfil.
Objetivo didáctico: al tocar el suelo, el piloto rueda hacia un lado y reparte el impacto en cinco puntos sucesivos: pie, pantorrilla, muslo, cadera y hombro.
Composición: cinco figuras de izquierda a derecha. 1: piloto colgado de las bandas del paracaídas, piernas juntas, rodillas flexionadas, pies paralelos. 2: los pies tocan el suelo. 3 y 4: el cuerpo gira de lado y contacta con pantorrilla, muslo y cadera. 5: el hombro contrario toca y el piloto termina tendido. Números 1 a 5 sobre cada punto de contacto.
Etiquetas visibles exactas: «piernas juntas, rodillas flexionadas», «1 pie», «2 pantorrilla», «3 muslo», «4 cadera», «5 hombro».
Datos técnicos verificados: los cinco puntos del PLF del capítulo.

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

Labels «legs together, knees bent», «1 feet», «2 calf», «3 thigh», «4 hip», «5 shoulder».


## Sustitución del 2026-12-15

Imagen importada en el taller; pendiente de revisión técnica.
