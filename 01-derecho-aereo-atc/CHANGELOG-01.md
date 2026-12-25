# Registro de cambios — 01. Derecho Aéreo y Procedimientos de Control de Tránsito Aéreo

**Si estudiaste con la publicación anterior**

De la edición `1.0-rc.17` de [VuelaLibre](https://vuelalibre.net/libros/derecho-aereo-atc/)
(21 de noviembre de 2026) a la `1.0.0-rc.2`.

* **Incidentes en España (cap. 13).** Avisa sin demora a la autoridad de investigación incluso
  si el incidente no es grave. El plazo de 72 horas desde que conoces el suceso corresponde a la
  notificación al SNS de AESA, cuando proceda y salvo impedimento excepcional.
* **Visibilidad (cap. 6).** El resumen anterior decía «por encima de FL100». Los 8 km se exigen
  desde los 10.000 ft AMSL inclusive, o desde FL100 inclusive si la altitud de transición es menor.
* **Licencia SPL (cap. 4).** El vuelo solo bajo supervisión de un FI(S) cuenta para las 5 horas
  de experiencia reciente en planeadores distintos de los motoveleros de turismo (TMG).
  Repasa también la diferencia entre autolanzamiento y atribuciones de TMG. Para mantener el
  autolanzamiento cuentan también los despegues en TMG, y la instrucción en doble mando puede
  hacerse en un TMG.
* **Nuevos temas en los resúmenes.** Repasa el orden de prioridad en convergencia, que ahora
  incluye a los dirigibles (cap. 5), la diferencia entre altitud y nivel de transición (cap. 6)
  y las zonas P, R y D (cap. 7).

**Examen en España** · El apéndice incorpora el formato que faltaba en la edición anterior.
Son **20 preguntas en 40 minutos** según el [AltMoC de AESA](https://www.seguridadaerea.gob.es/sites/default/files/FOR-EFT-DT01_Alternative_Means_of_Compliance_Theoretical_knowledge_examination_for_SPL_BPL.pdf#page=6)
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

**Qué releer:** en cap05, «Alturas mínimas de vuelo», su resumen y la tarjeta
`alturas-minimas-sera-5005`. Mira también las figuras de cap01 (libertades del aire), cap03
(matrícula), cap05 (alturas mínimas), cap07 (clases de espacio aéreo), cap08 (dependencias ATC) y
cap12 (mercancías peligrosas).

#### Corregido

* **cap05 y Anki, alturas mínimas** — se precisa que los radios de 600 m y de 150 m se miden
  **desde la aeronave** (SERA.5005 f). La figura lo muestra: el radio sale del planeador, y un
  obstáculo más alto que queda fuera no cuenta. El resumen da ahora el radio de 600 m.
* **cap01, libertades del aire** — la figura y su pie las atribuían al Convenio de Chicago. Se
  definieron en acuerdos anejos, como dice el texto.
* **cap03, ubicación de la matrícula** — «Nacionalidad» señala el prefijo EC, no la bandera. La
  figura añade los 50 cm del ala izquierda y los 30 cm del fuselaje o la cola.
* **cap07, clases de espacio aéreo** — la clase A, prohibida al VFR, y la D, que se puede autorizar,
  llevan colores y tramas distintos.
* **cap08, dependencias ATC** — el avión del circuito vuela en el sentido de las flechas.
* **cap12, mercancías peligrosas** — sólo la cifra 9 va subrayada; el 6 ya no.

#### Maqueta y producción

* **Todos los capítulos, figuras** — los 27 diagramas del libro estrenan estilo, con fondo blanco,
  siluetas planas y letra Roboto Condensed. Son vectoriales, así que se ven nítidos a cualquier
  tamaño y pesan menos. Cada uno lleva un texto alternativo que lo describe para quien usa lector
  de pantalla. La placa ignífuga y la carta de ENAIRE no cambian.

### Primera impresión, del 22 de diciembre de 2026

**Qué releer:** en cap04, la formación y la recencia de autolanzamiento (los despegues en TMG
cuentan) y la tarjeta `recencia-por-metodo-de-lanzamiento`.

#### Corregido

* **cap04 y Anki** — la formación en autolanzamiento pide al menos 5 lanzamientos en doble mando,
  que pueden hacerse en un TMG, y 5 en solitario bajo supervisión. Para mantener el
  autolanzamiento cuentan también los despegues en TMG, aunque no dan atribuciones de TMG
  (SFCL.155, letras a y c; #123). Se amplía la tarjeta `recencia-por-metodo-de-lanzamiento`.

#### Maqueta y producción

* **cap01, cap02, cap05 y cap08, títulos** — once títulos llevaban su propio número además del que
  pone Quarto («5.3.1 1. La jerarquía de maniobrabilidad»). Se quita el escrito a mano (#121).
* **cap05, figura de las alturas mínimas** — pasa al final del apartado de alturas mínimas, antes
  de las excepciones, para no dejar media página en blanco en el PDF (#125).
* **Todos los capítulos y apéndice del syllabus** — las citas de las notas al pie enlazan a la
  fuente oficial: los reglamentos de la UE en su consolidado vigente de EUR-Lex (SERA, Part-SAO,
  Part-SFCL, Part-MED, Part-ML, Parte 21…), las normas españolas en el BOE (al artículo citado
  cuando la cita lo precisa), las secciones del AIP España, los AMC y GM de EASA y el AltMoC de
  AESA. El texto de las notas no cambia. Quedan sin enlace las tres citas del Convenio de
  Chicago, que no tiene hoy una URL oficial estable. Las fuentes admitidas están en
  `tools/fuentes.yml`.

## [1.0.0-rc.1] — 17 de diciembre de 2026

**Qué releer:** el apartado «La licencia SPL» del cap04 y el cap13, incluidos el diagrama de
notificación, el resumen y las tarjetas Anki.

### Corregido

* **cap04** — se aclara cuándo hace falta formación en autolanzamiento y por qué las
  atribuciones para pilotar un motovelero de turismo (TMG) van aparte.
* **cap13 y Anki** — en España también se avisa sin demora a la autoridad de investigación
  de los incidentes no graves (Ley 2/2024, art. 9.1, letra c). Se distingue este aviso de la
  notificación al SNS de AESA y se explica cuándo hay que hacer ambos.

### Añadido

* **Registro de cambios** — al principio se resumen los puntos que conviene repasar si
  estudiaste con la publicación anterior de VuelaLibre.

## [1.0.0-rc.0] — 16 de diciembre de 2026

**Qué releer:** correcciones de la auditoría de diciembre de 2026 en los 14 capítulos y el glosario
(altas normativas y de syllabus en cap02, cap04, cap06, cap07, cap10, cap12 y cap13; píldoras de
syllabus, citas `@fig-`/`@tbl-`, micro-casos prácticos en cap06–cap07, notas al pie normativas y
cuatro figuras regeneradas por código en cap01, cap02, cap06 y cap14). Se sustituyen las nueve
figuras manuales marcadas, y ninguna queda «EN REVISIÓN» (`.corregir`). Revisa también la
bibliografía y el formato del examen según el AltMoC de AESA en el apéndice del programa.

### Corregido

* **Bibliografía** — se añaden el AIP España, el Reglamento (UE) n.º 748/2012 (Parte 21), los
  Reglamentos de Ejecución (UE) 2023/1770 y 2023/1771, la CS-22, la CS-ETSO (ETSO-C23, paracaídas),
  el Real Decreto 141/2026, el Doc 9432 de la OACI y la guía de fraseología de AESA (A-ASA-FRAS-01).
  Entre los anexos OACI más relevantes figuran ahora el 4, el 5 y el 10. La parte común es igual en
  los nueve libros (#89).
* **cap01, cap03, cap07, cap08 y cap10, figuras** — se sustituyen cinco figuras marcadas en la
  auditoría de diciembre de 2026 (PED-02): las libertades del aire (la viñeta 1 cruza el país
  extranjero hacia un tercero y la 2 dibuja la frontera), la ubicación de la matrícula
  («NACIONALIDAD» apunta al prefijo EC y «indicativo de competición» sustituye a «código de
  competencia»), las clases de espacio aéreo (un corte vertical SFC–FL195+ con CTR, TMA, aerovías,
  clase G y un planeador, en lugar de la pirámide), las dependencias ATC (sin el doble dos puntos) y
  el circuito de tránsito («Final: senda controlada con frenos», sin la flecha N).
* **cap05, cap09 y cap11, figuras** — se sustituyen las otras cuatro: las alturas mínimas (el
  planeador vuela paralelo a la ladera de barlovento y la cota de 150 m sale de la copa del árbol),
  la estructura del AIP (sin la cabecera heredada ni «Generalidades» repetido), la actuación en caso
  de accidente (una alerta de baliza es DETRESFA, y un recorrido aparte muestra INCERFA, ALERFA y
  DETRESFA cuando no hay baliza) y las señales de socorro («Se hacen en el suelo para que se vean
  desde el aire»).
* **Apéndice del syllabus, examen** — no daba el número de preguntas ni el tiempo del examen. Ahora:
  20 preguntas y 40 minutos, según el AltMoC FOR-EFT-DT01 de AESA, en vigor desde el 1 de julio de
  2022.
* **Reconocimientos (preliminares)** — la titulación de Pedro Berlinches decía «FES(A)», una
  errata: es «FE(S)», examinador de vuelo de planeador. Común a los nueve libros. Hallazgo ED-02h
  de la auditoría del libro 02.

### Cambiado

* **cap02, prórroga del ARC y documentación** — se añade la segunda condición acumulativa de
  `ML.A.902(b)(2)` (mantenimiento en organización aprobada Parte 145 o CAO, salvo tareas de
  piloto-propietario) en el texto y en `01-cap02-ciclo-arc.png`; se introducen Anexo 8, TC, AD,
  CRS, CAMO/CAO y aeronaves no-EASA (Anexo I); y se precisan `SAO.GEN.155(d)`, certificado de ruido
  y autorización de vuelo solo (`SFCL.045(b)`).
* **cap04, licencias y recencia** — se incorpora el vuelo solo bajo supervisión de un FI(S) en la
  recencia «5-15-2» (`SFCL.160(a)(1)`), se introduce `FE(S)` en el cuerpo, se añaden los requisitos
  mínimos de obtención de la SPL (`SFCL.130`/`145`), `SFCL.050`, `SFCL.125`, atribuciones
  adicionales (`SFCL.200–215`), Anexo 1, definición de TMG no retráctil, *car launch* y recencia de
  pasajeros en TMG (`SFCL.160(e)`).
* **cap06, mínimos VMC, transición y operaciones** — se corrige la frontera VMC de 8 km a «a y por
  encima de 10.000 ft AMSL (o FL 100 si la TA es inferior)» en texto, `01-cap06-minimos-vmc.png` y
  Anki; se incorporan Nivel de Transición (TL) y Capa de Transición (`ENR 1.7`), mínimos de CTR y
  SVFR (`SERA.5005(a)`, `SERA.5010`), explicación de `+ 500 ft` y del estándar europeo Este–Oeste, y
  un caso práctico resuelto.
* **cap07, espacio aéreo y volúmenes** — se añade la prohibición general de vuelo VFR sobre FL195
  (`SERA.5005(d)(2)`), la subsección de volúmenes estructurales (FIR/UIR, CTR, TMA, CTA, AWY, ATZ),
  el asesoramiento anticolisión en Clase D (SERA Apéndice 4), la lectura `techo / suelo` de la carta
  VFR, un caso práctico, la viñeta P/R/D en el post-it y el matiz de espacios delegados en
  transpondedor (`ENR 1.6`).
* **cap01, cap03, cap05, cap08, cap09, cap11 y cap14** — se completan las píldoras del syllabus
  (Anexos/SARPS, EUROCONTROL y art. 5 Chicago en cap01; combinaciones prohibidas, orientación y
  art. 18 en cap03; térmica en grupo, `SERA.3210(c)`, sector < 70°, luces `SERA.3215`, reglas
  generales y excepción de emergencia en cap05; radio en FIZ, DETRESFA directa, TSA vs. TRA y
  AUP/UUP en cap08; AIP AMDT, campos D/F/G de NOTAM y portales AIS/ICARO/Insignia en cap09; SAR sin
  plan de vuelo y 5.ª señal `→` en cap11; AIP `GEN 1.7` y competencias de AESA en cap14).
* **cap10, aeródromos y campos externos** — se corrige el tramo final a control de senda modulando
  frenos, se cita `SERA.3225`, se precisan las denominaciones de las señales visuales (panel
  cuadrado rojo, flecha acodada, manga de viento Anexo 14), se diferencia toma fuera de campo de
  despegue posterior y se completa `cap10.yml` con campos externos y tomas fuera de campo.
* **cap12 y cap13, *security* y notificación de accidentes** — en cap12 se saca la documentación
  obligatoria (`SFCL.045(a)`, con datos del libro de vuelo) de las «buenas prácticas», se separan
  *security* y mercancías peligrosas (*safety*) en post-it y Anki y se adaptan los ejemplos a
  planeadores (baterías de litio, oxígeno); en cap13 se matiza «daños menores en el revestimiento»
  frente a composite (`Reg. 996/2010 art. 2`), lesión grave, RD 1088/2020, SNS/ECCAIRS 2 y Cultura
  Justa en el post-it.
* **Glosario, figuras, Anki y edición** — se añaden 17 entradas usadas en el glosario, se amplía
  `LAPL` al certificado médico y se eliminan 14 entradas sin uso en el libro; se regeneran por
  código `01-cap01-estructura-normativa-easa.png` y `01-cap14-escala-infracciones.png`; se marcan
  `.corregir` las 9 figuras manuales pendientes (con fichas actualizadas en `prompts/`); se citan
  `@fig-` y `@tbl-` en todas las figuras y tablas; se pasan las citas normativas a notas al pie y se
  unifica ortotipografía y mazos Anki (`cap01`–`cap13`).
* **cap10, manga de viento** — se sustituye la versión dibujada por código por la
  imagen proporcionada por Ramón, con cinco mangas progresivamente extendidas,
  dirección del viento y conversiones a km/h y m/s. Se conserva el pie y el
  identificador de figura. Issue #77.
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

* **Anki, cap07** — un comentario interno, que no es tarjeta, remitía al capítulo 8 del Libro 4 para
  la interceptación; es el capítulo 6.
* **Glosario** — las entradas van en sangría francesa: el término arranca en el margen y el resto de
  la entrada se sangra.

## [1.0-rc.17] — 21 de noviembre de 2026

**Qué releer:** las **21 figuras** que la auditoría marcó para rehacer (issue #58), en cap01–cap14,
con sus pies; ya no queda ninguna figura «EN REVISIÓN» en el libro. Del texto, sólo la frase nueva
que abre «Situaciones de conflicto» (cap05), los pies del certificado de aeronavegabilidad (cap02) y
de la pirámide de sucesos (cap13), y una conversión de la tabla de señales (cap10).

### Corregido

* **cap06, cap13 y cap14, figuras prioritarias** — se rehacen las tres figuras que llegaron a
  retirarse tras la auditoría y se quitan la marca «EN REVISIÓN» y la nota del pie. La regla
  semicircular reparte los niveles Norte-Sur, como en España (pares + 500 ft de 270° a 089°,
  impares + 500 ft de 090° a 269°), no Este-Oeste. El proceso de notificación añade los sucesos
  de la lista del Reglamento 2015/1018 a los obligatorios y dice a quién se notifica cada uno y en
  qué plazo. La escala de infracciones gradúa la misma conducta por lo que provoca (art. 44 de la
  LSA), con las multas a un particular y las sanciones sobre la licencia. Ahora se dibujan por
  código (`tools/figuras/01_derecho_aereo.py`) y pasan de JPEG a PNG. Issue #58.
* **cap01–cap13, once figuras más** — se rehacen por código, con el mismo script, y pierden la
  marca y la nota: la estructura normativa de EASA (las CS, aparte, como especificaciones de
  certificación); el certificado de aeronavegabilidad (formulario EASA 25 de un planeador con la
  base del Reglamento 2018/1139, sin escudo ni firma, y pie nuevo que explica SAO.GEN.155 c)); el
  ciclo del ARC (válido hasta el tercer año); la validez del médico (reglas de los 42 y los 51
  años); la recencia (añade la del método de lanzamiento, SFCL.155); los mínimos VMC (la franja
  inferior acaba en el mayor de 3.000 ft AMSL o 1.000 ft AGL); las fases de emergencia (los medios
  SAR salen en DETRESFA y el RCC está informado desde INCERFA); el NOTAM (pista 12R/30L y CLSD); la
  manga de viento (conversiones bien redondeadas y los 3 kt como referencia orientativa); las
  señales de aeródromo (formas de SERA, pesas y aspa con su significado, y tres señales que
  faltaban); y la pirámide de sucesos (categorías del Reglamento 996/2010 y Heinrich como nota,
  con pie nuevo). Todas salen en PNG, salvo la manga y las señales, que ya lo eran. Issue #58.
* **cap10** — en la tabla de señales, 3 nudos son 5,6 km/h, no 5,5.
* **cap01–cap12, seis figuras ilustradas** — se rehacen con un generador de imágenes (ChatGPT) y
  pierden la marca y la nota: las libertades del aire (el país de la aeronave es siempre el «país
  de origen», también en la quinta, cuyo tramo entre B y C se destaca); las prioridades de paso
  (viñetas rotuladas y rumbos claros, con quien cede en ámbar); las alturas mínimas (los 300 m se
  miden desde el obstáculo más alto y el planeador de ladera vuela a barlovento); las dependencias
  ATC (el ACC fuera del aeropuerto y la torre con el circuito); el circuito de tránsito (un
  planeador, sin IP ni «tramo de entrada»); y *safety* frente a *security* (sin seguridad laboral
  ni ciberseguridad). En cap05, la remisión a la figura de prioridades pasa del caso del aterrizaje,
  que no dibuja, a la frase que abre «Situaciones de conflicto». Issue #58.
* **cap03, ubicación de la matrícula** — se conserva la figura y se quitan la marca y la nota del
  pie. Issue #58.

### Maqueta y producción

* **Índice alfabético del PDF** — cada entrada usa el rótulo del glosario, no su equivalente inglés ni la clave de búsqueda más larga. Las siglas aparecen por la sigla y por su desarrollo («CTR» y «Zona de control»). El cambio está en el filtro común `glosario-enlaces.lua` y afecta a los nueve libros (#46). La palabra «visibilidad» deja de enlazar con la entrada CAVOK del glosario.

## [1.0-rc.16] — 18 de noviembre de 2026

**Qué releer:** nada. El contenido no cambia respecto a la `1.0-rc.15`: sólo los reconocimientos y el estado editorial.

### Maqueta y producción

* **Reconocimientos** — Luís Ferreira, Encarnación Novillo-Fertrell, Carlos Bravo y Sergi Pujol aparecen ya con su ✓ de validación técnica en este libro.
* **Estado editorial** — los candidatos de versión dejan de salir como «En revisión» y pasan a «Candidato de versión» en la marca de agua, la portadilla y el aviso del EPUB. La nota dice que la revisión técnica por los instructores está completada.

## [1.0-rc.15] — 2 de octubre de 2026

**Qué releer:** **todo el libro**. Son las correcciones de la auditoría del 1 de octubre de 2026
(`recursos/auditorias/`, con su seguimiento), casi todas normativas, y tocan los catorce
capítulos:

* **cap01–cap07**: Real Decreto 1180/2018 en lugar del 552/2014; prioridad de paso sólo en
  convergencia; qué documentación va a bordo; ARC, defectos y seguro; marcas en el intradós y
  bandera; TMG, Clase 2 y recencia por método de lanzamiento; alturas mínimas; la reducción a
  1.500 m, que no vale para planeadores; la franja VMC baja; oxígeno e instrumentos; separación
  ATC, transpondedor y zonas R y D.
* **cap08–cap14**: fases de emergencia y AFIS; SUP, PIB y AIRAC; señales de SERA y campos
  externos; centros de salvamento y balizas; mercancías peligrosas y marco de la *security*; la
  autoridad que sustituye a la CIAIAC y los sucesos de notificación obligatoria; el régimen de
  infracciones de la LSA, que cambia entero.
* **Glosario** (*Autoridad de investigación de accidentes*, *AFIS*, *FIZ*, *PIB* y *SUP*, nuevas;
  *CAVOK*, *CIAIAC*, *DETRESFA*, *ELT* y *RSC*), **Bibliografía** y **licencia** de los
  preliminares.
* Las 21 figuras que hay que rehacer llevan encima la marca «EN REVISIÓN» y, al final del pie,
  *(CORREGIR: …)* con lo que está mal; entre ellas vuelven las tres que se habían retirado (regla
  semicircular, flujo de notificación y escala de infracciones).

### Corregido

* **cap06, mínimos VMC, y su tarjeta Anki** — el capítulo permitía bajar la visibilidad a 1.500 m
  volando a menos de 140 kt en espacio no controlado. SERA sólo lo admite «cuando así lo prescriba la
  autoridad competente», y España lo ha prescrito únicamente para helicópteros y aviones de
  operaciones aéreas especializadas (Real Decreto 1180/2018, art. 30). Para un planeador el mínimo
  sigue siendo 5 km. Se corrige el cuerpo, el post-it y la tarjeta `minimos-vmc-baja-cota`.
* **cap01 y cap05, Real Decreto 552/2014** — el capítulo citaba como vigente un real decreto que el
  Real Decreto 1180/2018 derogó en 2018. Las excepciones de altura mínima del vuelo de ladera y de
  las prácticas de aterrizaje forzoso siguen siendo las mismas, palabra por palabra, pero ahora están
  en el **artículo 33 del RD 1180/2018**. Cambia la cita en cap01, en el cuerpo y el post-it de cap05
  y en el fundamento de la tarjeta `excepcion-rd-552-2014`, que conserva su identificador. La
  entrada [1.0-rc.11] de este registro, que citaba el RD 552/2014, se deja como estaba.
* **cap13, Glosario y tarjetas Anki, CIAIAC** — la CIAIAC quedó suprimida el 15 de julio de 2026, al
  constituirse la Autoridad Administrativa Independiente para la Investigación Técnica de Accidentes
  e Incidentes ferroviarios, marítimos y de aviación civil (Ley 2/2024, disposición adicional
  primera). El capítulo habla ahora de «la autoridad de investigación de accidentes» y explica el
  relevo; el glosario añade la entrada de la Autoridad y marca la CIAIAC como suprimida.
* **cap03, matrícula española, y su tarjeta Anki** — el Real Decreto 1029/2025, en vigor desde el 3
  de diciembre de 2025, fija la matrícula en EC- y cuatro letras, aunque se siguen asignando tres
  hasta agotar las series. Se añade ese matiz, que el Registro lo gestiona AESA y la cita de la
  Orden FOM/1687/2015 como norma española de las marcas.
* **Bibliografía, SERA y Real Decreto 1180/2018** — la entrada de SERA decía que «en España se aplica
  mediante el Real Decreto 552/2014». SERA es un reglamento de la UE y se aplica directamente, sin
  transposición; y el RD 552/2014 está derogado desde el 11 de noviembre de 2018 por el Real Decreto
  1180/2018, que es quien lo desarrolla hoy. Se corrige la entrada y se añade una para el RD
  1180/2018. Hallazgo NOR-02 de la auditoría del libro 01.
* **cap01 y cap05, prioridad de paso, y su tarjeta Anki** — el recuadro de Seguridad del cap01
  decía que «un planeador siempre tiene prioridad sobre aeronaves de motor», y la regla de oro del
  cap05 resumía «Globo > Planeador > Motor». En SERA.3210 esa jerarquía sólo decide en
  **convergencia**: de frente viran los dos a la derecha, quien alcanza se aparta sea cual sea su
  categoría y todos ceden a quien aterriza o tiene la maniobrabilidad alterada. Se dice así en los
  dos capítulos, el post-it y la tarjeta `prioridad-y-frente`.
* **cap02 y cap12, documentación** — el cap02 atribuía a Part-SAO la obligación de llevar a bordo
  el CofA, el ARC, la matrícula, el seguro y la licencia de radio. SAO.GEN.155 sólo exige a bordo el
  Manual de Vuelo, las cartas, el plan de vuelo y la información de interceptación; los certificados
  pueden quedarse en el aeródromo (letra c). La licencia, el médico y el documento de identidad
  salen de SFCL.045, que también permite dejarlos en el aeródromo en vuelos a la vista de él: por
  eso el «lleva siempre» del cap12 era falso.
* **cap07 y cap08, separación ATC, y sus tarjetas Anki** — el texto decía que en el espacio
  controlado el ATC «te separa» y que la responsabilidad de no chocar «es del controlador». Al VFR,
  el ATC sólo lo separa del IFR en clase C y de nadie en clase D (SERA, apéndice 4), y evitar la
  colisión es siempre responsabilidad del piloto al mando (SERA.3201).
* **cap07, transpondedor** — la tabla de clases lo ligaba a la C y a la D. En España no depende de
  la clase: es obligatorio a FL145 o superior, en los TMA que enumera el AIP y en las TMZ, salvo
  exención de la DGAC (AIP ENR 1.6). Se quita de la tabla y se explica debajo.
* **cap13, sucesos de notificación obligatoria** — no son sólo los accidentes e incidentes graves:
  también los de la lista del Reglamento de Ejecución (UE) 2015/1018 (anexo V, sección 2), como una
  violación de espacio aéreo o una cuasicolisión. El plazo de 72 horas cuenta desde que se tiene
  conocimiento del suceso (Reglamento (UE) 376/2014, art. 4.7). Viñeta nueva en el post-it y
  tarjeta nueva `sucesos-de-notificacion-obligatoria`.
* **cap14, infracciones y sanciones, y sus tarjetas Anki** — las tres listas de infracciones no eran
  las de la Ley 21/2003. La ley gradúa las infracciones del piloto por sus consecuencias (art. 44):
  leve el incumplimiento, grave si causa un incidente grave o lesiones graves, muy grave si causa un
  accidente o una muerte. Se explica así, con las cuantías del art. 55.1 y las sanciones accesorias
  del art. 56 (suspensión o revocación de la licencia; la inhabilitación sólo con dos muy graves en
  un año). Volar bajo los efectos del alcohol es, además, delito (Ley 209/1964, art. 31). Tarjetas
  nuevas `lsa-gravedad-por-consecuencias` y `alcohol-es-delito`; la de `infracciones-muy-graves`
  cambia de pregunta.
* **cap02, prórroga del ARC** — «entorno controlado» es terminología de la antigua Part-M. Part-ML
  (ML.A.902 b)) exige que la misma CAMO o CAO haya gestionado la aeronavegabilidad sin interrupción
  desde que se expidió el ARC; se dice así. El pie de la figura del ciclo del ARC avisa de que su
  último tramo, rotulado como caducado, es válido, hasta que la figura se rehaga.
* **cap02, defectos** — el reporte de defectos parecía una cortesía. ML.A.403 a) obliga a
  rectificar antes del vuelo cualquier defecto que ponga seriamente en peligro la seguridad. Se
  distingue además el diario de a bordo (*journey log*) del registro técnico.
* **cap02 y su tarjeta Anki, seguro** — «la aseguradora rechazará la cobertura» pasa a «puede
  negarse a cubrirte o repetir contra ti»: depende de cada póliza.
* **cap03, post-it y tarjeta Anki, ubicación de las marcas** — el resumen decía «en el fuselaje o
  la cola (y bajo las alas en algunos casos)», al revés que el propio capítulo y que la Orden
  FOM/1687/2015 (anexo II A): las marcas van siempre una vez en el intradós del ala y, además, en el
  fuselaje o la cola. El pie de la figura de ubicación avisa de que el dibujo las pone en el
  extradós y llama «nacionalidad» a la bandera, hasta que se rehaga.
* **cap03, bandera** — la Orden admite una franja con los colores de la bandera, por encima de las
  marcas y paralela a la línea de vuelo, o la propia bandera en cualquier superficie exterior, en
  ambos casos con al menos la altura de las marcas (anexo II D). El capítulo sólo daba la primera
  forma, y mezclaba las condiciones de las dos.
* **cap04, motoveleros de turismo** — la licencia daba derecho a volar «planeadores y
  motoveleros». Con la prueba de pericia hecha en planeador, el TMG exige extender las atribuciones
  (SFCL.150) y tiene su propia recencia (SFCL.160 b)). Se dice así, con tarjeta Anki nueva
  `spl-y-tmg`.
* **cap04, Clase 2** — la apertura prometía comparar el médico LAPL y el Clase 2, y sólo se
  explicaba el primero. Se añade cuándo es obligatoria la Clase 2 (operaciones comerciales con
  planeador, MED.A.030 c) 4)) y su validez por edades (MED.A.045 a) 3)).
