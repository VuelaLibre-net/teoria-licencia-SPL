---
schema: 1
figura: 01-cap07-clases-espacio-aereo.svg
tipo: diagrama-conceptual
estado: borrador
fecha: '2026-12-24'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "Reglamento de Ejecución (UE) n.º 923/2012 (SERA), SERA.6001, SERA.5005(d)(2) y Apéndice 4; AIP España ENR 2.1"
    licencia: "texto normativo"
restricciones:
  - sustituir la metáfora de pirámide por un corte vertical real SFC–FL195+
  - mostrar planeadores (no solo reactores comerciales)
  - distinguir explícitamente la separación en Clase C frente a Clase D
  - reflejar que por encima de FL195 todo es Clase C y el VFR está prohibido salvo reserva o autorización hasta FL285
  - sin etiquetas artificiales que repitan el color («CIMA ROJA», «BASE VERDE», etc.)
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/01_derecho_aereo.py
---

# 01-cap07-clases-espacio-aereo

**Qué enseña.** Cómo se distribuyen verticalmente los volúmenes y las clases de espacio aéreo usadas en España (A, C, D, E y G) desde el suelo (SFC) hasta por encima de FL195, con especial énfasis en el contraste táctico entre CTR (desde el suelo) y TMA escalonado (bajo el cual un planeador puede volar en Clase G). Texto en `cap07-reglamentacion-de-transito-aereo-estructura-del-espacio-aereo.qmd`.

**Estado.** Redibujada el 24 de diciembre de 2026 en SVG, en ES y EN. La clase A va en rojo con
trama y la D en ocre, para no confundir lo prohibido con lo autorizable. Sigue en `borrador`: falta
la revisión técnica final.

## Procedencia actual

Dibujada con matplotlib 3.10.9 por `clases_espacio_aereo()`, en `tools/figuras/01_derecho_aereo.py`,
que es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/01_derecho_aereo.py [--lang en] 01-cap07-clases-espacio-aereo
```

Sigue el «Estilo pictográfico (libro 01)» de `GUIA_ILUSTRACIONES.md`. El modelo visual es una
propuesta de Ramón hecha con Gemini en diciembre de 2026: sirvió de referencia de estilo y no se ha
copiado ningún trazo. SVG insertado con `width="100%"`.

## Prompt de la versión anterior

```text
Genera una ilustración didáctica para un manual teórico de piloto de planeador SPL.

Tipo de figura: corte vertical esquemático del espacio aéreo desde la superficie (SFC) hasta por encima de FL195.
Objetivo didáctico: mostrar cómo conviven las clases de espacio aéreo usadas en España (A, C, D, E, G) y sus volúmenes estructurales (CTR, TMA, aerovías, ATZ) desde la perspectiva de un piloto de planeador.
Composición: eje vertical de altitud a la izquierda con marcas SFC, 2.000 ft AGL, 4.500 ft ALT, FL145 y FL195. En la parte superior, por encima de FL195, banda de espacio superior rotulada «Por encima de FL195 · Clase C (VFR prohibido salvo reserva o autorización hasta FL285)». En el centro-izquierda, un aeropuerto principal con un CTR que llega hasta el suelo (SFC) y sobre él un TMA escalonado con dos peldaños (clases D / C y un núcleo superior Clase A «Solo IFR · VFR prohibido»). A la derecha del TMA, espacio libre Clase G debajo del escalón del TMA con un planeador volando en térmica claramente por debajo del suelo del TMA. En la parte derecha, un aeródromo de vuelo a vela con su ATZ en Clase G y una aerovía (AWY, Clase E o C/D en altura) cruzando por encima. Incluir una leyenda breve y limpia que contraste «Clase C: ATC separa VFR de IFR (autorización + radio)» frente a «Clase D: sin separación para VFR, solo información (autorización + radio)».
Etiquetas visibles exactas: «SFC», «FL195», «CTR (desde SFC)», «TMA (suelo escalonado)», «Clase A (solo IFR)», «Clase C», «Clase D», «Clase E (AWY)», «Clase G (no controlado)», «ATZ».

Estilo: ilustración técnica vectorial plana sobre fondo blanco puro #FFFFFF. Líneas limpias y uniformes; estructura, ejes y líneas guía en azul navy #003366; etiquetas en gris oscuro #333333, con tipografía sans-serif legible. Usa verde #2E7D32 muy suave para la zona libre Clase G, azul #0066CC suave para clases controladas C/D/E y rojo #CC0000 suave únicamente para Clase A / prohibido VFR. Sin sombras realistas, degradados decorativos, texturas, efectos 3D, fondos fotográficos, marcas de agua ni logotipos.

Restricciones: todo el texto debe estar en español y ser breve. No dibujes una pirámide ni uses etiquetas con nombres de colores («base verde», «cima roja»). Entrega una composición apaisada con espacio suficiente para que las etiquetas se lean a 9 pt al imprimirse.
```

## Edición inglesa

«SFC», «FL195», «Above FL195 · Class C (VFR prohibited unless reserved or cleared up to FL285)», «CTR (from SFC)», «TMA (stepped base)», «Class A (IFR only)», «Class C», «Class D», «Class E (AWY)», «Class G (uncontrolled)», «ATZ».


## Sustitución del 2026-12-15

Imagen importada en el taller; pendiente de revisión técnica.
