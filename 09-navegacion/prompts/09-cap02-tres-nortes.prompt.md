---
schema: 1
figura: 09-cap02-tres-nortes.png
tipo: diagrama conceptual
estado: revision-tecnica
fecha: 2026-12-15
herramienta:
  nombre: matplotlib
  version: "3.10.9"
fuentes:
  - referencia: elaboración propia a partir del texto del capítulo
    licencia: misma que la obra
restricciones: sin logotipos, marcas ni reproducción de documentos oficiales
revision:
  persona:
  fecha:
master_editable: tools/figuras/09_navegacion.py
---

# 09-cap02-tres-nortes

**Qué enseña.** Norte verdadero, magnético y de la brújula, con la variación y el desvío marcados como arcos. Ángulos exagerados; el texto inferior da la declinación actual (1º W en Galicia, 0º en el oeste de la Meseta, 2º E en Cataluña y Baleares; 2,5º–4,5º W en Canarias, según WMM2025 e IGRF-14).

**Por qué existe.** Figura nueva. Variación y desvío se explicaban por separado y en el cálculo aparecen encadenados.

**Estado.** Regenerada el 15 de diciembre de 2026 (auditoría dic. 2026, TEC-02 y COH-02): declinación al día y rótulo de la variación fuera de la flecha.

## Cómo se genera

No se ha usado ningún generador de imágenes. La figura se construye por código con
matplotlib, desde `tools/figuras/09_navegacion.py`, función correspondiente a este
nombre. La regeneración es reproducible:

```bash
python3 tools/figuras/09_navegacion.py 09-cap02-tres-nortes
```

`GUIA_ILUSTRACIONES.md` reserva la generación por IA para los diagramas conceptuales y
la prohíbe en los gráficos cuantitativos, que «se construyen desde datos verificables».
Aquí se ha elegido el código para **todas**, por dos razones:

* Las cotas son cifras exactas que el propio capítulo calcula. Un generador no garantiza
  que el número dibujado coincida con el del texto, y ese desajuste no lo detecta ningún
  guardián del CI.
* La geometría es el contenido. En el triángulo de velocidades, en el cono de alcance o
  en la regla del 1 en 60, la figura sólo enseña algo si los ángulos y las longitudes
  salen del mismo cálculo que el texto.

El estilo —paleta, tipografía Libertinus Sans y tamaño mínimo de 9 pt al tamaño final—
está centralizado en `tools/figuras/estilo.py`, que aborta si la fuente no está en
`recursos/fonts/`.
