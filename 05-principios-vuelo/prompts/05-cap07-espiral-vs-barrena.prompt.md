---
schema: 1
figura: 05-cap07-espiral-vs-barrena.png
tipo: infografia
estado: borrador
fecha: '2026-12-16'
herramienta:
  nombre: Importación local
  version: ''
fuentes:
  - referencia: "FAA, Glider Flying Handbook, FAA-H-8083-13B, 2024 (recursos/fuentes/faa/faa-h-8083-13b-glider-flying-handbook-2024.pdf), cap. 8, p. 8-12: «A high or increasing airspeed indicates a spiral dive. In a spin, the airspeed reads at or below stalling speed»"
    licencia: "dominio público (obra del Gobierno de EE. UU.)"
restricciones:
  - compara las dos situaciones en dos columnas
  - el instrumento que las distingue es el anemómetro, no el altímetro
  - salida del picado en espiral: nivelar primero, luego recoger
revision:
  persona: ''
  fecha: ''
master_editable: ""
---

# 05-cap07-espiral-vs-barrena

**Qué enseña.** Barrena y picado en espiral se parecen desde la cabina, pero el anemómetro las distingue y su salida es distinta. Texto en `cap07-picado-en-espiral.qmd`, «Diferencias críticas».

**Estado.** Marcada con `.corregir` el 13 de diciembre de 2026 (auditoría dic. 2026, TEC-07, hallazgo alto). Pendiente de rehacer en el lote de ilustraciones (issue #90). El pie ya dice «anemómetro».

## Procedencia

La figura actual entró en la migración a Quarto del 15 de julio de 2026 sin procedencia documentada. Son capturas de un simulador de vuelo redibujadas; la figura nueva no debe partir de ellas.

## Qué falla en la figura actual

* No compara nada: son nueve viñetas de una espiral que se agrava al tirar sin nivelar, sin
  ninguna barrena ni ningún instrumento.
* El planeador cambia de alabeo izquierdo a derecho entre viñetas.
* La viñeta 9 dice «falla estructural» por «fallo estructural» y habla de «Gs».
* El pie original atribuía el diagnóstico al altímetro (corregido en el texto).

La secuencia sirve para el apartado «El peligro mortal del instinto» si se corrige el alabeo y el
texto, pero no como comparación.

## Cómo rehacerla

Una infografía nueva en dos columnas, barrena a la izquierda y picado en espiral a la derecha,
con una fila por criterio.

## Prompt

```text
Genera una ilustración didáctica para un manual teórico de piloto de planeador SPL.

Tipo de figura: infografía comparativa en dos columnas con cinco filas.
Objetivo didáctico: distinguir de un vistazo la barrena del picado en espiral: en la barrena el ala está en pérdida y la velocidad es baja y estable; en la espiral el ala vuela y la velocidad y el factor de carga crecen; por eso la salida es distinta.
Composición: cabecera con un dibujo de cada trayectoria: a la izquierda, un planeador cayendo casi en vertical en una hélice estrecha y rápida; a la derecha, un planeador en una espiral descendente amplia que se va cerrando. Debajo, cinco filas con un icono a la izquierda de cada fila (ala, anemómetro, flecha de g, trayectoria, mandos). En la fila del anemómetro, dibuja dos anemómetros esquemáticos: el de la barrena con la aguja baja, cerca del arco verde inferior; el de la espiral con la aguja alta, cerca de la línea roja.
Etiquetas visibles exactas: cabecera «BARRENA», «PICADO EN ESPIRAL». Filas: «Ala» — «En pérdida (una más que la otra)» / «Volando, sin pérdida»; «Anemómetro» — «Bajo y estable, cerca de la pérdida» / «Alto y creciendo»; «Factor de carga» — «Bajo» / «Alto y creciendo»; «Trayectoria» — «Hélice estrecha, casi vertical» / «Espiral amplia que se cierra»; «Salida» — «Alerones al centro, pedal contrario, palanca adelante, pedal al centro y recoger» / «Nivelar las alas, luego recoger con suavidad».
Datos técnicos verificados: «A high or increasing airspeed indicates a spiral dive. In a spin, the airspeed reads at or below stalling speed» (FAA-H-8083-13B, cap. 8, p. 8-12).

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

Cabecera «SPIN», «SPIRAL DIVE». Filas «Wing» — «Stalled (one more than the other)» / «Flying, not stalled»; «Airspeed» — «Low and steady, near the stall» / «High and increasing»; «Load factor» — «Low» / «High and increasing»; «Flight path» — «Tight, near-vertical helix» / «Wide spiral that tightens»; «Recovery» — «Ailerons neutral, opposite rudder, stick forward, rudder central, pull out» / «Level the wings, then ease out».


## Sustitución del 2026-12-16

Imagen importada en el taller; pendiente de revisión técnica.


## Sustitución del 2026-12-16

Imagen importada en el taller; pendiente de revisión técnica. Herramienta anterior: Importación local.