* **cap04 y su tarjeta Anki, pasajeros** — «el incumplimiento implica sanción y pérdida de
  cobertura del seguro» salía de un recuadro de Normativa sin que SFCL.115 diga nada de eso. Pasa
  fuera del recuadro y con el matiz de la póliza.
* **cap05, post-it y tarjeta Anki, altura mínima fuera de zonas pobladas** — SERA.5005 f) 2) no
  pide sólo 150 m sobre tierra o agua: también 150 m sobre el obstáculo más alto en un radio de
  150 m. Sin eso, volar a 150 m junto a una antena de 100 m parecía legal.
* **cap05, post-it y tarjeta Anki, aterrizajes forzosos** — faltaban dos condiciones del art. 33.1 b)
  del Real Decreto 1180/2018: que no haya riesgo ni molestias para personas o bienes, y el estudio
  de seguridad del operador. Se avisa además de que «50 m (150 ft)» es la cifra de la norma, aunque
  50 m son unos 164 ft (hallazgo H1 de la auditoría de julio). El pie de la figura de alturas
  mínimas advierte de que su viñeta de ladera pone el planeador a sotavento, hasta que se rehaga.
* **cap06, post-it y tarjeta Anki, franja VMC baja** — «por debajo de 3.000 ft AMSL (o 1.000 ft
  AGL)» no decía cuál de los dos vale. SERA.5001 toma el mayor: sobre la meseta, la franja llega a
  unos 3.600 ft AMSL. Se explica con ese ejemplo.
