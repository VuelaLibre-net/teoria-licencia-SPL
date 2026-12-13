---
schema: 1
figura: 04-cap02-cambio-frecuencia.jpg
tipo: diagrama-operativo
estado: revisada
fecha: "2026-12-13"
herramienta:
  nombre: "edición o ilustración vectorial"
  version: ""
fuentes:
  - referencia: "cap02:246-251"
    licencia: "documentación oficial / contenido propio del manual"
hallazgo: "TEC-05"
revision:
  persona: "Ramón"
  fecha: "2026-12-13"
master_editable: ""
---

# 04-cap02-cambio-frecuencia

**Qué enseña.** Transición ordenada entre dependencias (pedir permiso bajo ATC, avisar en FIS y colacionar la nueva frecuencia antes de cambiar el dial).

**Estado.** Revisada y aceptada en ES (sin cambios relevantes necesarios) y sustituida en EN (Lote 2, #83 / #90); retirada la marca `.corregir`.

## Qué falla en la figura original

* Contiene texto de plantilla sin rellenar `[123.500 / la que corresponda en la zona]`.
* Guion impropio en `auto-información` (debe ser `autoinformación`).

## Prompt / Especificación

```text
Genera una ilustración didáctica para un manual teórico de piloto de planeador SPL.

Editar o rehacer el esquema de transición entre dependencias sustituyendo los corchetes de plantilla por una frecuencia concreta (`123,500`) y corrigiendo `auto-información` → `autoinformación`, manteniendo el indicativo `EC-DPE`.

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

Localise labels to English: «Request frequency change (ATC)», «Report leaving frequency (FIS)», «Read back 123.500 before switching», «Blind broadcast on 123.500».
