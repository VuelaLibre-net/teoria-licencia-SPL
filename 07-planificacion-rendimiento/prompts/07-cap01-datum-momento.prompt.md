---
schema: 1
figura: 07-cap01-datum-momento.png
tipo: diagrama-cuantitativo
estado: borrador
fecha: '2026-12-15'
herramienta:
  nombre: Importación local
  version: ''
fuentes:
  - referencia: "texto de cap01-masa-y-centro-de-gravedad.qmd, «Cálculo de masa y centrado» y su ejemplo resuelto"
    licencia: "texto propio"
restricciones:
  - unidades del SI: metros y kilogramos
  - datum en el borde de ataque del ala, en el encastre
  - brazos negativos hacia el morro y positivos hacia la cola
revision:
  persona: ''
  fecha: ''
master_editable: ""
---

# 07-cap01-datum-momento

**Qué enseña.** Qué son el *datum*, el brazo y el momento, y por qué el piloto tiene brazo negativo y el planeador vacío positivo. Texto en `cap01-masa-y-centro-de-gravedad.qmd`, «Cálculo de masa y centrado».

**Estado.** Marcada con `.corregir` el 14 de diciembre de 2026 (auditoría dic. 2026, TEC-02, hallazgo alto). Pendiente de rehacer en el lote de ilustraciones.

## Procedencia

La figura actual entró en la migración a Quarto del 15 de julio de 2026 sin procedencia documentada.

## Qué falla en la figura actual

* Es una hoja de centrado estadounidense en libras y pulgadas, con el *datum* por delante del morro y todos los brazos positivos. El texto anuncia un esquema con el *datum* en el borde de ataque y brazos con signo.
* No dibuja el planeador ni dónde actúa cada peso.

## Cómo rehacerla

Esquema lateral del planeador, en metros y kilogramos, con una línea vertical en el borde de ataque del ala en el encastre rotulada «*datum*» y una regla horizontal con el 0 en ella. Flechas de peso hacia abajo con su brazo acotado: piloto + paracaídas (85 kg, −0,45 m) y lastre de morro (brazo negativo) por delante; planeador en vacío (265 kg, +0,55 m) y lastre de cola (brazo positivo) por detrás. Un punto «CG» entre ambos y el rango permitido (+0,25 a +0,38 m) sombreado. Cifras del ejemplo resuelto del capítulo, sin ninguna ajena.

Lleva cotas y cifras: se dibuja por código (`tools/figuras/07_planificacion.py`) o a mano, no con un generador de imágenes (`GUIA_ILUSTRACIONES.md`).

## Edición inglesa

Labels «*datum*», «arm», «pilot + parachute», «empty glider», «nose ballast», «fin ballast», «permitted CG range».


## Sustitución del 2026-12-15

Imagen importada en el taller; pendiente de revisión técnica.
