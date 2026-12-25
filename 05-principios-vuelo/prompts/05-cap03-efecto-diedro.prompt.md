---
schema: 1
figura: 05-cap03-efecto-diedro.svg
tipo: diagrama-conceptual
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "FAA, Glider Flying Handbook, FAA-H-8083-13B, 2024 (recursos/fuentes/faa/faa-h-8083-13b-glider-flying-handbook-2024.pdf), cap. 3, figuras 3-13 «Lateral stability» y 3-14 «Dihedral angle»"
    licencia: "dominio público (obra del Gobierno de EE. UU.)"
restricciones:
  - si se añade el segundo panel, el ala baja recibe más ángulo de ataque al resbalar
  - el ángulo se acota con un arco, no con flechas verticales
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/05_principios_vuelo.py
---

# 05-cap03-efecto-diedro

**Qué enseña.** El ángulo diedro y su efecto autonivelador. Texto en `cap03-estabilidad.qmd`, «Estabilidad lateral».

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. El ángulo se acota con un arco
entre la horizontal y el ala, no con flechas verticales. Sigue en `borrador`: falta la revisión
técnica final.

## Procedencia actual

El dibujo es el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/05-cap03-efecto-diedro.svg` y lo produce
`tools/figuras/modelos_05.py`. Los textos, las fuerzas, las cotas y lo que tiene que ser exacto los
pone `efecto_diedro()`, en `tools/figuras/05_principios_vuelo.py`, con matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/05_principios_vuelo.py [--lang en] 05-cap03-efecto-diedro
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Procedencia de la versión anterior

La figura actual entró en la migración a Quarto del 15 de julio de 2026 sin procedencia documentada. Recuerda a la figura 3-14 del GFH.

## Qué fallaba antes de diciembre de 2026

* Sólo muestra la geometría estática en vuelo nivelado, no el efecto: alabeo, resbale hacia el
  ala baja y más ángulo de ataque en esa ala.
* El ángulo se señala con dos flechas verticales en las puntas, no con un arco entre la
  horizontal y el ala.

## Cómo se pidió rehacerla

Añadir un segundo panel a la derecha con el planeador alabeado unos 20°, una flecha de resbale
hacia el ala baja y el viento relativo lateral que llega a las dos alas: el ala baja lo recibe con
más ángulo de ataque y da más sustentación, y el par resultante nivela. En el primer panel, acotar
el ángulo con un arco.

## Prompt de la versión anterior

```text
Genera una ilustración didáctica para un manual teórico de piloto de planeador SPL, a partir de la imagen adjunta.

Tipo de figura: diagrama conceptual en dos paneles lado a lado, planeador visto de frente.
Objetivo didáctico: el diedro es el ángulo hacia arriba de las alas respecto a la horizontal; cuando el planeador se alabea y resbala hacia el ala baja, ésta recibe el aire con más ángulo de ataque, sustenta más y el planeador tiende a nivelarse.
Composición: panel izquierdo, el planeador actual de frente con una línea horizontal discontinua por la raíz y un arco que acota el ángulo entre la horizontal y cada ala. Panel derecho, el mismo planeador alabeado unos 20° a la izquierda; una flecha gruesa indica el resbale hacia el ala baja; flechas de viento relativo lateral llegan a las dos alas; en el ala baja, una flecha de sustentación más larga que en el ala alta, y una flecha curva que indica el par que devuelve las alas a nivel.
Etiquetas visibles exactas: panel izquierdo «Ángulo diedro»; panel derecho «Resbale», «Más ángulo de ataque: más sustentación», «Menos ángulo de ataque», «Par que nivela».
Datos técnicos verificados: el diedro da estabilidad lateral porque, en el resbale, el ala baja trabaja con más ángulo de ataque que el ala alta (FAA-H-8083-13B, cap. 3, «Lateral Stability»).

Estilo: ilustración técnica vectorial plana sobre fondo blanco puro #FFFFFF. Líneas
limpias y uniformes; estructura, ejes y líneas guía en azul navy #003366; etiquetas
en gris oscuro #333333, con tipografía sans-serif legible. Sin sombras realistas,
degradados decorativos, texturas, efectos 3D, fondos fotográficos, marcas de agua,
logotipos ni texto ornamental.

Restricciones: todo el texto debe estar en español y ser breve. No inventes cifras,
escalas, símbolos aeronáuticos, procedimientos, matrículas, logotipos ni detalles
técnicos. No incluyas texto de placeholder, palabras como MOCKUP o ToDo, ni
referencias a archivos. Deja espacio suficiente para que las etiquetas se lean a
9 pt al imprimirse.
```

## Edición inglesa de la versión anterior

Panel izquierdo «Dihedral angle»; panel derecho «Sideslip», «Higher angle of attack: more lift», «Lower angle of attack», «Restoring moment».
