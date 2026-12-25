---
schema: 1
figura: 02-cap02-ilusiones-opticas.svg
tipo: diagrama-conceptual
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "FAA, *Pilot's Handbook of Aeronautical Knowledge*, FAA-H-8083-25C (2023), cap. 17 (ilusiones vestibulares)"
    licencia: "dominio público (EE. UU.)"
restricciones:
  - sin logotipos, marcas ni reproducción de documentos oficiales
  - texto visible en español, breve
  - sin personas reconocibles
revision:
  persona: "Ramón G. Camus"
  fecha: "2026-10-09"
master_editable: tools/figuras/02_factores_humanos.py
---

# 02-cap02-ilusiones-opticas

**Qué enseña.** La ilusión vestibular de un viraje prolongado: el piloto cree volar
nivelado mientras el indicador de actitud muestra el alabeo. Texto y pie en
`cap02-fisiologia-aeronautica-basica-y-mantenimiento-de-salud.qmd`.

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. El planeador no lleva buje de
hélice en el morro. El alabeo del indicador de actitud coincide con el del dibujo, y se añade «Viraje a la
izquierda, visto de frente». Sigue en `borrador`: falta la revisión técnica final.

## Procedencia actual

El dibujo es el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/02-cap02-ilusiones-opticas.svg` y lo
produce `tools/figuras/modelos_02.py`. Los textos, cajas, escalas y agujas los pone
`ilusion_vestibular()`, en `tools/figuras/02_factores_humanos.py`, con matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/02_factores_humanos.py [--lang en] 02-cap02-ilusiones-opticas
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Procedencia de la versión anterior

Sin documentar. Última modificación en el repositorio: 31-07-2026.

## Observaciones para la revisión técnica

* El nombre del fichero dice «ilusiones ópticas» y la figura muestra una ilusión vestibular. Si se
  renombra, hay que cambiar también la referencia en el capítulo y en la edición inglesa.
* Comprobar que el indicador de actitud dibujado es coherente con el alabeo del planeador: en el
  instrumento real el avión símbolo queda fijo y es el horizonte el que se inclina.

## Edición inglesa de la versión anterior

`en/02-human-performance/imagenes/` lleva desde el 20 de octubre de 2026 la figura española con los
textos traducidos al inglés, editada con ChatGPT a partir de ella (issue #60); la traducción sigue
`en/terminologia.yml`. Se quita la marca *(FIX: …)* del pie inglés, si la tenía.
