---
schema: 1
figura: 09-cap05-error-deliberado.svg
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

# 09-cap05-error-deliberado

**Qué enseña.** Ruta directa frente a ruta con error deliberado hacia una referencia lineal, un río que pasa junto al objetivo.

**Por qué existe.** Figura nueva, para la técnica que se incorpora en esta versión.

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Pasa a vista cenital, por
decisión de Ramón (25 de diciembre de 2026): la referencia lineal es un río y el objetivo, una
iglesia en su orilla izquierda. En la versión anterior la referencia pasaba por debajo del objetivo
y girar por ella no llevaba a él. El punto de corte se calcula sobre el eje del río con 15° de
error, el máximo de los «diez o quince grados» del texto. El capítulo y el glosario dicen ahora «que
pase por él o junto a él». Está en `borrador`: falta la revisión técnica final.

## Procedencia actual

El modelo es una lámina que hizo Ramón con el generador de imágenes de OpenAI en diciembre de 2026.
No se calca: la figura se dibuja entera, desde sus datos, con `error_deliberado()`, en
`tools/figuras/09_navegacion.py`, y matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/09_navegacion.py [--lang en] 09-cap05-error-deliberado
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Procedencia de la versión anterior

PNG dibujado por código con el mismo script, sobre fondo blanco y con Libertinus Sans.
