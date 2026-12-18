---
schema: 1
figura: 06-cap08-secuencia-salto.png
tipo: diagrama-conceptual
estado: borrador
fecha: "2026-12-18"
herramienta:
  nombre: rsvg-convert
  version: "2.58.0"
fuentes:
  - referencia: "Libro 06, capítulo 8, Procedimiento de salto"
    licencia: "Texto y esquema vectorial propios de la colección"
  - referencia: "Allstar PZL Glider, SZD-51-1 Junior, manual de vuelo, 3.2 y 3.3. Softie, revisión 2.0, apartado 1.1."
    licencia: "Consulta técnica. Sin reproducción de material gráfico de terceros."
restricciones:
  - Distinguir los cinturones del planeador del arnés del paracaídas.
  - Mostrar sólo el ejemplo de apertura manual.
  - No fijar una espera, altura, dirección del tirón ni mano de accionamiento.
revision:
  persona: ""
  fecha: ""
master_editable: "06-procedimientos-operativos/prompts/06-cap08-secuencia-salto.svg"
---

# Abandono en vuelo con apertura manual

El esquema se ha dibujado en SVG. Las cinco filas muestran la cúpula, los cinturones
del asiento, la salida lejos de la cola, la anilla y la campana desplegada. La flecha
junto al planeador representa la separación, sin prescribir por qué lado salir.

La lámina anterior, adaptada en diciembre de 2026 a partir de una ilustración de
Ramón, destacaba una espera de tres segundos. La sustituye en los libros 06 y 08
en castellano este esquema. Queda pendiente la revisión técnica humana.

## Exportación desde la raíz de la colección

Con Libertinus Sans instalada, exportar el máster a PNG de 2160 × 1440 para que el
EPUB y la web puedan generar sus variantes. Comprobar que ambas copias coinciden.

```sh
rsvg-convert 06-procedimientos-operativos/prompts/06-cap08-secuencia-salto.svg -o 06-procedimientos-operativos/imagenes/06-cap08-secuencia-salto.png
command cp 06-procedimientos-operativos/imagenes/06-cap08-secuencia-salto.png 08-aeronave-sistemas/imagenes/08-cap13-secuencia-salto.png
```
