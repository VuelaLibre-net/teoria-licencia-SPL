# Registro de cambios — 05. Principios de Vuelo

**Si estudiaste con la publicación anterior**

De la edición `1.0-rc.11` de [VuelaLibre](https://vuelalibre.net/libros/principios-vuelo/)
(21 de noviembre de 2026) a la `1.0.0-rc.2`.

* **Barrena (cap. 6).** En la salida estándar, **con los alerones centrados**, pisa a fondo el
  pedal contrario y adelanta progresivamente la palanca. **Centra los pedales al cesar la
  autorrotación**, aunque sigas virando. La altura perdida no es fija (no des por buenos
  50–100 m por vuelta): depende del planeador, del centrado y del desarrollo de la
  barrena, y sigues perdiendo altura al recoger.
* **Picado en espiral (cap. 7).** Si estás tirando, **afloja, nivela las alas y recoge**
  con suavidad y sin demora. Si la velocidad se acerca a la V<sub>NE</sub>, los aerofrenos
  sirven para frenarla: en muchos planeadores pueden abrirse del todo hasta la
  V<sub>NE</sub>. Sácalos poco a poco y lo justo. Tanto en barrena como en espiral,
  **prevalece el manual de vuelo de tu planeador**.
* **Velocidad de maniobra (cap. 5).** El resumen la llamaba «segura» en turbulencia.
  La velocidad máxima en aire turbulento es la **V<sub>RA</sub>**, donde termina el arco
  verde. La **V<sub>A</sub>** de cálculo baja al volar más ligero. La pérdida del ala al
  tirar de la palanca no protege al timón de dirección.
* **Carga límite (cap. 5).** El ala puede flexionarse y debe recuperar su forma al
  descargarla. Si superas la carga límite, puedes dañar la estructura sin que se rompa.
* **Lastre de agua (cap. 2).** Con agua alcanzas la misma fineza máxima a mayor velocidad.
  Vacía el lastre antes de aterrizar salvo que el manual de vuelo permita otra cosa.

**Examen en España** · El apéndice incorpora el formato del [AltMoC de AESA](https://www.seguridadaerea.gob.es/sites/default/files/FOR-EFT-DT01_Alternative_Means_of_Compliance_Theoretical_knowledge_examination_for_SPL_BPL.pdf#page=6).
Son **12 preguntas en 24 minutos** y apruebas con **9 aciertos**. Si se agrupan las asignaturas
05 a 08, son **48 preguntas en 96 minutos**; cada asignatura se aprueba por separado.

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

**Qué releer:** cuatro figuras: los vórtices de punta de ala (cap01), la polar con viento de cara
(cap02), el hilo de lana (cap04) y la espiral con su pie (cap07). El texto de los capítulos no cambia.

#### Figuras

* **cap01, vórtices de punta de ala** — en el intradós, el aire de alta presión va hacia las puntas;
  iba hacia el fuselaje. La sustentación total es perpendicular al viento relativo medio.
* **cap02, polar con viento de cara** — el eje de velocidad es regular; el tramo de 0 a 40 km/h
  llevaba otro paso. La tangente en calma acompaña a la de viento de cara, para compararlas. El
  punto de contacto está calculado.
* **cap04, hilo de lana** — hay una sola bola y se mueve al lado contrario del hilo. La figura tenía
  además otra siempre centrada.
* **cap07, espiral** — las viñetas del error llevan un marco rojo en lugar de un aspa, y el pie lo
  dice así.

#### Maqueta y producción

* **Todos los capítulos** — las 16 figuras estrenan estilo, con fondo blanco y dibujo plano. Son
  vectoriales, así que se ven nítidas a cualquier tamaño y pesan menos.
* **cap01, efecto suelo** — se quitan la matrícula, el modelo y «amortiguación del aire», que el libro
  no usa.
* **cap02, curva polar** — mismos puntos, los que lee el ejercicio 2.1. Los rótulos van en horizontal.
* **cap03, estabilidad dinámica** — un color por caso y los ejes rotulados.
* **cap03, diedro** — el ángulo se acota con un arco desde la horizontal.
* **cap04, guiñada adversa** — el texto alternativo describía un alabeo a la izquierda; el dibujo es a
  la derecha.

### Primera impresión, del 22 de diciembre de 2026

**Qué releer:** en cap06, los pasos 1 y 2 de la salida de barrena y su resumen; en cap07, el
recuadro «¿Y los aerofrenos?» y el resumen. Repasa también la entrada «Barrena» del glosario y las
tarjetas `salida-de-barrena` y `aerofrenos-en-espiral`.

#### Corregido

* **cap06, glosario y Anki** — la salida de barrena empieza por el pedal contrario a fondo, con
  los alerones centrados desde el principio; el paso 2 añade que no intentes levantar el ala con
  ellos. Afecta a los pasos, al resumen, a la entrada «Barrena» del glosario y a la tarjeta
  `salida-de-barrena`. Cambio técnico (#124, punto 05-2).
* **cap06, figura de la salida de barrena** — pasa de cinco viñetas a cuatro. Las dos primeras se
  funden en «Alerones centrados y pedal izquierdo a fondo», como en el paso 1 del texto. La figura
  deja de estar marcada para corregir.
* **cap07 y Anki** — se recuperan los aerofrenos en la salida de la espiral. Muchos planeadores
  los admiten abiertos del todo hasta la V<sub>NE</sub>; se usan poco a poco y lo justo, dentro
  del límite del modelo, y con ellos fuera baja la carga de cálculo. Afecta al recuadro
  «¿Y los aerofrenos?», al resumen y a la tarjeta `aerofrenos-en-espiral` (#124, punto 05-3).

#### Maqueta y producción

* **cap03, cap05, cap06, cap07 y apéndice del syllabus** — las citas de las 28 notas al pie
  enlazan a la fuente: la CS-22 Amendment 3 y las Easy Access Rules for Sailplanes de EASA, el
  Reglamento 2018/1976 (Part-SAO) en EUR-Lex, el AltMoC de AESA y el capítulo 10 del
  *Instructor Manual* de la BGA. El texto de las notas no cambia.
* **Bibliografía** — el enlace al capítulo 10 del *Instructor Manual* de la BGA daba 404: la BGA
  ya no sirve el PDF desde esa dirección. Ahora lleva a la página del capítulo, que enlaza al PDF.
* **cap01, figura de los vórtices de punta de ala** — se corrige el rótulo «Sustentación vertical», mal
  escrito y superpuesto al perfil.

## [1.0.0-rc.1] — 18 de diciembre de 2026

**Qué releer:** en cap05, el diagrama V-n y la velocidad de maniobra. En cap06, la
recuperación de la pérdida y la salida de barrena. En cap07, la tabla, la figura, la
salida de la espiral y el ejercicio 7.1. Repasa también los tres resúmenes y sus
correspondientes entradas del glosario y tarjetas Anki.

### Corregido

* **cap05, carga límite y carga última** — el resumen decía que la estructura «no se
  deforma». El ejemplo de las alas al entrar en una térmica explica qué es la deformación
  elástica. Se precisa cuándo se exigen los tres segundos en el ensayo de carga última,
  según [CS 22.305](https://www.easa.europa.eu/sites/default/files/dfu/CS-22%20Amendment%203.pdf#page=34).
* **cap05, velocidad de maniobra** — el ejemplo a 140 y 200 km/h explica cuándo puede
  sobrecargarse el ala al tirar de la palanca. Se distingue la velocidad que se obtiene
  del diagrama de la que fija el manual de vuelo, que puede ser menor.
* **cap06, pérdida y barrena** — se distingue la caída de un ala de la barrena desarrollada.
  La salida estándar sigue el [AMC 22.221 de EASA](https://www.easa.europa.eu/sites/default/files/dfu/CS-22%20Amendment%203.pdf#page=32).
  El texto y el pie de la figura aclaran el sentido del pedal. Los límites de vueltas
  de los ensayos se explican por configuración, incluida la salida tras la primera vuelta.
  Un recuadro de seguridad recuerda que prevalece el manual de vuelo del planeador
  concreto y que la salida de barrena se practica con un instructor.
* **cap07, picado en espiral** — se explica por qué tirar de la palanca cierra el viraje.
  Las aspas rojas de las viñetas 4 a 9 señalan el error del piloto y sus consecuencias
  para evitar que se confundan con la maniobra de salida. La salida sigue la secuencia de la
  [BGA](https://members.gliding.co.uk/wp-content/uploads/sites/3/2025/10/10-SPINS-SPIRAL-DIVES-PENd-with-spin-recovery-revision.pdf#page=3).
  Un recuadro recuerda que prevalece el manual de vuelo del planeador y recomienda
  practicar con un instructor cómo reconocer la espiral y cómo salir de ella.
  Se retira la apertura de aerofrenos como último paso y se ilustra el margen de carga
  con el ejemplo del cap05. El ejercicio 7.1 plantea el paso de barrena a espiral.
* **Glosario y Anki** — se corrigen las entradas del diagrama V-n y la velocidad de
  maniobra. Las tarjetas distinguen el daño de la rotura y aclaran por qué la pérdida
  del ala no protege frente a cualquier movimiento de los mandos. Se actualizan también
  las explicaciones de pérdida, barrena y espiral.

### Añadido

* **Anki, cap07** — dos tarjetas nuevas para repasar cuándo centrar los pedales al pasar
  de barrena a espiral y qué tener en cuenta antes de abrir los aerofrenos.
* **Registro de cambios** — al principio se resumen los puntos que conviene repasar si
  estudiaste con la publicación anterior de VuelaLibre.

## [1.0.0-rc.0] — 16 de diciembre de 2026

**Qué releer:** **todo el libro**, corregido tras la auditoría de diciembre de 2026: los siete
capítulos, con los apartados nuevos del perfil alar (cap01) y de los ejes y mandos (cap04), el
diagrama V-n y los factores de carga (cap05) y la salida de barrena (cap06); las entradas del
glosario y las tarjetas Anki que se citan abajo, y las figuras rehechas.
Revisa también *Flutter* y *Velocidad de mejor planeo* en el glosario y la bibliografía.

### Corregido

* **Glosario, *Flutter*** — decía que aparece «al superar la V~NE~». Toma la definición del Libro 8:
  la V~NE~ se fija con margen frente a él, pero las holguras en los mandos, las masas de equilibrado
  alteradas o el agua en las superficies de control pueden provocarlo por debajo de ella.
* **Glosario, *Velocidad de mejor planeo*** — la sigla V~G~ no aparecía en el cuerpo. La entrada
  lleva ahora también la notación de cap02, V~max\ planeo~, y el nombre de velocidad de máximo
  planeo.
* **Bibliografía** — se añaden el AIP España, el Reglamento (UE) n.º 748/2012 (Parte 21), los
  Reglamentos de Ejecución (UE) 2023/1770 y 2023/1771, la CS-ETSO (ETSO-C23, paracaídas), el Real
  Decreto 141/2026, el Doc 9432 de la OACI y la guía de fraseología de AESA (A-ASA-FRAS-01). Entre
  los anexos OACI más relevantes figuran ahora el 4, el 5 y el 10. La parte común es igual en los
  nueve libros (#89).
* **cap01 y cap02, figuras** — se sustituyen cuatro figuras de la auditoría de diciembre de 2026:
  el efecto suelo (líneas de corriente de delante hacia atrás y alturas medidas con la envergadura,
  h > b fuera y h < b dentro; TEC-01), la curva polar (rótulos separados del eje), la capa límite
  (pérdida con un ángulo de ataque elevado) y los torbellinos de punta de ala (*downwash* rotulado
  y viento relativo en el panel 2; TEC-10).
* **cap01, cap02, cap03 y cap06, figuras que seguían en revisión** — la capa límite se rehace: la
  capa laminar señala el extradós limpio, se dibuja la zona de transición, una nota sustituye al
  mosquito y se añaden los perfiles de velocidad. Los torbellinos pierden el rótulo suelto
  «Presión atmosférica». La polar con viento de cara rotula «Viento de cara (40 km/h)» y su eje
  llega al 6,0. El efecto veleta, que mostraba un despegue con viento cruzado, pasa a un esquema en
  planta del planeador en vuelo con el CG, la fuerza sobre la deriva, su brazo y el momento
  restaurador. La salida de barrena tiene una acción por viñeta, en el orden del texto y con el
  pedal neutralizado antes de la recogida. Textos alternativos nuevos.
* **cap07, figura del picado en espiral** — no comparaba la espiral con la barrena, como decía su
  pie, sino que mostraba cómo se agrava una espiral al tirar sin nivelar. Ahora el pie dice eso y
  la cita y la figura pasan a «El peligro mortal del instinto»; el diagnóstico por el anemómetro
  se queda sin figura. Los rótulos dicen «fallo estructural» y «g», y el alabeo no cambia de lado.
* **Apéndice del syllabus, examen** — se incorpora el formato de España según el AltMoC
  FOR-EFT-DT01 de AESA, vigente desde el 1 de julio de 2022. Son 12 preguntas en 24 minutos
  por asignatura y 48 en 96 minutos si se combinan las cuatro. Hallazgo ED-02.
* **cap01, alargamiento y *winglets*** — el párrafo anunciaba «dos razones» de que un planeador
  planee tan distinto de una avioneta y luego atribuía parte de la diferencia a los perfiles
  laminares. Ahora presenta el alargamiento y los *winglets* como los dos recursos del diseño
  contra la resistencia inducida.
* **Reconocimientos (preliminares)** — la titulación de Pedro Berlinches decía «FES(A)», una
  errata: es «FE(S)», examinador de vuelo de planeador. Común a los nueve libros. Hallazgo ED-02h
  de la auditoría del libro 02.
* **Glosario, presentación** — decía que las entradas van «organizadas según el programa de
  formación»; van en orden alfabético. Hallazgo PED-11 de la auditoría del libro 03.
* **cap04, coordinación de pie y mano, y Anki** — decía que el pedal corrige la guiñada adversa
  «sin derrapar». La guiñada adversa sin pedal suficiente produce un resbale, no un derrape: ahora
  dice «sin resbalar: en vuelo coordinado». Hallazgo TEC-04 de la auditoría de diciembre de 2026.
* **cap05 y Glosario, un tercio del recorrido de los mandos cerca de la V~NE~, y Anki** — se citaba
  CS 22.1585(o)(2), que no existe con ese contenido. Ahora el recuadro es de Normativa: no superar
  las limitaciones del Manual de Vuelo (SAO.GEN.130(d)(6)); la estructura se calcula para un tercio
  de la deflexión a la V~D~ (AMC 22.423, CS 22.441(b) y 22.455(b)), y el modelo de AFM de EASA lo
  escribe junto a la V~NE~ (CS 22.1583(a)(1) y AMC 22.1581). Hallazgo NOR-01 de la auditoría de diciembre de 2026.
* **cap05 y Glosario, diagrama V-n y factores de carga, y Anki** — los factores de CS 22.337 se
  daban como límites del planeador; son mínimos de certificación con aerofrenos cerrados. Se añaden
  el límite con aerofrenos extendidos (+3,5 g, CS 22.345(a)) y con flaps de aterrizaje (+4,0 g), la
  carga última (1,5 veces la límite, CS 22.303 y 22.305) y las ráfagas de cálculo (15 m/s a V~B~ y
  7,5 m/s a V~D~). La V~A~ se calcula a masa máxima y baja con el planeador ligero; frente a la
  turbulencia, la referencia es la V~RA~. Hallazgo NOR-02 de la auditoría de diciembre de 2026.
* **cap02, figura del factor de carga** — la curva no era n = 1/cos φ: daba 2 g a unos 54° y 4 g a
  70°. Figura nueva dibujada por código, con los puntos de 30°, 45°, 60° y 75° y el aumento de la
  velocidad de pérdida. El texto da la fórmula y su condición: viraje coordinado y estabilizado.
  Hallazgo TEC-02 de la auditoría de diciembre de 2026.
* **cap05, figura del diagrama V-n** — era la del *Glider Flying Handbook*, en mph, con erratas del
  original y una «V~G~» que chocaba con la del glosario. Figura nueva dibujada por código: planeador
  de ejemplo de categoría utilitaria según CS-22, en km/h, con V~S1~, V~A~, V~B~ = V~RA~, V~NE~ y
  V~D~ y las líneas de ráfaga. Pie nuevo. Hallazgo TEC-05 de la auditoría de diciembre de 2026.
* **cap06, salida de barrena, y Glosario y Anki** — el orden empezaba por el pedal. Ahora sigue el
  de AMC 22.221: alerones al centro, pedal contrario a fondo, palanca adelante hasta que cese la
  rotación, pedal al centro y recogida; antes, ralentí si hay motor, aerofrenos cerrados y flaps
  recogidos. El texto cita por fin la figura de la secuencia. Hallazgos TEC-06 y TEC-09 de la auditoría de diciembre de 2026.
* **cap06, fase de recuperación de la barrena** — se añade el requisito de CS 22.221: salir en no
  más de una vuelta adicional (vuelta y media si el planeador no está autorizado para barrenas).
  Hallazgo TEC-09 de la auditoría de diciembre de 2026.
* **cap07, pie de la figura de espiral y barrena** — atribuía el diagnóstico al altímetro, que baja
  igual en las dos; es el anemómetro. Hallazgo TEC-07 de la auditoría de diciembre de 2026.
* **cap07, salida del picado en espiral** — el aviso de no sacar los aerofrenos de golpe se apoya en
  su límite: +3,5 g con aerofrenos extendidos (CS 22.345(a)). Hallazgo TEC-09 de la auditoría de diciembre de 2026.
* **cap07, resumen y Anki** — decía que la espiral se pierde «de noche»; el planeador no vuela de
  noche. Quedan las nubes y la bruma densa. Hallazgo COH-02 de la auditoría de diciembre de 2026.
* **cap02, remisión al Libro 7** — remitía a su capítulo 2; la velocidad de crucero está en el
  capítulo 1. Hallazgo COH-02 de la auditoría de diciembre de 2026.
* **cap02, lastre de agua, y Anki** — decía que el lastre mejora la fineza máxima; la desplaza a más
  velocidad sin cambiarla (la polar se mueve a la derecha y hacia abajo). El vaciado antes de
  aterrizar, según el AFM. Hallazgos COH-02 y TEC-11 de la auditoría de diciembre de 2026.
* **cap06, caída del morro en la pérdida** — se explica: al ceder el ala, el centro de presiones
  queda detrás del CG y el morro baja. Hallazgo COH-02 de la auditoría de diciembre de 2026.
* **cap02, fineza del ASK 21** — daba un valor de planeador de competición; el ASK 21 ronda 34:1.
  Hallazgo TEC-11 de la auditoría de diciembre de 2026.
* **cap03, fugoide y tendencia espiral, y Glosario y Anki** — el glosario decía «bien amortiguado» y
  el capítulo, «débil»: el fugoide se amortigua poco, menos cuanto más fino es el planeador, pero
  es tan lento que se corrige sin esfuerzo. La tendencia espiral se desarrolla «en menos de un
  minuto, a menudo en unas decenas de segundos». Hallazgos COH-01 y TEC-11 de la auditoría de diciembre de 2026.
* **Glosario, Bernoulli y Sustentación** — sumaban Bernoulli y Newton como dos fuerzas. Son dos
  descripciones del mismo fenómeno, como dice el capítulo 1. Hallazgo COH-01 de la auditoría de diciembre de 2026.
* **cap01, cap03 y Glosario, centro de presiones y estabilidad longitudinal** — daba a entender que
  el CG delante del CP basta para la estabilidad. El ala sola es inestable en cabeceo; estabiliza
  el estabilizador horizontal, y el CG debe ir por delante del punto neutro (límite trasero del
  AFM). Hallazgo TEC-08 de la auditoría de diciembre de 2026.

### Añadido

* **cap04, figura de la coordinación en viraje** — llega del libro 06, donde ilustraba un resbale
  que no era el suyo: derrape, viraje coordinado y resbale vistos desde arriba, con el hilo de lana,
  la bola y los mandos. Se rehace en un viraje a la izquierda y corrige sólo con el pedal, como el
  texto: «pisa el pedal del lado de la bola».
* **cap01, el perfil alar y el ángulo de ataque** — apartado nuevo con figura dibujada por código:
  borde de ataque y de salida, cuerda, línea media, extradós, intradós, viento relativo y ángulo de
  ataque; la fórmula de la sustentación (L = ½ ρ V² S C~L~) y la curva C~L~–α hasta el ángulo
  crítico, con tarjetas Anki. Hallazgos PED-01 y SYL-01 de la auditoría de diciembre de 2026.
* **cap04, los tres ejes y los tres mandos** — apartado nuevo con una tabla de efectos primarios y
  secundarios de cada mando y remisión al Libro 8, capítulo 5, con tarjetas Anki. Hallazgo PED-01
  de la auditoría de diciembre de 2026.
* **cap02, fuerzas en el planeo, radio de viraje y velocidad de pérdida en viraje** — la
  descomposición del peso en el planeo (tan γ = D/L), el radio de viraje (r = V²/(g tan φ)) y
  V~S,n~ = V~S~ √n, con tarjetas Anki. Hallazgos PED-02 y SYL-01 de la auditoría de diciembre de 2026.
* **Ejercicios resueltos** — leer la polar (cap02), la pérdida en viraje (cap02), leer el diagrama
  V-n (cap05) y distinguir barrena y espiral por el anemómetro (cap07). Hallazgo PED-02 de la
  auditoría de diciembre de 2026.
* **cap03, corto periodo, ala alta o media y punto neutro** — los tres modos dinámicos, el efecto
  de la posición del ala en la estabilidad lateral y el punto neutro. Hallazgos SYL-01 y TEC-08 de
  la auditoría de diciembre de 2026.
* **cap05, marcas del anemómetro y turbulencia** — remisión al Libro 8, capítulo 6, para las marcas;
  V~NE~ no mayor que el 90 % de V~DF~; la placa de V~NE~ con la altitud (CS 22.1545); y una regla de
  oro: en turbulencia fuerte, no pasar de la V~RA~. Hallazgos NOR-02 y SYL-01 de la auditoría de diciembre de 2026.
* **cap06, qué mueve la velocidad de pérdida** — masa, factor de carga, flaps, aerofrenos y
  suciedad o hielo en el borde de ataque, con tarjeta Anki. Hallazgo SYL-01 de la auditoría de diciembre de 2026.
* **Glosario, entradas nuevas** — Alargamiento, Coeficiente de sustentación y Punto neutro.
  Hallazgos PED-01 y TEC-08 de la auditoría de diciembre de 2026.
* **Bibliografía, CS-22** — la entrada de CS-22 Amendment 3, que el libro cita a menudo. Hallazgo
  ED-01 de la auditoría de diciembre de 2026.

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
* **Figuras por rehacer: marca «EN REVISIÓN» y nota en el pie** — ocho figuras con errores llevan
  la marca y su pie termina con *(CORREGIR: …)*: el efecto suelo (cap01), con el flujo hacia delante
  y la altura medida con la cuerda; la capa límite (cap01) y los torbellinos de punta de ala (cap01),
  con rótulos que apuntan a otro sitio; las dos polares (cap02), con rótulos montados o calcados del
  inglés; el efecto veleta (cap03), que dibuja un despegue con viento cruzado; la salida de barrena
  (cap06), sin la palanca adelante ni el pedal al centro; y la comparación de espiral y barrena
  (cap07), que no compara. Se activa el filtro `figura-corregir.lua`. El pie del diedro (cap03) se
  ajusta para no prometer lo que la figura no muestra. Hallazgos TEC-01, TEC-03, TEC-06, TEC-07 y
  TEC-10 de la auditoría de diciembre de 2026; issue #90.
* **cap05, reorganizado** — carga límite y última, mínimos de CS-22 en lista, aerofrenos y flaps,
  ráfagas, V~A~ y masa, y un apartado propio para la trampa del factor de carga y la pérdida, con
  remisión al capítulo 2 en lugar de repetir el bloque de 60° y 2 g. Hallazgo PED-02 de la auditoría de diciembre de 2026.
* **cap06, pérdida acelerada** — se abrevia y remite al capítulo 2. Hallazgo PED-02 de la auditoría de diciembre de 2026.
* **Resúmenes (post-it) de los siete capítulos** — recogen las fórmulas, los límites y los órdenes
  nuevos. Hallazgos varios de la auditoría de diciembre de 2026.
* **Léxico y grafía** — «planeador» por «avión» donde se hablaba del planeador; «avión ligero de
  aviación general» por «avión de turismo»; «velocidad de pérdida» por «velocidad de mínima
  sustentación»; «factor de carga» por «fuerzas G»; «centro de gravedad» en minúscula; Reglamento
  de Ejecución (UE) 2018/1976 con su nombre completo; grados con «°», espacio antes de «%» y
  cursiva en los términos ingleses (*stall*, *drag*, *winglets*, *downwash*, *trim*). Hallazgos
  ED-02 y PED-03 de la auditoría de diciembre de 2026.
* **Apéndice del syllabus** — título «Syllabus oficial EASA — Principios de Vuelo» y términos
  ingleses en cursiva. Hallazgo ED-02 de la auditoría de diciembre de 2026.

### Maqueta y producción

* **Glosario** — las entradas van en sangría francesa: el término arranca en el margen y el resto de
  la entrada se sangra.
* **Redacción de los siete capítulos, la introducción y el glosario** — frases más directas sin
  cambiar datos, cifras ni criterios: menos gerundios encadenados y fórmulas infladas; «frenos
  aerodinámicos» pasa a «aerofrenos», también en Anki; en el glosario, «1 g» y «41 %» con espacio.
* **Texto alternativo de las figuras** — todas llevan `fig-alt` para el EPUB y la web. Hallazgo
  ED-02 de la auditoría de diciembre de 2026.
* **Figuras por código** — `tools/figuras/05_principios_vuelo.py` dibuja el perfil alar, el factor
  de carga y el diagrama V-n en español e inglés, y cada figura que se rehace tiene ficha en
  `05-principios-vuelo/prompts/`.
* **Fórmulas en el Markdown para RAG y en el audio** — las fórmulas nuevas (½, ρ, γ, φ, tan) salen
  como texto legible y no como TeX, y el CI vigila esas macros.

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
