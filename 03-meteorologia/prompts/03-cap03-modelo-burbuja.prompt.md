---
schema: 1
figura: 03-cap03-modelo-burbuja.jpg
tipo: diagrama-conceptual
estado: borrador
fecha: "2026-12-11"
herramienta:
  nombre: "Pillow (Python): borrado de rótulos sobrantes y rotulado inglés"
  version: "10.2.0"
fuentes:
  - referencia: "FAA, Glider Flying Handbook, FAA-H-8083-13B, 2024, cap. 9, fig. 9-6"
    licencia: "dominio público (obra del Gobierno de EE. UU.)"
restricciones:
  - la misma composición que la figura del GFH
  - sin rótulos ni elementos que no estén en el original o en el texto
revision:
  persona: ""
  fecha: ""
master_editable: ""
---

# 03-cap03-modelo-burbuja

**Qué enseña.** El modelo de burbuja (anillo de vórtice) de la térmica. Texto en `cap03-termodinamica.qmd`, «Convección: el transporte vertical de calor».

**Estado.** Sustituida en las ediciones española e inglesa el 11 de diciembre de 2026 (issue #75) mediante edición directa de la figura existente con Pillow; se quitan la clase `.corregir` y la nota del pie en las dos ediciones. Estuvo marcada desde el 22 de noviembre de 2026 (PED-07, hallazgo bajo). Sigue en `borrador`: falta la revisión técnica humana de la figura nueva.

## Procedencia

Edición directa sobre la figura anterior (adaptación de FAA, *Glider Flying Handbook*, FAA-H-8083-13B, 2024, fig. 9-6, dominio público): en la versión española se borran los rótulos «Ascensor» e «Inversión térmica (Nivel de convergencia)» conservando intacto el resto; en la edición inglesa se sustituyen los rótulos españoles restantes por su traducción en Libertinus Sans («Descending air», «Suction zone», «Updraught (thermal)», «Inflow», «Converging ambient air»). Guardadas en JPEG sRGB sin EXIF. Sin desviaciones respecto al encargo.

## Qué fallaba en la figura anterior

* Lleva el rótulo «Ascensor», mala traducción de *lift*, y «Inversión térmica (nivel de convergencia)», que no están en el original del Glider Flying Handbook (fig. 9-6) ni los explica el texto.

## Cómo rehacerla

Basta con editar la figura actual y quitar los rótulos «Ascensor» e «Inversión térmica (nivel de convergencia)»; el resto se conserva. Si se rehace, se parte de la fig. 9-6 del Glider Flying Handbook, que es de dominio público, y se rotula en español.

## Prompt

```text
Genera una ilustración didáctica para un manual teórico de piloto de planeador SPL.

Tipo de figura: edición de la imagen adjunta.
Objetivo didáctico: el mismo de la figura actual.
Composición: conserva la composición, los colores y los rótulos de la imagen adjunta, y quita los rótulos «Ascensor» e «Inversión térmica (nivel de convergencia)». No añadas nada.

Estilo: ilustración técnica vectorial plana sobre fondo blanco puro #FFFFFF. Líneas
limpias y uniformes; estructura, ejes y líneas guía en azul navy #003366; etiquetas
en gris oscuro #333333, con tipografía sans-serif legible. Sin sombras realistas,
degradados decorativos, texturas, efectos 3D, fondos fotográficos, marcas de agua,
logotipos ni texto ornamental.

Restricciones: todo el texto debe estar en español y ser breve. Los miles se separan
con punto (10.000 m) y los decimales con coma (−56,5 °C). No inventes cifras,
escalas, símbolos aeronáuticos, procedimientos, logotipos ni detalles técnicos. No
incluyas texto de placeholder, palabras como MOCKUP o ToDo, ni referencias a archivos.
Deja espacio suficiente para que las etiquetas se lean a 9 pt al imprimirse.
```

## Edición inglesa

Los mismos rótulos de la figura, traducidos; ninguno nuevo.
