---
schema: 1
figura: 08-cap13-secuencia-salto.svg
tipo: diagrama-conceptual
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "Libro 06, capítulo 8, Procedimiento de salto. Libro 08, capítulo 13, La secuencia de abandono."
    licencia: "Texto y esquema vectorial propios de la colección"
restricciones:
  - Usar la misma imagen que en el Libro 06 para el ejemplo de apertura manual.
  - No atribuir una altura o demora común a todos los equipos.
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/08_conocimiento_aeronave.py
---

# Abandono en vuelo con apertura manual

El esquema distingue los cinturones del planeador del arnés del paracaídas.
Las fuentes técnicas y las instrucciones de exportación están en la
[ficha del Libro 06](../../06-procedimientos-operativos/prompts/06-cap08-secuencia-salto.prompt.md).

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Es la misma figura que
`06-cap08-secuencia-salto`. Está en `borrador`: falta la revisión técnica final.

## Procedencia actual

La dibuja `secuencia_salto()`, de `tools/figuras/06_procedimientos.py`, y
`tools/figuras/08_conocimiento_aeronave.py` la guarda también con el nombre de este libro. Un cambio
allí llega aquí sólo al regenerar las dos.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/08_conocimiento_aeronave.py [--lang en] 08-cap13-secuencia-salto
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.
