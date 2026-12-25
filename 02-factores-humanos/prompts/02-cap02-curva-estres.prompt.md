---
schema: 1
figura: 02-cap02-curva-estres.svg
tipo: grafico-cualitativo
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "Yerkes, R. M. y Dodson, J. D. (1908). «The relation of strength of stimulus to rapidity of habit-formation». *Journal of Comparative Neurology and Psychology*, 18, 459-482"
    licencia: "cita y referencia"
restricciones:
  - sin logotipos, marcas ni reproducción de documentos oficiales
  - texto visible en español, breve
  - sin personas reconocibles
revision:
  persona: ""
  fecha: ""
master_editable: tools/figuras/02_factores_humanos.py
---

# 02-cap02-curva-estres

**Qué enseña.** La curva de U invertida entre el nivel de activación y el rendimiento: poca
activación da un piloto apático, demasiada uno bloqueado, y el máximo está en el punto medio.
Texto en `cap02-fisiologia-aeronautica-basica-y-mantenimiento-de-salud.qmd`, «Estrés fisiológico y
sus efectos», que separa este marco del síndrome general de adaptación de Selye.

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Mismas tres zonas y mismos
rótulos. Es una curva cualitativa, sin escala. Sigue en `borrador`: falta la revisión técnica final.

## Procedencia actual

El dibujo es el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/02-cap02-curva-estres.svg` y lo produce
`tools/figuras/modelos_02.py`. Los textos, cajas, escalas y agujas los pone `curva_estres()`, en
`tools/figuras/02_factores_humanos.py`, con matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/02_factores_humanos.py [--lang en] 02-cap02-curva-estres
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Procedencia de la versión anterior

Generada con ChatGPT (chatgpt.com) el 09-10-2026 y regenerada el 20-10-2026 con el prompt de esta
ficha, sin retoques posteriores. La figura anterior no tenía la procedencia documentada.

## Qué fallaba en la figura anterior

* La rama derecha rotula «Agotamiento y Pánico». El agotamiento es la tercera fase del síndrome de
  Selye, un efecto de la duración del estrés, no de su intensidad. La rama derecha es la
  sobreactivación: ansiedad, pánico.
* El eje horizontal se llama «Nivel de Estrés»; el pie y el texto hablan de nivel de activación.
* El degradado arcoíris es decorativo, y el color es la única señal de las zonas.

## Cómo se rehízo la versión anterior

Mejor por código, como las figuras de los libros 07 y 09 (`tools/figuras/`), aunque no lleve
cifras: la curva es cualitativa, sin escala, y lo que importa es que los tres rótulos caigan en su
sitio. Si se usa un generador, este es el encargo:

```text
Genera una ilustración didáctica para un manual teórico de piloto de planeador SPL.

Tipo de figura: gráfico cualitativo (curva de U invertida, sin escalas numéricas).
Objetivo didáctico: que hay un nivel óptimo de activación y que pasarse de él degrada el rendimiento tanto como quedarse corto.
Composición: ejes con flecha, sin cuadrícula ni números. Curva de U invertida simétrica en azul navy. Tres zonas sombreadas en tonos planos y separadas por líneas verticales discontinuas: izquierda, cima (verde #2E7D32) y derecha (ámbar #B26A00). Cada zona con su rótulo.
Etiquetas visibles exactas: eje X «Nivel de activación», eje Y «Rendimiento», izquierda «Infraactivación (apatía, distracción)», cima «Activación óptima (alerta)», derecha «Sobreactivación (ansiedad, pánico)». Título: «Curva de Yerkes-Dodson».
Datos técnicos verificados: no aplica.

Estilo: ilustración técnica vectorial plana sobre fondo blanco puro #FFFFFF. Líneas
limpias y uniformes; estructura, ejes y líneas guía en azul navy #003366; etiquetas
en gris oscuro #333333, con tipografía sans-serif legible. Sin sombras realistas,
degradados decorativos, texturas, efectos 3D, fondos fotográficos, marcas de agua,
logotipos ni texto ornamental. Las zonas seguras usan verde #2E7D32 y un estado de
atención usa ámbar #B26A00. Todo el texto va en gris #333333. No dependas solo del
color: añade etiquetas, tipos de línea o formas distintivas.

Restricciones: todo el texto debe estar en español y ser breve. No inventes cifras,
escalas, símbolos aeronáuticos, procedimientos, logotipos ni detalles técnicos. No
incluyas texto de placeholder, palabras como MOCKUP o ToDo, ni referencias a archivos.
Entrega una composición apaisada, con espacio suficiente para que las etiquetas se
lean a 9 pt al imprimirse.
```

## Edición inglesa de la versión anterior

`en/02-human-performance/imagenes/` lleva desde el 20 de octubre de 2026 la figura española con los
textos traducidos al inglés, editada con ChatGPT a partir de ella (issue #60); la traducción sigue
`en/terminologia.yml`. Quedó en español «Máximo rendimiento»; el 20 de noviembre de 2026 se
regenera con ChatGPT pidiendo sólo ese cambio («Peak performance») y se quitan la clase
`.corregir` y la marca *(FIX: …)* del pie inglés.
