---
schema: 1
figura: 09-cap02-tres-nortes.svg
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

# 09-cap02-tres-nortes

**Qué enseña.** Norte verdadero, magnético y de la brújula, con la variación y el desvío marcados como arcos. Ángulos exagerados; el texto inferior da la declinación actual (1º W en Galicia, 0º en el oeste de la Meseta, 2º E en Cataluña y Baleares; 2,5º–4,5º W en Canarias, según WMM2025 e IGRF-14).

**Por qué existe.** Figura nueva. Variación y desvío se explicaban por separado y en el cálculo aparecen encadenados.

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Mismas cifras. Las flechas «→»
del texto pasan a comas, porque Roboto Condensed no tiene ese signo. Está en `borrador`: falta la
revisión técnica final.

## Procedencia actual

El modelo es una lámina que hizo Ramón con el generador de imágenes de OpenAI en diciembre de 2026.
No se calca: la figura se dibuja entera, desde sus datos, con `tres_nortes()`, en
`tools/figuras/09_navegacion.py`, y matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/09_navegacion.py [--lang en] 09-cap02-tres-nortes
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Procedencia de la versión anterior

PNG dibujado por código con el mismo script, sobre fondo blanco y con Libertinus Sans.

Regenerada el 15 de diciembre de 2026 (auditoría dic. 2026, TEC-02 y COH-02): declinación al día y
rótulo de la variación fuera de la flecha.
