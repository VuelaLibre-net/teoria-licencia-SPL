---
schema: 1
figura: 06-cap04-resbale-lateral.png
tipo: diagrama-conceptual
estado: borrador
fecha: "2026-12-14"
herramienta:
  nombre: ""
  version: ""
fuentes:
  - referencia: "texto de cap04-circuitos-y-aterrizaje.qmd, «El resbale lateral (*sideslip*)»"
    licencia: "texto propio"
restricciones:
  - resbale intencionado en aproximación recta, no un viraje
  - viento de la izquierda: ala izquierda baja, morro desviado a la derecha
  - palanca hacia el viento y pedal contrario
  - trayectoria sobre el eje de la pista
revision:
  persona: ""
  fecha: ""
master_editable: ""
---

# 06-cap04-resbale-lateral

**Qué enseña.** El resbale lateral intencionado en una aproximación recta con viento cruzado. Texto en `cap04-circuitos-y-aterrizaje.qmd`, «El resbale lateral (*sideslip*)».

**Estado.** Marcada con `.corregir` el 14 de diciembre de 2026 (auditoría dic. 2026, TEC-10, hallazgo alto). Pendiente de rehacer en el lote de ilustraciones.

## Procedencia

La figura actual entró en la migración a Quarto del 15 de julio de 2026 sin procedencia documentada.

## Qué falla en la figura actual

* Ilustra los errores de coordinación en viraje (derrape, viraje coordinado y resbale, con la bola y el hilo de lana), no el resbale intencionado en la aproximación que explica el texto.
* Sus correcciones son las de un viraje descoordinado; aplicadas a baja altura en un resbale buscado, llevarían a salir de él sin querer.

## Cómo rehacerla

Sustituirla por un esquema de dos paneles: planta de la aproximación y vista desde atrás con los mandos. Se puede aprovechar el estilo del planeador en planta y de los mandos de la figura actual.

## Prompt

```text
Genera una ilustración didáctica para un manual teórico de piloto de planeador SPL, a partir de la imagen adjunta.

Tipo de figura: esquema en dos paneles de un resbale lateral intencionado en la aproximación final.
Objetivo didáctico: en un resbale con viento cruzado, el planeador sigue el eje de la pista con el ala de barlovento baja, el morro desviado a sotavento y los mandos cruzados.
Composición: panel izquierdo en planta, con la pista vertical, flechas de viento desde la izquierda y el planeador sobre el eje con el ala izquierda baja (sombreada) y el morro girado unos 15-20° a la derecha; una flecha marca la trayectoria a lo largo del eje. Panel derecho, vista desde atrás: el ala izquierda por debajo del horizonte, la palanca desplazada a la izquierda y el pedal derecho pisado, en el estilo de mandos de la imagen adjunta.
Etiquetas visibles exactas: «Vista en planta», «viento», «trayectoria sobre el eje de pista», «ala izquierda baja (hacia el viento)», «morro desviado a la derecha», «Vista desde atrás», «palanca a la izquierda», «pedal derecho», «horizonte».
Datos técnicos verificados: técnica del resbale de cap04, paso 2.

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

Labels «Plan view», «wind», «track along the runway centreline», «left wing low (into wind)», «nose yawed to the right», «View from behind», «stick to the left», «right rudder», «horizon».
