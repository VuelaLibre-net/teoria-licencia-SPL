---
schema: 1
figura: 08-cap03-mecanismo-tren.svg
tipo: diagrama-tecnico
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "texto de cap03-tren-de-aterrizaje-ruedas-neumaticos-y-frenos.qmd, «Configuraciones del tren»"
    licencia: "texto propio"
restricciones:
  - coherente con el texto y el pie del capítulo
  - sin marcas comerciales ni rótulos corruptos
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/08_conocimiento_aeronave.py
---

# 08-cap03-mecanismo-tren

**Qué enseña.** Las tres configuraciones habituales del tren: patín y rueda fija, biplaza con rueda de morro, y rueda principal retráctil con rueda de cola. Texto en `cap03-tren-de-aterrizaje-ruedas-neumaticos-y-frenos.qmd`, «Configuraciones del tren».

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Era un montaje de fotos y pasa a
dibujo. La rueda de cola del velero de abajo se rotula **«Rueda de cola de giro libre»** en español
y **«Breakaway tailwheel»** en inglés, por decisión de Ramón (25 de diciembre de 2026): ni «fusible»
ni «frangible». «Patín» pasa a «Patín de morro», para distinguirlo del de cola. Se quita el párrafo
incrustado, que repetía el pie. Está en `borrador`: falta la revisión técnica final.

## Procedencia actual

El dibujo es el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/08-cap03-tren.svg` y lo produce
`tools/figuras/modelos_08.py`. Los textos, las flechas y lo que tiene que ser exacto los pone
`tren()`, en `tools/figuras/08_conocimiento_aeronave.py`, con matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/08_conocimiento_aeronave.py [--lang en] 08-cap03-mecanismo-tren
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="80%"`. El script agranda la letra para compensarlo.

## Procedencia de la versión anterior

La figura actual entró en la migración a Quarto del 15 de julio de 2026 sin procedencia documentada.

## Qué fallaba antes de diciembre de 2026

* No es un mecanismo de tren retráctil, como decía su nombre, sino una lámina de configuraciones; se ha movido a «Configuraciones del tren».
* En la foto superior, «Rueda de cola» rotula un patín metálico.
* «Rueda de cola desprendible» debe ser «Rueda de cola fusible» (no confundir con el carro de cola).
* Faltan las tildes de «Patín» y «Patín de punta de ala».

## Cómo se pidió rehacerla

Corregir los rótulos sobre la misma lámina. Si se quiere además el mecanismo, hacer un esquema aparte del bloqueo sobrecentro (articulación pasada del punto muerto, palanca en su muesca, CS 22.729).

## Edición inglesa de la versión anterior

Los rótulos van en español. Hace falta una versión inglesa.


## Sustitución del 2026-12-15

Imagen importada en el taller; pendiente de revisión técnica.
