---
schema: 1
figura: 09-cap05-cono-de-alcance.svg
tipo: gráfico cuantitativo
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

# 09-cap05-cono-de-alcance

**Qué enseña.** El cono de alcance para fineza 30 desde 1.000 m: el círculo de aire en calma y el mismo círculo de 30 km desplazado 10 km a favor de un viento de 30 km/h a 90 km/h de TAS, con 20 km de cara, 40 km a favor y 28,3 km de costado.

**Por qué existe.** Figura nueva. El desplazamiento se calcula, no se dibuja a ojo.

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Mismas cifras. Se añade el
triángulo que explica la pérdida de costado: una línea discontinua de 30 km une el centro desplazado
con el punto de 28,3 km, y se rotulan los 10 km de desplazamiento. Es una petición de Ramón, tras
preguntar si el círculo no debería ovalarse: no se ovala, se traslada entero. Está en `borrador`:
falta la revisión técnica final.

## Procedencia actual

El modelo es una lámina que hizo Ramón con el generador de imágenes de OpenAI en diciembre de 2026.
No se calca: la figura se dibuja entera, desde sus datos, con `cono_de_alcance()`, en
`tools/figuras/09_navegacion.py`, y matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/09_navegacion.py [--lang en] 09-cap05-cono-de-alcance
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Procedencia de la versión anterior

PNG dibujado por código con el mismo script, sobre fondo blanco y con Libertinus Sans.

Rehecha el 15 de diciembre de 2026 (auditoría dic. 2026, TEC-05): la versión anterior dibujaba un
óvalo que de costado llegaba más lejos que en aire en calma.
