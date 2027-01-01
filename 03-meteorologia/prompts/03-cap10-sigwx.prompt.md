---
schema: 1
figura: 03-cap10-sigwx.svg
tipo: carta-documento
estado: borrador
fecha: '2027-01-01'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "AEMET, mapa oficial de tiempo significativo de niveles bajos SIGWX 150/SFC LEVA (QGQE70LEMM), válido para las 12 UTC del 11 de diciembre de 2026 (03-meteorologia/prompts/aemet-swl-2026-12-11-12utc.png)"
    licencia: "© AEMET. Autorizado el uso de la información y su reproducción citando a AEMET como autora de la misma (nota impresa al pie de la propia carta)"
  - referencia: "AIP España, GEN 3.5 §3.6.2, «Mapas de tiempo significativo de niveles bajos (SWL)», AMDT 10/26 (recursos/fuentes/aip/aip-espana-GEN_3_5_es.pdf)"
    licencia: "texto normativo"
restricciones:
  - recreación sin logotipos de AEMET ni del Gobierno de España
  - alturas en centenas de pies; de la superficie a FL150
  - V5: 1.000–5.000 m
  - el festón es nubosidad, no un frente
  - OVC: 8 octas
revision:
  persona: ""
  fecha: ""
master_editable: tools/figuras/03_meteorologia.py
---

# 03-cap10-sigwx

**Qué enseña.** Cómo se lee un mapa de tiempo significativo de niveles bajos (SWL) de AEMET. Texto en `cap10-informacion-meteorologica.qmd`, «Mapas de tiempo significativo (SIGWX)».

**Estado.** Rehecha el 25 de diciembre de 2026 en SVG, en ES y EN. Ramón preparó también una lámina
de esta figura, que no se usa: redibujaba la carta con datos falsos (latitud repetida, zonas mal
numeradas y códigos cambiados). Se conserva la carta oficial y sólo cambian las marcas y la clave.
Sigue en `borrador`: falta la revisión técnica final.

## Procedencia actual

La carta original oficial de AEMET se conserva íntegra, sin sobrescribir:
`03-meteorologia/prompts/aemet-swl-2026-12-11-12utc.png` (1024 × 724 px).
Para el issue #156 se prepara una copia de 3072 × 2172 px,
`aemet-swl-2026-12-11-12utc-ampliada-3x.png`, por interpolación Lanczos y enfoque
suave, sin recortar ni redibujar letras, líneas, símbolos o datos meteorológicos.
Se conserva el crédito y la leyenda de AEMET. La ampliación mejora la presentación,
pero no recupera detalle que no estuviera en el original; queda pendiente la
revisión visual de los símbolos pequeños. No es una nueva carta oficial.

Comando empleado (ImageMagick, desde este directorio):

```bash
magick aemet-swl-2026-12-11-12utc.png -filter Lanczos -resize 300% \
  -channel RGB -unsharp 0x0.95+0.65+0.012 +channel \
  aemet-swl-2026-12-11-12utc-ampliada-3x.png
```

`sigwx_anotado()`, en `tools/figuras/03_meteorologia.py`, incrusta la copia
ampliada en el SVG, manteniendo el lienzo lógico de 1024 × 724 para no desplazar
las seis marcas A–F ni su clave.

Ese script es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/03_meteorologia.py [--lang en] 03-cap10-sigwx
```

Sigue el «Estilo pictográfico» de `GUIA_ILUSTRACIONES.md`, con Roboto Condensed. SVG insertado con
`width="100%"`.

## Procedencia de la versión anterior

Carta oficial real de AEMET (`SIGWX 150/SFC LEVA`, código `QGQE70LEMM`, válida para las 12 UTC del 11 de diciembre de 2026), aportada por Ramón el 11-12-2026 y archivada íntegra junto a esta ficha en `03-meteorologia/prompts/aemet-swl-2026-12-11-12utc.png`. Al pie de la propia carta consta la autorización expresa: *«© AEMET. Autorizado el uso de la información y su reproducción citando a AEMET como autora de la misma»*. `tools/figuras/03_meteorologia.py` (`sigwx`) compone la carta oficial sin recortes ni alteraciones —conservando su leyenda oficial y el aviso de autoría— y añade seis distintivos discretos (`A`–`F`, en letras para no confundir con las zonas `1`–`4` de AEMET) sobre huecos libres junto a cada elemento, con una clave de lectura debajo en Libertinus Sans (en español para `03-meteorologia/` y en inglés para `en/03-meteorology/`, 330 ppp, ancho fijo 15 cm, `width="100%"`, PNG sRGB sin EXIF) y cita expresa `(Fuente: © AEMET)` / `(Source: © AEMET)` en el pie. Al tratarse de la carta oficial real anotada, quedan resueltos de raíz todos los errores de la recreación anterior.

## Qué fallaba antes de diciembre de 2026

* «Altitudes en hectopiescales (hPa). Ej.: 100 = FL100»: la leyenda de la propia carta dice hectopiés, es decir, centenas de pies.
* «V5: visibilidad entre 5 y 8 km»; es de 1.000 a 5.000 m.
* «Válido para información de vuelo en ruta (planos altos)», en una carta que va de la superficie a FL150.
* «Línea azul: frente frío» señala un festón de nubosidad rotulado «BKN/OVC CU AC».
* «OVC: 8 octas o más».
* El símbolo rojo en forma de Ψ que se rotula como tormentas parece de engelamiento; está pendiente de cotejar con un meteorólogo de AEMET.
* Lleva los logotipos de AEMET y del Gobierno de España sin decir que es una recreación.

## Cómo se rehízo la versión anterior

No se pide a un generador de imágenes: la guía excluye los documentos y logotipos oficiales, y la carta lleva símbolos que tienen que ser exactos. Hay dos caminos: un mapa SWL real de AEMET con su permiso y su crédito, o una recreación esquemática dibujada a mano en vector o por código, sin logotipos, con los símbolos del Anexo 3. Antes de dibujar el símbolo de tormenta, resolver la pregunta abierta del seguimiento.

Rótulos de la recreación: «Alturas en centenas de pies (150 = FL150)», «V5: visibilidad de 1.000 a 5.000 m», «Festón: zona de nubosidad», «OVC: 8 octas», «De la superficie a FL150». Pie, ya publicado: «Ejemplo (recreación) de mapa de tiempo significativo de niveles bajos (SWL) de AEMET, de la superficie a FL150».

## Edición inglesa de la versión anterior

Rótulos: «Heights in hundreds of feet (150 = FL150)», «V5: visibility 1,000–5,000 m», «Scalloped line: cloud area», «OVC: 8 oktas», «Surface to FL150». Pie inglés ya publicado: «Example (a recreation) of an AEMET low-level significant weather chart (SWL), from the surface to FL150».