* **cap06, oxígeno** — el AMC1 SAO.OP.150 se presentaba con «deberá» y «debe», como si fuera el
  reglamento. Es un medio aceptable de cumplimiento («should»); se dice así, y en qué se diferencia
  de SAO.OP.150, que es el que obliga.
* **cap06 y post-it, instrumentos** — a SAO.IDE.105 b) le faltaba su primer supuesto: el vuelo en
  VMC sin referencia exterior para mantener la actitud (mar, desierto o nieve, según el GM1). Y el
  rumbo magnético lo añaden los planeadores motorizados, no sólo los TMG.
* **cap06, remisión al plan de vuelo** — la operativa por radio del plan de vuelo está en el
  capítulo 2 del libro 4, no en el 3, desde que ese libro se renumeró.
* **cap07, zonas R y D** — el texto decía que por una zona R «normalmente se puede pasar si está
  inactiva», y que en una D se puede entrar bajo propia responsabilidad, pero la figura del mismo
  capítulo muestra una R permanente con el sobrevuelo prohibido (LER170, Monfragüe) y una D que exige
  coordinación previa (LED125, Base Aérea de Talavera). Se explica que las condiciones de cada zona
  están en el AIP (ENR 5.1), con esos dos ejemplos, y el pie de la figura lleva la fecha de
  contraste.
