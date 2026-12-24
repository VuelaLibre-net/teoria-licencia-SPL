---
schema: 1
figura: 01-cap12-safety-security.svg
tipo: diagrama-conceptual
estado: borrador
fecha: '2026-12-24'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "Reglamento (CE) 300/2008, arts. 1 y 3 (recursos/fuentes/ue/reg-300-2008-security-consol-2026-08-02.pdf)"
    licencia: "texto normativo"
restricciones:
  - iconografía aeronáutica, no de seguridad laboral
  - sin palabras en inglés dentro de los iconos (POLICE…)
  - sin logotipos
revision:
  persona: ""
  fecha: ""
master_editable: tools/figuras/01_derecho_aereo.py
---

# 01-cap12-safety-security

**Qué enseña.** La diferencia entre *safety* (seguridad operacional: evitar accidentes no
intencionados) y *security* (seguridad de la aviación: protegerse de actos ilícitos). Texto en
`cap12-seguridad.qmd`, «Safety vs security: ¿no es lo mismo?».

**Estado.** Redibujada el 24 de diciembre de 2026 en SVG, en ES y EN. Mismos datos y rótulos; sólo
cambia el estilo. Sigue en `borrador`: falta la revisión técnica final.

## Procedencia actual

Dibujada con matplotlib 3.10.9 por `safety_security()`, en `tools/figuras/01_derecho_aereo.py`, que
es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/01_derecho_aereo.py [--lang en] 01-cap12-safety-security
```

Sigue el «Estilo pictográfico (libro 01)» de `GUIA_ILUSTRACIONES.md`. El modelo visual es una
propuesta de Ramón hecha con Gemini en diciembre de 2026: sirvió de referencia de estilo y no se ha
copiado ningún trazo. SVG insertado con `width="100%"`.

## Procedencia de la versión anterior

Generada con ChatGPT (chatgpt.com) el 20-11-2026 con el prompt de esta ficha, sin retoques posteriores.
La edición inglesa es la española aceptada, editada en la misma herramienta para sustituir
sólo los rótulos por los de «Edición inglesa». La figura anterior no tenía la procedencia
documentada.

## Qué fallaba en la figura anterior

* Ilustra la *safety* como seguridad laboral: casco de obra, grúa, guantes, «Salud ocupacional».
  En aviación es la prevención de accidentes en vuelo y en tierra.
* La *security* lleva ciberseguridad y un coche con «POLICE», ajenos al capítulo.

## Prompt de la versión anterior

```text
Genera una ilustración didáctica para un manual teórico de piloto de planeador SPL.

Tipo de figura: comparación en dos columnas separadas por una línea vertical.
Objetivo didáctico: distinguir la seguridad operacional (evitar accidentes no intencionados) de la seguridad de la aviación (protegerse de actos ilícitos intencionados), en el mundo del planeador.
Composición: columna izquierda, en azul navy #003366: un planeador en vuelo en el centro y, alrededor, cuatro iconos sencillos: una lista de chequeo con un planeador (inspección prevuelo), una llave sobre un ala (mantenimiento), un ojo con dos planeadores (ver y evitar) y un formulario con una flecha de envío (notificar sucesos). Columna derecha, en rojo #CC0000: un hangar cerrado con candado en el centro y, alrededor, cuatro iconos: una valla con una puerta y una tarjeta de acceso (control de acceso), una cabina de planeador con su cubierta cerrada y una cerradura, una lupa sobre un cable cortado (comprobar que nadie ha manipulado el planeador) y una bolsa con una navaja tachada (artículos prohibidos).
Etiquetas visibles exactas: columna izquierda, título «Safety: seguridad operacional», subtítulo «Evitar accidentes no intencionados», rótulos «Inspección prevuelo», «Mantenimiento», «Ver y evitar», «Notificar sucesos». Columna derecha, título «Security: seguridad de la aviación», subtítulo «Protegerse de actos ilícitos», rótulos «Control de acceso», «Planeador cerrado», «¿Lo ha tocado alguien?», «Artículos prohibidos».

Estilo: ilustración técnica vectorial plana sobre fondo blanco puro #FFFFFF. Líneas
limpias y uniformes; iconos de trazo con el color de su columna; etiquetas en gris
oscuro #333333, con tipografía sans-serif legible. Sin sombras realistas, degradados
decorativos, texturas, efectos 3D, fondos fotográficos, marcas de agua, logotipos ni
texto ornamental.

Restricciones: todo el texto debe estar en español y ser breve, salvo las palabras
«Safety» y «Security» de los títulos. Nada de cascos de obra, grúas, guantes,
ciberseguridad ni coches de policía. No inventes cifras, símbolos aeronáuticos,
logotipos ni detalles técnicos. No incluyas texto de placeholder, palabras como MOCKUP
o ToDo, ni referencias a archivos. Entrega una composición cuadrada, con espacio
suficiente para que las etiquetas se lean a 9 pt al imprimirse.
```

## Edición inglesa

«Safety», «Avoiding unintended accidents», «Pre-flight inspection», «Maintenance», «See and avoid»,
«Reporting occurrences», «Security», «Protection against unlawful acts», «Access control», «Glider
locked», «Has anyone tampered with it?», «Prohibited articles».
