---
schema: 1
figura: 04-cap02-frecuencia-correcta.jpg
tipo: diagrama-operativo
estado: marcado-corregir
fecha: "2026-12-12"
herramienta:
  nombre: "ilustración vectorial o generador revisado"
  version: ""
fuentes:
  - referencia: "cap01:116-123, cap02:38-64, cap07:69-70"
    licencia: "documentación oficial / contenido propio del manual"
hallazgo: "TEC-03"
revision:
  persona: ""
  fecha: ""
master_editable: ""
---

# 04-cap02-frecuencia-correcta

**Qué enseña.** Cómo escuchar la frecuencia del aeródromo 10 minutos antes permite reconstruir mentalmente la pista en uso, el viento y la secuencia de tráfico en circuito (`cap02-comunicaciones-vfr.qmd`).

**Estado.** Marcada con `.corregir` en ES y EN (fase 2, #83 / #90). Pendiente de rehacer en Lote 1.

## Qué falla en la figura original

* Muestra `123.45` (2 decimales, frecuencia aire-aire) en vez de una frecuencia de campo no controlado a 3 decimales (`123,500` o `123,400`).
* Geometría del circuito pista 27 incoherente: tráficos en final y despegue volando en sentido contrario y planeador puro ascendiendo sin remolcador.
* Indicativos no reglamentarios (`VELERO ALFA/BRAVO/CHARLIE/DELTA`) en lugar de matrículas `EC-…`.

## Prompt / Especificación

```text
Genera una ilustración didáctica para un manual teórico de piloto de planeador SPL.

Tipo de figura: diagrama operativo en vista cenital con inserto de radio.
Objetivo didáctico: escucha previa en frecuencia antes de llegar al circuito de un aeródromo no controlado.
Composición: inserto de radio VHF sintonizada en `123.500` (3 decimales) con línea temporal de 4 eventos numerados (1–4) escuchados por el planeador `EC-DPE` en aproximación desde 10 millas. Vista cenital limpia de pista `27` con circuito estándar a izquierdas coherente: (1) remolque (avión remolcador + velero con cable) despegando en sentido pista 27, (2) velero `EC-ABC` en viento en cola izquierda 27, (3) velero `EC-FGH` en base izquierda 27, (4) velero `EC-JKL` en final pista 27 alineado con el eje.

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

«123.500 MHz», «Left-hand circuit RWY 27», «1. Aerotow departing RWY 27», «2. Downwind RWY 27», «3. Base RWY 27», «4. Final RWY 27», «Approaching glider EC-DPE (listening 10 min out)».
