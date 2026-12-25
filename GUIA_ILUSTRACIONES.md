# Guía de ilustraciones

Esta guía es la referencia para crear, sustituir, adaptar e insertar ilustraciones
en los nueve manuales SPL. Se aplica a los entregables PDF, EPUB, web y Markdown
para RAG.

Su objetivo es que las figuras enseñen con precisión y parezcan parte de una misma
colección, sin homogeneizar a la fuerza fotografías, cartas o documentos oficiales.
Se aplica a figuras nuevas y a sustituciones; las ilustraciones existentes se
normalizan gradualmente cuando se revisen.

## Principios

- Una figura debe enseñar una relación, un procedimiento o un fenómeno que el texto
  solo explicaría peor. No se usa como decoración.
- La fidelidad técnica prevalece sobre el estilo. Si una simplificación puede cambiar
  una trayectoria, una escala, una condición de seguridad o un dato, no se admite.
- El texto visible va en español técnico. Las unidades respetan la convención del
  capítulo y las cifras normativas se copian de su fuente, sin reconvertirlas.
- El color nunca es la única señal: las fuerzas, trayectorias, límites y estados se
  distinguen además mediante etiqueta, forma, patrón o tipo de línea.
- Una fotografía o captura se conserva reconocible como tal; no se reestiliza hasta
  poder confundirse con una situación, carta o documento operativo real.

## Identidad gráfica

Los diagramas conceptuales usan fondo blanco `#FFFFFF`, líneas limpias y un acabado
plano. No llevan sombras realistas, degradados decorativos, texturas ni fondos
fotográficos. La estructura, los ejes y las líneas guía usan azul navy `#003366`; el
texto usa gris oscuro `#333333`.

La paleta técnica no depende del color temático de una portada ni de un capítulo:

| Elemento | Color |
| --- | --- |
| Sustentación | Azul `#0066CC` |
| Resistencia | Rojo `#CC0000` |
| Peso | Gris oscuro `#333333` |
| Tracción | Naranja `#FF6600` |
| Zona segura o rango permitido | Verde `#2E7D32` |
| Estado o trayectoria de atención, sin significado físico | Ámbar `#B26A00` |

El ámbar de atención y el naranja de tracción **no aparecen en la misma figura**: son
tonos vecinos y en escala de grises convergen. Si una figura necesita las dos ideas, la
de atención se distingue además por trazo discontinuo y etiqueta.

El naranja `#FF6600` tiene un contraste de aproximadamente 2,9:1 sobre blanco: sirve
para una línea o una flecha gruesa, **no para texto de etiqueta**, que va en gris
`#333333`.

Las convenciones siguientes son fijas:

- La trayectoria por el aire es continua.
- La proyección o trayectoria sobre el suelo es discontinua.
- El viento se representa con flecha hueca o azul y se etiqueta si interviene en la
  explicación.
- Las flechas muestran una punta clara y no se cruzan con el elemento que describen.
- Un diagrama de maniobra incluye una indicación pequeña de palanca y pedales cuando
  la posición de mandos sea relevante para entenderla.

Para rotulación de diagramas se usa Libertinus Sans, salvo en las figuras con el
«Estilo pictográfico» (01 a 09), que llevan Roboto Condensed. Las dos están vendorizadas
en `recursos/fonts/`. El texto debe medir al menos 9 pt **al tamaño final en PDF, es
decir, después de aplicar el `width` de inserción**: un diagrama insertado al 90 %
encoge su tipografía en la misma proporción, así que 9 pt en el máster no son 9 pt en
la página. No se crea texto convertido a píxeles si puede conservarse como texto
vectorial.

⚠️ Ninguna otra fuente está garantizada. Typst no falla ante una fuente ausente: cae a
otra en silencio (ver `CLAUDE.md`). Una fuente nueva se vendoriza en `recursos/fonts/`
o no se usa.

### Estilo pictográfico

Los diagramas de los nueve libros siguen desde diciembre de 2026 un estilo propio: siluetas
planas y rellenas sobre fondo blanco. Las convenciones de trayectoria, viento y tamaño mínimo
de texto son las de antes.

