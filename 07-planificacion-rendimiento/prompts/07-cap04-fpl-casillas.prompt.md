---
schema: 1
figura: 07-cap04-fpl-casillas.png
tipo: documento
estado: borrador
fecha: '2026-12-15'
herramienta:
  nombre: Importación local
  version: ''
fuentes:
  - referencia: "plantilla oficial del formulario de plan de vuelo (Doc 4444, apéndice 2; AIP España, ENR 1.10) y texto de cap04-plan-de-vuelo-icao.qmd"
    licencia: "texto propio"
restricciones:
  - plantilla oficial limpia, sin erratas
  - todas las casillas obligatorias coherentes con el texto del capítulo
  - sin datos personales reales
revision:
  persona: ''
  fecha: ''
master_editable: ""
---

# 07-cap04-fpl-casillas

**Qué enseña.** Un formulario OACI rellenado para un vuelo de distancia en planeador, casilla a casilla. Texto en `cap04-plan-de-vuelo-icao.qmd`, «Casillas clave para planeadores».

**Estado.** Marcada con `.corregir` el 14 de diciembre de 2026 (auditoría dic. 2026, TEC-03, hallazgo alto). El pie avisa de que la casilla 19 no debe tomarse como modelo. Pendiente de rehacer.

## Procedencia

La figura actual entró en la migración a Quarto del 15 de julio de 2026 sin procedencia documentada.

## Qué falla en la figura actual

* La casilla 19 está mal rellenada: «R.T.» en lugar de E, tachados de S/, J/ y D/ incoherentes, «PLB/SI».
* Faltan casillas obligatorias: 9 sin `GLID/L`, 13 sin hora, 16 sin duración total, 18 sin `DOF/` y con `DEST/AREA DE LA TAREA` en lugar de coordenadas.
* La ruta de la casilla 15 usa nombres inventados con guion (`VTC-1`) y no lleva el nivel `VFR`.
* Erratas en la plantilla: «Botes nurmaticos».

## Cómo rehacerla

Sobre la plantilla oficial limpia, rellenar todas las casillas obligatorias de forma coherente con el texto del capítulo: 7 (matrícula sin guion), 8 `V G`, 9 `GLID/L`, 10, 13 con la hora, 15 `K0120VFR` y ruta en coordenadas, 16 con la duración total, 18 con `DOF/` y `DEP/` o `DEST/` con coordenadas, 19 con `R/ U V E` y los tachados correctos, `A/` y `C/`.

Es un documento oficial con datos: se rellena a mano o por código sobre la plantilla, no con un generador de imágenes (`GUIA_ILUSTRACIONES.md`).

## Edición inglesa

El formulario oficial ya es bilingüe; la versión inglesa puede ser la misma lámina.


## Sustitución del 2026-12-15

Imagen importada en el taller; pendiente de revisión técnica.


## Sustitución del 2026-12-15

Imagen importada en el taller; pendiente de revisión técnica. Herramienta anterior: Importación local.
