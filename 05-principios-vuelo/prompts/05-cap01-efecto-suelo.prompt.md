---
schema: 1
figura: 05-cap01-efecto-suelo.svg
tipo: diagrama-conceptual
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "FAA, Glider Flying Handbook, FAA-H-8083-13B, 2024 (recursos/fuentes/faa/faa-h-8083-13b-glider-flying-handbook-2024.pdf), cap. 3, «Ground Effect», p. 3-5"
    licencia: "dominio público (obra del Gobierno de EE. UU.)"
  - referencia: "FAA, Pilot's Handbook of Aeronautical Knowledge, FAA-H-8083-25C, 2023 (recursos/fuentes/faa/faa-h-8083-25c-phak-2023.pdf), cap. 5, figura 5-16"
    licencia: "dominio público (obra del Gobierno de EE. UU.)"
restricciones:
  - el aire relativo va de delante hacia atrás, contra el sentido de vuelo
  - la escala del efecto suelo es la envergadura b, no la cuerda c
  - sin matrículas ni nombres de modelo
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/05_principios_vuelo.py
---

# 05-cap01-efecto-suelo

**Qué enseña.** Cerca del suelo, a menos de una envergadura, el terreno limita el flujo descendente y los torbellinos de punta de ala, y la resistencia inducida baja. Texto en `cap01-aerodinamica-flujo-de-aire.qmd`, «El efecto suelo».

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Sin matrícula, bandera ni modelo.
Se quita «Amortiguación del aire», que el libro no usa, y la frase final, que repetía el pie. Una
nota explica qué son h y b. Sigue en `borrador`: falta la revisión técnica final.

## Procedencia actual

El dibujo es el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/05-cap01-efecto-suelo.svg` y lo produce
`tools/figuras/modelos_05.py`. Los textos, las fuerzas, las cotas y lo que tiene que ser exacto los
pone `efecto_suelo()`, en `tools/figuras/05_principios_vuelo.py`, con matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/05_principios_vuelo.py [--lang en] 05-cap01-efecto-suelo
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Procedencia de la versión anterior

La figura actual entró en la migración a Quarto del 15 de julio de 2026 sin procedencia documentada. Por su estilo, parece generada con IA.

## Qué fallaba antes de diciembre de 2026

* El planeador vuela hacia la derecha, pero las líneas de corriente que pasan bajo el fuselaje
  llevan la punta de flecha **hacia delante**. En el panel superior, además, las de la cola apuntan
  hacia atrás: el flujo diverge desde la panza, cosa imposible.
* Cotas incoherentes: «FUERA DEL EFECTO SUELO (h > b/2)» arriba y «EN EFECTO SUELO (h < c)» abajo.
  La cuerda c mide menos de un metro; la envergadura b, 15 a 18 m. El efecto aparece por debajo de
  una envergadura (GFH: «within one wingspan above the ground») y se nota mucho más por debajo de
  media envergadura.
* La perspectiva pone la punta del ala lejana por delante del morro, con sus torbellinos, y parece
  que van por delante del avión.
* «AMORTIGUACIÓN DE AIRE» no es un término del texto.
* Lleva matrícula y nombre de modelo inventados («EC-GLD», «AGUILA 15»).

## Cómo se pidió rehacerla

Conservar los dos paneles apilados con el mismo planeador visto de lado, sin perspectiva de las
alas. Todas las líneas de corriente, de derecha a izquierda (el planeador vuela hacia la
derecha). Cotar la altura sobre el suelo con la envergadura: arriba h > b; abajo h < b, con una
nota de que el efecto crece por debajo de b/2.

## Prompt de la versión anterior

```text
Genera una ilustración didáctica para un manual teórico de piloto de planeador SPL.

Tipo de figura: diagrama conceptual en dos paneles horizontales apilados, con el mismo planeador visto de perfil volando hacia la derecha.
Objetivo didáctico: cerca del suelo, a menos de una envergadura de altura, el terreno limita el flujo descendente detrás del ala y aplasta los torbellinos de punta de ala; la resistencia inducida baja y el planeo mejora mientras dura.
Composición: panel superior, planeador alto sobre un suelo lejano, con torbellinos de punta de ala grandes detrás del ala y un flujo descendente marcado detrás del borde de salida. Panel inferior, el mismo planeador a poca altura sobre la pista, con torbellinos más pequeños y achatados y un flujo descendente reducido que el suelo desvía hacia atrás. En los dos paneles, todas las líneas de corriente van de derecha a izquierda, de delante hacia atrás, nunca en el sentido de vuelo. A la derecha de cada panel, una cota vertical entre el ala y el suelo. Sin matrícula ni nombre de modelo en el planeador; sin perspectiva que adelante la punta del ala lejana.
Etiquetas visibles exactas: panel superior «FUERA DEL EFECTO SUELO (h > b)», «Torbellinos de punta de ala grandes», «Flujo descendente marcado», «Resistencia inducida alta». Panel inferior «EN EFECTO SUELO (h < b)», «Torbellinos debilitados», «Flujo descendente reducido», «Resistencia inducida baja», «Más intenso por debajo de b/2». Nota al pie de la figura: «b = envergadura».
Datos técnicos verificados: «Operating within one wingspan above the ground [...] decreases downwash, reduces the size and effect of wingtip vortices, reduces induced drag» (FAA-H-8083-13B, cap. 3, p. 3-5).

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

Panel superior «OUT OF GROUND EFFECT (h > b)», «Large wingtip vortices», «Strong downwash», «High induced drag». Panel inferior «IN GROUND EFFECT (h < b)», «Weakened vortices», «Reduced downwash», «Low induced drag», «Stronger below b/2». Nota «b = wingspan».


## Sustitución del 2026-12-15

Imagen importada en el taller; pendiente de revisión técnica.
