---
schema: 1
figura: 05-cap04-coordinacion-viraje.svg
tipo: diagrama-conceptual
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "texto de cap04-control.qmd, «El hilo de lana: tu indicador de coordinación»"
    licencia: "texto propio"
restricciones:
  - la corrección es siempre con el pedal, nunca con la palanca
  - giro a la izquierda, como en 05-cap04-hilo-lana-estados.svg
  - en cada panel, la bola y el hilo de lana se desvían hacia lados opuestos
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/05_principios_vuelo.py
---

# 05-cap04-coordinacion-viraje

**Qué enseña.** Los tres estados de un viraje (derrapando, coordinado y resbalando) vistos desde arriba, con el hilo de lana, la bola y la posición de los mandos. Texto en `cap04-control.qmd`, «El hilo de lana: tu indicador de coordinación».

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Mismo dibujo. Los títulos pasan a
minúscula normal. Sigue en `borrador`: falta la revisión técnica final.

## Procedencia actual

El dibujo es el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/05-cap04-coordinacion-viraje.svg` y lo
produce `tools/figuras/modelos_05.py`. Los textos, las fuerzas, las cotas y lo que tiene que ser
exacto los pone `coordinacion_viraje()`, en `tools/figuras/05_principios_vuelo.py`, con matplotlib
3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/05_principios_vuelo.py [--lang en] 05-cap04-coordinacion-viraje
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Procedencia de la versión anterior

Entró en la migración a Quarto del 15 de julio de 2026, sin procedencia documentada, como `06-procedimientos-operativos/imagenes/06-cap04-resbale-lateral.png`. La auditoría de diciembre de 2026 (libro 06, TEC-10) señaló que no ilustraba el resbale intencionado en la aproximación que explica ese capítulo, sino la coordinación en viraje. Por eso se trasladó aquí, donde el libro enseña la coordinación.

## Qué fallaba antes de diciembre de 2026

* Los recuadros mandan corregir también con la palanca («Desplazamos la palanca hacia el hueco de la bola, hacia donde indica la lana»). El texto dice que la corrección es siempre con el pedal, nunca con la palanca.
* «Pisamos el hueco que deja la lanita» es una regla confusa.
* El sentido del giro no está claro, y hay que comprobar que la bola y el hilo se desvían hacia lados opuestos.

## Cómo se pidió rehacerla

Conservar los tres planeadores en planta, la bola y los mandos. Dejar un único recuadro de corrección por caso, con el pedal. Dibujar el giro a la izquierda: en el derrape, hilo hacia el interior del giro y bola hacia el exterior; en el resbale, al revés.

## Prompt de la versión anterior

```text
Genera una ilustración didáctica para un manual teórico de piloto de planeador SPL, a partir de la imagen adjunta.

Tipo de figura: tres paneles en fila de un planeador en viraje a la izquierda visto desde arriba.
Objetivo didáctico: el hilo de lana y la bola indican si el viraje va coordinado, derrapando o resbalando, y la corrección se hace con el pedal.
Composición: conserva los tres planeadores en planta, las líneas de corriente, la bola del inclinómetro y los mandos de la imagen adjunta, con el giro a la izquierda. Panel izquierdo, derrape: hilo de lana hacia el interior del giro, bola hacia el exterior y pedal derecho señalado. Panel central, coordinado: hilo recto y bola centrada. Panel derecho, resbale: hilo hacia el exterior del giro, bola hacia el interior y pedal izquierdo señalado. La palanca no se desplaza en ningún panel.
Etiquetas visibles exactas: «Viraje derrapando», «Viraje coordinado», «Viraje resbalando», «Corrección: pisa el pedal del lado de la bola», «Hilo de lana», «Bola».
Datos técnicos verificados: cap04-control.qmd, «El hilo de lana: tu indicador de coordinación».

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

Labels «Skidding turn», «Coordinated turn», «Slipping turn», «Correction: step on the ball», «Yaw string», «Ball».


## Sustitución del 2026-12-16

Imagen importada en el taller; pendiente de revisión técnica.
