---
schema: 1
figura: 04-cap02-puntos-notificacion.png
tipo: carta-oficial
estado: revision-tecnica
fecha: "2026-12-12"
herramienta:
  nombre: "pdftoppm + Pillow sobre PDF oficial ENAIRE"
  version: ""
fuentes:
  - referencia: "ENAIRE, AIP España AD 2-LESA VAC 1 (recursos/fuentes/aip/aip-espana-AD_2_LESA_VAC_1_en.pdf)"
    licencia: "documentación oficial / contenido propio del manual"
hallazgo: "TEC-01"
revision:
  persona: ""
  fecha: ""
master_editable: ""
---

# 04-cap02-puntos-notificacion

**Qué enseña.** Localización de puntos de notificación visual VFR (N, S, E, W) y pasillos de entrada/salida en un CTR (`cap02-comunicaciones-vfr.qmd`).

**Estado.** Sustituida en ES y EN por recorte directo en PNG de la carta oficial `AD 2-LESA VAC 1.1` (ENAIRE, WEF 04-SEP-25, AIRAC AMDT 08/25), con círculos rojos (`#CC0000`) sobre los cinco puntos de notificación visual (`N`, `N-1`, `S`, `E`, `E-1`), sin pasar por IA. Pendiente de visto bueno visual final.

## Qué falla en la figura original

* Carta VAC falsificada por IA con límites imposibles (`CTE SALAMANCA SFC-FL500` frente al real `CTR SFC-FL100`; `ATZ 3800 ft AGL` frente a `3000 ft HGT`).
* Rumbos imposibles (`910°`, `281°` apuntando al ESE, `1013` en ruta) y rótulos corruptos (`NAT A11`, `LESTLA`, escala `0-5-250.000-10 Km`, topónimos inventados).

## Prompt / Especificación

```text
Genera una ilustración didáctica para un manual teórico de piloto de planeador SPL.

Sustituir preferiblemente por recorte oficial limpio y anotado de ENAIRE AD 2-LESA VAC 1 (citando fuente, AIRAC y aviso «Sólo uso didáctico — no apta para navegación»), o bien esquema vectorial plano de un CTR genérico con pista, ATZ interior, límites CTR reales (SFC–FL100), puntos de notificación N (November), S (Sierra), E (Echo) y W (Whiskey) sobre referencias de terreno claras, y pasillos VFR con rumbos coherentes.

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

## Edición inglesa

Localise callouts and legend: «Control Zone (CTR)», «Visual reporting points (N, S, E, W)», «VFR arrival/departure corridors», «For training only — not for navigation».
