# Registro de cambios — 09. Navegación

**Si estudiaste con la publicación anterior**

De la edición `1.0-rc.2` de [VuelaLibre](https://vuelalibre.net/libros/navegacion/)
(21 de noviembre de 2026) a la `1.0.0-rc.2`.

* **Brújula (ejercicio 2.2, apartado a).** Al virar a la izquierda desde 090° hacia el norte,
  las lecturas van bajando. En este ejemplo empiezas a nivelar entre **035° y 040°**.
  Si esperas a los 320° de la solución anterior, ya te has pasado.
* **Carta (cap. 3).** El antiguo pósit sólo mencionaba 1.000 ft de margen sobre el
  obstáculo más alto. En alta montaña, la altitud mínima de área (AMA) deja **2.000 ft**.
* **Rumbos y viento (cap. 4).** El antiguo pósit llamaba rumbo a la **trayectoria
  verdadera (TC)** que trazas en la carta. Al corregir la deriva obtienes el **rumbo
  verdadero (TH)**. Para estimar la velocidad suelo con poca deriva, **resta la
  componente de cara y suma la de cola**.
* **Viento (ejercicio 6.2).** Al comparar el rumbo y la TAS con los datos del GNSS,
  sale viento de **056° a unos 19 km/h**. La solución anterior daba 050° porque
  mezclaba rumbo y trayectoria.
* **Antes de volar (cap. 7).** Para obtener el boletín de NOTAM y presentar el plan
  de vuelo, usa **ICARO** o acude a la oficina ARO. En Insignia VFR puedes consultar
  la ruta sobre la carta.
* **Transpondedor (cap. 7).** El pósit decía «En VFR pon 7000». En España, antes de entrar
  en cobertura de radar secundario sin instrucciones del control, selecciona **7000
  en vuelo no controlado** y **2000 en vuelo controlado**. Conserva el código que
  te asigne el control hasta que te indiquen lo contrario.
* **Plan presentado en vuelo (AFIL, cap. 7).** En España se reserva para casos
  excepcionales. La dependencia ATS debe recibirlo **al menos 10 minutos antes**
  de la hora prevista de entrada en un área de control o de cruce de una aerovía
  (y lo mismo para áreas y rutas con servicio de asesoramiento).

**Examen en España** · Navegación se examina por separado. Son **20 preguntas en
75 minutos** ([AltMoC de AESA](https://www.seguridadaerea.gob.es/sites/default/files/FOR-EFT-DT01_Alternative_Means_of_Compliance_Theoretical_knowledge_examination_for_SPL_BPL.pdf#page=6))
y apruebas con **15 aciertos**.

Este registro existe para que **un revisor no tenga que releer el libro entero**. Cada entrada dice
qué cambió, en qué capítulo, y si el cambio toca el contenido técnico o sólo la maqueta.

**Cómo leerlo si vas a revisar:** ve a la entrada de la versión que revisaste por última vez y lee
sólo las líneas "Qué releer" de las entradas posteriores. Si no revisaste ninguna, empieza por la
más antigua.

**Cómo escribirlo si cambias algo:** añade la línea bajo la versión en curso, nombrando el capítulo
(`cap07`, "Glosario", "Preliminares"). Un cambio que no altere lo que el lector aprende va en
*Maqueta y producción*, que el revisor puede saltarse. La versión sale de `version:` en
`_quarto.yml`, y de ella el estado editorial del libro (ver el README de la colección). **El CI
exige que la versión en curso tenga su entrada aquí**: subir la versión sin registrar qué cambió
rompe la compilación.

## [En curso]

## [1.0.0-rc.2] — 22 de diciembre de 2026

### Reimpresión del 25 de diciembre de 2026

Unifica el estilo de las ilustraciones y corrige las que tenían errores. La versión no cambia; la
fecha del libro, sí.

**Qué releer:** en cap05, las figuras del cono de alcance y del error deliberado, y la frase que
presenta esta técnica; en el Glosario, la entrada «Error deliberado».

#### Contenido

* **cap05 y Glosario, error deliberado** — la referencia lineal puede pasar **por el objetivo o junto a
  él**. Antes sólo decía «por él».

#### Figuras

* **cap05, error deliberado** — ahora es una vista desde muy arriba: la referencia es un río y el
  objetivo, una iglesia en su orilla. En la anterior, girar por la referencia no llevaba al objetivo.
* **cap05, cono de alcance** — se añade el triángulo que explica los 28,3 km de costado: el radio sigue
  siendo de 30 km, pero desde un centro desplazado 10 km. El círculo se traslada, no se deforma.
* **cap01, minuto de latitud y coordenadas** — los globos llevan costas reales, proyectadas desde sus
  coordenadas. El primero avisa de que el ángulo está muy exagerado.
* **cap02, tablilla de desvíos** — la foto pasa a dibujo, con las mismas correcciones.

#### Maqueta y producción

* **cap01, cap02, cap04, cap05 y cap06** — 11 figuras estrenan estilo, con fondo blanco y dibujo plano.
  Son vectoriales, así que se ven nítidas a cualquier tamaño, y en conjunto pesan menos de la mitad.
  La carta de ENAIRE y las fotos del GNSS y de la torre no cambian.

### Primera impresión, del 22 de diciembre de 2026

**Qué releer:** nada; sólo cambian enlaces, no el texto.

#### Maqueta y producción

* **Todos los capítulos y apéndice del syllabus** — las citas de 19 de las 22 notas al pie
  enlazan a la fuente oficial: el SERA y el Reglamento 2018/1976 (Part-SAO y Part-SFCL) en
  EUR-Lex, la CS-22 de EASA, el Reglamento de Circulación Aérea en el BOE, las secciones ENR 1.6
  y ENR 1.10 del AIP España y el AltMoC de AESA. El texto de las notas no cambia. Las otras tres
  son aclaraciones de cálculo del cap04 y no citan fuente. Las fuentes admitidas están en
  `tools/fuentes.yml`.

## [1.0.0-rc.1] — 18 de diciembre de 2026

**Qué releer:** en cap04, el cálculo del viento y los ejercicios 4.3 y 4.6. En cap07, el
transpondedor y el AFIL. Repasa también los dos pósits, la entrada «Squawk» del glosario y
las tarjetas Anki de ambos capítulos. Revisa además las soluciones de los ejercicios 1.3,
3.2, 5.3, 7.1 y 7.2.

### Corregido

* **cap04 y Anki** — se distingue la estimación de la deriva del cálculo exacto.
  La fórmula de la nota al pie ya tiene en cuenta el signo del viento de cola.
  En el ejercicio 4.6, la cuenta rápida da 42 minutos y el cálculo más preciso, 44.
* **cap07, glosario y Anki** — se aclara cuándo usar 7000 y 2000 en España y
  cuándo conservar el código asignado ([AIP España, ENR 1.6](https://aip.enaire.es/AIP/contenido_AIP/ENR/LE_ENR_1_6_es.html)
  y Reglamento de Circulación Aérea, apartado 4.6.5.3.1).
* **cap07 y Anki** — el plazo del AFIL incluye el cruce de aerovías y los supuestos
  de asesoramiento, como en el libro 07 ([AIP España, ENR 1.10](https://aip.enaire.es/AIP/contenido_AIP/ENR/LE_ENR_1_10_es.html)).
* **cap03** — en el ejercicio 3.2, la solución del apartado (b) acusaba al compañero de restar
  el terreno a la AMA, cosa que no hace. Ahora explica que sus 1.100 m son altura sobre
  el terreno de debajo, y que el margen sobre la AMA sigue siendo de 345 m.
* **cap05** — en el ejercicio 5.3, esperar a los 600 m no deja la mitad del alcance. Con el
  margen de llegada quedan unos 7 km de 19, poco más de un tercio.
* **cap07** — en el ejercicio 7.1, la opción de cruzar la clase D avisa de que, con esa base de
  nubes, sólo quedan 500 ft útiles dentro de la TMA. La de pasar por debajo recuerda que una RMZ
  sí exige radio.
* **cap07** — en el ejercicio 7.2, un plan sin DLA no dispara la fase de alerta: pasados 30
  minutos sobre la EOBT se cancela solo, como ya decía el propio capítulo.
* **cap01** — en el ejercicio 1.3, el ocaso de julio pasa de las 20:42 a las 19:42 UTC, que es lo
  que se ve en la Península. El enunciado aclara además que el aeródromo es peninsular.
* **cap06** — el ejercicio 6.1 trabaja con la HDOP y deja escrita la hipótesis de que el error
  vertical es vez y media el horizontal.

### Añadido

* **Registro de cambios** — el repaso compara los siete pósits y los ejercicios con
  la publicación anterior de VuelaLibre. La entrada de la primera candidata reúne
  las correcciones que ya incluía.

### Cambiado

* **cap02** — el ejercicio 2.1 cita la tabla de desvíos por su número, y el 2.2 deja de nombrar
  los 320º de la solución antigua.
* **cap04** — el ejercicio 4.4 presenta la regla del 2 % como aproximada y añade una nota: en
  atmósfera estándar la TAS sale de unos 97 km/h, no de 99.
* **cap05** — el ejercicio 5.1 conserva un decimal hasta el final (35,2 km), y así cuadra el
  38 % de alcance perdido.

## [1.0.0-rc.0] — 16 de diciembre de 2026

**Qué releer:** **todo el libro**, corregido tras la auditoría de diciembre de 2026: los siete
capítulos y sus ejercicios, el temario que faltaba, las entradas del glosario y las tarjetas Anki
que se citan abajo, y las figuras de cap02 a cap05 y cap07.
Revisa también la bibliografía.

### Corregido

* **Bibliografía** — se añaden el AIP España, el Reglamento (UE) n.º 748/2012 (Parte 21), los
  Reglamentos de Ejecución (UE) 2023/1770 y 2023/1771, la CS-22, la CS-ETSO (ETSO-C23, paracaídas),
  el Real Decreto 141/2026, el Doc 9432 de la OACI y la guía de fraseología de AESA (A-ASA-FRAS-01).
  Entre los anexos OACI más relevantes figuran ahora el 4, el 5 y el 10. La parte común es igual en
  los nueve libros (#89).
* **Apéndice del programa, examen** — según el AltMoC FOR-EFT-DT01 de AESA, Navegación
  tiene 20 preguntas en 75 minutos. Las asignaturas 05 a 08 pueden compartir un ejercicio
  de 48 preguntas en 96 minutos, con 12 preguntas por asignatura y calificación separada.
* **cap02, Ejercicio 2.2(a)** — virando por la izquierda desde 090º hacia el Norte, mandaba
  nivelar con la brújula en 320º, que es haberse pasado: la lectura que llega antes de 360 es
  040º (entre 035º y 040º, según el alabeo). Hallazgo TEC-01 de la auditoría del libro 09 de
  diciembre de 2026.
* **cap02, variación en la Península, y figura de los tres nortes** — decía «1º a 3º W», un dato
  de hace veinte años. Hoy va de unos 1º W en Galicia a unos 2º E en Cataluña y Baleares, con la
  línea agónica por el oeste de la Meseta y medio grado E en Madrid; en Canarias, de 2,5º a 4,5º W.
  Cambia unos 7'–10' al año hacia el Este (WMM2025 e IGRF-14). En la figura, el rótulo de la variación
  ya no pisa la flecha. Hallazgo TEC-02.
* **cap02, figura de la tablilla de desvíos** — era una tablilla en alemán que no casaba con la
  tabla del texto y tenía un salto de +9º entre dos filas. La sustituye la fotografía de la
  tablilla real de un ASK 21, con pie que explica cómo se lee, y el texto ya no dice que todas se
  presentan en dos columnas. Hallazgo COH-02.
* **cap03, figura de la carta AMA** — no era una carta de ENAIRE, sino una imagen inventada, sin
  barra de escala y con datos y topónimos falsos. La sustituye un recorte real de la hoja LE2 de la
  carta VFR 1:500.000 (edición 2025, información aeronáutica a 20-MAR-2025). El texto decía que la
  cifra pequeña de la AMA va en superíndice; en la carta va abajo, a la derecha, y así lo dicen
  ahora el texto, la tabla y el Ejercicio 3.2. Tampoco remite ya a la barra de escala de la figura,
  sino a la que trae cada hoja en el margen. Hallazgo TEC-03.
* **cap04, cadena de rumbos, resumen y Anki** — la variación se aplicaba a la trayectoria
  (`MH = TC ± VAR`), cuando se aplica al rumbo: `MH = TH + VAR_W` o `MH = TH − VAR_E`. En el
  resumen, TC es la trayectoria verdadera, no el «rumbo verdadero». Hallazgo COH-01.
* **cap04, cara del viento del computador** — la figura dibujaba los arcos de TAS como círculos
  centrados en el ojal, lo que no permite leer ninguna velocidad suelo. Se rehace con la regleta,
  sus arcos y sus radiales de deriva, y con los datos del triángulo de velocidades (GS 78 km/h,
  WCA 13º). Los pasos fijan el método de la marca arriba. Hallazgo TEC-04.
* **cap04, velocidad suelo y resumen** — el ángulo α se mide desde la trayectoria, no desde el
  rumbo, y `GS ≈ TAS ± V·cos α` es una aproximación que vale con derivas pequeñas: la exacta lleva
  `TAS·cos(WCA)`. En el Ejercicio 4.6, con 15º de deriva, la GS real es de unos 58 kt y el ETE de
  unos 44 min. Hallazgo TEC-05.
* **cap05, cono de alcance con viento, figura y Glosario** — decía que el viento convierte el
  círculo en un óvalo, y la figura dibujaba una curva que de costado llegaba más lejos que en aire
  en calma. A TAS constante, el aire se mueve entero durante el planeo: el círculo conserva su
  radio y se desplaza a favor del viento. Con las cifras del capítulo, 20 km de cara, 40 km a
  favor y 28,3 km de costado. Mismo hallazgo TEC-05; coherente con el libro 07, capítulo 5.
* **cap05, remisión al libro 07** — la polar está en su capítulo 2, y el planeo final, en el 5.
  Hallazgo L07 de la issue transversal de derivados.
* **cap06, Ejercicio 6.2** — el ángulo del viento, medido desde la trayectoria, se restaba del
  rumbo, y salía 050º en lugar de 056º. Se descompone todo sobre el morro: viento de unos 056º /
  18–19 km/h. El enunciado dice ya que el rumbo de 090º es verdadero, corregido de variación y
  desvío. Hallazgo TEC-06.
* **cap07, transpondedor, resumen y Anki** — llevarlo encendido si está operativo no es «la
  práctica correcta», sino una obligación de SERA (SERA.13001(a)), con la exención para
  aeronaves sin suministro eléctrico suficiente fuera de las zonas obligatorias. Dónde es
  obligatorio no depende de la clase de espacio: en España, a FL145 o más, en siete TMA y en las
  TMZ (AIP, ENR 1.6), como en el libro 01. Hallazgo NOR-01 (y COH-01 del libro 01).
* **cap07, fuentes oficiales, resumen y Anki** — el plan de vuelo y los NOTAM (PIB) no se
  presentan ni se consultan en Insignia VFR, que es el visor de cartas, sino en ICARO o en la
  Oficina ARO (AIP, ENR 1.10); la meteorología oficial es la de AEMET. Hallazgo NOR-02.
* **cap07, servicios al VFR por clase, y Anki** — la cita es SERA.6001 y su apéndice 4, no
  SERA.8001. Hallazgo NOR-03.
* **cap01, Ejercicio 1.1** — prometía un préstamo de minutos en la resta de latitudes y las
  cifras no lo pedían. Ahora va de 41º 12' N a 39º 54' N: 1º 18', 78 NM. Hallazgo PED-01.
* **cap02, brújula, tablilla y errores dinámicos, Glosario y Anki** — se añade cuándo es obligatoria
  la brújula (Part-SAO), cuándo la tablilla (CS-22, salvo desvío menor de 5º) y el máximo de 10º,
  o 15º con radio o motor, de una brújula compensada. Los errores de viraje y aceleración se dan
  para el Hemisferio Norte, y su magnitud depende del alabeo. Hallazgo NOR-04.
* **cap03, proyecciones y recuadro de la AMA** — la carta VFR no es UTM; la Lambert se presenta con
  sus dos paralelos estándar. El recuadro de la AMA pasa a ser de seguridad y la distingue de los
  mínimos VFR sobre el terreno (SERA.5005(f)). Hallazgo TEC-07.
* **cap06, altitud GNSS y número de satélites, Glosario y Anki** — tres satélites dan posición en
  dos dimensiones, con la altitud supuesta. La altitud GNSS y la del altímetro difieren aunque el
  receptor corrija el geoide: el altímetro depende del QNH y de la temperatura real frente a la
  ISA. Hallazgo TEC-08.
* **Temario que faltaba, resúmenes, Glosario y Anki** — viento escrito verdadero y hablado
  magnético (cap04); la regla del reloj como seno del ángulo (cap04); puntos de notificación VFR y
  símbolos de aeródromo, RMZ y TMZ (cap03); EGNOS/SBAS, RAIM, *jamming* y *spoofing* (cap06); y,
  en cap07, IDENT sólo a petición, los supuestos de plan de vuelo de SERA.4001(b), ARR, DLA,
  AFIL, el asesoramiento anticolisión a petición en clases C y D y los 250 kt. El apéndice recoge
  el 75 % de aciertos necesario para aprobar. Hallazgo SYL-01.
* **cap04 y cap05, cifras y términos** — los 5º de error en 100 km son casi 9 km (8,7), no 8;
  la técnica de apuntar a un lado es el *aiming off*, no el *dog-leg*. Hallazgo PED-02.
* **Figuras de cap04, cap05 y cap07** — la regla del 1 en 60 dibuja el desvío a la derecha, como el
  Ejercicio 4.5, y sus rótulos ya no pisan las líneas, igual que en la triangulación. El pie de la
  torre dice que es la de Fuentemilanos y que una torre no hace controlado un aeródromo. Todas las
  figuras llevan texto alternativo. Hallazgo COH-02.
* **Erratas** — `kts` por `kt`; «2.7» por «2,7»; «Oriente» por «Orienta»; Baleares, Ceuta, Melilla
  y Canarias en los husos horarios; BeiDou; «Control de Tránsito Aéreo»; la ortodrómica que sigue un
  meridiano o el ecuador no cambia de rumbo. Hallazgo ED-01.
* **cap07, recuadro de normativa del plan de vuelo, y Anki** — el servicio de control al VFR se da
  en clases C y D, porque la B no se usa en España; la clase E por sí sola no exige plan de vuelo,
  radio ni autorización, pero sí una FPMZ, una RMZ o una TMZ. Como el glosario del FPL, hallazgo
  NOR-04 de la auditoría del libro 07 de diciembre de 2026.
* **cap07, resumen de servicios al VFR por clase, y Anki** — decía que en «F y G» sólo hay
  servicio de información de vuelo; la F, como la B, no se usa en España, así que queda la G.
  La tabla del capítulo ya listaba sólo A, C, D, E y G.
* **Reconocimientos (preliminares)** — la titulación de Pedro Berlinches decía «FES(A)», una
  errata: es «FE(S)», examinador de vuelo de planeador. Común a los nueve libros. Hallazgo ED-02h
  de la auditoría del libro 02.
* **Glosario, FPL** — el servicio de control al VFR se da en clases C y D, porque la B no se usa en
  España; la clase E por sí sola no exige plan de vuelo, radio ni autorización, pero una FPMZ pide
  plan de vuelo, una RMZ radio y una TMZ transpondedor. Común a los libros 04, 07 y 09. Hallazgo
  NOR-04 de la auditoría del libro 07 de diciembre de 2026.

### Cambiado

* **Redacción del libro** — repaso de la prosa capítulo a capítulo, sin cambiar contenido. Las
  referencias de artículo pasan a notas al pie. Capítulo 1: el reloj de Part-SAO, la definición
  de noche de SERA y la habilitación nocturna de TMG, a nota; minúsculas en ecuador, paralelos y
  milla náutica; millares con punto. Capítulo 2: comillas españolas, minúsculas en norte,
  variación, desvío y tablilla, y el mnemotécnico del viraje con su «SÍ» acentuado y en lista.
  Capítulo 3: las dos listas de la proyección y de la escala salían pegadas al párrafo en el PDF
  y el EPUB, por falta de una línea en blanco; comillas españolas, millares con punto y el
  apartado «Entendiendo la escala» pasa a «La escala».
  Capítulo 4: «La Fórmula Mágica» del resumen pasa a «La cadena de rumbos» y «Regla del 60» a
  «Regla del 1 en 60»; las fórmulas de la regla llevan «Desvío» con tilde; minúsculas en deriva,
  variación, desvío y rumbos; términos ingleses en cursiva y rayas sueltas a comas o paréntesis.
  Capítulo 5: dos líneas casi paralelas se cortan en un ángulo muy agudo, no «muy abierto», en el
  texto, el pie y la figura de la triangulación; el resumen deja de gritar en mayúsculas; *handrails*
  y *uncertainty of position* en cursiva; comillas españolas y rayas a comas o paréntesis.
  Capítulo 6: la lista de constelaciones salía pegada al párrafo, por la misma falta de línea en
  blanco; «PDA o tablet» pasa a «ordenador de planeo o tableta»; *loggers* y *backup* en cursiva;
  WGS-84 con guion; comillas españolas y rayas a paréntesis.
  Capítulo 7: el recuadro del plan de vuelo, en lista y en tres párrafos, con SERA.4001(b) en nota;
  «DEBES» y «ES OBLIGATORIO» en minúscula; «búsqueda y salvamento», como en el resto de la
  colección; una viñeta de la entrada salía fuera del recuadro por un «>» que faltaba; el apartado
  «Operando en espacios especiales» pasa a «Espacios aéreos especiales».
  Introducción, glosario y apéndice: comillas españolas, una raya sin cerrar y *dead reckoning* en
  cursiva. Las definiciones comunes con otros libros no se tocan.
* **Reconocimientos (preliminares)** — se explica qué significa la marca ✓: quien la lleva ha
  revisado el libro con criterio de instructor, lo que no certifica cada afirmación técnica ni
  normativa. La frase de los autores de los manuales clásicos se separa de la lista de revisores.
  Común a los nueve libros. Hallazgos PED-03 y PED-13 de la auditoría del libro 03.
* **Bibliografía, ediciones** — el *Glider Flying Handbook* lleva su año (2024), las *Easy Access
  Rules for Sailplanes* su revisión (septiembre de 2020) y el libro de Reichmann su editorial y año
  (Paraninfo, 1992). Común a los nueve libros. Hallazgo PED-12 de la auditoría del libro 03.
* **Bibliografía, anexos de la OACI** — el Anexo 3 (servicio meteorológico para la navegación
  aérea) pasa a la lista de los más relevantes para el piloto de planeador. Común a los nueve
  libros. Hallazgo PED-12 de la auditoría del libro 03.

### Maqueta y producción

* **Glosario** — las entradas van en sangría francesa: el término arranca en el margen y el resto de
  la entrada se sangra.

## [1.0-rc.2] — 21 de noviembre de 2026

**Qué releer:** nada. El contenido no cambia respecto a la `1.0-rc.1`: sólo el índice alfabético
del PDF, que es maqueta.

### Maqueta y producción

* **Índice alfabético del PDF** — cada entrada usa el rótulo del glosario, no su equivalente inglés ni la clave de búsqueda más larga. Las siglas aparecen por la sigla y por su desarrollo («CTR» y «Zona de control»). El cambio está en el filtro común `glosario-enlaces.lua` y afecta a los nueve libros (#46).

## [1.0-rc.1] — 18 de noviembre de 2026

> **El libro pasa a candidato de versión.** Los instructores revisores han dado su visto bueno al
> contenido completo. A partir de aquí la revisión técnica está hecha y lo que quede serán retoques
> hasta la `1.0.0`: correcciones puntuales, maqueta e ilustraciones. Lo que **no** entra ya en un
> `rc` es materia nueva sin revisar.

**Qué releer:** nada. El texto no cambia respecto a la `0.9.6`.

### Maqueta y producción

* **Reconocimientos** — Pedro Berlinches, Luís Ferreira, Encarnación Novillo-Fertrell, Carlos Bravo y Sergi Pujol aparecen ya con su ✓ de validación técnica en este libro.
* **Estado editorial** — los candidatos de versión dejan de salir como «En revisión» y pasan a «Candidato de versión» en la marca de agua, la portadilla y el aviso del EPUB. La nota dice que la revisión técnica por los instructores está completada.

## [0.9.6] — 2 de octubre de 2026

**Qué releer:** la **licencia** de los preliminares y la **Bibliografía**, que corrige la entrada de SERA y añade la lista de normas citadas en la colección.

### Corregido

* **Bibliografía, SERA y Real Decreto 1180/2018** — la entrada de SERA decía que «en España se aplica
  mediante el Real Decreto 552/2014». SERA es un reglamento de la UE y se aplica directamente, sin
  transposición; y el RD 552/2014 está derogado desde el 11 de noviembre de 2018 por el Real Decreto
  1180/2018, que es quien lo desarrolla hoy. Se corrige la entrada y se añade una para el RD
  1180/2018. Hallazgo NOR-02 de la auditoría del libro 01.
* **Bibliografía, normas citadas** — la bibliografía no recogía buena parte de las normas que
  citan los capítulos. Se añade una lista de normas consolidadas con su enlace (Reglamentos
  2018/1139, 1178/2011, 1321/2014, 2017/373, 2150/2005, 996/2010, 376/2014, 2015/1018, 300/2008,
  2015/1998 y 785/2004; Leyes 48/1960, 209/1964 y 2/2024; Reales Decretos 184/2008, 1088/2020,
  1189/2011 y 1029/2025; Orden FOM/1687/2015), el enlace consolidado de la Ley 21/2003 y los anexos
  17 y 18 entre los más relevantes. El 2018/1976 se cita como Reglamento de Ejecución. Hallazgo
  NOR-18 de la auditoría del libro 01.
  La lista ya no se presenta como «versiones consolidadas»: los enlaces llevan a la norma original,
  desde la que EUR-Lex y el BOE dan acceso a la consolidada (hallazgo NOR-10 de la auditoría del
  libro 02).
* **Licencia (preliminares)** — el syllabus se atribuía a «EASA-FCL»; el AMC1 SFCL.130 pertenece a
  la Part-SFCL. Hallazgo NOR-19 de la auditoría del libro 01; el rótulo «Validación por AESA» se
  mantiene.

## [0.9.5] — 7 de agosto de 2026

**Qué releer:** **nada.** El único cambio es el enlace del apéndice del syllabus y su QR; ni el texto ni las figuras cambian.

### Maqueta y producción

* **Apéndice del syllabus, «Ponte a prueba»** — el enlace pasa de `/tests/` a `/examenes/`; el PDF añade un QR hacia la misma página. No cambia lo que se estudia.

## [0.9.3] — 4 de agosto de 2026

> **La ampliación más grande que ha tenido este libro.** Pasa de 6.800 a 15.600 palabras y de 7 a 15
> figuras, con 20 ejercicios resueltos y 4 tablas donde no había ninguna. Se mantiene en **En
> revisión**: el material es nuevo y todavía no lo ha visto un instructor. La `0.9.2` no llegó a
> publicarse; su contenido sale en esta versión.

**Qué releer:** **los siete capítulos.** El libro pasa de 6.800 a unas 15.600 palabras y de 7 a 15 figuras. Lo sustancial es nuevo, no reescrito: **20 ejercicios resueltos** repartidos por los siete capítulos, **cuatro tablas** (equivalencias de unidades en cap01, tablilla de desvíos en cap02, lecturas de carta en cap03 y servicios por clase de espacio aéreo en cap07) y tres apartados que no existían: **el computador de vuelo** (cap04), **el cono de alcance y el error deliberado** (cap05) y **la altitud geométrica del GNSS frente a la barométrica** (cap06). Si sólo vas a releer dos cosas: el cap04 entero y el apartado del cono de alcance del cap05, porque son los que traen cálculo nuevo.

### Añadido

* **Todos los capítulos — 20 ejercicios resueltos** en un bloque nuevo, `::: {.ejercicio}`. Enunciado con cifras, procedimiento paso a paso y resultado. Cubren cadena de rumbos en los dos sentidos, descomposición del viento, tramo completo de la planificación al ETA, recálculo de ETA en vuelo, regla del 1 en 60 con ángulo de cierre, alcance de planeo con viento y con fineza degradada, lectura de cuadrícula AMA, escala de carta, conversión de unidades, hora del ocaso, DOP y deducción del viento a partir del GNSS.
* **cap01 — tabla de equivalencias** (NM, km, sm, nudos, pies, grado de latitud) con sus atajos mentales; apartado sobre cómo se escriben y se leen las coordenadas; cifra concreta de la diferencia entre ortodrómica y loxodrómica (97 m en 500 km a 41º N); conversión local↔UTC.
* **cap02 — la tablilla de desvíos como tabla**, con las doce filas y la explicación de sus signos; el origen físico común de los dos errores dinámicos; la magnitud del error de viraje, del orden de la latitud del lugar.
* **cap03 — tabla de lecturas de carta** (zonas P/R/D, límites verticales, obstáculos, AMA, tendidos, parques eólicos); de dónde salen los 5 km y las 2,7 NM por centímetro; la preparación de la carta en tierra.
* **cap04 — apartado nuevo «El computador de vuelo»**: cara de cálculo y cara del viento con su procedimiento, y su relación con los ordenadores de planeo actuales. Separación explícita entre trayectoria y rumbo; la regla del reloj para descomponer el viento; distinción entre ETE y ETA; el **ángulo de cierre** en la regla del 1 en 60, que faltaba.
* **cap05 — apartado nuevo «El cono de alcance»** ($D = h \cdot L/D$, corregido por viento con el factor GS/TAS y con margen de llegada) y **«El error deliberado»**; cadencia de fijación de posición; el apartado del desvío. Se marca el reparto con el Libro 7, que conserva la polar, el seguimiento del planeo final y el punto de no retorno.
* **cap06 — la altitud del GNSS no es la del altímetro**: geométrica sobre el elipsoide frente a barométrica, con la advertencia de que los límites de espacio aéreo y la AMA se comprueban con el altímetro. La DOP como multiplicador del error.
* **cap07 — tabla de servicios por clase de espacio aéreo** al VFR, concordante con la del Libro 1, cap07; regla de uso del squawk y el riesgo de pasar por 7500 al girar las ruedas; el reloj del plan de vuelo en UTC.
* **cap03 y cap07 — las fuentes oficiales, con sus enlaces.** Aportación del instructor revisor. En cap03, de dónde se descarga la carta vigente ([https://aip.enaire.es/AIP/CartasInsigniaImpresas-es.html](https://aip.enaire.es/AIP/CartasInsigniaImpresas-es.html)) y por qué una carta vieja no avisa de que lo es. En cap07, apartado nuevo sobre qué es un NOTAM y dónde se consulta y se presenta el plan de vuelo: **Insignia VFR** de ENAIRE ([https://insigniavfr.enaire.es/](https://insigniavfr.enaire.es/)), con la advertencia de que las aplicaciones de planificación que todo el mundo usa **no son fuente oficial**. Son los primeros enlaces en el cuerpo de un capítulo de la colección; siguen el patrón de `bibliografia.qmd`, que imprime la URL para que sirva también en papel.
* **Glosario** — diez entradas nuevas: AIP y NOTAM (copiadas literales del libro 1), altitud geométrica, coeficiente de planeo (copiada literal de los libros 5 y 7), componente cruzada, computador de vuelo, cono de alcance, error deliberado, ETA y ETE. De 53 a 63.

### Cambiado

* **cap01, cap04 y cap05 — sustituidas las tres ilustraciones provisionales** que seguían pendientes desde la auditoría de julio (`09-cap01-coordenadas`, `09-cap04-triangulo-viento`, `09-cap05-triangulacion`). El triángulo de velocidades va ahora **acotado en km/h y en nudos**, que era lo que pedía el informe.
* **cap02 — el error de viraje** deja de ser sólo cualitativo: se añade su magnitud aproximada y el procedimiento de nivelar y ajustar después.

### Maqueta y producción

* **Bloque `.ejercicio` nuevo** en los cuatro entregables: `ejercicio.typ` para el PDF, `epub-estilos.html` para el EPUB, `tools/rag/rag.lua` para el Markdown de RAG —donde cada ejercicio se asciende a apartado propio para que el troceador lo recupere entero— y `book-web.css` en el repositorio del sitio. No es un quinto recuadro del temario: la taxonomía de cuatro títulos no se toca.
* **Ocho figuras nuevas y dos sustituidas**, generadas por código desde `tools/figuras/`, con la paleta y la tipografía de `GUIA_ILUSTRACIONES.md`. Se estrena `09-navegacion/prompts/` con una ficha por figura.
* **Guardián nuevo en el CI**: el número de bloques `.ejercicio` de los `.qmd` debe coincidir con el de apartados del Markdown para RAG. Se amplía también la lista de TeX crudo vigilado.
* **Los decimales de las fórmulas, corregidos.** `0{,}75` llegaba a Typst como `0 comma 75`, y `comma` es un operador que compone con espacio detrás: los 67 decimales de la colección salían impresos como «0, 75». Ahora se escriben `\text{0,75}`, que Typst compone pegado. Afecta también al libro 07.
* **`\mathbf` se colaba sin traducir en el Markdown para RAG** —23 veces— porque no estaba en la lista de TeX crudo que vigila el CI. Traducido en el filtro y añadido al guardián, junto con `\mathit` y `\quad`.
* **Las matemáticas del paquete web, en MathML.** Quarto las emitía en TeX crudo y cargaba MathJax desde un CDN; el sitio publica el cuerpo de la página dentro de su propia plantilla, así que ese script nunca llegaba y el lector veía el TeX. Ahora las resuelve pandoc al compilar y el paquete queda autocontenido.

## [0.9.1] — 2 de agosto de 2026

**Qué releer:** **Glosario, entradas «IGC», «Espacio aéreo controlado» y «FPL».** El fichero `.igc` no es «infalsificable»: la firma hace detectable la manipulación. «Espacio aéreo controlado» sólo hablaba de las clases C y D: añade la A, donde no se admite VFR, y la B.

### Cambiado

* **Glosario, entradas «FPL», «IAS» y «Squawk»** — «FPL» adopta la del libro 04, que detalla espacios aéreos y contenido del plan, sin perder la obligación en vuelos que cruzan frontera. «IAS» conserva el encadenado IAS → TAS → GS y añade la referencia a los límites aerodinámicos del libro 03. En «Squawk», el 7600 se glosa como «fallo de radio, NORDO».
* **Glosario, entrada «FPL»** — se ancla en **SERA.4001 b)** y se añade el caso de las áreas o rutas designadas por la autoridad competente. El resto queda igual, verificado contra el Reglamento.
* **Glosario, rótulos de `SERA` y `Transpondedor`** — `SERA` pone el español delante, como el libro 01; `Transpondedor` recoge la sigla XPDR, que sólo estaba en el libro 04.
* **Glosario, rótulos de `AMA`, `DOP`, `GNSS` y `GPS`** — completan el par español/inglés. `GNSS` y `GPS` estaban cada uno en un idioma distinto siendo entradas contiguas.

### Corregido

* **Glosario, entrada «IGC»** — el fichero `.igc` no es «infalsificable»: la firma digital hace **detectable** cualquier manipulación, que es una propiedad distinta y más modesta.
* **Glosario, entrada «Espacio aéreo controlado»** — sólo hablaba de las clases C y D. Añade que en clase A no se admite VFR y que la clase B también exige autorización, con la nota de que en España no se emplea.
## [0.9.0] — 1 de agosto de 2026

**Qué releer:** **cap01, cap02, cap04, cap05, cap06 y cap07.** Se incorporan e integran nuevas ilustraciones y gráficos en español para coordenadas, tablilla de desvíos, triángulo de viento, triangulación, dispositivo GNSS en cabina e interacción con ATC/ATS, y se aclara la responsabilidad del PIC en aeródromos no controlados.

### Añadido

* **cap01, cap02, cap04, cap05, cap06, cap07** — sustitución e integración de nuevas ilustraciones técnicas en español (`09-cap01-coordenadas.jpg`, `09-cap02-tablilla-desvios.jpg`, `09-cap04-triangulo-viento.jpg`, `09-cap05-triangulacion.jpg`, `09-cap06-gnss-cabina.jpg`, `09-cap07-atc.jpg`).
* **cap07** — precisión sobre la responsabilidad del PIC respecto a las decisiones en aeródromos no controlados aun contando con servicios de información.

### Estado en esta versión

* 7 capítulos y 3 apéndices, entre ellos el glosario y la bibliografía.
* Estado editorial: **En revisión**, deducido de la versión 0.9.0.
* El texto y las ilustraciones principales están completos; pasa a fase de revisión técnica.

## [0.8.8] — 29 de julio de 2026

**Qué releer:** **cap04, terminología de la brújula**, y **cap01 y cap03, sus resúmenes.** Se matizan dos afirmaciones que el postit daba
como absolutas y el cuerpo del capítulo ya enunciaba con más precisión: la equivalencia entre minuto
de latitud y milla náutica, y la relación entre línea recta y ortodrómica en la proyección Lambert.
No cambia ningún dato: cambia el grado de certeza con que se enuncian.

### Cambiado

* **cap04** — corregido un falso amigo: *compass* se había traducido como «compás», que en español
  es el instrumento de dibujo. El instrumento magnético es la **brújula**, y así lo llama el resto
  del libro (el cap02 se titula «Magnetismo y brújulas»). Afecta al enunciado y a la solución del
  ejercicio 1, a la regla nemotécnica —ahora «Oeste, la brújula marca de más», que pierde la rima
  con «compás»— y al resumen, donde **CH** pasa a leerse «Rumbo de Brújula».
* **cap01** — el resumen decía «1 minuto de Latitud es **siempre** 1 Milla Náutica». Ahora dice que
  **equivale** a 1 NM y explica por qué: la milla náutica se definió como el minuto de arco de
  meridiano. Misma precisión en la entradilla de objetivos y en el cuerpo del capítulo.
* **cap03** — el resumen decía «una línea recta **es** una ortodrómica». Ahora dice que **se
  aproxima mucho** a una ortodrómica, que es lo que ya afirmaba el cuerpo del capítulo («se aproxima
  mucho a un círculo máximo»).

## [0.8.7] — 27 de julio de 2026

**Qué releer:** **cap04, cadena de rumbos y ejercicios.** Se retiran atribuciones concluyentes sobre bancos y tipos de preguntas de examen. El contenido técnico no cambia.

### Cambiado

* **cap04** — se conservan las notaciones alternativas y los ejercicios de estima sin atribuirlos a bancos ni preguntas de examen.

### Maqueta y producción

* **Maquetación Typst** — corrección del solapamiento en páginas de parte, ajuste de la marca de agua «En revisión» y ordenación del índice alfabético sin tildes.

## [0.8.6] — 22 de julio de 2026

**Qué releer:** **Glosario.** Se normalizan las referencias a capítulos en las definiciones. El temario no cambia.

### Cambiado

* **Glosario** — se eliminan las referencias redundantes a capítulos en las definiciones de términos y acrónimos.

## [0.8.5] — 19 de julio de 2026

**Qué releer:** **cap04, navegación por estima.** Se restauran las fórmulas de rumbos, deriva, velocidad suelo y tiempo que la migración dejó duplicadas o eliminó. **Preliminares, página de licencia.** Cambia el aviso de estado editorial.

### Cambiado

* **cap04** — las fórmulas `stem` originales se restituyen como matemáticas Quarto: cadena TC→TH→MH→CH, ejemplo de variación y desvío, componentes del viento, deriva, velocidad suelo, tiempo/distancia/velocidad y resumen.

### Maqueta y producción

* **Marca de agua** — «CREANDO ILUSTRACIONES» se compone ahora en dos líneas para evitar que la palabra se rompa.
* **Licencia** — el aviso de «Creando ilustraciones» añade «NO HA SIDO REVISADO» para dejar claro que el texto aún no ha pasado revisión técnica.
* **Post-it** — se cambia `text()` por `set text` para que las matemáticas dentro de los post-it funcionen con el motor matemático de Typst.
* **RAG** — se añade un filtro `Math` en `rag.lua` que convierte las fórmulas TeX a texto legible en el Markdown para RAG.

### Maqueta y producción

* **Créditos** — se añade un espaciado vertical (`v(1.5em)`) al bloque de créditos en la maquetación Typst para evitar que queden demasiado juntos con el contenido adyacente.
* **Colofón** — se homogeneiza el texto del colofón en todos los libros para que sea idéntico al de Derecho Aéreo, incluyendo la referencia dinámica al repositorio y el uso de Quarto y la extensión `orange-book-es`.
* **Índice alfabético** — generación automática de un índice de términos al final del libro para la versión PDF (Typst), utilizando el paquete `in-dexter` y referenciando los términos del glosario a 3 columnas.
* **Enlaces al glosario** — enlace automático en el PDF (Typst) de la primera aparición de cada término y acrónimo del glosario en el cuerpo de cada capítulo.
* **Glosario** — se eliminan las referencias redundantes a capítulos en las definiciones.

## [0.8.4] — 18 de julio de 2026

**Qué releer:** **Preliminares, página de licencia.** El temario no cambia.

### Cambiado

* **Licencia** — la mención institucional pasa de «avalado por AESA» a «temarios validados por
  AESA», siguiendo la formulación indicada por AESA.

## [0.8.3] — 18 de julio de 2026

**Qué releer:** **Glosario:** 8 definiciones alineadas con el libro 1. **Preliminares, página de licencia.** Normalizadas las remisiones a otros libros en `cap04` y `cap07`. El temario no cambia.

### Cambiado

* **cap04**, **cap07** — referencias a otros libros: se completa el título donde antes solo aparecía el número.
* **Glosario** — 8 definiciones (AGL, AMSL, ATC, ATS, EOBT, FIS, SERA, TMZ) normalizadas con el glosario canónico del libro 1; retiradas las etiquetas `(Mencionado en: ...)`.
* **Licencia** — el libro pasa a **CC BY-SA 4.0**: mantiene atribución y añade la
  obligación de compartir las adaptaciones bajo la misma licencia o una compatible.

## [0.8.2] — 17 de julio de 2026

**Qué releer:** **Los títulos tocados, el epígrafe y el alcance de las secciones marcadas; ni una
línea del temario.** El texto de los capítulos no cambia. Lo que cambia son decisiones editoriales
—la cita de apertura y qué queda señalado como ajeno al examen—, y se confirman en un minuto.

Los títulos de capítulo se comían el paréntesis en inglés que trae el syllabus. El syllabus es la
raíz del proyecto y el título copia su entrada; sólo se le aplica la norma española de mayúsculas y
los términos ingleses van en cursiva. El CI lo comprueba ahora en los 76 capítulos de la colección.

### Cambiado

* **Título de `cap04`** — «Navegación por estima (*dead reckoning*)», como en el syllabus.
* **cap06, «Los Registradores IGC (Loggers)»** — la sección queda marcada entera como «Más allá del
  examen», sobre fondo gris. Antes la marca era sólo una entradilla al principio y no se veía dónde
  acababa el material avanzado. El resumen del capítulo queda fuera del gris, como manda la
  convención: este material no se recoge en el post-it.
* **Epígrafe** — el libro abre ahora con una cita propia, de Séneca,
  elegida para esta asignatura. Los 9 libros compartían la misma cita de Frank Borman,
  que además pertenece a Factores Humanos.

### Maqueta y producción

Nada de esto altera lo que el lector aprende; el revisor puede saltárselo.

* **Los post-it y los créditos se componían en serifa, no en palo seco.** Typst no empotra
  Libertinus Sans —sólo la Serif—, la fuente estaba en la máquina de desarrollo y no en el servidor
  que publica, y Typst no avisa cuando le falta una: compone con otra y sigue. Los PDF publicados
  llevaban meses así. Ahora la fuente viaja en el repositorio y el CI falla si alguna no llega.
  Cambia el aspecto de los resúmenes de capítulo y de los créditos; el texto no.
* **La página de créditos se rediseña.** Salía amontonada y con un tercio del papel en blanco
  debajo. No era la interlínea —135,8 %, dentro de la banda recomendada—: eran el cuerpo a 8,5 pt,
  los párrafos un 27 % más juntos que en el libro y, sobre todo, unos rótulos de sección que eran
  negrita suelta, sin nada que los separase del texto. Ahora los rótulos son encabezados de verdad
  (en el EPUB también se pueden estilar, que antes no), la licencia lleva su distintivo de Creative
  Commons y sus condiciones a dos columnas, la exención de responsabilidad va en un recuadro ámbar y
  el aval en uno gris. Sigue cabiendo en una página, y ahora el CI lo comprueba.
* **Se retira «Fuentes y agradecimientos» de la página de créditos.** No se pierde nada: la
  bibliografía ya acredita el *Glider Flying Handbook* de la FAA —y dice que es la fuente de buena
  parte de las ilustraciones—, y los reconocimientos ya acreditan a Iñaqui con sus
  credenciales. Era una duplicación, y es la que hacía que la página no cerrase.
* El índice, la lista de ilustraciones y la de tablas bajan de cuerpo. Estaban a 15/13/11/11 pt
  con el texto del libro a 10: hasta la subsección más profunda era mayor que lo que se lee.
* La banda azul de la portadilla crece si el título no cabe en una línea. Tenía altura fija y
  el título del libro 8 la desbordaba, dejando la nota de estado y la versión pisándose fuera
  del recuadro.
* Se normalizan los títulos de capítulos, secciones, portadillas y apéndices a la capitalización
  propia del español.
* Los entregables llevan ahora la versión y la fecha en el nombre
  (`09-navegacion-0.8.1-260716.pdf`), para identificarlos sin abrirlos.
* **Cada libro se publica también como un solo Markdown** (`make rag`, a
  `build/rag/09-navegacion-0.8.1-260716.md`), para cargarlo como fuente en un asistente de estudio
  con recuperación (NotebookLM y similares). No es el libro en crudo: un RAG no ve la maqueta, sino
  trozos sueltos de texto, y cada trozo tiene que explicarse solo. Los recuadros conservan su
  etiqueta como texto, el resumen de cada capítulo pasa a ser un apartado propio, las referencias a
  figuras se resuelven a «figura 5.1» y las ilustraciones se sustituyen por su pie. El temario entra
  íntegro —capítulos, apéndices, glosario y bibliografía—; quedan fuera los preliminares, el colofón
  y la guía de lectura, que explica la maqueta y es idéntica en los nueve.
* Los EPUB se publicaban como **XHTML mal formado**: unos comentarios del CSS abrían etiquetas que
  nunca cerraban y un lector estricto podía rechazarlos. Corregido, y el CI lo comprueba ahora.
* Cada libro abre con su propia cita, así que el guardián que exigía epígrafes idénticos se ha
  invertido: ahora exige que los 9 sean distintos.

### Estado en esta versión

* 7 capítulos y 3 apéndices, entre ellos el glosario y la bibliografía.
* Estado editorial: **Creando ilustraciones**, deducido de la versión 0.8.2.
* El texto está completo; faltan ilustraciones. La marca de agua lo advierte en cada página.

## [0.8.1] — 16 de julio de 2026

Versión base del registro. Lo anterior a esta fecha no está detallado entrada por entrada: el libro
se escribió antes de que existiera este fichero.

**Qué releer:** **Nada todavía.** El libro aún no ha entrado en revisión técnica (estado: Creando ilustraciones). Este registro empieza a contar desde aquí.

### Estado en esta versión

* 7 capítulos y 3 apéndices, entre ellos el glosario y la bibliografía.
* Estado editorial: **Creando ilustraciones**, deducido de la versión 0.8.1.
* El texto está completo; faltan ilustraciones. La marca de agua lo advierte en cada página.
