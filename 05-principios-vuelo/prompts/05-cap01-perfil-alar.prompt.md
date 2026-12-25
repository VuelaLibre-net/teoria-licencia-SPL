---
schema: 1
figura: 05-cap01-perfil-alar.svg
tipo: diagrama-conceptual
estado: borrador
fecha: '2026-12-25'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "FAA, Glider Flying Handbook, FAA-H-8083-13B, 2024 (recursos/fuentes/faa/faa-h-8083-13b-glider-flying-handbook-2024.pdf), cap. 3, figura 3-4 «Angle of attack»"
    licencia: "dominio público (obra del Gobierno de EE. UU.)"
restricciones:
  - el ángulo de ataque se mide entre la cuerda y el viento relativo, no respecto al horizonte
  - la curva C_L–α es cualitativa: sin valores en el eje vertical
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/05_principios_vuelo.py
---

# 05-cap01-perfil-alar

**Qué enseña.** Las partes del perfil alar y el ángulo de ataque, y cómo crece el coeficiente de sustentación con él hasta el ángulo crítico. Texto en `cap01-aerodinamica-flujo-de-aire.qmd`, «El perfil alar y el ángulo de ataque».

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Mismos datos y misma composición.
Sólo cambia el estilo. Sigue en `borrador`: falta la revisión técnica final.

## Procedencia actual

Dibujada entera con matplotlib 3.10.9 por `perfil_alar()`, en
`tools/figuras/05_principios_vuelo.py`, con el aspecto de la lámina que hizo Ramón con el generador
de imágenes de Google en diciembre de 2026.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/05_principios_vuelo.py [--lang en] 05-cap01-perfil-alar
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Qué fallaba en la figura anterior

Figura nueva: el capítulo no tenía ninguna que definiera perfil, cuerda y ángulo de ataque.

## Cómo está hecha

**Composición.** Dos paneles apilados. Arriba, un perfil NACA 4415 girado 10° con borde de
ataque y de salida, cuerda (punteada), línea media (discontinua), extradós, intradós, flechas de
viento relativo y el arco de α entre la cuerda y la dirección del viento relativo. Abajo, la curva
C_L–α de un perfil curvado (corta el eje en α = −3°) y de uno simétrico (pasa por el origen), con
la banda de 15–18° del ángulo crítico y el máximo de C_L rotulado.

**Datos verificados.** Los del texto: ángulo crítico entre 15° y 18°; el perfil curvado sustenta ya
con α = 0. Sin valores en el eje de C_L.

## Edición inglesa

Con `--lang en`: «leading edge», «trailing edge», «chord», «mean camber line», «upper surface», «lower surface», «relative airflow», «lift coefficient C_L», «angle of attack α», «critical angle of attack (≈ 15–18°): stall».
