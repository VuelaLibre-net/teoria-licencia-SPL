---
schema: 1
figura: 01-cap09-estructura-aip.svg
tipo: diagrama-conceptual
estado: borrador
fecha: '2026-12-24'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "AIP España, GEN 3.1 (ENAIRE)"
    licencia: "documento operacional oficial"
restricciones:
  - usar «GEN — Generalidades» una sola vez (no triplicar «GEN - General»)
  - sin flecha bidireccional «FLUJO DE INFORMACIÓN»
  - sin logotipos oficiales de ENAIRE ni OACI
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/01_derecho_aereo.py
---

# 01-cap09-estructura-aip

**Qué enseña.** La estructura en tres partes del AIP España (GEN, ENR y AD) y qué consulta un piloto de planeador en cada una. Texto en `cap09-servicios-de-informacion-aeronautica-ais.qmd`.

**Estado.** Redibujada el 24 de diciembre de 2026 en SVG, en ES y EN. Mismos datos y rótulos; sólo
cambia el estilo. Sigue en `borrador`: falta la revisión técnica final.

## Procedencia actual

Dibujada con matplotlib 3.10.9 por `estructura_aip()`, en `tools/figuras/01_derecho_aereo.py`, que
es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/01_derecho_aereo.py [--lang en] 01-cap09-estructura-aip
```

Sigue el «Estilo pictográfico (libro 01)» de `GUIA_ILUSTRACIONES.md`. El modelo visual es una
propuesta de Ramón hecha con Gemini en diciembre de 2026: sirvió de referencia de estilo y no se ha
copiado ningún trazo. SVG insertado con `width="100%"`.

## Prompt de la versión anterior

```text
Genera una ilustración didáctica para un manual teórico de piloto de planeador SPL.

Tipo de figura: diagrama conceptual de tres columnas / tres volúmenes.
Objetivo didáctico: mostrar las tres partes en que se organiza el AIP España (GEN, ENR y AD) y los contenidos clave de cada una.
Composición: un encabezado superior limpio «AIP España (Publicación de Información Aeronáutica)» del que cuelgan tres cajas verticales bien espaciadas en azul navy #003366 sobre fondo blanco #FFFFFF:
1) «GEN — Generalidades»: «Reglamentos y diferencias (GEN 1.7)», «Tablas, orto y ocaso», «Servicios AIS, ATS y SAR».
2) «ENR — En Ruta»: «Estructura del espacio aéreo y transpondedor», «Zonas P, R y D (ENR 5.1)», «Reglaje altimétrico (ENR 1.7)».
3) «AD — Aeródromos»: «Pistas y frecuencias», «Horarios y servicios», «Cartas visuales (VAC)».
Al pie, una banda discreta: «Actualización permanente: Enmiendas (AIP AMDT) y ciclo AIRAC cada 28 días · Cambios temporales largos: SUP».
Etiquetas visibles exactas: las indicadas arriba.

Estilo: ilustración técnica vectorial plana sobre fondo blanco puro #FFFFFF. Líneas limpias y uniformes en azul navy #003366; etiquetas en gris oscuro #333333 con tipografía sans-serif legible. Sin flechas bidireccionales decorativas, sin repetición de «GEN - General», sin sombras realistas, degradados ni logotipos.

Restricciones: todo el texto debe estar en español y ser breve. Entrega una composición apaisada con espacio suficiente para que las etiquetas se lean a 9 pt al imprimirse.
```

## Edición inglesa

«AIP España (Aeronautical Information Publication)», «GEN — General», «ENR — En-route», «AD — Aerodromes», «Permanent updates: AIP Amendments (AIP AMDT) and 28-day AIRAC cycle · Long temporary changes: SUP».


## Sustitución del 2026-12-15

Imagen importada en el taller; pendiente de revisión técnica.


## Sustitución del 2026-12-16

Imagen importada en el taller; pendiente de revisión técnica. Herramienta anterior: Importación local.
