# Registro de cambios — 04. Comunicaciones

**Si estudiaste con la publicación anterior**

De la edición `1.0-rc.18` de [VuelaLibre](https://vuelalibre.net/libros/comunicaciones/)
(21 de noviembre de 2026) a la `1.0.0-rc.2`.

* **Canales VHF (cap. 1).** En 124,400 sobraba un cero al hablar. Di «uno dos cuatro
  coma cuatro». Sólo omites las dos últimas cifras si ambas son cero. En 118,050 dices las seis.
* **Campos sin torre (caps. 2 y 7).** 123,500 MHz no es un canal genérico para campos sin torre:
  corresponde a campos concretos, como Air Marugán. En Fuentemilanos se usa **123,400 MHz**.
  Repasa también el uso de 123,450 MHz en zonas oceánicas y remotas.
* **Transpondedor (caps. 2 y 7).** Los pósits anteriores daban el 7000 por defecto
  para todo vuelo VFR. En España, si el control no te ha dado instrucciones, selecciona
  **7000 en vuelo no controlado** o **2000 en vuelo controlado** antes de entrar en
  cobertura de radar secundario. Puedes volar en VFR en ambos casos.
* **CAVOK (cap. 4).** Puede haber rachas y turbulencia. Si la MSA más alta supera los
  5.000 ft, no puede haber nubes por debajo de esa MSA. Un CB o TCU impide el CAVOK
  a cualquier altura.
* **VOLMET (cap. 4).** En España difunde los METAR con QNH y TREND, **no incluye SIGMET ni
  AIRMET**. Consulta los avisos vigentes de tu ruta antes de salir.
* **Fallo de radio (cap. 5).** En vuelo, los destellos verdes te indican que regreses.
  La **luz verde fija** te autoriza a aterrizar. Si falla el receptor, anuncia a qué
  hora volverás a transmitir.
* **MAYDAY (cap. 6).** El resumen anterior adelantaba la posición. Tras identificarte,
  el orden recomendado es decir qué te pasa y qué vas a hacer antes de dar posición,
  nivel y rumbo. Añade cuántos vais a bordo.

**Examen en España** · El apéndice incorpora el formato que faltaba en la edición anterior.
Son **12 preguntas en 24 minutos** según el [AltMoC de AESA](https://www.seguridadaerea.gob.es/sites/default/files/FOR-EFT-DT01_Alternative_Means_of_Compliance_Theoretical_knowledge_examination_for_SPL_BPL.pdf#page=6)
y apruebas con **9 aciertos**.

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

**Qué releer:** tres figuras: la del cambio de frecuencia (cap02), la de la luz TX (cap03) y la del
ATIS (cap04). El texto de los capítulos no cambia.

#### Figuras

* **cap02, cambio de frecuencia** — el controlador da la frecuencia de autoinformación, 123,500, sin el
  corchete «la que corresponda en la zona».
* **cap03, luz TX** — la flecha va de la radio que emite a la misma radio con el PTT suelto; estaba al
  revés. La frecuencia pasa de 123.450, que es la de aire-aire, a 123.500. El texto te tutea.
* **cap04, ATIS** — la radio dice «ATIS» en vez de 118.905, una frecuencia que el capítulo no da para
  Jerez.

#### Maqueta y producción

* **Todos los capítulos** — 11 figuras estrenan estilo, con fondo blanco y dibujo plano. Son
  vectoriales, así que se ven nítidas a cualquier tamaño y pesan menos. Cada una lleva un texto
  alternativo que la describe para quien usa lector de pantalla. La carta de puntos de notificación
  de ENAIRE no cambia.
* **cap01, micrófono y PTT, y cap02, frecuencia correcta** — un recuadro gris fino enmarca la escena.
* **cap01, micrófono y PTT** — los relojes van sin cifras y la radio, sin los rótulos corruptos. TX
  encendido es naranja, como en el cap03.
* **cap06, llamada de emergencia** — mismo orden, con el paso 3, «Qué pasa», destacado.
* **cap07, bloqueo por montaña** — leyenda más corta.

### Primera impresión, del 22 de diciembre de 2026

**Qué releer:** nada; sólo cambian enlaces, no el texto.

#### Maqueta y producción

* **Todos los capítulos y apéndice del syllabus** — las citas de 51 de las 52 notas al pie
  enlazan a la fuente oficial: el SERA y sus AMC y GM, los reglamentos 2023/1770, 2023/1771,
  2017/373 y 2018/1976 en EUR-Lex, el Real Decreto 1180/2018, el Reglamento de Circulación Aérea
  y el Código Penal (al artículo 561) en el BOE, las secciones del AIP España, las fichas de la
  Guía VFR de ENAIRE y el AltMoC de AESA. El texto de las notas no cambia. Quedan sin enlace las
  citas de la OACI y de la guía de fraseología de AESA, que hoy no tienen una URL oficial
  estable. Las fuentes admitidas están en `tools/fuentes.yml`.

## [1.0.0-rc.1] — 18 de diciembre de 2026

**Qué releer** · Repasa el cambio de frecuencia en cap02, CAVOK y VOLMET en cap04,
la tabla de frecuencias en cap07 y el transpondedor en cap02 y cap07. Revisa también
los tres pósits y las tarjetas Anki `no-esfumarse-de-una-frecuencia`, `cavok`,
`frecuencias-clave`, `codigos-transpondedor-espana` y `tmz-transpondedor`.

### Corregido

* **cap02, cap07, glosarios y Anki** — los dos capítulos, sus pósits y la entrada
  *Squawk* distinguen el vuelo controlado del no controlado, como en Navegación.
  El ejemplo de Madrid Información explica por qué una llamada al FIS no cambia
  el código. Mientras haya cobertura, conserva el último código asignado o seleccionado
  salvo instrucción del control, según el
  [Reglamento de Circulación Aérea, apartado 4.6.5.3.1](https://www.boe.es/buscar/act.php?id=BOE-A-2002-1097).
  El cap07 y Anki recogen dónde es obligatorio el equipo según el
  [AIP España, ENR 1.6, apartado 2.1](https://aip.enaire.es/AIP/contenido_AIP/ENR/LE_ENR_1_6_es.html).
* **cap02, cap07 y Anki** — el ejemplo de cambio de frecuencia asignaba a Fuentemilanos
  123,500 MHz. La Guía VFR de ENAIRE publica 123,400 MHz para
  [Fuentemilanos](https://guiavfr.enaire.es/contenido_GuiaVFR/AD/LE_guiaVFR_LEFM.html)
  y 123,500 MHz para [Air Marugán](https://guiavfr.enaire.es/contenido_GuiaVFR/AD/LE_guiaVFR_LEIR.html).
  La tabla y el ejemplo de retransmisión dejan de presentar 123,500 MHz como canal genérico.
* **cap04 y Anki** — retiramos la frase «Las mejores condiciones posibles para VFR».
  El ejemplo del ATIS explica por qué conviene escuchar el viento aunque oigas CAVOK.
  Se distinguen las cuatro condiciones, como en el libro de Meteorología.
* **cap04, SIGMET y AIRMET** — dos frases aún remitían al VOLMET para consultar los
  avisos en ruta. El apartado distingue lo que oirás en el VOLMET español de los avisos
  que debes consultar antes del vuelo, según el
  [AIP España, GEN 3.5, apartados 7 y 8](https://aip.enaire.es/AIP/contenido_AIP/GEN/LE_GEN_3_5_es.html).

### Añadido

* **Registro de cambios** — al principio se resumen los puntos que conviene repasar si
  estudiaste con la publicación anterior de VuelaLibre.

## [1.0.0-rc.0] — 16 de diciembre de 2026

**Qué releer:** el plan de vuelo (FPL) y las zonas de radio obligatoria (RMZ) en cap02, AIRMET
en cap04, la entrada FPL del glosario, la bibliografía y el formato del examen según el AltMoC
de AESA en el apéndice del programa.

### Corregido

* **cap04, AIRMET** — la expansión es *Airmen’s Meteorological Information*, no *Airman’s*.
* **Bibliografía** — se añaden el AIP España, el Reglamento (UE) n.º 748/2012 (Parte 21), los
  Reglamentos de Ejecución (UE) 2023/1770 y 2023/1771, la CS-22, la CS-ETSO (ETSO-C23, paracaídas),
  el Real Decreto 141/2026, el Doc 9432 de la OACI y la guía de fraseología de AESA (A-ASA-FRAS-01).
  Entre los anexos OACI más relevantes figuran ahora el 4, el 5 y el 10. La parte común es igual en
  los nueve libros (#89).
* **Apéndice del syllabus, examen** — en 1.0-rc.19 daba 10 preguntas y 20 minutos, las cifras del
  `AMC1 SFCL.135(c)` de EASA. En España rige el AltMoC FOR-EFT-DT01 de AESA, en vigor desde el 1 de
  julio de 2022: 12 preguntas y 24 minutos.
* **cap02, el plan de vuelo (FPL)** — el servicio de control al VFR se da en clases C y D, porque la
  B no se usa en España. Faltaban dos supuestos: el VFR nocturno fuera de las inmediaciones del
  aeródromo y las zonas de presentación obligatoria (FPMZ). La clase E por sí sola no exige plan
  de vuelo, radio ni autorización, pero sí una FPMZ, una RMZ o una TMZ. Como el glosario del FPL,
  hallazgo NOR-04 de la auditoría del libro 07 de diciembre de 2026.
* **cap02, zonas de radio obligatoria (RMZ)** — las RMZ se ponían en sectores de clase E, F o G;
  la F no se usa en España, así que quedan E o G. Y como la E es controlada, la radio de la RMZ
  se explica como obligación que la clase no impone, no como radio en espacio no controlado.
* **Reconocimientos (preliminares)** — la titulación de Pedro Berlinches decía «FES(A)», una
  errata: es «FE(S)», examinador de vuelo de planeador. Común a los nueve libros. Hallazgo ED-02h
  de la auditoría del libro 02.
* **Glosario, FPL** — el servicio de control al VFR se da en clases C y D, porque la B no se usa en
  España; la clase E por sí sola no exige plan de vuelo, radio ni autorización, pero una FPMZ pide
  plan de vuelo, una RMZ radio y una TMZ transpondedor. Común a los libros 04, 07 y 09. Hallazgo
  NOR-04 de la auditoría del libro 07 de diciembre de 2026.

### Maqueta y producción

* **Glosario** — las entradas van en sangría francesa: el término arranca en el margen y el resto de
  la entrada se sangra.
* **cap02, nota al pie del recuadro de airmanship (PDF)** — el recuadro sobre la entrada imprevista
  en espacio controlado saltaba a la página siguiente y dejaba su nota al pie de la anterior. Lo
  causaba el bloque con que Quarto envuelve cada recuadro; la extensión lo retira. Issue #98.

## [1.0-rc.19] — 13 de diciembre de 2026

**Qué releer:** auditoría completa del libro 04 (`cap01`–`cap07`, apéndices y glosario): Reg. (UE) 2023/1770 y `ETSO-2C169a/b`, transmisión de números y canales VHF (`SERA.14035`), abreviación de indicativos (`SERA.14050`), señales luminosas y fallo de radio (`SERA.14083`/`14085`), transpondedor (`SERA.13001`, `ENR 6.11`), emergencias con POB (`SERA.14095`), notas normativas al pie y las 7 figuras sustituidas (`TEC-01`–`TEC-05`).

### Corregido

* **cap01, cap03, cap07, Glosario y mazos Anki (`NOR-01`)** — se sustituye el derogado Reglamento
  (UE) n.º 1079/2012 por el vigente Reglamento de Ejecución (UE) 2023/1770 (`AUR.COM.3001`–`3005`),
  se precisa que la exención VFR española expiró el 1 de enero de 2023 (`AIP España ENR 1.8-1`), y
  se corrige el estándar europeo de radios 8,33 kHz de `ETSO-C169a` a **`ETSO-2C169a`** (o su
  revisión vigente **`ETSO-2C169b`**).
* **cap01 y mazo Anki (`NOR-02`)** — se explicitan las magnitudes que se transmiten siempre dígito
  a dígito (`SERA.14035(a)(1)`: distintivo de llamada, rumbo, viento y pista) frente a las que
  admiten centenas y millares redondos (`SERA.14035(a)(2)`), y se corrige la transmisión de canales
  VHF a la regla de 4 dígitos si el 5.º y el 6.º son cero y 6 dígitos en el resto
  (`SERA.14035(a)(6)`).
* **cap03 (`NOR-03`)** — se corrige la regla de abreviación de indicativos al primer carácter de la
  matrícula seguido de al menos las dos últimas letras (`SERA.14050(b)(1)`) y se corrige el ejemplo
  de colación (`Delta Alfa Victor`, sin colacionar el viento).
* **cap05 y mazo Anki (`NOR-04`)** — se corrige el acuse de recibo de señales luminosas en vuelo
  conforme a `SERA Apéndice 1, §3.1.2`: alabeo diurno **excepto en tramos base y final**, dos
  destellos nocturnos, y movimiento de alerones o timón de dirección sólo en tierra.
* **cap05, Glosario y mazo Anki (`NOR-05`)** — se incorporan los intentos previos de contacto por
  todos los medios disponibles (`SERA.14083(a)`), la nota de autorización diferida en destellos
  verdes y blancos (`SERA Apéndice 1, Tabla AP 1-1`) y la obligación de indicar la hora prevista de
  la siguiente transmisión en transmisión a ciegas (`SERA.14085(b)(2)`).
* **cap07 y mazo Anki (`NOR-06`)** — se precisan las zonas obligatorias de transpondedor en España
  (`AIP España ENR 1.6`, carta `ENR 6.11`), la obligación general de llevarlo encendido si está
  instalado y operativo (`SERA.13001(a)`) y la exención por suministro eléctrico limitado fuera de
  zonas obligatorias (`SERA.13001(c)`).
* **cap01, cap02 y cap03 (`COH-01`)** — se corrigen cuatro remisiones internas rotas tras la
  renumeración a siete capítulos (`capítulo 9` → `capítulo 7` y `ver cap. 7` → `ver cap. 5`).
* **cap04, figura de viento magnético y geográfico (`TEC-02`)** — se sustituye la figura generada
  por IA (`04-cap04-viento-mag-geo.jpg`) por un diagrama programático en
  `tools/figuras/04_comunicaciones.py` (`04-cap04-viento-mag-geo.png`) con rosa exacta cada 10°,
  vector de viento entrante y arco de declinación acotado en el Norte.
* **cap02 y cap07, figuras graves (`TEC-01`, `TEC-03`, `TEC-04`)** — se activa el filtro
  `figura-corregir.lua` en `_quarto.yml` y se marcan con `.corregir` las tres figuras manuales
  prioritarias mientras se rehacen.
* **cap01, cap03, cap07, Glosario y Anki (`NOR-07`)** — se actualiza la banda VHF aeronáutica a
  `117,975–137,000 MHz` (canales hasta `136,975 MHz` en 25 kHz y hasta `136,990` en 8,33 kHz).
* **cap01, Glosario y Anki (`NOR-08`, `NOR-09`)** — se atribuye la colación a `SERA.8015(e)`
  (añadiendo autorizaciones de ruta, espera a distancia y niveles de transición), las grabaciones de
  30 días al Reg. (UE) 2017/373 (`ATS.OR.455`) y el AIREP exclusivamente a `SERA.12005`; se precisa
  el sufijo «Radio» frente a dependencias ATS (`cap01`) y «zona de control (CTR)» (`cap02`).
* **cap02, cap07 y Anki (`NOR-10`)** — se incorporan al cuerpo de `cap02` los plazos FPL (60 min) y
  AFIL (10 min, `SERA.4001(d)(4)` / `AIP ENR 1.10`); en `cap07` se añade la exclusión de aeródromos
  de uso público (`AD 1.3-1`) en la exención de 25 kHz, se retira la atribución falsa a `GEN 3.4` y
  se aclara el ámbito local de las frecuencias y el uso oficial de `123,450 MHz`.
* **cap03, cap06 y Anki (`NOR-11`)** — se corrige el literal de silencio radio a `CESE DE
  TRANSMITIR — MAYDAY`, se alinea la estructura de llamada de emergencia al orden preferente de
  `SERA.14095(b)(1)(ii)` recuperando «personas a bordo» en resumen y Anki, se ajusta la definición
  de MAYDAY y se incorpora la cancelación de emergencia y `TRÁNSITO DE SOCORRO TERMINADO`
  (`DISTRESS TRAFFIC ENDED`).
* **cap01–cap07 y Anki (`PED-01`, `PED-02`, `PED-03`, `SYL-01`, `COH-02`, `COH-03`, `TEC-05`)** — se
  añaden 8 ejercicios prácticos (`cap01`, `cap03`, `cap05`, `cap06`), recuadro de convivencia
  metros/pies unificando a pies las llamadas ATC/FIS, fraseología ampliada (`SERA.14045`/`14075`),
  ejemplos de ATIS (en inglés según `AIP GEN 3.4`) y AIREP especial, vocabulario de nubes/techo,
  fórmula VHF de dos estaciones elevadas $1{,}23(\sqrt{H_1}+\sqrt{H_2})$ y nota sobre fibra de
  carbono; se alinean post-it y Anki (unidades `[NM]`/`[pies]`, CAVOK completo, señales luminosas
  completas, `November`, `EC-DPE`, torno y `SERA.3210(c)(2)(iv)`), se unifica el tuteo, se citan
  `@fig-04-cap06-interceptacion-serie1` y `@tbl-tabla-alfabeto-fonetico`, se sangra la lista de
  interceptación y se marcan con `.corregir` las seis figuras de `TEC-05`.
* **cap01–cap07 y apéndices (`ED-02`)** — grafía oficial `Echo` en tabla fonética, matiz
  `AFIRMO`/`AFIRMA`, unificación de coma decimal y comillas latinas `«…»`, retirada de caracteres
  invisibles `U+200B`, erratas menores (`delegues`, `aéreas`, `de Gredos`), definición exacta de
  QFU en `apendice-codigos-q` y título + formato oficial de examen (`10 preguntas, 20 min`,
  `AMC1 SFCL.135(b)–(c)`) en `apendice-syllabus`.
* **cap04, VOLMET, y su glosario y tarjeta Anki** — decía que difunde «METAR, TAF y SIGMET».
  El VOLMET español difunde el informe MET, el QNH y la tendencia (AIP España GEN 3.5, §7); en
  otros países puede incluir también TAF y SIGMET. Encontrado en la auditoría del libro 03.
* **cap04, validez del SIGMET** — las 6 horas no son para «zonas oceánicas», sino para cenizas
  volcánicas y ciclones tropicales (Reglamento de Ejecución (UE) 2017/373, MET.OR.250). Encontrado
  en la auditoría del libro 03.
* **cap02, figura de puntos de notificación visual (`TEC-01`)** — se sustituye
  `04-cap02-puntos-notificacion.jpg` por un recorte oficial anotado en PNG de la carta
  *AIP España AD 2-LESA VAC 1.1* (`ENAIRE, WEF 04-SEP-25, AIRAC AMDT 08/25`, solo uso didáctico) con
  los cinco puntos de notificación visual resaltados (`N`, `N-1`, `S`, `E`, `E-1`), retirando la
  marca `.corregir` en español e inglés.
* **cap01–cap04, cap06 y cap07, cierre de ilustraciones (`TEC-03`, `TEC-04`, `TEC-05`)** — se
  sustituyen en español e inglés `04-cap02-frecuencia-correcta.jpg` (vista desde cabina de planeador
  con `123.500`, pista 27 a izquierdas y matrículas `EC-…`), `04-cap07-bloqueo-montana.jpg`
  (propagación VHF rectilínea y relé aéreo), `04-cap04-atis-escucha.jpg` (cabina de planeador,
  `118.905` y `EC-DPE`), `04-cap04-qnh-qfe.png` (planeador en tierra a 2.000 ft y altímetros con
  ventanilla Kollsman) y `04-cap06-estructura-emergencia.jpg` (6 bloques según
  `SERA.14095(b)(1)(ii)` con POB); revisadas `04-cap01-disciplina-radio.jpg`,
  `04-cap02-cambio-frecuencia.jpg` y `04-cap03-luz-tx.jpg` (se mantienen en español y se actualizan
  en inglés). Retiradas todas las marcas `.corregir` y el filtro `figura-corregir.lua` de
  `_quarto.yml`.
* **cap02 y cap04** — se corrige la remisión residual de códigos de emergencia en `cap02`
  (`capítulo 7` → `capítulos 5 y 6`) y la glosa de `FEW` en la lectura rápida del ATIS de `cap04`
  («nubes dispersas» → «pocas nubes», coherente con la tabla de octas).
* **Glosario, TAF** — en España sólo se emiten TAF de 24 y 30 horas, renovados cada 6 horas (AIP
  España GEN 3.5). La entrada es común con el libro 03. Hallazgo TEC-34 de la auditoría del libro
  03.

### Cambiado

* **cap01–cap07 y Anki (`cap01.yml`, `cap02.yml`)** — se trasladan a notas al pie homogéneas los
  artículos, apartados, reglamentos y referencias del AIP en los siete capítulos (sin duplicarlos en
  ejercicios ni en el resumen `.postit`), se desdensifican los bloques normativos más largos
  (excepciones de transmisión de números en `cap01`, plan de vuelo en `cap02`, exención de 8,33 kHz
  y obligatoriedad del transpondedor en `cap07`) y se unifican la cursiva en extranjerismos y las
  mayúsculas españolas, sin alterar obligaciones, cifras ni excepciones. En Anki, ajustes menores en
  `matricula-abreviada` («dependencia») y `no-esfumarse-de-una-frecuencia` (`123,500`).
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

* **Bloque `.postit` (PDF)** — `_extensions/orange-book-es/postit.lua` envuelve el título y los
  subtítulos en negrita del `.postit` con `block(sticky: true)` para evitar títulos viudos al final
  de página (común a los nueve libros).
* **cap02, cap03, cap04 y cap06** — corregida la sangría de la lista numerada de lanzamiento con
  torno en `cap02` y separados en párrafos los diálogos y ejemplos de radio para evitar que se
  fundan en un solo bloque en el PDF.

## [1.0-rc.18] — 21 de noviembre de 2026

**Qué releer:** nada. El contenido no cambia respecto a la `1.0-rc.17`: sólo el índice alfabético
del PDF, que es maqueta.

### Maqueta y producción

* **Índice alfabético del PDF** — cada entrada usa el rótulo del glosario, no su equivalente inglés ni la clave de búsqueda más larga. Las siglas aparecen por la sigla y por su desarrollo («CTR» y «Zona de control»). El cambio está en el filtro común `glosario-enlaces.lua` y afecta a los nueve libros (#46). La palabra «visibilidad» deja de enlazar con la entrada CAVOK del glosario.

## [1.0-rc.17] — 18 de noviembre de 2026

**Qué releer:** la **entradilla del cap01**. Cambia la redacción, no el contenido.

### Cambiado

* **cap01, entradilla** — se parte en dos párrafos. Anuncia lo mismo.

### Maqueta y producción

* **Reconocimientos** — Luís Ferreira, Encarnación Novillo-Fertrell, Carlos Bravo y Sergi Pujol aparecen ya con su ✓ de validación técnica en este libro.
* **Estado editorial** — los candidatos de versión dejan de salir como «En revisión» y pasan a «Candidato de versión» en la marca de agua, la portadilla y el aviso del EPUB. La nota dice que la revisión técnica por los instructores está completada.

## [1.0-rc.16] — 2 de octubre de 2026

**Qué releer:** **el epígrafe**, **cap03 y cap06** (falsas emergencias), **cap04, CAVOK**, en el **Glosario** la entrada *CAVOK*, la **licencia** de los preliminares y la **Bibliografía**.

### Corregido

* **Bibliografía, SERA y Real Decreto 1180/2018** — la entrada de SERA decía que «en España se aplica
  mediante el Real Decreto 552/2014». SERA es un reglamento de la UE y se aplica directamente, sin
  transposición; y el RD 552/2014 está derogado desde el 11 de noviembre de 2018 por el Real Decreto
  1180/2018, que es quien lo desarrolla hoy. Se corrige la entrada y se añade una para el RD
  1180/2018. Hallazgo NOR-02 de la auditoría del libro 01.
* **Epígrafe** — la cita no es de George Bernard Shaw, a quien se le atribuye a menudo, sino de
  William H. Whyte, en un artículo de la revista *Fortune* de 1950 («The great enemy of
  communication, we find, is the illusion of it»). Se corrigen la atribución y el texto, que ahora
  traduce la frase original.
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
* **cap03, cap06 y tarjeta Anki, falsas emergencias** — la falsa emergencia se calificaba de
  «infracción muy grave» de la Ley de Seguridad Aérea y de «infracción penal grave en todas las
  jurisdicciones de la EASA»; ninguna de las dos cosas tiene fuente. Lo que sí es cierto en España
  es que simular un peligro que haga movilizar a los servicios de salvamento es delito (Código
  Penal, art. 561). Hallazgo NOR-06 de la auditoría del libro 01.
* **cap04, post-it, tarjeta Anki y Glosario, CAVOK** — *Ceiling and Visibility OK* se daba como el
  significado de la sigla; es un retroacrónimo de uso común, no la denominación de OACI, como ya
  dice el glosario del libro 01. Las condiciones del glosario se completan (Reglamento de Ejecución
  (UE) 2017/373). Hallazgo TEC-11 de la auditoría del libro 01.
* **cap01, errata** — «*dos cientos*» pasa a «*doscientos*» en el ejemplo de números redondos.

## [1.0-rc.15] — 7 de agosto de 2026

**Qué releer:** **nada.** El único cambio es el enlace del apéndice del syllabus y su QR; ni el texto ni las figuras cambian.

### Maqueta y producción

* **Apéndice del syllabus, «Ponte a prueba»** — el enlace pasa de `/tests/` a `/examenes/`; el PDF añade un QR hacia la misma página. No cambia lo que se estudia.

## [1.0-rc.14] — 4 de agosto de 2026

**Qué releer:** **nada.** El texto de los tres ejercicios de fraseología del cap02 no cambia ni una palabra; sólo cambia el bloque que los envuelve.

### Maqueta y producción

* **cap02, «Ejercicios de fraseología»** — los tres ejercicios pasan al bloque `::: {.ejercicio}`, estrenado en el libro 09. Antes eran negrita suelta dentro del texto corrido: se distinguían mal al hojear y, en el Markdown para RAG, quedaban diluidos en el capítulo en vez de recuperarse enteros. Ahora cada uno es su propio apartado para el troceador.

## [1.0-rc.13] — 3 de agosto de 2026

### Maqueta y producción

* **cap04, post-it** — `Conceptos clave` había perdido un nivel de sangría y salía al mismo nivel que
  los cuatro términos que encabeza (CAVOK, QNH, viento, AIREP) en vez de por encima de ellos. Sólo
  cambia la sangría de esas cuatro líneas; el texto es el mismo.

## [1.0-rc.12] — 2 de agosto de 2026

**Qué releer:** **Glosario, entrada «MAYDAY».** El uso falso no lo sanciona EASA sino la ley nacional. El resto son rótulos: los doce con guion largo del libro pasan a la forma del resto de la colección.

### Cambiado

* **Glosario, entradas «FPL» y «Squawk»** — «FPL» pasa a titularse como el resto de la colección (`Plan de vuelo / Flight Plan`, español primero) y recoge la obligación en vuelos que cruzan frontera, que sólo estaba en los libros 07 y 09. En «Squawk», el 7600 se glosa como «fallo de radio, NORDO» en vez de sólo «NORDO». Es la misma definición que llevan ahora los libros 07 y 09.
* **Glosario, entrada «FPL»** — se ancla en **SERA.4001 b)**, que es lo que obliga a presentarlo, y se añade el caso de las áreas o rutas designadas por la autoridad competente, que faltaba. Los supuestos que ya recogía —servicio de control, aeródromo controlado, cruce de frontera, clase E exenta— quedan verificados contra el Reglamento y no cambian.
* **Glosario, doce rótulos con guion largo** — `AFIL`, `AIREP`, `ATIS`, `PTT`, `SAR`, `SERA`, `SSR`, `Transpondedor`, `VAC`, `VDF`, `VHF` y `VMC` pasaban el inglés delante separado por raya. Ahora siguen la forma del resto de la colección: español primero, barra, inglés. Eran los doce únicos de los nueve libros.
* **Glosario, rótulos de `CAVOK`, `OACI`, `QFE`, `QNH` y `TWR`** — se alinean con el libro 01. Ninguna definición cambia salvo la de `CAVOK`, que gana las condiciones concretas.
* **Glosario, rótulos de `AFIS` y `NORDO`** — `AFIS` llevaba el nombre español como primera frase de la definición y `NORDO` sólo el inglés.

### Corregido

* **Glosario, entrada «MAYDAY»** — el uso falso o malicioso no lo sanciona EASA, que no tipifica infracciones ni sanciona pilotos, sino la normativa nacional: en España la Ley 21/2003 y, según el caso, el Código Penal.

### Maqueta y producción

* **Glosario** — `Transmisión a ciegas` iba detrás de `Transpondedor`. Ninguna definición cambia.
## [1.0-rc.11] — 31 de julio de 2026

**Qué releer:** **cap02, cambio y abandono de frecuencia.** La figura pasa de ilustrar la idea a desarrollar el intercambio completo, con fraseología.

### Añadido

* **cap02, cambio de frecuencia** — la ilustración desarrolla ahora los tres pasos del intercambio —petición del piloto, instrucción del controlador y colación— con la fraseología de cada uno, en vez de una sola viñeta con «Cambio aprobado, buen vuelo».

### Corregido

* **cap02, indicativo de la figura** — la colación de la ilustración firmaba **EC-LMN**, un indicativo que no aparece en ningún otro sitio de la colección. Pasa a **EC-DPE**, el que usan los tres ejemplos de fraseología del propio apartado y el resto del libro.

## [1.0-rc.10] — 27 de julio de 2026

### Maqueta y producción

* **Maquetación Typst** — corrección del solapamiento en páginas de parte, ajuste de la marca de agua «En revisión» y ordenación del índice alfabético sin tildes.

## [1.0-rc.9] — 22 de julio de 2026

**Qué releer:** **cap02, autorización de despegue; Glosario.** Se refina la advertencia de seguridad y se normalizan las referencias del glosario.

### Cambiado

* **cap02** — se precisa el recuadro de Seguridad sobre autorizaciones en pista: se indica la fraseología adecuada para resolver dudas («Confirme, ¿autorizado salida?») y se remarca la prohibición de pronunciar la palabra *despegar* salvo al colacionar (*read-back*) una autorización expresa.
* **Glosario** — se eliminan las referencias redundantes a capítulos en las definiciones de términos y acrónimos.

### Maqueta y producción

* **Créditos** — se añade un espaciado vertical (`v(1.5em)`) al bloque de créditos en la maquetación Typst para evitar que queden demasiado juntos con el contenido adyacente.
* **Colofón** — se homogeneiza el texto del colofón en todos los libros para que sea idéntico al de Derecho Aéreo, incluyendo la referencia dinámica al repositorio y el uso de Quarto y la extensión `orange-book-es`.
* **Índice alfabético** — generación automática de un índice de términos al final del libro para la versión PDF (Typst), utilizando el paquete `in-dexter` y referenciando los términos del glosario a 3 columnas.
* **Enlaces al glosario** — enlace automático en el PDF (Typst) de la primera aparición de cada término y acrónimo del glosario en el cuerpo de cada capítulo.

## [1.0-rc.8] — 19 de julio de 2026

**Qué releer:** **cap02, transpondedor; cap04, CAVOK; cap07, transpondedor y resumen.** Se restaura texto y una fórmula que el importador perdió o duplicó al migrar enlaces y matemáticas.

### Cambiado

* **cap02** — se restituye *squawk* como nombre del código de transpondedor.
* **cap04** — se restituye la expansión *Ceiling and Visibility OK* de CAVOK.
* **cap07** — se restituye *squawk* en la explicación del transpondedor.
* **cap07** — se restaura la fórmula de alcance visual VHF en el resumen, sin duplicarla como texto TeX. Se usa Unicode (`1.23 × √H`) en vez de matemáticas: el resultado es más compacto y legible en el estilo de letra del post-it.

## [1.0-rc.7] — 18 de julio de 2026

**Qué releer:** **Preliminares, página de licencia.** El temario no cambia.

### Cambiado

* **Licencia** — la mención institucional pasa de «avalado por AESA» a «temarios validados por
  AESA», siguiendo la formulación indicada por AESA.

## [1.0-rc.6] — 18 de julio de 2026

**Qué releer:** **Glosario:** 16 definiciones alineadas con el libro 1. **La entradilla de «Interceptación» y su recuadro de Seguridad** en el capítulo de
procedimientos de socorro y urgencia, más **Preliminares, página de licencia**. Cambia el matiz de
un par de frases (la interceptación de un planeador pasa de «puede ocurrir» a «ya ha ocurrido», y se
retira la nota de que el tema cae en el examen); el resto del apartado no cambia de contenido.
Normalizadas las remisiones a otros libros en `cap06` y `cap07`: se añade el título completo a las referencias que lo omitían.

### Cambiado

* **Interceptación** (capítulo de socorro y urgencia) — reformulada la entradilla y retirada la
  frase sobre las preguntas de examen; añadida una coletilla al recuadro de Seguridad. Nueva
  ilustración de la serie 1 (`04-cap06-interceptacion-serie1.png`). Las tres señales del interceptor
  se marcan ahora como lista numerada de verdad (1/2/3), que antes era texto suelto.
* **cap06**, **cap07** — referencias a otros libros: se completa el título donde antes solo aparecía el número.
* **Glosario** — 16 definiciones (ATC, ATS, CAVOK, CTR, EOBT, FIS, OACI, QFE, QNH, RMZ, SAR, SERA, TMZ, TWR, VFR, VMC) normalizadas con el glosario canónico del libro 1; retiradas las etiquetas `(Mencionado en: ...)`.
* **Licencia** — el libro pasa a **CC BY-SA 4.0**: mantiene atribución y añade la
  obligación de compartir las adaptaciones bajo la misma licencia o una compatible.

### Maqueta y producción

* **Figura QNH/QFE** (capítulo de términos meteorológicos) — nueva ilustración
  (`04-cap04-qnh-qfe.png`, antes JPG). La anterior mezclaba altura y altitud e incluía un subsuelo
  irrelevante; la nueva compara los dos altímetros de forma limpia (QNH → altitud sobre el mar,
  QFE → altura con la aguja a cero).
* **Señales luminosas de la Torre** (capítulo de fallo de comunicaciones) — el círculo de cada
  señal se compone del color de la luz (verde o rojo); la luz blanca sigue como círculo hueco (○),
  que sobre papel blanco es la única forma de representarla. Se marca con spans `.luz-verde`/
  `.luz-roja` en el `.qmd`: los colorea `postit.lua` en el PDF y `epub-estilos.html` en el EPUB, y
  `rag.lua` los desenvuelve para el Markdown del RAG. No cambia el texto ni lo que se estudia.

## [1.0-rc.5] — 17 de julio de 2026

**Qué releer:** **El capítulo 2 entero, los demás títulos y el epígrafe.** Ni una línea del temario
cambia de contenido, pero el libro cambia de estructura: los que eran capítulos 2, 3 y 4 son ahora
las secciones 2.1, 2.2 y 2.3 de un único capítulo «Comunicaciones VFR», y los que eran 5 a 9 pasan a
ser 3 a 7. Merece hojear el capítulo 2 para confirmar que las tres partes se leen seguidas.

Los títulos de capítulo se comían el paréntesis en inglés que trae el syllabus. El syllabus es la
raíz del proyecto y el título copia su entrada; sólo se le aplica la norma española de mayúsculas y
los términos ingleses van en cursiva. El CI lo comprueba ahora en los 76 capítulos de la colección.

### Cambiado

* **Estructura del libro: de 9 capítulos a 7** — el syllabus agrupa las comunicaciones VFR en la
  entrada 4.2, con tres subentradas. Ahora el libro hace lo mismo: «Comunicaciones VFR» es el
  capítulo 2 y aeródromos no controlados, controlados y ATC en ruta son sus secciones 2.1, 2.2 y
  2.3. Los capítulos 5 a 9 se renumeran a 3 a 7. El índice del libro calca ya el del syllabus.
  Los tres resúmenes se funden en el del capítulo 2, en tres bloques; sigue habiendo un post-it por
  capítulo. Las imágenes y sus referencias se renumeran con sus capítulos.
* **Títulos de `cap01`, `cap06` y `cap08`** — «Definiciones» (el syllabus 4.1 no dice más),
  «Términos de información meteorológica relevantes (VFR)» y «Procedimientos de socorro
  (*distress*) y urgencia (*urgency*)».
* **Epígrafe** — el libro abre ahora con una cita propia, de George Bernard Shaw,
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
* El pie de la figura del micrófono (`cap01`) estaba cortado: decía «Pulsa el PTT (» y ahí acababa.
  Se restaura entero desde el AsciiDoc de origen. El importador truncaba el pie en la primera marca
  de formato, y aquí caía dentro de un paréntesis, a la vista.
* El índice, la lista de ilustraciones y la de tablas bajan de cuerpo. Estaban a 15/13/11/11 pt
  con el texto del libro a 10: hasta la subsección más profunda era mayor que lo que se lee.
* La banda azul de la portadilla crece si el título no cabe en una línea. Tenía altura fija y
  el título del libro 8 la desbordaba, dejando la nota de estado y la versión pisándose fuera
  del recuadro.
* Se normalizan los títulos de capítulos, secciones, portadillas y apéndices a la capitalización
  propia del español.
* Los entregables llevan ahora la versión y la fecha en el nombre
  (`04-comunicaciones-1.0-rc.4-260716.pdf`), para identificarlos sin abrirlos.
* **Cada libro se publica también como un solo Markdown** (`make rag`, a
  `build/rag/04-comunicaciones-1.0-rc.4-260716.md`), para cargarlo como fuente en un asistente de
  estudio con recuperación (NotebookLM y similares). No es el libro en crudo: un RAG no ve la
  maqueta, sino trozos sueltos de texto, y cada trozo tiene que explicarse solo. Los recuadros
  conservan su etiqueta como texto, el resumen de cada capítulo pasa a ser un apartado propio, las
  referencias a figuras se resuelven a «figura 5.1» y las ilustraciones se sustituyen por su pie. El
  temario entra íntegro —capítulos, apéndices, glosario y bibliografía—; quedan fuera los
  preliminares, el colofón y la guía de lectura, que explica la maqueta y es idéntica en los nueve.
* Los EPUB se publicaban como **XHTML mal formado**: unos comentarios del CSS abrían etiquetas que
  nunca cerraban y un lector estricto podía rechazarlos. Corregido, y el CI lo comprueba ahora.
* Cada libro abre con su propia cita, así que el guardián que exigía epígrafes idénticos se ha
  invertido: ahora exige que los 9 sean distintos.

### Estado en esta versión

* 7 capítulos y 4 apéndices, entre ellos el glosario y la bibliografía.
* Estado editorial: **En revisión**, deducido de la versión 1.0-rc.5.
* La marca de agua y el aviso del EPUB desaparecen solos al pasar a `1.0.0`.

## [1.0-rc.4] — 16 de julio de 2026

Versión base del registro. Lo anterior a esta fecha no está detallado entrada por entrada: el libro
se escribió antes de que existiera este fichero.

**Qué releer:** **Todo el temario.** Es la primera revisión técnica completa del libro: no hay una versión revisada anterior con la que comparar.

### Estado en esta versión

* 9 capítulos y 4 apéndices, entre ellos el glosario y la bibliografía.
* Estado editorial: **En revisión**, deducido de la versión 1.0-rc.4.
* La marca de agua y el aviso del EPUB desaparecen solos al pasar a `1.0.0`.
