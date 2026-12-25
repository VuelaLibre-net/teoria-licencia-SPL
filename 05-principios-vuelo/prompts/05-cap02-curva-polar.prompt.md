---
schema: 1
figura: 05-cap02-curva-polar.svg
tipo: grafico-cuantitativo
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "FAA, Glider Flying Handbook, FAA-H-8083-13B, 2024 (recursos/fuentes/faa/faa-h-8083-13b-glider-flying-handbook-2024.pdf), cap. 5, «Glider Polars», p. 5-10"
    licencia: "dominio público (obra del Gobierno de EE. UU.)"
restricciones:
  - los rótulos de velocidad no pisan los números del eje
  - conservar la curva y los puntos 1, 2 y 3: el ejercicio 2.1 lee en ella 95 km/h y 0,84 m/s
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/05_principios_vuelo.py
---

# 05-cap02-curva-polar

**Qué enseña.** La polar de velocidades: tasa de descenso frente a velocidad, con la velocidad de pérdida, la de mínimo descenso y la de máximo planeo (tangente desde el origen). Texto en `cap02-mecanica-de-vuelo.qmd`, «La curva polar», y su ejercicio 2.1.

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Dibujada con sus datos. La curva
pasa por 84 km/h y 0,8 m/s, por 95 km/h y 0,84 m/s y por 185 km/h y 3,4 m/s, y la tangente desde el
origen toca justo en 95 km/h: es lo que lee el ejercicio 2.1. Los tres rótulos van en horizontal,
dentro del gráfico. Sigue en `borrador`: falta la revisión técnica final.

## Procedencia actual

Dibujada entera con matplotlib 3.10.9 por `curva_polar()`, en
`tools/figuras/05_principios_vuelo.py`, con el aspecto de la lámina que hizo Ramón con el generador
de imágenes de Google en diciembre de 2026.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/05_principios_vuelo.py [--lang en] 05-cap02-curva-polar
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Procedencia de la versión anterior

La figura actual entró en la migración a Quarto del 15 de julio de 2026 sin procedencia documentada. Por la tipografía, parece un gráfico de matplotlib, pero no hay script en el repo.

## Qué fallaba antes de diciembre de 2026

* Los rótulos verticales «Vi: pérdida», «Vi: mín. desc.» y «Vi: máx. planeo» se montan sobre
  las marcas 80 y 100 del eje horizontal.
* El dato es bueno: la tangente toca la curva hacia 95 km/h y 0,84 m/s, unos 31:1.

## Cómo se pidió rehacerla

Lo más limpio es rehacerla por código en `tools/figuras/05_principios_vuelo.py`, con los mismos
puntos (pérdida a unos 70 km/h, mínimo descenso de 0,8 m/s hacia 84 km/h, tangente a 95 km/h y
0,84 m/s), los rótulos en horizontal dentro del área del gráfico y versión inglesa con `--lang en`.
Si se retoca a mano, basta con subir los tres rótulos por encima del eje o meterlos dentro del
gráfico, junto a sus líneas.

## Edición inglesa de la versión anterior

Rótulos «IAS: stall», «IAS: min. sink», «IAS: best glide», «Min. sink rate: 0.8», «Glide angle», ejes «km/h» y «m/s».


## Sustitución del 2026-12-15

Imagen importada en el taller; pendiente de revisión técnica.
