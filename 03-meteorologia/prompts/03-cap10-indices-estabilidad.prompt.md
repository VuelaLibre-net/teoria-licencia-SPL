---
schema: 1
figura: 03-cap10-indices-estabilidad.jpg
tipo: captura-de-pantalla
estado: borrador
fecha: "2026-12-13"
herramienta:
  nombre: ""
  version: ""
fuentes:
  - referencia: "Windy.com con los complementos flyXC Soundings y SoarCalc, sondeo ECMWF sobre Fuentemilanos (Segovia)"
    licencia: "captura de pantalla de servicio web; comprobar las condiciones de uso de Windy.com antes de publicar"
restricciones:
  - captura nativa, sin reescalado con generador de imágenes ni retoques de texto
  - eje vertical en metros AMSL, legible
  - rótulos añadidos (LCL) en español y en la tipografía de la colección
revision:
  persona: ""
  fecha: ""
master_editable: ""
---

# 03-cap10-indices-estabilidad

**Qué enseña.** Cómo leer un sondeo de una herramienta gratuita de vuelo a vela: la curva de
temperatura, la del punto de rocío, la de la parcela ascendente, la capa nubosa y el perfil de viento,
con el LCL señalado. Texto en `cap10-informacion-meteorologica.qmd`, «Sondeos termodinámicos y curvas
de temperatura» (bloque «Más allá del examen»).

**Estado.** Marcada con `.corregir` el 13 de diciembre de 2026 (auditoría dic. 2026, COH-05). Pendiente
de sustituir en el Lote 2 de ilustraciones.

## Procedencia

Captura de Windy.com con flyXC Soundings y SoarCalc sobre Fuentemilanos, con una flecha y un rótulo
del LCL añadidos después. Entró en la migración a Quarto sin procedencia documentada.

## Qué falla en la figura actual

* El mapa de la izquierda tiene topónimos y rótulos deformados («Relbados del Mejeno», «Acumulaton»,
  «Thmoptas elek…»), propios de una imagen pasada por un generador o un reescalado agresivo. No es
  una captura nativa.
* El pie no aclaraba que las alturas del eje vertical son altitudes AMSL. El texto ya lo dice, pero
  la figura debe dejarlo legible: «5000 m», «4000», «3000»… sobre un terreno a unos 1.000 m.

## Cómo rehacerla

Hacer una captura nueva, a resolución nativa, de Windy.com con flyXC Soundings y SoarCalc sobre
Fuentemilanos, en un día con cúmulos y la base cerca de 2.800–3.000 m AMSL para que siga cuadrando con
el ejemplo del texto. Recortar el panel del sondeo y la ventana de SoarCalc; el mapa puede quedar
reducido o fuera. Añadir el rótulo del LCL en una capa vectorial, con la tipografía de la colección, y
marcar «m AMSL» junto al eje vertical.

## Edición inglesa

La misma captura con la interfaz en inglés, y el rótulo «LCL (lifting condensation level)».
