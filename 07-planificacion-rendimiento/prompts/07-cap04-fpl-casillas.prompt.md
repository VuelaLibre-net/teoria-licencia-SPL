---
schema: 1
figura: 07-cap04-fpl-casillas.png
tipo: documento
estado: borrador
fecha: "2026-12-16"
herramienta:
  nombre: matplotlib
  version: "3.11.2"
fuentes:
  - referencia: "texto de cap04-plan-de-vuelo-icao.qmd, «Casillas clave para planeadores»; formulario de plan de vuelo (Doc 4444, apéndice 2)"
    licencia: misma que la obra
restricciones:
  - esquema de las casillas, no copia del formulario oficial ni de ninguna marca
  - todos los valores coherentes con el texto del capítulo
  - sin datos personales reales
revision:
  persona:
  fecha:
master_editable: tools/figuras/07_planificacion.py
---

# 07-cap04-fpl-casillas

**Qué enseña.** Un plan de vuelo OACI rellenado para un vuelo de distancia en planeador, con las casillas que explica el texto y la 19 completa. Texto en `cap04-plan-de-vuelo-icao.qmd`, «Casillas clave para planeadores».

**Estado.** Rehecha por código el 16 de diciembre de 2026 (auditoría dic. 2026, TEC-03). Sustituye al esquema importado en el taller, al que le faltaban R/, S/, J/, D/ y N/, que explicaba E/ como autonomía de combustible y partía las casillas 13, 15 y 16. Queda en `borrador` hasta su revisión técnica.

## El ejemplo

Un triángulo con salida y llegada en el «Campo de Santos», el campo sin indicador que usa el texto:

* 13 `ZZZZ1030` y 16 `ZZZZ0205`, con el detalle en la 18: `DEP/` y `DEST/CAMPO DE SANTOS 4035N00407W`.
* 15 `K0080VFR DCT 4050N00405W 4115N00340W`: los dos puntos de viraje del texto, por coordenadas y sin `DCT` entre ellos.
* 19: `E/0900`, `P/001`; en `R/`, la U tachada y la V y la E sin tachar (radio del planeador en 121,5 MHz y ELT); `S/`, `J/` y `D/` tachados enteros; `A/WHITE`, `C/ANA LOPEZ` y `N/PLB 406 MHZ`.

Tres valores no salen del texto y se calculan en el código:

* **EET 0205**: el triángulo mide 169 km; a la media de 80 km/h son 2 h 07, redondeadas a 5 minutos.
* **E/0900**: de la salida a las 1030 UTC a la puesta de sol hacia las 1930 UTC, a finales de mayo en la Meseta.
* **K0080**: una media de tarea realista. La `K0120` del texto sólo ilustra el formato.

No lleva `DOF/` en la casilla 18: el texto no lo explica y sólo hace falta cuando el plan se presenta con más de 24 horas de antelación.

## Cómo se genera

No se ha usado ningún generador de imágenes. La dibuja `tools/figuras/07_planificacion.py` con matplotlib:

```bash
python3 tools/figuras/07_planificacion.py 07-cap04-fpl-casillas
```

Los puntos, la media, la hora de salida y la puesta de sol son constantes `FPL_*` al principio de la función; la EET y la autonomía se calculan a partir de ellas. Si el texto cambia un ejemplo, hay que cambiarlo allí y regenerar: no hay guardián que detecte la divergencia.

El estilo —paleta, Libertinus Sans y mínimo de 9 pt al tamaño final— vive en `tools/figuras/estilo.py`.

## Edición inglesa

Los rótulos van en los dos idiomas con `t()`; los valores del formulario son los mismos. Se genera con `--lang en`.
