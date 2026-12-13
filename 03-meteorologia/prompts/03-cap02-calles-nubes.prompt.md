---
schema: 1
figura: 03-cap02-calles-nubes.png
tipo: diagrama-conceptual
estado: borrador
fecha: "2026-12-13"
herramienta:
  nombre: "matplotlib (tools/figuras/03_meteorologia.py)"
  version: "3.10.9"
fuentes:
  - referencia: "FAA, Glider Flying Handbook, FAA-H-8083-13B, 2024 (recursos/fuentes/faa/faa-h-8083-13b-glider-flying-handbook-2024.pdf), cap. 9, fig. 9-12 «Circulation across a cloud street», p. 9-11"
    licencia: "dominio público (obra del Gobierno de EE. UU.)"
restricciones:
  - cuatro rodillos que giran en sentidos alternos (antihorario, horario, antihorario, horario)
  - ascendencia bajo cada hilera de cúmulos; descendencia en el claro intermedio
  - capa convectiva de altura H limitada por una inversión; unas 3H entre calles
  - viento a lo largo de las calles, perpendicular al dibujo
revision:
  persona: ""
  fecha: ""
master_editable: "tools/figuras/03_meteorologia.py"
---

# 03-cap02-calles-nubes

**Qué enseña.** Por qué bajo cada calle de nubes hay ascendencia y entre dos calles descendencia: la
capa convectiva se organiza en rodillos que giran en sentidos opuestos, y la separación entre calles
es del orden de tres veces su altura. Texto en `cap02-viento.qmd`, «Calles de nubes y convergencias
del relieve».

**Estado.** Sustituida en las ediciones española e inglesa el 13 de diciembre de 2026 (auditoría
dic. 2026, TEC-02, hallazgo alto) por la versión generada por código en
`tools/figuras/03_meteorologia.py` (pasa de `.jpg` a `.png`). No llegó a marcarse con `.corregir`.
Sigue en `borrador`: falta la revisión técnica humana de la figura nueva.

## Procedencia

Dibujada por código con `tools/figuras/03_meteorologia.py` (`calles-nubes`) y
`tools/figuras/estilo.py` (Libertinus Sans, 330 ppp, ancho fijo 15 cm). Composición tomada de la
figura 9-12 del *Glider Flying Handbook*: corte transversal de dos calles, con el viento entrando en
el plano del dibujo. La figura anterior entró en la migración a Quarto del 15 de julio de 2026 sin
procedencia documentada.

## Qué fallaba en la figura anterior

* Cada semicírculo de los cuatro rodillos llevaba dos puntas de flecha enfrentadas: los arcos
  superiores apuntaban hacia abajo por los dos extremos y los inferiores hacia arriba. Ningún rodillo
  giraba, y las flechas chocaban bajo los cúmulos y en el claro, al revés de lo que explica el texto.
* Rotulaba `H`, `3H` e «Inversión» sin que el capítulo explicara qué eran.

## Cómo rehacerla

Se dibuja por código: el sentido de giro de cada rodillo es la idea que enseña la figura, y un
generador de imágenes no garantiza que las flechas giren en el sentido correcto. Regenerar con
`python3 tools/figuras/03_meteorologia.py --lang all calles-nubes`.

## Edición inglesa

«Wind along the streets», «≈ 3H between streets», «Inversion: top of the convective layer», «Lift»,
«Sink». Pie: «Circulation across two cloud streets, seen in cross-section with the wind blowing into
the page: four rolls turning in alternate directions rise together under each row of cumulus and
sink together in the clear gap between them.»