* **cap07, remisión a la interceptación** — está en el capítulo 6 del libro 4, no en el 8, desde
  que ese libro se renumeró.
* **cap08, fases de emergencia** — se daban tres situaciones de INCERFA, y la tercera («dudas sobre
  la seguridad») no es un supuesto de ATS.TR.405 sino la definición de la fase; no se daban los
  supuestos de ALERFA ni los de DETRESFA, que incluye el aterrizaje forzoso; y parecía que el centro
  coordinador de salvamento sólo intervenía desde ALERFA, cuando se le informa desde la primera fase.
  Se reescribe según el Reglamento de Ejecución (UE) 2017/373, ATS.TR.405.
* **cap08, cap11, Glosario y tarjeta Anki, DETRESFA** — la definición decía «amenazados por un
  peligro grave e inminente **y** necesitan ayuda inmediata»; la norma dice «**o**».
* **cap08 y Glosario, AFIS** — faltaba el servicio de información de vuelo de aeródromo, que en
  España prestan algunos aeródromos no controlados con su FIZ, y que el FIS en ruta lo presta el ACC
  (en Canarias, fuera del espacio controlado, el FIC), según el AIP GEN 3.3. Entradas nuevas *AFIS* y
  *FIZ* en el glosario.
* **cap08, remisión a las señales luminosas** — están en el capítulo 5 del libro 4, no en el 7,
  desde que ese libro se renumeró.
