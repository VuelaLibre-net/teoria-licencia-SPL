---
schema: 1
figura: 01-cap01-libertades-chicago.svg
tipo: diagrama-conceptual
estado: borrador
fecha: '2026-12-24'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "OACI, Doc 7300/9, Convenio sobre Aviación Civil Internacional, y acuerdos anejos de tránsito y de transporte (recursos/fuentes/oaci/oaci-doc-7300-9-convenio-chicago.pdf)"
    licencia: "cita y referencia"
restricciones:
  - el azul es siempre el país de la aeronave; el gris, siempre un país extranjero
  - sin logotipos ni libreas de aerolíneas reales
  - texto visible en español, breve
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/01_derecho_aereo.py
---

# 01-cap01-libertades-chicago

**Qué enseña.** Las cinco primeras libertades del aire, de los acuerdos anejos al Convenio de
Chicago. Texto en `cap01-derecho-internacional-convenios-acuerdos-y-organizaciones.qmd`, «El origen
de las normas: Convenio de Chicago y OACI».

**Estado.** Redibujada el 24 de diciembre de 2026 en SVG, en ES y EN. Desaparece la línea final que
atribuía las libertades al Convenio: se definieron en acuerdos anejos. El pie cambia igual. La
flecha 1 cruza el país extranjero hacia un tercero y la escala técnica muestra la frontera. Sigue en
`borrador`: falta la revisión técnica final.

## Procedencia actual

Dibujada con matplotlib 3.10.9 por `libertades_aire()`, en `tools/figuras/01_derecho_aereo.py`, que
es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/01_derecho_aereo.py [--lang en] 01-cap01-libertades-chicago
```

Sigue el «Estilo pictográfico (libro 01)» de `GUIA_ILUSTRACIONES.md`. El modelo visual es una
propuesta de Ramón hecha con Gemini en diciembre de 2026: sirvió de referencia de estilo y no se ha
copiado ningún trazo. SVG insertado con `width="100%"`.

## Procedencia de la versión anterior

Generada con ChatGPT (chatgpt.com) el 20-11-2026 con el prompt de esta ficha y la figura anterior adjunta, sin retoques posteriores.
La edición inglesa es la española aceptada, editada en la misma herramienta para sustituir
sólo los rótulos por los de «Edición inglesa». La figura anterior no tenía la procedencia
documentada.

## Qué fallaba en la figura anterior

* En la quinta libertad, el país azul (el de la aeronave, como en las otras cuatro) se rotula «país
  extranjero A». Debe ser «país de origen».
* La quinta libertad no destaca el tramo que la define: el tráfico entre los dos países extranjeros,
  en un vuelo que sale del país de origen o acaba en él.
* El título dice «5 libertades… Convenio de Chicago»; el texto explica que hoy se reconocen nueve y
  que Chicago definió las cinco primeras.

## Prompt de la versión anterior

Se adjunta la figura actual y se pide conservar la composición: cinco bandas numeradas, una por
libertad.

```text
Genera una ilustración didáctica para un manual teórico de piloto de planeador SPL, a partir de la imagen adjunta.

Tipo de figura: diagrama conceptual en cinco bandas horizontales numeradas del 1 al 5.
Objetivo didáctico: distinguir las cinco primeras libertades del aire. Regla de color fija en las cinco bandas: el país de la aeronave es siempre azul y lleva el rótulo «País de origen»; los demás países son siempre grises y llevan «País extranjero».
Composición: cinco bandas horizontales numeradas del 1 al 5. En la banda 1 (sobrevuelo sin aterrizar), el avión sale del país de origen (azul), cruza por completo un país extranjero intermedio (gris) sin aterrizar y continúa hacia un tercer país. En la banda 2 (escala técnica), se ven claramente la frontera entre el país de origen (azul) y el país extranjero (gris) donde hace escala técnica antes de proseguir. En las bandas 3 y 4 conserva la composición clara entre país de origen (azul) y país extranjero (gris). En la banda 5, tres países en fila: a la izquierda el azul «País de origen (A)», en el centro el gris «País extranjero (B)» y a la derecha el gris «País extranjero (C)». Un avión vuela de A a B y luego de B a C. El tramo de B a C, que es el que concede la quinta libertad, va en trazo más grueso y con un corchete debajo: «Pasajeros y carga entre B y C».
Etiquetas visibles exactas: título «Las cinco primeras libertades del aire». Banda 1 «Sobrevolar sin aterrizar»; banda 2 «Escala técnica, sin fines comerciales»; banda 3 «Transporte del país de origen a un país extranjero»; banda 4 «Transporte de un país extranjero al país de origen»; banda 5 «Transporte entre dos países extranjeros, en un vuelo que empieza o acaba en el país de origen». Países: «País de origen (A)», «País extranjero (B)», «País extranjero (C)».

Estilo: ilustración técnica vectorial plana sobre fondo blanco puro #FFFFFF. Líneas
limpias y uniformes; estructura, ejes y líneas guía en azul navy #003366; etiquetas
en gris oscuro #333333, con tipografía sans-serif legible. Sin sombras realistas,
degradados decorativos, texturas, efectos 3D, fondos fotográficos, marcas de agua,
logotipos ni texto ornamental. No dependas solo del color: el azul y el gris llevan
además su rótulo.

Restricciones: todo el texto debe estar en español y ser breve. No inventes cifras,
escalas, símbolos aeronáuticos, procedimientos, logotipos ni detalles técnicos. Aviones
genéricos, sin librea de ninguna aerolínea. No incluyas texto de placeholder, palabras
como MOCKUP o ToDo, ni referencias a archivos. Entrega una composición vertical, con
espacio suficiente para que las etiquetas se lean a 9 pt al imprimirse.
```

## Edición inglesa

Se edita la figura española nueva cambiando sólo los rótulos: «The first five freedoms of the air»,
«Overfly without landing», «Technical stop, for non-traffic purposes», «Carriage from the home
country to a foreign country», «Carriage from a foreign country to the home country», «Carriage
between two foreign countries, on a flight that starts or ends in the home country», «Home country
(A)», «Foreign country (B)», «Foreign country (C)», «Passengers and cargo between B and C».


## Sustitución del 2026-12-15

Imagen importada en el taller; pendiente de revisión técnica. Herramienta anterior: ChatGPT (chatgpt.com).
