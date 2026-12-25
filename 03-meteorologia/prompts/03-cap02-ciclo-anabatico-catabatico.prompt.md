---
schema: 1
figura: 03-cap02-ciclo-anabatico-catabatico.svg
tipo: diagrama-conceptual
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "FAA, Aviation Weather, AC 00-6B, 2016 (recursos/fuentes/faa/faa-ac-00-6b-aviation-weather-2016.pdf), §9.6 «Valley Breeze» y §9.8 «Mountain Breeze», pp. 9-8 y 9-9"
    licencia: "dominio público (obra del Gobierno de EE. UU.)"
restricciones:
  - de día, el aire sube por las laderas soleadas y las crestas; sobre el centro del valle, subsidencia compensatoria suave
  - de noche, el aire frío baja por las laderas y se acumula en el fondo del valle
  - sin la palabra inglesa «lift» para las térmicas
  - texto visible en español, breve; comillas angulares
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/03_meteorologia.py
---

# 03-cap02-ciclo-anabatico-catabatico

**Qué enseña.** El ciclo diurno de las brisas de ladera: de día, el aire calentado en las laderas
soleadas sube hacia las crestas (brisa anabática); de noche, el aire enfriado en las cimas resbala
ladera abajo y se acumula en el fondo del valle (brisa catabática). Texto en `cap02-viento.qmd`,
«Brisas locales: el motor en la montaña».

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. El texto que iba en una columna
lateral pasa encima y debajo de cada panel, para que se lea a 9 pt. Todas las flechas de día son
naranjas: en la lámina mezclaban dos colores sin significado. Sigue en `borrador`: falta la revisión
técnica final.

## Procedencia actual

El dibujo es el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/03-cap02-brisa-de-dia.svg` y
`tools/figuras/arte/03-cap02-brisa-de-noche.svg` y lo produce `tools/figuras/modelos_03.py`. Los
textos, las escalas y lo que tiene que ser exacto los pone `ciclo_anabatico_catabatico()`, en
`tools/figuras/03_meteorologia.py`, con matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/03_meteorologia.py [--lang en] 03-cap02-ciclo-anabatico-catabatico
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Procedencia de la versión anterior

La figura actual entró en la migración a Quarto del 15 de julio de 2026 sin procedencia
documentada. Por su estilo, parece generada con IA.

## Qué fallaba antes de diciembre de 2026

* El panel diurno dibuja una gran flecha ondulada que sube por el **centro del valle**, rotulada
  «CORRIENTES TÉRMICAS (LIFT)», sobre el rótulo «AIRE MÁS FRÍO DEL VALLE ASCIENDE POR LAS LADERAS».
  En el régimen anabático es al revés: el aire sube por las laderas soleadas y las crestas, y sobre el
  centro del valle desciende en subsidencia compensatoria (AC 00-6B, §9.6: «Air rises over sloping
  terrain and sinks over the valley»). Ascender sobre el centro del valle corresponde a la
  restitución del atardecer, no al día.
* «Lift» es la sustentación aerodinámica, no una térmica; aparece dos veces («(LIFT)» y
  «corrientes térmicas (lift)»).
* Comillas rectas en «"succiona"» y «"resbala"».

## Cómo se rehízo la versión anterior

Conservar la composición en dos paneles (día arriba, noche abajo) y la columna de texto de la
izquierda. En el panel diurno, quitar la flecha ondulada central y dibujar las térmicas
desprendiéndose de las laderas soleadas y de las crestas, con una flecha suave y ancha que baja
sobre el centro del valle. El panel nocturno no cambia.

## Prompt de la versión anterior

Se adjunta la figura actual y se pide conservar la composición, el paisaje y el panel nocturno.

```text
Genera una ilustración didáctica para un manual teórico de piloto de planeador SPL, a partir de la imagen adjunta.

Tipo de figura: diagrama conceptual en dos paneles horizontales (día arriba, noche abajo), con una columna de texto a la izquierda.
Objetivo didáctico: de día, el aire calentado en las laderas soleadas sube por ellas hasta las crestas, donde se desprenden las térmicas, y sobre el centro del valle el aire desciende suavemente para compensar; de noche ocurre lo inverso y el aire frío baja por las laderas y se acumula en el fondo del valle.
Composición: conserva el paisaje de valle de montaña y el panel nocturno tal como están. En el panel diurno, elimina la flecha ondulada vertical del centro del valle y su rótulo. Mantén las flechas azules que suben pegadas a las dos laderas y prolóngalas hasta las crestas, donde se convierten en columnas de térmica ascendentes. Sobre el centro del valle, dibuja una flecha ancha, suave y descendente en un azul más claro. El planeador vuela junto a la cresta soleada de la derecha, no sobre el centro del valle.
Etiquetas visibles exactas: panel diurno «VIENTOS ANABÁTICOS (BRISAS DE VALLE)», «Térmicas en laderas y crestas», «Aire cálido y menos denso asciende por las laderas», «Subsidencia compensatoria sobre el valle»; leyenda «Las laderas soleadas disparan las térmicas», «Busca siempre las laderas orientadas al sol (solanas)». Panel nocturno sin cambios: «VIENTOS CATABÁTICOS (BRISAS DE MONTAÑA)», «Cimas se enfrían rápidamente», «Aire frío y denso se acumula en el fondo del valle». Columna izquierda: el mismo texto actual con comillas angulares («succiona», «resbala»).
Datos técnicos verificados: «Air rises over sloping terrain and sinks over the valley» (brisa de valle, de día); «Air rises over the valley and sinks over the sloping terrain» (brisa de montaña, de noche) (FAA AC 00-6B, §9.6 y §9.8).

Estilo: ilustración técnica vectorial plana sobre fondo blanco puro #FFFFFF. Líneas
limpias y uniformes; estructura, ejes y líneas guía en azul navy #003366; etiquetas
en gris oscuro #333333, con tipografía sans-serif legible. Sin sombras realistas,
degradados decorativos, texturas, efectos 3D, fondos fotográficos, marcas de agua,
logotipos ni texto ornamental.

Restricciones: todo el texto debe estar en español y ser breve. No uses la palabra
inglesa «lift». No inventes cifras, escalas, símbolos aeronáuticos, procedimientos,
logotipos ni detalles técnicos. No incluyas texto de placeholder, palabras como
MOCKUP o ToDo, ni referencias a archivos. Deja espacio suficiente para que las
etiquetas se lean a 9 pt al imprimirse.
```

## Edición inglesa de la versión anterior

Panel diurno «ANABATIC WINDS (VALLEY BREEZE)», «Thermals on slopes and ridges», «Warm, less dense air rises up the slopes», «Compensating subsidence over the valley»; leyenda «Sunny slopes trigger thermals», «Always look for sun-facing slopes». Panel nocturno «KATABATIC WINDS (MOUNTAIN BREEZE)», «Peaks cool quickly», «Cold, dense air pools on the valley floor».


## Sustitución del 2026-12-15

Imagen importada en el taller; pendiente de revisión técnica.
