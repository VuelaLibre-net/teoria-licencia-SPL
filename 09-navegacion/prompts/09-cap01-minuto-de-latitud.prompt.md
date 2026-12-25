---
schema: 1
figura: 09-cap01-minuto-de-latitud.svg
tipo: diagrama conceptual
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: "3.10.9"
fuentes:
  - referencia: elaboración propia a partir del texto del capítulo
    licencia: misma que la obra
  - referencia: "costas: Natural Earth, 1:110m Land, https://www.naturalearthdata.com/"
    licencia: dominio público
restricciones: sin logotipos, marcas ni reproducción de documentos oficiales
revision:
  persona:
  fecha:
master_editable: tools/figuras/09_navegacion.py
---

# 09-cap01-minuto-de-latitud

**Qué enseña.** El minuto de arco de meridiano como definición de la milla náutica, y el contraste con el minuto de longitud sobre un paralelo a 41º de latitud (0,75 NM).

**Por qué existe.** Figura nueva. El capítulo enunciaba la equivalencia sin mostrar de dónde sale.

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Las costas se proyectan desde las
coordenadas de Natural Earth: en la lámina, la línea de 41° N cruzaba las islas Británicas, y ahora
cruza España. El globo se mira desde el ecuador, para que los paralelos salgan rectos y el ángulo se
lea en verdadera magnitud. Se avisa de que ese ángulo está muy exagerado, y el texto dice «cuanto
más cerca del polo», que vale en los dos hemisferios. Está en `borrador`: falta la revisión técnica
final.

## Procedencia actual

El modelo es una lámina que hizo Ramón con el generador de imágenes de OpenAI en diciembre de 2026.
No se calca: la figura se dibuja entera, desde sus datos, con `minuto_de_latitud()`, en
`tools/figuras/09_navegacion.py`, y matplotlib 3.10.9. Las costas están en
`tools/figuras/datos/costas.json`, reducidas a una décima de grado.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/09_navegacion.py [--lang en] 09-cap01-minuto-de-latitud
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Procedencia de la versión anterior

PNG dibujado por código con el mismo script, sobre fondo blanco y con Libertinus Sans.
