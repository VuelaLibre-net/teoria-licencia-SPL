# Registro de cambios — 08. Conocimientos Generales de la Aeronave

**Si estudiaste con la publicación anterior**

De la edición `1.0-rc.2` de [VuelaLibre](https://vuelalibre.net/libros/aeronave-sistemas/)
(21 de noviembre de 2026) a la `1.0.0-rc.2`.

* **Carga última (cap. 2).** El antiguo pósit la llamaba «carga de rotura».
  El ala debe **soportar la carga última sin romperse**, aunque quede deformada.
* **Centrado (cap. 4).** Las pesas que instalas para alcanzar la masa mínima del piloto
  son **lastre desmontable**. El lastre fijo ya está incluido en la masa en vacío.
* **Pitot obstruido (cap. 6).** Si la toma estática sigue libre, fíjate en el drenaje.
  Con el drenaje libre, el anemómetro cae a cero. Si también se tapa, la indicación
  **aumenta al subir y disminuye al bajar**, como en un altímetro.
* **Comprobación positiva de mandos (cap. 7).** El pósit la daba por obligatoria en
  todos los casos. Es obligatoria si la exige el manual de vuelo o el club. EASA la
  recomienda en la inspección diaria, incluso con conexiones automáticas.
* **Paracaídas (cap. 13).** El antiguo pósit recomendaba un mínimo de **150 m**.
  La altura que necesita la campana para abrirse no incluye lo que pierdes al salir
  de la cabina. Comprueba en el manual cuándo abrir y qué límites de masa y velocidad
  tiene tu equipo.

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

**Qué releer:** cómo se reconoce un conector L'Hotellier mal cerrado (cap07, el párrafo y su figura),
la lámina del tren (cap03) y el esquema eléctrico (cap12).

#### Contenido

* **cap07, conectores L'Hotellier** — el texto dice en qué fijarse: si la rótula ha entrado del todo, **el
  pistón asoma junto a ella**. En el conector mal cerrado la rótula parece en su sitio, pero el pistón no
  asoma y el manguito se ha quedado arriba.

#### Figuras

* **cap03, tren** — la rueda de cola del velero de abajo es una **rueda de cola de giro libre**; la figura
  la llamaba «fusible». El patín delantero del planeador clásico se rotula «Patín de morro».
* **cap12, sistema eléctrico** — se dibuja el borne negativo de la batería a masa y las pantallas van sin
  frecuencias ni altitudes.
* **cap06, variómetro de energía total** — los instrumentos llevan su nombre en español y la esfera, una
  escala de 0, ±5 y ±10 m/s.
* **cap06, FLARM** — los relojes del panel van sin cifras; las de la foto no tenían sentido.

#### Maqueta y producción

* **Todos los capítulos con figuras** — las 21 figuras estrenan estilo, con fondo blanco y dibujo plano.
  También las que eran fotos. Son vectoriales, así que se ven nítidas a cualquier tamaño, y en conjunto
  pesan mucho menos.
* **cap01, gancho; cap05, aerofreno y compensador; cap06, energía total, y cap10, motor retráctil** — un
  recuadro gris fino enmarca la escena.
* **cap01, cap05, cap09 y cap14** — siete figuras pequeñas se imprimen más anchas.
* **cap08, documentos, y cap09, ciclo de mantenimiento** — recompuestas, sin título y con letra mayor.

### Primera impresión, del 22 de diciembre de 2026

**Qué releer:** nada; sólo cambian enlaces, no el texto.

#### Maqueta y producción

* **Todos los capítulos y apéndice del syllabus** — las citas de 80 de las 86 notas al pie
  enlazan a la fuente oficial: la CS-22 Amendment 3 y las Easy Access Rules for Sailplanes de
  EASA, los reglamentos 2018/1976 (Part-SAO y Part-SFCL), 1321/2014 (Part-ML), 748/2012
  (Parte 21) y 2023/1770 en EUR-Lex, el SIB 2019-07R1 de EASA y el AltMoC de AESA. El texto de
  las notas no cambia. Quedan sin enlace la nota de cálculo del cap02 y las del cap13 que citan
  manuales de fabricante (SPEKON, Softie) y la ETSO-C23. Las fuentes admitidas están en
  `tools/fuentes.yml`.

## [1.0.0-rc.1] — 18 de diciembre de 2026

**Qué releer** · Repasa el cap13, su figura, el pósit y las tarjetas Anki
`plegado-y-vida-util`, `ajuste-del-arnes` y `por-que-150-m`. En cap02 revisa
«Carga límite y carga última», el pósit, las dos entradas del glosario y la tarjeta
`carga-limite-y-de-rotura`.

### Corregido

* **cap13, figura y Anki** — se distingue la altura de apertura de la que se pierde
  al salir. El ejemplo de apertura manual coincide con el del Libro 6 y prescinde de
  la cuenta de tres segundos. Se explica qué cinturones soltar y cómo comprobar
  que la anilla queda libre.
* **cap13 y bibliografía** — se explican los límites de masa y velocidad, la vigencia
  del plegado y la vida útil con ejemplos de los manuales de SPEKON y Softie.
  Se retira la afirmación de que un plegado reciente garantiza una apertura más rápida.
* **cap02, glosario y Anki** — el ejemplo de +5,3 g aclara por qué el factor de
  seguridad no da margen para apretar el viraje. La nota explica cuándo se exigen
  los tres segundos de ensayo ([CS 22.305 de EASA](https://www.easa.europa.eu/sites/default/files/dfu/CS-22%20Amendment%202.pdf#page=47)).

### Añadido

* **Registro de cambios** — el repaso compara los catorce pósits con los de la publicación
  anterior de VuelaLibre. La entrada de la primera candidata reúne las correcciones
  que ya incluía y recoge una sola vez el formato del examen en España.

## [1.0.0-rc.0] — 16 de diciembre de 2026

**Qué releer:** **todo el libro**, corregido tras la auditoría de diciembre de 2026: los catorce
capítulos, con el apartado nuevo de las ayudas a la evacuación (cap14); las entradas del glosario
y las tarjetas Anki que se citan abajo, y las figuras rehechas.
Revisa también la bibliografía.

### Corregido

* **Bibliografía** — se añaden el AIP España, el Reglamento (UE) n.º 748/2012 (Parte 21), los
  Reglamentos de Ejecución (UE) 2023/1770 y 2023/1771, la CS-ETSO (ETSO-C23, paracaídas), el Real
  Decreto 141/2026, el Doc 9432 de la OACI y la guía de fraseología de AESA (A-ASA-FRAS-01). Entre
  los anexos OACI más relevantes figuran ahora el 4, el 5 y el 10. La parte común es igual en los
  nueve libros (#89).
* **cap01, cap03, cap05, cap06 y cap11, figuras** — la cabina nombra el anemómetro y pinta el
  compensador en verde; el tren pasa a ser una lámina de configuraciones con «Patín», «Patín de
  punta de ala» y «Rueda de cola fusible», y su pie ya no llama rueda de cola al patín del
  clásico; los flaps señalan sólo los alerones y rotulan los aerofrenos; los diales del FLARM ya
  tienen sentido; el variómetro de energía total tiene la escala simétrica y la sonda «sustituye a
  la toma estática»; el lastre de agua rotula «Válvula cerrada» y «Válvula abierta»; y el pie del
  anemómetro digital se reescribe.
* **cap08, cap09, cap12 y cap14, figuras** — los documentos van en dos columnas, «A bordo» y «En
  el aeródromo», con el CofA y el ARC por separado; el ciclo de mantenimiento dice «CofA» y recoge
  las dos prórrogas del ARC; el sistema eléctrico pone un fusible por equipo y frecuencias de radio
  en banda; el kit de supervivencia lleva PLB, silbato, móvil y batería; y el oxígeno ya no tiene
  rótulos corruptos. En cap14, el pie del mensajero satelital ya no le atribuye los 406 MHz, que
  son de las balizas.
* **cap14, kit de supervivencia** — la lista añade un botiquín de primeros auxilios, que la figura
  ya dibujaba.
* **cap03, cap08, cap09, cap12 y cap14, figuras que seguían en revisión** — se comprueba que el
  tren clásico lleva una rueda de punta de ala. Los documentos añaden a bordo las cartas
  actualizadas y la información sobre señales de interceptación, y en el aeródromo la licencia de
  estación de radio; el manual es de un ASG 29 E y desaparecen las flechas decorativas. El ciclo
  de mantenimiento gira en un solo sentido. El mazo de cables del sistema eléctrico va de la
  batería al tablero. El oxígeno tiene una sola manguera, del regulador al EDS, y del EDS a la
  cánula. Textos alternativos nuevos.
* **cap06, anemómetro y variómetro** — el anemómetro digital sale de revisión sin cambios: el
  rótulo «60 fps» es de su propia pantalla. El variómetro pierde la subesfera con cifras
  corruptas y su escala pasa a ser completa y simétrica, de +10 a −10 m/s.
* **Apéndice del syllabus, examen** — se incorpora el formato de España según el AltMoC
  FOR-EFT-DT01 de AESA, vigente desde el 1 de julio de 2022. Son 12 preguntas en 24 minutos
  por asignatura y 48 en 96 minutos si se combinan las cuatro. Hallazgo SYL-03.
* **Reconocimientos (preliminares)** — la titulación de Pedro Berlinches decía «FES(A)», una
  errata: es «FE(S)», examinador de vuelo de planeador. Común a los nueve libros. Hallazgo ED-02h
  de la auditoría del libro 02.
* **cap14, remisión al libro 02** — «tiempo útil de conciencia», como en el libro 02. Hallazgo
  COH-03 de la auditoría del libro 02.
* **cap02, carga última, Glosario y Anki** — la primera candidata sustituyó «carga de rotura»
  por «carga última» e incorporó el ejemplo de +5,3 g y +7,95 g. La distinción entre carga
  última y rotura se completa en la entrada de `1.0.0-rc.1`.
  En el glosario, el *flutter* ya no aparece sólo «al superar la
  V~NE~»: holguras, masas de equilibrado alteradas o agua en las superficies pueden provocarlo
  por debajo. Hallazgo TEC-01 de la auditoría del libro 08 de diciembre de 2026.
* **cap02 a cap06, figuras** — el diagrama V-n era una lámina de la FAA en millas por hora, con
  límites que no son los de CS-22: lo sustituye el del libro 05, dibujado según CS-22 en km/h, y
  se lleva a «Categorías de diseño». La tabla de cálculo de centrado de cap04 tenía momentos que
  no salían de multiplicar masa por brazo: pasa a ser una tabla del texto con la aritmética
  exacta, el *datum* y los límites. Las figuras del tren (que no muestra ningún mecanismo), de
  los flaps (una flecha de alerón señala el flap) y del variómetro de energía total (esfera
  corrupta y sonda mal rotulada) llevan marca de revisión hasta rehacerlas. Hallazgo TEC-02.
* **cap04, masa y lastre, Glosario y Anki** — la masa máxima de las partes no sustentadoras no es
  la masa sin agua: excluye las alas y es el límite de la unión ala-fuselaje. Las pesas de plomo
  que se ponen según el piloto son **lastre desmontable de centrado**, sujeto en sus anclajes y
  sumado como carga; el **lastre fijo** es permanente y forma parte de la masa en vacío. El
  lastre de cola olvidado retrasa el CG con cualquier piloto, y se añade el carro de cola.
  Hallazgos TEC-03 y PED-02.
* **cap04, pesaje, y Anki** — el repesaje no es costumbre de «muchos programas»: Part-SAO obliga
  a pesar antes de la primera entrada en servicio y de nuevo cuando no se conoce con precisión el
  efecto de una modificación o reparación. El pesaje lo firma personal certificador, y el piloto
  al mando comprueba antes de cada vuelo que masa y CG están en límites. El documento se llama
  informe de masa y centrado. Hallazgo NOR-01.
* **cap06, tomas tapadas, Glosario y Anki** — fuera el «te quedas ciego»: una tabla dice qué
  marca cada instrumento con el pitot o las estáticas tapados. Lo peligroso es la indicación
  falsa, como el anemómetro que marca de más al descender con las estáticas tapadas. Hallazgo
  TEC-04.
* **cap06, anemómetro y equipamiento, y Anki** — el triángulo amarillo es la velocidad **mínima**
  de aproximación recomendada; los arcos se definen a masa máxima, el verde con flaps neutros y
  tren recogido, y los motorizados llevan la línea azul de V~Y~. La tarjeta de los arcos gana el
  arco blanco. Los instrumentos adicionales se exigen también sin horizonte natural, y las luces
  nocturnas, con la linterna independiente, son de SAO.IDE.110. Hallazgo NOR-02.
* **cap07 a cap10, cuerpo, resúmenes y Anki** — lo que el resumen y las tarjetas enseñaban sin
  que el capítulo lo explicara pasa al cuerpo: la carga suelta en cabina (cap07), la inspección
  diaria y el registro de defectos (cap09), y la altura de arranque, el enfriamiento brusco y el
  espejo (cap10). La tarjeta del ARC caducado ya no dice que el seguro «no cubre nada»: no se
  puede volar legalmente y la aseguradora puede negarse a cubrir según la póliza. Hallazgo
  COH-01.
* **cap08, documentos a bordo** — la figura rotula el ARC como certificado de aeronavegabilidad
  y mezcla lo que va a bordo con lo que se queda en el aeródromo: lleva marca de revisión hasta
  rehacerla. Hallazgo TEC-05.
* **cap09, CofA y mantenimiento del piloto-propietario, y Anki** — el CofA es de cada aeronave,
  no del modelo, y no caduca mientras se mantenga la aeronavegabilidad. El apéndice II de
  Part-ML no son ejemplos de tareas: son las exclusiones. Pueden hacer ese mantenimiento también
  los socios designados de un club sin ánimo de lucro, con licencia y sin remuneración, y la
  aeronave no puede ser de un operador comercial ni estar en una DEC. Hallazgo NOR-03.
* **cap10, motor, y Anki** — la altura de arranque se da sobre el terreno (AGL) y la fija el AFM.
  El enfriamiento brusco se explica bien: se evita reduciendo poco a poco y dejando el motor al
  ralentí antes de pararlo, nunca planeando con él parado fuera. La reserva de 30-45 minutos es
  de un TMG que navega a motor, no de un sustentador. Se citan las reglas de Part-SAO sobre
  combustible y baterías (preparación, pasajeros a bordo y control en vuelo), la AVGAS UL91 sin
  plomo y la caída de presión de admisión con hélice de velocidad constante; el rango de
  engelamiento deja de ser excluyente y la tarjeta dice «drenar una muestra». Hallazgo TEC-06.
* **cap11, lastre de agua, y Anki** — el lastre no hace que el planeador pierda menos altura: la
  polar se desplaza a la derecha y hacia abajo, la fineza máxima no cambia y se alcanza más
  deprisa, y el mínimo descenso empeora. El planeador sí está certificado para aterrizar a su
  masa máxima; el agua se tira siempre antes de una toma fuera de campo y en pista según el AFM,
  porque la toma es más rápida y la energía crece con el cuadrado de la masa. Hallazgo TEC-07.
* **cap12, baterías, Glosario y Anki** — la LiFePO4 es la química de litio más estable; lo que
  arde con facilidad son las de litio-ion y polímero de las baterías de propulsión. Una tabla
  compara plomo y LiFePO4: voltajes, la curva plana que deja ciego al voltímetro, el corte
  súbito del BMS, la carga prohibida bajo 0 °C y la sulfatación. La regla de Part-SAO sobre la
  energía en vuelo es de la propulsión, no de la aviónica: se quita del vuelo en nubes y se
  añade un apartado sobre baterías de propulsión. Hallazgo TEC-08.
* **cap13, paracaídas, y Anki** — los 150 m no son una altura «con garantías»: salir y abrir
  suman 150-190 m sin margen, así que el abandono se decide con 250-300 m AGL y 150 m son el
  umbral crítico, como en el libro 06. La secuencia tiene los mismos cinco pasos que el libro
  06, con la cúpula «según el AFM», y la figura pasa a ser la suya. Se añaden un recuadro de
  normativa (Part-SAO no obliga en general a llevar paracaídas; ETSO-C23), la línea estática y
  su anclaje rojo, y la inspección antes de volar. Hallazgo TEC-09.
* **cap12 y cap14, figuras** — el esquema eléctrico dibuja un cortocircuito en cada
  instrumento, el comunicador SPOT X no es una baliza de 406 MHz y la figura del EDS tiene
  rótulos ilegibles: llevan marca de revisión hasta rehacerlas. El texto separa las balizas de
  406 MHz de los mensajeros satelitales comerciales. Hallazgo TEC-05.
* **cap05, cap07, cap08 y cap09, normativa, Glosario y Anki** — el mando de cúpula que también
  la abre, cuando hacen falta dos para desprenderla, es blanco con banda roja, y la norma fija
  con qué mano se manejan la suelta, los aerofrenos y el compensador. El PCC es obligatorio
  cuando lo piden el AFM o el club, y EASA lo recomienda siempre. En los documentos: lo que
  exigen los Estados sobrevolados, el formato electrónico, los originales en 24 horas, el
  certificado de ruido sólo si se expidió, «en el aeródromo o lugar de operación», lo que lleva
  un alumno en travesía solo, y el diario de a bordo separado de los registros de
  mantenimiento. En Part-ML: quién emite el ARC, los 90 y 30 días de margen, que el
  mantenimiento del piloto-propietario no rompe la prórroga, la tolerancia del programa mínimo,
  quién firma el CRS (con licencia Part-66 de categoría L) y cuándo obliga un SB. Hallazgo
  NOR-04.
* **Glosario, cap07, cap11 y cap12, precisiones técnicas, y Anki** — los aerofrenos tipo
  Schempp-Hirth salen casi siempre sólo por el extradós. El cintado reduce la resistencia en
  todo el rango, más a alta velocidad. El lastre se llena a baja presión (los tanques aguantan
  0,20 bar), con termómetro exterior y sólo con los aditivos del AFM; ante un vaciado
  asimétrico, primero se cierran las válvulas, y al vaciar las alas se vacía también la cola.
  Fusible principal junto a la batería y uno por equipo; los disyuntores no son por el
  arranque; un fusible se cambia con el equipo apagado y por otro del mismo amperaje; cuenta de
  consumo y efecto de −20 °C en el cuerpo. Hallazgo TEC-10.
* **cap03, tren que no sale, y Anki** — antes de la carga g, el AFM, el pestillo, las
  obstrucciones y la V~LO~; la carga g, sólo si el AFM no la prohíbe; si el tren no bloca abajo,
  recogerlo del todo; y la toma sobre hierba con arneses ceñidos y sin freno de rueda. Queda
  pendiente la validación de un instructor (#91). Hallazgo PED-01.
* **cap03, cap05, cap07 y Glosario, resumen y cuerpo** — fuera «y tu cojín» y «pueden
  calentarse» (el disco disipa mejor el calor); la prueba del freno, la inspección de varillas y
  cables y la lectura de la figura del conector L'Hotellier, con sus alternativas, pasan al
  cuerpo; el PCC abarca todas las superficies, también con conexiones automáticas. El lastre de
  cola olvidado es peligroso con cualquier piloto. Hallazgo PED-02.
* **cap01, cap06, cap09, cap11 y cap14, figuras secundarias** — la cabina numerada, el
  anemómetro digital, la foto del FLARM, el ciclo de mantenimiento, las palancas del lastre y el
  equipo de supervivencia llevan marca de revisión con lo que hay que corregir. Hallazgo PED-03.
* **Todas las figuras, citas** — cada figura se cita en el párrafo que la explica; el
  compartimentado del lastre se explica junto a su figura. Las tarjetas usan V<sub>NE</sub> y
  °C. Hallazgo COH-02.

### Añadido

* **cap02, contenidos del programa, y Anki** — los cinco esfuerzos de la estructura, las ráfagas
  de cálculo de CS-22 y el factor de carga reducido con aerofrenos fuera (+3,5 g / −1,5 g).
  Hallazgo SYL-02 de la auditoría del libro 08 de diciembre de 2026.
* **cap03, contenidos del programa, y Anki** — ruedas y neumáticos (presión marcada en el
  planeador, marca de deslizamiento, inspección de cubierta y llanta), el bloqueo sobrecentrado
  del tren retráctil, el avisador y la V~LO~. Hallazgo SYL-02.
* **cap06, contenidos del programa, y Anki** — cómo trabaja cada instrumento de presión, la radio
  de 8,33 kHz con 121,5 MHz, el transpondedor (1.030/1.090 MHz, Modo S, TMZ), los límites del
  FLARM y el desvío admisible de la brújula. Hallazgo SYL-02.
* **cap10, contenidos del programa, y Anki** — qué licencia exige un TMG o el autolanzamiento,
  la puesta en bandera de la hélice, la bancada, el cortafuegos, el centro de gravedad y el par
  de cabeceo del mástil, y la refrigeración, la lubricación y el mando de mezcla. Hallazgo SYL-02.
* **cap14, ayudas a la evacuación, Glosario y Anki** — el capítulo no trataba el epígrafe 8.14
  del programa. Sección nueva al principio: la cúpula que se desprende limpia y el gancho Röger,
  los asideros de 200 daN, el NOAH, la salida con el planeador volcado y el paracaídas de toda
  la aeronave. El glosario gana «Gancho Röger» y «NOAH». Hallazgo SYL-01.
* **cap05, flaps y aerofrenos, Glosario y Anki** — los flaps no son sólo de los veleros de
  rendimiento: algunos de escuela, como el Blaník, y muchos motoveleros los llevan para
  aterrizar. Con los aerofrenos fuera, la velocidad de pérdida sube un poco. Hallazgo ED-01.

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
* **Glosario, «Compensador»** — toma la definición del libro 05: superficie de control secundaria
  que alivia la presión sobre la palanca y se reajusta en cada cambio de régimen. La anterior
  describía el mecanismo (muelles o pestaña, mando verde), que sigue explicado en el cap05. El
  rótulo pasa a «Compensador (*trim*)», con el término inglés en cursiva como en el 05.

### Maqueta y producción

* **Glosario** — las entradas van en sangría francesa: el término arranca en el margen y el resto de
  la entrada se sangra.
* **Todas las figuras** — todas llevan descripción para lectores de pantalla (`fig-alt`), y los
  pies, sin punto final. Se retiran del repositorio las imágenes sin uso
  (`08-cap05-sistema-mandos.jpg`, `08-cap06-panel-pitot.jpg`) y las sustituidas. Hallazgos ED-01
  y COH-02.
* **cap02, cap12 y cap14, cifras** — `1 g`, `+5,3 g`, `15 g`, `3.000 h`, `121,5 MHz` y `−20 °C`,
  con su espacio, su coma decimal y su signo menos; «el planeador» donde decía «el avión». El
  título del apéndice lleva raya y mayúscula. Hallazgo ED-01.
* **Redacción del libro** — repaso de la prosa capítulo a capítulo, sin cambiar contenido. Las
  referencias de artículo pasan a notas al pie. Capítulo 1: la cita de CS-22 de la suelta
  automática, a nota; extranjerismos en cursiva y no en negrita. Capítulo 2: el recuadro de
  normativa sin códigos en el texto, la entrada sin paréntesis anidados y comillas españolas.
  Capítulo 3: comillas españolas y menos énfasis en la regla del tren y en los frenos.
  Capítulo 4: las obligaciones de pesaje de Part-SAO, en lista; siglas en redonda y extranjerismos
  en cursiva. Capítulo 5: el recuadro del código de colores, en tres párrafos y sin la cita en el
  resumen; «compensador» en vez de *trim* en los tipos. Capítulo 6: los tres casos de
  instrumentos adicionales, en lista; comillas españolas, la VNE sin mayúsculas inglesas y los
  títulos de los otros libros como en su portada. Capítulo 7: *rigging* en cursiva, el orden de
  las alas remite al AFM y el paso 3 del PCC sin «no solo… sino». Capítulo 8: el recuadro de
  normativa, con la excepción de los vuelos locales en párrafo propio; sin paréntesis anidados en
  las velocidades del AFM; «masa» en vez de «peso», y el resumen sin la cita y con «el planeador».
  Capítulo 9: en listas las condiciones de la prórroga del ARC, las exclusiones del
  piloto-propietario y quién decide aplazar un defecto; el emisor del ARC en dos frases; el título
  de AD y SB ya no llama obligatorios a los boletines; el resumen sin la cita. Capítulo 10: el
  combustible suficiente, en dos párrafos; «dos tiempos» y «cuatro tiempos» con letra, comillas
  españolas y «mástil» también en el resumen. Capítulo 11: comillas españolas, *water ballast* en
  cursiva y «una sola ala». Capítulo 12: el recuadro de la fijación de la batería, con CS 22.561 en
  notas y sin códigos en el texto ni en el resumen; la entrada no repite la frase de la apertura.
  Capítulo 13: títulos de sección sin frases hechas, *bail-out* y *rigger* en cursiva y los
  intervalos con «a». Capítulo 14: el recuadro del oxígeno, con SAO.OP.150 y su AMC1 en notas y
  sin códigos en el texto ni en el resumen; siglas en redonda y su desarrollo inglés en cursiva.
  Glosario: términos ingleses en cursiva en los rótulos propios del libro y unidades con espacio
  en el factor de carga. Apéndice: los títulos ingleses del syllabus en cursiva, como en los
  capítulos, y la frase final más llana.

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

**Qué releer:** nada. El texto no cambia respecto a la `0.9.7`.

### Maqueta y producción

* **Reconocimientos** — Pedro Berlinches, Luís Ferreira, Encarnación Novillo-Fertrell, Carlos Bravo y Sergi Pujol aparecen ya con su ✓ de validación técnica en este libro.
* **Estado editorial** — los candidatos de versión dejan de salir como «En revisión» y pasan a «Candidato de versión» en la marca de agua, la portadilla y el aviso del EPUB. La nota dice que la revisión técnica por los instructores está completada.

## [0.9.7] — 2 de octubre de 2026

**Qué releer:** **Glosario, entrada «Lastre (ballast)»**, que es nueva, el **epígrafe** y el **cap09, Programa Mínimo de Inspección**. En cap04 sólo cambia el término inglés entre paréntesis. Además, **cap08** (ARC y seguro), **cap09** (prórroga del ARC, ML.A.902), **cap14** (AMC del oxígeno, cita de SAO.OP.150, regla «oxígeno y desciende» y límite de la cánula), la **licencia** de los preliminares y la **Bibliografía**.

### Añadido

* **Glosario, «Lastre (ballast)»** — entrada genérica junto a «Lastre de agua» y «Lastre de cola»: la masa que se añade para ajustar el peso o el centrado, fija o desechable, y que la placa de limitaciones y el Manual de Vuelo regulan. El PDF enlaza con ella la primera aparición de «lastre» en cap04, cap06, cap11 y el apéndice del syllabus.

### Corregido

* **cap14, oxígeno** — tres derivados de la auditoría del libro 02 del 1 de octubre de 2026. La cita
  de SAO.OP.150 pasa al texto literal español del Reglamento de Ejecución (UE) 2018/1976. La regla
  «oxígeno al 100 % y desciende» pasa a «oxígeno y desciende», como en el libro 02, porque el 100 %
  es un ajuste de los reguladores de mascarilla, no de la cánula ni del EDS. Y se añade que la
  cánula sólo sirve hasta unos 18.000 ft: por encima hace falta mascarilla.
* **Bibliografía, SERA y Real Decreto 1180/2018** — la entrada de SERA decía que «en España se aplica
  mediante el Real Decreto 552/2014». SERA es un reglamento de la UE y se aplica directamente, sin
  transposición; y el RD 552/2014 está derogado desde el 11 de noviembre de 2018 por el Real Decreto
  1180/2018, que es quien lo desarrolla hoy. Se corrige la entrada y se añade una para el RD
  1180/2018. Hallazgo NOR-02 de la auditoría del libro 01.
* **cap09, Programa Mínimo de Inspección (ML.A.302), y su tarjeta Anki** — el suelo «anual o cada 100 h, lo que antes se cumpla» se aplicaba a todos los planeadores. El MIP de Part-ML exige a los planeadores y planeadores motorizados una inspección anual, sin límite de horas; el de 100 h sólo se añade en el motovelero de turismo (TMG). Se corrige en el texto, el post-it y la tarjeta.
* **Epígrafe** — la cita atribuida a Saint-Exupéry («La máquina no es el fin, es el instrumento. El fin es el ser humano liberado por ella.») no aparece así en *Tierra de hombres*: su segunda frase no tiene fuente. Se sustituye por una frase documentada de la misma obra (1939), la de la máquina que no aparta al hombre de los grandes problemas de la naturaleza.
* **cap04, entradilla y objetivos del capítulo** — el término inglés *ballast* acompaña al primer «lastre» y a la viñeta «La gestión del lastre (ballast)». Propuesto en el issue #44.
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
* **cap08, ARC y seguro** — «sin ARC en vigor, el seguro no cubre nada» pasa a «la aseguradora
  puede negarse a cubrirte o repetir contra ti, según la póliza». Hallazgo NOR-14 de la auditoría
  del libro 01.
* **cap09 y su tarjeta Anki, prórroga del ARC** — la prórroga está en ML.A.902, no en ML.A.901, y
  sus condiciones no son un «entorno controlado» (término de la antigua Part-M), sino que la misma
  CAMO o CAO haya gestionado la aeronavegabilidad sin interrupción desde que se expidió el ARC.
  Hallazgo PED-05 de la auditoría del libro 01.
* **cap14, AMC1 SAO.OP.150** — el umbral de 10.000 ft es un medio aceptable de cumplimiento
  («debería»), no una obligación del reglamento. Hallazgo NOR-10 de la auditoría del libro 01.
* **cap08, entradilla** — «ni el seguro ni el certificado de aeronavegabilidad te cubren» daba el
  seguro por perdido de forma automática, como el resumen corregido antes; pasa a «no se vuela, y el
  seguro puede dejar de cubrirte». Hallazgo NOR-14 de la auditoría del libro 01.

## [0.9.6] — 23 de septiembre de 2026

**Qué releer:** **cap01 completo y Glosario, entradas «Cúpula», «Gancho de remolque», «Gelcoat», «Larguero» y «Poliuretano».** Se corrigen varias reglas demasiado generales sobre estructura, acabados, salida de emergencia y ganchos. La imagen de cabina se conserva, pero ahora queda claro que su numeración pertenece solo a la configuración dibujada.

### Corregido

* **cap01, materiales y acabados** — la fibra de carbono deja de compararse de forma absoluta con el acero; madera, tela y aluminio ganan indicios concretos para la inspección; y el cuidado del gelcoat o la pintura pasa a depender del manual, sin pesos, plazos ni productos universales.
* **cap01, larguero** — ya no se le atribuyen todas las cargas de flexión ni se declara irrecuperable cualquier ala dañada. Un daño real o sospechado deja el planeador fuera de servicio hasta su evaluación.
* **cap01, cúpula** — la salida de emergencia se explica como un procedimiento propio de cada modelo. La figura de cabina no se retira: su pie y el texto inmediato advierten de que los mandos 16 y 3 no forman una secuencia general.
* **cap01, ganchos de lanzamiento** — el AFM y las placas pasan a ser la regla principal. La pareja Tost E 85/G 88 queda como configuración habitual, y la exigencia de *back-release* se vincula al gancho autorizado para torno.
* **Glosario y mazo Anki de cap01** — adoptan las mismas condiciones y eliminan las formulaciones antiguas.

### Documentación

* **Bibliografía** — añade CS-22 Amendment 3, el manual de estructuras de la FAA, el catálogo Tost 2026-3 y la explicación del larguero publicada por Alexander Schleicher.

## [0.9.5] — 7 de agosto de 2026

**Qué releer:** **cap06, arcos de colores del anemómetro y figura del FLARM; cap07 y cap11, ubicación de dos figuras; cap08 y cap09, la sigla del certificado de aeronavegabilidad; cap13, primer párrafo.** En cap06 se añade el arco blanco, que faltaba. En cap07 la figura de los conectores pasa junto al tipo manual que ilustra, con su referencia `@fig` y un pie que ya no compara los dos tipos. En cap11 se adelanta a la descripción del sistema. En cap13 se matiza que «la mayoría» de los paracaídas de planeador son de apertura manual.

### Añadido

* **cap06, «Los arcos de colores del anemómetro» y su post-it** — el **arco blanco**, que no estaba descrito: rango de uso de las posiciones positivas de flap, de 1,1 V~S0~ a la V~FE~, superpuesto a la parte baja del arco verde. Se advierte de que las posiciones negativas, las de correr entre térmicas (capítulo 5), quedan fuera del arco y su límite sale de la placa de limitaciones y del Manual de Vuelo, no de la esfera. Los arcos se reordenan como en la esfera, de despacio a deprisa —blanco, verde, amarillo, roja—, en el apartado y en el post-it, y el triángulo amarillo pasa a párrafo aparte: es una marca suelta, no un arco.

### Corregido

* **cap06, figura de la unidad FLARM** (`#fig-08-cap06-4-2-ver-y-evitar`) — el rótulo «encima» quedaba pegado al círculo de las once del anillo de direcciones, de modo que el LED rojo parecía ser el suyo. El pie dice que el tráfico está **abajo** a las once, así que la figura contradecía al texto justo en lo que venía a explicar. Ahora «encima» lleva su propio testigo, apagado, separado del anillo.
* **cap08 y cap09, sigla del certificado de aeronavegabilidad** — cuatro apariciones de `CoA` pasan a `CofA`, la forma que la 0.9.1 ya fijó en el glosario y que usa el libro 01. Una de ellas era el **título** del apartado de cap09 («El CofA y el ARC: la "ITV" del cielo»), que se contradecía con el párrafo de cierre del propio apartado y con el post-it, escritos ya en la forma nueva.

### Maqueta y producción

* **cap06, arcos del anemómetro** — cada arco se compone sobre el color que describe, con tinta que contraste (envoltorios `arco-*` nuevos: `arcos.typ` en el PDF, CSS en el EPUB, desenvueltos en el Markdown para RAG). El CSS del paquete web vive en vuelalibre.net y va en su propio commit.
* **Apéndice del syllabus, «Ponte a prueba»** — el enlace pasa de `/tests/` a `/examenes/`; el PDF añade un QR hacia la misma página. No cambia lo que se estudia.

## [0.9.1] — 2 de agosto de 2026

**Qué releer:** **Glosario, entradas «Hipoxia», «V~RA~» y el certificado de aeronavegabilidad; cap05, encabezado de aerofrenos.** El certificado pasa de `CoA` a `CofA`, como en el libro 01, para no publicarse dos veces en el manual completo. Los aerofrenos se rotulan `airbrakes` y no `spoilers`, con el porqué en el glosario.

### Cambiado

* **Glosario, entradas «Hipoxia» y «V~RA~»** — «Hipoxia» gana los cuatro tipos del libro 02 sobre la redacción que ya tenía. «V~RA~» adopta la del libro 05: dice qué arco empieza y cuál acaba en esa marca, y que V~RA~ y V~A~ suelen andar próximas. Se pierde la remisión al «Libro 5, capítulo 5», que en el manual completo no tenía sentido.
* **Glosario, rótulos de `AD`, `AFM`, `CS-22`, `ELT` y `Part-ML`** — adoptan la forma completa del libro 01. Cuatro de ellos sólo llevaban el inglés o nada.
* **Glosario, entrada «Aerofrenos», y encabezado de cap05** — pasan de `(spoilers)` a `(airbrakes)`. La definición explica ahora por qué: el spoiler estropea la sustentación desde el extradós, mientras que los aerofrenos de planeador salen por arriba y por abajo y añaden además resistencia. El contenido del apartado no cambia.
* **Glosario, rótulos de `Carga alar`, `Lastre de agua`, `Lastre de cola` y `Transpondedor`** — misma forma que en los libros 06, 07 y 09.
* **Glosario, rótulos de `CG` y `PLB`** — añaden el desarrollo español o inglés que les faltaba. `FES` se deja como está: es el nombre comercial de un sistema.

### Corregido

* **Glosario, entrada del certificado de aeronavegabilidad** — pasa de `CoA` a `CofA`, la sigla que usa el libro 01 con la misma definición palabra por palabra. Con dos siglas distintas, el glosario del manual completo publicaba el mismo certificado dos veces.

### Maqueta y producción

* **Glosario** — `L’Hotellier` iba detrás de `LiFePO4`. Ninguna definición cambia.
## [0.9.0] — 1 de agosto de 2026

**Qué releer:** **cap01, gancho de remolque CG; cap05, aerofrenos, flaps y compensador; cap06, anemómetro, variómetro de energía total y FLARM; cap07, conectores L'Hotellier; cap10, motor retráctil; cap11, lastre de agua; cap14, comunicador satelital, sistema EDS y kit de supervivencia.** Se incorporan nuevas ilustraciones y esquemas en español, se ajustan dimensiones y pies de figura.

### Añadido

* **cap01** — figura del gancho de remolque de centro de gravedad (CG) (`#fig-08-cap01-planeador`) e imagen de cabina.
* **cap05** — figuras explicativas de aerofrenos extendidos (`#fig-08-cap05-8-5-3-1-el-aerofreno`), flaps (`#fig-08-cap05-8-5-3-2-flaps`) y compensador (`#fig-08-cap05-8-5-3-2-el-compensador-trim-tab-en-ingle`).
* **cap06** — figuras de anemómetro ADI2 (`#fig-08-cap06-8-6-4-2-anemometro`), sistema de variómetro de energía total (`#fig-08-cap06-un-sistema-de-variometro-de-energia-tota`) y unidad FLARM en cabina (`#fig-08-cap06-4-2-ver-y-evitar`).
* **cap14** — figuras de comunicador bidireccional vía satélite (`#fig-08-cap14-1-11-2-equipos-de-emergencia-a-bordo`) y sistema EDS de demanda de pulso electrónico (`#fig-08-cap14-sistema-de-demanda-de-pulso-electronico`).

### Cambiado

* **cap07** — actualización del pie de foto de la figura de conectores de mandos (`#fig-08-cap07-conectores-mandos`) especificando el orificio para el pin de seguridad.
* **cap10** — reubicación y actualización del pie de foto de la figura de motor retráctil (`#fig-08-cap10-motor-retractil`).
* **cap11** — actualización del pie de foto de la figura de manijas del sistema de lastre de agua (`#fig-08-cap11-lastre-agua`).
* **cap14** — ajuste de escala/ancho (`width="45%"`) en la figura del kit de supervivencia (`#fig-08-cap14-equipo-supervivencia`).

## [0.8.9] — 29 de julio de 2026

### Maqueta y producción

* **Glosario** — las tres velocidades V de las entradas de flutter y V~RA~ se escriben ya con subíndice (`V~NE~`, `V~A~`), como las componen CS-22 y 14 CFR §1.2 y como estaban en el resto de la colección. No cambia ningún dato.

## [0.8.8] — 28 de julio de 2026

**Qué releer:** **cap05, código de colores de la cabina** (el apartado del cuerpo y la viñeta del resumen). Los colores no cambian; cambia su rango: pasan de costumbre a requisito.

### Corregido

* **cap05** — el código de colores **no es «casi universal»: es normativo**. Lo fija **CS 22.780 «Colour marking and arrangement of cockpit controls»** con una tabla (suelta de remolque **amarillo**, aerofrenos **azul**, compensador **verde**, apertura de cúpula **blanco**, suelta de cúpula **rojo**), y **CS 22.1555(b)** obliga a marcar los mandos conforme a ella. La misma tabla **reserva** el amarillo y el rojo —«other controls [...] but **not yellow, red**»—, que es lo que permite al piloto fiarse del color a la primera. Presentarlo como una costumbre extendida invitaba a dudar de un dato que está certificado. Verificado contra CS-22 Amdt 3 (ED Decision 2021/013/R).

## [0.8.7] — 27 de julio de 2026

**Qué releer:** **cap04, pesaje y documentación.** Se retira una atribución concluyente sobre el formato del examen. El contenido técnico no cambia.

### Cambiado

* **cap04** — la remisión al ejemplo de masa y centrado del Libro 7 deja de presentarlo como ejemplo de examen.

### Maqueta y producción

* **Maquetación Typst** — corrección del solapamiento en páginas de parte, ajuste de la marca de agua «En revisión» y ordenación del índice alfabético sin tildes.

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

**Qué releer:** **Preliminares, página de licencia.** Cambia el aviso de estado editorial. El temario no cambia.

### Maqueta y producción

* **Marca de agua** — «CREANDO ILUSTRACIONES» se compone ahora en dos líneas para evitar que la palabra se rompa.
* **Licencia** — el aviso de «Creando ilustraciones» añade «NO HA SIDO REVISADO» para dejar claro que el texto aún no ha pasado revisión técnica.

## [0.8.4] — 18 de julio de 2026

**Qué releer:** **Preliminares, página de licencia.** El temario no cambia.

### Cambiado

* **Licencia** — la mención institucional pasa de «avalado por AESA» a «temarios validados por
  AESA», siguiendo la formulación indicada por AESA.

## [0.8.3] — 18 de julio de 2026

**Qué releer:** **Glosario:** 9 definiciones alineadas con el libro 1. **Preliminares, página de licencia.** Normalizadas las remisiones a otros libros en `cap04`, `cap06`, `cap09` y `cap11`. El temario no cambia.

### Cambiado

* **cap04**, **cap06**, **cap09**, **cap11** — referencias a otros libros: se completa el título donde antes solo aparecía el número.
* **Glosario** — 9 definiciones (AD, AFM, ARC, CoA, CS-22, ELT, Part-ML, SB, TMG) normalizadas con el glosario canónico del libro 1; retiradas las etiquetas `(Mencionado en: ...)`.
* **Licencia** — el libro pasa a **CC BY-SA 4.0**: mantiene atribución y añade la
  obligación de compartir las adaptaciones bajo la misma licencia o una compatible.

## [0.8.2] — 17 de julio de 2026

**Qué releer:** **Los títulos de capítulo tocados y el epígrafe.** El cuerpo del temario no cambia ni
una línea; los dos se comprueban de un vistazo.

Los títulos de capítulo se comían el paréntesis en inglés que trae el syllabus. El syllabus es la
raíz del proyecto y el título copia su entrada; sólo se le aplica la norma española de mayúsculas y
los términos ingleses van en cursiva. El CI lo comprueba ahora en los 76 capítulos de la colección.

### Cambiado

* **Título del libro** — recupera su nombre completo, «Conocimientos Generales de la Aeronave,
  Estructura, Sistemas y Equipo de Emergencia», que es lo que dicen su cubierta, su apéndice y
  el AMC1 SFCL.130 (*aircraft general knowledge, airframe and systems and emergency
  equipment*). El `title:` se comía media asignatura.
* **Títulos de `cap01`, `cap11`, `cap12` y `cap14`** — «Estructura (*airframe*)», «Sistemas de
  lastre con agua (*water ballast systems*)», «Baterías (rendimiento y limitaciones
  operativas)» y «Equipo de evacuación de emergencia (*emergency bail-out aid*)».
* **Epígrafe** — el libro abre ahora con una cita propia, de Antoine de Saint-Exupéry,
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
  (`08-aeronave-sistemas-0.8.1-260716.pdf`), para identificarlos sin abrirlos.
* **Cada libro se publica también como un solo Markdown** (`make rag`, a
  `build/rag/08-aeronave-sistemas-0.8.1-260716.md`), para cargarlo como fuente en un asistente de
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
* Estado editorial: **Creando ilustraciones**, deducido de la versión 0.8.2.
* El texto está completo; faltan ilustraciones. La marca de agua lo advierte en cada página.

## [0.8.1] — 16 de julio de 2026

Versión base del registro. Lo anterior a esta fecha no está detallado entrada por entrada: el libro
se escribió antes de que existiera este fichero.

**Qué releer:** **Nada todavía.** El libro aún no ha entrado en revisión técnica (estado: Creando ilustraciones). Este registro empieza a contar desde aquí.

### Estado en esta versión

* 14 capítulos y 3 apéndices, entre ellos el glosario y la bibliografía.
* Estado editorial: **Creando ilustraciones**, deducido de la versión 0.8.1.
* El texto está completo; faltan ilustraciones. La marca de agua lo advierte en cada página.
