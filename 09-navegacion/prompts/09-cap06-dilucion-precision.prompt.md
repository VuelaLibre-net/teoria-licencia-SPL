---
schema: 1
figura: 09-cap06-dilucion-precision.svg
tipo: diagrama conceptual
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: "3.10.9"
fuentes:
  - referencia: elaboración propia a partir del texto del capítulo
    licencia: misma que la obra
restricciones: sin logotipos, marcas ni reproducción de documentos oficiales
revision:
  persona:
  fecha:
master_editable: tools/figuras/09_navegacion.py
---

# 09-cap06-dilucion-precision

**Qué enseña.** Dos bóvedas celestes con cuatro satélites cada una, bien repartidos y agrupados, con la DOP y el error resultante en cifras.

**Por qué existe.** Figura nueva. La DOP se citaba como concepto sin mostrar su efecto.

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Mismos satélites y mismas cifras:
3 m × 1,5 = 4,5 m y 3 m × 6 = 18 m. Está en `borrador`: falta la revisión técnica final.

## Procedencia actual

El modelo es una lámina que hizo Ramón con el generador de imágenes de OpenAI en diciembre de 2026.
No se calca: la figura se dibuja entera, desde sus datos, con `dilucion_precision()`, en
`tools/figuras/09_navegacion.py`, y matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/09_navegacion.py [--lang en] 09-cap06-dilucion-precision
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Procedencia de la versión anterior

PNG dibujado por código con el mismo script, sobre fondo blanco y con Libertinus Sans.
