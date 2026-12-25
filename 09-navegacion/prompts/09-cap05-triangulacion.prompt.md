---
schema: 1
figura: 09-cap05-triangulacion.svg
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

# 09-cap05-triangulacion

**Qué enseña.** Dos líneas de posición cortándose casi perpendicularmente y con un ángulo muy agudo, con la elipse de incertidumbre resultante en cada caso.

**Por qué existe.** Sustituye a la ilustración provisional homónima (tarea 9.3) y añade lo que aquélla no decía: que el ángulo de corte determina la calidad del punto.

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Mismos cortes, de 80° y 22°. Las
elipses de incertidumbre se calculan con el mismo error σ en las dos líneas: sus semiejes valen
σ/(√2·sen(θ/2)) y σ/(√2·cos(θ/2)). Está en `borrador`: falta la revisión técnica final.

## Procedencia actual

El modelo es una lámina que hizo Ramón con el generador de imágenes de OpenAI en diciembre de 2026.
No se calca: la figura se dibuja entera, desde sus datos, con `triangulacion()`, en
`tools/figuras/09_navegacion.py`, y matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/09_navegacion.py [--lang en] 09-cap05-triangulacion
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Procedencia de la versión anterior

PNG dibujado por código con el mismo script, sobre fondo blanco y con Libertinus Sans.

Regenerada el 15 de diciembre de 2026 (auditoría dic. 2026, COH-02): rótulos fuera de la línea del
río y «corte muy agudo» en lugar de «muy abierto».
