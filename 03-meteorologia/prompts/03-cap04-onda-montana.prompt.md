---
schema: 1
figura: 03-cap04-onda-montana.svg
tipo: diagrama-conceptual
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "FAA, Glider Flying Handbook, FAA-H-8083-13B, 2024 (recursos/fuentes/faa/faa-h-8083-13b-glider-flying-handbook-2024.pdf), cap. 9, onda de montaña"
    licencia: "dominio público (obra del Gobierno de EE. UU.)"
restricciones:
  - siglas de las lenticulares en el orden aeronáutico: ACSL y CCSL
  - texto visible en español, breve
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/03_meteorologia.py
---

# 03-cap04-onda-montana

**Qué enseña.** Cómo se organiza un sistema de onda de montaña: el perfil de viento y de
temperatura que lo hace posible, las ramas ascendente y descendente de la onda, las lenticulares en
sus crestas, la nube de casquete sobre la cima y la zona de rotores cerca del suelo. Texto en
`cap04-nubes-y-niebla.qmd`, «Altocúmulos lenticulares y vuelo de onda».

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. El panel de temperatura y viento
lo dibuja el código, con su escala. Se quitan la leyenda de las curvas, que ya llevan su nombre, y
el título inferior, que repetía el pie. Sigue en `borrador`: falta la revisión técnica final.

## Procedencia actual

El dibujo es el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/03-cap04-onda-montana.svg` y lo produce
`tools/figuras/modelos_03.py`. Los textos, las escalas y lo que tiene que ser exacto los pone
`onda_montana()`, en `tools/figuras/03_meteorologia.py`, con matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/03_meteorologia.py [--lang en] 03-cap04-onda-montana
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Procedencia de la versión anterior

La figura actual entró en la migración a Quarto del 15 de julio de 2026 sin procedencia
documentada. Sigue la composición de la figura de onda de montaña del *Glider Flying Handbook*.

## Qué fallaba antes de diciembre de 2026

* Rotula «CCLS» (dos veces) para los cirrocúmulos lenticulares estacionarios. La sigla aeronáutica es
  «CCSL» (*Cirrocumulus Standing Lenticular*), en el mismo orden que «ACSL», que la figura sí escribe
  bien.
* Al pie del panel izquierdo aparece una leyenda espuria, «Temperatura», seguida de una escala de
  colores que no corresponde a nada de la figura.

## Cómo se rehízo la versión anterior

Editar sólo los rótulos: sustituir «CCLS» por «CCSL» en el título y sobre la lenticular superior, y
borrar la leyenda espuria del pie del panel izquierdo. El resto de la figura no cambia.

## Edición inglesa de la versión anterior

«Cirrocumulus standing lenticular (CCSL)», «Altocumulus standing lenticular (ACSL)», «Cap cloud»,
«Rotor cloud», «Lee wave region», «Lower turbulent zone», «Stable layer», «Main downdraft», «Main
updraft», «Tropopause», «Altitude (thousands of feet)», «Horizontal distance», «Temperature», «Wind
speed».


## Sustitución del 2026-12-15

Imagen importada en el taller; pendiente de revisión técnica.