| Elemento | Color |
| --- | --- |
| Fondo, opaco, uniforme y sin textura | Blanco `#FFFFFF` |
| Estructura, títulos y siluetas | Navy `#18315F` |
| Preferencia, permitido o vegetación | Verde azulado `#157B6F` |
| Elementos secundarios y viento | Acero `#45698D` |
| Rellenos y separadores | Azul claro `#B7C9DB` y azul pálido `#DBE7ED` |
| Flechas y rellenos de atención | Naranja `#E75D03` |
| Texto en naranja | `#B84A00` |

- El naranja `#E75D03` tiene un contraste de 3,5:1 sobre el blanco: no se usa en texto pequeño.
- El fondo es blanco opaco, nunca transparente: en modo oscuro, los rótulos navy se perderían. Sale
  de una sola constante, `HOJA`, en `estilo.py`.
- Si el borde de la figura corta la escena y ésta es blanca en ese borde, lleva un filete gris
  (`filete()`, en `esquemas.py`) que la separa de la página. Lo llevan siete: disciplina de radio y
  frecuencia correcta, en el libro 04, y gancho, aerofreno, compensador, variómetro de energía total
  y motor retráctil, en el 08. Los esquemas y las gráficas no lo necesitan.
- **El color reglamentario manda sobre la paleta**: señales de aeródromo, etiquetas de
  mercancías peligrosas, banderas, mangas y símbolos de los frentes llevan el suyo.
- Lo mismo vale para el color real de las cosas: el queso es amarillo, y en la cianosis sólo
  los labios y las uñas son azules.
- Las personas son esquemáticas y sin rasgos reconocibles. Un síntoma se dibuja; nunca se
  imita la foto de un caso real.
- Las dos ediciones salen del mismo script, con cada rótulo escrito como `t(español, inglés)`.
  Las cajas, flechas y rótulos están en `esquemas.py`; la paleta y `guardar_svg()`, en
  `estilo.py`.
- El libro 01 se dibuja entero por código en `tools/figuras/01_derecho_aereo.py`, con las
  siluetas de `piezas.py`.
- El libro 02 parte de una lámina aprobada para cada figura. `modelos_02.py` calca su dibujo, sin
  textos, con `vectoriza.py` y lo deja en `tools/figuras/arte/`. `02_factores_humanos.py` pone
  encima los rótulos, las escalas y las agujas. La gráfica del tiempo útil de conciencia no se
  calca: se dibuja con sus datos.
- El libro 03 sigue el mismo método con `modelos_03.py` y `03_meteorologia.py`. Las gráficas de
  datos (atmósfera ISA, isobaras, calles de nubes y base de los cúmulos) no se calcan. La carta
  SIGWX es la oficial de AEMET, incrustada sin tocar; sólo son nuestras las marcas y la clave.
- El libro 04 también, con `modelos_04.py` y `04_comunicaciones.py`. La llamada de emergencia y el
  viento magnético y geográfico se dibujan enteros por código. La carta de puntos de notificación
  es la oficial de ENAIRE y sigue en PNG.
- El libro 05 también, con `modelos_05.py` y `05_principios_vuelo.py`. El perfil alar, las dos
  polares, el factor de carga y el diagrama V-n se dibujan enteros con sus datos. En una polar la
  tangente se calcula, no se traza a ojo, y la curva pasa por los puntos que leen los ejercicios.
- El libro 06 también, con `modelos_06.py` y `06_procedimientos.py`. Las franjas de altura tras una
  rotura de cable se dibujan enteras. Un planeador calcado se coloca y se gira con `pegar_pieza()`,
  de modo que su actitud y su trayectoria formen el ángulo que dice el rótulo. En el viento cruzado,
  el código calcula la corrección de rumbo y la velocidad sobre el suelo. La foto de los fusibles,
  la página del manual y el anillo MacCready no se redibujan.
- El libro 07 también, con `modelos_07.py` y `07_planificacion.py`. Sólo se calcan el perfil del
  planeador y el paisaje del cono de alcance; las gráficas y el plan de vuelo se dibujan enteros.
  Un paisaje recargado se alisa antes de calcarlo con la opción `mediana` de `vectoriza.py`. La
  polar con viento de cara es la misma que en el libro 05: si cambia una, se cambia la otra.
