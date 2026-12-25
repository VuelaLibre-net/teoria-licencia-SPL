---
schema: 1
figura: 04-cap04-qnh-qfe.svg
tipo: diagrama-tecnico
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "cap04:45-50"
    licencia: "documentación oficial / contenido propio del manual"
hallazgo: "TEC-05"
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/04_comunicaciones.py
---

# 04-cap04-qnh-qfe

**Qué enseña.** Diferencia entre altímetro calado a QNH (indica elevación del campo en tierra y altitud AMSL en vuelo) y a QFE (indica 0 pies en tierra y altura sobre el campo) (`cap04`).

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Las esferas las dibuja el código,
con 50 divisiones y las agujas en su sitio: 2.000 ft con QNH y cero con QFE. Sigue en `borrador`:
falta la revisión técnica final.

## Procedencia actual

El dibujo es el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/04-cap04-qnh-qfe.svg` y lo produce
`tools/figuras/modelos_04.py`. Los textos, los relojes, las pantallas y lo que tiene que ser exacto
los pone `qnh_qfe()`, en `tools/figuras/04_comunicaciones.py`, con matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/04_comunicaciones.py [--lang en] 04-cap04-qnh-qfe
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Qué fallaba antes de diciembre de 2026

* Dibuja el avión en vuelo mientras el altímetro QFE rotula «AGUJA APUNTANDO A CERO».
* Aguja corta del QFE apuntando al 6, mar y pista al mismo nivel horizontal, y falta la ventanilla Kollsman.

## Prompt de la versión anterior

```text
Genera una ilustración didáctica para un manual teórico de piloto de planeador SPL.

Tipo de figura: esquema técnico en perfil con dos carátulas de altímetro exactas.
Composición: perfil lateral con el nivel medio del mar (0 ft MSL) abajo y un aeródromo elevado a `2.000 ft` de elevación con un planeador **en tierra** sobre la pista (y opcionalmente una cota clara de `2.000 ft` entre mar y pista). Dos altímetros vectoriales con ventanilla Kollsman visible: (izquierda) **QNH 1013 hPa** marcando exactamente `2.000 ft` (aguja corta en el 2, larga en el 0) = elevación del campo / altitud AMSL; (derecha) **QFE 942 hPa** marcando exactamente `0 ft` (ambas agujas en el 0) = altura sobre el campo.

Estilo: ilustración técnica vectorial plana sobre fondo blanco puro #FFFFFF. Líneas
limpias y uniformes; estructura, ejes y líneas guía en azul navy #003366; etiquetas
en gris oscuro #333333, con tipografía sans-serif legible. Sin sombras realistas,
degradados decorativos, texturas, efectos 3D, fondos fotográficos, marcas de agua,
logotipos ni texto ornamental.

Restricciones: todo el texto debe estar en español y ser breve. Los miles se separan
con punto y los decimales con coma. No inventes cifras, escalas, símbolos aeronáuticos,
procedimientos, logotipos ni detalles técnicos. No incluyas texto de placeholder,
palabras como MOCKUP o ToDo, ni referencias a archivos. Deja espacio suficiente para
que las etiquetas se lean a 9 pt al imprimirse.
```

## Edición inglesa de la versión anterior

«Mean sea level (0 ft MSL)», «Aerodrome elevation: 2,000 ft», «QNH 1013 hPa → reads 2,000 ft (altitude AMSL)», «QFE 942 hPa → reads 0 ft on the ground (height AGL)».
