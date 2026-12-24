---
schema: 1
figura: 01-cap05-preferencias-paso-ladera.svg
tipo: diagrama-conceptual
estado: borrador
fecha: '2026-12-24'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
- referencia: Convención del vuelo a vela recogida en cap05-reglas-del-aire.qmd; no es una regla de SERA
  licencia: elaboración propia
restricciones:
- tiene preferencia el planeador que lleva la ladera a su derecha
- el que cede se separa de la ladera
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/01_derecho_aereo.py
---

# 01-cap05-preferencias-paso-ladera

**Qué enseña.** Quién tiene preferencia cuando dos planeadores se encuentran de frente en una ladera. Texto en `cap05-reglas-del-aire.qmd`, viñeta «En ladera».

**Estado.** Redibujada el 24 de diciembre de 2026 en SVG, en ES y EN. «LADERA» pasa a leerse sobre
el relieve. La preferencia va en verde azulado y el que cede, en naranja, siempre con su rótulo.
Sigue en `borrador`: falta la revisión técnica final.

## Procedencia actual

Dibujada con matplotlib 3.10.9 por `preferencias_ladera()`, en `tools/figuras/01_derecho_aereo.py`,
que es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/01_derecho_aereo.py [--lang en] 01-cap05-preferencias-paso-ladera
```

Sigue el «Estilo pictográfico (libro 01)» de `GUIA_ILUSTRACIONES.md`. El modelo visual es una
propuesta de Ramón hecha con Gemini en diciembre de 2026: sirvió de referencia de estilo y no se ha
copiado ningún trazo. SVG insertado con `width="100%"`.

La figura anterior, `01-cap05-preferencias-paso-ladera.jpeg`, no tenía ficha ni procedencia documentada.