- El libro 08 también, con `modelos_08.py` y `08_conocimiento_aeronave.py`. El diagrama V-n y la
  secuencia de salto son los de los libros 05 y 06 y salen de sus scripts: si cambia uno, se
  regeneran los dos. Una foto que tiene lámina pasa a dibujo. En el conector L'Hotellier mal cerrado
  la rótula se dibuja en su sitio; lo que lo delata es que no asoma el pistón.
- El libro 09 se dibuja entero por código en `09_navegacion.py`: sus láminas son el modelo, pero las
  figuras son gráficas con datos. Sólo se calcan, con `modelos_09.py`, las cifras manuscritas de la
  tablilla de desvíos. La carta de ENAIRE y las fotos del GNSS y de la torre no se redibujan.
- **Un mapa o un globo no se calca**: las costas se proyectan desde sus coordenadas, que están en
  `tools/figuras/datos/costas.json` (Natural Earth, dominio público). En un globo calcado, el
  paralelo de 41° N acabó cruzando las islas Británicas.
- Una figura que se publica a menos del 100 % del ancho agranda su letra en la misma proporción. El
  script del libro 08 lo hace solo, con los anchos de `ANCHOS`: si cambia el `width` del capítulo,
  se cambia ahí también.
- Una señal o un color normalizados se respetan aunque la lámina los cambie: el rombo de comburente
  es amarillo y los primeros auxilios van en verde con cruz blanca.
- Un ángulo, una pendiente o una altura exagerados para que se vean se avisan en la figura.
- Un error se marca con el marco y el número en rojo, no con un aspa que tape el dibujo.
- Un reloj del panel en el que no caben cifras de 9 pt va sin ellas, sólo con marcas y aguja. La
  pantalla de una radio lleva una frecuencia que esté en el capítulo o el nombre de la dependencia
  («ATIS», «TWR»), nunca una inventada.
- Si en una lámina dos tonos claros se confunden al calcar, como el interior de una nube y el
  cielo, `vectoriza.py` rellena antes la zona con `inundar=`.

Para pasar otro libro a este estilo:

1. Se separan los documentos reales —fotografías, placas, cartas y capturas—, que no se
   redibujan. El resto se rehace como vector.
   Si hay lámina aprobada, el SVG es fiel a ella y sólo se aparta para corregir un error.
   Del calco se borran siempre los textos, las cifras y las escalas, que los pone el código:
   calcados heredarían las erratas y no tendrían versión inglesa. También se borra y se
   redibuja cualquier detalle técnicamente falso.
2. Cada rótulo y cada cifra se contrasta con el capítulo y su fuente, no con la figura vieja. La
   función lleva en su comentario de dónde sale lo que dibuja.
3. Se dibuja en los dos idiomas. `rotulo(..., ancho=)` detiene el script si un texto no cabe.
4. Se genera con `--salida DIR` y se revisa junto a la figura actual antes de escribir en
   `imagenes/`.
5. Si se toca `piezas.py`, `esquemas.py` o `estilo.py`, se regeneran los libros que ya usan el
   estilo y se comprueba que sus SVG no cambian.

## Tipos de figura

### Diagramas conceptuales

Explican geometría, flujos, procedimientos, instrumentos o relaciones cualitativas.
Su máster preferido es SVG editable; se exporta PNG solo si SVG no es viable para el
destino. Usan la identidad gráfica anterior y etiquetas breves.

El SVG se usa desde diciembre de 2026 en 27 figuras del libro 01, en las 15 del libro 02, en 23
del libro 03, en 11 del libro 04, en las 16 del libro 05, en 16 del libro 06, en las 10 del
libro 07, en las 21 del libro 08 y en 11 del libro 09, en las dos ediciones.
Lo que hay que respetar para que funcione en todos los entregables:

- El texto va convertido a trazados (`svg.fonttype: path`). Typst compone el SVG con
  **resvg**, que no admite `@font-face` y cae a otra fuente sin avisar; los lectores de EPUB
  tampoco garantizan la tipografía.
- `guardar_svg()` quita el DOCTYPE y los metadatos, da un `d` válido a los trazados vacíos,
  que EPUBCheck rechaza, y fija el ancho del lienzo para que el cuerpo del texto no varíe.
