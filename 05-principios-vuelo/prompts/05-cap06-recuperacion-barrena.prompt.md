---
schema: 1
figura: 05-cap06-recuperacion-barrena.svg
tipo: diagrama-operativo
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "EASA, CS-22 Amendment 3, AMC 22.221(c) a (f), pág. 32"
    licencia: "texto normativo"
  - referencia: "BGA, Instructor Manual, 5.ª edición, cap. 10, pág. 10-3"
    licencia: "© British Gliding Association. Referencia técnica."
restricciones:
  - "Orden del capítulo: primero el pedal contrario a fondo, con los alerones centrados desde el principio y durante toda la salida (#124, punto 05-2, precisado el 22 de diciembre de 2026)."
  - la recogida del picado se dibuja con las alas niveladas
  - evitar una cifra fija de altura perdida por vuelta
  - indicar que prevalece el manual de vuelo del planeador
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/05_principios_vuelo.py
---

# 05-cap06-recuperacion-barrena

**Qué enseña.** La secuencia estándar de salida de barrena. Texto en `cap06-perdida-de-sustentacion-y-autorrotacion.qmd`, «Recuperación de la barrena».

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Mismo orden, en cuatro viñetas:
alerones centrados y pedal izquierdo a fondo; palanca adelante hasta que cese la rotación; pedal al
centro y alas niveladas; recogida suave. Se quita el título, que repetía el pie, y los relojes van
sin cifras. Sigue en `borrador`: falta la revisión técnica final.

## Procedencia actual

El dibujo es el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/05-cap06-recuperacion-barrena.svg` y lo
produce `tools/figuras/modelos_05.py`. Los textos, las fuerzas, las cotas y lo que tiene que ser
exacto los pone `recuperacion_barrena()`, en `tools/figuras/05_principios_vuelo.py`, con matplotlib
3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/05_principios_vuelo.py [--lang en] 05-cap06-recuperacion-barrena
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Problemas de la imagen del 16 de diciembre (antes de la fusión)

* La viñeta 1 es «Alerones al centro». En el texto, la primera acción es el pedal contrario a fondo, con los alerones ya centrados.
* Basta con cuatro viñetas: pedal contrario a fondo con los alerones centrados; palanca progresivamente adelante con los alerones centrados; pedales al centro y alas niveladas; recogida suave del picado.

## Procedencia de la versión anterior

La figura original entró en la migración a Quarto del 15 de julio de 2026 sin procedencia documentada.

## Problemas de la figura original

* La viñeta 5 dice «centramos la palanca»: falta **llevar la palanca adelante hasta que cese el
  giro** (AMC 22.221, paso 3).
* No aparece **neutralizar el pedal** al parar la rotación (paso 4), antes de recoger.
* La viñeta 6 recoge del picado tirando de la palanca con unos 45° de alabeo, justo lo que el
  capítulo 7 prohíbe.
* Daba una cifra fija de altura por vuelta sin especificar el planeador ni la configuración.
* Falta el paso previo de alerones al centro.

## Cómo se pidió rehacerla

Rehacerla entera como secuencia vectorial de cinco viñetas, sin fondos fotográficos. Cada viñeta,
con el planeador visto en tres cuartos y un pictograma de mandos (palanca y pedales) con la acción
resaltada.

## Prompt de la versión anterior

```text
Genera una ilustración didáctica para un manual teórico de piloto de planeador SPL.

Tipo de figura: diagrama operativo en cuatro viñetas numeradas, de izquierda a derecha y en dos filas (dos arriba, dos abajo), unidas por flechas.
Objetivo didáctico: el orden estándar de salida de una barrena a la derecha: pedal contrario a fondo con los alerones centrados, palanca adelante sin moverla a los lados hasta que cese la rotación, pedales al centro con las alas niveladas y recogida suave del picado.
Composición: en cada viñeta, el planeador visto en tres cuartos desde arriba y, debajo, un pictograma sencillo de la palanca (vista lateral y frontal) y de los dos pedales, con el mando que se mueve resaltado en rojo. Viñeta 1: planeador girando en barrena a la derecha (flecha curva de rotación), pedal izquierdo a fondo resaltado y palanca centrada lateralmente. Viñeta 2: palanca adelante resaltada, sin desplazamiento lateral; la flecha de rotación se acorta hasta detenerse. Viñeta 3: pedales centrados resaltados; planeador en picado sin girar y con las alas niveladas. Viñeta 4: planeador saliendo del picado con las alas niveladas, palanca atrás suave. Debajo de toda la secuencia, una banda de aviso.
Etiquetas visibles exactas: «1. Alerones centrados y pedal izquierdo a fondo», «2. Palanca progresivamente adelante, alerones centrados, hasta que cese la autorrotación», «3. Pedales al centro, alas niveladas», «4. Recogida suave del picado». Banda inferior «Sigue siempre el manual de vuelo de tu planeador».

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

Rótulos de la imagen: título «Recovery from a spin to the right»; «Ailerons neutral and full left rudder»; «Stick forward until rotation stops»; «When rotation stops, rudder central and wings level»; «Ease out of the dive with the wings level». Banda «Always follow your sailplane's flight manual».


## Sustitución del 2026-12-16

Imagen importada en el taller; pendiente de revisión técnica.

## Fusión de viñetas del 2026-12-22

Hecha sobre el PNG del 16 de diciembre, sin máster editable. La viñeta 1 conserva su paisaje y lleva dos pictogramas: palanca centrada, arriba, y pedal izquierdo a fondo, abajo. Se retiró el paisaje de la antigua viñeta 2 y se renumeraron las demás. El rótulo nuevo va en Lato Bold.

La edición inglesa tiene su propia copia, con los rótulos en inglés: mismo dibujo, texto recompuesto en Lato Bold.
