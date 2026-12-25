---
schema: 1
figura: 03-cap06-frente-ocluido.svg
tipo: diagrama-conceptual
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "FAA, Pilot's Handbook of Aeronautical Knowledge, FAA-H-8083-25C, cap. 12"
    licencia: "dominio público (obra del Gobierno de EE. UU.)"
  - referencia: "OMM, Atlas Internacional de Nubes, ficha del nimbostratus (recursos/fuentes/otras/omm-atlas-nubes-nimbostratus-2026-11-21.html)"
    licencia: "© OMM; se citan datos, no se reproduce la figura"
restricciones:
  - oclusión fría: el aire que llega detrás es más frío que el de delante
  - nimboestrato en el piso medio
  - símbolo de oclusión: línea morada con triángulos y semicírculos alternos del mismo lado
  - sin cabeceras ni rótulos ajenos al texto
revision:
  persona: ""
  fecha: ""
master_editable: tools/figuras/03_meteorologia.py
---

# 03-cap06-frente-ocluido

**Qué enseña.** La estructura vertical de un frente ocluido (oclusión fría). Texto en `cap06-masas-de-aire-y-frentes.qmd`, «La oclusión y el frente estacionario».

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Mismos rótulos y mismo símbolo de
frente. Sigue en `borrador`: falta la revisión técnica final.

## Procedencia actual

El dibujo es el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/03-cap06-frente-ocluido.svg` y lo produce
`tools/figuras/modelos_03.py`. Los textos, las escalas y lo que tiene que ser exacto los pone
`frente_ocluido()`, en `tools/figuras/03_meteorologia.py`, con matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/03_meteorologia.py [--lang en] 03-cap06-frente-ocluido
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Procedencia de la versión anterior

Generada en español (1.344×756 px, PNG sRGB de 8 bits) siguiendo el estilo plano de `03-cap06-frente-frio-estructura.png` y todas las restricciones de esta ficha: oclusión fría con aire muy frío a la izquierda metiéndose bajo el aire fresco de la derecha, aire cálido completamente separado del suelo, nimboestratos en el piso medio con lluvia continua, altoestratos en el medio y cirroestratos en el alto, sin semicírculos rojos ni cabeceras ajenas. Sobre la imagen generada se corrigieron con Pillow los dos semicírculos morados del símbolo frontal para que apunten a la derecha junto con los triángulos (patrón alterno coherente con los otros dos frentes). La versión inglesa conserva exactamente la geometría española y sustituye los rótulos por la lista de «Edición inglesa» en Libertinus Sans mediante Pillow. Sin desviaciones respecto al encargo.

## Qué fallaba antes de diciembre de 2026

* Dibuja el nimboestrato en el piso bajo; va en el medio.
* El rótulo «ALTOESTRATOS» cae en la franja de las nubes altas.
* Sobran los semicírculos rojos sobre el frente frío y la cabecera «TABLA INTEGRAL Y DETALLADA», que es un resto del encargo.

## Cómo se rehízo la versión anterior

Con un generador. Basta una sola sección; si se quiere mostrar también la oclusión cálida, en una segunda banda debajo, con el aire de delante más frío que el de detrás.

## Prompt de la versión anterior

```text
Genera una ilustración didáctica para un manual teórico de piloto de planeador SPL.

Tipo de figura: perfil vertical de una oclusión fría que avanza de izquierda a derecha.
Objetivo didáctico: el frente frío alcanza al cálido y levanta del suelo todo el aire cálido; el aire que llega detrás es más frío que el que había delante.
Composición: suelo a lo largo de toda la figura. A la izquierda, aire muy frío azul en cuña. A la derecha, aire fresco azul más claro. La cuña de la izquierda empuja por debajo a la de la derecha. El aire cálido rosado queda separado del suelo, como una lengua elevada entre las dos masas frías. Nubosidad sobre la zona de contacto: nimboestrato con lluvia en el piso medio y algún cumulonimbo embebido; altoestratos y cirroestratos más arriba, delante. En el suelo, donde se tocan las dos masas frías, el símbolo de oclusión: línea morada con triángulos y semicírculos alternos, los dos del mismo lado, apuntando a la derecha. Flecha navy «Avance».
Etiquetas visibles exactas: «Aire frío», «Aire fresco», «Aire cálido elevado», «Frente ocluido (oclusión fría)», «Avance», «Nimboestratos (Ns)», «Altoestratos (As)», «Cirroestratos (Cs)», «Lluvia continua y techos bajos».
Datos técnicos verificados: en la oclusión fría el aire de detrás es más frío que el de delante; en la cálida, al revés (FAA PHAK, cap. 12). El nimboestrato está casi siempre en el piso medio (OMM).

Estilo: ilustración técnica vectorial plana sobre fondo blanco puro #FFFFFF. Líneas
limpias y uniformes; estructura, ejes y líneas guía en azul navy #003366; etiquetas
en gris oscuro #333333, con tipografía sans-serif legible. Sin sombras realistas,
degradados decorativos, texturas, efectos 3D, fondos fotográficos, marcas de agua,
logotipos ni texto ornamental.

Restricciones: todo el texto debe estar en español y ser breve. Los miles se separan
con punto (10.000 m) y los decimales con coma (−56,5 °C). No inventes cifras,
escalas, símbolos aeronáuticos, procedimientos, logotipos ni detalles técnicos. No
incluyas texto de placeholder, palabras como MOCKUP o ToDo, ni referencias a archivos.
Deja espacio suficiente para que las etiquetas se lean a 9 pt al imprimirse.
```

## Edición inglesa de la versión anterior

«Cold air», «Cool air», «Lifted warm air», «Occluded front (cold occlusion)», «Direction of movement», «Nimbostratus (Ns)», «Altostratus (As)», «Cirrostratus (Cs)», «Continuous rain and low ceilings».
