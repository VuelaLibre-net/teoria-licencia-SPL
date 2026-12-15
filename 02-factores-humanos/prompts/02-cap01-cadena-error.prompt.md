---
schema: 1
figura: 02-cap01-cadena-error.jpg
tipo: diagrama-conceptual
estado: borrador
fecha: '2026-12-15'
herramienta:
  nombre: Importación local
  version: ''
fuentes:
  - referencia: "OACI, Doc 9683, § 2.4.3 (fallos activos y latentes)"
    licencia: "cita y referencia"
restricciones:
  - sin logotipos, marcas ni reproducción de documentos oficiales
  - texto visible en español, breve
  - sin personas reconocibles
revision:
  persona: ''
  fecha: ''
master_editable: ""
---

# 02-cap01-cadena-error

**Qué enseña.** La cadena del error durante el montaje del planeador, y que basta con romper
un eslabón —la lista de chequeo descubre el fallo y el piloto rechaza el vuelo— para evitar el
accidente. Texto en `cap01-factores-humanos-conceptos-basicos.qmd`, sección «Prevención y
mitigación del error».

**Estado.** Sustituida el 9 de octubre de 2026 (issue #60) por una versión generada con el encargo
de esta ficha. La auditoría de diciembre de 2026 (COH-01) encontró un error en esa versión, y desde
el 13 de diciembre de 2026 vuelve a llevar la clase `.corregir` y la nota *(CORREGIR: …)* en el
pie, en las dos ediciones. La rehace Ramón con el prompt de abajo, ya corregido.

## Qué falla en la figura actual (auditoría de diciembre de 2026, COH-01)

* En la lista de chequeo, el renglón «Pernos de las alas asegurados» lleva una **casilla con un
  visto verde**, que significa comprobación superada. Contradice el error activo que la figura
  quiere enseñar («perno principal sin asegurar»): la lista detecta el fallo justo porque esa
  comprobación **no** se supera. Debe llevar una marca de fallo: un aspa roja (#CC0000) o la
  casilla vacía con el aviso «¡Sin asegurar!».

## Procedencia

Generada con ChatGPT (chatgpt.com) el 09-10-2026 con el prompt de esta ficha, sin retoques
posteriores. La figura anterior no tenía la procedencia documentada.

## Qué fallaba en la figura anterior

* Rotula «ERROR LATENTE (Falta de atención en el montaje)». Según el texto y la OACI, un despiste
  del propio piloto es un error activo; latente es una condición previa del sistema, como una
  instrucción de montaje deficiente o una lista de chequeo inadecuada.
* La lista de chequeo dibujada tiene texto sin sentido («Vortigenerizador», «Pernos de ale.»
  repetido, «Consígnas»).
* Los eslabones «Siguiente paso» y «Fallo inminente» no dicen nada que el alumno pueda reconocer.

## Prompt para rehacerla

```text
Genera una ilustración didáctica para un manual teórico de piloto de planeador SPL.

Tipo de figura: diagrama conceptual.
Objetivo didáctico: que el accidente es la suma de eslabones —una condición latente, unas condiciones previas, una decisión errónea y un error activo— y que romper uno solo salva el vuelo.
Composición: una cadena horizontal de cinco eslabones, de izquierda a derecha, cada uno con su rótulo y un ejemplo breve. Unas tenazas cortan el cuarto eslabón; tras el corte, el último eslabón («Accidente») aparece separado y atenuado. Debajo del corte, una lista de chequeo con casillas y líneas sin texto legible, salvo un único renglón señalado como fallo: «Pernos de las alas asegurados», con la casilla marcada con un aspa roja #CC0000 —nunca un visto ni el color verde— y el aviso «¡Sin asegurar!» junto a ella. Un recuadro final con la regla de oro.
Etiquetas visibles exactas: «Error latente: instrucciones de montaje incompletas», «Condiciones previas: fatiga, prisa, ansiedad», «Decisión errónea: montar deprisa», «Error activo: perno principal sin asegurar», «Accidente», «La lista de chequeo lo detecta», «¡Sin asegurar!», «Vuelo rechazado». Regla de oro: «Romper un solo eslabón salva el vuelo». Título: «La cadena del error».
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

## Edición inglesa

`en/02-human-performance/imagenes/` lleva desde el 20 de octubre de 2026 la figura española con los
textos traducidos al inglés, editada con ChatGPT a partir de ella (issue #60); la traducción sigue
`en/terminologia.yml`. Mientras tanto lleva la clase `.corregir` y *(FIX: …)* en el pie inglés; la nueva versión
española se traduce igual, con «Not secured!» en el aviso.


## Sustitución del 2026-12-15

Imagen importada en el taller; pendiente de revisión técnica. Herramienta anterior: ChatGPT (chatgpt.com).
