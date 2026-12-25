---
schema: 1
figura: 07-cap01-envolvente-centrado.svg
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

# 07-cap01-envolvente-centrado

**Qué enseña.** Masa contra posición del CG, con el rango permitido y los cuatro casos de centrado que el propio capítulo calcula.

**Por qué existe.** El cap01 daba cuatro resultados numéricos sueltos y ninguna forma de ver el margen que queda ni hacia dónde se mueve el CG en cada caso.

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Mismas cifras. El rótulo «piloto
60 kg» ya no pisa la línea del límite atrasado. Está en `borrador`: falta la revisión técnica final.

## Procedencia actual

Dibujada entera con matplotlib 3.10.9 por `envolvente_centrado()`, en
`tools/figuras/07_planificacion.py`, con el aspecto de una lámina que hizo Ramón con el generador de
imágenes de Google en diciembre de 2026. Las cifras salen del capítulo y están anotadas en el
docstring de la función. Si el texto cambia un número, hay que cambiarlo ahí y regenerar: ningún
guardián detecta la divergencia.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/07_planificacion.py [--lang en] 07-cap01-envolvente-centrado
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.
