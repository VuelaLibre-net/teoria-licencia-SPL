---
schema: 1
figura: 05-cap04-coordinacion-viraje.png
tipo: diagrama-conceptual
estado: borrador
fecha: '2026-12-16'
herramienta:
  nombre: Importación local
  version: ''
fuentes:
  - referencia: "texto de cap04-control.qmd, «El hilo de lana: tu indicador de coordinación»"
    licencia: "texto propio"
restricciones:
  - la corrección es siempre con el pedal, nunca con la palanca
  - giro a la izquierda, como en 05-cap04-hilo-lana-estados.png
  - en cada panel, la bola y el hilo de lana se desvían hacia lados opuestos
revision:
  persona: ''
  fecha: ''
master_editable: ""
---

# 05-cap04-coordinacion-viraje

**Qué enseña.** Los tres estados de un viraje (derrapando, coordinado y resbalando) vistos desde arriba, con el hilo de lana, la bola y la posición de los mandos. Texto en `cap04-control.qmd`, «El hilo de lana: tu indicador de coordinación».

**Estado.** Llega del libro 06 el 16 de diciembre de 2026 y entra marcada con `.corregir`: hay que quitarle la corrección con la palanca.

## Procedencia

Entró en la migración a Quarto del 15 de julio de 2026, sin procedencia documentada, como `06-procedimientos-operativos/imagenes/06-cap04-resbale-lateral.png`. La auditoría de diciembre de 2026 (libro 06, TEC-10) señaló que no ilustraba el resbale intencionado en la aproximación que explica ese capítulo, sino la coordinación en viraje. Por eso se trasladó aquí, donde el libro enseña la coordinación.

## Qué falla en la figura actual

* Los recuadros mandan corregir también con la palanca («Desplazamos la palanca hacia el hueco de la bola, hacia donde indica la lana»). El texto dice que la corrección es siempre con el pedal, nunca con la palanca.
* «Pisamos el hueco que deja la lanita» es una regla confusa.
* El sentido del giro no está claro, y hay que comprobar que la bola y el hilo se desvían hacia lados opuestos.

## Cómo rehacerla

Conservar los tres planeadores en planta, la bola y los mandos. Dejar un único recuadro de corrección por caso, con el pedal. Dibujar el giro a la izquierda: en el derrape, hilo hacia el interior del giro y bola hacia el exterior; en el resbale, al revés.

## Prompt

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

## Edición inglesa

Labels «Skidding turn», «Coordinated turn», «Slipping turn», «Correction: step on the ball», «Yaw string», «Ball».


## Sustitución del 2026-12-16

Imagen importada en el taller; pendiente de revisión técnica.
