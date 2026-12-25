---
schema: 1
figura: 03-cap05-virga-microburst.svg
tipo: diagrama-conceptual
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
- referencia: el propio capítulo, sin fuente gráfica documentada
  licencia: obra propia
restricciones:
- la virga no llega al suelo
- la columna baja y se abre hacia los lados al llegar al suelo
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/03_meteorologia.py
---

# 03-cap05-virga-microburst

**Qué enseña.** Por qué es peligroso pasar bajo la virga: la lluvia se evapora, enfría el aire y la
columna cae y se abre en el suelo. Texto en `cap05-precipitacion.qmd`.

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Mismos rótulos, salvo «Base de la
nube de tormenta», ahora completo. Sigue en `borrador`: falta la revisión técnica final.

## Procedencia actual

El dibujo es el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/03-cap05-virga-microburst.svg` y lo produce
`tools/figuras/modelos_03.py`. Los textos, las escalas y lo que tiene que ser exacto los pone
`virga_microburst()`, en `tools/figuras/03_meteorologia.py`, con matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/03_meteorologia.py [--lang en] 03-cap05-virga-microburst
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Versión anterior

Imagen de mapa de bits sin procedencia documentada. Esta figura no tenía ficha hasta ahora.
