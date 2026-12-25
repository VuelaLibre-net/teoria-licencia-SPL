---
schema: 1
figura: 09-cap04-triangulo-velocidades.svg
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

# 09-cap04-triangulo-velocidades

**Qué enseña.** El triángulo de velocidades con los tres vectores a la misma escala y acotado en km/h y en nudos: rumbo y TAS, viento, ruta y velocidad suelo, más el arco del WCA.

**Por qué existe.** Sustituye a la ilustración provisional 09-cap04-triangulo-viento.jpg (tarea 9.3). El informe de auditoría pedía expresamente las cotas en km/h y nudos.

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Mismas cifras y misma escala para
los tres vectores. Está en `borrador`: falta la revisión técnica final.

## Procedencia actual

El modelo es una lámina que hizo Ramón con el generador de imágenes de OpenAI en diciembre de 2026.
No se calca: la figura se dibuja entera, desde sus datos, con `triangulo_velocidades()`, en
`tools/figuras/09_navegacion.py`, y matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/09_navegacion.py [--lang en] 09-cap04-triangulo-velocidades
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Procedencia de la versión anterior

PNG dibujado por código con el mismo script, sobre fondo blanco y con Libertinus Sans.
