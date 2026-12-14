---
schema: 1
figura: 07-cap02-ias-tas-altitud.png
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

# 07-cap02-ias-tas-altitud

**Qué enseña.** Separación entre IAS y TAS con la altitud, aplicando la regla del 2 % por cada 300 m que enuncia el capítulo, con la meseta española y el techo de onda marcados.

**Por qué existe.** El capítulo explicaba la regla en prosa y citaba dos casos; la relación es lineal y se lee mejor dibujada.

**Estado.** Regenerada el 14 de diciembre de 2026 (auditoría dic. 2026, TEC-01): fuera la nota incrustada que decía que el alcance cambia con la altitud; se añade la curva de la atmósfera estándar, que muestra que la regla del 2 % por cada 300 m se pasa un poco. Vuelve a `borrador` hasta su revisión técnica.

## Cómo se genera

No se ha usado ningún generador de imágenes. La figura la dibuja
`tools/figuras/07_planificacion.py` con matplotlib, y se regenera con:

```bash
python3 tools/figuras/07_planificacion.py 07-cap02-ias-tas-altitud
```

⚠️ **Todas las cifras salen del propio capítulo**, no de una fuente externa ni de
una estimación. Están anotadas una a una en el docstring de su función. Si el
texto cambia un número, hay que cambiarlo aquí y regenerar: no hay guardián que
detecte la divergencia.

`GUIA_ILUSTRACIONES.md` prohíbe generar con IA los gráficos cuantitativos, que
«se construyen desde datos verificables». Éste lo es.

El estilo —paleta, Libertinus Sans y mínimo de 9 pt al tamaño final— vive en
`tools/figuras/estilo.py`.
