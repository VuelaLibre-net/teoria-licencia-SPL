---
schema: 1
figura: 05-cap06-recuperacion-barrena.png
tipo: diagrama-operativo
estado: borrador
fecha: '2026-12-16'
herramienta:
  nombre: Importación local
  version: ''
fuentes:
  - referencia: "EASA, CS-22 Amendment 3, AMC 22.221(c) a (f), pág. 32"
    licencia: "texto normativo"
  - referencia: "BGA, Instructor Manual, 5.ª edición, cap. 10, pág. 10-3"
    licencia: "© British Gliding Association. Referencia técnica."
restricciones:
  - "Orden de AMC 22.221 para barrena desarrollada. La BGA detalla el pedal contrario a fondo."
  - la recogida del picado se dibuja con las alas niveladas
  - evitar una cifra fija de altura perdida por vuelta
  - indicar que prevalece el manual de vuelo del planeador
revision:
  persona: ''
  fecha: ''
master_editable: ""
---

# 05-cap06-recuperacion-barrena

**Qué enseña.** La secuencia estándar de salida de barrena. Texto en `cap06-perdida-de-sustentacion-y-autorrotacion.qmd`, «Recuperación de la barrena».

**Estado.** La imagen del 16 de diciembre sustituyó a la que se marcó para corregir en la auditoría (TEC-06). Pendiente de revisión técnica.

## Procedencia

La figura original entró en la migración a Quarto del 15 de julio de 2026 sin procedencia documentada.

## Problemas de la figura original

* La viñeta 5 dice «centramos la palanca»: falta **llevar la palanca adelante hasta que cese el
  giro** (AMC 22.221, paso 3).
* No aparece **neutralizar el pedal** al parar la rotación (paso 4), antes de recoger.
* La viñeta 6 recoge del picado tirando de la palanca con unos 45° de alabeo, justo lo que el
  capítulo 7 prohíbe.
* Daba una cifra fija de altura por vuelta sin especificar el planeador ni la configuración.
* Falta el paso previo de alerones al centro.

## Cómo rehacerla

Rehacerla entera como secuencia vectorial de cinco viñetas, sin fondos fotográficos. Cada viñeta,
con el planeador visto en tres cuartos y un pictograma de mandos (palanca y pedales) con la acción
resaltada.

## Prompt

```text
Genera una ilustración didáctica para un manual teórico de piloto de planeador SPL.

Tipo de figura: diagrama operativo en cinco viñetas numeradas, de izquierda a derecha y en dos filas (tres arriba, dos abajo), unidas por flechas.
Objetivo didáctico: el orden estándar de salida de una barrena a la derecha: alerones al centro, pedal contrario a fondo, palanca adelante hasta que cese la rotación, pedal al centro y recogida suave del picado con las alas niveladas.
Composición: en cada viñeta, el planeador visto en tres cuartos desde arriba y, debajo, un pictograma sencillo de la palanca (vista lateral y frontal) y de los dos pedales, con el mando que se mueve resaltado en rojo. Viñeta 1: planeador girando en barrena a la derecha (flecha curva de rotación), palanca centrada lateralmente. Viñeta 2: pedal izquierdo a fondo resaltado. Viñeta 3: palanca adelante resaltada; la flecha de rotación se acorta hasta detenerse. Viñeta 4: pedales centrados resaltados; planeador en picado sin girar y con las alas niveladas. Viñeta 5: planeador saliendo del picado con las alas niveladas, palanca atrás suave. Debajo de toda la secuencia, una banda de aviso.
Etiquetas visibles exactas: «1. Alerones al centro», «2. Pedal izquierdo a fondo», «3. Palanca progresivamente adelante hasta que cese la autorrotación», «4. Pedales al centro, alas niveladas», «5. Recogida suave del picado». Banda inferior «Sigue siempre el manual de vuelo de tu planeador».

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

«1. Ailerons neutral», «2. Full left rudder», «3. Stick progressively forward until autorotation stops», «4. Rudder central, wings level», «5. Ease out of the dive». Banda «Always follow your sailplane's flight manual».


## Sustitución del 2026-12-16

Imagen importada en el taller; pendiente de revisión técnica.