- `tools/epub/optimizar_imagenes.py` y `tools/web/imagenes.py` sólo tratan `.jpg`, `.jpeg` y
  `.png`: el SVG pasa tal cual, sin `srcset`. Por eso **lleva siempre `fig-alt`** en el
  `.qmd`, además de `width="100%"`. Una figura vertical va más estrecha
  (50 %, 70 % u 80 %), con la letra del script agrandada en la misma proporción.
- El sitio que publica el paquete web tiene que aceptar SVG: se comprueba antes de publicar.

### Gráficos cuantitativos

Incluyen polares, tangentes, diagramas V-n, masa y centrado, sondeos, tefigramas,
emagramas, escalas, curvas y vectores cuya magnitud relativa importe. Se construyen
desde datos o geometría verificables con una herramienta vectorial, una hoja de
cálculo o código reproducible. No se generan ni se retocan con IA.

Los ejes indican magnitud y unidad, las escalas no se alteran y las curvas conservan
los valores que las originan. Una traducción de rótulos no autoriza a cambiar unidades
ni a redibujar una curva a otra escala.

### Fotografías

Se usan para mostrar un fenómeno real, una aeronave, un elemento o un entorno. Se
guardan como JPEG sRGB, sin reescalarlas hacia arriba. Se permiten correcciones de
recorte, exposición y color que no alteren lo que la imagen demuestra; cualquier
manipulación sustantiva se declara en el crédito.

### Cartas, documentos y capturas

Las cartas aeronáuticas, documentos oficiales y capturas con texto fino se conservan
como PNG. No se recolorean, simplifican ni recortan de modo que se alteren símbolos,
orientación, escala, leyenda o contexto relevante. El pie identifica el organismo,
la edición o fecha cuando sea conocida y aclara si es un ejemplo, una recreación o un
documento operativo real.

Las capturas registran en su ficha de procedencia la aplicación, versión y fecha. Se
eliminan datos personales, credenciales y posiciones sensibles antes de publicarlas.

### Material histórico o de terceros

Una figura FAA, NASA, ENAIRE, DAeC u otra fuente externa puede mantenerse cuando
aporta valor didáctico y su licencia permite reutilizarla. No se presupone que una
fuente pública permita cualquier uso: se comprueban sus condiciones antes de publicar.
La atribución específica va en el pie si es necesaria; la fuente completa queda en la
bibliografía o en la ficha de procedencia.

## Formatos, tamaño y calidad

| Tipo | Formato de entrega preferido | Alternativa |
| --- | --- | --- |
| Diagrama o gráfico vectorial | SVG | PNG de 8 bits |
| Carta, documento o captura con texto | PNG de 8 bits | SVG si es nativo |
| Fotografía | JPEG sRGB | PNG solo si necesita transparencia |

- Los nombres nuevos usan `XX-capYY-descripcion.ext`, en minúsculas ASCII y
  kebab-case; por ejemplo, `05-cap04-guinada-adversa.svg`.
- No se añaden nuevos archivos `.jpeg`; se usa `.jpg`.
- Un SVG debe contener vectores reales, no encapsular un PNG o JPEG salvo que sea un
  caso excepcional justificado.
- Se eliminan EXIF y otros metadatos personales de los raster publicados.
- El perfil de color de todo raster es sRGB.
- Los PNG de diagramas se exportan a 8 bits; no se usan PNG de 16 bits sin una razón
  técnica verificable.

La resolución se decide por el tamaño impreso, no por el DPI escrito en el archivo:

```text
ancho mínimo en píxeles = ancho final en mm / 25,4 x 220
```

Como referencia, a 15 cm de ancho se necesitan aproximadamente 1.300 px. Los
diagramas rasterizados y las cartas con texto fino deben superar ese mínimo; una foto
puede llegar a 150 ppp efectivos si su detalle lo permite. No se interpola una imagen
pequeña para aparentar más resolución.

