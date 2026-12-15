---
schema: 1
figura: 09-cap04-computador-cara-viento.png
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

# 09-cap04-computador-cara-viento

**Qué enseña.** Esquema de la cara del viento de un computador circular, método de la marca arriba: regleta con arcos de velocidad y radiales de deriva, disco giratorio con 090 en el índice y marca del viento sobre el arco de 100 km/h. Mismos datos que el triángulo de velocidades: GS 78 km/h y WCA 13º a la izquierda.

**Por qué existe.** Figura nueva, para el apartado del computador de vuelo que pide la GUIA_ESTILO §6.

**Estado.** Rehecha el 15 de diciembre de 2026 (auditoría dic. 2026, TEC-04): la versión anterior dibujaba los arcos de TAS como círculos centrados en el ojal y no permitía leer ninguna velocidad suelo.

## Cómo se genera

No se ha usado ningún generador de imágenes. La figura se construye por código con
matplotlib, desde `tools/figuras/09_navegacion.py`, función correspondiente a este
nombre. La regeneración es reproducible:

```bash
python3 tools/figuras/09_navegacion.py 09-cap04-computador-cara-viento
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
