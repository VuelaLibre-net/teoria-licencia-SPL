---
schema: 1
figura: 09-cap04-regla-1-en-60.svg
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

# 09-cap04-regla-1-en-60

**Qué enseña.** El error cometido y el ángulo de cierre como dos ángulos distintos, con las distancias recorrida y restante acotadas por separado. El desvío va a la derecha de la ruta, como en el Ejercicio 4.5.

**Por qué existe.** Figura nueva. La regla popular «dobla el error» sólo vale a mitad de tramo y esa condición no se ve sin dibujarla.

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Mismas cifras. El desvío de 2 NM
va en marino, para que no se confunda con el naranja del error. Se avisa de que está exagerado en
vertical. Está en `borrador`: falta la revisión técnica final.

## Procedencia actual

El modelo es una lámina que hizo Ramón con el generador de imágenes de OpenAI en diciembre de 2026.
No se calca: la figura se dibuja entera, desde sus datos, con `regla_1_en_60()`, en
`tools/figuras/09_navegacion.py`, y matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/09_navegacion.py [--lang en] 09-cap04-regla-1-en-60
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Procedencia de la versión anterior

PNG dibujado por código con el mismo script, sobre fondo blanco y con Libertinus Sans.

Regenerada el 15 de diciembre de 2026 (auditoría dic. 2026, COH-02): desvío a la derecha y rótulos
fuera de las líneas.
