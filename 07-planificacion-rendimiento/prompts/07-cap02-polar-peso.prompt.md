---
schema: 1
figura: 07-cap02-polar-peso.png
tipo: gráfico cuantitativo
estado: borrador
fecha: "2026-12-14"
herramienta:
  nombre: matplotlib
  version: "3.10.9"
fuentes:
  - referencia: cifras del propio capítulo del libro 07
    licencia: misma que la obra
restricciones: sin logotipos ni marcas; ningún dato ajeno al capítulo
revision:
  persona:
  fecha:
master_editable: tools/figuras/07_planificacion.py
---

# 07-cap02-polar-peso

**Qué enseña.** Cómo desplaza el lastre de agua la polar: se desliza a lo largo de la misma tangente desde el origen, con la misma fineza máxima a más velocidad y peor mínimo descenso.

**Por qué existe.** La figura anterior era una tabla numérica sin curvas; el pie anunciaba un desplazamiento que no se veía (auditoría dic. 2026, TEC-02).

**Estado.** Dibujada por código el 14 de diciembre de 2026 y aceptada por Ramón antes de sustituir la anterior. En `borrador` hasta su revisión técnica.

## Cómo se genera

No se ha usado ningún generador de imágenes. La figura la dibuja
`tools/figuras/07_planificacion.py` con matplotlib, y se regenera con:

```bash
python3 tools/figuras/07_planificacion.py 07-cap02-polar-peso
```

⚠️ **Todas las cifras salen del propio capítulo** (fineza 40, máximo planeo a 95 km/h
en seco y a 110 km/h con lastre), no de una fuente externa. Están anotadas en el
docstring de su función. Si el texto cambia un número, hay que cambiarlo aquí y
regenerar: no hay guardián que detecte la divergencia.

`GUIA_ILUSTRACIONES.md` prohíbe generar con IA los gráficos cuantitativos, que
«se construyen desde datos verificables». Éste lo es.

El estilo —paleta, Libertinus Sans y mínimo de 9 pt al tamaño final— vive en
`tools/figuras/estilo.py`.
