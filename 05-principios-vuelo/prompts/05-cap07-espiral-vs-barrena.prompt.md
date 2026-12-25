---
schema: 1
figura: 05-cap07-espiral-vs-barrena.svg
tipo: infografia
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "BGA, Instructor Manual, 5.ª edición, cap. 10, págs. 10-2 y 10-3"
    licencia: "© British Gliding Association. Referencia técnica."
  - referencia: "EASA, CS-22 Amendment 3, CS 22.223 y 22.305"
    licencia: "texto normativo"
restricciones:
  - conservar las nueve viñetas del ejemplo de espiral
  - marco rojo en cada viñeta de la 4 a la 9, sin tapar el dibujo ni los rótulos
  - las viñetas 1 a 3, con marco navy
  - distinguir una posible rotura del mero hecho de rebasar la carga límite
  - la comparación con la barrena se hace en la tabla del capítulo
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/05_principios_vuelo.py
---

# 05-cap07-espiral-vs-barrena

**Qué enseña.** En el ejemplo de «Por qué se cierra el viraje al tirar», el piloto
intenta frenar tirando de la palanca con mucha inclinación. El viraje se cierra y
aumenta la carga. El primer marco rojo señala el error, en la viñeta 4, y los cinco
siguientes, sus consecuencias. La última viñeta muestra un posible desenlace.

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Las viñetas 4 a 9 llevan marco y
número rojos en lugar de un aspa, que tapaba el dibujo. El pie y el texto alternativo dicen
«recuadros rojos». Sigue en `borrador`: falta la revisión técnica final.

## Procedencia actual

El dibujo es el calco, sin rótulos, de una lámina que hizo Ramón con el generador de imágenes de
Google en diciembre de 2026. Está en `tools/figuras/arte/05-cap07-espiral-vs-barrena.svg` y lo
produce `tools/figuras/modelos_05.py`. Los textos, las fuerzas, las cotas y lo que tiene que ser
exacto los pone `espiral()`, en `tools/figuras/05_principios_vuelo.py`, con matplotlib 3.10.9.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/05_principios_vuelo.py [--lang en] 05-cap07-espiral-vs-barrena
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Procedencia de la versión anterior

La figura que entró en la migración del 15 de julio de 2026 carecía de procedencia
documentada. La auditoría de diciembre (TEC-07) señaló que el pie describía una
comparación que no aparecía en las viñetas. El 16 de diciembre se importó la
secuencia de nueve viñetas en el taller. La revisión del 17 de diciembre parte de
esa versión (commit `19fb957`). Pendiente de revisión técnica.

## Prompt de la versión anterior

```text
Conserva la ilustración vertical completa, con sus nueve viñetas, los números en
círculos azules y los textos 1 a 8. Corrige el rótulo negro de la viñeta 9, sobre
la imagen inferior derecha. Debe decir «En este caso, la sobrecarga provoca la
rotura del ala.». Usa la misma letra negra condensada en negrita y ajusta las líneas
al ancho disponible. No añadas elementos.
```

## Segunda edición del 17 de diciembre de 2026

```text
Sobre la figura ya corregida, traza un aspa roja grande en cada una de las seis
imágenes de las filas central e inferior (viñetas 4 a 9). Cruza las dos diagonales
de cada imagen dentro de su marco, con trazos uniformes que dejen ver el planeador.
Deja intacta la fila superior. Respeta los números, los rótulos, las flechas azules
y el triángulo de advertencia. Conserva los márgenes y la composición original.
```
