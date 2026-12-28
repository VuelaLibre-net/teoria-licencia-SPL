# El mazo de la colección en AnkiWeb

`make anki-completo` junta los nueve mazos en un solo `.apkg`,
`build/anki/manual-completo-<versión>-<fecha>.apkg`, con el árbol
`SPL::NN Asignatura::NN Capítulo`. Es el que se comparte en
<https://ankiweb.net/shared/decks>.

No entra en `make all`, en el CI ni en la release: se genera y se publica a mano.

## Publicar

AnkiWeb no admite subir un `.apkg`. Comparte un mazo que ya esté en la cuenta, así
que hay que pasar por Anki de escritorio:

1. Usa una versión reciente de Anki, de <https://apps.ankiweb.net>. La 2.1.15 que
   empaquetan Ubuntu y Debian es de 2019 y da errores al sincronizar.
2. Crea un perfil nuevo sólo para publicar (*Archivo > Cambiar perfil > Añadir*) e
   importa ahí el `.apkg`. En un perfil de estudio saldrían publicadas también las
   tarjetas retiradas y los mazos con nombres antiguos.
3. Sincroniza con la cuenta de AnkiWeb. **Si esa cuenta ya tiene una colección, no
   elijas «subir» desde el perfil nuevo: la sobrescribe.** Lo más seguro es una
   cuenta que sólo sirva para publicar.
4. En <https://ankiweb.net/decks>, pulsa «Share» en el mazo `SPL` y rellena la
   ficha de abajo.

## Actualizar

Importa el `.apkg` nuevo en ese mismo perfil, sincroniza y vuelve a pulsar «Share»
en `SPL`. Se conservan las descargas y las valoraciones.

- **El mazo raíz se tiene que seguir llamando `SPL`.** Si cambia de nombre o de
  sitio, AnkiWeb no reconoce el mazo y no lo actualiza.
- Quien ya lo tenga no recibe los cambios solo: tiene que descargarlo y volver a
  importarlo. Conserva su historial de repaso.
- Una tarjeta borrada de `mazos/` no desaparece del perfil de publicación al
  importar. Hay que borrarla allí a mano antes de compartir.

AnkiWeb retira los mazos que casi nadie descarga en tres meses y puede borrar los
datos de las cuentas sin uso durante seis.

## Ficha

La licencia tiene que ir en la descripción: si no se dice nada, AnkiWeb aplica la
suya, que sólo permite el uso personal. Al pasar los libros a definitivos, quita el
párrafo del estado.

**Título**

```text
Licencia SPL de planeador (EASA/AESA): teoría en español
```

**Etiquetas**

```text
spl planeador vuelo-a-vela easa aesa sailplane glider español
```

**Página de soporte**

```text
https://vuelalibre.net
```

**Descripción**

```text
Tarjetas de repaso para el examen teórico de la licencia de piloto de planeador (SPL), en español. Siguen el temario europeo (AMC1 SFCL.130) y la normativa que se aplica en España.

Son 730 notas en un solo mazo, ordenadas por asignatura y capítulo. Puedes estudiarlo entero o abrir sólo la parte que te interese:

01 Derecho Aéreo y Procedimientos de Control de Tránsito Aéreo (ATC)
02 Factores Humanos
03 Meteorología
04 Comunicaciones
05 Principios de Vuelo
06 Procedimientos Operativos
07 Planificación y Rendimiento de Vuelo
08 Conocimientos Generales de la Aeronave, Estructura, Sistemas y Equipo de Emergencia
09 Navegación

Las tarjetas están escritas a partir de los manuales gratuitos de VuelaLibre.net. Cada una indica el libro, el capítulo y la versión de los que sale, para que puedas consultar la explicación completa: https://vuelalibre.net

Estado: versión 1.0.0-rc.2, candidata a definitiva. El contenido todavía puede cambiar. Para actualizar, descarga el mazo otra vez e impórtalo: conservas tu historial de repaso.

Este mazo es material de estudio. No sustituye a la normativa en vigor, al manual de vuelo de tu planeador ni a tu instructor.

© 2026 VuelaLibre.net. Licencia CC BY-SA 4.0: puedes compartirlo y adaptarlo si citas a VuelaLibre.net y mantienes la misma licencia. https://creativecommons.org/licenses/by-sa/4.0/deed.es
```