⚠️ **Ese mínimo sirve al PDF, no a los otros entregables.** El pipeline recorta el
ancho: `tools/epub/optimizar_imagenes.py` reescala a `MAX_WIDTH = 1200` y convierte a
WebP con `quality=82`, y `tools/web/imagenes.py` genera variantes de 480, 768 y
1200 px en AVIF y WebP. Todo lo que exceda 1200 px es resolución para imprimir. El
máster se guarda a resolución de impresión y no se reduce para «aligerar la web»: de
eso se ocupan los dos scripts.

El peso normal de un SVG no supera 500 KB y el de una imagen raster no supera 2 MB.
Una carta o documento muy detallado puede excederlo si la legibilidad lo requiere.
Hoy lo superan dos figuras —`01-cap07-zonas-prd.png` y `06-cap03-el-anillo-maccready.png`—, que
se normalizan cuando se revisen.

## Inserción en Quarto

Cada figura de contenido vive en `imagenes/` del libro y se inserta con un pie
informativo, un identificador estable y un texto alternativo independiente:

```markdown
![La guiñada adversa: el aumento de resistencia del ala exterior desvía inicialmente el morro en sentido contrario al viraje](imagenes/05-cap04-guinada-adversa.svg){#fig-05-cap04-guinada-adversa fig-alt="Vista cenital de un planeador. Una flecha roja muestra la resistencia inducida hacia el lado contrario al giro deseado y una trayectoria discontinua muestra el giro deseado."}
```

- El pie explica qué aprende la persona lectora. No empieza por «Figura N» porque
  Quarto aporta la numeración.
- `fig-alt` describe la información visual que no debe perder un lector de pantalla.
  No duplica el pie ni contiene créditos, prompts o una receta de generación.
- **En una figura nueva**, el ID es `fig-` seguido del nombre del archivo sin
  extensión. Debe ser único, minúsculo, ASCII y en kebab-case. Manda el ID: si hay que
  elegir, se renombra el archivo para que coincida, nunca al revés.
- Las referencias internas usan exclusivamente `@fig-...`.
- No se renombra un ID ya publicado sin revisar sus referencias internas y externas.

⚠️ La regla anterior **no es retroactiva**: 33 de las 143 figuras actuales tienen un ID
que no coincide con su archivo (`01-cap02-certificado-aeronavegabilidad.svg` va con
`#fig-01-cap02-cofa-example`), y unos quince conservan el ID en inglés de la migración
desde AsciiDoc. Se corrigen al sustituir esas figuras, no antes: un ID publicado se
renombra con sus referencias, no por higiene. El caso raro es
`03-cap03-indices-estabilidad.jpg`, cuyo ID dice `cap10`; ése sí conviene revisarlo
porque induce a error al buscar la figura.

### Figuras que hay que corregir

Una figura publicada con un error no se retira mientras se rehace: se marca. Lleva la
clase `.corregir` y, al final del pie y en cursiva, qué está mal:

```markdown
![Alturas mínimas de seguridad. *(CORREGIR: en la viñeta del vuelo de ladera, el planeador debe estar a barlovento.)*](imagenes/01-cap05-alturas-minimas.svg){#fig-01-cap05-alturas-minimas .corregir}
```

El filtro `_extensions/orange-book-es/figura-corregir.lua` superpone a la imagen la marca
diagonal «EN REVISIÓN» («IN REVIEW» en la edición inglesa) en el PDF, el EPUB y la web, y
deja la nota fuera del índice de ilustraciones. En la edición inglesa la nota es
*(FIX: …)*. El filtro se activa en el `_quarto.yml` de cada libro que tenga figuras
marcadas, con `filters:` (`path: _extensions/orange-book-es/figura-corregir.lua`,
`at: post-quarto`); sin esa línea, la clase no hace nada. Al sustituir la figura se
quitan la clase y la nota.

Las figuras raster se insertan **sin `width` ni `fig-align`** y se maquetan bien con el valor
por omisión; las dibujadas por código llevan `width="100%"`. Una figura raster nueva no los
añade salvo que su composición lo pida; si los lleva, se usa `width` relativo (`70%`, `90%` o `100%`) y
`fig-align="center"`. Fijar uno solo por costumbre deja la colección con dos criterios
de maqueta.

`fig-alt` funciona en PDF, EPUB y paquete web: lo llevan las figuras SVG de los libros 01
a 09. Las demás no se reescriben solo para añadirlo.

