---
schema: 1
figura: 01-cap13-flujo-notificacion.svg
tipo: diagrama-conceptual
estado: borrador
fecha: '2026-12-24'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "Reglamento (UE) 996/2010, art. 9 (recursos/fuentes/ue/reg-996-2010-investigacion-accidentes-consol-2024-05-19.pdf)"
    licencia: "texto normativo"
  - referencia: "Reglamento (UE) 376/2014, arts. 4 y 5 (recursos/fuentes/ue/reg-376-2014-notificacion-sucesos-consol-2018-09-11.pdf)"
    licencia: "texto normativo"
  - referencia: "Reglamento de Ejecución (UE) 2015/1018, anexo V, sección 2 (recursos/fuentes/ue/reg-2015-1018-lista-sucesos-consol-2026-08-17.pdf)"
    licencia: "texto normativo"
  - referencia: "Ley 2/2024, arts. 6 y 9.1, letra c), segundo párrafo (recursos/fuentes/espana/ley-2-2024-autoridad-investigacion-accidentes.pdf)"
    licencia: "texto normativo"
restricciones:
  - separar el aviso sin demora de todo incidente en España del plazo de 72 horas del SNS
  - no nombrar la CIAIAC, suprimida el 15-07-2026
  - sin logotipos de AESA ni de la autoridad de investigación
revision:
  persona: ""
  fecha: ""
master_editable: tools/figuras/01_derecho_aereo.py
---

# 01-cap13-flujo-notificacion

**Qué enseña.** Qué sucesos hay que notificar, a quién, en qué plazo y cuándo hace falta avisar por
ambas vías. Véase «¿A quién avisas y cuándo?» en `cap13-notificacion-de-accidentes.qmd`.

**Estado.** Redibujada el 24 de diciembre de 2026 en SVG, en ES y EN. Mismos datos y rótulos; sólo
cambia el estilo. Sigue en `borrador`: falta la revisión técnica final.

## Procedencia actual

Dibujada con matplotlib 3.10.9 por `flujo_notificacion()`, en `tools/figuras/01_derecho_aereo.py`,
que es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/01_derecho_aereo.py [--lang en] 01-cap13-flujo-notificacion
```

Sigue el «Estilo pictográfico (libro 01)» de `GUIA_ILUSTRACIONES.md`. El modelo visual es una
propuesta de Ramón hecha con Gemini en diciembre de 2026: sirvió de referencia de estilo y no se ha
copiado ningún trazo. SVG insertado con `width="100%"`.

## Procedencia de la versión anterior

Dibujada con matplotlib 3.10.9 por `flujo_notificacion()`, en
`tools/figuras/01_derecho_aereo.py`. Se regenera con:

```bash
python3 tools/figuras/01_derecho_aereo.py [--lang en] 01-cap13-flujo-notificacion
```

La figura anterior no tenía la procedencia documentada.

## Qué fallaba en la figura anterior

* La decisión «¿Grave / accidente?» manda todo lo demás a la notificación voluntaria. También es
  obligatorio notificar los sucesos de la lista del Reglamento de Ejecución (UE) 2015/1018, anexo
  V, sección 2: una violación de espacio aéreo, una cuasicolisión con maniobra evasiva, una suelta
  del cable que haya puesto en peligro el planeador, una llamada de emergencia…
* No dice a quién se notifica: la autoridad de investigación y AESA tienen plazos distintos.
* «Investigación y análisis» funde la investigación técnica de accidentes con el análisis del SNS.

## Cómo está hecha

Dos columnas independientes para un mismo suceso en España.

1. A la izquierda, todo accidente o incidente, también el no grave, exige avisar sin demora
   a la autoridad de investigación. Esta decide si investiga los incidentes no graves.
2. A la derecha, los accidentes, incidentes graves y sucesos de la lista de planeadores
   se notifican al SNS de AESA en 72 horas desde que se conocen, salvo impedimento por
   circunstancias excepcionales. La rama voluntaria solo pertenece al SNS.

Los avisos obligatorios llevan borde continuo ámbar y la opción voluntaria, borde discontinuo
verde. El texto explica la diferencia también en escala de grises. PNG al 100 % del ancho de caja.

El máster incluye los rótulos en inglés para la próxima actualización de la edición inglesa.
