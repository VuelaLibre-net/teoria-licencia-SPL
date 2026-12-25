---
schema: 1
figura: 07-cap02-polar-peso.svg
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

# 07-cap02-polar-peso

**Qué enseña.** Cómo desplaza el lastre de agua la polar: se desliza a lo largo de la misma tangente desde el origen, con la misma fineza máxima a más velocidad y peor mínimo descenso.

**Por qué existe.** La figura anterior era una tabla numérica sin curvas; el pie anunciaba un desplazamiento que no se veía (auditoría dic. 2026, TEC-02).

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Mismas curvas. La velocidad va
arriba, como en las otras dos polares. Está en `borrador`: falta la revisión técnica final.

## Procedencia actual

Dibujada entera con matplotlib 3.10.9 por `polar_peso()`, en `tools/figuras/07_planificacion.py`,
con el aspecto de una lámina que hizo Ramón con el generador de imágenes de Google en diciembre de
2026. Las cifras salen del capítulo y están anotadas en el docstring de la función. Si el texto
cambia un número, hay que cambiarlo ahí y regenerar: ningún guardián detecta la divergencia.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/07_planificacion.py [--lang en] 07-cap02-polar-peso
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.
