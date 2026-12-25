---
schema: 1
figura: 07-cap02-ias-tas-altitud.svg
tipo: gráfico cuantitativo
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: cifras del propio capítulo del libro 07
    licencia: misma que la obra
restricciones: sin logotipos ni marcas; ningún dato ajeno al capítulo
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/07_planificacion.py
---

# 07-cap02-ias-tas-altitud

**Qué enseña.** Separación entre IAS y TAS con la altitud, aplicando la regla del 2 % por cada 300 m que enuncia el capítulo, con la meseta española y el techo de onda marcados.

**Por qué existe.** El capítulo explicaba la regla en prosa y citaba dos casos; la relación es lineal y se lee mejor dibujada.

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Mismas curvas y mismas cifras.
Las altitudes llevan punto de millar. Está en `borrador`: falta la revisión técnica final.

## Procedencia actual

Dibujada entera con matplotlib 3.10.9 por `ias_tas_altitud()`, en
`tools/figuras/07_planificacion.py`, con el aspecto de una lámina que hizo Ramón con el generador de
imágenes de Google en diciembre de 2026. Las cifras salen del capítulo y están anotadas en el
docstring de la función. Si el texto cambia un número, hay que cambiarlo ahí y regenerar: ningún
guardián detecta la divergencia.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/07_planificacion.py [--lang en] 07-cap02-ias-tas-altitud
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.
