---
schema: 1
figura: 06-cap08-secuencia-salto.svg
tipo: diagrama-conceptual
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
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
  persona: ''
  fecha: ''
master_editable: tools/figuras/06_procedimientos.py
---

# 06-cap08-secuencia-salto

**Qué enseña.** Los cinco pasos del abandono en vuelo con un paracaídas de apertura manual. Texto en
`cap08-uso-y-aterrizaje-con-paracaidas-de-emergencia.qmd`, «Procedimiento de salto».

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Mismos cinco pasos y mismos
textos. Sólo cambia el estilo. Sigue en `borrador`: falta la revisión técnica final.

La flecha junto al planeador representa la separación, sin prescribir por qué lado salir.

## Procedencia actual

El dibujo es el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/06-cap08-secuencia-salto.svg` y lo produce
`tools/figuras/modelos_06.py`. Los textos, las trayectorias, las cotas y lo que tiene que ser exacto
los pone `secuencia_salto()`, en `tools/figuras/06_procedimientos.py`, con matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/06_procedimientos.py [--lang en] 06-cap08-secuencia-salto
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

El libro 08 lleva la misma figura, en `08-cap13-secuencia-salto.svg`: si cambia ésta, hay que
regenerar también aquélla con `tools/figuras/08_conocimiento_aeronave.py`.

## Versión anterior

El esquema del 18 de diciembre de 2026 sigue en `06-cap08-secuencia-salto.svg`, en esta carpeta. Ya
no lo usa ningún libro.

Ese esquema sustituyó a una lámina, adaptada en diciembre de 2026 de una ilustración de Ramón, que
destacaba una espera de tres segundos.