## Prompts, fuentes editables y estados

Los prompts no se ponen en comentarios HTML dentro de los `.qmd`: el EPUB elimina
comentarios, pero el paquete web puede conservarlos. Si una figura generada o
regenerable necesita trazabilidad, se crea un archivo no publicado con el mismo nombre
que la figura y sufijo `.prompt.md`, en `prompts/` **fuera de `imagenes/`**:

```text
05-principios-vuelo/prompts/05-cap04-guinada-adversa.prompt.md
```

⚠️ La ficha va fuera de `imagenes/` porque **Quarto copia ese directorio entero al
paquete web** —se ve como `quarto/imagenes/` dentro del `.tar.gz`—, y una ficha allí se
publicaría junto a la figura. «No publicado» aquí no es una convención: es una ruta.
Al crear la primera ficha, comprobarlo sobre el entregable:

```bash
tar tzf build/web/05-principios-vuelo-*.web.tar.gz | grep -c '\.prompt\.md'   # 0
```

La ficha incluye tipo de figura, estado (`borrador`, `revision-tecnica` o `final`),
fecha, herramienta y versión, prompt, fuentes técnicas, licencia de las fuentes,
restricciones y persona que hizo la revisión técnica. El máster editable se conserva
junto a la ficha o en una ruta indicada por ella.

La ficha usa front matter YAML con `schema: 1` y el prompt como cuerpo Markdown:

```markdown
---
schema: 1
figura: 05-cap04-guinada-adversa.svg
tipo: diagrama-conceptual
estado: borrador
fecha: ""
herramienta:
  nombre: ""
  version: ""
fuentes:
  - referencia: ""
    licencia: ""
restricciones: []
revision:
  persona: ""
  fecha: ""
master_editable: ""
---

Prompt completo de la figura.
```

`figura` ata la ficha a su imagen aunque una de las dos se mueva o se renombre; el
nombre del archivo por sí solo no basta. `fecha` va vacía en la plantilla a propósito:
una fecha de ejemplo se copia tal cual y envejece sin que nadie lo note.

Los tres estados son `borrador`, `revision-tecnica` y `final`. Una figura ya publicada
que se regenera **vuelve a `borrador`** y necesita revisión técnica otra vez: el
estado describe la versión actual del archivo, no el historial de la figura.

`ilustra` puede crear y editar esta ficha. No sustituye una ficha YAML inválida:
se corrige primero en el repositorio para no perder trazabilidad. Nada valida hoy el
`schema: 1`; si se automatiza la comprobación, va con el resto de guardianes del CI.

El prompt de un diagrama generado pide siempre fondo blanco, estilo vectorial plano,
etiquetas en español y la paleta de esta guía. No se pide a IA texto largo, cálculos,
escalas ni documentos o logotipos oficiales.

### Prompt genérico para OpenAI

Esta plantilla sirve tanto para crear un diagrama nuevo como para sustituir un mockup
existente con un generador de imágenes de OpenAI, incluidos los modelos Terra o Sol
cuando estén disponibles. Se completa el bloque entre corchetes antes de enviarlo y
se guarda la versión final en la ficha `.prompt.md` de la figura.

