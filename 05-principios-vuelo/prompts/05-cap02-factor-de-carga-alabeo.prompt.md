---
schema: 1
figura: 05-cap02-factor-de-carga-alabeo.svg
tipo: grafico-cuantitativo
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "FAA, Glider Flying Handbook, FAA-H-8083-13B, 2024 (recursos/fuentes/faa/faa-h-8083-13b-glider-flying-handbook-2024.pdf), cap. 3, «Load Factor», p. 3-11"
    licencia: "dominio público (obra del Gobierno de EE. UU.)"
restricciones:
  - n = 1/cos φ sólo vale en viraje coordinado y estabilizado
  - asíntota en 90°; el eje horizontal acaba en 90°
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/05_principios_vuelo.py
---

# 05-cap02-factor-de-carga-alabeo

**Qué enseña.** Cómo sube el factor de carga con el alabeo en un viraje coordinado y estabilizado, y con él la velocidad de pérdida. Texto en `cap02-mecanica-de-vuelo.qmd`, «El factor de carga (n)».

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Mismos datos. Sólo cambia el
estilo. Sigue en `borrador`: falta la revisión técnica final.

## Procedencia actual

Dibujada entera con matplotlib 3.10.9 por `factor_de_carga()`, en
`tools/figuras/05_principios_vuelo.py`, con el aspecto de la lámina que hizo Ramón con el generador
de imágenes de Google en diciembre de 2026.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/05_principios_vuelo.py [--lang en] 05-cap02-factor-de-carga-alabeo
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Qué fallaba en la figura anterior

* La curva no era n = 1/cos φ: cortaba 2 g hacia 54° en vez de en 60°, marcaba unos 2,5 g a 60°,
  4 g a 70° y 7 g a 80°, y se quedaba plana hasta 30°.
* El eje horizontal llegaba a 100°, más allá de la asíntota.

## Cómo está hecha

**Composición.** n = 1/cos φ de 0° a 82°, con la asíntota de 90° en naranja discontinuo. Cuatro
puntos rotulados con su factor de carga y el aumento de la velocidad de pérdida (√n): 30° → 1,15 g
(+7 %), 45° → 1,41 g (+19 %), 60° → 2,00 g (+41 %), 75° → 3,86 g (+97 %). Fórmula y condición
(«viraje coordinado y estabilizado») arriba a la izquierda.

**Datos verificados.** Calculados en el script; coinciden con la tabla del Libro 8, cap. 2.

## Edición inglesa

Con `--lang en`: «load factor n (g)», «bank angle φ», «steady coordinated turn», «asymptote at 90°», números con punto decimal.
