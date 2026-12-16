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
  - referencia: "EASA, Easy Access Rules for Sailplanes, nov. 2022, cap. 3, CS-22 (recursos/fuentes/easa/easa-easy-access-rules-sailplanes-2022-11.pdf), AMC 22.221(c), (d), (e) and (f) «Spinning»"
    licencia: "texto normativo"
  - referencia: "FAA, Glider Flying Handbook, FAA-H-8083-13B, 2024 (recursos/fuentes/faa/faa-h-8083-13b-glider-flying-handbook-2024.pdf), cap. 8, «Spin Recovery»"
    licencia: "dominio público (obra del Gobierno de EE. UU.)"
restricciones:
  - orden de AMC 22.221: alerones neutros, pedal contrario, palanca adelante hasta que cese el giro, pedal al centro y recogida
  - la recogida del picado se dibuja con las alas niveladas
  - «50–100 m», sin punto tras «m»
  - aviso de consultar el Manual de Vuelo de cada planeador
revision:
  persona: ''
  fecha: ''
master_editable: ""
---

# 05-cap06-recuperacion-barrena

**Qué enseña.** La secuencia estándar de salida de barrena. Texto en `cap06-perdida-de-sustentacion-y-autorrotacion.qmd`, «Recuperación de la barrena».

**Estado.** Marcada con `.corregir` el 13 de diciembre de 2026 (auditoría dic. 2026, TEC-06, hallazgo alto). Pendiente de rehacer en el lote de ilustraciones (issue #90). Desde esta rama, el texto la cita.

## Procedencia

La figura actual entró en la migración a Quarto del 15 de julio de 2026 sin procedencia documentada. Las vistas de cabina parecen capturas de un simulador de vuelo redibujadas; si es así, la figura nueva no debe partir de ellas.

## Qué falla en la figura actual

* La viñeta 5 dice «centramos la palanca»: falta **llevar la palanca adelante hasta que cese el
  giro** (AMC 22.221, paso 3).
* No aparece **neutralizar el pedal** al parar la rotación (paso 4), antes de recoger.
* La viñeta 6 recoge del picado tirando de la palanca con unos 45° de alabeo, justo lo que el
  capítulo 7 prohíbe.
* «Pérdida de 60 a 100 m. de altura»: el texto da 50–100 m por vuelta, y sobra el punto tras «m».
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
Etiquetas visibles exactas: «1. Alerones al centro», «2. Pedal contrario a fondo», «3. Palanca adelante hasta que cese el giro», «4. Pedal al centro, alas niveladas», «5. Recogida suave del picado»; banda inferior «Cada vuelta cuesta 50–100 m de altura. Sigue siempre el Manual de Vuelo de tu planeador».
Datos técnicos verificados: «(1) Check ailerons neutral. (2) Apply rudder opposite to the direction of the spin. (3) Ease the control column forward until rotation ceases. (4) Centralise rudder and ease out of the ensuing dive» (CS-22, AMC 22.221).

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

«1. Ailerons neutral», «2. Full opposite rudder», «3. Stick forward until the rotation stops», «4. Rudder central, wings level», «5. Ease out of the dive»; banda «Each turn costs 50–100 m of height. Always follow your sailplane's flight manual».


## Sustitución del 2026-12-16

Imagen importada en el taller; pendiente de revisión técnica.
