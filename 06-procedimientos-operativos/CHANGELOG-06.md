# Registro de cambios — 06. Procedimientos Operativos

**Si estudiaste con la publicación anterior**

De la edición `1.0-rc.6` de [VuelaLibre](https://vuelalibre.net/libros/procedimientos-operativos/)
(21 de noviembre de 2026) a la `1.0.0-rc.2`.

* **Antes de volar (cap. 1).** El resumen anterior decía que un solo «sí» en la lista
  IMSAFE bastaba para quedarse en tierra, pero en preguntas como descanso o alimentación
  el «sí» es buena señal. Quédate en tierra si algún punto es desfavorable.
* **Remolque (caps. 2 y 7).** El pósit del capítulo 2 decía «a un lado». Si no puedes
  soltar el cable, la señal que describe el libro consiste en situarte **por debajo
  y a la izquierda** del remolcador y alabear.
* **Centrado de térmicas (cap. 3).** El pósit anterior invertía los ajustes del método 3
  de Reichmann. **Abre el viraje cuando mejora el ascenso y ciérralo cuando empeora**.
  Si la tasa de ascenso se mantiene, conserva la inclinación.
* **Aproximación (cap. 4).** La regla del libro suma la mitad del viento de cara y la
  mitad del factor de racha (racha menos viento medio), para no contar dos veces el viento
  medio. Con 20 km/h y rachas de 30, añade **15 km/h** a la velocidad base. Si el manual de
  vuelo o tu club fijan otra regla, prevalece la suya.
* **Engelamiento (cap. 6).** El pósit anterior aconsejaba descender de inmediato.
  La prioridad es salir de la zona de engelamiento. Con lluvia engelante (FZRA),
  el aire más cálido puede estar por encima.
* ***Flutter* (cap. 7).** El pósit anterior indicaba abrir los aerofrenos. Lo urgente
  es reducir la velocidad. Para usar los aerofrenos, sigue el manual de vuelo.
* **Paracaídas (cap. 8).** El antiguo pósit daba **150 m** como mínimo y pedía
  **contar hasta tres**. Ninguna de las dos reglas sirve para todos los casos.
  Repasa con tu instructor cómo salir de tu planeador y cuándo abrir tu paracaídas.
  Al salir en vuelo, suelta los cinturones del planeador y conserva puesto el arnés del paracaídas.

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

**Qué releer:** seis figuras: el rodeo de la estela (cap02), el centrado de la térmica y la onda
(cap03), los aerofrenos (cap04), las 7 S (cap05) y el viento cruzado (cap06). El texto de los
capítulos no cambia.

#### Figuras

* **cap02, rodeo de la estela** — la posición baja (B) queda por debajo de la estela; la figura
  dibujaba al planeador dentro de ella. El recorrido lleva flechas con el sentido que da el texto.
* **cap03, centrado de la térmica** — el círculo nuevo queda centrado en el núcleo. El rótulo dice que
  el **ascenso** es máximo cuando el ala alta apunta hacia el lago; decía «la sustentación».
* **cap03, onda de montaña** — la sigla de los cirrocúmulos lenticulares es **CCSL**, como en el libro
  03; ponía CCLS. Se quita un relieve verde que parecía terreno bajo los rotores.
* **cap04, aerofrenos** — las tres trayectorias acaban en el mismo punto de toma. Se avisa de que los
  ángulos están exagerados.
* **cap05, las 7 S** — el icono de alrededores enseña la regla 1:10: desde la copa de un árbol de
  10 m se consumen 100 m de campo.
* **cap06, viento cruzado** — con 110 km/h de velocidad aerodinámica y 19 km/h de viento, la velocidad
  sobre el suelo es de **93 km/h** con el viento a 30° (ponía 94). A 90°, la corrección es de unos
  **10°** y la velocidad, de **108 km/h** (ponía 9,5° y 109).

#### Maqueta y producción

* **Todos los capítulos** — 16 figuras estrenan estilo, con fondo blanco y dibujo plano. Son
  vectoriales, así que se ven nítidas a cualquier tamaño y pesan menos. La foto de los fusibles, la
  lista de inspecciones del ASK 21 y el anillo MacCready no cambian.
* **cap01, prevuelo** — la ruta lleva flechas. El texto alternativo confundía las alas: la parada 2 es
  el ala izquierda y la 7, la derecha.
* **cap02, fases del torno** — cada ángulo se acota con un arco desde la horizontal.
* **cap06, escaneo visual** — textos más cortos y sin abreviaturas.
* **cap07, lastre asimétrico** — se rotula «Vista desde atrás».

### Primera impresión, del 22 de diciembre de 2026

**Qué releer:** nada; sólo cambian enlaces, no el texto.

#### Maqueta y producción

* **Todos los capítulos y apéndice del syllabus** — las citas de 26 de las 36 notas al pie
  enlazan a la fuente oficial: el Reglamento 2018/1976 (Part-SAO y Part-SFCL) y el SERA en
  EUR-Lex, la CS-22 y las Easy Access Rules for Sailplanes de EASA, las AC 90-48E y 90-23G de la
  FAA, la guía de la BGA sobre el salto tras una colisión y el AltMoC de AESA. El texto de las
  notas no cambia. Quedan sin enlace las que citan el libro de Reichmann, el manual de vuelo
  del *Junior* y los manuales de los paracaídas (SPEKON, Softie). Las fuentes admitidas están
  en `tools/fuentes.yml`.
* **Bibliografía** — la guía de la BGA *Parachuting after a mid-air collision* apunta a su
  página en la biblioteca de la BGA; la URL antigua del PDF daba 404.

## [1.0.0-rc.1] — 18 de diciembre de 2026

**Qué releer** · Repasa el cap08, incluida la figura de abandono, el pósit y las siete
tarjetas Anki. En cap03, revisa «El centrado de la térmica», la regla de oro, el pósit
y la tarjeta `centrado-de-termica`.

### Corregido

* **cap08, figura y Anki** — tras una colisión, que los mandos respondan puede no bastar
  para aterrizar con seguridad. Se retiran la altura mínima general de abandono, la espera
  fija antes de abrir y el consejo de esperar a la siguiente vuelta para salir con menos carga.
  El ejemplo de apertura manual distingue los cinturones del planeador del arnés del paracaídas.
* **cap08, descenso y mantenimiento** — se revisan los mandos de dirección, la toma en el
  agua y el arrastre con viento según los manuales de SPEKON y Softie. Los cinco apoyos
  de la caída coinciden con la lámina. Se aclara cuándo pedir una revisión aunque siga
  vigente la tarjeta de plegado. La bibliografía recoge los manuales y la guía de la BGA.

### Añadido

* **cap03, centrado de térmicas y Anki** — se completa el método 3 de Reichmann con el
  caso de ascenso constante. El ejemplo del vario explica por qué una misma lectura
  de 2 m/s puede pedir ajustes distintos. Al entrar, esperar dos o tres segundos
  no garantiza que estés en el núcleo. La nota remite a *Cross-Country Soaring*,
  edición inglesa de 1978, págs. 9-10.
* **Registro de cambios** — el repaso compara los pósits con los de la publicación
  anterior de VuelaLibre. La entrada de la primera candidata reúne las correcciones
  que ya incluía y recoge una sola vez el formato del examen en España.

## [1.0.0-rc.0] — 16 de diciembre de 2026

**Qué releer:** **todo el libro**, corregido tras la auditoría de diciembre de 2026: los ocho
capítulos, las tarjetas Anki que se citan abajo, las entradas del glosario y las figuras de cap04,
cap06, cap07 y cap08.
Revisa en especial el engelamiento en cap06 y Anki, *Engelamiento* y *Flutter* en el glosario
y la bibliografía.

### Corregido

* **cap06, engelamiento** — ante el hielo el texto decía sólo «desciende de inmediato». Ahora, como
  en el Libro 3, lo primero es salir de la nube o de la precipitación con un giro de 180°, y se
  advierte de que con lluvia engelante (FZRA) el aire cálido suele estar encima y descender puede no
  bastar: si no se sale de ella, se aterriza cuanto antes. Igual en el post-it y en la tarjeta Anki.
* **Glosario, *Engelamiento*** — toma la definición del Libro 3, con el giro de 180° y la excepción
  de la lluvia engelante. `consolidar-completo.py` ya no avisa de conflicto entre los dos libros.
* **Glosario, *Flutter*** — decía que aparece «al superar la V~NE~». Toma la definición del Libro 8,
  que explica que puede aparecer por debajo de ella.
* **Bibliografía** — se añaden el AIP España, el Reglamento (UE) n.º 748/2012 (Parte 21), los
  Reglamentos de Ejecución (UE) 2023/1770 y 2023/1771, la CS-ETSO (ETSO-C23, paracaídas), el Real
  Decreto 141/2026, el Doc 9432 de la OACI y la guía de fraseología de AESA (A-ASA-FRAS-01). Entre
  los anexos OACI más relevantes figuran ahora el 4, el 5 y el 10. La parte común es igual en los
  nueve libros (#89).
* **cap04, cap07 y cap08, figuras** — se sustituyen tres figuras de la auditoría de diciembre de
  2026: el PIO, ahora en la recogida y la toma en lugar del despegue; el vaciado asimétrico del
  lastre, con el ala cargada caída, su alerón bajado y palanca y pedal hacia el ala ligera
  (TEC-08); y el aterrizaje con paracaídas, ahora un diagrama de los cinco puntos de contacto del
  PLF.
* **cap04 y cap06, circuito estándar y viento cruzado** — el circuito se dibuja con un planeador y
  giros a la izquierda, los cuatro tramos numerados como el texto (viento cruzado, viento en cola,
  base y final), los 45° entre el ala y el punto de toma en el giro a base y las alturas
  orientativas del texto. El viento cruzado corrige los ángulos (unos 5° y 7° con el viento a 30°
  y 45°), pasa las velocidades a km/h y añade la fase de justo antes de la toma: pedal para alinear
  el morro y alerón para bajar el ala de barlovento. Textos alternativos nuevos.
* **cap04, figura del resbale** — se retira: mostraba los errores de coordinación en viraje, no el
  resbale intencionado en la aproximación que explica el texto. Pasa al libro 05, cap04, donde se
  enseña la coordinación (TEC-10).
* **Apéndice del syllabus, examen** — se incorpora el formato de España según el AltMoC
  FOR-EFT-DT01 de AESA, vigente desde el 1 de julio de 2022. Son 12 preguntas en 24 minutos
  por asignatura y 48 en 96 minutos si se combinan las cuatro. Hallazgo ED-02.
* **Reconocimientos (preliminares)** — la titulación de Pedro Berlinches decía «FES(A)», una
  errata: es «FE(S)», examinador de vuelo de planeador. Común a los nueve libros. Hallazgo ED-02h
  de la auditoría del libro 02.
* **Resumen de cap01, IMSAFE** — decía que «un solo sí» basta para quedarse en tierra, pero las
  preguntas de la lista tienen polaridad mixta (en F y E, «sí» es estar apto). Ahora dice «un solo
  punto desfavorable», como el cuerpo del capítulo. Hallazgo COH-03 de la auditoría del libro 02.
* **Glosario, turbulencia de estela** — decía que el balanceo peligroso llega al cruzar los
  vórtices; llega al entrar alineado con la trayectoria de la aeronave que los generó (FAA, AC
  90-23G). La entrada es común con el libro 03. Hallazgo TEC-28 de la auditoría del libro 03.
* **cap01, documentos a bordo, y Anki** — Part-SFCL y Part-SAO son los anexos III y II del
  Reglamento 2018/1976, no reglamentos distintos. La lista añade el plan de vuelo presentado, la
  declaración del operador y el certificado de ruido del motovelero; se aclara qué puede llevarse en
  copia o en formato electrónico (la licencia, no) y qué lleva a bordo el alumno en vuelo solo.
  Hallazgo NOR-01 de la auditoría de diciembre de 2026.
* **cap02, el seno del cable** — se atribuía a que el planeador se retrasa; aparece cuando se acerca
  al remolcador o gana velocidad respecto a él. Hallazgo TEC-03 de la auditoría de diciembre de 2026.
* **cap02 y cap07, la señal de «no puedo soltar», y Anki** — el planeador se coloca bajo y a la
  izquierda del remolcador y alabea; el remolcador suelta desde su lado. Si tampoco puede, guiña
  repetidamente y los dos aterrizan en formación. Hallazgo COH-01 de la auditoría de diciembre de 2026.
* **cap03, centrado de la térmica, y Anki** — la regla estaba invertida: el viraje se abre (se
  aplana) cuando el ascenso mejora y se cierra cuando empeora. El texto explica ahora cómo leer la
  figura del lago. Hallazgo TEC-01 de la auditoría de diciembre de 2026.
* **cap03, el anillo MacCready, y Anki** — sirve para completar la travesía en el menor tiempo, no
  para llegar lo más lejos posible; con el anillo a cero se vuela el máximo planeo. Se añade que
  necesita un variómetro de energía total. Hallazgo TEC-14 de la auditoría de diciembre de 2026.
* **cap03, lastre de agua, y Anki** — se vacía antes de aterrizar; si un modelo admite aterrizar
  con lastre, lo dice su manual de vuelo. Hallazgo TEC-14 de la auditoría de diciembre de 2026.
* **cap04, figura del resbale lateral** — ilustra los errores de coordinación en viraje, no el
  resbale intencionado en la aproximación. Sale marcada «EN REVISIÓN», con lo que hay que corregir
  en el pie, hasta que se rehaga; el texto ya la cita. Hallazgo TEC-10 de la auditoría de diciembre de 2026.
* **cap04, factor de racha y salida del resbale, y Anki** — el incremento por racha es la mitad de
  la diferencia entre racha y viento medio, salvo que el AFM o el club digan otra cosa; un ejercicio
  resuelto muestra el error de sumarlo dos veces. La salida del resbale se ha corregido. Hallazgo
  TEC-12 de la auditoría de diciembre de 2026.
* **cap05, barbecho y orientación del planeador** — el barbecho sólo es buena opción si no se ha
  labrado. En tierra, con viento fuerte, el planeador se deja perpendicular al viento con el ala de
  barlovento en el suelo. Hallazgo TEC-14 de la auditoría de diciembre de 2026.
* **cap06, ver y evitar, y Anki** — los «3 segundos» de reacción eran 12,5 según la FAA (AC
  90-48E): unos 1.000 metros a 300 km/h de velocidad de cierre. Sección nueva con el desglose,
  ejercicio resuelto y remisión al Libro 2, capítulo 2. Hallazgo TEC-02 de la auditoría de diciembre de 2026.
* **cap06, FLARM** — distingue el FLARM clásico del PowerFLARM, que también recibe ADS-B y
  transpondedores, y menciona FANET+. Hallazgo TEC-11 de la auditoría de diciembre de 2026.
* **cap06, estela y viento cruzado, y Anki** — la estela la genera toda aeronave desde la rotación
  (AC 90-23G); el helicóptero, con tres diámetros de rotor. En viento cruzado, el alerón se mantiene
  hacia el viento y se explica la técnica de ala baja. Hallazgos TEC-14 y COH-01 de la auditoría de diciembre de 2026.
* **cap07, figura de la rotura de cable** — sólo cubría el remolque, en pies, y ordenaba aterrizar
  con viento de cola a 800 ft. Figura nueva dibujada por código, en metros sobre el terreno, para
  torno y remolque, con las cifras del texto. Hallazgo TEC-09 de la auditoría de diciembre de 2026.
* **cap07, alturas en pies** — 70 m ≈ 230 ft y 150 m ≈ 490 ft, iguales en todo el libro. Hallazgo
  TEC-13 de la auditoría de diciembre de 2026.
* **cap07, *flutter*, y Anki** — se recoge el límite de +3,5 g con aerofrenos extendidos (CS
  22.345(a)) y que los aerofrenos se usan dentro de los límites del manual de vuelo. Hallazgo
  TEC-05 de la auditoría de diciembre de 2026.
* **cap07, Pitot y estática, y Anki** — se distingue el Pitot tapado con drenaje libre (el
  anemómetro cae a cero) del tapado con el drenaje también obstruido; con la estática bloqueada, el
  anemómetro marca de más al descender y se arriesga la pérdida en final. Hallazgo TEC-04 de la auditoría de diciembre de 2026.
* **cap07, figura del lastre asimétrico** — tiene el ala pesada arriba y el alerón del ala ligera
  hacia abajo. Sale marcada «EN REVISIÓN», con lo que hay que corregir en el pie, hasta que se
  rehaga. Hallazgo TEC-08 de la auditoría de diciembre de 2026.
* **cap07, fuego en el motor, y Anki** — se sigue el procedimiento del AFM, primero el combustible,
  y un motor que arde no se retrae nunca. Hallazgo TEC-14 de la auditoría de diciembre de 2026.
* **cap08, alturas de abandono, y Anki** — se distinguían mal la altura mínima de apertura (unos
  100-150 m) y la de decisión para empezar el abandono (250-300 m sobre el terreno); la cuenta cuadra
  ahora. A baja altura no se cuenta: se tira de la anilla en cuanto se está libre. Hallazgo
  TEC-06 de la auditoría de diciembre de 2026.
* **cap08, la cúpula y el lado de salto, y Anki** — la cúpula se suelta como diga el manual de
  vuelo; el lado por el que saltar se habla con el instructor. Hallazgo TEC-07 de la auditoría de diciembre de 2026.
* **cap08, figura de la secuencia de salto** — tenía una errata, el piloto saltaba hacia la cola y
  faltaba el tirón de la anilla. Lámina nueva de cinco viñetas: cúpula, arnés, caída libre con la
  cuenta sólo si sobra altura, anilla D y paracaídas desplegado. Hallazgo PED-01 de la auditoría de
  diciembre de 2026.
* **cap02, figura de los fusibles Tost** — la imagen repetía en inglés la tabla del texto. Ahora
  es sólo la foto del abanico de fusibles, sin texto, igual en las dos ediciones; la tabla del
  capítulo se mantiene. Hallazgo PED-01 de la auditoría de diciembre de 2026.
* **Glosario, paracaídas** — de accionamiento manual o automático mediante cinta estática. Hallazgo
  ED-02 de la auditoría de diciembre de 2026.
* **cap01 y Glosario, comprobación positiva de mandos (PCC)** — el nombre pasa a «comprobación
  positiva de mandos», como en el libro 08. Ni Part-SAO ni CS-22 la imponen con ese nombre: es
  obligatoria cuando la piden el AFM o el club, y EASA la recomienda siempre. El glosario toma
  la definición del libro 08. Hallazgo NOR-04 de la auditoría del libro 08 de diciembre de 2026.
* **Glosario, «Aerofrenos»** — los del tipo Schempp-Hirth salen casi siempre sólo por el
  extradós, no «por arriba y por abajo». Toma la definición del libro 08. Hallazgo TEC-10 de la
  auditoría del libro 08 de diciembre de 2026.

### Añadido

* **cap01, comprobaciones de Part-SAO antes del vuelo** — meteorología, hielo y combustible
  (SAO.OP.135, 140 y 145). Hallazgo SYL-01 de la auditoría de diciembre de 2026.
* **cap02, lanzamiento por torno y remolque** — las cinco fases del torno con la figura, la
  posición baja de remolque y la experiencia reciente de cada método (SFCL.155), con remisión al
  Libro 1, capítulo 4. Hallazgos SYL-01 y PED-01 de la auditoría de diciembre de 2026.
* **cap03, tráfico en la térmica** — todos giran en el sentido del primero que la ocupó, con tarjeta
  Anki; el adelantamiento entre planeadores pasa a cap06 (SERA.3210(c)(3)(i)). Hallazgo SYL-01 de la auditoría de diciembre de 2026.
* **cap05, equipo de supervivencia** — ELT o PLB, señales y equipo para zonas donde una búsqueda
  sería difícil (SAO.IDE.125). Hallazgo SYL-01 de la auditoría de diciembre de 2026.
* **cap06, aeródromos con tráfico mixto y vuelo en nube** — dos secciones nuevas; la segunda, con
  la habilitación de vuelo en nube (SFCL.215) y el equipo que exige (SAO.IDE.105(b)), y tarjeta
  Anki. Hallazgo SYL-01 de la auditoría de diciembre de 2026.
* **cap07, fallo del tren de aterrizaje** — lo prometía la introducción: primero volar, reintentar
  y, si no baja, aterrizar con el tren retraído. Con tarjeta Anki. Hallazgo SYL-01 de la auditoría de diciembre de 2026.
* **Ejercicios resueltos** — velocidad de aproximación con racha (cap04), campo útil con un
  obstáculo (cap05) y distancia recorrida en 12,5 segundos (cap06). Hallazgo PED-02 de la auditoría de diciembre de 2026.
* **Bibliografía** — el *Pilot's Handbook of Aeronautical Knowledge* (FAA-H-8083-25C), las
  circulares AC 90-48E y AC 90-23G de la FAA y DG Flugzeugbau. Hallazgo ED-01 de la auditoría de diciembre de 2026.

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
* **cap01, CB-SIFT-CBE** — se aclara que la mnemotecnia sigue las siglas en inglés. Hallazgo
  PED-02 de la auditoría de diciembre de 2026.
* **Tarjetas Anki** — las listas de varias tarjetas se ven como listas y los grados usan «°». Hallazgo ED-01 de la auditoría de diciembre de 2026.

### Maqueta y producción

* **Glosario** — las entradas van en sangría francesa: el término arranca en el margen y el resto de
  la entrada se sangra.
* **Redacción del libro** — frases más directas sin cambiar datos, cifras ni criterios: menos
  fórmulas infladas y gerundios encadenados, y los códigos de artículo pasan a notas al pie
  (cap01 a cap08, introducción y glosario). Los términos ingleses van en cursiva, no en negrita,
  como en el resto de la colección.
* **Figuras en revisión** — las láminas del circuito de tráfico, los fusibles Tost, el PIO, el
  viento cruzado y el aterrizaje con paracaídas salen marcadas «EN REVISIÓN»
  hasta que se rehagan. Cada una, como las del resbale y el lastre, tiene ficha en
  `06-procedimientos-operativos/prompts/`. Hallazgo PED-01 de la auditoría de diciembre de 2026.
* **Tablas y figuras citadas en el texto** — las tablas de fusibles, superficies y acciones
  inmediatas llevan número y todas las figuras se citan. Hallazgo ED-01 de la auditoría de diciembre de 2026.
* **Texto alternativo de las figuras** — todas llevan `fig-alt` para el EPUB y la web. Hallazgo
  ED-02 de la auditoría de diciembre de 2026.
* **Figuras por código** — `tools/figuras/06_procedimientos.py` dibuja la de la rotura de cable en
  español e inglés, y tiene ficha en `06-procedimientos-operativos/prompts/`.

## [1.0-rc.6] — 21 de noviembre de 2026

**Qué releer:** nada. El contenido no cambia respecto a la `1.0-rc.5`: sólo el índice alfabético
del PDF, que es maqueta.

### Maqueta y producción

* **Índice alfabético del PDF** — cada entrada usa el rótulo del glosario, no su equivalente inglés ni la clave de búsqueda más larga. Las siglas aparecen por la sigla y por su desarrollo («CTR» y «Zona de control»). El cambio está en el filtro común `glosario-enlaces.lua` y afecta a los nueve libros (#46).

## [1.0-rc.5] — 18 de noviembre de 2026

**Qué releer:** nada. El contenido no cambia respecto a la `1.0-rc.4`: sólo los reconocimientos y el estado editorial.

### Maqueta y producción

* **Reconocimientos** — Luís Ferreira, Encarnación Novillo-Fertrell, Carlos Bravo y Sergi Pujol aparecen ya con su ✓ de validación técnica en este libro.
* **Estado editorial** — los candidatos de versión dejan de salir como «En revisión» y pasan a «Candidato de versión» en la marca de agua, la portadilla y el aviso del EPUB. La nota dice que la revisión técnica por los instructores está completada.

## [1.0-rc.4] — 2 de octubre de 2026

**Qué releer:** **el epígrafe** y, en el **Glosario**, la entrada *Fallo de suelta*. Además, **cap01** (una remisión al libro 4 y el chequeo IMSAFE), **cap03** (oxígeno en el vuelo de onda), la **licencia** de los preliminares y la **Bibliografía**.

### Corregido

* **cap01, chequeo IMSAFE** — tres derivados de la auditoría del libro 02 del 1 de octubre de 2026. El
  resfriado impide igualar la presión del oído medio sobre todo al descender, no al ascender. El
  plazo del alcohol era de «8-24 horas»: el medio aceptable de cumplimiento de EASA fija 8 horas, y
  las 12 a 24 son la recomendación de la FAA. Y el texto decía que basta «una sola respuesta
  negativa», cuando varias preguntas están formuladas en positivo: pasa a «un solo punto
  desfavorable», como ya decía el post-it.
* **cap03, oxígeno en el vuelo de onda** — decía «a partir de los 3.000-4.000 metros»; 4.000 m
  quedan por encima de la regla por defecto. Ahora remite a SAO.OP.150 y a su AMC1 (por encima de
  10.000 ft, unos 3.000 m, si el piloto no puede valorar el efecto). Derivado de la auditoría del
  libro 02.
* **Bibliografía, SERA y Real Decreto 1180/2018** — la entrada de SERA decía que «en España se aplica
  mediante el Real Decreto 552/2014». SERA es un reglamento de la UE y se aplica directamente, sin
  transposición; y el RD 552/2014 está derogado desde el 11 de noviembre de 2018 por el Real Decreto
  1180/2018, que es quien lo desarrolla hoy. Se corrige la entrada y se añade una para el RD
  1180/2018. Hallazgo NOR-02 de la auditoría del libro 01.
* **Glosario, Fallo de suelta** — la señal al remolcador se describía desde una «posición elevada
  y lateral», al revés que el cap07. Ahora dice lo mismo que el capítulo: bajo y a la izquierda del
  remolcador, balanceando las alas, y nunca por encima, porque subir levanta la cola del remolcador
  (*kiting*) y puede estrellarlo.
* **Epígrafe** — la frase atribuida a Neil Armstrong (1969) no consta en ninguna fuente. Se
  sustituye por una cita documentada de Wilbur Wright, de una carta a su padre del 23 de
  septiembre de 1900 («In flying I have learned that carelessness and overconfidence are usually
  far more dangerous than deliberately accepted risks»), traducida al español.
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
* **cap01, remisión a la interceptación** — está en el capítulo 6 del libro 4, no en el 8, desde
  que ese libro se renumeró. Hallazgo COH-02 de la auditoría del libro 01.

## [1.0-rc.3] — 23 de septiembre de 2026

**Qué releer:** **cap02, «Reglas generales de seguridad» e «Inspección del equipo de lanzamiento».** La selección del gancho se basa ahora en el AFM y las placas; morro para avión y CG para torno queda como disposición habitual, no como regla universal.

### Corregido

* **cap02, ganchos de remolque** — se aclara que el gancho autorizado para torno debe disponer de suelta automática y que la función no puede deducirse solo de la posición del mecanismo.

### Documentación

* **Bibliografía** — añade CS-22 Amendment 3 y el catálogo Tost 2026-3 como fuentes de la corrección.

## [1.0-rc.2] — 7 de agosto de 2026

**Qué releer:** **nada.** El único cambio es el enlace del apéndice del syllabus y su QR; ni el texto ni las figuras cambian.

### Maqueta y producción

* **Apéndice del syllabus, «Ponte a prueba»** — el enlace pasa de `/tests/` a `/examenes/`; el PDF añade un QR hacia la misma página. No cambia lo que se estudia.

## [1.0-rc.1] — 4 de agosto de 2026

> **El libro pasa a candidato de versión.** El instructor revisor ha dado su visto bueno al contenido
> completo. A partir de aquí la revisión técnica está hecha y lo que quede serán retoques hasta la
> `1.0.0`: correcciones puntuales, maqueta e ilustraciones. Lo que **no** entra ya en un `rc` es
> materia nueva sin revisar.
>
> El salto se hace desde la `0.9.4`. La numeración `0.9.5` no llegó a publicarse: su contenido —el
> apartado del torno que se describe abajo— sale en esta misma versión.

**Qué releer:** **cap02, apartado nuevo «Las cinco reglas del torno».** Es material que faltaba, aportado por el instructor revisor: las cinco reglas clásicas del lanzamiento por torno, con su original en inglés y el porqué de cada una. Nada del resto del capítulo cambia.

### Añadido

* **Reconocimientos** — Pedro aparece ya con su ✓ de validación técnica en este libro. El dato vive en `recursos/estado-revisores.json` y `tools/actualizar-reconocimientos.py` lo propaga; el JSON se había actualizado sin regenerar los `reconocimientos.qmd`, así que el visto bueno estaba registrado pero no impreso.
* **cap02 — «Las cinco reglas del torno»**, apartado propio antes del procedimiento y la fraseología. Las cinco van en un recuadro de Seguridad con el enunciado en español y su original inglés al lado, tal y como se enseñan y se transmiten entre clubes: ni viento en cola, ni hierba alta, la mano en la anilla de suelta para soltar **antes** de que el ala toque el suelo, quien lleva el ala formado, y cuidado con el viento cruzado.

  Debajo se desarrolla el porqué de cada una, porque una regla que sólo se memoriza se salta el día que estorba. Las cinco comparten raíz: los tres segundos en que el planeador acelera de cero a volar sin que el ala tenga autoridad para corregir nada. La técnica de mandos cruzados no se repite aquí; queda la remisión al capítulo de operaciones especiales, donde ya estaba.

  Añadido también al resumen del capítulo y a la entradilla.

**Qué releer:** **cap07, el resumen del capítulo.** Las seis alturas de decisión de rotura de cable
salían publicadas al mismo nivel que su método de lanzamiento, seguidas y sin distinguir cuáles eran
de torno y cuáles de remolque. Ahora cuelgan de su método. El texto y las cifras no cambian.

### Corregido

* **cap07, post-it** — la lista de rotura de cable había perdido un nivel de sangría: `Torno (winch)`
  y `Avión (aerotow)` quedaban de hermanos de sus propias alturas en vez de encabezarlas, de modo que
  el lector veía ocho puntos seguidos. Importaba porque los umbrales de los dos métodos son distintos
  y **150 m aparece en ambos con sentido contrario** —en torno es el suelo por debajo del cual se
  aterriza de frente; en remolque, el techo por encima del cual se hace circuito normal—, y aplanados
  quedaban a cuatro líneas uno de otro sin nada que los asignara. Se corrige la sangría de seis
  líneas; ni el texto ni las cifras se tocan.

## [0.9.3] — 2 de agosto de 2026

**Qué releer:** **Glosario, entrada «Resbale lateral», y cuatro entradas nuevas.** El resbale es descoordinado por definición, no «coordinado de forma cruzada». Se incorporan al glosario las cuatro listas que el libro enseña: CB-SIFT-CBE, CRISE, FUSTALL y WULF.

### Añadido

* **Glosario** — cuatro listas de comprobación que el libro enseña en cap01 y cap04 y que el glosario no recogía: `CB-SIFT-CBE` y `CRISE` (cabina, antes del enganche) y `FUSTALL` y `WULF` (viento en cola). `FUSTALL` se citaba incluso dentro de la definición de «Viento en cola» sin estar definida, y el cap08 del libro 08 remite a las cuatro dando por hecho que están aquí.

### Cambiado

* **Glosario, entradas «Engelamiento» y «Térmica»** — se adoptan las del libro 03, que son más completas: «Engelamiento» añade el margen de 0 °C a −15 °C, la cúpula y que el planeador no lleva antihielo; «Térmica» explica el mecanismo y de qué depende su intensidad. El rótulo pasa a `Engelamiento (icing)`, en minúscula como el resto de la colección.
* **Glosario, entrada «Altura de decisión»** — pierde el rótulo inglés «Decision Height / DH», que es un término normalizado de aproximación por instrumentos y no lo que aquí se describe. La escalera de 600/450/300 m no cambia; se añade una línea que advierte de la confusión, como ya hacen las entradas `AD`, `V~RA~` y `TMZ`.
* **Glosario, entrada «Aerofrenos»** — el rótulo pasa de `(Spoilers)` a `(airbrakes)`, y la definición explica la diferencia: un spoiler estropea la sustentación desde el extradós; los aerofrenos de planeador salen por arriba y por abajo y añaden además resistencia, que es lo que la propia definición describía. El cap04 ya usaba «Airbrakes» en la A de FUSTALL.
* **Glosario, entrada «Estela turbulenta»** — pasa a llamarse `Turbulencia de estela (wake turbulence)`, como en el libro 03, y adopta su definición, que añade cuánto persisten los vórtices y las separaciones mínimas recomendadas. Cambia de sitio en el orden alfabético.

### Corregido

* **Glosario, entrada «Resbale lateral»** — se describía como maniobra «coordinada de forma cruzada». Un resbale es por definición vuelo descoordinado, con los mandos cruzados a propósito; llamarlo coordinado chocaba con lo que enseña el libro 5 con el hilo de lana.
## [0.9.2] — 1 de agosto de 2026

**Qué releer:** **cap02, cap03, cap05 y cap06.** Se incorpora la ilustración del anillo MacCready en cap03, se recoloca la figura de remolque por avión en cap02, se detalla la maniobra del «caballito» (*ground loop*) en cap05 y se matiza la técnica de escaneo visual en cap06.

### Añadido

* **cap03** — figura del anillo MacCready (`imagenes/06-cap03-el-anillo-maccready.png`) (`#fig-06-cap03-el-anillo-maccready`).

### Cambiado

* **cap02** — reubicación de la figura de posición correcta en remolque por avión (`#fig-06-cap02-aerotow-posicion`).
* **cap05** — matización del aviso sobre la maniobra del «caballito» deliberado (*ground loop*), detallando el uso del timón y la disipación de energía para proteger a los ocupantes.
* **cap06** — ajuste de la recomendación de tiempo para la vigilancia activa fuera de cabina en el escaneo visual.
* **cap07** — actualización de las ilustraciones de emergencia a cierta altura y lastre asimétrico.

## [0.9.1] — 31 de julio de 2026

**Qué releer:** **cap01, inspección prevuelo** (el pie de la figura). El pie decía que el recorrido se hace en «sentido horario»; la ilustración lo muestra en sentido anti-horario. Se corrige el pie, no la ilustración.

### Corregido

* **cap01, inspección prevuelo** — el pie de la figura de inspección decía «sentido horario» cuando la ilustración muestra el recorrido en sentido anti-horario.

## [0.9.0] — 31 de julio de 2026

**Qué releer:** **cap02, «Fusibles de seguridad»; cap08, «Descenso y toma de tierra».** Texto reestructurado en cap02 y nuevas ilustraciones en ambos capítulos.

### Cambiado

* **cap02** — se reestructura la explicación de fusibles de seguridad: el texto pasa de lista anidada a párrafos con tabla, y se añade la ilustración del catálogo Tost con colores, resistencias nominales y referencias de insertos (@fig-06-cap02-fusibles-tost).
* **cap08** — se añade la ilustración de descenso y toma de tierra con paracaídas de emergencia en la sección correspondiente (@fig-06-cap08-paracaidas).

### Estado en esta versión

* 8 capítulos y 3 apéndices, entre ellos el glosario y la bibliografía.
* Estado editorial: **Creando ilustraciones**, deducido de la versión 0.9.0.
* El texto está completo; se continúan añadiendo ilustraciones. La marca de agua lo advierte en cada página.

## [0.8.9] — 29 de julio de 2026

### Maqueta y producción

* **Glosario** — la `V~NE~` de la entrada de flutter se escribe ya con subíndice, como la componen CS-22 y 14 CFR §1.2 y como estaba en el resto de la colección. No cambia ningún dato.

## [0.8.8] — 28 de julio de 2026

**Qué releer:** **cap01, los cuatro pilares de la aeronave** (la regla de oro y la viñeta del resumen). Se corrige una atribución normativa. Lo que el alumno debe comprobar antes de volar no cambia: cambia de qué norma cuelga el cuarto punto.

### Corregido

* **cap01** — la pesada y el centrado **no** figuran en SAO.GEN.155. Ese punto enumera documentos: el AFM a bordo (a)(1) y, disponibles en el aeródromo, la matrícula, el certificado de aeronavegabilidad y el ARC (c)(1) a (c)(3). Quien obliga al piloto al mando a comprobar que «la masa del planeador y la posición del centro de gravedad son tales que el vuelo puede realizarse dentro de los límites definidos por el manual de vuelo» es **SAO.GEN.130(d)(4)**, y `AMC1 SAO.GEN.130(d)(4)` admite el informe de pesada y centrado cuando el AFM no trae los datos actuales. El cuarto pilar tampoco es documental: es una comprobación. Verificado contra el Reglamento (UE) 2018/1976, Anexo II (Part-SAO).

## [0.8.7] — 27 de julio de 2026

### Maqueta y producción

* **Maquetación Typst** — corrección del solapamiento en páginas de parte, ajuste de la marca de agua «En revisión» y ordenación del índice alfabético sin tildes.

## [0.8.6] — 22 de julio de 2026

**Qué releer:** **cap02, «El briefing de emergencia en el despegue»; Glosario.** Se restaura una referencia y se normalizan las definiciones del glosario.

### Cambiado

* **cap02** — se restaura la referencia a la figura de alturas de decisión de emergencias en lanzamiento en el briefing de emergencia.
* **Glosario** — se eliminan las referencias redundantes a capítulos en las definiciones de términos y acrónimos.

### Maqueta y producción

* **Créditos** — se añade un espaciado vertical (`v(1.5em)`) al bloque de créditos en la maquetación Typst para evitar que queden demasiado juntos con el contenido adyacente.
* **Colofón** — se homogeneiza el texto del colofón en todos los libros para que sea idéntico al de Derecho Aéreo, incluyendo la referencia dinámica al repositorio y el uso de Quarto y la extensión `orange-book-es`.
* **Índice alfabético** — generación automática de un índice de términos al final del libro para la versión PDF (Typst), utilizando el paquete `in-dexter` y referenciando los términos del glosario a 3 columnas.
* **Enlaces al glosario** — enlace automático en el PDF (Typst) de la primera aparición de cada término y acrónimo del glosario en el cuerpo de cada capítulo.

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

**Qué releer:** **Glosario:** PIC alineada con el libro 1. **Preliminares, página de licencia.** Normalizada la referencia a otro libro en `cap01`. El temario no cambia.

### Cambiado

* **cap01** — referencia a otro libro: se completa el título donde antes solo aparecía separado por coma.
* **Glosario** — definición de PIC normalizada con el glosario canónico del libro 1; retirada la etiqueta `(Mencionado en: ...)`.
* **Licencia** — el libro pasa a **CC BY-SA 4.0**: mantiene atribución y añade la
  obligación de compartir las adaptaciones bajo la misma licencia o una compatible.

## [0.8.2] — 17 de julio de 2026

**Qué releer:** **El título del `cap05` y el epígrafe.** Ninguno toca el cuerpo del temario, y los
dos se comprueban de un vistazo.

### Cambiado

* **cap05, «Aterrizaje fuera de campo (*outlanding*)»** — el título estaba truncado en «Aterrizaje
  fuera de campo (»: el importador de AsciiDoc se atragantó con el paréntesis. Se restaura el
  original, `= Aterrizaje fuera de campo (_outlanding_)`, tal cual.
* **Epígrafe** — el libro abre ahora con una cita propia, de Neil Armstrong, elegida para esta
  asignatura. Los 9 libros compartían la misma cita de Frank Borman, que además pertenece a Factores
  Humanos.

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
  (`06-procedimientos-operativos-0.8.1-260716.pdf`), para identificarlos sin abrirlos.
* **Cada libro se publica también como un solo Markdown** (`make rag`, a
  `build/rag/06-procedimientos-operativos-0.8.1-260716.md`), para cargarlo como fuente en un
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

* 8 capítulos y 3 apéndices, entre ellos el glosario y la bibliografía.
* Estado editorial: **Creando ilustraciones**, deducido de la versión 0.8.2.
* El texto está completo; faltan ilustraciones. La marca de agua lo advierte en cada página.

## [0.8.1] — 16 de julio de 2026

Versión base del registro. Lo anterior a esta fecha no está detallado entrada por entrada: el libro
se escribió antes de que existiera este fichero.

**Qué releer:** **Nada todavía.** El libro aún no ha entrado en revisión técnica (estado: Creando ilustraciones). Este registro empieza a contar desde aquí.

### Estado en esta versión

* 8 capítulos y 3 apéndices, entre ellos el glosario y la bibliografía.
* Estado editorial: **Creando ilustraciones**, deducido de la versión 0.8.1.
* El texto está completo; faltan ilustraciones. La marca de agua lo advierte en cada página.
