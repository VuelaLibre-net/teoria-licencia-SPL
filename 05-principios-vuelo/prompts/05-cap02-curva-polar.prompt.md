---
schema: 1
figura: 05-cap02-curva-polar.jpg
tipo: grafico-cuantitativo
estado: borrador
fecha: '2026-12-15'
herramienta:
  nombre: Importación local
  version: ''
fuentes:
  - referencia: "FAA, Glider Flying Handbook, FAA-H-8083-13B, 2024 (recursos/fuentes/faa/faa-h-8083-13b-glider-flying-handbook-2024.pdf), cap. 5, «Glider Polars», p. 5-10"
    licencia: "dominio público (obra del Gobierno de EE. UU.)"
restricciones:
  - los rótulos de velocidad no pisan los números del eje
  - conservar la curva y los puntos 1, 2 y 3: el ejercicio 2.1 lee en ella 95 km/h y 0,84 m/s
revision:
  persona: ''
  fecha: ''
master_editable: ""
---

# 05-cap02-curva-polar

**Qué enseña.** La polar de velocidades: tasa de descenso frente a velocidad, con la velocidad de pérdida, la de mínimo descenso y la de máximo planeo (tangente desde el origen). Texto en `cap02-mecanica-de-vuelo.qmd`, «La curva polar», y su ejercicio 2.1.

**Estado.** Marcada con `.corregir` el 13 de diciembre de 2026 (auditoría dic. 2026, TEC-10, hallazgo medio). Pendiente de rehacer en el lote de ilustraciones (issue #90).

## Procedencia

La figura actual entró en la migración a Quarto del 15 de julio de 2026 sin procedencia documentada. Por la tipografía, parece un gráfico de matplotlib, pero no hay script en el repo.

## Qué falla en la figura actual

* Los rótulos verticales «Vi: pérdida», «Vi: mín. desc.» y «Vi: máx. planeo» se montan sobre
  las marcas 80 y 100 del eje horizontal.
* El dato es bueno: la tangente toca la curva hacia 95 km/h y 0,84 m/s, unos 31:1.

## Cómo rehacerla

Lo más limpio es rehacerla por código en `tools/figuras/05_principios_vuelo.py`, con los mismos
puntos (pérdida a unos 70 km/h, mínimo descenso de 0,8 m/s hacia 84 km/h, tangente a 95 km/h y
0,84 m/s), los rótulos en horizontal dentro del área del gráfico y versión inglesa con `--lang en`.
Si se retoca a mano, basta con subir los tres rótulos por encima del eje o meterlos dentro del
gráfico, junto a sus líneas.

## Edición inglesa

Rótulos «IAS: stall», «IAS: min. sink», «IAS: best glide», «Min. sink rate: 0.8», «Glide angle», ejes «km/h» y «m/s».


## Sustitución del 2026-12-15

Imagen importada en el taller; pendiente de revisión técnica.
