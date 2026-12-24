---
schema: 1
figura: 01-cap13-piramide-sucesos.svg
tipo: diagrama-conceptual
estado: borrador
fecha: '2026-12-24'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "Reglamento (UE) 996/2010, art. 2 (recursos/fuentes/ue/reg-996-2010-investigacion-accidentes-consol-2024-05-19.pdf)"
    licencia: "texto normativo"
  - referencia: "Heinrich, H. W. (1931). Industrial Accident Prevention. McGraw-Hill"
    licencia: "cita y referencia"
restricciones:
  - las categorías del Reglamento 996/2010 no llevan cifras
  - la proporción de Heinrich sólo aparece como nota, con sus categorías propias
  - sin iconos de aviones comerciales
revision:
  persona: ""
  fecha: ""
master_editable: tools/figuras/01_derecho_aereo.py
---

# 01-cap13-piramide-sucesos

**Qué enseña.** Las tres categorías de suceso (accidente, incidente grave e incidente) ordenadas por
gravedad, y la idea de que los leves son mucho más frecuentes que los graves. Texto en
`cap13-notificacion-de-accidentes.qmd`, «Definiciones clave».

**Estado.** Redibujada el 24 de diciembre de 2026 en SVG, en ES y EN. Mismos datos y rótulos; sólo
cambia el estilo. Sigue en `borrador`: falta la revisión técnica final.

## Procedencia actual

Dibujada con matplotlib 3.10.9 por `piramide_sucesos()`, en `tools/figuras/01_derecho_aereo.py`, que
es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/01_derecho_aereo.py [--lang en] 01-cap13-piramide-sucesos
```

Sigue el «Estilo pictográfico (libro 01)» de `GUIA_ILUSTRACIONES.md`. El modelo visual es una
propuesta de Ramón hecha con Gemini en diciembre de 2026: sirvió de referencia de estilo y no se ha
copiado ningún trazo. SVG insertado con `width="100%"`.

## Procedencia de la versión anterior

Dibujada con matplotlib 3.10.9 por `piramide_sucesos()`, en
`tools/figuras/01_derecho_aereo.py`. Se regenera con:

```bash
python3 tools/figuras/01_derecho_aereo.py [--lang en] 01-cap13-piramide-sucesos
```

La figura anterior no tenía la procedencia documentada.

## Qué fallaba en la figura anterior

* Atribuye a Heinrich la proporción «1 accidente / 30 incidentes graves / 300 incidentes menores».
  Heinrich publicó 1 lesión grave, 29 leves y 300 accidentes sin lesión, en accidentes laborales:
  ni sus cifras ni sus categorías son las del Reglamento 996/2010.
* Fondo de planos técnicos y un avión comercial, contra la guía.

## Cómo está hecha

**Composición.** Pirámide de tres pisos, sin cifras:

* Cima: «Accidente».
* Centro: «Incidente grave: casi fue un accidente».
* Base: «Incidente: afecta o puede afectar a la seguridad».

A la izquierda, una flecha vertical «Más grave» hacia arriba; a la derecha, otra «Más frecuente»
hacia abajo. Debajo, una nota pequeña: «Heinrich (1931), en accidentes laborales: por cada lesión
grave, 29 leves y 300 sucesos sin lesión».

Pisos en un solo tono navy que se oscurece hacia la cima, con el nombre escrito.

**Formato.** SVG, insertado con `width="100%"`.

## Al sustituirla

Por decisión de Ramón (20-11-2026), el pie deja de decir «inspirada en Heinrich» y pasa a
«Pirámide de gravedad de sucesos (Reglamento (UE) 996/2010)»; la nota de Heinrich va en el dibujo.

## Edición inglesa

Desde el 20 de noviembre de 2026, la misma figura con `--lang en`: los rótulos en inglés están
junto a los españoles en el script, con `t(es, en)`, y los números llevan el formato inglés.
