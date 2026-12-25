---
schema: 1
figura: 03-cap02-fohn-stau.svg
tipo: diagrama-conceptual
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "FAA, Aviation Weather, AC 00-6B, 2016 (recursos/fuentes/faa/faa-ac-00-6b-aviation-weather-2016.pdf), cap. 11, gradientes adiabáticos seco y saturado"
    licencia: "dominio público (obra del Gobierno de EE. UU.)"
restricciones:
  - las cifras son las del ejemplo de cap02: 15 °C en barlovento, condensación a 500 m, cresta a 2.000 m, unos 22 °C en sotavento
  - el descenso de sotavento es un viento cálido y seco (Foehn), no un catabático
  - ningún planeador en la descendente baja de sotavento
  - «Foehn» sin diéresis; espacio entre la cifra y «°C»
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/03_meteorologia.py
---

# 03-cap02-fohn-stau

**Qué enseña.** Por qué el aire llega más caliente y seco al valle de sotavento: sube en barlovento
enfriándose primero al DALR y luego, ya saturado, al SALR, y baja en sotavento seco, calentándose al
DALR todo el camino. Texto en `cap02-viento.qmd`, «Efecto Foehn y Stau: cuando la montaña calienta el
aire».

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Mismos rótulos y temperaturas: 15
°C en barlovento y 22 °C en sotavento. Sigue en `borrador`: falta la revisión técnica final.

## Procedencia actual

El dibujo es el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/03-cap02-fohn-stau.svg` y lo produce
`tools/figuras/modelos_03.py`. Los textos, las escalas y lo que tiene que ser exacto los pone
`fohn_stau()`, en `tools/figuras/03_meteorologia.py`, con matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/03_meteorologia.py [--lang en] 03-cap02-fohn-stau
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Procedencia de la versión anterior

La figura actual entró en la migración a Quarto del 15 de julio de 2026 sin procedencia
documentada. Por su estilo, parece generada con IA.

## Qué fallaba antes de diciembre de 2026

* Rotula «15°C» en barlovento y «25°C» en sotavento, una ganancia de 10 °C, justo debajo del ejemplo
  del texto, que da de 15 a unos 22 °C.
* Llama «VIENTOS CATABÁTICOS CÁLIDOS» al descenso de sotavento. El capítulo define el catabático,
  unas líneas antes, como aire frío nocturno que baja por la ladera.
* Dibuja un planeador volando bajo dentro de las flechas descendentes de sotavento, justo encima del
  recuadro de *Seguridad* que manda evitar esas laderas a baja altura.
* Escribe «FÖHN» con diéresis y las temperaturas sin espacio antes de «°C».

## Cómo se rehízo la versión anterior

Puede rehacerse por código (`tools/figuras/03_meteorologia.py`), porque las temperaturas son las del
ejemplo del texto y tienen que cuadrar: perfil de una cordillera con las cotas 0, 500 y 2.000 m, y
las temperaturas 15, 10, 2,5 y 22,5 °C en los cuatro puntos del recorrido. Si se prefiere un
generador de imágenes, se adjunta la figura actual con el prompt siguiente.

## Prompt de la versión anterior

```text
Genera una ilustración didáctica para un manual teórico de piloto de planeador SPL, a partir de la imagen adjunta.

Tipo de figura: diagrama conceptual en corte de una cordillera, con el viento de izquierda (barlovento) a derecha (sotavento).
Objetivo didáctico: el aire sube en barlovento enfriándose primero en seco y luego saturado, precipita, y baja seco en sotavento calentándose más de lo que se enfrió: llega más caliente y seco.
Composición: conserva el corte de la montaña, la nube orográfica de barlovento y la pared de Foehn en la cresta. En barlovento, una flecha azul que sube en seco desde el valle hasta la base de la nube (500 m), y otra que sigue subiendo dentro de la nube hasta la cresta (2.000 m). En sotavento, una flecha roja que baja pegada a la ladera hasta el valle. Sin planeador en sotavento; si se quiere uno, que vuele alto sobre la cresta, por encima de la pared de Foehn.
Etiquetas visibles exactas: «Barlovento», «Sotavento», «Nube orográfica (Stau)», «Pared de Foehn», «Ascenso seco (DALR): 15 °C → 10 °C», «Ascenso saturado (SALR): 10 °C → 2,5 °C», «Descenso seco (DALR): 2,5 °C → 22,5 °C», «Viento descendente cálido y seco (Foehn)», «Valle de barlovento: 15 °C», «Valle de sotavento: unos 22 °C», «500 m», «2.000 m».
Datos técnicos verificados: DALR 1 °C/100 m; SALR unos 0,5 °C/100 m en aire templado. Ejemplo: 15 − 5 = 10 °C a 500 m; 10 − 7,5 = 2,5 °C a 2.000 m; 2,5 + 20 = 22,5 °C al volver al nivel de partida.

Estilo: ilustración técnica vectorial plana sobre fondo blanco puro #FFFFFF. Líneas
limpias y uniformes; estructura, ejes y líneas guía en azul navy #003366; etiquetas
en gris oscuro #333333, con tipografía sans-serif legible. Sin sombras realistas,
degradados decorativos, texturas, efectos 3D, fondos fotográficos, marcas de agua,
logotipos ni texto ornamental.

Restricciones: todo el texto debe estar en español y ser breve. Los miles se separan
con punto (2.000 m) y los decimales con coma (2,5 °C), con espacio entre la cifra y
«°C». No escribas «Föhn» con diéresis ni «catabático». No inventes cifras, escalas,
símbolos aeronáuticos, procedimientos, logotipos ni detalles técnicos. No incluyas
texto de placeholder, palabras como MOCKUP o ToDo, ni referencias a archivos. Deja
espacio suficiente para que las etiquetas se lean a 9 pt al imprimirse.
```

## Edición inglesa de la versión anterior

«Windward», «Leeward», «Orographic cloud (Stau)», «Foehn wall», «Dry ascent (DALR): 15 °C → 10 °C», «Saturated ascent (SALR): 10 °C → 2.5 °C», «Dry descent (DALR): 2.5 °C → 22.5 °C», «Warm, dry downslope wind (Foehn)», «Windward valley: 15 °C», «Leeward valley: about 22 °C», «500 m», «2,000 m».


## Sustitución del 2026-12-15

Imagen importada en el taller; pendiente de revisión técnica.
