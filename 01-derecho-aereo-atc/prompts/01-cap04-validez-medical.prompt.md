---
schema: 1
figura: 01-cap04-validez-medical.svg
tipo: grafico-cuantitativo
estado: borrador
fecha: '2026-12-24'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "Reglamento (UE) 1178/2011, Parte MED, MED.A.045 (recursos/fuentes/ue/reg-1178-2011-aircrew-part-med-consol-2026-04-30.pdf)"
    licencia: "texto normativo"
restricciones:
  - eje de edad a escala
  - reglas de los 42 y los 51 años visibles
  - sin cruces médicas ni logotipos
revision:
  persona: ""
  fecha: ""
master_editable: tools/figuras/01_derecho_aereo.py
---

# 01-cap04-validez-medical

**Qué enseña.** Cuánto vale un certificado médico LAPL o de Clase 2 según la edad del piloto, y la
trampa de los 42 y los 51 años. Texto en `cap04-licencias-de-personal.qmd`, «El certificado
médico».

**Estado.** Redibujada el 24 de diciembre de 2026 en SVG, en ES y EN. Mismos datos y rótulos; sólo
cambia el estilo. Sigue en `borrador`: falta la revisión técnica final.

## Procedencia actual

Dibujada con matplotlib 3.10.9 por `validez_medical()`, en `tools/figuras/01_derecho_aereo.py`, que
es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/01_derecho_aereo.py [--lang en] 01-cap04-validez-medical
```

Sigue el «Estilo pictográfico (libro 01)» de `GUIA_ILUSTRACIONES.md`. El modelo visual es una
propuesta de Ramón hecha con Gemini en diciembre de 2026: sirvió de referencia de estilo y no se ha
copiado ningún trazo. SVG insertado con `width="100%"`.

## Procedencia de la versión anterior

Dibujada con matplotlib 3.10.9 por `validez_medical()`, en
`tools/figuras/01_derecho_aereo.py`. Se regenera con:

```bash
python3 tools/figuras/01_derecho_aereo.py [--lang en] 01-cap04-validez-medical
```

La figura anterior no tenía la procedencia documentada.

## Qué fallaba en la figura anterior

* En la Clase 2, el tramo de 60 meses acaba hacia los 34 años en el eje; debe llegar a los 40.
* Faltan las dos reglas que el texto explica: un certificado expedido antes de los 40 deja de valer
  a los 42; uno de Clase 2 expedido antes de los 50, a los 51.
* «> 40 años» y «> 50 años» no dicen qué pasa justo a los 40 o a los 50.

## Cómo está hecha

**Composición.** Dos barras horizontales sobre un eje de edad común, a escala, de 14 a 70 años con
marcas en 40, 42, 50 y 51:

* **LAPL**: «60 meses» hasta los 40; «24 meses» desde los 40.
* **Clase 2**: «60 meses» hasta los 40; «24 meses» de los 40 a los 50; «12 meses» desde los 50.

Sobre la barra, un corchete ámbar `#B26A00` de 40 a 42 con la nota «Expedido antes de los 40: deja
de valer a los 42». En la Clase 2, otro de 50 a 51: «Expedido antes de los 50: deja de valer a los
51». Debajo, el ejemplo del texto en una línea: «Expedido a los 39: caduca a los 42, no a los 44».

Tonos de un solo color que se oscurecen al acortarse la validez, con la cifra escrita en cada
tramo.

**Datos verificados.** MED.A.045, tal como lo resume el texto, corregido y cotejado en la auditoría
(H3, PED-07).

**Formato.** SVG, insertado con `width="100%"`.

## Edición inglesa

Desde el 20 de noviembre de 2026, la misma figura con `--lang en`: los rótulos en inglés están
junto a los españoles en el script, con `t(es, en)`, y los números llevan el formato inglés.
