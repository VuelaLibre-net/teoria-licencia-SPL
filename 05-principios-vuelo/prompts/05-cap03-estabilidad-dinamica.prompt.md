---
schema: 1
figura: 05-cap03-estabilidad-dinamica.svg
tipo: grafico-cualitativo
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
- referencia: el propio capítulo
  licencia: contenido propio del manual
restricciones:
- las tres curvas comparten periodo y arrancan del equilibrio
- la neutra mantiene la amplitud, la positiva la reduce y la negativa la aumenta
- 'curvas cualitativas: ejes sin cifras'
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/05_principios_vuelo.py
---

# 05-cap03-estabilidad-dinamica

**Qué enseña.** Las tres respuestas dinámicas tras una perturbación: neutra, positiva y negativa.
Texto en `cap03-estabilidad.qmd`.

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Cada caso tiene su color; antes las
tres curvas eran azules. Las tres curvas tienen el mismo periodo y sólo cambia la amplitud. Se
rotulan los ejes, actitud y tiempo. Sigue en `borrador`: falta la revisión técnica final.

## Procedencia actual

El dibujo es el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/05-cap03-planeador-perfil.svg` y lo produce
`tools/figuras/modelos_05.py`. Los textos, las fuerzas, las cotas y lo que tiene que ser exacto los
pone `estabilidad_dinamica()`, en `tools/figuras/05_principios_vuelo.py`, con matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/05_principios_vuelo.py [--lang en] 05-cap03-estabilidad-dinamica
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Versión anterior

Imagen de mapa de bits. Esta figura no tenía ficha hasta ahora.
