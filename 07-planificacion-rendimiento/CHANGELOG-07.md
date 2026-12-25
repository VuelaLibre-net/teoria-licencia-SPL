# Registro de cambios — 07. Planificación y Rendimiento de Vuelo

**Si estudiaste con la publicación anterior**

De la edición `1.0-rc.6` de [VuelaLibre](https://vuelalibre.net/libros/planificacion-rendimiento/)
(21 de noviembre de 2026) a la `1.0.0-rc.2`.

* **Viento de cola (cap. 2).** El pósit anterior aconsejaba mantener la velocidad de
  máximo planeo en calma. Para llegar lo más lejos posible sobre el suelo, vuela algo
  más despacio, **sin bajar de la velocidad de mínimo descenso**.
* **Planeo final (cap. 2).** El antiguo pósit hablaba de llegar con 200 m, y el ejercicio
  de planeo final con viento (ahora en cap. 2) concluía mal: si reservas 300 m para el
  circuito y con 40 km/h de viento de cara llegas con 200 m, **te faltan 100 m** respecto
  a tu altura de seguridad. Los 300 m son un ejemplo.
* **Plan de vuelo (cap. 4).** Descarta los «30 minutos» en aeródromos no H24 y las
  «12 millas de la costa» de la edición anterior: el plazo de **60 minutos** aplica
  también al cruce de fronteras y, en clase E, comprueba si cruzas una zona de presentación
  obligatoria de plan de vuelo (FPMZ). En la casilla 19, **tacha los equipos que no llevas**.
  Tras aterrizar, avisa de la llegada cuanto antes: **no hay 30 minutos de cortesía**
  (a los 30 minutos sin noticias se declara la fase de incertidumbre).
* **Plan presentado en vuelo (AFIL, cap. 4).** En España se reserva para casos
  excepcionales. El antiguo pósit decía «con antelación suficiente». La dependencia
  ATS debe recibirlo **al menos 10 minutos antes** de la hora prevista
  de entrada en un área de control o de cruce de una aerovía. El plazo también se
  aplica a las áreas y rutas con servicio de asesoramiento.

**Examen en España** · El apéndice recoge el [AltMoC de AESA](https://www.seguridadaerea.gob.es/sites/default/files/FOR-EFT-DT01_Alternative_Means_of_Compliance_Theoretical_knowledge_examination_for_SPL_BPL.pdf#page=6).
Son **12 preguntas en 24 minutos** y apruebas con **9 aciertos**. Si se agrupan las
asignaturas 05 a 08, son **48 preguntas en 96 minutos**; cada asignatura se aprueba por separado.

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

**Qué releer:** tres figuras: la polar anotada y la polar con viento de cara (cap02) y el cono de
alcance (cap05). El texto de los capítulos no cambia.

#### Figuras

* **cap02, polar anotada** — la curva pasa por los puntos que lee el texto: unos 0,8 m/s a 95 km/h y
  **2 m/s a 140 km/h**. La figura marcaba unos 1,7 m/s a 140 km/h.
* **cap02, polar con viento de cara** — se añade la tangente en calma, para comparar las dos
  velocidades. Con 40 km/h de viento de cara, el mejor planeo pasa de unos **99 a unos 113 km/h**; la
  figura lo marcaba hacia 107. El eje vertical saltaba de 5,5 a 6,5 m/s.
* **cap05, cono de alcance** — un recuadro avisa de que la altura está muy exagerada: a escala, el cono
  sería casi plano.

#### Maqueta y producción

* **Todos los capítulos con figuras** — las 10 figuras estrenan estilo, con fondo blanco y dibujo plano.
  Son vectoriales, así que se ven nítidas a cualquier tamaño y pesan menos.
* **cap01, límites del biplaza** — los rótulos van dentro de la gráfica y se imprime más ancha.
* **cap01, envolvente, y cap05, los tres puntos** — se recolocan los rótulos que cruzaba una línea.
* **cap02, polar con lastre** — la velocidad va arriba, como en las otras dos polares.

### Primera impresión, del 22 de diciembre de 2026

**Qué releer:** nada; sólo cambian enlaces, no el texto.

#### Maqueta y producción

* **Todos los capítulos y apéndice del syllabus** — las citas de las 23 notas al pie enlazan a
  la fuente oficial: la CS-22 y las Easy Access Rules for Sailplanes de EASA, el Reglamento
  2018/1976 (Part-SAO), el SERA y el Reglamento 2017/373 en EUR-Lex, la sección ENR 1.10 del
  AIP España y el AltMoC de AESA. El texto de las notas no cambia. Las fuentes admitidas están
  en `tools/fuentes.yml`.

## [1.0.0-rc.1] — 18 de diciembre de 2026

**Qué releer:** el repaso inicial y, en cap04, el recuadro de plazos, el apartado del
AFIL y el pósit. En Anki, las tarjetas `plazos-de-presentacion-fpl` y `afil`.

### Corregido

* **cap04, AFIL y Anki** — se precisa cuándo se puede presentar el plan desde el
  aire en España y a qué entradas y cruces se aplica el plazo. El ejemplo de las
  12:20 UTC distingue la primera llamada de la recepción del plan por ATS.
  Fuentes en [AIP España, ENR 1.10](https://aip.enaire.es/AIP/contenido_AIP/ENR/LE_ENR_1_10_es.html)
  y SERA.4001(d)(4).

### Añadido

* **Registro de cambios** — el repaso compara los cinco pósits con los de la publicación
  anterior de VuelaLibre. La entrada de la primera candidata reúne las correcciones
  que ya incluía y recoge una sola vez el formato del examen en España.

## [1.0.0-rc.0] — 16 de diciembre de 2026

**Qué releer:** **todo el libro**, corregido tras la auditoría de diciembre de 2026: los cinco
capítulos, con los contenidos del programa añadidos, el plan de vuelo (cap04) y los ejercicios de
cap01 y cap02; las tarjetas Anki y las entradas del glosario que se citan abajo, y las figuras,
entre ellas el plan de vuelo rellenado, ahora dibujado por código.
Revisa en especial el AFIL en cap04 y Anki, la velocidad de mejor planeo en el glosario
y la bibliografía.

### Corregido

* **cap04, información de vuelo** — el texto llamaba «Centro de Información de Vuelo (FIC)» a Madrid
  y Barcelona Información. Fuera de Canarias el servicio de información de vuelo lo presta el ACC;
  sólo Canarias Información es un FIC (AIP España, GEN 3.3), como explica el Libro 1. Igual en las
  tarjetas Anki.
* **Glosario, *Velocidad de mejor planeo*** — la sigla V~G~ no aparecía en el cuerpo. La entrada
  lleva ahora también la notación V~max\ planeo~ del Libro 5 y el nombre de velocidad de máximo
  planeo, que es el que usa cap02.
* **Bibliografía** — se añaden el AIP España, el Reglamento (UE) n.º 748/2012 (Parte 21), los
  Reglamentos de Ejecución (UE) 2023/1770 y 2023/1771, la CS-22, la CS-ETSO (ETSO-C23, paracaídas),
  el Real Decreto 141/2026, el Doc 9432 de la OACI y la guía de fraseología de AESA (A-ASA-FRAS-01).
  Entre los anexos OACI más relevantes figuran ahora el 4, el 5 y el 10. La parte común es igual en
  los nueve libros (#89).
* **cap01, figura del *datum*** — la hoja de centrado imperial, con el *datum* por delante del morro,
  se sustituye por un perfil en metros y kilogramos con el *datum* en el borde de ataque, brazos
  negativos por delante y positivos por detrás, y el CG calculado (+0,33 m). El pie y el texto
  alternativo se reescriben a juego.
* **cap01, cap02 y cap04, otras figuras** — la polar anotada separa sus rótulos de las líneas y
  lleva un pie que explica las tres velocidades; el diagrama de carga rotula el 60 en los dos ejes;
  y el formulario manuscrito del plan de vuelo, con la casilla 19 mal rellenada, pasa a ser un
  esquema de las casillas con su explicación.
* **cap01, diagrama de carga** — las dos líneas discontinuas sin rótulo pasan a ser un ejemplo
  resuelto, «96 kg delante + 84 kg detrás: dentro de límites», que el texto cita. Texto
  alternativo nuevo.
* **cap04, figura del plan de vuelo** — se dibuja por código con un ejemplo sacado del texto: un
  triángulo con salida y llegada en un campo sin indicador (`ZZZZ` en las casillas 13 y 16 y
  `DEP/` y `DEST/` con coordenadas en la 18), los puntos de viraje por coordenadas en la 15 y la
  casilla 19 completa, con lo que no se lleva tachado en R/, S/, J/ y D/, la PLB en N/ y, en E/,
  las horas de luz hasta la puesta de sol. Seis llamadas señalan sólo las trampas. Pie y texto
  alternativo nuevos. Hallazgo TEC-03 de la auditoría de diciembre de 2026.
* **Apéndice del syllabus, examen** — se incorpora el formato de España según el AltMoC
  FOR-EFT-DT01 de AESA, vigente desde el 1 de julio de 2022. Son 12 preguntas en 24 minutos
  por asignatura y 48 en 96 minutos si se combinan las cuatro. Hallazgo SYL-01.
* **Reconocimientos (preliminares)** — la titulación de Pedro Berlinches decía «FES(A)», una
  errata: es «FE(S)», examinador de vuelo de planeador. Común a los nueve libros. Hallazgo ED-02h
  de la auditoría del libro 02.
* **cap05, remisión al libro 02** — «tiempo útil de conciencia», como en el libro 02. Hallazgo
  COH-03 de la auditoría del libro 02.
* **cap03, remisión al libro 03** — la onda se estudia en el capítulo 4 del libro 03, además del 2
  y el 8, y el efecto se escribe «Foehn», como allí. Hallazgo COH-12 de la auditoría del libro 03.
* **cap02, IAS y TAS en altura, y Anki** — decía que en altura la deriva con viento crece y la
  figura añadía que cambia el alcance. Es al revés: con el mismo viento cruzado, más TAS da menos
  deriva, y en aire en calma el alcance no cambia con la altitud, porque también se pierde más
  altura por minuto. Se avisa de que la regla del 2 % por cada 300 m peca por exceso frente a la
  atmósfera estándar (22 %, no 27 %, a 4.000 m) y la figura lo dibuja; el ejemplo de V~NE~ a
  6.000 m pasa a 185-200 km/h según el AFM. Hallazgo TEC-01 de la auditoría del libro 07 de
  diciembre de 2026.
* **cap01 y cap02, figuras que no muestran lo que anuncian** — la de polar y peso era una tabla
  sin curvas: ahora dibuja las dos polares, en seco y con lastre, sobre la misma tangente. La del
  *datum* es una tabla en libras y pulgadas: pie honesto y marca de revisión hasta sustituirla. La de «efecto del CG en la estabilidad» es un diagrama de carga de
  biplaza: se lleva, con su pie, a un apartado nuevo de centrado en biplaza. Hallazgo TEC-02.
* **cap04, casillas del plan de vuelo, y Anki** — casilla 9 con la estela turbulenta (`GLID/L`),
  casilla 15 con el nivel `VFR` y una ruta en coordenadas (no valen guiones ni nombres
  inventados), `DEST/` con coordenadas, y la casilla 19 se rellena **tachando lo que no se
  lleva**. La figura del formulario lleva marca de revisión hasta rehacerla. Hallazgo TEC-03.
* **cap02, limitaciones de velocidad, y Anki** — la variación de V~NE~ con la altitud no la
  regula CS 22.1505, sino CS 22.1545(a), que admite placa o marcas en el anemómetro. Se separa la
  V~A~ (maniobra) de la V~RA~ (aire turbulento). Hallazgo NOR-01.
* **cap04, plazos del plan de vuelo, y Anki** — fuera los «30 minutos» desde aeródromo
  controlado no H24 y las «12 millas de la costa», que el AIP España no recoge. Los 60 minutos
  valen también para cruzar fronteras; el AFIL tiene que llegar al menos 10 minutos antes de
  entrar en espacio controlado. Se añaden las zonas de presentación obligatoria (FPMZ). Hallazgo
  NOR-02.
* **cap04, cierre del plan, y Anki** — no hay «30 minutos» de cortesía: el aviso de llegada se da
  lo antes posible, y a los 30 minutos sin noticias ATS declara la fase de incertidumbre. Se
  añaden los cinco datos del aviso de llegada. Hallazgo NOR-03.
* **cap01 y cap02, ejercicios** — el ejercicio de planeo final pasa al final del capítulo 2,
  donde se explican fineza y viento, y corrige su conclusión: con 40 km/h de cara se llega 100 m
  **por debajo** de la altura de seguridad, no con «dos tercios del margen» gastados. El
  capítulo 1 gana un ejercicio de lastre de cabina para el piloto de 60 kg. Hallazgo PED-01.
* **cap01, sobrecarga, y Anki** — la carga estructural es el peso por el factor de carga: con
  más peso, el límite llega con menos g, sin hablar de «Gs». Se añade la masa máxima de las partes
  no sustentadoras y por qué el agua de las alas apenas carga la raíz; el centro de presiones se
  matiza con el punto neutro. Hallazgo TEC-04.
* **cap02 y cap05, viento y cono de alcance, y Anki** — el cono baja desde el planeador, y con
  viento su base es un círculo desplazado (u óvalo, si adaptas la velocidad). El ajuste de
  MacCready entre térmicas no depende del viento; la corrección por viento es para el máximo
  alcance, y con viento de cola se vuela **más despacio** que la velocidad de mejor planeo, sin
  bajar de la de mínimo descenso. Hallazgo TEC-05.
* **cap03 y cap04, matices normativos y deportivos, y Anki** — enlace correcto al código
  deportivo FAI (SC3, 2025); el reparto 25–45 % del triángulo FAI rige desde 750 km, no desde
  los 500 del OLC; el triángulo puede tener dos o tres puntos de viraje. La clase E no exige por
  sí sola plan de vuelo: lo piden la FPMZ, la RMZ (radio) o la TMZ (transpondedor); y el servicio
  de control al VFR se da en clases C y D, porque la B no se usa en España. Al sur de
  39° N la información de vuelo la da Sevilla Información. El TMG se declara con su designador
  del Doc 8643 (`SF25/L`). Hallazgo NOR-04.
* **Coherencias** — el margen de llegada es 300 m en todo el libro (cuerpo, resumen y Anki);
  «avioneta» vuelve a «avión ligero de aviación general»; las velocidades del mazo llevan
  subíndice, y el factor humano remite al libro 02: capítulo 2 para deshidratación y fatiga,
  capítulo 4 para la hipoxia. Hallazgo COH-01.
* **Figuras por código** — la envolvente de centrado separa los rótulos que se pisaban y deja de
  dibujar un techo de MTOW que el capítulo no cifra; el método de los tres puntos cuadra el tramo
  (20 km) con la descendencia de 0,5 m/s del texto y libera el eje X. Ninguna repite ya dentro el
  texto del pie. La polar anotada, que no es por código, lleva marca de revisión. Hallazgo PED-02.
* **Glosario, FPL** — el servicio de control al VFR se da en clases C y D, porque la B no se usa en
  España; la clase E por sí sola no exige plan de vuelo, radio ni autorización, pero una FPMZ pide
  plan de vuelo, una RMZ radio y una TMZ transpondedor. Común a los libros 04, 07 y 09. Hallazgo
  NOR-04.
* **Glosario, «Lastre de cola»** — olvidar vaciarlo retrasa peligrosamente el CG con cualquier
  piloto, no sólo con uno ligero; el término inglés va en cursiva. Toma la definición del libro
  08. Hallazgo PED-02 de la auditoría del libro 08 de diciembre de 2026.

### Añadido

* **cap01, contenidos del programa** — las tres clases de lastre y la masa mínima de piloto sin
  lastre, el registro de pesada de la Part-SAO, el asiento desde el que se vuela solo en un
  biplaza y la remisión al centrado lateral del libro 06. Hallazgo SYL-01.
* **cap02, contenidos del programa, y Anki** — cómo leer la fineza en la polar, la construcción
  gráfica de MacCready, y el efecto de insectos, lluvia y flaps. Hallazgo SYL-01.
* **cap03, lo que la norma pide antes de despegar, y Anki** — la preparación del vuelo de la
  Part-SAO (información meteorológica y del aeródromo, NOTAM, activación del espacio aéreo,
  combustible en motoveleros) y el equipo de supervivencia como forma de cumplir, no la única.
  Hallazgo SYL-01.
* **cap04, casillas y mensajes del plan de vuelo, y Anki** — casillas 7, 10, 13 y 16, y los
  mensajes de demora, cambio y cancelación (DLA, CHG, CNL). Hallazgo SYL-01.
* **cap05, replanificación, y Anki** — continuar sólo con opción de aterrizaje, espacio aéreo que
  se activa y autonomía en motoveleros. Hallazgo SYL-01.

### Cambiado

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
* **Texto alternativo de las figuras** — las diez llevan `fig-alt` para el EPUB y la web; en las
  que tienen marca de revisión describe lo que la imagen muestra hoy. Hallazgo ED-01.
* **Ortotipografía** — la fórmula del centro de gravedad pasa a ecuación, `1.000 m` con punto de
  millar en el pie del cono de alcance, «OACI» (*ICAO* en la primera mención) y «seguimiento» en
  la prosa, sin tocar los títulos del programa, y signo de grado en el mazo del capítulo 5.
  Hallazgo ED-01.
* **Redacción del libro** — repaso de la prosa capítulo a capítulo, sin cambiar contenido: frases
  más directas y «planeador» donde decía «avión». Capítulo 1: además, el CG se define como la
  media de los brazos ponderada por los pesos. Capítulo 2: el pie de la figura del viento explica
  de dónde sale la tangente. Capítulo 3: sin la fórmula «no es solo X, es Y» ni frases hechas.
  Capítulo 4: SERA.4001 sale de la prosa a una sola nota al pie, y el párrafo de la clase E se
  parte en frases más cortas. Capítulo 5: entrada más directa y sin «método profesional».
  Introducción: sin el «campo de un granjero» y con el recorrido de los cinco capítulos.
* **Glosario, entradas propias del libro** — brazo de palanca, *datum*, momento y teoría MacCready
  se reescriben en frases más llanas, con el convenio de signos del brazo, quién fija el *datum*
  y cómo los momentos dan el CG. Las entradas comunes con otros libros no cambian.

## [1.0-rc.6] — 21 de noviembre de 2026

**Qué releer:** nada. El contenido no cambia respecto a la `1.0-rc.5`: sólo el índice alfabético
del PDF, que es maqueta.

### Maqueta y producción

* **Índice alfabético del PDF** — cada entrada usa el rótulo del glosario, no su equivalente inglés ni la clave de búsqueda más larga. Las siglas aparecen por la sigla y por su desarrollo («CTR» y «Zona de control»). El cambio está en el filtro común `glosario-enlaces.lua` y afecta a los nueve libros (#46).

## [1.0-rc.5] — 18 de noviembre de 2026

**Qué releer:** **cap04, autonomía del motovelero de turismo**. Cambia la redacción, no la regla.

### Cambiado

* **cap04, autonomía del motovelero de turismo** — se reescribe la frase y «horas de sol» pasa a «horas de luz». La regla no cambia.

### Maqueta y producción

* **Reconocimientos** — Luís Ferreira, Encarnación Novillo-Fertrell, Carlos Bravo y Sergi Pujol aparecen ya con su ✓ de validación técnica en este libro.
* **Estado editorial** — los candidatos de versión dejan de salir como «En revisión» y pasan a «Candidato de versión» en la marca de agua, la portadilla y el aviso del EPUB. La nota dice que la revisión técnica por los instructores está completada.

## [1.0-rc.4] — 2 de octubre de 2026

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

### Maqueta y producción

* **Glosario, Curva polar** — las comillas rectas de "DNI" pasan a latinas («DNI»), igual que en el
  libro 05, que comparte la definición. No cambia el texto.
* **cap01, cap02, cap03 y cap05** — las comillas rectas ("…") pasan a latinas («…»), como en el
  resto de la colección. No cambia el texto.

## [1.0-rc.3] — 7 de agosto de 2026

**Qué releer:** **cap04, resumen.** «Avioneta» pasa a «avión ligero de aviación general» en la viñeta de los motoveleros; lo que se declara no cambia.

### Cambiado

* **cap04, resumen, motoveleros (TMG)** — «las mismas reglas que una avioneta» pasa a «las mismas reglas que un avión ligero de aviación general», por coherencia con el libro 05 y porque *avioneta* no es término formal.

### Maqueta y producción

* **Apéndice del syllabus, «Ponte a prueba»** — el enlace pasa de `/tests/` a `/examenes/`; el PDF añade un QR hacia la misma página. No cambia lo que se estudia.

## [1.0-rc.2] — 4 de agosto de 2026

> Responde a la carencia que la `1.0-rc.1` dejaba anotada: era, con el libro 9, el más flojo de la
> colección en apoyo visual. El 9 ya se amplió; aquí se cierra la parte de las figuras **sin tocar el
> texto**, que un instructor ya validó como contenido suficiente.

**Qué releer:** **nada del texto.** Ni una línea del contenido validado cambia. Lo que entra son tres figuras nuevas y, en el cap03, las referencias normativas de cada tipo de tarea. Si revisas algo, revisa que las cifras de las tres figuras coinciden con las del texto: salen de ahí, y no hay ningún guardián que detecte una divergencia.

### Añadido

* **Tres figuras nuevas, de 7 a 10.** Éste y el libro 9 eran los dos más flojos de la colección en apoyo visual, y el 9 ya se amplió. Las tres se dibujan por código desde `tools/figuras/07_planificacion.py`, y **todas sus cifras salen del propio capítulo**: no hay ni un dato ajeno ni una estimación.
  * **cap01 — envolvente de centrado.** Los cuatro casos que el capítulo ya calcula, puestos sobre el rango permitido. Enseña lo que las cifras sueltas no enseñan: hacia dónde se mueve el CG en cada situación y cuánto margen queda.
  * **cap02 — IAS frente a TAS con la altitud.** La regla del 2 % por cada 300 m, con la meseta española (+7 %) y el techo de onda (+27 %) marcados. La relación es lineal y se lee mejor dibujada.
  * **cap05 — el método de los tres puntos.** Las dos trazas del planeo final, la que aguanta en +300 m y la que cae a +150 m y sigue bajando. El método es una comparación de tendencias y se explicaba sin ninguna.
* **cap03 — dónde está definido cada tipo de tarea, con sus enlaces.** El apartado de tareas remite ahora al *Sporting Code Section 3* de la FAI, apartado 1.4.2, donde se definen el ida y vuelta y el triángulo; a la Parte 6 de su Anexo A, para el recorrido fijo y la tarea de área asignada; y a las reglas del Online Contest, que fijan el criterio del **28 %** del lado más corto que convierte un triángulo en triángulo FAI. Se eligió referenciar las fuentes en vez de dibujar un esquema para no ilustrar de memoria algo que tiene definición normativa.

## [1.0-rc.1] — 4 de agosto de 2026

> **El libro pasa a candidato de versión.** Un instructor ha revisado el contenido y ha dado su visto
> bueno. A partir de aquí la revisión técnica está hecha y lo que quede serán retoques hasta la
> `1.0.0`: correcciones puntuales, maqueta e ilustraciones. Lo que **no** entra ya en un `rc` es
> materia nueva sin revisar.
>
> El salto se hace desde la `0.9.2`. La numeración `0.9.3` no llegó a publicarse: su contenido —la
> corrección del ejercicio de centrado y el rehecho de las soluciones que se describen abajo— sale en
> esta misma versión.
>
> ⚠️ Queda una carencia conocida que el `rc` no tapa: con **7.978 palabras y 7 figuras**, éste y el
> libro 9 eran los dos más flojos de la colección en ambas métricas. El 9 ya se ha ampliado; aquí
> sigue pendiente, y es candidato natural a más ejercicios resueltos y a alguna figura de la polar.

**Qué releer:** **cap01, «Ejemplo práctico de hoja de centrado» y «Ejercicios resueltos».** Las soluciones se rehacen: antes iban a renglón corrido, con toda la aritmética metida en un párrafo; ahora van por pasos, con las fórmulas compuestas como matemáticas. El contenido del razonamiento no cambia. Lo que sí cambia es una cifra del ejercicio 1: con los 6 litros de lastre de cola que pedía, el CG salía en **+0,381 m**, **fuera** del rango que el propio enunciado declara (+0,25 a +0,38), y el texto lo daba por bueno llamándolo «justo en el límite posterior». Ahora son 5 litros y el resultado, +0,373 m, queda dentro. Lo demás es maqueta.

### Corregido

* **cap01, ejercicio 1 de centrado** — el lastre de cola del enunciado baja de 6 a 5 litros. Con 6 kg a +3,90 m el CG resultaba +0,3807 m, un resultado **fuera de rango presentado como correcto** en el capítulo que abre advirtiendo de que el CG atrasado es la condición más peligrosa. La solución añade además la comprobación explícita de qué pasaría con un litro más, que es la lección que el ejercicio quería dar.
* **cap01, tabla «Ejemplo de hoja de centrado de un monoplaza»** — le faltaba el identificador `{#tbl-…}`, y sin él **el pie de tabla no llegaba al PDF**: la tabla se publicaba muda y no aparecía en el índice de tablas. Añadido el id y la remisión `@tbl-…` desde la prosa.

### Maqueta y producción

* **Reconocimientos** — Pedro aparece ya con su ✓ de validación técnica en este libro. El dato vive en `recursos/estado-revisores.json` y `tools/actualizar-reconocimientos.py` lo propaga; el JSON se había actualizado sin regenerar los `reconocimientos.qmd`, así que el visto bueno estaba registrado pero no impreso.
* **cap01 — las tres soluciones se componen por pasos.** El ejemplo de la hoja de centrado y los dos ejercicios resueltos daban toda la aritmética en un párrafo seguido: había que reconstruir mentalmente dónde acababa un cálculo y empezaba el siguiente. Ahora cada paso lleva su rótulo y su fórmula centrada, compuesta como matemáticas y no como texto corrido. Es el primer capítulo de este libro con notación matemática.
* **cap01 — los dos ejercicios resueltos pasan al bloque `::: {.ejercicio}`**, estrenado en el libro 09. Se leen como una unidad en el PDF y el EPUB, y en el Markdown para RAG cada uno se recupera como apartado propio en vez de diluirse en el capítulo.
* **cap01, ejercicio 2** — se añade la remisión al **Libro 9 — Navegación**, capítulo 5: el planeo final con viento de aquí y el cono de alcance de allí son la misma fórmula despejada de dos maneras, y hasta ahora se enseñaban por separado sin decirlo.

## [0.9.2] — 2 de agosto de 2026

**Qué releer:** **Glosario, entrada «FPL».** Queda anclada en SERA.4001 b) y recoge el supuesto de las áreas designadas por la autoridad competente, que faltaba. «Polar de velocidades» pasa a llamarse «Curva polar», como en el libro 05.

### Cambiado

* **Glosario, entrada «FPL»** — se adopta la del libro 04, que detalla en qué espacios aéreos hace falta el plan de vuelo y qué datos incluye. Conserva la obligación en vuelos que cruzan frontera, que era lo propio de esta versión.
* **Glosario, entrada «FPL»** — se ancla en **SERA.4001 b)** y se añade el caso de las áreas o rutas designadas por la autoridad competente. El resto queda igual, verificado contra el Reglamento.
* **Glosario, entrada «Polar de velocidades»** — pasa a `Curva polar (polar de velocidades)`, con la definición del libro 05, que explica de dónde salen la velocidad de mínimo descenso y la de mejor planeo. Cambia de sitio en el orden alfabético.
* **Glosario, rótulos de `Carga alar`, `Lastre de cola`, `Lastre de agua` y `Coeficiente de planeo`** — misma forma que en los libros 05 y 08, con la glosa inglesa en minúscula. Ninguna definición cambia; el coeficiente de planeo gana *fineza* en el rótulo.
* **Glosario, rótulo de `CG`** — añade el desarrollo inglés, que es de donde viene la sigla. Igual en los libros 05 y 08.
## [0.9.1] — 1 de agosto de 2026

**Qué releer:** **cap02, desplazamiento de la polar con el peso.** Se actualiza el gráfico explicativo del efecto del peso sobre la polar de velocidades (`07-cap02-polar-peso.png`).

### Cambiado

* **cap02** — regeneración y optimización visual del gráfico de desplazamiento de la curva polar según la carga y peso del planeador.

## [0.9.0] — 31 de julio de 2026

**Qué releer:** **cap01, datum y límites de peso y centrado; cap02, curva polar y sus tres figuras; cap03, triángulo FAI/AAT y ventana de convección; cap04, formulario FPL; cap05, monitoreo del planeo final.** Seis ilustraciones traducidas a español y unidades métricas, tres retiradas y una nueva.

### Cambiado

* **cap01, datum y momento** — la tabla de ejemplo estaba en inglés; ahora en español, mismos valores.
* **cap01, límites de peso y centrado** — la envolvente estaba en libras y en inglés; se sustituye por una en español y kilogramos.
* **cap02, curva polar** — se rehace con **tres** puntos numerados (1 pérdida, 2 mínimo descenso, 3 máximo planeo) en vez de dos con bocadillos en inglés, y en km/h y m/s en vez de nudos. Sigue el mismo criterio que la curva polar de 05-principios-vuelo. El pie pasa de «dos velocidades clave» a «tres velocidades clave».
* **cap02, desplazamiento de la polar con el peso** — tabla traducida a español, mismos valores (libras y nudos).
* **cap02, efecto del viento sobre la polar** — gráfico traducido a español y a km/h y m/s; se retira además un número residual superpuesto en la esquina que no pertenecía a la figura.
* **cap04, formulario de plan de vuelo** — sustituye el mockup «FIGURA PENDIENTE» por el formulario ICAO real, bilingüe (EN/ES) en cada casilla, cumplimentado con el mismo ejemplo que desarrolla el texto: casilla 8 (V, G), 9 (GLID), 15 (K0120, DCT VTC-1 DCT VTC-2 DCT), 16 (ZZZZ), 18 (DEST/AREA DE LA TAREA) y 19 (E/0430, P/1).

### Retirado

* **cap03, ventana de convección** — se retira la ilustración y su referencia; el texto que explica el concepto no cambia.
* **cap03, triángulo FAI frente a tarea AAT** — se retira la ilustración y su referencia; el texto de la sección (marcada «Más allá del examen») no cambia.
* **cap05, monitoreo del planeo final en 3 puntos** — se retira la ilustración y su referencia; el método de los tres puntos que explica el texto no cambia.

### Maqueta y producción

* **cap05, cono de alcance** — refinamiento artístico de la ilustración existente; mismo contenido.

## [0.8.9] — 28 de julio de 2026

**Qué releer:** **cap04, casillas 15 y 19 del plan de vuelo** (el apartado «Casillas clave» y la viñeta correspondiente del resumen). Se separa lo que exige el formulario de lo que hace el piloto de planeador. Lo que hay que escribir en cada casilla no cambia.

### Corregido

* **cap04, casilla 15** — el formulario **no pide la media de crucero**: el Apéndice 2 del Doc. 4444 de OACI dice «INSERT the **True airspeed** [...] expressed as K followed by 4 figures (e.g. K0830), or [...] N followed by 4 figures». La casilla pide TAS; lo que ocurre es que en un planeador la única cifra disponible de antemano es la media estimada de la tarea. Ahora el texto dice las dos cosas.
* **cap04, casilla 19** — `E/` es **autonomía de combustible**: «INSERT a 4-figure group giving the **fuel endurance** in hours and minutes». Anotar las horas de luz que quedan hasta la puesta de sol es un convenio del vuelo sin motor —el planeador puro no tiene combustible que declarar—, no una exigencia del formulario, y el libro lo daba por tal.

## [0.8.8] — 28 de julio de 2026

**Qué releer:** **Bibliografía.** Se incorporan dos fuentes que el libro ya venía aplicando sin citarlas. Ningún capítulo cambia.

### Añadido

* **Bibliografía** — **Doc. 4444 (PANS-ATM) de OACI**, cuyo **Apéndice 2** es el que fija el modelo de plan de vuelo y las instrucciones de cada casilla que explica `cap04` (K/N en la casilla 15, ZZZZ y DEST/ entre las casillas 16 y 18, E/ en la 19).
* **Bibliografía** — **Sporting Code Section 3 de la FAI** (Classes D & DM, edición 2025), que es donde están definidos el triángulo FAI y la tarea de área asignada (AAT) que describe `cap03`.

## [0.8.7] — 27 de julio de 2026

**Qué releer:** **cap01, cálculo de masa y centrado; cap02, efecto del peso sobre la polar; cap04, obligatoriedad del plan de vuelo.** Se retiran atribuciones concluyentes sobre qué contenido aparece en el examen. El contenido técnico no cambia.

### Cambiado

* **cap01** — los cálculos y ejercicios se presentan por su valor formativo, sin atribuirles frecuencia ni formato de examen.
* **cap02** — se conservan los tres efectos del peso sobre la polar sin afirmar que caen en el examen.
* **cap04** — se elimina la afirmación de que el vuelo VFR nocturno es pregunta de examen.

### Maqueta y producción

* **Maquetación Typst** — corrección del solapamiento en páginas de parte, ajuste de la marca de agua «En revisión» y ordenación del índice alfabético sin tildes.

## [0.8.6] — 22 de julio de 2026

**Qué releer:** **Glosario.** Se normalizan las referencias a capítulos en las definiciones. El temario no cambia.

### Cambiado

* **Glosario** — se eliminan las referencias redundantes a capítulos en las definiciones de términos y acrónimos.

## [0.8.5] — 19 de julio de 2026

**Qué releer:** **Preliminares, página de licencia.** Cambia el aviso de estado editorial. El temario no cambia.

### Maqueta y producción

* **Marca de agua** — «CREANDO ILUSTRACIONES» se compone ahora en dos líneas para evitar que la palabra se rompa.
* **Licencia** — el aviso de «Creando ilustraciones» añade «NO HA SIDO REVISADO» para dejar claro que el texto aún no ha pasado revisión técnica.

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

**Qué releer:** **Preliminares, página de licencia.** Normalizadas las remisiones a otros libros en `cap01`. El temario no cambia.

### Cambiado

* **cap01** — referencias a otros libros: se completa el título donde antes solo aparecía el número.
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

* **Títulos de `cap02` y `cap04`** — «Polar de velocidades (*speed polar*) de planeadores o
  velocidad de crucero» y «Plan de vuelo ICAO (*ATS flight plan*)», como en el syllabus.
* **cap03, «Triángulo FAI y AAT: dos formas de competir»** — la sección queda marcada entera como
  «Más allá del examen», sobre fondo gris. Antes la marca era sólo una entradilla al principio y no
  se veía dónde acababa el material avanzado. El resumen del capítulo queda fuera del gris, como
  manda la convención: este material no se recoge en el post-it.
* **Epígrafe** — el libro abre ahora con una cita propia, de Alan Lakein,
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
  (`07-planificacion-rendimiento-0.8.1-260716.pdf`), para identificarlos sin abrirlos.
* **Cada libro se publica también como un solo Markdown** (`make rag`, a
  `build/rag/07-planificacion-rendimiento-0.8.1-260716.md`), para cargarlo como fuente en un
  asistente de estudio con recuperación (NotebookLM y similares). No es el libro en crudo: un RAG no
  ve la maqueta, sino trozos sueltos de texto, y cada trozo tiene que explicarse solo. Los recuadros
  conservan su etiqueta como texto, el resumen de cada capítulo pasa a ser un apartado propio, las
  referencias a figuras se resuelven a «figura 5.1» y las ilustraciones se sustituyen por su pie. El
  temario entra íntegro —capítulos, apéndices, glosario y bibliografía—; quedan fuera los
  preliminares, el colofón y la guía de lectura, que explica la maqueta y es idéntica en los nueve.
* Los EPUB se publicaban como **XHTML mal formado**: unos comentarios del CSS abrían etiquetas que
  nunca cerraban y un lector estricto podía rechazarlos. Corregido, y el CI lo comprueba ahora.
* Cada libro abre con su propia cita, así que el guardián que exigía epígrafes idénticos se ha
  invertido: ahora exige que los 9 sean distintos.

### Estado en esta versión

* 5 capítulos y 3 apéndices, entre ellos el glosario y la bibliografía.
* Estado editorial: **Creando ilustraciones**, deducido de la versión 0.8.2.
* El texto está completo; faltan ilustraciones. La marca de agua lo advierte en cada página.

## [0.8.1] — 16 de julio de 2026

Versión base del registro. Lo anterior a esta fecha no está detallado entrada por entrada: el libro
se escribió antes de que existiera este fichero.

**Qué releer:** **Nada todavía.** El libro aún no ha entrado en revisión técnica (estado: Creando ilustraciones). Este registro empieza a contar desde aquí.

### Estado en esta versión

* 5 capítulos y 3 apéndices, entre ellos el glosario y la bibliografía.
* Estado editorial: **Creando ilustraciones**, deducido de la versión 0.8.1.
* El texto está completo; faltan ilustraciones. La marca de agua lo advierte en cada página.
