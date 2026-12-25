---
schema: 1
figura: 08-cap02-diagrama-vn.svg
tipo: diagrama-tecnico
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
- referencia: texto de cap02-diseno-de-sistemas-cargas-y-tensiones.qmd
  licencia: texto propio
restricciones:
- coherente con el texto y el pie del capítulo
- sin marcas comerciales ni rótulos corruptos
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/08_conocimiento_aeronave.py
---

# 08-cap02-diagrama-vn

**Qué enseña.** Los límites de velocidad y factor de carga de un planeador de categoría utilitaria,
con las ráfagas de cálculo. Texto en `cap02-diseno-de-sistemas-cargas-y-tensiones.qmd`.

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Es la misma figura que
`05-cap05-diagrama-vn`, con las mismas cifras. Está en `borrador`: falta la revisión técnica final.

## Procedencia actual

La dibuja `diagrama_vn()`, de `tools/figuras/05_principios_vuelo.py`, y
`tools/figuras/08_conocimiento_aeronave.py` la guarda también con el nombre de este libro. Un cambio
allí llega aquí sólo al regenerar las dos.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/08_conocimiento_aeronave.py [--lang en] 08-cap02-diagrama-vn
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.
