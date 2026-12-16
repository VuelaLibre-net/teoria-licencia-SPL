---
schema: 1
figura: 06-cap06-viento-cruzado.png
tipo: diagrama-conceptual
estado: borrador
fecha: '2026-12-16'
herramienta:
  nombre: Importación local
  version: ''
fuentes:
  - referencia: "texto de cap06-procedimientos-operativos-especiales-y-peligros.qmd, «Aterrizaje con viento cruzado»"
    licencia: "texto propio"
restricciones:
  - en km/h, como el texto
  - ángulos de corrección calculados: arcsen(Vw·sen θ / V)
  - fase de alineación antes de la toma: pedal para alinear el morro y alerón al viento
revision:
  persona: ''
  fecha: ''
master_editable: ""
---

# 06-cap06-viento-cruzado

**Qué enseña.** La aproximación en cangrejo con viento cruzado y la alineación del morro con la pista justo antes de la toma. Texto en `cap06-procedimientos-operativos-especiales-y-peligros.qmd`, «Aterrizaje con viento cruzado».

**Estado.** Marcada con `.corregir` el 14 de diciembre de 2026 (auditoría dic. 2026, PED-01, hallazgo medio). Pendiente de rehacer en el lote de ilustraciones.

## Procedencia

La figura actual entró en la migración a Quarto del 15 de julio de 2026 sin procedencia documentada.

## Qué falla en la figura actual

* Falta la fase de alineación antes de la toma, que es lo que el texto explica.
* Los ángulos de corrección de los dos primeros recuadros (4° y 6°) no salen de sus datos: son unos 5° y 7°.
* Usa nudos; el texto usa km/h.

## Cómo rehacerla

Conservar la comparación sin viento y con viento, pasar los datos a km/h con ángulos calculados y añadir abajo la alineación con pedal y el ala de barlovento ligeramente baja.

## Prompt

```text
Genera una ilustración didáctica para un manual teórico de piloto de planeador SPL, a partir de la imagen adjunta.

Tipo de figura: diagrama en planta de dos aproximaciones finales a una pista, a partir de la imagen adjunta.
Objetivo didáctico: con viento cruzado, el planeador vuela en cangrejo con el morro hacia el viento para seguir el eje; justo antes de tocar, el pedal alinea el morro con la pista y el alerón baja el ala que recibe el viento.
Composición: conserva los dos paneles de la imagen. Panel derecho con viento de la derecha: arriba, el planeador en cangrejo con el morro hacia la derecha sobre el eje; abajo, cerca de la cabecera, el planeador ya alineado con la pista y el ala derecha ligeramente baja. Tres recuadros de datos.
Etiquetas visibles exactas: «Sin viento: rumbo = trayectoria», «Viento cruzado de la derecha», «Cangrejo: morro hacia el viento», «Antes de tocar: pedal para alinear, alerón al viento», «Viento: 20 km/h»; recuadros «Velocidad: 100 km/h · viento a 30° · corrección ≈ 6°», «viento a 45° · corrección ≈ 8°», «viento a 90° · corrección ≈ 12°».
Datos técnicos verificados: corrección = arcsen(20 · sen θ / 100): 5,7° a 30°, 8,1° a 45° y 11,5° a 90°.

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

Labels «No wind: heading = track», «Crosswind from the right», «Crab: nose into wind», «Before touchdown: rudder to align, aileron into wind», «Wind: 20 km/h»; boxes «Airspeed: 100 km/h · wind at 30° · correction ≈ 6°», «wind at 45° · correction ≈ 8°», «wind at 90° · correction ≈ 12°».


## Sustitución del 2026-12-16

Imagen importada en el taller; pendiente de revisión técnica.
