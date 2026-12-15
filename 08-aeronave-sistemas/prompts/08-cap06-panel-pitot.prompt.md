---
schema: 1
figura: 08-cap06-panel-pitot.jpg
tipo: diagrama-tecnico
estado: borrador
fecha: "2026-12-15"
herramienta:
  nombre: ""
  version: ""
fuentes:
  - referencia: "texto de cap06-instrumentos.qmd, «El trío básico: anemómetro, altímetro y variómetro»"
    licencia: "texto propio"
restricciones:
  - rótulos en español con sus tildes
  - coherente con la explicación del anemómetro del texto
revision:
  persona: ""
  fecha: ""
master_editable: ""
---

# 08-cap06-panel-pitot

**Qué enseña.** Cómo funciona por dentro un anemómetro: la presión total entra en la cápsula, la estática rodea la cápsula en la caja, y la transmisión mecánica lleva la deformación de la cápsula a la aguja. Texto en `cap06-instrumentos.qmd`, «El trío básico: anemómetro, altímetro y variómetro».

**Estado.** Idea, no figura del libro. La imagen estaba en `imagenes/` sin que ningún capítulo la citara y se retiró del repositorio el 15 de diciembre de 2026 (auditoría dic. 2026, COH-02; `d9d36df`). Se puede recuperar de la historia de git (`git show 67a95dd:08-aeronave-sistemas/imagenes/08-cap06-panel-pitot.jpg`). Decide Ramón si se rehace e integra.

## Procedencia

Entró en la migración a Quarto del 15 de julio de 2026 sin procedencia documentada.

## Qué falla en la figura retirada

* Seis rótulos sin tilde: «Transmision Mecanica», «P.estatica», «P. dinamica», «P.Estatica», «estaticas», «Capsula Elastica».
* Mayúsculas y puntos irregulares en los rótulos de presión.
* La esfera, en cifras sin unidades, mezcla arcos de color que no se explican.

## Cómo rehacerla

Corte esquemático de la caja del anemómetro con tres rótulos: «Presión total (pitot)» a la cápsula, «Presión estática» a la caja y «Transmisión mecánica» a la aguja. Esfera en km/h con los arcos de CS 22.1545, o sin arcos para no duplicar la figura del anemómetro. Iría junto al párrafo del anemómetro en «El trío básico».

## Edición inglesa

Hace falta una versión con los rótulos en inglés.
