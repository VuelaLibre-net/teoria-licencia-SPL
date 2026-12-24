---
schema: 1
figura: 01-cap06-minimos-vmc.svg
tipo: grafico-cuantitativo
estado: borrador
fecha: '2026-12-24'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "Reglamento de Ejecución (UE) 923/2012 (SERA), SERA.5001 y su tabla S5-1 (recursos/fuentes/ue/reg-923-2012-sera-consol-2025-05-01.pdf)"
    licencia: "texto normativo"
  - referencia: "Real Decreto 1180/2018, art. 30 (recursos/fuentes/espana/rd-1180-2018-reglamento-del-aire.pdf)"
    licencia: "texto normativo"
restricciones:
  - la franja inferior acaba en el mayor de 3.000 ft AMSL o 1.000 ft AGL
  - sin la visibilidad de 1.500 m, que en España no vale para planeadores (NOR-01)
  - unidades como en el texto: pies en vertical, metros y kilómetros en horizontal
revision:
  persona: ""
  fecha: ""
master_editable: tools/figuras/01_derecho_aereo.py
---

# 01-cap06-minimos-vmc

**Qué enseña.** Los mínimos de visibilidad y distancia a nubes en cada franja de altitud y clase de
espacio aéreo. Texto en `cap06-procedimientos-para-navegacion-aerea-operaciones-de-aeronaves.qmd`,
«Mínimos VFR: visibilidad y distancia a nubes».

**Estado.** Redibujada el 24 de diciembre de 2026 en SVG, en ES y EN. Mismos datos y rótulos; sólo
cambia el estilo. Sigue en `borrador`: falta la revisión técnica final.

## Procedencia actual

Dibujada con matplotlib 3.10.9 por `minimos_vmc()`, en `tools/figuras/01_derecho_aereo.py`, que es
el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/01_derecho_aereo.py [--lang en] 01-cap06-minimos-vmc
```

Sigue el «Estilo pictográfico (libro 01)» de `GUIA_ILUSTRACIONES.md`. El modelo visual es una
propuesta de Ramón hecha con Gemini en diciembre de 2026: sirvió de referencia de estilo y no se ha
copiado ningún trazo. SVG insertado con `width="100%"`.

## Procedencia de la versión anterior

Dibujada con matplotlib 3.10.9 por `minimos_vmc()`, en
`tools/figuras/01_derecho_aereo.py`. Se regenera con:

```bash
python3 tools/figuras/01_derecho_aereo.py [--lang en] 01-cap06-minimos-vmc
```

La figura anterior no tenía la procedencia documentada.

## Qué fallaba en la figura anterior

* La línea de la franja inferior dice «900 m AMSL o 300 m AGL», sin «el mayor de los dos». Sobre la
  meseta, con el suelo a unos 2.600 ft, la franja llega hasta unos 3.600 ft AMSL, no hasta 3.000.
* Las distancias verticales van en metros («300 m») y el texto las da en pies («1.000 ft»).
* La franja superior rotula «Clases B, C, D, E, F y G» por encima de FL 100 sin decir que la
  visibilidad sube a 8 km por la altitud, no por la clase.

## Cómo está hecha

**Composición.** Tres franjas horizontales apiladas, separadas por líneas navy rotuladas:

* Línea superior: «10.000 ft AMSL (o FL 100 si la TA < 10.000 ft)».
* Línea inferior: «3.000 ft AMSL o 1.000 ft AGL, el mayor de los dos».

En cada franja, un planeador esquemático con sus cotas: visibilidad a la izquierda, distancia
horizontal a una nube a la derecha, distancia vertical arriba y abajo.

| Franja | Clases | Visibilidad | Distancia a nubes |
| --- | --- | --- | --- |
| A y por encima de 10.000 ft AMSL (o FL 100 si TA < 10.000 ft) | B a G | 8 km | 1.500 m horizontal, 1.000 ft vertical |
| Por debajo de 10.000 ft AMSL (sobre la franja inferior) | B a G | 5 km | 1.500 m horizontal, 1.000 ft vertical |
| A y por debajo de la línea inferior | B, C, D, E | 5 km | 1.500 m horizontal, 1.000 ft vertical |
| A y por debajo de la línea inferior | F, G | 5 km | libre de nubes y con la superficie a la vista |

La franja inferior se parte en dos mitades verticales, controlado y no controlado. Bajo
la mitad F-G, una nota: «En España, también 5 km para planeadores (RD 1180/2018, art. 30)».

**Datos verificados.** Los del texto, que siguen SERA.5001 (tabla S5-1) y el RD 1180/2018, art. 30.
La clase A no admite VFR y no aparece.

**Formato.** SVG, insertado con `width="100%"`.

## Edición inglesa

Desde el 20 de noviembre de 2026, la misma figura con `--lang en`: los rótulos en inglés están
junto a los españoles en el script, con `t(es, en)`, y los números llevan el formato inglés.
