---
schema: 1
figura: 06-cap07-emergencia-altura.png
tipo: diagrama-conceptual
estado: borrador
fecha: "2026-12-14"
herramienta:
  nombre: "matplotlib"
  version: "3.10.9"
fuentes:
  - referencia: "texto de cap07-procedimientos-de-emergencia.qmd, «Rotura de cable o fallo de remolque»"
    licencia: "texto propio"
restricciones:
  - torno: 150 y 200 m; remolque: 70 y 150 m
  - alabeos de 30° y 45° como en el texto
  - metros sobre el terreno, con los pies al lado (70 m ≈ 230 ft, 150 m ≈ 490 ft, 200 m ≈ 660 ft)
  - sobre 150 m en remolque, circuito de cara al viento
  - valores formativos: mandan el AFM y las instrucciones del campo
revision:
  persona: ""
  fecha: ""
master_editable: "tools/figuras/06_procedimientos.py"
---

# 06-cap07-emergencia-altura

**Qué enseña.** Qué hacer tras una rotura de cable según la altura, en torno y en remolque por avión. Texto en `cap07-procedimientos-de-emergencia.qmd`, «Rotura de cable o fallo de remolque».

**Estado.** Dibujada por código el 14 de diciembre de 2026 (auditoría dic. 2026, TEC-09) en ES y EN. Sigue en `borrador`: falta la revisión técnica humana final.

## Procedencia

Dibujada con matplotlib 3.10.9 por `emergencia_altura()`, en `tools/figuras/06_procedimientos.py`. Se regenera con:

```bash
python3 tools/figuras/06_procedimientos.py [--lang en] 06-cap07-emergencia-altura
```

## Qué fallaba en la figura anterior

* Traducía la figura 8-6 del *Glider Flying Handbook*: sólo cubría el remolque por avión.
* Fijaba 200 ft (61 m) donde el texto dice 70 m (230 ft), con flechas contradictorias.
* Su último panel ordenaba virar a 800 ft y aterrizar con viento de cola, en contra del texto.
* Repetía la errata «Aterríce».

## Cómo está hecha

**Composición.** Dos columnas de franjas de color (rojo, ocre y verde) sobre un eje de altura en
metros, con las cotas en pies al lado de cada límite. Si cambian las cifras del texto (TEC-13 sigue
abierta con un FI(S)), cambian en `emergencia_altura()`.