* **cap09 y Glosario, SUP y PIB** — faltaban los suplementos al AIP (SUP), donde se publican los
  cambios temporales largos, frecuentes en vuelo a vela (campeonatos, zonas temporales), y el
  boletín de información previa al vuelo (PIB), que es como se consultan los NOTAM en la práctica.
  Apartado nuevo, viñeta en el post-it, entradas *SUP* y *PIB* en el glosario y tarjeta Anki nueva
  `sup-y-airac`.
* **cap09, AIRAC y estructura del AIP** — el ciclo AIRAC no daba su cifra, típica de examen: 28
  días, con la información en manos del usuario al menos 28 días antes (AIP GEN 3.1). Y el AIP se
  organiza en tres partes, no en tres volúmenes.
* **cap10 y tarjeta Anki, señales de tierra** — la mancuerna obligaba a usar «SOLO pistas y calles
  pavimentadas»; SERA no habla de pavimento, y en un campo de vuelo a vela las pistas suelen ser de
  hierba. Se añaden las cuatro señales de SERA, apéndice 1, 3.2, que faltaban: la mancuerna con
  barras negras, las cruces sobre pistas o calles de rodaje cerradas, las dos cifras de la
  dirección de despegue y la letra C. Y se ajustan a la norma la T (se aterriza «hacia su
  travesaño»), la cruz roja (prohíbe aterrizar, no cierra el aeródromo) y la diagonal única. El pie
  de la figura del área de señales advierte de sus dos errores hasta que se rehaga.
* **cap10, campos externos y tomas fuera de campo** — la sección no citaba ninguna norma. Se apoya
  ahora en Part-SAO (lugar de operación y SAO.OP.100), en el Real Decreto 1189/2011 (aeródromo
  eventual: hasta 40 operaciones al año y 15 al mes) y en SERA.4020 (aviso de llegada si había plan
  de vuelo, con remisión al libro 7). La responsabilidad por daños es de quien opera el planeador,
  cubierta por el seguro obligatorio del Reglamento (CE) 785/2004. La apertura y el post-it recogen
  ya esta sección, que es la mitad del título del epígrafe del syllabus.
* **cap10, tramo base** — «altura mínima de inicio: 150 m» parecía un límite legal; es una
  referencia de instrucción, como dice el libro 6.
* **cap10, remisión a las señales luminosas** — están en el capítulo 5 del libro 4, no en el 7.
* **cap11, centros coordinadores de salvamento** — el de Palma no cubre sólo «el Mediterráneo y
  Baleares»: su región coincide con la FIR Barcelona, que incluye el nordeste peninsular y el
  Levante, más Andorra (AIP GEN 3.6). Quien vuela en Cataluña o Valencia depende de Palma. Se usa el
  nombre del AIP (ARCC), se actualiza el del Ejército del Aire y del Espacio y se retira la mención a
  los subcentros (RSC), que el AIP no publica; el glosario lo aclara en su entrada.
* **cap11, Glosario y tarjeta Anki, balizas** — la figura del capítulo empieza por la baliza ELT y
  el satélite, pero el texto no las explicaba. Apartado nuevo: 406 MHz para la detección por
  satélite (Cospas-Sarsat), 121,5 MHz para la localización final, el registro de la baliza y lo
  que pide Part-SAO sobre zonas de SAR difícil (SAO.IDE.125 y su AMC1). Viñeta en el post-it y
  tarjeta nueva `balizas-elt-plb`.
