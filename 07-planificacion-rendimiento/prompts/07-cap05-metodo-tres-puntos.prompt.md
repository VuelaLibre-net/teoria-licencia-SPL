---
schema: 1
figura: 07-cap05-metodo-tres-puntos.svg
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

# 07-cap05-metodo-tres-puntos

**Qué enseña.** Margen de llegada frente a distancia recorrida en el planeo final, con la traza que aguanta y la que se degrada, y los tres puntos de comprobación.

**Por qué existe.** El método de los tres puntos es literalmente una comparación de tendencias y se explicaba sin ninguna.

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Mismas cifras. Los dos rótulos
que cruzaba la línea de los 15 km cambian de sitio. Está en `borrador`: falta la revisión técnica
final.

## Procedencia actual

Dibujada entera con matplotlib 3.10.9 por `metodo_tres_puntos()`, en
`tools/figuras/07_planificacion.py`, con el aspecto de una lámina que hizo Ramón con el generador de
imágenes de Google en diciembre de 2026. Las cifras salen del capítulo y están anotadas en el
docstring de la función. Si el texto cambia un número, hay que cambiarlo ahí y regenerar: ningún
guardián detecta la divergencia.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/07_planificacion.py [--lang en] 07-cap05-metodo-tres-puntos
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.
