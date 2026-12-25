---
schema: 1
figura: 05-cap05-diagrama-vn.svg
tipo: grafico-cuantitativo
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "EASA, Easy Access Rules for Sailplanes, nov. 2022, cap. 3, CS-22 (recursos/fuentes/easa/easa-easy-access-rules-sailplanes-2022-11.pdf), CS 22.333(b) figura 1, CS 22.335 y CS 22.337"
    licencia: "texto normativo"
restricciones:
  - factores de CS 22.337 categoría U: +5,3 / −2,65 g en V_A, +4,0 / −1,5 g en V_D
  - ráfagas de CS 22.333(c): ±15 m/s hasta V_B y ±7,5 m/s hasta V_D, en trazo discontinuo
  - velocidades de un planeador de ejemplo, no de un modelo real
  - en km/h; sin la sigla V_G, que en el glosario es la velocidad de mejor planeo
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/05_principios_vuelo.py
---

# 05-cap05-diagrama-vn

**Qué enseña.** La envolvente de maniobra de un planeador CS-22 de categoría utilitaria, con sus velocidades características y las líneas de ráfaga. Texto en `cap05-limitaciones-factor-de-carga-y-maniobras.qmd`, «El diagrama V-n».

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Mismos datos. La leyenda de las
ráfagas ya no toca la línea de V_S1. El libro 08 lleva la misma figura, en
`08-cap02-diagrama-vn.svg`: si cambia ésta, hay que regenerar también aquélla con
`tools/figuras/08_conocimiento_aeronave.py`. Sigue en `borrador`: falta la revisión técnica final.

## Procedencia actual

Dibujada entera con matplotlib 3.10.9 por `diagrama_vn()`, en
`tools/figuras/05_principios_vuelo.py`, con el aspecto de la lámina que hizo Ramón con el generador
de imágenes de Google en diciembre de 2026.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/05_principios_vuelo.py [--lang en] 05-cap05-diagrama-vn
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Qué fallaba en la figura anterior

* Era la figura 5-17 del GFH (Schweizer SGS 1-35), en inglés y en mph y pies por segundo.
* No mostraba los límites de CS-22 ni ninguna de las velocidades del capítulo (V_S1, V_A, V_RA,
  V_NE, V_D).
* Arrastraba erratas del original: el punto 3 por encima de +5,5 g rotulado 3,55; el punto 4 sin
  signo negativo; «V_G = 154 MPH» dibujada sobre 167 mph.
* Su V_G chocaba con la del glosario.

## Cómo está hecha

**Composición.** Planeador de ejemplo con V_S1 = 70 km/h, V_A = V_S1·√5,3 ≈ 161 km/h,
V_B = V_RA = 180 km/h, V_NE = 240 km/h y V_D = 270 km/h. Parábolas de pérdida positiva y negativa,
envolvente sombreada con los cuatro factores rotulados, líneas verticales de cada velocidad con su
sigla arriba, y las líneas de ráfaga esquemáticas (pendiente arbitraria) con leyenda propia.

**Datos verificados.** Factores y ráfagas de CS 22.333 y 22.337; V_A según CS 22.335(a). Las
velocidades son ilustrativas: las de cada modelo están en su AFM.

## Edición inglesa

Con `--lang en`: «airspeed (km/h)», «load factor n (g)», «manoeuvring envelope», «positive stall», «negative stall», «±15 m/s gust, up to V_B», «±7.5 m/s gust, up to V_D».