* **cap12, post-it y tarjeta Anki, mercancías peligrosas** — la excepción se describía como
  «oxígeno medicinal aprobado, baterías de litio de uso personal» y, en el resumen, «excepciones
  aprobadas». SAO.GEN.150 hace al piloto al mando responsable de no permitirlas a bordo, y sólo
  considera autorizadas, sin aprobación, cantidades razonables de artículos para la seguridad del
  vuelo. Qué artículos concretos entran queda pendiente de consulta. Tarjeta nueva
  `mercancias-peligrosas-planeador`.
* **cap12, artículos prohibidos y mercancías peligrosas** — el capítulo trataba las mercancías
  peligrosas, que son *safety* (Anexo 18), como si fueran *security*. Se distinguen de los
  artículos prohibidos del Reglamento (CE) 300/2008, que sí son *security*.
* **cap12, marco normativo de la *security*** — el capítulo no citaba ninguna norma. Se añaden el
  Anexo 17, los Reglamentos 300/2008 y 2015/1998 y el Programa Nacional de Seguridad (LSA, art. 3),
  y se explican la zona de operaciones, el lado tierra y las zonas restringidas, que el resumen
  mencionaba sin que el cuerpo las tratara; el acceso no autorizado es infracción muy grave (LSA,
  art. 48.3). Las conductas del piloto quedan rotuladas como buenas prácticas.
* **cap13, post-it y tarjeta Anki, incidente grave** — la definición añadía «o el suceso puso (o
  pudo poner) en peligro la seguridad de la operación», que no está en el Reglamento (UE) 996/2010
  (art. 2.16) y la confunde con la de incidente. El cuerpo ya era correcto.
* **cap14, el derecho nacional** — el capítulo se reducía a la Ley de Seguridad Aérea. Se añade un
  mapa breve: la Ley 48/1960 de Navegación Aérea, la Ley 209/1964 Penal y Procesal, el Real Decreto
  1180/2018, el Real Decreto 1088/2020 de notificación de sucesos y la Ley 2/2024.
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
* **Glosario, CAVOK** — faltaban tres condiciones: la altitud mínima de sector más alta cuando
  supera los 5.000 ft, los torrecúmulos a cualquier altura y que no se notifique la visibilidad
  mínima (Reglamento de Ejecución (UE) 2017/373). Los libros 03 y 04 ya lo decían bien.
* **Licencia (preliminares)** — el syllabus se atribuía a «EASA-FCL»; el AMC1 SFCL.130 pertenece a
  la Part-SFCL. Hallazgo NOR-19 de la auditoría del libro 01; el rótulo «Validación por AESA» se
  mantiene.
* **cap01, AMC y medios alternativos** — «si sigues los AMC, automáticamente cumples la norma» y
  el medio alternativo «con bastante papeleo» exageraban. Los AMC son la vía reconocida para
  demostrar el cumplimiento; un medio alternativo (AltMoC) debe garantizar que se cumple igual, y en
  operaciones de planeador no necesita aprobación de la autoridad (GM1 SAO.GEN.110(b)(2)).
* **cap01, precisiones** — el Reglamento 2018/1139 es la norma de mayor rango del sistema de EASA,
  no «del sistema europeo» (por encima están los Tratados); el 2018/1976 es un Reglamento de
  Ejecución; y el TMG, la acrobacia y el remolque no son todos «habilitaciones». Los pies de las
  figuras de las libertades y de la estructura normativa avisan de sus errores.
* **cap02, CofA** — su validez ilimitada tiene las condiciones de 21.A.181: diseño de tipo y
  mantenimiento, misma matrícula, certificado de tipo no anulado y CofA no revocado ni objeto de
  renuncia. La Part-ML es el «Anexo V ter» en la versión española, no el «Anexo Vb». El pie de la
  figura del CofA avisa de que el modelo cita un reglamento derogado y es de un avión.
* **cap03, placa de identificación** — el texto fundía dos placas: la de matrícula, de material
  incombustible y con la marca de nacionalidad y matrícula (Orden FOM/1687/2015, art. 5), y la del
  fabricante, ignífuga, con nombre, modelo y número de serie (21.A.801). Se distinguen, y se aclara
  que la foto es de una placa de fabricante.
* **cap04, atribuciones de la SPL** — faltaban las condiciones para volar con remuneración o en
  operaciones comerciales (18 años y 75 h o 200 lanzamientos tras la licencia, SFCL.115 a) 3)) y la
  remuneración de instructores y examinadores (SFCL.115 b)).
* **cap04 y tarjeta Anki, cambios de salud y recencia** — «nuevas gafas» pasa a «necesitar lentes
  correctoras por primera vez», y se añaden la medicación habitual y el ingreso hospitalario
  (MED.A.020). En la regla de oro, «15 despegues» pasa a «15 lanzamientos», como dice SFCL.160. El
  pie de la figura de validez del médico avisa de lo que el dibujo no recoge.
* **cap05, figura de prioridades** — el pie nombraba dos situaciones y la imagen tiene tres
  viñetas sin rótulos; el pie lo dice ahora, hasta que la figura se rehaga.
* **cap06, regla semicircular** — no citaba fuente y databa la orientación Norte-Sur «desde 2019»;
  sale del Real Decreto 1180/2018 (art. 6 y anexo I) y del AIP ENR 1.7. Los ejemplos de niveles de
  vuelo (FL 35, 45, 55) quedaban por debajo de la altitud de transición; pasan a FL 65, 75, 85 y 95.
* **cap06 y tarjeta Anki, reglajes de altímetro** — la mnemotecnia «QFE = Field Elevation» invertía
  la realidad: con QFE el altímetro marca 0 en el campo; es con QNH cuando marca su elevación. Se
  avisa de que es sólo un truco, y la tarjeta trata el QNE como lectura con 1013,25 hPa calados, no
  como un reglaje que alguien te dé.
* **cap06, comprobaciones previas al vuelo** — el resumen mencionaba SAO.GEN.130 sin que el cuerpo
  lo tratara. Se añade al cuerpo.
* **cap07, RMZ** — no son sólo espacio no controlado: también existen en clase E (SERA.6005 a)). La
  llamada inicial se hace antes de entrar e incluye posición y nivel; el ejemplo de la regla de oro
  se corrige.
* **cap07 y tarjeta Anki, clase C por encima de FL195** — «el espacio aéreo español es
  mayoritariamente Clase G» omitía que todo lo que está por encima de FL195 es clase C
  (SERA.6001 b)).
* **cap07, autorizaciones** — el resumen decía que una autorización no exime al piloto de su
  responsabilidad sin que el cuerpo lo explicara. Se añade al cuerpo, con SERA.3201.
* **cap08, objetivos del ATS y figuras** — SERA.7001 limita a los obstáculos del área de maniobras
  la prevención de colisiones con obstáculos. Los pies de las figuras de dependencias y de fases de
  emergencia avisan de sus desajustes con el texto.
* **cap09, NOTAM** — la apertura prometía enseñar a usar Insignia, y el capítulo no lo hacía; la
  promesa se ajusta. La figura del NOTAM aparecía antes de presentarlo y nadie explicaba sus campos:
  ahora va después, con una línea sobre los campos A, B, C y E y el formato de la fecha. Su pie avisa
  de que las pistas reales de Zaragoza son 12L/30R y 12R/30L.
