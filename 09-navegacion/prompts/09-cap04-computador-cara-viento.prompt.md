---
schema: 1
figura: 09-cap04-computador-cara-viento.svg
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

# 09-cap04-computador-cara-viento

**Qué enseña.** Esquema de la cara del viento de un computador circular, método de la marca arriba: regleta con arcos de velocidad y radiales de deriva, disco giratorio con 090 en el índice y marca del viento sobre el arco de 100 km/h. Mismos datos que el triángulo de velocidades: GS 78 km/h y WCA 13º a la izquierda.

**Por qué existe.** Figura nueva, para el apartado del computador de vuelo que pide la GUIA_ESTILO §6.

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Mismos datos y misma lectura. La
graduación del disco va por dentro, para que no pise la regleta, con marcas cada 10°. Está en
`borrador`: falta la revisión técnica final.

## Procedencia actual

El modelo es una lámina que hizo Ramón con el generador de imágenes de OpenAI en diciembre de 2026.
No se calca: la figura se dibuja entera, desde sus datos, con `computador_cara_viento()`, en
`tools/figuras/09_navegacion.py`, y matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/09_navegacion.py [--lang en] 09-cap04-computador-cara-viento
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Procedencia de la versión anterior

PNG dibujado por código con el mismo script, sobre fondo blanco y con Libertinus Sans.

Rehecha el 15 de diciembre de 2026 (auditoría dic. 2026, TEC-04): la versión anterior dibujaba los
arcos de TAS como círculos centrados en el ojal y no permitía leer ninguna velocidad suelo.
