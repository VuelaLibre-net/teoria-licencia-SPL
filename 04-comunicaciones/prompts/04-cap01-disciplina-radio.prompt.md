---
schema: 1
figura: 04-cap01-disciplina-radio.jpg
tipo: diagrama-operativo
estado: revisada
fecha: "2026-12-13"
herramienta:
  nombre: "ilustración vectorial"
  version: ""
fuentes:
  - referencia: "cap01:59,105, cap03:133-135"
    licencia: "documentación oficial / contenido propio del manual"
hallazgo: "TEC-05"
revision:
  persona: "Ramón"
  fecha: "2026-12-13"
master_editable: ""
---

# 04-cap01-disciplina-radio

**Qué enseña.** Uso correcto del PTT (pulsar, contar uno, hablar, soltar y verificar que se apaga TX) y posición lateral del micrófono a ~1 cm de la comisura (`cap01` y `cap03`).

**Estado.** Revisada y aceptada en ES (sin cambios relevantes necesarios) y sustituida en EN (Lote 2, #83 / #90); retirada la marca `.corregir`.

## Qué falla en la figura original

* Rótulos IA corruptos en la radio (`OPR/IMP SOL`, `PUSH SOL`, `SOL` en lugar de `SQL`).
* Micrófono dibujado de frente a la boca en lugar de ligeramente ladeado en la comisura (`cap03:134`).

## Prompt / Especificación

```text
Genera una ilustración didáctica para un manual teórico de piloto de planeador SPL.

Tipo de figura: secuencia didáctica de 3 viñetas planas.
Composición: (1) mano pulsando botón PTT en la palanca de mando («Pulsa PTT y cuenta uno»); (2) perfil de piloto con micrófono de perilla colocado a ~1 cm junto a la comisura lateral de los labios sin tocarlos («Habla a volumen normal, micrófono ladeado»); (3) radio de panel limpia (`123.500`, `STBY`, `SQL`, indicador `TX` apagado) («Suelta el PTT y comprueba que TX se apaga»).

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

«1. Press PTT and count one», «2. Normal volume, mic to the side (~1 cm)», «3. Release PTT and check TX goes out».
