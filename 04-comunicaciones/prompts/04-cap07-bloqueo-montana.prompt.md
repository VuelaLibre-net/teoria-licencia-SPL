---
schema: 1
figura: 04-cap07-bloqueo-montana.jpg
tipo: diagrama-tecnico
estado: sustituida
fecha: "2026-12-13"
herramienta:
  nombre: "ilustración vectorial o matplotlib"
  version: ""
fuentes:
  - referencia: "cap07:9-13,46-57"
    licencia: "documentación oficial / contenido propio del manual"
hallazgo: "TEC-04"
revision:
  persona: "Ramón"
  fecha: "2026-12-13"
master_editable: ""
---

# 04-cap07-bloqueo-montana

**Qué enseña.** Propagación estrictamente rectilínea de las ondas VHF, bloqueo orográfico detrás de una sierra y relé aéreo mediante dos segmentos rectos a través de una aeronave puente (`cap07`).

**Estado.** Sustituida en ES y EN (Lote 1, #83 / #90); retirada la marca `.corregir`.

## Qué falla en la figura original

* Dibuja ondas VHF como arcos curvos que rodean la cima, contradiciendo la propagación en línea recta.
* Añade dos antenas flotando en el aire, acota la torre de control en `800 m`, rotula `SE BLO` en el planeador e inventa `122.5 / 130.0 MHz`.

## Prompt / Especificación

```text
Genera una ilustración didáctica para un manual teórico de piloto de planeador SPL.

Tipo de figura: perfil transversal técnico de propagación radioeléctrica.
Objetivo didáctico: bloqueo orográfico VHF y estación puente (relé aéreo).
Composición: perfil limpio de una sierra entre un valle (izquierda, planeador `EC-DPE` volando por debajo de la cresta) y una llanura (derecha, estación terrestre / torre FIS). Línea recta roja discontinua desde el planeador hacia la estación terrestre, cortada bruscamente con una X roja contra la ladera («Enlace directo bloqueado por la montaña»). Arriba, a mayor altitud y con línea de mira despejada hacia ambos lados, una aeronave puente (otro planeador alto o avión en ruta) unida por DOS segmentos rectos azules: planeador → aeronave puente → estación terrestre («Relé aéreo en línea recta»). Sin antenas flotantes, sin cota en la torre ni frecuencias inventadas.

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

«Direct VHF link blocked by terrain (line of sight)», «Relay aircraft (high altitude)», «Straight-line VHF relay», «Glider EC-DPE in valley», «Ground station / FIS».
