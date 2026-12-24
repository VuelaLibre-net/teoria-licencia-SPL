---
schema: 1
figura: 01-cap12-mercancias-peligrosas.svg
tipo: diagrama-conceptual
estado: borrador
fecha: '2026-12-24'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
- referencia: Naciones Unidas, Reglamentación Modelo para el transporte de mercancías peligrosas, 24.ª ed. rev., 5.2.2.2.2 (consultada por extractos, no archivada)
  licencia: texto normativo
- referencia: '49 CFR (EE. UU.), 172.407, 172.442 y 172.446, armonizado con la anterior: línea interior a 5 mm del borde, clase 8 y clase 9 (consultado por extractos)'
  licencia: texto normativo
restricciones:
- colores y símbolos reglamentarios, por encima de la paleta
- sólo la cifra 9 va subrayada
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/01_derecho_aereo.py
---

# 01-cap12-mercancias-peligrosas

**Qué enseña.** A reconocer cuatro etiquetas de mercancías peligrosas. Texto en `cap12-seguridad.qmd`, «Mercancías peligrosas».

**Estado.** Redibujada el 24 de diciembre de 2026 en SVG, en ES y EN. Colores reglamentarios, que no
siguen la paleta: clase 3 en rojo y clases 6, 8 y 9 en negro sobre blanco. Sólo el 9 va subrayado.
Falta cotejar los símbolos con los modelos oficiales de etiqueta. Sigue en `borrador`: falta la
revisión técnica final.

## Procedencia actual

Dibujada con matplotlib 3.10.9 por `mercancias_peligrosas()`, en
`tools/figuras/01_derecho_aereo.py`, que es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/01_derecho_aereo.py [--lang en] 01-cap12-mercancias-peligrosas
```

Sigue el «Estilo pictográfico (libro 01)» de `GUIA_ILUSTRACIONES.md`. El modelo visual es una
propuesta de Ramón hecha con Gemini en diciembre de 2026: sirvió de referencia de estilo y no se ha
copiado ningún trazo. SVG insertado con `width="100%"`.

La figura anterior, `01-cap12-mercancias-peligrosas.jpg`, no tenía ficha ni procedencia documentada.