```text
Genera una ilustración didáctica para un manual teórico de piloto de planeador SPL.

Tipo de figura: [diagrama conceptual / maniobra / vista en planta / perfil /
diagrama de flujo / otro].
Objetivo didáctico: [qué debe comprender la persona lectora].
Composición: [elementos, posiciones, orden de lectura y relaciones espaciales].
Etiquetas visibles exactas: [lista breve de textos en español].
Datos técnicos verificados: [valores, fuentes y unidades; omitir si no aplica].

Estilo: ilustración técnica vectorial plana sobre fondo blanco puro #FFFFFF. Líneas
limpias y uniformes; estructura, ejes y líneas guía en azul navy #003366; etiquetas
en gris oscuro #333333, con tipografía sans-serif legible. Sin sombras realistas,
degradados decorativos, texturas, efectos 3D, fondos fotográficos, marcas de agua,
logotipos ni texto ornamental.

Código de color obligatorio para fuerzas: sustentación azul #0066CC, resistencia roja
#CC0000, peso gris oscuro #333333 y tracción naranja #FF6600. Las zonas seguras usan
verde #2E7D32 y un estado o trayectoria de atención sin significado físico usa ámbar
#B26A00, que no aparece en la misma figura que el naranja de tracción. Todo el texto
va en gris #333333: el naranja no tiene contraste suficiente para una etiqueta. No
dependas solo del color: añade etiquetas, tipos de línea o formas distintivas. La
trayectoria por el aire es continua; la proyección sobre el suelo, discontinua; el
viento usa flecha hueca o azul.

Restricciones: todo el texto debe estar en español y ser breve. No inventes cifras,
escalas, símbolos aeronáuticos, procedimientos, logotipos ni detalles técnicos. No
incluyas texto de placeholder, palabras como MOCKUP o ToDo, ni referencias a archivos.
Entrega una composición apaisada [o proporción requerida], con espacio suficiente para
que las etiquetas se lean a 9 pt al imprimirse.
```

Cuando se modifique una imagen existente, se adjunta la imagen y se antepone este
bloque al prompt anterior:

```text
Conserva exactamente la composición, encuadre, geometría, sentido de las flechas,
relaciones espaciales, etiquetas, cifras y unidades de la imagen de referencia. No
añadas, elimines, traduzcas ni reinterpretes contenido. Cambia únicamente el acabado
visual para cumplir el estilo indicado. Si algún texto, dato o detalle técnico no se
lee con certeza, déjalo señalado para revisión humana en vez de inventarlo.
```

Esta variante no se usa para gráficos cuantitativos: polares, V-n, masa y centrado,
sondeos, ejes a escala y curvas verificables se reconstruyen en vector desde sus datos.

Una figura provisional debe llevar un estado visible fuera del entregable final. No
se publica un archivo que contenga `MOCKUP`, `FIGURA PENDIENTE`, `ToDo` ni referencias
al antiguo formato `.adoc`. Sustituirlo es una tarea editorial independiente; esta
guía no convierte automáticamente una figura existente en provisional.

## Procedencia, licencia y atribución

Antes de incorporar una figura se registra su origen y licencia. Para material propio
se identifica autoría y fecha; para una adaptación se identifica también la obra base
y su licencia, y qué se ha modificado. Que una fuente sea pública, gratuita o de un
organismo oficial no la convierte en reutilizable: la licencia de esta colección no se
propaga hacia atrás ni autoriza por sí sola a republicar material ajeno.

No se usan logotipos de AESA, EASA, ENAIRE ni de otros organismos como decoración o
para insinuar una aprobación. Una carta o documento oficial se reproduce solo cuando
su licencia o condiciones de uso lo permitan y su atribución sea completa.

## Revisión antes de publicar

Para cada figura nueva o sustituida, comprobar:

- [ ] La figura aporta una explicación que el texto necesita y ha pasado revisión
  técnica cuando contiene procedimientos, geometría, datos o escalas.
- [ ] El formato, perfil sRGB, resolución y peso son adecuados.
- [ ] Las etiquetas son legibles, están en español y el significado no depende solo
  del color.
- [ ] El pie, `fig-alt`, nombre e ID cumplen la sección de Quarto.
- [ ] La fuente, licencia, atribución y cualquier modificación están registradas, y la
  ficha `.prompt.md` está en `prompts/`, no en `imagenes/`.
- [ ] PDF: texto, líneas finas, numeración e índice de ilustraciones son legibles al
  100 % y en escala de grises.
- [ ] EPUB y web: la figura no desborda en pantalla estrecha, se ve sobre fondos claro
  y oscuro y conserva un `alt` útil.
- [ ] RAG: el pie aislado sigue explicando qué contenía la figura.
- [ ] El entregable publicable no conserva placeholders ni trazas de prompts.

La automatización de este control se incorporará en un cambio independiente. Mientras
no exista, quien cambie una ilustración compila y revisa al menos el libro afectado:
`make <libro>` produce sus cuatro entregables. No basta con que salga con 0 — toda esta
cadena falla en silencio (ver `CLAUDE.md`), así que hay que mirar los archivos.
