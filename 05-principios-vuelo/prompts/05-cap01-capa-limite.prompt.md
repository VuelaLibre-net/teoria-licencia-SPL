---
schema: 1
figura: 05-cap01-capa-limite.svg
tipo: diagrama-conceptual
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "FAA, Pilot's Handbook of Aeronautical Knowledge, FAA-H-8083-25C, 2023 (recursos/fuentes/faa/faa-h-8083-25c-phak-2023.pdf), cap. 5, «Boundary Layer», p. 5-46, figura 5-66"
    licencia: "dominio público (obra del Gobierno de EE. UU.)"
restricciones:
  - cada lupa apunta a la zona que describe
  - en el panel de pérdida, el ángulo de ataque se ve elevado respecto al flujo incidente
  - texto visible en español, sin anglicismos entre paréntesis
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/05_principios_vuelo.py
---

# 05-cap01-capa-limite

**Qué enseña.** La capa límite empieza laminar y pasa a turbulenta; la suciedad adelanta la transición, y con ángulo de ataque alto el flujo se separa y llega la pérdida. Texto en `cap01-aerodinamica-flujo-de-aire.qmd`, «La capa límite».

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Se quita el título, que repetía
el pie. Los dos perfiles de velocidad los dibuja el código: parábola en la laminar y ley de 1/7 en
la turbulenta. Sigue en `borrador`: falta la revisión técnica final.

## Procedencia actual

El dibujo es el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/05-cap01-capa-limite.svg` y lo produce
`tools/figuras/modelos_05.py`. Los textos, las fuerzas, las cotas y lo que tiene que ser exacto los
pone `capa_limite()`, en `tools/figuras/05_principios_vuelo.py`, con matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/05_principios_vuelo.py [--lang en] 05-cap01-capa-limite
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Procedencia de la versión anterior

La figura actual entró en la migración a Quarto del 15 de julio de 2026 sin procedencia documentada. Por su estilo, parece generada con IA.

## Qué fallaba antes de diciembre de 2026

* En el panel izquierdo, las lupas «CAPA LÍMITE LAMINAR» y «Efecto de la suciedad» apuntan al
  **mismo mosquito** del borde de ataque, y la tercera, «Superficie limpia», no apunta a nada y
  repite la primera.
* En el panel de pérdida, el flujo incidente entra casi paralelo a la cuerda: el ángulo de ataque
  alto, que es lo que provoca la separación, no se ve.
* Rótulos con anglicismos («(drag)», «(STALL)» dos veces) y exagerados («PÉRDIDA MASIVA DE
  SUSTENTACIÓN», «caos y vórtices»).

## Cómo se pidió rehacerla

Conservar los dos paneles. En el izquierdo, tres lupas con su línea indicadora: la laminar a la
parte delantera limpia del extradós; la de la suciedad, al insecto del borde de ataque; la tercera
pasa a ser la capa límite turbulenta, en la mitad trasera. En el derecho, flujo incidente
horizontal y perfil con el morro claramente levantado (unos 18–20°), con la separación desde el
tercio trasero del extradós.

## Prompt de la versión anterior

```text
Genera una ilustración didáctica para un manual teórico de piloto de planeador SPL, a partir de la imagen adjunta.

Tipo de figura: diagrama conceptual en dos paneles lado a lado sobre un perfil alar.
Objetivo didáctico: la capa límite es laminar en la parte delantera de un ala limpia y pasa a turbulenta en el punto de transición; un insecto o la suciedad en el borde de ataque adelanta esa transición; con un ángulo de ataque alto, el flujo se separa del extradós y llega la pérdida.
Composición: conserva el perfil, el punto de transición y el flujo del panel izquierdo. Tres lupas debajo, cada una con su línea indicadora hacia su zona: la primera a la parte delantera limpia del extradós (flujo ordenado en capas), la segunda al insecto aplastado en el borde de ataque (flujo que se vuelve irregular justo detrás), la tercera a la mitad trasera del extradós (remolinos de la capa turbulenta). En el panel derecho, flechas de flujo incidente horizontales y el perfil girado con el morro arriba unos 18-20°, de modo que el ángulo entre la cuerda y el flujo se vea grande; el flujo se despega del extradós desde el tercio trasero y forma una estela ancha de remolinos detrás.
Etiquetas visibles exactas: panel izquierdo «LA CAPA LÍMITE», «Flujo», «Borde de ataque», «Flujo laminar», «Punto de transición», «Flujo turbulento: más resistencia»; lupas «Capa límite laminar (delgada y ordenada)», «Suciedad: transición prematura», «Capa límite turbulenta (más gruesa)». Panel derecho «SEPARACIÓN DEL FLUJO Y PÉRDIDA», «Ángulo de ataque alto», «Flujo separado», «Menos sustentación y mucha más resistencia».
Datos técnicos verificados: la capa límite laminar produce menos fricción que la turbulenta; la separación aparece cuando el ángulo de ataque supera el crítico (FAA-H-8083-25C, cap. 5, «Boundary Layer»).

Estilo: ilustración técnica vectorial plana sobre fondo blanco puro #FFFFFF. Líneas
limpias y uniformes; estructura, ejes y líneas guía en azul navy #003366; etiquetas
en gris oscuro #333333, con tipografía sans-serif legible. Sin sombras realistas,
degradados decorativos, texturas, efectos 3D, fondos fotográficos, marcas de agua,
logotipos ni texto ornamental.

Restricciones: todo el texto debe estar en español y ser breve. No inventes cifras,
escalas, símbolos aeronáuticos, procedimientos, matrículas, logotipos ni detalles
técnicos. No incluyas texto de placeholder, palabras como MOCKUP o ToDo, ni
referencias a archivos. Deja espacio suficiente para que las etiquetas se lean a
9 pt al imprimirse.
```

## Edición inglesa de la versión anterior

Panel izquierdo «THE BOUNDARY LAYER», «Airflow», «Leading edge», «Laminar flow», «Transition point», «Turbulent flow: more drag»; lupas «Laminar boundary layer (thin and orderly)», «Dirt: early transition», «Turbulent boundary layer (thicker)». Panel derecho «FLOW SEPARATION AND STALL», «High angle of attack», «Separated flow», «Less lift, much more drag».


## Sustitución del 2026-12-15

Imagen importada en el taller; pendiente de revisión técnica.


## Sustitución del 2026-12-16

Imagen importada en el taller; pendiente de revisión técnica. Herramienta anterior: Importación local.
