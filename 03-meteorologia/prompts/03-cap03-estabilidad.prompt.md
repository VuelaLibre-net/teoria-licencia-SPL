---
schema: 1
figura: 03-cap03-estabilidad.jpg
tipo: diagrama-conceptual
estado: borrador
fecha: '2026-12-16'
herramienta:
  nombre: Importación local
  version: ''
fuentes:
  - referencia: "FAA, Glider Flying Handbook, FAA-H-8083-13B, 2024 (recursos/fuentes/faa/faa-h-8083-13b-glider-flying-handbook-2024.pdf), cap. 9, estabilidad de una burbuja seca"
    licencia: "dominio público (obra del Gobierno de EE. UU.)"
restricciones:
  - burbuja seca que sube de 20 °C a 11 °C en 3.000 ft (DALR)
  - ambiente a 9 °C (A, inestable) y a 13 °C (B, estable) a esa altura
  - miles con punto: «3.000 ft»
revision:
  persona: ''
  fecha: ''
master_editable: ""
---

# 03-cap03-estabilidad

**Qué enseña.** Que la estabilidad se decide comparando la temperatura de una burbuja que sube con
la del aire que la rodea: si la burbuja queda más caliente, sigue subiendo (A); si queda más fría,
vuelve a bajar (B). Texto en `cap03-termodinamica.qmd`, «Estabilidad atmosférica: el combustible
del vuelo a vela».

**Estado.** Marcada con `.corregir` el 13 de diciembre de 2026 (auditoría dic. 2026, ED-01c,
hallazgo bajo). Pendiente de corregir en el Lote 2 de ilustraciones. Es una edición menor: las
cifras son correctas.

## Procedencia

La figura actual entró en la migración a Quarto del 15 de julio de 2026 sin procedencia
documentada.

## Qué falla en la figura actual

* Rotula «3,000 ft», con la coma de millar inglesa, en los dos paneles. En la edición española es
  «3.000 ft».
* No es un error, pero conviene saberlo: el panel B (ambiente de 20 a 13 °C en 3.000 ft, unos
  2,3 °C/1.000 ft) es estable para una burbuja **seca**; para una saturada sería condicionalmente
  inestable. Por eso el pie del capítulo dice que la burbuja es seca.

## Cómo rehacerla

Editar sólo los dos rótulos «3,000 ft» → «3.000 ft» en la edición española. La inglesa conserva
«3,000 ft».

## Edición inglesa

Misma figura con «3,000 ft». Pie: «Unstable (A) and stable (B) air for a dry parcel that rises about
3,000 ft (about 1,000 m) from 20 °C and reaches 11 °C. In A the surrounding air cools faster than the
parcel, which stays warmer and keeps rising; in B it cools more slowly, and the parcel ends up colder
and sinks back.»


## Sustitución del 2026-12-15

Imagen importada en el taller; pendiente de revisión técnica.


## Sustitución del 2026-12-16

Imagen importada en el taller; pendiente de revisión técnica. Herramienta anterior: Importación local.
