---
schema: 1
figura: 04-cap02-frecuencia-correcta.svg
tipo: diagrama-operativo
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "cap01:116-123, cap02:38-64, cap07:69-70"
    licencia: "documentación oficial / contenido propio del manual"
hallazgo: "TEC-03"
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/04_comunicaciones.py
---

# 04-cap02-frecuencia-correcta

**Qué enseña.** Cómo escuchar la frecuencia del aeródromo 10 minutos antes permite reconstruir mentalmente la pista en uso, el viento y la secuencia de tráfico en circuito (`cap02-comunicaciones-vfr.qmd`).

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Mismas llamadas y misma geometría
del circuito. Los bocadillos y la franja inferior son mayores, para llegar a 9 pt, y la pista la
dibuja el código, con el 27 en su umbral. Sigue en `borrador`: falta la revisión técnica final.

## Procedencia actual

El dibujo es el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/04-cap02-frecuencia-correcta.svg` y lo
produce `tools/figuras/modelos_04.py`. Los textos, los relojes, las pantallas y lo que tiene que ser
exacto los pone `frecuencia_correcta()`, en `tools/figuras/04_comunicaciones.py`, con matplotlib
3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/04_comunicaciones.py [--lang en] 04-cap02-frecuencia-correcta
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Qué fallaba antes de diciembre de 2026

* Muestra `123.45` (2 decimales, frecuencia aire-aire) en vez de una frecuencia de campo no controlado a 3 decimales (`123,500` o `123,400`).
* Geometría del circuito pista 27 incoherente: tráficos en final y despegue volando en sentido contrario y planeador puro ascendiendo sin remolcador.
* Indicativos no reglamentarios (`VELERO ALFA/BRAVO/CHARLIE/DELTA`) en lugar de matrículas `EC-…`.

## Prompt de la versión anterior

```text
Genera una ilustración didáctica para un manual teórico de piloto de planeador SPL.

Tipo de figura: ilustración editorial técnica en perspectiva desde la cabina de un planeador acercándose al aeródromo.
Objetivo didáctico: escucha previa en frecuencia antes de llegar al circuito de un aeródromo no controlado.
Composición: vista subjetiva sobre el hombro izquierdo del piloto dentro de la cabina de un planeador (`EC-DPE`, sin hélice ni palancas de motor) mirando por la cúpula transparente hacia un aeródromo no controlado a media distancia. En primer plano abajo, panel minimalista de planeador con radio VHF nítida sintonizada en `123.500` (3 decimales), indicador `RX` verde encendido y botones limpios `STBY` y `SQL` (instrumentos vecinos minimalistas sin cifras borrosas). Por delante, pista orientada de derecha a izquierda con umbral `27` a la derecha (despegues y aterrizajes hacia la izquierda), manga de viento hinchada hacia la derecha (viento de cara `260° / 10 kt`) y circuito a izquierdas (sentido antihorario) por el lado cercano con 3 tráficos de alas muy largas y estrechas de planeador y sus bocadillos de radio: (1) remolque (avión remolcador + cable tenso + velero) ascendiendo hacia la izquierda en eje pista 27 («Remolque despegando, pista 27.»); (2) velero `EC-ABC` volando de izquierda a derecha en viento en cola izquierda («Velero EC-ABC, viento en cola izquierda, pista 27.»); (3) velero `EC-JKL` alineado desde la derecha hacia la cabecera `27` («Velero EC-JKL, final pista 27, viento 260° / 10 kt.»). Franja inferior sobria con tres bloques planos: Pista en uso (27), Viento (260° / 10 kt) y Densidad de tráfico.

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

«123.500», «RX», «Aerotow departing, runway 27.», «Glider EC-ABC, left downwind, runway 27.», «Glider EC-JKL, final runway 27, wind 260° / 10 kt.», «RUNWAY IN USE: 27», «Calls tell you which runway is active.», «WIND: 260° / 10 kt», «Confirmed by radio and windsock.», «TRAFFIC DENSITY», «Aerotow and circuit before you arrive.».
