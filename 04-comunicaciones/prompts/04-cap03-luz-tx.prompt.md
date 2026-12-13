---
schema: 1
figura: 04-cap03-luz-tx.jpg
tipo: diagrama-operativo
estado: revisada
fecha: "2026-12-13"
herramienta:
  nombre: "edición o ilustración vectorial"
  version: ""
fuentes:
  - referencia: "cap03:110-112"
    licencia: "documentación oficial / contenido propio del manual"
hallazgo: "TEC-05"
revision:
  persona: "Ramón"
  fecha: "2026-12-13"
master_editable: ""
---

# 04-cap03-luz-tx

**Qué enseña.** Comprobación visual del indicador `TX` apagado tras soltar el PTT para detectar un micrófono bloqueado (`cap03`).

**Estado.** Revisada y aceptada en ES (sin cambios relevantes necesarios) y sustituida en EN (Lote 2, #83 / #90); retirada la marca `.corregir`.

## Qué falla en la figura original

* Diales corruptos en el anemómetro (`0, 50, 100, 150, 150, 250`) y altímetro (`2, 3, 4, 3, 3, 5`).
* Texto incrustado en tratamiento de *usted* (`Suelte… verifique`) frente al tuteo del libro.

## Prompt / Especificación

```text
Genera una ilustración didáctica para un manual teórico de piloto de planeador SPL.

Tipo de figura: detalle limpio de panel de planeador.
Composición: panel minimalista centrado en la radio VHF (`123.500` activa, `122.600` standby) mostrando la comparación «Pulsando PTT → indicador TX encendido» vs. «Al soltar PTT → comprueba que TX se apaga». Si aparecen instrumentos vecinos (anemómetro, altímetro), sus escalas deben ser exactas y legibles sin cifras repetidas. Todo en tuteo.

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

«PTT pressed → TX on», «Release PTT → check TX is off (no stuck mic)».
