# Registro de cambios — 05. Principios de Vuelo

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

### Corregido

* **Reconocimientos (preliminares)** — la titulación de Pedro Berlinches decía «FES(A)», una
  errata: es «FE(S)», examinador de vuelo de planeador. Común a los nueve libros. Hallazgo ED-02h
  de la auditoría del libro 02.
* **Glosario, presentación** — decía que las entradas van «organizadas según el programa de
  formación»; van en orden alfabético. Hallazgo PED-11 de la auditoría del libro 03.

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

## [1.0-rc.11] — 21 de noviembre de 2026

**Qué releer:** nada. El contenido no cambia respecto a la `1.0-rc.10`: sólo el índice alfabético
del PDF, que es maqueta.

### Maqueta y producción

* **Índice alfabético del PDF** — cada entrada usa el rótulo del glosario, no su equivalente inglés ni la clave de búsqueda más larga. Las siglas aparecen por la sigla y por su desarrollo («CTR» y «Zona de control»). El cambio está en el filtro común `glosario-enlaces.lua` y afecta a los nueve libros (#46).

## [1.0-rc.10] — 18 de noviembre de 2026

**Qué releer:** nada. El contenido no cambia respecto a la `1.0-rc.9`: sólo los reconocimientos y el estado editorial.

### Maqueta y producción

* **Reconocimientos** — Luís Ferreira, Encarnación Novillo-Fertrell, Carlos Bravo y Sergi Pujol aparecen ya con su ✓ de validación técnica en este libro.
* **Estado editorial** — los candidatos de versión dejan de salir como «En revisión» y pasan a «Candidato de versión» en la marca de agua, la portadilla y el aviso del EPUB. La nota dice que la revisión técnica por los instructores está completada.

## [1.0-rc.9] — 2 de octubre de 2026

**Qué releer:** **cap03, modo fugoide**, y en el **Glosario** las entradas *Fugoide* y *Picado en
espiral*, la **licencia** de los preliminares y la **Bibliografía**, que corrige la entrada de SERA y añade la lista de normas citadas. El resto
son erratas y comillas.

### Corregido

* **Bibliografía, SERA y Real Decreto 1180/2018** — la entrada de SERA decía que «en España se aplica
  mediante el Real Decreto 552/2014». SERA es un reglamento de la UE y se aplica directamente, sin
  transposición; y el RD 552/2014 está derogado desde el 11 de noviembre de 2018 por el Real Decreto
  1180/2018, que es quien lo desarrolla hoy. Se corrige la entrada y se añade una para el RD
  1180/2018. Hallazgo NOR-02 de la auditoría del libro 01.
* **cap03 y Glosario, modo fugoide** — el periodo no coincidía: 30-60 segundos en el capítulo y
  30-50 en el glosario, y ninguna de las dos cifras vale para un planeador (son propias de aviones
  más rápidos). El periodo es proporcional a la velocidad (aproximación de Lanchester, T ≈ 0,45·V
  con V en m/s): a las velocidades habituales de un planeador, de unos 10 a 15 segundos. Ambos
  textos dicen ahora eso.
* **Glosario, Picado en espiral** — la recuperación empezaba por «abrir aerofrenos», al revés que
  el cap07. Ahora sigue su orden: nivelar las alas, recuperar suavemente del picado y, solo si la
  velocidad se acerca a la V~NE~, extender los aerofrenos con suavidad.
* **cap02, pie de la curva polar** — la numeración de los tres puntos era irregular («1 …, 2 …,
  3. …»).
* **cap03, pie del efecto veleta** — «alinéa» pasa a «alinea».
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

* **Capítulos y Glosario** — las comillas rectas ("…") pasan a comillas latinas («…»), como en el
  resto de la colección. No cambia el texto. La de *Curva polar* en el glosario cambia a la vez en el
  libro 07, que comparte la definición.

## [1.0-rc.8] — 7 de agosto de 2026

**Qué releer:** **cap01, comparativa con la aviación general.** «Avión de turismo» pasa a «avión ligero de aviación general»; las cifras no cambian.

### Cambiado

* **cap01, comparativa con la aviación general** — «un avión de turismo, entre 7 y 8» pasa a «un avión ligero de aviación general, como un Cessna 172 o una Piper PA-28, entre 7 y 8»: *avión de turismo* no es categoría formal y el ejemplo aterriza la cifra.

### Maqueta y producción

* **Apéndice del syllabus, «Ponte a prueba»** — el enlace pasa de `/tests/` a `/examenes/`; el PDF añade un QR hacia la misma página. No cambia lo que se estudia.

## [1.0-rc.7] — 2 de agosto de 2026

**Qué releer:** **Glosario, entradas «Efecto suelo», «IAS», «Curva polar» y «Coeficiente de planeo»; cap04, figura del hilo de lana.** El efecto suelo daba una distancia inventada. La figura del hilo de lana pasa a tres paneles en fila y su pie ya no dice «de arriba abajo».

### Cambiado

* **Glosario, entrada «IAS»** — añade el encadenado IAS → TAS → GS que sólo estaba en el libro 09, para que los tres libros que definen el término digan lo mismo. Lo que ya decía no cambia.
* **Glosario, entrada «Curva polar»** — pasa a `Curva polar (polar de velocidades)`. El libro 07 llamaba «Polar de velocidades» a lo mismo y el manual completo publicaba las dos entradas; con el sinónimo en el rótulo, los dos libros comparten término.
* **Glosario, entrada «Coeficiente de planeo»** — el rótulo pasa de `(L/D, *finesse*)` a `(fineza, L/D)`: *fineza* es la palabra castellana y es lo que el cuerpo del libro usa. La fineza es sinónimo del coeficiente de planeo, no de la curva polar.
* **Glosario, introducción** — se retira la frase «Cada definición incluye una referencia al capítulo donde el concepto se trata en profundidad». Esas referencias se quitaron en la 0.8.6 y la promesa se había quedado huérfana. Era el único glosario de los nueve que la llevaba.
* **Glosario, rótulo de `CG`** — añade el desarrollo inglés, que es de donde viene la sigla. Igual en los libros 07 y 08.

### Corregido

* **Glosario, entrada «Efecto suelo»** — hablaba de «centenares de metros de rodada». Ni la cifra sale del capítulo ni el efecto suelo alarga la rodada: alarga la flotación previa a la toma. Se describe ahora lo que el capítulo dice, sin inventar distancia.

### Maqueta y producción

* **cap04, hilo de lana** — la figura pasa de tres paneles apilados a tres paneles en fila, y baja de 2,7 MB a 1,3 MB. El pie decía «de arriba abajo» y ahora dice «de izquierda a derecha»; el orden de los estados —resbale, coordinado, derrape— no cambia, y cada panel sigue rotulado dentro de la propia ilustración.
* **Glosario** — se restituye el orden alfabético: `Centro de Presiones` iba detrás de `CG`, `Deriva` detrás de `Diedro`, y el bloque de velocidades estaba desordenado por completo. El criterio es el texto visible del rótulo hasta el paréntesis, así que `V~NE~` y `V~RA~` quedan detrás de `Viento relativo`. Ninguna definición cambia.
## [1.0-rc.6] — 31 de julio de 2026

### Maqueta y producción

* **cap03, efecto veleta** — ilustración regenerada en mayor resolución y pie de figura retocado.
* **cap04, guiñada adversa** — ilustración regenerada en mayor resolución.

## [1.0-rc.5] — 31 de julio de 2026

**Qué releer:** **cap02, la curva polar; cap04, el hilo de lana; cap05, el diagrama V-n.** Tres figuras nuevas. Las de cap02 y cap05 cambian lo que el lector ve: la polar deja de dar velocidades con cifra y el diagrama V-n pasa a ser el de la FAA que su pie ya citaba, en inglés y en mph.

### Cambiado

* **cap04, hilo de lana** — figura nueva, tomada desde la cabina: tres paneles con el mismo panorama y el hilo en resbale, coordinado y derrape, en un giro a la izquierda. La anterior era un esquema. La lectura coincide con la regla del cuerpo —hilo hacia el interior del giro, derrape; hacia el exterior, resbale—, y el pie dice ahora en qué orden van los paneles, que no es el que decía.
* **cap05, diagrama V-n** — se sustituye el esquema genérico en español por la envolvente del **Schweizer SGS 1-35** del *FAA Glider Flying Handbook*, que es la que el pie viene citando como fuente desde siempre: hasta ahora el pie describía «las líneas curvas amarillas» de una figura que no estaba. Añade las líneas de ráfaga de 24 FPS y los cuatro puntos de condición. **Está en inglés y en mph**, y es de un planeador estadounidense concreto; el cuerpo sigue citando los límites de CS-22 en g, que sí concuerdan (5,3 y 2,65).
* **cap02, curva polar** — figura nueva. Marca **tres** puntos numerados (1 pérdida, 2 mínimo descenso, 3 máximo planeo) donde la anterior sólo señalaba dos con bocadillos, e incorpora la tangente desde el origen y el ángulo de planeo, que es de donde sale el punto 3. A cambio desaparecen las cifras concretas de la versión anterior (74 y 93 km/h), que eran de un planeador sin identificar. El pie recoge ahora los tres puntos y la figura lleva `fig-alt` para lectores de pantalla.

## [1.0-rc.4] — 29 de julio de 2026

### Maqueta y producción

* **cap05, cap07, glosario y preliminares** — las velocidades V se escriben ya todas con subíndice (`V~NE~`, `V~A~`, `V~RA~`), que es como las componen CS-22 y 14 CFR §1.2. El libro mezclaba las dos formas: 27 estaban planas, incluidas las tres entradas del glosario y un encabezado de cap05. No cambia ningún dato ni ninguna cifra.

## [1.0-rc.3] — 28 de julio de 2026

**Qué releer:** **cap03, estabilidad direccional**, y la entrada **VNE del glosario**. Dos correcciones: un término mal elegido y una atribución normativa equivocada. El contenido técnico que el alumno aprende no cambia en ninguna de las dos.

### Corregido

* **cap03** — la deriva evita el **deslizamiento lateral** (*sideslip*), no el «vuelo cruzado». El vuelo cruzado es una acción del piloto (mandos cruzados), no algo que una superficie fija pueda impedir; lo que la deriva contrarresta es que el aire llegue de costado, y lo hace tanto en resbale como en derrape. La redacción anterior chocaba además con la terminología de cap04, donde *derrape* es el skid por exceso de pedal interior.
* **cap05, resumen** — la referencia CS 22.1505 colgaba de «la línea roja del anemómetro», y ese apartado no regula marcados: fija la velocidad (V~NE~ ≤ 0,90 V~DF~). Quien manda marcar la línea roja es CS 22.1545(a), ya citado en la viñeta anterior del propio resumen. Ahora la referencia acompaña al límite de velocidad, que es lo que regula.
* **Glosario, entrada VNE** — el límite de **un tercio del recorrido de mando** cerca de la VNE no está en CS 22.1505, como se afirmaba. CS 22.1505 fija la velocidad (VNE ≤ 0,90 VDF) y CS 22.1545(a) su línea roja; el límite de un tercio es una advertencia que **CS 22.1585(o)(2)** obliga a incluir en el Manual de Vuelo, en el apartado de vuelo a alta velocidad. Verificado contra CS-22 Amdt 3 (ED Decision 2021/013/R).

## [1.0-rc.2] — 27 de julio de 2026

**Qué releer:** **cap02, efecto del lastre de agua.** Se retira una atribución concluyente sobre qué contenido aparece en el examen. El contenido técnico no cambia.

### Cambiado

* **cap02** — el efecto del lastre sobre el L/D máximo se mantiene como concepto clave, sin afirmar que suele caer en el examen.

### Maqueta y producción

* **Maquetación Typst** — corrección del solapamiento en páginas de parte, ajuste de la marca de agua «En revisión» y ordenación del índice alfabético sin tildes.

## [1.0-rc.1] — 22 de julio de 2026

**Qué releer:** **Todo el libro.** Validado por Pedro (FI(S) · FE(S)).

### Cambiado

* **Validación técnica** — Pedro ha revisado y validado todo el contenido del libro.

## [0.8.6] — 22 de julio de 2026

**Qué releer:** **Glosario.** Se normalizan las referencias a capítulos en las definiciones. El temario no cambia.

### Cambiado

* **Glosario** — se eliminan las referencias redundantes a capítulos en las definiciones de términos y acrónimos.

### Maqueta y producción

* **Créditos** — se añade un espaciado vertical (`v(1.5em)`) al bloque de créditos en la maquetación Typst para evitar que queden demasiado juntos con el contenido adyacente.
* **Colofón** — se homogeneiza el texto del colofón en todos los libros para que sea idéntico al de Derecho Aéreo, incluyendo la referencia dinámica al repositorio y el uso de Quarto y la extensión `orange-book-es`.
* **Índice alfabético** — generación automática de un índice de términos al final del libro para la versión PDF (Typst), utilizando el paquete `in-dexter` y referenciando los términos del glosario a 3 columnas.
* **Enlaces al glosario** — enlace automático en el PDF (Typst) de la primera aparición de cada término y acrónimo del glosario en el cuerpo de cada capítulo.

## [0.8.5] — 19 de julio de 2026

**Qué releer:** **cap02, velocidades de la polar; cap05, velocidad de maniobra; cap06, pie de la figura de recuperación de barrena.** Se corrige notación técnica y se añade una advertencia de seguridad. **Preliminares, página de licencia.** Cambia el aviso de estado editorial. El temario no cambia.

### Cambiado

* **cap02** — las velocidades V~z\ min~ y V~max\ planeo~ se escriben con subíndice real, no con virgulillas literales.
* **cap05** — se restituye V~A~ en la definición inicial de velocidad de maniobra.
* **cap06** — se añade «pero ¡Consulta el manual de TU planeador!» al pie de la figura de recuperación de barrena como advertencia de seguridad.

### Maqueta y producción

* **Marca de agua** — «CREANDO ILUSTRACIONES» se compone ahora en dos líneas para evitar que la palabra se rompa.
* **Licencia** — el aviso de «Creando ilustraciones» añade «NO HA SIDO REVISADO» para dejar claro que el texto aún no ha pasado revisión técnica.

## [0.8.4] — 18 de julio de 2026

**Qué releer:** **Preliminares, página de licencia.** El temario no cambia.

### Cambiado

* **Licencia** — la mención institucional pasa de «avalado por AESA» a «temarios validados por
  AESA», siguiendo la formulación indicada por AESA.

## [0.8.3] — 18 de julio de 2026

**Qué releer:** **Preliminares, página de licencia.** Normalizadas las remisiones a otros libros en `cap02`. El temario no cambia.

### Cambiado

* **cap02** — referencias a otros libros: se completa el título donde antes solo aparecía el número.
* **Licencia** — el libro pasa a **CC BY-SA 4.0**: mantiene atribución y añade la
  obligación de compartir las adaptaciones bajo la misma licencia o una compatible.

## [0.8.2] — 17 de julio de 2026

**Qué releer:** **Los títulos de capítulo tocados y el epígrafe.** El cuerpo del temario no cambia ni
una línea; los dos se comprueban de un vistazo.

Los títulos de capítulo se comían el paréntesis en inglés que trae el syllabus. El syllabus es la
raíz del proyecto y el título copia su entrada; sólo se le aplica la norma española de mayúsculas y
los términos ingleses van en cursiva. El CI lo comprueba ahora en los 76 capítulos de la colección.

### Cambiado

* **Títulos de `cap06` y `cap07`** — «Pérdida de sustentación (*stalling*) y autorrotación
  (*spinning*)» y «Picado en espiral (*spiral dive*)», como en el syllabus.
* **Epígrafe** — el libro abre ahora con una cita propia, de George Cayley, el padre de la aerodinámica,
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
* El pie de la figura de la respuesta dinámica (`cap03`) arrastraba un paréntesis suelto al final.
  Era lo que quedó de la atribución «(Fuente: FAA Glider Flying Handbook)» del AsciiDoc, que el
  importador cortó. Se retira: la colección no atribuye en los pies —los otros pies de este mismo
  capítulo tampoco—, sino en «Fuentes y agradecimientos» de la página de créditos.
* El índice, la lista de ilustraciones y la de tablas bajan de cuerpo. Estaban a 15/13/11/11 pt
  con el texto del libro a 10: hasta la subsección más profunda era mayor que lo que se lee.
* La banda azul de la portadilla crece si el título no cabe en una línea. Tenía altura fija y
  el título del libro 8 la desbordaba, dejando la nota de estado y la versión pisándose fuera
  del recuadro.
* Se normalizan los títulos de capítulos, secciones, portadillas y apéndices a la capitalización
  propia del español.
* Los entregables llevan ahora la versión y la fecha en el nombre
  (`05-principios-vuelo-0.8.1-260716.pdf`), para identificarlos sin abrirlos.
* **Cada libro se publica también como un solo Markdown** (`make rag`, a
  `build/rag/05-principios-vuelo-0.8.1-260716.md`), para cargarlo como fuente en un asistente de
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
