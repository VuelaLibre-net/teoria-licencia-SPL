---
schema: 1
figura: 08-cap08-documentos-bordo.svg
tipo: infografia
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "texto de cap08-manuales-y-documentos.qmd, «Diario de a bordo y registros de mantenimiento»"
    licencia: "texto propio"
restricciones:
  - coherente con el texto y el pie del capítulo
  - sin marcas comerciales ni rótulos corruptos
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/08_conocimiento_aeronave.py
---

# 08-cap08-documentos-bordo

**Qué enseña.** Qué documentos van a bordo y cuáles pueden quedarse en el aeródromo o lugar de operación. Texto en `cap08-manuales-y-documentos.qmd`, «Diario de a bordo y registros de mantenimiento».

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Mismos documentos y misma lista
de chequeo. Se recompone para que toda la letra pase de 9 pt y se quita el título. Está en
`borrador`: falta la revisión técnica final.

## Procedencia actual

Los iconos son el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/08-cap08-iconos.svg` y lo produce
`tools/figuras/modelos_08.py`. Los textos, las flechas y lo que tiene que ser exacto los pone
`documentos()`, en `tools/figuras/08_conocimiento_aeronave.py`, con matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/08_conocimiento_aeronave.py [--lang en] 08-cap08-documentos-bordo
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Procedencia de la versión anterior

La figura actual entró en la migración a Quarto del 15 de julio de 2026 sin procedencia documentada.

## Qué fallaba antes de diciembre de 2026

* Rotula el ARC como «certificado de aeronavegabilidad», que es el CofA.
* Mete en la misma carpeta de a bordo el ARC, la matrícula y el seguro, que pueden quedarse en el aeródromo (SAO.GEN.155).
* Lleva «Frenos de aire», «Emergencia briefing», casillas duplicadas y el pie «Edición técnica 2024».

## Cómo se pidió rehacerla

Esquema limpio en dos columnas: «A bordo» (AFM, cartas, señales de interceptación; licencia y médico según SFCL.045) y «En el aeródromo» (matrícula, CofA, ARC, seguro, licencia de radio, ruido si se expidió). El CofA y el ARC, por separado. Sin la lista de chequeo.

## Edición inglesa de la versión anterior

Los rótulos van en español. Hace falta una versión inglesa.


## Sustitución del 2026-12-15

Imagen importada en el taller; pendiente de revisión técnica.


## Sustitución del 2026-12-16

Imagen importada en el taller; pendiente de revisión técnica. Herramienta anterior: Importación local.
