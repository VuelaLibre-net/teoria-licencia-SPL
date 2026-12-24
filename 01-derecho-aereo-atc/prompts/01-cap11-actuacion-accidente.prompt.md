---
schema: 1
figura: 01-cap11-actuacion-accidente.svg
tipo: diagrama-de-flujo
estado: borrador
fecha: '2026-12-24'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "AIP España GEN 3.6; Reglamento (UE) 2018/1976 SAO.IDE.125 y AMC1"
    licencia: "texto normativo"
restricciones:
  - dibujar un planeador (no un avión comercial con sirena)
  - distinguir correctamente la baliza personal PLB frente a la ELT instalada en la aeronave
  - indicar 406 MHz (satélites Cospas-Sarsat) y 121,5 MHz (localización final)
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/01_derecho_aereo.py
---

# 01-cap11-actuacion-accidente

**Qué enseña.** La cadena de detección, alerta y rescate SAR desde la activación de la baliza (ELT/PLB) de un planeador hasta la llegada del helicóptero SAR. Texto en `cap11-busqueda-y-salvamento.qmd`.

**Estado.** Redibujada el 24 de diciembre de 2026 en SVG, en ES y EN. El planeador lleva cola en T
reconocible. Los textos no cambian de sentido. Sigue en `borrador`: falta la revisión técnica final.

## Procedencia actual

Dibujada con matplotlib 3.10.9 por `actuacion_accidente()`, en `tools/figuras/01_derecho_aereo.py`,
que es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/01_derecho_aereo.py [--lang en] 01-cap11-actuacion-accidente
```

Sigue el «Estilo pictográfico (libro 01)» de `GUIA_ILUSTRACIONES.md`. El modelo visual es una
propuesta de Ramón hecha con Gemini en diciembre de 2026: sirvió de referencia de estilo y no se ha
copiado ningún trazo. SVG insertado con `width="100%"`.

## Prompt de la versión anterior

```text
Genera una ilustración didáctica para un manual teórico de piloto de planeador SPL.

Tipo de figura: diagrama secuencial horizontal en 4 pasos (cadena de supervivencia SAR).
Objetivo didáctico: explicar cómo una baliza 406 MHz (ELT a bordo o PLB personal) alerta al sistema satelital Cospas-Sarsat, avisa al ARCC y guía a los medios SAR hasta un planeador accidentado.
Composición: cuatro bloques conectados por flechas limpias de izquierda a derecha sobre fondo blanco #FFFFFF:
1) «1. Activación»: un planeador en el suelo junto a dos iconos diferenciados: «ELT (en el planeador)» y «PLB (personal)», emitiendo señal «406 MHz».
2) «2. Satélites Cospas-Sarsat»: satélite que capta la señal de 406 MHz y retransmite el código registrado a una estación terrestre.
3) «3. ARCC (Madrid / Palma / Canarias)»: centro coordinador de salvamento que verifica el registro y activa DETRESFA.
4) «4. Rescate SAR»: helicóptero SAR aproximándose con radiogoniómetro en «121,5 MHz» hacia el planeador.
Etiquetas visibles exactas: las indicadas arriba.

Estilo: ilustración técnica vectorial plana sobre fondo blanco puro #FFFFFF. Líneas limpias en azul navy #003366, acentos de alerta en rojo #CC0000 o ámbar #B26A00 (sin mezclar naranja y ámbar), etiquetas en gris oscuro #333333, tipografía sans-serif legible. Sin aviones comerciales, sin sirenas caricaturescas, sin sombras realistas, degradados ni logotipos.

Restricciones: todo el texto debe estar en español y ser breve. Composición apaisada legible a 9 pt en impresión.
```

## Edición inglesa

«1. Activation: ELT (on glider) / PLB (personal) · 406 MHz», «2. Cospas-Sarsat satellites», «3. ARCC (Madrid / Palma / Canarias)», «4. SAR rescue · 121.5 MHz homing».


## Sustitución del 2026-12-15

Imagen importada en el taller; pendiente de revisión técnica.


## Sustitución del 2026-12-16

Imagen importada en el taller; pendiente de revisión técnica. Herramienta anterior: Importación local.
