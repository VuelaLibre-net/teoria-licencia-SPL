---
schema: 1
figura: 06-cap07-lastre-asimetrico.svg
tipo: diagrama-conceptual
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "texto de cap07-procedimientos-de-emergencia.qmd, «Vaciado asimétrico del lastre de agua»"
    licencia: "texto propio"
restricciones:
  - el ala con agua, abajo
  - alerón del ala pesada abajo y del ala ligera arriba
  - palanca y pedal sostenidos hacia el ala ligera
  - se conserva la leyenda inferior: aproximación +15-20 km/h, virajes suaves hacia el ala ligera, alas niveladas en la toma
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/06_procedimientos.py
---

# 06-cap07-lastre-asimetrico

**Qué enseña.** Si un ala retiene el agua, cae; se nivela con palanca y pedal sostenidos hacia el ala ligera. Texto en `cap07-procedimientos-de-emergencia.qmd`, «Vaciado asimétrico del lastre de agua».

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Se rotula «Vista desde atrás»,
para que palanca y pedal se lean hacia el lado de la flecha. Se quita el título, que repetía el pie.
Sigue en `borrador`: falta la revisión técnica final.

## Procedencia actual

El dibujo es el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/06-cap07-lastre-asimetrico.svg` y lo
produce `tools/figuras/modelos_06.py`. Los textos, las trayectorias, las cotas y lo que tiene que
ser exacto los pone `lastre_asimetrico()`, en `tools/figuras/06_procedimientos.py`, con matplotlib
3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/06_procedimientos.py [--lang en] 06-cap07-lastre-asimetrico
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Procedencia de la versión anterior

La figura actual entró en la migración a Quarto del 15 de julio de 2026 sin procedencia documentada.

## Qué fallaba antes de diciembre de 2026

* El ala con agua retenida, la que cae según el rótulo, aparece levantada.
* El alerón señalado en el ala ligera está bajado, que es la deflexión contraria a la corrección.

## Cómo se pidió rehacerla

Conservar el planeador, el título y la leyenda inferior. Invertir la inclinación para que el ala cargada quede abajo y dibujar los dos alerones: el del ala cargada hacia abajo y el del ala ligera hacia arriba.

## Prompt de la versión anterior

```text
Genera una ilustración didáctica para un manual teórico de piloto de planeador SPL, a partir de la imagen adjunta.

Tipo de figura: vista desde atrás de un planeador alabeado, sobre el horizonte.
Objetivo didáctico: el ala que retiene agua pesa más y cae; para nivelar se lleva la palanca hacia el ala ligera, de modo que el alerón del ala pesada baja y el del ala ligera sube, con pedal hacia el mismo lado.
Composición: conserva el planeador y el estilo de la imagen adjunta, visto desde atrás. El ala izquierda, con el agua, claramente más baja que la derecha. Su alerón deflectado hacia abajo y el del ala derecha hacia arriba, ambos destacados en rojo. Una flecha roja hacia abajo bajo el ala izquierda. Línea de horizonte discontinua.
Etiquetas visibles exactas: «VACIADO ASIMÉTRICO DEL LASTRE DE AGUA», «Ala con agua retenida: más pesada, cae», «alerón abajo», «alerón arriba», «Palanca y pedal sostenidos hacia el ala ligera», «Vista desde atrás», «Aproximación +15-20 km/h · virajes suaves hacia el ala ligera · alas niveladas en la toma».
Datos técnicos verificados: procedimiento de cap07, «Vaciado asimétrico del lastre de agua».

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

Labels «ASYMMETRIC WATER BALLAST DUMPING», «Wing still holding water: heavier, drops», «aileron down», «aileron up», «Stick and rudder held towards the light wing», «View from behind», «Approach +15-20 km/h · gentle turns towards the light wing · wings level at touchdown».


## Sustitución del 2026-12-15

Imagen importada en el taller; pendiente de revisión técnica.
