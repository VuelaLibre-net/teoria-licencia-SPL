---
schema: 1
figura: 08-cap12-sistema-electrico.jpg
tipo: diagrama-tecnico
estado: borrador
fecha: '2026-12-16'
herramienta:
  nombre: Importación local
  version: ''
fuentes:
  - referencia: "texto de cap12-baterias.qmd, «Protección del sistema: fusibles»"
    licencia: "texto propio"
restricciones:
  - coherente con el texto y el pie del capítulo
  - sin marcas comerciales ni rótulos corruptos
revision:
  persona: ''
  fecha: ''
master_editable: ""
---

# 08-cap12-sistema-electrico

**Qué enseña.** Cómo se reparte la corriente desde la batería: fusible principal, interruptor, bus y fusible por equipo, y dónde va la batería. Texto en `cap12-baterias.qmd`, «Protección del sistema: fusibles».

**Estado.** Marcada con `.corregir` el 15 de diciembre de 2026 (auditoría dic. 2026, TEC-05, prioridad alta; `d9d36df` ES / `b28783b` EN). El pie avisa de lo que hay que corregir. Pendiente de rehacer.

## Procedencia

La figura actual entró en la migración a Quarto del 15 de julio de 2026 sin procedencia documentada.

## Qué falla en la figura actual

* El bus positivo va directo a masa junto a cada instrumento: un cortocircuito.
* Cada equipo debe ir entre su fusible y masa.
* La radio marca frecuencias fuera de la banda aeronáutica, como 170.00 y 152.00.
* Las flechas del mazo van al revés.

## Cómo rehacerla

Diagrama vectorial: batería → fusible principal junto al borne → interruptor general → bus → fusible de cada equipo → equipo → masa. Radio con una frecuencia de la banda aeronáutica (por ejemplo, 123.500).

## Edición inglesa

Los rótulos van en español. Hace falta una versión inglesa.


## Sustitución del 2026-12-15

Imagen importada en el taller; pendiente de revisión técnica.


## Sustitución del 2026-12-16

Imagen importada en el taller; pendiente de revisión técnica. Herramienta anterior: Importación local.
