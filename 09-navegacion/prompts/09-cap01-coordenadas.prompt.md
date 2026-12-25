---
schema: 1
figura: 09-cap01-coordenadas.svg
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

# 09-cap01-coordenadas

**Qué enseña.** La red de paralelos y meridianos sobre un globo, con el ecuador y el meridiano de Greenwich destacados y el orden en que se escriben unas coordenadas.

**Por qué existe.** Sustituye a la ilustración provisional homónima (tarea 9.3 del PLAN-ACCION de la auditoría de julio de 2026), que no llevaba ni un rótulo.

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Las costas se proyectan desde las
coordenadas de Natural Earth, no se dibujan a ojo: en la lámina, Brasil y África iban desplazados
unos 10°. El meridiano de Greenwich es naranja, no rojo. Está en `borrador`: falta la revisión
técnica final.

## Procedencia actual

El modelo es una lámina que hizo Ramón con el generador de imágenes de OpenAI en diciembre de 2026.
No se calca: la figura se dibuja entera, desde sus datos, con `coordenadas()`, en
`tools/figuras/09_navegacion.py`, y matplotlib 3.10.9. Las costas están en
`tools/figuras/datos/costas.json`, reducidas a una décima de grado.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/09_navegacion.py [--lang en] 09-cap01-coordenadas
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Procedencia de la versión anterior

PNG dibujado por código con el mismo script, sobre fondo blanco y con Libertinus Sans.
