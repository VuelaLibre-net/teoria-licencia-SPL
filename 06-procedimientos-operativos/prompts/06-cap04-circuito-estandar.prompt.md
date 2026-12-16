---
schema: 1
figura: 06-cap04-circuito-estandar.jpg
tipo: diagrama-conceptual
estado: borrador
fecha: '2026-12-16'
herramienta:
  nombre: Importación local
  version: ''
fuentes:
  - referencia: "texto de cap04-circuitos-y-aterrizaje.qmd, «Estructura del circuito de tráfico»"
    licencia: "texto propio"
restricciones:
  - un planeador, no un avión
  - cuatro tramos: viento cruzado, viento en cola, base y final
  - alturas de cap04: 250-300 m al completar el viraje a viento cruzado; viento en cola a 200-300 m y a 200-400 m de la pista; unos 150 m al iniciar la base
  - 45° entre el ala y el punto de toma al girar de viento en cola a base
revision:
  persona: ''
  fecha: ''
master_editable: ""
---

# 06-cap04-circuito-estandar

**Qué enseña.** Los cuatro tramos del circuito estándar y la referencia de 45° para iniciar la base. Texto en `cap04-circuitos-y-aterrizaje.qmd`, «Estructura del circuito de tráfico».

**Estado.** Marcada con `.corregir` el 14 de diciembre de 2026 (auditoría dic. 2026, PED-01, hallazgo medio). Pendiente de rehacer en el lote de ilustraciones.

## Procedencia

La figura actual entró en la migración a Quarto del 15 de julio de 2026 sin procedencia documentada.

## Qué falla en la figura actual

* Dibuja un circuito de entrada de tres tramos (entrada al punto inicial, viento en cola, base y final) con un avión.
* Sitúa los 45° en la entrada al punto inicial; el texto los pone en el giro de viento en cola a base.
* El texto explica cuatro tramos que empiezan por el viento cruzado.

## Cómo rehacerla

Conservar las dos vistas, planta y perspectiva, y el estilo. Cambiar el avión por un planeador, sustituir el tramo de entrada por el viento cruzado tras el despegue y llevar el ángulo de 45° al punto donde se inicia la base, medido entre el ala y el punto de toma.

## Prompt

```text
Genera una ilustración didáctica para un manual teórico de piloto de planeador SPL, a partir de la imagen adjunta.

Tipo de figura: circuito de tráfico en dos vistas, planta arriba y perspectiva abajo.
Objetivo didáctico: los cuatro tramos del circuito de un planeador y el momento de girar a base, cuando el punto de toma queda unos 45° detrás del ala.
Composición: conserva las dos vistas y el aeródromo de la imagen. Un planeador (alas largas y estrechas, sin hélice) despega, vira a viento cruzado, sigue por el viento en cola paralelo a la pista, vira a base y entra en final hasta el punto de toma. En la esquina de viento en cola a base, una línea discontinua desde el ala hasta el punto de toma y un arco con «45°». Cada tramo con su etiqueta numerada.
Etiquetas visibles exactas: «1. Viento cruzado: 250-300 m», «2. Viento en cola: 200-300 m, a 200-400 m de la pista», «3. Base: unos 150 m», «4. Final», «Punto de toma», «45°».
Datos técnicos verificados: alturas y distancias de cap04, «Estructura del circuito de tráfico».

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

Labels «1. Crosswind: 250-300 m», «2. Downwind: 200-300 m, 200-400 m from the runway», «3. Base: about 150 m», «4. Final», «Touchdown point», «45°».


## Sustitución del 2026-12-16

Imagen importada en el taller; pendiente de revisión técnica.


## Sustitución del 2026-12-16

Imagen importada en el taller; pendiente de revisión técnica. Herramienta anterior: Importación local.