* **cap11, acuse de las señales tierra-aire** — el superviviente no sabía cómo reconocer que el
  avión le había entendido: alabeo de alas de día, dos destellos de faros o luces de navegación de
  noche (AIP GEN 3.6, 6.3). El tamaño de 2,5 m de las señales queda pendiente de cotejar con el
  Anexo 12.
* **cap12, figuras** — sus pies explican que la *safety* aeronáutica no es la seguridad laboral que
  sugiere el dibujo y para qué sirve reconocer las etiquetas de mercancías peligrosas.
* **cap13 y tarjeta Anki, accidente y restos** — la definición de accidente no tenía su ventana
  temporal ni sus exclusiones (un roce en el extremo de un ala no es, por sí solo, un accidente), y
  la excepción para mover restos era más estrecha que la del Reglamento 996/2010 (art. 13): por
  seguridad, para socorrer a los heridos o con autorización, fotografiando antes lo que se mueva.
  El pie de la pirámide de sucesos avisa de que sus cifras no son las de Heinrich.
* **cap13 y cap14, AESA** — se presentaba sólo como vigilante y sancionadora. Gestiona además el
  SNS, y lo que sepa sólo por una notificación no puede usarlo contra un error involuntario
  (Reglamento 376/2014, art. 16.6); y es quien expide la licencia y lleva el Registro de matrícula
  (Real Decreto 184/2008, art. 9).
* **cap10, figuras de la manga y del circuito** — sus pies avisan de que los 3 nudos por franja son
  una referencia orientativa y corrigen dos conversiones mal redondeadas, y de que el circuito, aunque
  dibujado con un avión, es el mismo para el planeador.

### Añadido

* **cap04, recencia por método de lanzamiento** — el capítulo presentaba el «5-15-2» como
  suficiente para mantenerse legal. SFCL.155 limita además las atribuciones a los métodos de
  lanzamiento en los que se ha formado el piloto y exige, para cada uno, 5 lanzamientos en los últimos
  24 meses (2 con cable elástico). Apartado nuevo, viñeta en el post-it y tarjeta nueva
  `recencia-por-metodo-de-lanzamiento`.

### Cambiado

* **Introducción y cap01–cap14, redacción** — se reescriben las entradillas de los capítulos y unas
  cuarenta frases que sonaban a fórmula («es vital», «la clave», «tu red de seguridad final»,
  «no es X: es Y») por otras más directas. No cambian los datos, las normas citadas, los post-it,
  las figuras ni la terminología.
* **Figuras por rehacer: marca «EN REVISIÓN» y nota en el pie** — las 21 figuras en las que la
  auditoría encontró algún error llevan encima, en diagonal, la marca «EN REVISIÓN», en el PDF, el
  EPUB y la web, y su pie termina con *(CORREGIR: …)*, que dice qué está mal. La nota no sale en el
  índice de ilustraciones. Los avisos que ya llevaban algunos pies pasan a este formato. Las tres
  figuras que se habían retirado vuelven así marcadas: la de la regla semicircular, que reparte los
  niveles Este-Oeste, al revés que la regla española; la del flujo de notificación, que da por
  voluntario todo lo que no sea accidente o incidente grave; y la escala de infracciones, que las
  clasifica por tipo de conducta y no por sus consecuencias, como la LSA. Al sustituir cada figura
  se quitan la marca y la nota.

## [1.0-rc.14] — 7 de agosto de 2026

**Qué releer:** **nada.** El único cambio es el enlace del apéndice del syllabus y su QR; ni el texto ni las figuras cambian.

### Maqueta y producción

* **Apéndice del syllabus, «Ponte a prueba»** — el enlace pasa de `/tests/` a `/examenes/`; el PDF añade un QR hacia la misma página. No cambia lo que se estudia.

## [1.0-rc.13] — 2 de agosto de 2026

**Qué releer:** **Glosario y el resumen de cap07.** El glosario estrena convención de rótulos y la entrada CAVOK dice ya cuáles son las condiciones. El post-it de cap07 incorpora la clase B, que el propio capítulo ya explicaba. Ninguna definición técnica cambia de fondo.

### Cambiado

* **cap07, resumen del capítulo** — el post-it enumeraba las clases controladas como «A, C, D y E» y se saltaba la B, que sí aparece en el recuadro de Airmanship del propio capítulo. Ahora dice que en B, C y D el VFR necesita autorización y comunicación bilateral, con la nota de que la B no se usa en España. La tabla de clases no cambia: mantiene a propósito sólo las que se vuelan aquí.
* **Glosario, rótulos de `AGL` y `AMSL`** — pasan a «Altura sobre el terreno» y «Altitud sobre el nivel del mar», que es la forma del libro 09 y la única que distingue altura de altitud, como ya hacían las propias definiciones.
* **Glosario, entrada «CAVOK»** — la definición dice ahora cuáles son las condiciones (10 km, sin nubes por debajo de 5.000 ft ni Cb, sin tiempo significativo) y advierte de que «Ceiling And Visibility OK» es un retroacrónimo de club, no la denominación de OACI. El rótulo, que ya era el oficial, no cambia: son los libros 03 y 04 los que se alinean con éste.
* **Glosario, rótulo de `NOTAM`** — «Notice to Airmen» con la capitalización del resto de desarrollos ingleses de la colección.
## [1.0-rc.12] — 31 de julio de 2026

### Maqueta y producción

* **cap05, tres ilustraciones rehechas** — ninguna cambia la regla que enseñan.
  * *Prioridades de paso* — el fondo era un cielo fotográfico, y los planeadores se veían en planta: se miraba desde arriba con fondo de cielo. Ahora el fondo es la vista cenital del terreno, coherente con esa planta, y los planeadores y las flechas van en azul marino sobre él.
  * *Preferencia de paso en ladera* — la ladera era un contorno vacío que podía leerse como una línea más del dibujo; ahora va rellena en color tierra y se distingue del aire a la primera.
  * *Alturas mínimas* — mismo dibujo, trazo redibujado y azul más oscuro para igualarlo a las otras dos.

## [1.0-rc.11] — 28 de julio de 2026

**Qué releer:** **cap05, prioridad de paso en ladera y excepciones de altura mínima.** Dos atribuciones normativas equivocadas y una enumeración incompleta. Lo que el alumno debe hacer en vuelo no cambia; sí cambia de dónde sale la regla, que es lo que un examen tiene que poder citar.

### Corregido

* **cap05, prioridad en ladera** — la regla de que tiene paso quien lleva la montaña a su derecha se presentaba dentro del bloque de SERA, dando a entender que el reglamento la recoge. **No está en SERA**: es convención universal del vuelo a vela. La regla que SERA.3210 c) 1) sí da para el encuentro de frente —virar ambos a la derecha— es justamente inaplicable con la ladera a la derecha, que es la razón de ser de la convención. Corregido en el cuerpo y en el resumen.
* **cap05, alturas mínimas** — las excepciones del vuelo de ladera y del entrenamiento de aterrizajes forzosos no salían de ninguna norma identificada («la norma reconoce nuestra operativa particular»). Salen del **artículo 15 del Real Decreto 552/2014**, por la vía que abre SERA.5005 f) («con permiso de la autoridad competente») y que el AMC1 SERA.5005 f) encarga concretar a esa autoridad, nombrando el vuelo de ladera y las prácticas de aterrizaje forzoso. Se precisa además que la excepción lo es de SERA.5005 f) 2) —los 150 m de campo abierto—, no de los 300 m de zona poblada.
* **cap05, distancia en las tomas de entrenamiento** — los 150 m deben mantenerse respecto de «cualquier persona, vehículo o embarcación que se encuentre en la superficie y con todo obstáculo artificial» (RD 552/2014, art. 15). El texto decía «persona, vehículo o edificio»: dejaba fuera las embarcaciones y estrechaba a edificios lo que la norma extiende a cualquier obstáculo artificial.

## [1.0-rc.10] — 27 de julio de 2026

### Maqueta y producción

* **Maquetación Typst** — corrección del solapamiento en páginas de parte, ajuste de la marca de agua «En revisión» y ordenación del índice alfabético sin tildes.

## [1.0-rc.9] — 22 de julio de 2026

**Qué releer:** **Glosario.** Se normalizan las referencias a capítulos en las definiciones. El temario no cambia.

### Cambiado

* **Glosario** — se eliminan las referencias redundantes a capítulos en las definiciones de términos y acrónimos.

### Maqueta y producción

* **Créditos** — se añade un espaciado vertical (`v(1.5em)`) al bloque de créditos en la maquetación Typst para evitar que queden demasiado juntos con el contenido adyacente.
* **Colofón** — se homogeneiza el texto del colofón en todos los libros para que sea idéntico al de Derecho Aéreo, incluyendo la referencia dinámica al repositorio y el uso de Quarto y la extensión `orange-book-es`.
* **Índice alfabético** — generación automática de un índice de términos al final del libro para la versión PDF (Typst), utilizando el paquete `in-dexter` y referenciando los términos del glosario a 3 columnas.
* **Enlaces al glosario** — enlace automático en el PDF (Typst) de la primera aparición de cada término y acrónimo del glosario en el cuerpo de cada capítulo.
## [1.0-rc.8] — 18 de julio de 2026

**Qué releer:** **Preliminares, página de licencia.** El temario no cambia.

### Cambiado

* **Licencia** — la mención institucional pasa de «avalado por AESA» a «temarios validados por
  AESA», siguiendo la formulación indicada por AESA.

## [1.0-rc.7] — 18 de julio de 2026

**Qué releer:** **Preliminares, página de licencia; Glosario completo; cambios terminológicos
puntuales en los capítulos 1, 2, 6, 7, 8, 9 y 11; y remisiones a otros libros en `cap02`,
`cap06`, `cap08` y `cap10`.**

### Cambiado

* **Licencia** — el libro pasa a **CC BY-SA 4.0**: mantiene atribución y añade la
  obligación de compartir las adaptaciones bajo la misma licencia o una compatible.
* **Glosario y siglas aeronáuticas** — se corrigen expansiones y definiciones, se incorporan las
  siglas empleadas en el libro y se armonizan los usos de TMA, VFR, TMZ, NOTAM y las fases
  INCERFA/ALERFA/DETRESFA.
* **cap02**, **cap06**, **cap08**, **cap10** — referencias a otros libros: se completa el título
  donde antes solo aparecía el número.

### Estado en esta versión

* 14 capítulos y 3 apéndices, entre ellos el glosario y la bibliografía.
* Estado editorial: **En revisión**, deducido de la versión 1.0-rc.7.
* La marca de agua y el aviso del EPUB desaparecen solos al pasar a `1.0.0`.

## [1.0-rc.6] — 17 de julio de 2026

**Qué releer:** **El `cap08` entero, más los títulos tocados y el epígrafe.** El resto del temario no
cambia ni una línea.

El `cap08` sí: estrena un apartado sobre **Gestión del Tránsito Aéreo (ATM)** que antes no existía.
El syllabus 1.8 lo pide junto al ATS y el capítulo sólo desarrollaba el ATS —tampoco lo hacía el
AsciiDoc del que viene: «ATM» aparecía en toda la colección únicamente en esa línea del syllabus—.
**Es contenido nuevo y necesita revisión técnica**, no sólo de estilo.

Los títulos de capítulo se comían el paréntesis en inglés que trae el syllabus. El syllabus es la
raíz del proyecto y el título copia su entrada; sólo se le aplica la norma española de mayúsculas y
los términos ingleses van en cursiva. El CI lo comprueba ahora en los 76 capítulos de la colección.

### Cambiado

* **Título del libro** — recupera el «(ATC)» que su cubierta y su apéndice ya llevaban:
  «Derecho Aéreo y Procedimientos de Control de Tránsito Aéreo (ATC)».
* **Títulos de `cap02`, `cap08`, `cap11` y `cap12`** — pasan a decir lo que dice el syllabus:
  «Aeronavegabilidad (*airworthiness*) de aeronaves», «Búsqueda y salvamento (*search and
  rescue*)», «Seguridad (*security*)». El `cap08` conserva su texto y sólo ajusta las
  mayúsculas a la norma española.
* **cap08, «Servicio de Tránsito Aéreo (ATS) y Gestión del Tránsito Aéreo (ATM)»** — el título
  estaba truncado en «Servicio de Tránsito Aéreo (»: el importador de AsciiDoc se atragantó con las
  macros que iban dentro del paréntesis. Ahora es **idéntico a la entrada 1.8 del syllabus**, con sus
  mayúsculas: el syllabus es la raíz del proyecto y el título lo copia, no al revés.
* **cap08, apartado nuevo «La gestión del tránsito aéreo (ATM)»** — el capítulo cubre ya lo que su
  título promete: qué es el ATM y sus tres patas (ATS, ASM y ATFM), el concepto de uso flexible del
  espacio aéreo (FUA) con sus tres niveles y las estructuras que sólo existen a ratos (TSA, TRA,
  CDR), y la gestión de afluencia (ATFM), que no afecta a un planeador en Clase G. El resumen del
  capítulo lo recoge.
* **Epígrafe** — el libro abre ahora con una cita propia, de un anónimo de la tradición oral de la
  seguridad aérea, elegida para esta asignatura. Los 9 libros compartían la misma cita de Frank
  Borman, que además pertenece a Factores Humanos.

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
  (`01-derecho-aereo-atc-1.0-rc.5-260716.pdf`), para identificarlos sin abrirlos.
* **Cada libro se publica también como un solo Markdown** (`make rag`, a
  `build/rag/01-derecho-aereo-atc-1.0-rc.5-260716.md`), para cargarlo como fuente en un asistente de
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

* 14 capítulos y 3 apéndices, entre ellos el glosario y la bibliografía.
* Estado editorial: **En revisión**, deducido de la versión 1.0-rc.6.
* La marca de agua y el aviso del EPUB desaparecen solos al pasar a `1.0.0`.

## [1.0-rc.5] — 16 de julio de 2026

Versión base del registro. Lo anterior a esta fecha no está detallado entrada por entrada: el libro
se escribió antes de que existiera este fichero.

**Qué releer:** **Todo el temario.** Es la primera revisión técnica completa del libro: no hay una versión revisada anterior con la que comparar.

### Estado en esta versión

* 14 capítulos y 3 apéndices, entre ellos el glosario y la bibliografía.
* Estado editorial: **En revisión**, deducido de la versión 1.0-rc.5.
* La marca de agua y el aviso del EPUB desaparecen solos al pasar a `1.0.0`.
