# Auditoría del libro 02: *Factores Humanos*

**Libro:** 02. Factores Humanos  
**Fuente:** `02-factores-humanos/`: `cap01…cap04-*.qmd`, `licencia.qmd`, `dedicatoria.qmd`, `epigrafe.qmd`, `reconocimientos.qmd`, `introduccion.qmd`, `apendice-syllabus-oficial-easa---factores-humanos.qmd`, `glosario.qmd`, `bibliografia.qmd`, `colofon.qmd`, `contracubierta.qmd`  
**Versión:** `1.0-rc.17` (`02-factores-humanos/_quarto.yml:6`), más los cambios registrados en `[En curso]` de `CHANGELOG-02.md` (nota sobre la marca ✓ en `reconocimientos.qmd`, ediciones y Anexo 3 en `bibliografia.qmd`)  
**Estado editorial:** Candidato de versión (`make estados`)  
**Fecha:** 2026-12-11  
**Modalidad:** completa (pedagógica, editorial y de rigor técnico/normativo sobre todo el libro)  
**Base de comparación:** `main` en `49e2b32`  
**Diff revisado:** no aplica; la modalidad es completa. Informes y registros previos conciliados: `recursos/auditorias/informe-auditoria-libro-02-factores-humanos-2026-10-01.md` y `recursos/auditorias/seguimiento-libro-02.md` (última actualización: 20-11-2026)  
**Verificación externa:** completa en normativa europea y nacional vigente a 2026-12-11 (Reglamento (UE) 2018/1976 Part-SAO/Part-SFCL, Reglamento (UE) n.º 1178/2011 Part-MED consolidado a 2026-04-30 y AMC/GM Part-MED Issue 2 + Amdt 1 2025, SERA consolidado a 2025-05-01, Reglamento (UE) 376/2014, Ley 209/1964, EASA *Easy Access Rules for Sailplanes* y *Annual Safety Review* 2019/2025, OACI Doc 8984 y Doc 9683, FAA PHAK 2023, AIM cap. 8, AC 61-107B, AC 90-48E y folletos CAMI, y manual Mountain High EDS-2G), con las limitaciones declaradas en «Alcance y límites». Varios puntos clínicos, de psicología aeronáutica y de técnica de vuelo de onda siguen clasificados como `requiere experto`.

**Derivados revisados:**
- mazos Anki `tools/anki/mazos/02-factores-humanos/cap01…cap04.yml` (tarjetas vivas);
- las 15 figuras de `02-factores-humanos/imagenes/` (inspección visual directa, tras la renovación de 14 de ellas en `1.0-rc.15`) y sus fichas de `02-factores-humanos/prompts/`;
- la edición inglesa `en/02-human-performance/`, rastreada como derivado de propagación y no auditada como traducción;
- capítulos de otros libros de la colección (`01`, `03`, `06`, `07`, `08`) que tratan la misma materia o remiten al libro 02.

---

## Resumen ejecutivo

El libro 02 ofrece un manual de factores humanos genuinamente adaptado al piloto de planeador (SPL) y notablemente más sólido que en la auditoría de octubre de 2026. Tras las correcciones aplicadas en `1.0-rc.14`, `1.0-rc.15` y `[En curso]`, todos los errores de severidad alta de aquella revisión —la jerarquía de Maslow, el orden de DECIDE, la doctrina de «oxígeno primero» ante la duda entre hipoxia e hiperventilación, el límite de la cánula a 18.000 ft, la distinción entre norma vinculante y AMC en alcohol y oxígeno, la visión del color con certificado médico LAPL, la vigilancia hacia el lado del viraje, y los errores de las figuras IMSAFE y TUC— han sido resueltos o encauzados, y se han incorporado el gas disuelto (ley de Henry, buceo y donación de sangre) y una bibliografía específica de factores humanos y medicina aeronáutica. Además, 12 de las 15 figuras —incluyendo SHELL, queso suizo, Maslow, IMSAFE, escaneo visual, cinetosis, Yerkes-Dodson, memoria, DECIDE, visión de túnel y pulsioxímetro— alcanzan ya un nivel gráfico muy alto y coherente con el texto.

Esta auditoría independiente no detecta **ningún hallazgo bloqueante**, pero sí **7 hallazgos de severidad alta** —entre ellos dos imprecisiones normativas sobre el equipo portátil de oxígeno y el médico de cabecera en España, dos carencias pedagógicas clave para planeadores VFR, dos defectos introducidos al regenerar figuras con IA en octubre y un paquete de desajustes en derivados— que conviene resolver antes de cerrar la versión `1.0`:

- **Normativa y rigor técnico (3 altas confirmadas en fuente primaria o inspección cuantitativa):**
  1. En `cap04` (`SAO.IDE.115`), el recuadro *Normativa* exige sin matices que todo equipo de oxígeno «debe estar aprobado» conforme a `CS 22.1441` y `CS 22.1449`, confundiendo especificaciones de certificación de equipos **instalados permanentemente** con equipos **portátiles** (`SAO.IDE.100(a)(3)` y `GM1 SAO.IDE.100(a)(3)` eximen de aprobación Parte 21 a los equipos portátiles) (`NOR-01`).
  2. En `cap02` (`MED.A.020`) y su tarjeta Anki se indica que, con certificado médico LAPL, se puede consultar tras una baja o cirugía al **médico de cabecera (GMP)** que lo firmó, omitiendo que `MED.A.040 b) 3)` supedita el GMP a autorización nacional y que **en España AESA no ha habilitado a los GMP** (sólo son válidos un AME o un AeMC) (`NOR-02`).
  3. El nuevo gráfico `02-cap04-hipoxia-tiempo-conciencia.png` —generado con IA en octubre en vez de por código como prescribía su ficha— carece de escala real en ambos ejes (la barra de «30 min o más» mide ~1,5× la de «5 a 10 min» y ~6× la de «30 a 60 s», y saltos de 2.000, 3.000 y 5.000 ft ocupan la misma altura), deformando visualmente la caída exponencial del TUC (`TEC-01`).
- **Pedagogía específica de planeadores (2 altas):**
  4. En `cap02` (recuadro, post-it y Anki), la recomendación ante desorientación espacial de «confiar ciegamente en los instrumentos (anemómetro, hilo de lana, bola y horizonte artificial)» omite que la mayoría de los planeadores de club **no llevan horizonte artificial**, que la SPL básica **no habilita para vuelo en nube** (`SFCL.215`) y que la defensa primaria en VFR es evitar entrar en IMC y recuperar el horizonte sin caer en espiral picada (`PED-01`).
  5. En `cap02` («Técnicas de escaneo visual»), se habla de «barridos visuales» sin explicar las dos limitaciones fisiológicas críticas del ojo en *See and Avoid*: el escaneo por **fijaciones breves de ~10° durante al menos 1 s** (el ojo no enfoca en barrido continuo) y la **miopía de campo vacío** (*empty-field myopia*) (`PED-02`).
- **Coherencia y derivados (2 altas):**
  6. La nueva figura `02-cap01-cadena-error.jpg` contradice visualmente su propia secuencia: el error activo es «perno principal sin asegurar», pero el checklist inferior marca con un **check verde `✓` «Pernos de las alas asegurados»** antes de mostrar «Vuelo rechazado» (`COH-01`).
  7. Desfase sustantivo en derivados: `glosario.qmd:60` (y su espejo inglés) sigue atribuyendo la hipoxia histotóxica a «medicamentos» frente a la corrección de `cap04:36`; los contenidos añadidos sobre **ley de Henry, buceo y donación de sangre (24 h)** no llegaron ni a los post-it (`cap02`, `cap04`) ni a los mazos Anki; y `cap03.yml` carece de tarjetas sobre los **6 pasos de DECIDE**, el modelo **3P** y los **antídotos** de las cinco actitudes peligrosas, igual que `cap01` (post-it y Anki) omite el **queso suizo** y la distinción **error/violación** (`COH-02`).

A ello se suman hallazgos medios de rigor normativo y fisiológico (matiz comercial de `MED.A.030 c) 4)`, `AMC14/AMC11 MED.B.095` y `≤ 0,2 g/l` en post-it/Anki; mecanismo de la hiperventilación divergente entre `cap02` y `cap04` y uso impropio de *black out* para el golpe de calor; ausencia de un bloque breve de aceleraciones `+Gz/−Gz` en `cap02`; instrucción poco realista sobre llevar el pulsioxímetro en el índice durante todo el vuelo), redundancias entre `cap02`, `cap03` y `cap04` junto a la ausencia de micro-casos prácticos en `cap03`, la nueva figura `02-cap04-cianosis.jpg` (semifotográfica y con el piloto sonriendo con la cúpula abierta en vuelo), mezcla persistente de trato de *tú* y *usted* (incluso dentro de la misma frase) y desajustes menores de glosario, tipografía y actualización a la *Annual Safety Review 2025*.

| Dimensión | Veredicto | Motivo breve |
| --- | --- | --- |
| Calidad pedagógica | requiere correcciones | Excelente adaptación al vuelo a vela, pero con 2 altas operacionales/pedagógicas (`PED-01` desorientación/horizonte artificial en SPL; `PED-02` fijaciones cortas de 10° y miopía de campo vacío), redundancias `cap02`/`cap03`/`cap04` y falta de micro-casos en `cap03`. |
| Calidad editorial | requiere correcciones | Buena maqueta, 15/15 figuras citadas con `@fig-` y trazabilidad muy mejorada; penalizan la mezcla sistemática de *tú* y *usted* en `cap01`/`cap02`/`cap04` (`ED-01`), los defectos de tres figuras nuevas (`cap01`, `cap04`) y detalles menores de notación (`%`, subíndices, comillas). |
| Fiabilidad técnica y normativa | requiere correcciones *(incompleta en puntos abiertos de experto)* | 3 altas confirmadas (`NOR-01` equipos portátiles vs. CS-22, `NOR-02` GMP no habilitado en España, `TEC-01` gráfico TUC sin escala real) y divergencia fisiológica `cap02`/`cap04` en hiperventilación. Siguen abiertas las consultas de médico aeronáutico, FI(S) de onda y especialista en factores humanos. |
| Cobertura del syllabus | correcto con mejoras | Los 4 epígrafes de `AMC1 SFCL.130` y el formato de examen (`AMC1 SFCL.135`) están cubiertos. Conviene incorporar un bloque breve de aceleraciones (`+Gz/−Gz`) en `cap02` (`SYL-01`) y las limitaciones visuales de escaneo (`PED-02`). |
| Coherencia y derivados | requiere correcciones | Contradicción visual en `02-cap01-cadena-error.jpg` (`COH-01`), `glosario.qmd:60` desfasado respecto a `cap04:36`, lagunas en post-it y mazos Anki (`COH-02`), término huérfano `VFR` y siglas sin entrada en glosario, y polaridad rota del post-it IMSAFE en el Libro 06 (`COH-03`). |

**Recomendación editorial:** **`apto con correcciones`.** No hay bloqueantes ni necesidad de reescribir la estructura del libro; con las correcciones de prioridad 1 y 2 —y las respuestas a las preguntas abiertas de especialistas— quedaría listo para cerrar la versión `1.0`.

### Veredicto por capítulo

| Cap. | Título | Peor hallazgo | Recomendación |
| --- | --- | --- | --- |
| 01 | Factores humanos: conceptos básicos | alta (`COH-01`, `COH-02`) | apto con correcciones |
| 02 | Fisiología aeronáutica básica y mantenimiento de salud | alta (`NOR-02`, `PED-01`, `PED-02`, `COH-02`) | apto con correcciones |
| 03 | Psicología aeronáutica básica | alta (`COH-02`); media (`PED-03`) | apto con correcciones |
| 04 | Uso de oxígeno | alta (`NOR-01`, `TEC-01`, `COH-02`) | apto con correcciones |
| — | Glosario | alta (`COH-02`); media (`COH-03`) | apto con correcciones |
| — | Apéndice del syllabus | ninguno | apto |
| — | Bibliografía y preliminares | baja (`ED-02g`, `ED-02h`) | apto con mejoras |

---

## Hallazgos

Los hallazgos se ordenan por severidad y, dentro de ella, por capítulo de aparición. Los defectos menores de edición, tipografía y actualización se agrupan en una tabla compacta al final de la sección.

### Bloqueante

Ninguno.

---

### Alta

#### [COH-01] Contradicción visual en la nueva figura `02-cap01-cadena-error.jpg` (`cap01`): casilla verde `✓` en el perno sin asegurar

**Categoría:** coherencia  
**Dimensiones afectadas:** coherencia, pedagogía  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `02-factores-humanos/imagenes/02-cap01-cadena-error.jpg`, citada en `02-factores-humanos/cap01-factores-humanos-conceptos-basicos.qmd:83`

> ![Romper un eslabón de la cadena del error salva el vuelo.](imagenes/02-cap01-cadena-error.jpg){#fig-02-cap01-cadena-error}

**Problema:** La figura regenerada el 9 de octubre de 2026 muestra correctamente el eslabón de error activo («Error activo: perno principal sin asegurar») cortado por unas tenazas, con una flecha verde hacia «La lista de chequeo lo detecta». Sin embargo, el recuadro inferior del *checklist* muestra una **casilla marcada en verde con un visto (`✓`) junto a «Pernos de las alas asegurados»**, seguida inmediatamente de una flecha hacia «Vuelo rechazado». Una casilla marcada con `✓` verde significa comprobación superada (pernos asegurados), contradiciendo visualmente el error activo que se pretende detectar.

**Impacto:** El lector recibe un mensaje visual contradictorio justo en el punto que explica cómo funciona una lista de verificación como barrera defensiva.

**Evidencia:** Inspección visual directa de `02-factores-humanos/imagenes/02-cap01-cadena-error.jpg` (generada el 2026-10-09, issue #60) realizada el 2026-12-11.

**Propuesta:** Sustituir el check verde `✓` por una marca de alerta o fallo (`✗` en rojo o casilla vacía con aviso «¡Sin asegurar!») y rotular el cuadro final como «Despegue detenido / fallo corregido» o «Vuelo rechazado». Actualizar la copia en `en/02-human-performance/imagenes/02-cap01-cadena-error.jpg`.

**Derivados afectados:** figura `02-cap01-cadena-error.jpg`, ficha `prompts/02-cap01-cadena-error.prompt.md`, edición inglesa `en/02-human-performance/imagenes/02-cap01-cadena-error.jpg`.

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-02.md`.

---

#### [NOR-02] Consulta al médico de cabecera (`GMP`) en `cap02` sin advertir que España no habilita a los GMP (`MED.A.020`, `MED.A.040 b) 3)`)

**Categoría:** normativa  
**Dimensiones afectadas:** normativa, coherencia  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `02-factores-humanos/cap02-fisiologia-aeronautica-basica-y-mantenimiento-de-salud.qmd:10`; `tools/anki/mazos/02-factores-humanos/cap02.yml:30`

> Además, antes de volver a volar hay que consultar con un Médico Examinador Aéreo (AME) —o, con certificado LAPL, también con el médico de cabecera (GMP) que lo firmó— tras una operación quirúrgica o un procedimiento médico invasivo, al empezar a tomar medicación de forma regular, tras una lesión o una enfermedad importantes que incapaciten para volar, en caso de embarazo, tras un ingreso hospitalario o al necesitar lentes correctoras por primera vez. El médico decide si el piloto vuelve a ser apto (**MED.A.020**, *Decrease in medical fitness*).

**Problema:** Aunque `MED.A.020 c) 2)` menciona al GMP que firmó el certificado médico LAPL, **`MED.A.040 b) 3)` condiciona expresamente la intervención del GMP a que «así lo autorice la legislación nacional del Estado miembro»**. En España, AESA **no ha habilitado a los médicos de cabecera (GMP)** para expedir, revalidar ni evaluar certificados médicos LAPL; únicamente pueden hacerlo un **AME** (Médico Examinador Aéreo) o un **AeMC** (Centro Médico Aeronáutico, que además el recuadro omite mencionar). Tanto `cap02:10` como `cap02.yml:30` presentan la opción del médico de cabecera sin esa reserva territorial.

**Impacto:** Un alumno o piloto SPL en España que sufra una intervención quirúrgica, hospitalización o inicie medicación crónica puede acudir a su médico de familia creyendo que basta su visto bueno para volver a volar, incumpliendo `MED.A.020` ante AESA.

**Evidencia:** Reglamento (UE) n.º 1178/2011, texto consolidado a `30.04.2026` (`02011R1178`, pp. 222–223 y 225), Anexo IV (Part-MED), `MED.A.020 c) 2)` y `MED.A.040 b) 3)`: *«los certificados médicos para licencias LAPL serán expedidos por un AMC [AeMC] o AME. También podrán ser expedidos por un GMP cuando así lo autorice la legislación nacional del Estado miembro de la autoridad expedidora de licencias a la que se hubiera solicitado el certificado médico»*. Criterio oficial de AESA sobre certificados médicos LAPL en España (sólo AeMC o AME autorizados). Consultado el 2026-12-11 en `recursos/fuentes/ue/reg-1178-2011-aircrew-part-med-consol-2026-04-30.pdf` y web oficial de AESA.

**Propuesta:** Precisar en `cap02:10` y `cap02.yml:30`: *«...hay que consultar con un Médico Examinador Aéreo (AME) o un Centro Médico Aeronáutico (AeMC) —en los Estados miembros donde la legislación nacional lo autoriza, con certificado LAPL también puede hacerlo el médico de cabecera (GMP) que lo firmó; en España no están habilitados—...»*.

**Derivados afectados:** Anki (`tools/anki/mazos/02-factores-humanos/cap02.yml:30`), glosario (añadir `AeMC` y `GMP`), edición inglesa (`en/02-human-performance/cap02-basic-aviation-physiology-and-health-maintenance.qmd:15`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-02.md` y validar con `make anki`.

---

#### [PED-02] Escaneo visual incompleto en `cap02`: ausencia de fijaciones cortas por sectores (~10°) y de miopía de campo vacío

**Categoría:** pedagógica  
**Dimensiones afectadas:** pedagogía, técnica, seguridad  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `02-factores-humanos/cap02-fisiologia-aeronautica-basica-y-mantenimiento-de-salud.qmd:49-56`

> L54: 2. Realice barridos visuales estructurados por sectores, desde atrás por la izquierda hasta atrás por la derecha —más allá de las **9** y de las **3**—, y también por encima.

**Problema:** El apartado «Técnicas de escaneo visual» instruye a hacer «barridos visuales estructurados por sectores» sin explicar dos mecanismos fisiológicos esenciales que determinan si realmente se detecta otro planeador en vuelo visual (*See and Avoid*):
1. **Fijaciones cortas sector a sector (~10°, ≥ 1 s cada sector):** sólo la fóvea (centro de la retina) tiene agudeza suficiente para detectar un tráfico lejano, y durante el movimiento continuo de los ojos (movimientos sacádicos) la percepción queda prácticamente suprimida. «Barrer» el cielo sin detener la mirada sector a sector hace invisible otro planeador blanco en trayectoria de colisión.
2. **Miopía de campo vacío (*empty-field myopia*) y tiempo de acomodación (1–2 s):** al mirar un cielo despejado sin contrastes ni texturas, el ojo en reposo tiende a enfocar a pocos metros por delante de la cabina, reduciendo la detección de tráficos lejanos; además, pasar la vista del panel al cielo exige 1–2 segundos de reacomodación visual (significativos dentro de los 12,5 s de reacción citados en `cap02:64`).

**Impacto:** El alumno SPL memoriza el método del reloj como un barrido continuo de izquierda a derecha, adquiriendo un hábito de vigilancia ineficaz precisamente en el entorno de mayor riesgo de colisión en vuelo a vela (térmicas compartidas, laderas y cielos azules sin referencia).

**Evidencia:** FAA *Aeronautical Information Manual (AIM)*, `8-1-6 c)` (consultado el 2026-12-11 en `recursos/fuentes/faa/faa-aim-cap8-seccion1-2026-10-01.html`): *«Effective scanning is accomplished with a series of short, regularly spaced eye movements that bring successive areas of the sky into the central visual field. Each movement should not exceed 10 degrees, and each area should be observed for at least 1 second to enable detection.»* FAA `AC 90-48E` (20-10-2022), secciones `8.1.4` (*Accommodation and Refocusing*, 1–2 s) y `8.1.5` (*Empty-Field Myopia*), en `recursos/fuentes/faa/faa-ac-90-48e-ver-y-evitar-2022.pdf`.

**Propuesta:** Añadir en `cap02:54` (o como paso 2 revisado y un párrafo breve a continuación) que el escaneo no es un barrido continuo, sino **pausas breves de al menos 1 segundo en sectores de unos 10°**, y explicar la **miopía de campo vacío** con su antídoto operativo (reenfocar periódicamente en el horizonte, una nube lejana o un relieve antes de escanear). Incorporar una tarjeta en `cap02.yml`.

**Derivados afectados:** Anki (`cap02.yml`), glosario (opcional: *miopía de campo vacío*), edición inglesa (`en/02-human-performance/cap02-basic-aviation-physiology-and-health-maintenance.qmd:54-60`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-02.md`.

---

#### [PED-01] Desorientación espacial en `cap02`: «confíe ciegamente en los instrumentos (… y horizonte artificial)» sin contextualizar el planeador VFR

**Categoría:** pedagógica  
**Dimensiones afectadas:** pedagogía, seguridad, normativa  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado *(en límites normativos `SAO.IDE.105` y `SFCL.215`)*; `requiere experto` *(en la técnica de recuperación de salida de nube para SPL)*  
**Ubicación:** `02-factores-humanos/cap02-fisiologia-aeronautica-basica-y-mantenimiento-de-salud.qmd:105, 248`; `tools/anki/mazos/02-factores-humanos/cap02.yml:60-66`

> L105: Cuando se pierde la referencia del horizonte y lo que el piloto «siente» contradice lo que señalan los instrumentos, debe ignorar el instinto. **Confíe en los instrumentos** (anemómetro, hilo de lana, bola y horizonte artificial) y actúe en consecuencia.  
> L248: * **Ilusiones sensoriales:** El oído interno engañará cuando se pierdan las referencias visuales exteriores. Si existe desorientación sin un horizonte claro, ignore las sensaciones y confíe ciegamente en los instrumentos.

**Problema:** El principio fisiológico de desconfiar de las sensaciones vestibulares frente a los instrumentos es correcto en aviación general IFR, pero trasladarlo sin matiz a un manual SPL produce dos equívocos graves para pilotos de planeador:
1. **Equipamiento real del planeador VFR:** la gran mayoría de los planeadores de escuela y club **no llevan horizonte artificial** (para VFR diurno `SAO.IDE.105 a)` exige sólo reloj, altímetro y anemómetro; muchos ordenadores de vuelo muestran horizontes sintéticos no certificados ni fiables para recuperación de actitud).
2. **Atribuciones de la SPL básica:** la SPL no habilita para vuelo en nube (requiere atribuciones específicas de `SFCL.215` e instrumentación adicional de `SAO.IDE.105 b)`). Sin horizonte artificial ni entrenamiento instrumental, intentar «volar fiándose ciegamente» del anemómetro y el hilo de lana dentro de una nube desemboca con alta frecuencia en una espiral picada. La regla primaria en planeador VFR es **no perder el horizonte visual (evitar entrar en nube o niebla)** y, ante entrada inadvertida, priorizar el control básico de velocidad y la salida inmediata a VMC según la técnica instruida.

**Impacto:** El alumno puede interiorizar una falsa sensación de seguridad respecto a entrar en nube («basta mirar los instrumentos») o creer que su planeador de club lleva horizonte artificial operativo para salir de una desorientación espacial.

**Evidencia:** Reglamento de Ejecución (UE) 2018/1976, `SAO.IDE.105` (instrumentos mínimos VFR diurno frente a vuelo en nube) y `SFCL.215` (*Sailplane cloud flying privileges*), consultado el 2026-12-11 en `recursos/fuentes/easa/easa-easy-access-rules-sailplanes-2022-11.pdf` (pp. 48–49 y 104–105); coherente con Libro 01 `cap06:90`.

**Propuesta:** Reformular `cap02:105`, `cap02:248` y `cap02.yml:60-66` en dos niveles: (1) la defensa principal en planeador VFR es **no perder nunca la referencia visual** (no entrar en nube sin habilitación `SFCL.215` ni equipo adecuado); (2) si se produce desorientación espacial o entrada inadvertida en nube, ignorar las sensaciones vestibulares, usar los instrumentos disponibles (advirtiendo que la mayoría de planeadores no llevan horizonte artificial) para controlar velocidad y alabeo, y salir inmediatamente a condiciones visuales. *Criterio de aceptación para FI(S):* validar la redacción concreta de la maniobra de salida de nube para alumnos SPL (p. ej., mención o no a frenos aerodinámicos si aumenta la velocidad).

**Derivados afectados:** resumen (`cap02:248`), Anki (`cap02.yml:60-66`), glosario (`glosario.qmd:42`), edición inglesa (`en/02-human-performance/cap02-basic-aviation-physiology-and-health-maintenance.qmd:110, 253`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-02.md` y validar con `make anki`.

---

#### [TEC-01] Gráfico cuantitativo `02-cap04-hipoxia-tiempo-conciencia.png` (`cap04`) generado por IA sin escala real en ambos ejes

**Categoría:** técnica  
**Dimensiones afectadas:** técnica, pedagogía, coherencia  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `02-factores-humanos/imagenes/02-cap04-hipoxia-tiempo-conciencia.png`, citada en `02-factores-humanos/cap04-uso-de-oxigeno.qmd:54-56`

> L54: Los valores de referencia de la FAA son: a 22.000 ft, de 5 a 10 minutos; a 25.000 ft, de 3 a 5 minutos; a 30.000 ft, de 1 a 2 minutos, y a 35.000 ft, de 30 a 60 segundos (@fig-02-cap04-hipoxia-tiempo-conciencia).  
> L56: ![Tiempo de conciencia útil (*Time of Useful Consciousness*) según la altitud.](imagenes/02-cap04-hipoxia-tiempo-conciencia.png){#fig-02-cap04-hipoxia-tiempo-conciencia}

**Problema:**
1. **Barras de tiempo sin escala real ni eje horizontal:** aunque la ficha `prompts/02-cap04-hipoxia-tiempo-conciencia.prompt.md:59` prescribía construir este gráfico cuantitativo **por código** (`matplotlib`, conforme a `GUIA_ILUSTRACIONES.md`), el 9 de octubre de 2026 se generó con ChatGPT. El resultado tiene las cifras de la FAA correctas en el texto de las etiquetas, pero las longitudes de las barras son meramente decorativas: la barra de `30 min o más` (20.000 ft) mide aproximadamente 1,5 veces la de `5 a 10 min` (22.000 ft) y ~6 veces la de `30 a 60 s` (35.000 ft), cuando las proporciones reales son 3–6× y 30–60× respectivamente (ni lineal ni logarítmica consistente).
2. **Eje vertical de altitudes no proporcional:** los intervalos `20.000–22.000` (2.000 ft), `22.000–25.000` (3.000 ft), `25.000–28.000` (3.000 ft), `28.000–30.000` (2.000 ft) y `30.000–35.000` (5.000 ft) están dibujados con el **mismo espaciado vertical**.
3. **Desajustes menores texto/pie/imagen:** el pie (`cap04:56`) dice «Tiempo de conciencia útil» frente al «Tiempo útil de conciencia» del título (`cap04:50`), la propia imagen y el glosario (`glosario.qmd:98`); y el texto (`cap04:54`) omite `20.000 ft` y `28.000 ft`, que sí aparecen en la figura.

**Impacto:** El alumno percibe visualmente una reducción suave y casi lineal del TUC con la altitud en lugar del desplome vertiginoso real entre 20.000 y 35.000 ft, debilitando el principal objetivo didáctico del gráfico.

**Evidencia:** Inspección visual directa de `02-factores-humanos/imagenes/02-cap04-hipoxia-tiempo-conciencia.png` y de su ficha `prompts/02-cap04-hipoxia-tiempo-conciencia.prompt.md:59-74`; tabla fuente verificada en FAA *Pilot's Handbook of Aeronautical Knowledge* (`FAA-H-8083-25C`, 2023, cap. 17, Fig. 17-1, p. 17-4 / PDF p. 426, en `recursos/fuentes/faa/faa-h-8083-25c-phak-2023.pdf`). Consultado el 2026-12-11.

**Propuesta:** Generar `02-cap04-hipoxia-tiempo-conciencia.png` mediante script Python (`tools/figuras/02_factores_humanos.py`, con el estilo de `tools/figuras/estilo.py`), con **eje vertical a escala real de altitud** (10.000 a 35.000 ft) y **eje horizontal explícito de tiempo** (escala lineal o logarítmica claramente rotulada, mostrando el rango mínimo–máximo de cada valor FAA y una línea vertical de referencia para los `13,3 min` del descenso de 7.000 a 3.000 m). Unificar el pie en `cap04:56` a «Tiempo útil de conciencia».

**Derivados afectados:** ficha `prompts/02-cap04-hipoxia-tiempo-conciencia.prompt.md`, edición inglesa `en/02-human-performance/imagenes/02-cap04-hipoxia-tiempo-conciencia.png` y `cap04-use-of-oxygen.qmd`.

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-02.md`.

---

#### [NOR-01] Equipamiento de oxígeno en `cap04` (`SAO.IDE.115`): atribución de `CS 22.1441/1449` a todo equipo sin distinguir sistemas portátiles de instalaciones fijas

**Categoría:** normativa  
**Dimensiones afectadas:** normativa, técnica, coherencia  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `02-factores-humanos/cap04-uso-de-oxigeno.qmd:129`

> **SAO.IDE.115:** cuando SAO.OP.150 exija oxígeno, el planeador debe llevar un equipo capaz de almacenarlo y suministrarlo. Ese equipo debe estar aprobado y permitir comprobar en vuelo que el oxígeno llega (CS 22.1441 y CS 22.1449).

**Problema:** El recuadro *Normativa* presenta como requisito operativo universal de `SAO.IDE.115` que todo equipo de oxígeno «debe estar aprobado» conforme a `CS 22.1441` y `CS 22.1449`. Sin embargo:
1. **`SAO.IDE.100(a)`** (Reglamento de Ejecución (UE) 2018/1976) exige aprobación de aeronavegabilidad (Anexo I del Reglamento (UE) n.º 748/2012, Parte 21) únicamente cuando el equipo cumple una de tres condiciones: (1) controla la trayectoria de vuelo; (2) cumple `SAO.IDE.130` o `SAO.IDE.135`; o **(3) está instalado de forma permanente en el planeador** (`GM1 SAO.IDE.100(a)(3)`: una instalación que requiere declaración de puesta en servicio conforme a `M.A.801`).
2. Por consiguiente, los **equipos portátiles de oxígeno** —como los sistemas EDS portátiles habituales en clubes y vuelos de onda descritos en `cap04:145`— **no requieren aprobación de diseño/equipo bajo Parte 21 ni CS-22**, aunque deben ser adecuados para almacenar y suministrar el oxígeno requerido (`SAO.IDE.115`), estar accesibles desde el asiento (`SAO.IDE.100(c)`) y sujetos de forma segura (y, si se instala un soporte fijo en la estructura del planeador, esa modificación se realiza mediante cambio aprobado o cambio estándar `CS-STAN`).
3. Por otro lado, para los sistemas **instalados permanentemente** certificados bajo `CS 22.1441`, la cita omite dos requisitos esenciales del propio precepto: permitir al piloto comprobar en vuelo la **cantidad de oxígeno disponible** (`CS 22.1441(c)`) y garantizar una **sujeción segura de la botella ante aterrizajes de emergencia/impacto** (`CS 22.1441(d)`).

**Impacto:** El futuro piloto puede creer erróneamente que volar en onda con un sistema portátil de oxígeno (como un Mountain High EDS no certificado bajo CS-22) es ilegal bajo Part-SAO, o confundir la certificación de diseño de aeronaves (`CS-22`) con los requisitos operativos (`Part-SAO`).

**Evidencia:** Reglamento de Ejecución (UE) 2018/1976 (`02018R1976`), `SAO.IDE.100(a)` y `SAO.IDE.115`; EASA *Easy Access Rules for Sailplanes* (PDF nov. 2022, en `recursos/fuentes/easa/easa-easy-access-rules-sailplanes-2022-11.pdf`), p. 48 (`SAO.IDE.100` y `GM1 SAO.IDE.100(a)(3)`), p. 50 (`SAO.IDE.115`) y p. 260 (`CS 22.1441`: *(a) Oxygen equipment must be approved... (c) readily determine, during the flight, the quantity of oxygen available... (d) installed so as not to be hazardous in crash landings*; y `CS 22.1449`). Consultado el 2026-12-11.

**Propuesta:** Reformular el tercer párrafo de `cap04:129`: *«**SAO.IDE.115 y SAO.IDE.100:** cuando SAO.OP.150 exija oxígeno, el planeador debe llevar un equipo capaz de almacenarlo y suministrarlo, accesible desde el asiento. Los equipos **instalados permanentemente** deben estar aprobados conforme a la normativa de aeronavegabilidad (SAO.IDE.100 a) 3); en certificación CS-22, CS 22.1441 y CS 22.1449 exigen además comprobar en vuelo la cantidad disponible y el flujo, y una sujeción segura ante impacto); los equipos **portátiles** no requieren esa aprobación de equipo, pero deben ir bien sujetos sin comprometer la seguridad ni la aeronavegabilidad.»*

**Derivados afectados:** edición inglesa (`en/02-human-performance/cap04-use-of-oxygen.qmd:134`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-02.md`.

---

#### [COH-02] Contradicción sin propagar en `glosario.qmd` (hipoxia histotóxica) y omisiones troncales en los post-it y mazos Anki

**Categoría:** coherencia  
**Dimensiones afectadas:** coherencia, pedagogía, técnica  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `02-factores-humanos/glosario.qmd:60`; `cap01:117-124`; `cap02:243-255`; `cap04:171-184`; `tools/anki/mazos/02-factores-humanos/cap01.yml`, `cap02.yml`, `cap03.yml`, `cap04.yml`

> `glosario.qmd:60`: ...e histotóxica (alcohol, drogas o medicamentos).  
> Frente a `cap04:36`: 4. **Hipoxia histotóxica:** ...La producen el **alcohol, los narcóticos y algunos tóxicos**. Otros fármacos, como los sedantes o los antihistamínicos, no la causan por sí mismos, pero hacen al piloto más vulnerable a la hipoxia.

**Problema:**
1. **Contradicción directa cuerpo ↔ glosario (derivado no propagado de `TEC-24`):** `glosario.qmd:60` (y `en/02-human-performance/glossary.qmd:53`) siguen incluyendo genéricamente «medicamentos» como causa de hipoxia histotóxica, contradiciendo la precisión expresa de `cap04:36` y de `cap04.yml:48`.
2. **Contenidos incorporados en `1.0-rc.14` ausentes en resúmenes amarillos y en Anki:** el gas disuelto —**buceo y donación de sangre (24 h, `AMC1/GM1 SAO.GEN.130(f)`)** en `cap02:87`, y **ley de Henry y enfermedad descompresiva (*bends*)** en `cap04:15`— no tiene ni una sola mención en `cap02:247` (post-it), `cap04:174` (post-it), `cap02.yml` ni `cap04.yml`. Dado que la introducción (`introduccion.qmd:18`) promete al alumno que los resúmenes amarillos son «tu repaso completo» para la víspera del examen, estos contenidos examinables quedan invisibles en el repaso final.
3. **Núcleos de `cap01` y `cap03` ausentes de post-it / Anki:**
   - El post-it de `cap01:117-124` y `cap01.yml` omiten el **modelo del queso suizo** (prometido en `cap01:10`) y las dos taxonomías del fallo enseñadas en `cap01:63-71` (**error vs. violación** y **errores activos vs. latentes**).
   - En `cap03.yml`, `adm-decide` sólo pregunta el nombre del modelo («DECIDE»), sin ninguna tarjeta que ejercite los **6 pasos de DECIDE** (precisamente uno de los puntos que la auditoría de octubre consideró de alta severidad), ni el modelo de las **3 P**, ni los **antídotos** de las cinco actitudes peligrosas (`cap03:77-105`).
   - En `cap02.yml`, faltan tarjetas sobre anatomía visual básica (conos/bastones, punto ciego), ilusiones ópticas (`agujero negro`, `autocinética`), técnica de escaneo visual y curva de Yerkes-Dodson.

**Impacto:** El alumno que repasa con los resúmenes amarillos, el glosario y los mazos Anki memoriza una definición contradicha por el texto (hipoxia histotóxica) y deja fuera de su repaso activo bloques troncales de los cuatro capítulos (ley de Henry, 24 h tras buceo/donación, pasos de DECIDE, antídotos de actitudes peligrosas y queso suizo/violaciones).

**Evidencia:** Lectura directa de `02-factores-humanos/glosario.qmd:60`, `cap01:10, 55-72, 117-124`, `cap02:87, 243-255`, `cap03:45-67, 73-105`, `cap04:15, 36, 171-184`, `tools/anki/mazos/02-factores-humanos/cap01…cap04.yml` y `en/02-human-performance/glossary.qmd:53` (consultados el 2026-12-11).

**Propuesta:** (1) Corregir `glosario.qmd:60` a «histotóxica (alcohol, narcóticos o tóxicos)» y propagarlo a `en/02-human-performance/glossary.qmd:53`. (2) Añadir una línea breve de gas disuelto/buceo/donación (24 h) en `cap02:247` y de ley de Henry/enfermedad descompresiva en `cap04:174`, y mencionar el queso suizo y error vs. violación en `cap01:121-122`. (3) Añadir en los mazos Anki (sin renombrar ningún `id` existente) tarjetas nuevas para: buceo/donación 24 h (`cap02.yml`), ley de Henry/enfermedad descompresiva (`cap04.yml`), pasos de DECIDE y antídotos de actitudes peligrosas (`cap03.yml`), queso suizo y error/violación (`cap01.yml`).

**Derivados afectados:** glosario, resúmenes (`cap01`, `cap02`, `cap04`), mazos Anki (`cap01.yml`–`cap04.yml`), edición inglesa (`en/02-human-performance/glossary.qmd` y capítulos/mazos ingleses).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-02.md` y validar con `make anki`.

---

### Media

#### [NOR-03] Precisiones normativas en `cap02`: certificado Clase 2 en comercial (`MED.A.030 c) 4)`), referencias `AMC14`/`AMC11 MED.B.095`, vuelo nocturno sólo en TMG (`SFCL.210`) y «inferior a 0,2 g/l»

**Categoría:** normativa  
**Dimensiones afectadas:** normativa, coherencia  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `02-factores-humanos/cap02-fisiologia-aeronautica-basica-y-mantenimiento-de-salud.qmd:44, 229, 254`; `tools/anki/mazos/02-factores-humanos/cap02.yml:37-46, 173`

> L44: Para la licencia de piloto de planeador basta, como mínimo, el certificado médico LAPL (MED.A.030). Con ese certificado, la percepción de los colores sólo se evalúa si se solicita la habilitación de vuelo nocturno, que exige una percepción de los colores segura.  
> L229: Dejando a un lado las drogas ilegales, cuyo consumo problemático hace no apto al piloto (MED.B.055)...  
> L254: ...y alcoholemia inferior a 0,2 g/l —o al límite nacional, si es más estricto— (AMC1 SAO.GEN.130(f) y SAO.GEN.135(b)).

**Problema:** Tres imprecisiones normativas menores pero fácilmente corregibles:
1. **`cap02:44` (y `glosario.qmd:72`):** el certificado médico LAPL basta para operaciones **no comerciales** (y las excluidas en el art. 3.2 del Reg. 2018/1976), pero **las operaciones comerciales con planeador requieren como mínimo Clase 2** (`MED.A.030 c) 4)`, tal como ya precisa el Libro 01 `cap04:28`). Además, la evaluación de visión del color con LAPL para habilitación nocturna se concreta en **`AMC14 MED.B.095`** (9 de las 15 primeras láminas de Ishihara 24-placas o *colour safe*), y bajo Part-SFCL la habilitación de vuelo nocturno existe **únicamente para TMG** (`SFCL.210`), no para planeador puro. En Clase 2 (`MED.B.075 b) 3)`), antes de limitar al vuelo diurno existen pruebas secundarias tras no superar Ishihara.
2. **`cap02:229`:** `MED.B.055` regula la evaluación psiquiátrica de **Clase 1 y Clase 2**; para titulares de certificado **LAPL** rigen `MED.B.095` y **`AMC11 MED.B.095`** (*Mental health*). Además, ambos preceptos no se limitan a «drogas ilegales», sino a trastornos debidos al **uso o uso indebido de alcohol u otras sustancias psicoactivas** (opiáceos, sedantes, hipnóticos, etc.).
3. **`cap02:254` y `cap02.yml:173`:** escriben «alcoholemia **inferior a** 0,2 g/l», frente a «que **no supere** 0,2 g/l» de `cap02:222` y el literal `should not exceed ... 0.2 grams of alcohol in 1 litre of blood` de `AMC1 SAO.GEN.130(f) & SAO.GEN.135(b)`.

**Impacto:** Pequeñas discordancias normativas frente a Part-MED, Part-SFCL y el propio Libro 01 (`cap04:28`), y un borde `≤` frente a `<` en el resumen y Anki.

**Evidencia:** Reglamento (UE) n.º 1178/2011 consolidado a `30.04.2026` (`MED.A.030 c) 1) y 4)`, `MED.A.030 d)`, `MED.B.055 c)`, `MED.B.075 b) 3)`, `MED.B.095`, pp. 224–225, 237, 241, 243); EASA *AMC & GM to Part-MED* Issue 2 (`AMC11 MED.B.095`, p. 74; `AMC14 MED.B.095`, p. 78); EASA *Easy Access Rules for Sailplanes* (`SFCL.210`, p. 102; `AMC1 SAO.GEN.130(f) & SAO.GEN.135(b)`, p. 32). Consultado el 2026-12-11.

**Propuesta:** (1) En `cap02:44` (y `cap02.yml:39-45`), precisar «para operaciones no comerciales basta el certificado médico LAPL (`MED.A.030 c) 1)`; en operaciones comerciales se exige Clase 2, `c) 4)`», citar `AMC14 MED.B.095` y aclarar que la habilitación nocturna de la SPL es en TMG (`SFCL.210`). (2) En `cap02:229`, cambiar a «trastornos por uso o uso indebido de alcohol u otras sustancias psicoactivas (`MED.B.055` para Clase 1/2 y `AMC11 MED.B.095` para LAPL)». (3) En `cap02:254` y `cap02.yml:173`, alinear a «que no supere 0,2 g/l».

**Derivados afectados:** glosario (`glosario.qmd:72`), Anki (`cap02.yml:37-46, 173`), edición inglesa (`en/02-human-performance/cap02…qmd`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-02.md` y validar con `make anki`.

---

#### [TEC-02] Mecanismo de la hiperventilación divergente entre `cap02` y `cap04`, y uso impropio de *black out* para el golpe de calor

**Categoría:** técnica  
**Dimensiones afectadas:** técnica, coherencia, pedagogía  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** confirmado *(mecanismos fisiológicos en literatura aeromédica; redacción clínica final, sujeta a médico aeronáutico)*  
**Ubicación:** `02-factores-humanos/cap02-fisiologia-aeronautica-basica-y-mantenimiento-de-salud.qmd:175, 207`; `02-factores-humanos/cap04-uso-de-oxigeno.qmd:90`

> `cap02:175`: Esta respiración acelerada elimina grandes cantidades de dióxido de carbono (CO₂) de la sangre, aumentando su pH (alcalosis respiratoria). Paradójicamente, aunque los pulmones mueven más aire, la falta de CO₂ impide que la hemoglobina libere el oxígeno en los tejidos cerebrales.  
> `cap04:90`: ...cuando ese nivel cae (hipocapnia), los vasos sanguíneos cerebrales se contraen, reduciendo el aporte de oxígeno al cerebro a pesar de que los pulmones están cargados de él.  
> `cap02:207`: ...un **golpe de calor** que puede producir taquicardia y pérdida de consciencia (**black out**) sobre los mandos.

**Problema:**
1. **Explicaciones distintas y parciales de la hiperventilación:** `cap02:175` atribuye los síntomas únicamente a la alcalosis respiratoria usando el verbo absoluto «**impide**» (cuando el efecto Bohr *dificulta* la cesión de oxígeno por la hemoglobina, sin bloquearla por completo) y omite la vasoconstricción cerebral; en cambio, `cap04:90` y `glosario.qmd:57` explican exclusivamente la **vasoconstricción cerebral** y omiten la alcalosis/efecto Bohr. En fisiología actúan ambos mecanismos de forma complementaria, siendo la vasoconstricción cerebral por hipocapnia el principal desencadenante de la isquemia cerebral funcional.
2. **Terminología impropia en `cap02:207`:** usar el anglicismo aeromédico **«black out»** para referirse a la pérdida de consciencia por golpe de calor confunde conceptos: en medicina aeronáutica, *blackout* (o *grey-out* / *blackout* / *G-LOC*) designa la pérdida transitoria de visión (sin pérdida de consciencia) inducida por aceleraciones `+Gz` (en línea con el *grey-out* usado correctamente en `cap04:35`), no el síncope o colapso por golpe de calor.

**Impacto:** El alumno encuentra dos explicaciones distintas del mismo fenómeno en el mismo libro y aprende a llamar *black out* a la pérdida de consciencia por golpe de calor, interfiriendo con la terminología estándar de fuerzas G.

**Evidencia:** OACI Doc 8984 (*Manual of Civil Aviation Medicine*, 3.ª ed., 2012, pp. 90–92 y 564); FAA *Pilot's Handbook of Aeronautical Knowledge* (`FAA-H-8083-25C`, 2023, cap. 17, pp. 17-4 y 17-5); fisiología respiratoria estándar (efecto Bohr + vasoconstricción cerebral por hipocapnia). Consultado el 2026-12-11.

**Propuesta:** (1) Armonizar `cap02:175` y `cap04:90` (idealmente dejando el desarrollo fisiológico completo en `cap04` y una síntesis breve con remisión en `cap02`, ver `PED-03`), explicando que la caída de CO₂ (hipocapnia y alcalosis respiratoria) **contrae los vasos sanguíneos cerebrales** y además **dificulta** que la hemoglobina ceda el oxígeno a las células. (2) En `cap02:207`, retirar `(**black out**)` y dejar simplemente «pérdida de consciencia».

**Derivados afectados:** edición inglesa (`en/02-human-performance/cap02…qmd:180, 212` y `cap04…qmd:95`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-02.md`.

---

#### [SYL-01] Ausencia de un bloque breve sobre aceleraciones (`+Gz/−Gz`) en `cap02` e instrucción poco práctica sobre el pulsioxímetro en `cap04`

**Categoría:** syllabus  
**Dimensiones afectadas:** syllabus, pedagogía, técnica  
**Severidad:** media  
**Confianza:** moderada  
**Verificación:** parcial *(cobertura del syllabus verificada en `AMC1 SFCL.130`; práctica del pulsioxímetro en onda: `requiere experto` FI(S))*  
**Ubicación:** `02-factores-humanos/cap02-fisiologia-aeronautica-basica-y-mantenimiento-de-salud.qmd:123` y `cap04-uso-de-oxigeno.qmd:35, 163`

> `cap04:35`: ...durante virajes cerrados con elevadas fuerzas G positivas, que desplazan la sangre hacia las extremidades inferiores y vacían de riego la cabeza, provocando visión en túnel o pérdida temporal de visión (**grey-out**).  
> `cap04:163`: Coloque el pulsioxímetro en el dedo índice antes del despegue y mantenga la lectura visible durante el vuelo.

**Problema:**
1. **Fisiología de las aceleraciones (`+Gz/−Gz`):** `cap02` (epígrafe 2.2, *Fisiología aeronáutica básica*) cita de pasada las «aceleraciones negativas prolongadas» en cinetosis (`cap02:123`), y `cap04:35` menciona el *grey-out* en hipoxia estancada, pero ningún apartado de `cap02` explica de forma ordenada los efectos fisiológicos de las fuerzas G positivas y negativas (progresión *visión de túnel → visión gris [grey-out] → visión negra [blackout] → G-LOC*; efecto *red-out* en `−Gz`; factores que reducen la tolerancia como fatiga, deshidratación o hipoxia; y ventaja de la posición semirreclinada del planeador). Es un contenido clásico de fisiología básica que además enlaza de forma natural con el Libro 05 (`cap05`, *Limitaciones y factor de carga*).
2. **Uso operativo del pulsioxímetro (`cap04:163`):** indicar al alumno que «coloque el pulsioxímetro en el dedo índice antes del despegue y mantenga la lectura visible durante el vuelo» choca con la ergonomía real de un planeador monoplaza: llevar una pinza rígida en el dedo índice durante horas estorba al manejar la palanca, los aerofrenos, el compensador o el cable de suelta, y el movimiento o la presión sobre el mando alteran las lecturas.

**Impacto:** El alumno encuentra *grey-out* en `cap04:35` sin haber estudiado las aceleraciones en `cap02`, y recibe un consejo de uso del pulsioxímetro difícilmente aplicable en cabina monoplaza.

**Evidencia:** EASA `AMC1 SFCL.130`, epígrafe `2.2 Basic aviation physiology and health maintenance` (`recursos/fuentes/easa/easa-easy-access-rules-sailplanes-2022-11.pdf`, p. 65); OACI Doc 8984, cap. 1 (fisiología de aceleraciones). Consultado el 2026-12-11.

**Propuesta:** (1) Añadir una subsección breve (2–3 párrafos) sobre **Aceleraciones y fuerzas G** en `cap02` (enlazando con hipoxia estancada en `cap04` y factor de carga en Libro 05). (2) Someter `cap04:163` a criterio de un FI(S) con experiencia de onda para sustituir «llevarlo puesto en el índice desde el despegue» por una práctica realista (p. ej., llevarlo sujeto al alcance y realizar comprobaciones periódicas a intervalos regulares o al cambiar de nivel, sin interferir con los mandos).

**Derivados afectados:** edición inglesa (`en/02-human-performance/cap02…qmd`, `cap04…qmd`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-02.md`.

---

#### [PED-03] Redundancia estructural entre `cap02`, `cap03` y `cap04`, y falta de micro-casos de decisión en `cap03`

**Categoría:** pedagógica  
**Dimensiones afectadas:** pedagogía, coherencia  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** no aplicable  
**Ubicación:** `cap02:77-91, 157-187`; `cap03:41-106, 107-135`; `cap04:13-19, 84-120`

> `cap02:186`: Para que el estrés no se dispare, **evite sumar muchas "primeras veces"** en un mismo vuelo. Volar un modelo de velero totalmente nuevo para ti, despegando en remolque desde un aeródromo que no conoces y encarando un día de un vendaval racheado cruzado es juntar demasiadas novedades.  
> `cap03:134`: Es preferible anticiparse en tierra que reaccionar en el aire. No juntes muchas situaciones nuevas a la vez (un velero nuevo, en un aeródromo desconocido y con mal tiempo): saber evitarlo es la mejor prueba de que gestionas bien tus recursos.

**Problema:**
1. **Triple duplicación de contenidos entre capítulos:** (a) el **estrés** se vuelve a introducir desde cero en `cap03:109-111` («Al contrario de lo que se suele pensar, no todo el estrés es malo...») después de haberse explicado en `cap02:159-169`, y el recuadro *Airmanship* de `cap03:134` repite casi literalmente el de `cap02:186` sobre no juntar «primeras veces»; (b) la **hiperventilación** se desarrolla en `cap02:171-180` y de nuevo por extenso en `cap04:84-120` (causando precisamente la divergencia fisiológica de `TEC-02`); y (c) los **disbarismos / ley de Boyle** se explican en `cap02:77-91` y otra vez en `cap04:13-19` con sendos recuadros sobre no volar resfriado.
2. **Ausencia de aplicación práctica en `cap03`:** la entradilla promete explicar «cómo decide bajo presión», pero DECIDE, PAVE, 3P y las cinco actitudes peligrosas se presentan exclusivamente como listas de definiciones, sin un solo **micro-caso resuelto de vuelo a vela** que muestre cómo se recorren los pasos o se reconoce un sesgo en tiempo real.

**Impacto:** La repetición dispersa el estudio (y genera divergencias de mantenimiento al editar un capítulo y olvidar el otro), mientras que en `cap03` el alumno memoriza definiciones de ADM sin entrenar la transferencia a una decisión real de vuelo.

**Evidencia:** Lectura transversal de `cap02`, `cap03` y `cap04` (consultados el 2026-12-11).

**Propuesta:** (1) Asignar un único lugar canónico a cada tema repetido y dejar una referencia cruzada limpia en el otro: p. ej., disbarismos y estrés fisiológico (Yerkes-Dodson/Selye) en `cap02`, estrés cognitivo/carga de trabajo/visión de túnel en `cap03` (retirando el recuadro duplicado `cap03:134` o sustituyéndolo por un ejemplo propio de SRM en cabina), e hiperventilación completa junto a la hipoxia en `cap04` (con sólo 3–4 líneas y remisión al cap. 4 en `cap02`). (2) Añadir en `cap03` un micro-caso resuelto breve (6–8 líneas) aplicando DECIDE y detectando una actitud peligrosa (p. ej., térmica debilitándose lejos del aeródromo: *invulnerabilidad* o *arrogancia* frente a preparar una toma fuera de campo a tiempo).

**Derivados afectados:** ninguno obligatorio en Anki (salvo revisar solapamiento entre `hiperventilacion-tratamiento` en `cap02.yml` y `hiperventilacion-causa` en `cap04.yml`); edición inglesa `en/02-human-performance/`.

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-02.md`.

---

#### [PED-04] Nueva figura `02-cap04-cianosis.jpg` (`cap04`) con escena aeronáutica incongruente y estilo semifotográfico, y pie desajustado

**Categoría:** pedagógica  
**Dimensiones afectadas:** pedagogía, coherencia  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** confirmado *(inspección visual directa)*; `requiere experto` *(criterio médico del pie «extremidades» vs. «labios y uñas»)*  
**Ubicación:** `02-factores-humanos/imagenes/02-cap04-cianosis.jpg`, citada en `02-factores-humanos/cap04-uso-de-oxigeno.qmd:48`; secundariamente `02-factores-humanos/imagenes/02-cap02-ilusiones-opticas.png` (`cap02:102`)

> `cap04:48`: ![Cianosis: coloración azulada en extremidades por falta de oxígeno](imagenes/02-cap04-cianosis.jpg){#fig-02-cap04-cianosis}

**Problema:**
1. **`02-cap04-cianosis.jpg`:** aunque `CHANGELOG-02.md:75` y su ficha (`prompts/02-cap04-cianosis.prompt.md:29`) anuncian «dibujo plano, que no puede confundirse con una fotografía», la versión regenerada el 20 de octubre de 2026 sigue siendo una ilustración semirrealista con sombreado fotorrealista y presenta varias incongruencias aeronáuticas llamativas: el piloto vuela sobre nubes altas **con la cúpula abierta**, con ambas manos levantadas fuera de los mandos y con el estabilizador en T justo detrás de su reposacabezas. Además, el pie (`cap04:48`) sigue diciendo «en extremidades», cuando el texto (`cap04:42`) y los rótulos de la propia figura muestran «Labios azulados» y «Uñas azuladas».
2. **`02-cap02-ilusiones-opticas.png` (secundaria):** es la única de las 15 figuras que no se adaptó a la nueva línea gráfica; conserva un nombre de archivo engañoso (`ilusiones-opticas` para una ilusión vestibular) y un horizonte artificial completamente blanco (sin contraste cielo azul / tierra marrón) difícil de interpretar para un alumno SPL.

**Impacto:** La escena imposible de `02-cap04-cianosis.jpg` distrae al lector con conocimientos de vuelo a vela y resta credibilidad editorial al manual, y el pie desajusta terminológicamente lo que señalan las flechas.

**Evidencia:** Inspección visual directa de `02-cap04-cianosis.jpg` y `02-cap02-ilusiones-opticas.png` y revisión de `prompts/02-cap04-cianosis.prompt.md` y `CHANGELOG-02.md:75` (2026-12-11).

**Propuesta:** Rehacer `02-cap04-cianosis.jpg` en estilo vectorial plano coherente con el resto del libro (busto neutro sobre fondo blanco + mano ampliada, exactamente como pide el prompt de su ficha, sin cabina ni fondo fotográfico), y alinear el pie de `cap04:48` a «labios y uñas» una vez confirmado por el médico aeronáutico (`seguimiento-libro-02.md:203`). Como mejora estética opcional, rehacer `02-cap02-ilusiones-opticas.png` en el estilo plano de la colección añadiendo contraste cielo/tierra al horizonte artificial.

**Derivados afectados:** ficha `prompts/02-cap04-cianosis.prompt.md`, edición inglesa `en/02-human-performance/imagenes/02-cap04-cianosis.jpg` y `cap04-use-of-oxygen.qmd:53`.

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-02.md`.

---

#### [ED-01] Mezcla sistemática de trato de *tú* y *usted* en `cap01`, `cap02` y `cap04` (incluso en la misma frase)

**Categoría:** pedagógica  
**Dimensiones afectadas:** pedagogía, coherencia  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** no aplicable  
**Ubicación:** `cap01:3-124`; `cap02:17-254` (en particular `:131, :159, :186, :222-240, :250`); `cap04:3-183` (en particular `:61, :132`)

> `cap02:159`: ...o al afrontar **tu** primer vuelo de ladera— resulta positivo y necesario. Activa el sistema nervioso [...], **llevándole** al punto de rendimiento máximo.  
> `cap02:186`: Para que el estrés no se dispare, **evite** sumar muchas "primeras veces" en un mismo vuelo. Volar un modelo de velero totalmente nuevo **para ti** [...]. **Intente** siempre que la progresión...  
> `cap02:250`: **Vuele** siempre con ropa de abrigo puesta por capas y **evita** el calzado apretado...

**Problema:** Aunque la colección usa un tuteo cercano y natural en español de España (`introduccion.qmd`, `cap03`, Libro 01, Libro 06), en el libro 02 coexisten *tú* y *usted* de forma inconsistente: `cap01` tutea en la prosa y cambia a *usted* en los cuatro recuadros; `cap02` alterna continuamente ambos registros e incluso los mezcla **dentro de la misma frase o párrafo** (`:131`, `:159`, `:186`, `:222-240`, `:250`), y la propia figura `02-cap02-imsafe.jpg` cierra con «no vuele»; `cap04` tutea en la entradilla (`:3`), en `:132` y en «Oxígeno y desciende» (`:61`), pero usa *usted* en casi todo el cuerpo, recuadros y resumen.

**Impacto:** Rompe la unidad de voz editorial y produce saltos bruscos de registro al leer el manual seguido (y al producir el audiolibro).

**Evidencia:** Escaneo completo de registro en los cuatro capítulos del libro 02 (2026-12-11).

**Propuesta:** Unificar al tuteo en `cap01`, `cap02` y `cap04` (prosa, recuadros y resúmenes) para igualar la voz de `introduccion.qmd` y `cap03`. En `02-cap02-imsafe.jpg` el ajuste («no vueles») puede quedar para cuando se retoque la figura.

**Derivados afectados:** ninguno en Anki (los mazos ya tutean de forma mayoritaria); sin impacto en `en/` (en inglés es siempre *you*).

**Acción editorial al aplicar:** añadir nota en *Maqueta y producción* o `[En curso]` de `CHANGELOG-02.md`.

---

#### [COH-03] Desajustes en `glosario.qmd` (término huérfano y siglas sin entrada) y derivados menores en Libros 06, 07 y 08

**Categoría:** coherencia  
**Dimensiones afectadas:** coherencia, pedagogía  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `02-factores-humanos/glosario.qmd:1-105`; `cap01:24`; `cap02:64, 237`; `cap04:56, 129`; `06-procedimientos-operativos/cap01-requisitos-generales.qmd:60-61, 172`; `07-planificacion-rendimiento/cap05-monitoreo-del-vuelo-y-replanificacion-en-vuelo.qmd:75`; `08-aeronave-sistemas/cap14-equipo-de-evacuacion-de-emergencia.qmd:31`

> `glosario.qmd:101`: **VFR (Reglas de vuelo visual / Visual Flight Rules)**  
> `06-procedimientos-operativos/cap01:172`: * **IMSAFE**: **Illness, Medication, Stress, Alcohol, Fatigue, Emotion/Eating**. Un solo «sí» es suficiente para quedarte en tierra.

**Problema:**
1. **Glosario del libro 02:** la entrada `VFR` (`glosario.qmd:101`) no aparece en ninguno de los cuatro capítulos (quedó huérfana al retirarse «Day VFR» de `cap02:44` en `1.0-rc.14`). En sentido inverso, faltan entradas propias para siglas frecuentes o relevantes del libro (`AMC`, `GM`, `LAPL`, `AeMC`, `GMP`, `SERA`, `FAA`, `FAI`, `CELAD`), y varias siglas aparecen en los capítulos sin desarrollarse la primera vez (`FAA` en `cap01:24`, `SERA` en `cap02:64`, `FAI` y `CELAD` en `cap02:237`, `CS` en `cap04:129`).
2. **Polaridad invertida en el post-it IMSAFE del Libro 06:** `06-procedimientos-operativos/cap01:172` resume IMSAFE con «Un solo "sí" es suficiente para quedarte en tierra», pero sus propias preguntas F («¿He descansado lo suficiente?») y E («¿Estoy emocionalmente estable? ¿He comido y estoy correctamente hidratado?») en `cap01:60-61` tienen polaridad positiva (donde «sí» significa apto).
3. **Oscilación terminológica del TUC entre libros:** el libro 02 usa «Tiempo útil de conciencia» (`cap04:50`, imagen, glosario) salvo en el pie `cap04:56` («Tiempo de conciencia útil»), que es la forma usada en `07-planificacion-rendimiento/cap05:75` y `08-aeronave-sistemas/cap14:31`.

**Impacto:** El alumno encuentra siglas sin desplegar en el texto ni definidas en el glosario, y al pasar al Libro 06 encuentra una regla de polaridad contradictoria para IMSAFE.

**Evidencia:** Cruce automático de siglas/glosario en `02-factores-humanos/` y lectura directa de los capítulos afectados de los libros 06, 07 y 08 (2026-12-11).

**Propuesta:** (1) Retirar `VFR` de `glosario.qmd` (salvo que vuelva a usarse al aplicar `PED-01`), añadir al glosario `AMC`, `LAPL`, `AeMC`, `GMP`, `SERA`, `FAI` y `CELAD`, y desplegar cada sigla la primera vez que aparece en el libro (`FAA`, `FAI`, `CELAD`, `SERA`, `CS-22`). (2) En `06-procedimientos-operativos/cap01:172`, cambiar «Un solo "sí"» por «Un solo punto desfavorable» (coherente con su propio `cap01:63`). (3) Unificar en toda la colección «tiempo útil de conciencia» (`cap04:56`, Libro 07 `cap05:75`, Libro 08 `cap14:31`).

**Derivados afectados:** `glosario.qmd`, `06-procedimientos-operativos/cap01-requisitos-generales.qmd:172`, `07-planificacion-rendimiento/cap05-monitoreo-del-vuelo-y-replanificacion-en-vuelo.qmd:75`, `08-aeronave-sistemas/cap14-equipo-de-evacuacion-de-emergencia.qmd:31`, edición inglesa `en/`.

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-02.md` (y de los libros 06, 07 y 08 si se aplican los derivados).

---

### Baja

Defectos menores de edición, actualización, tipografía y detalle gráfico que no comprometen la comprensión esencial (`ED-02`):

| ID | Ubicación | Problema | Propuesta breve |
| --- | --- | --- | --- |
| `ED-02a` | `cap01:34-37` y `cap01.yml:47` | Se citan datos de accidentes de la `EASA Annual Safety Review 2019` (2008–2018), aunque `bibliografia.qmd:91` ya incluye la `Annual Safety Review 2025` (2014–2024), que confirma las mismas proporciones (~50 % aterrizaje, ~21 % despegue en fases conocidas) y ofrece cifras actuales (ARC, LOC-I, CTOL). | Actualizar `cap01:34` y `cap01.yml:47` con la serie 2014–2023 de la `ASR 2025` (conservando si se desea el desglose causal de 2019 debidamente fechado). |
| `ED-02b` | `cap02:3`, `cap04:3` | Asimetría de entradillas: `cap01` y `cap03` incluyen lista «En este capítulo aprenderás:», mientras `cap02` y `cap04` sólo llevan un párrafo. | Añadir una lista concisa de 4–5 viñetas en `cap02:3` y `cap04:3` (opcional, pura homogeneidad editorial). |
| `ED-02c` | `cap02:137, 175`; `cap04:23…183`; `glosario.qmd:78` | Mezcla de subíndices Unicode (`O₂`, `CO₂`, `SpO₂`) en `cap02` y glosario frente a sintaxis Pandoc (`CO~2~`, `SpO~2~`) en `cap04`. | Unificar a una sola convención (preferiblemente sintaxis Pandoc `~2~` o Unicode en todo el libro, comprobando salida PDF/EPUB). |
| `ED-02d` | `cap04:9, 165, 183` | Porcentajes sin espacio (`78%`, `21%`, `90%`) frente al formato con espacio (`21 %`, `89 %`, `65 %`) usado en el resto del libro y exigido por la ortografía española/SI. | Cambiar a `78 %`, `21 %` y `90 %`. |
| `ED-02e` | `cap01:123`; `cap02:13, 41, 49, 186`; `cap03:79-105, 116, 141` | Comillas rectas inglesas `"..."` mezcladas con comillas angulares `«...»`. | Unificar a comillas angulares `«...»`. |
| `ED-02f` | `cap02:251`; `cap01:123` | Expresión forzada «hacer jadear **al implicado** sin control» (`cap02:251`); viñeta final del post-it de `cap01:123` excesivamente larga (83 palabras). | Cambiar «al implicado» por «al piloto»; dividir `cap01:123` en dos viñetas breves (influencias/Maslow y cultura justa). |
| `ED-02g` | `bibliografia.qmd:97` | Cita el Código Mundial Antidopaje de 2021 (vigente el 2026-12-11), pero el **Código WADA 2027 entra en vigor el 1 de enero de 2027**. | Revisar y actualizar la edición de referencia al publicar la versión 1.0 en 2027. |
| `ED-02h` | `02-cap01-piramide-maslow.png`, `02-cap02-imsafe.jpg`, `reconocimientos.qmd:22` | En `maslow.png` el icono superior es un avión con alas en flecha y la línea del nivel 1 roza «alimentación,»; en `imsafe.jpg` la línea del título termina en un avión comercial; en `reconocimientos.qmd:22` persiste la comprobación común de `FES(A)`. | Retoques opcionales al editar figuras; comprobar `FES(A)` junto con el resto de libros. |
| `ED-02i` | `cap02:233` | Dice «la guía de EASA propone tres preguntas» sin indicar la referencia exacta. | Citar explícitamente **`GM1 MED.A.020`** (*Medication — guidance for pilots*, confirmado en `easa-amc-gm-part-med-issue2-2019.pdf`, p. 8). |

---

## Inspección visual de las 15 figuras

Todas las figuras de `02-factores-humanos/imagenes/` están citadas con `@fig-` en el texto (ninguna huérfana) y se han inspeccionado visualmente una a una tras la renovación de octubre/noviembre de 2026 (`1.0-rc.15`):

| Cap. | Figura | Estado | Observación |
| --- | --- | --- | --- |
| 01 | `02-cap01-modelo-shell.png` | **Correcta** | Muy limpia, plana, con glosas en español y las cuatro interfaces señaladas. |
| 01 | `02-cap01-queso-suizo.png` | **Correcta** | Capas alineadas con el texto (instrucción, procedimientos, listas, supervisión) y barrera activa bien diferenciada. |
| 01 | `02-cap01-cadena-error.jpg` | **Corregir (prioritaria)** | Contradicción visual interna: el checklist marca con **`✓` verde** «Pernos de las alas asegurados» justo cuando detecta el error «perno principal sin asegurar» (`COH-01`). |
| 01 | `02-cap01-piramide-maslow.png` | **Correcta** | Cinco niveles en orden exacto y bien adaptados al planeador; detalles cosméticos menores (icono de reactor arriba y línea que roza una coma en el nivel 1, `ED-02h`). |
| 02 | `02-cap02-imsafe.jpg` | **Correcta** | Plazo de 8 h corregido y polaridad unificada en las 6 preguntas; retoques menores opcionales («no vueles» por «no vuele» y silueta de avión comercial arriba, `ED-01`/`ED-02h`). |
| 02 | `02-cap02-escaneo-visual.jpg` | **Correcta** | Excelente redibujo desde el método del reloj con los 5 sectores, aviso «También por encima» y ciclo «Mirar fuera → Actitud → Instrumentos». |
| 02 | `02-cap02-ilusiones-opticas.png` | Mejorable (opcional) | Geometría de alabeo (viraje a izquierda visto de frente ↔ horizonte artificial inclinado a izquierda con *sky pointer*) coherente, pero estilo visual ajeno a las otras 14 figuras, nombre de archivo confuso (`ilusiones-opticas`) y horizonte sin contraste azul/marrón (`PED-04`). |
| 02 | `02-cap02-cinetosis-fijacion.jpg` | **Correcta** | Muy clara, sin rótulos espurios en el panel; contraste nítido entre mirar al horizonte y agachar la cabeza sobre la pantalla. |
| 02 | `02-cap02-curva-estres.png` | **Correcta** | Ejes y zonas (infraactivación, activación óptima, sobreactivación) impecables. |
| 03 | `02-cap03-memoria-tipos.jpg` | **Correcta** | Fiel al texto en tiempos (sensorial, corto plazo ~30 s / ~7 elementos) y tipos (declarativa y procedimental). |
| 03 | `02-cap03-decide.jpg` | **Correcta** | Los seis pasos en orden exacto (Detect → Estimate → Choose → Identify → Do → Evaluate), ciclo cerrado y planeador central. |
| 03 | `02-cap03-vision-tunel.jpg` | **Correcta** | Escala del variómetro de −5 a +5 m/s correcta (marcando −4 m/s) y rótulos precisos. |
| 04 | `02-cap04-cianosis.jpg` | **Rehacer (prioritaria)** | Incumple su ficha de dibujo plano: estilo semifotográfico con piloto sonriendo en vuelo sobre nubes con la **cúpula abierta** y sin manos en los mandos; además persiste el pie «extremidades» frente a «labios y uñas» (`PED-04`). |
| 04 | `02-cap04-hipoxia-tiempo-conciencia.png` | **Rehacer por código (prioritaria)** | Cifras FAA exactas, pero **ambos ejes carecen de escala real** (barras desproporcionadas y saltos de 2.000/3.000/5.000 ft con igual espaciado), incumpliendo `GUIA_ILUSTRACIONES.md` (`TEC-01`). |
| 04 | `02-cap04-pulsioximetro.jpg` | **Correcta** | Genérica, sin marca comercial, muy clara y legible (`SpO₂ % 97`, `PR lpm 72`). |

---

## Comprobaciones cuantitativas

| Ubicación | Datos y fórmula | Resultado recalculado | Valor publicado | Estado |
| --- | --- | --- | --- | --- |
| `cap01:28-31` | Desglose de Ceipek (2019): `40 % + 30 % + 12 % + 6 %` | `88 %` (cerca del ~90 % atribuido a error del piloto) | «cerca del 90 %» y «aprox.» en cada partida | correcto |
| `cap01:34` | EASA *ASR 2019* Fig. 65 (media 2008–2017, fases conocidas): `42,9 + 33,7 + 24,2 + 99,0 = 199,8` | Aterrizaje `99,0 / 199,8 = 49,55 %`; Despegue `42,9 / 199,8 = 21,47 %` | Aprox. `50 %` aterrizaje; `21 %` despegue | correcto *(con ASR 2025, 2014–2023: `72,9 / 145,8 = 50,00 %` y `30,4 / 145,8 = 20,85 %`)* |
| `cap02:64` | FAA `AC 90-48E` Tabla 1: `0,1 + 1,0 + 5,0 + 4,0 + 0,4 + 2,0 s` | `12,5 s` | «unos 12,5 segundos» | correcto |
| `cap02:147` | Gradiente ISA (`−6,5 °C/km` = `−1,98 °C/1.000 ft`): a 4.000 m (`13.123 ft`) y tropopausa (11 km) | ISA a 4.000 m: `−11,0 °C` (en invierno con +6 °C en suelo: `−20 °C`); tropopausa ISA: `−56,5 °C` | «unos 2 °C por cada 1.000 ft»; «se pueden registrar –20 °C»; «–50 °C o inferiores» | correcto |
| `cap04:25` | Saturación de O₂ en sangre (OACI Doc 8984, Tabla II-1-2) | `~89 %` a 10.000 ft (`3.050 m`); `65 %` a 20.000 ft (`6.100 m`) | «en torno al 89 % a 10.000 ft y al 65 % a 20.000 ft» | correcto |
| `cap04:54-56` y figura TUC | Tabla TUC FAA (`FAA-H-8083-25C`, Fig. 17-1) y conversiones `ft × 0,3048` | `35.000 ft = 10.668 m`; `30.000 = 9.144 m`; `28.000 = 8.534 m`; `25.000 = 7.620 m`; `22.000 = 6.706 m`; `20.000 = 6.096 m` | Etiquetas exactas (`10.700`, `9.100`, `8.500`, `7.600`, `6.700`, `6.100 m`), pero **barras y eje vertical sin escala real** | **incorrecto en escala gráfica** (`TEC-01`) |
| `cap04:58` y figura TUC | Descenso `7.000 m → 3.000 m` a `5 m/s`: `(7.000 − 3.000) / 5` | `800 s = 13,33 min` (`13 min 20 s`); `7.000 m = 22.966 ft` (TUC medio FAA ~4–8 min) | «más de 13 minutos» / «800 s, unos 13 minutos» | correcto |
| `apendice-syllabus:10` | Examen SPL *Human Performance* (`AMC1 SFCL.135(c)`) | `10` preguntas, `20` minutos | `10` preguntas, `20` minutos | correcto |

---

## Rastreo de derivados

| Ruta | Proposición y ámbito | Origen canónico | Estado | Motivo |
| --- | --- | --- | --- | --- |
| `02-factores-humanos/glosario.qmd:60` | Hipoxia histotóxica: «alcohol, drogas o medicamentos» | `cap04:36` (`COH-02`) | **afectado** | Contradice la corrección de `cap04:36` (fármacos como sedantes/antihistamínicos no la causan por sí mismos). |
| `en/02-human-performance/glossary.qmd:53` | Hipoxia histotóxica: *alcohol, drugs or medicines* | `glosario.qmd:60` (`COH-02`) | **afectado** | Hereda la redacción sin propagar del glosario español. |
| `en/02-human-performance/cap02-basic-aviation-physiology-and-health-maintenance.qmd:15, 110, 212, 253, 259` | GMP en LAPL, desorientación/horizonte artificial, *black out* en golpe de calor, `< 0,2 g/l` | `cap02` (`NOR-02`, `PED-01`, `TEC-02`, `NOR-03`) | **afectado** | Traduce las redacciones a corregir en `cap02`. |
| `en/02-human-performance/cap04-use-of-oxygen.qmd:134` | `SAO.IDE.115` exigiendo aprobación `CS 22.1441/1449` a todo equipo | `cap04:129` (`NOR-01`) | **afectado** | Hereda la confusión entre equipos portátiles e instalaciones permanentes. |
| `tools/anki/mazos/02-factores-humanos/cap01.yml`–`cap04.yml` | GMP sin reserva española (`cap02.yml:30`), horizonte artificial (`cap02.yml:62`), `< 0,2 g/l` (`cap02.yml:173`), ausencias de Ley de Henry, buceo/donación, pasos DECIDE, antídotos y queso suizo | `cap01`–`cap04` (`NOR-02`, `PED-01`, `NOR-03`, `COH-02`) | **afectado** | Desfase de tarjetas con los capítulos y sus últimos cambios. |
| `01-derecho-aereo-atc/cap04-licencias-de-personal.qmd:28, 31` | Certificado médico LAPL vs. Clase 2 comercial y `MED.A.020` | Libro 01 (`NOR-03`, `NOR-02`) | comprobado sin cambio | Libro 01 ya recoge bien `MED.A.030 c) 4)` y sólo cita AME en `cap04:31`. |
| `01-derecho-aereo-atc/cap06-procedimientos-para-navegacion-aerea-operaciones-de-aeronaves.qmd:75, 79` | `SAO.OP.150` / `AMC1` y umbral fisiológico nocturno (8.000–9.000 ft) | Libro 01 (`COH-12` histórico) | pendiente de experto | `SAO.OP.150` alineado; el umbral nocturno único para la colección sigue abierto a médico aeronáutico. |
| `03-meteorologia/cap01-la-atmosfera.qmd:57-60` | Presión parcial 21 %, mitad a 18.000 ft, remisión a Libro 02 cap. 4 | Libro 03 | comprobado sin cambio | Plenamente coherente con `02-factores-humanos/cap04`. |
| `06-procedimientos-operativos/cap01-requisitos-generales.qmd:56-63, 172` | Lista IMSAFE (8 h EASA / 12–24 h FAA) y post-it «Un solo "sí"» | `cap02:13-25` (`COH-03`) | **afectado** | El cuerpo es coherente (`cap01:59`), pero el post-it `:172` contradice la polaridad positiva de sus preguntas F y E (`:60-61`). |
| `06-procedimientos-operativos/cap03-tecnicas-de-planeo.qmd:91` | Oxígeno en onda (`SAO.OP.150` y `AMC1`) | `cap04:125-127` | comprobado sin cambio | Plenamente alineado. |
| `07-planificacion-rendimiento/cap05-monitoreo-del-vuelo-y-replanificacion-en-vuelo.qmd:75` | «Tiempo de Conciencia Útil» y remisión a Libro 02 cap. 4 | `cap04:50, 56` (`COH-03`) | **afectado** *(menor)* | Terminología «Tiempo de Conciencia Útil» frente a «Tiempo útil de conciencia». |
| `08-aeronave-sistemas/cap14-equipo-de-evacuacion-de-emergencia.qmd:31-44` | Oxígeno (`SAO.OP.150`, 5.000 ft atardecer, cánula 18.000 ft, EDS) y «tiempo de conciencia útil» | `cap04` (`COH-03`) | **afectado** *(menor)* | Alineado en sustancia y cifras; sólo ajustar «tiempo de conciencia útil» a «tiempo útil de conciencia». |

---

## Cobertura del syllabus

Contrastado directamente contra `AMC1 SFCL.130` y `AMC1 SFCL.135` en EASA *Easy Access Rules for Sailplanes* (`recursos/fuentes/easa/easa-easy-access-rules-sailplanes-2022-11.pdf`, pp. 65 y 77). A diferencia de otras asignaturas, el syllabus oficial SPL de *Human Performance* sólo enumera los cuatro epígrafes de nivel 2 sin subepígrafes desarrollados:

| Epígrafe oficial (AMC1 SFCL.130) | Estado | Evidencia en el libro | Observación |
| --- | --- | --- | --- |
| 2.1 Factores humanos: conceptos básicos (*Human factors: basic concepts*) | `cubierto` *(con mejoras en derivados)* | `cap01:1-124` | Muy bien cubiertos definición OACI, siniestralidad en planeador, modelo SHELL, queso suizo, error/violación, activo/latente, cadena del error, presión de grupo, cultura justa (`Reg. 376/2014`) y Maslow. Corregir figura `cadena-error` (`COH-01`) y reflejar queso suizo y error/violación en post-it/Anki (`COH-02`). |
| 2.2 Fisiología aeronáutica básica y mantenimiento de salud (*Basic aviation physiology and health maintenance*) | `parcial` | `cap02:1-255` | Muy completa cobertura de aptitud (`MED.A.020`), IMSAFE, visión, disbarismos, gas disuelto/buceo/donación, desorientación, cinetosis, CO, hipotermia, estrés, hiperventilación, fatiga, deshidratación, alcohol, medicación y dopaje. Faltan: técnica de escaneo por fijaciones cortas de ~10° y miopía de campo vacío (`PED-02`), bloque breve de aceleraciones `+Gz/−Gz` (`SYL-01`), reserva española sobre GMP (`NOR-02`) y contexto VFR sin horizonte artificial (`PED-01`). |
| 2.3 Psicología aeronáutica básica (*Basic aviation psychology*) | `cubierto` *(con mejoras pedagógicas y de Anki)* | `cap03:1-157` | Muy bien cubiertos percepción/atención/memoria, conciencia situacional, ADM/DECIDE, gestión de riesgos (PAVE y 3P), cinco actitudes peligrosas y antídotos, carga de trabajo, visión de túnel, *Aviate-Navigate-Communicate*, SRM, complacencia e indisciplina. Añadir micro-caso práctico de vuelo a vela (`PED-03`) y tarjetas Anki de pasos de DECIDE y antídotos (`COH-02`). |
| 2.4 Uso de oxígeno (*Use of oxygen*) | `cubierto` *(con correcciones técnicas y normativas)* | `cap04:1-184` | Excelente desarrollo de leyes de los gases (Dalton, Boyle, Henry), respiración, 4 clases de hipoxia, síntomas, TUC, hiperventilación y doctrina «oxígeno primero», `SAO.OP.150`/`AMC1`, flujo continuo vs. EDS, límite de cánula, seguridad del oxígeno y pulsioxímetro. Corregir `SAO.IDE.115`/`SAO.IDE.100(a)` (`NOR-01`), rehacer figura TUC por código (`TEC-01`), rehacer figura cianosis (`PED-04`) y completar post-it/Anki/glosario (`COH-02`). |

---

## Conciliación con la auditoría de octubre de 2026 y su seguimiento

Contrastado contra `recursos/auditorias/informe-auditoria-libro-02-factores-humanos-2026-10-01.md` y `recursos/auditorias/seguimiento-libro-02.md`:

| Hallazgo histórico (oct. 2026) | Estado conciliado hoy (dic. 2026) | Observación |
| --- | --- | --- |
| `TEC-01` (Maslow: seguridad no es la base) | **corregido y verificado** | Los cinco niveles están en orden en `cap01:109-113` y en la nueva figura `02-cap01-piramide-maslow.png` (sin el rótulo SMS). |
| `COH-01` (Figura IMSAFE: 24 h y polaridad) | **corregido y verificado** | Nueva `02-cap02-imsafe.jpg` con 8 h y polaridad unificada; en el Libro 06 se corrigió `cap01:59` pero quedó invertido el post-it `cap01:172` (`COH-03`). |
| `NOR-01` (Alcohol: AMC como límite legal) | **corregido y verificado** *(con matiz menor)* | `SAO.GEN.130 f)`, `SAO.GEN.135 b)`, `SERA.2020`, `AMC1` y Ley 209/1964 art. 31 bien diferenciados; ajustar «inferior a 0,2 g/l» a «no supere» en post-it/Anki (`NOR-03`). |
| `NOR-02` (Visión del color en LAPL) | **corregido y verificado** *(con precisiones menores)* | Corregido el error central; afinar referencia `AMC14 MED.B.095`, matiz comercial `MED.A.030 c) 4)` y habilitación nocturna sólo TMG (`NOR-03`). |
| `TEC-02` (Vigilancia antes de virar) | **parcial / requiere experto** | Corregido hacia el lado del viraje según FAA GFH; la secuencia exacta de DTO sigue abierta al FI(S). |
| `TEC-03` (DECIDE: pasos 4 y 5) | **corregido y verificado** | Orden correcto en `cap03:47-52`, `glosario.qmd:39` y nueva `02-cap03-decide.jpg`; faltan tarjetas Anki de los 6 pasos (`COH-02`). |
| `COH-02` (Figura TUC: «obligatorio» y cifras) | **parcial** | Cifras FAA y referencia correcta a `AMC1 SAO.OP.150` incorporadas, pero la figura se generó con IA y carece de escala real en ambos ejes (`TEC-01`). |
| `TEC-04` (Hiperventilación: no prohibir oxígeno) | **parcial / requiere experto** | Doctrina OACI/FAA «oxígeno primero» bien aplicada en `cap04:102-120` y `cap04.yml`; redacción clínica final pendiente de médico aeronáutico. |
| `TEC-05` (Límite cánula 18.000 ft) | **parcial / requiere experto** | Incorporado en `cap04:144`, post-it, Anki y Libro 08 `cap14:43`; validación operativa pendiente de FI(S) de onda. |
| `TEC-06`, `TEC-07`, `NOR-03`, `TEC-08`, `COH-05`, `TEC-10`, `NOR-05`, `COH-07`, `COH-08`, `TEC-13`, `TEC-14`, `TEC-15`, `TEC-17`, `COH-09`, `NOR-07` | **corregido y verificado** | Todos verificados en el texto actual (y `COH-05` + `COH-03` con buenas figuras nuevas de escaneo visual y queso suizo). En `NOR-04` (`MED.A.020`) se completaron los supuestos, pero faltó advertir que España no habilita a los GMP (`NOR-02`). |
| `COH-04` (Figura cadena del error) | **regresión parcial** | Se corrigió la distinción error latente/activo, pero la nueva figura introdujo un check verde `✓` contradictorio en «Pernos de las alas asegurados» (`COH-01`). |
| `SYL-01` (Ley de Henry, buceo y donación) | **parcial** | Incorporado con rigor en `cap02:87`, `cap04:15` y `glosario.qmd:45`, pero ausente de los resúmenes amarillos (`cap02`, `cap04`) y de los mazos Anki (`COH-02`). |
| `TEC-24` (Hipoxia histotóxica) | **parcial** | Corregido en `cap04:36`, post-it y Anki, pero quedó sin propagar a `glosario.qmd:60` y `en/02-human-performance/glossary.qmd:53` (`COH-02`). |
| `COH-13` (Cianosis y pulsioxímetro) | **parcial** | `02-cap04-pulsioximetro.jpg` excelente y sin marca; `02-cap04-cianosis.jpg` sigue semifotográfica y con escena incongruente + pie sin resolver (`PED-04`). |
| `PED-01` (Erratas y trato de usted) | **persistente** *(en registro)* | Sigue habiendo mezcla sistemática de *tú* y *usted* en `cap01`, `cap02` y `cap04` (`ED-01`). |
| `TEC-09`, `COH-06`, `TEC-11`, `NOR-06`, `TEC-12`, `TEC-16`, `TEC-18`, `TEC-19`, `TEC-20`, `PED-04`, `COH-12`, `TEC-22`, `TEC-23`, `TEC-27`, `PED-07` | **requiere experto / abierto** | Siguen correctamente registrados en las «Preguntas abiertas» de `seguimiento-libro-02.md` (nota: `02-cap02-curva-estres.png` y `02-cap03-vision-tunel.jpg` ya están bien resueltas gráficamente). |

---

## Lo que funciona

- **Adaptación auténtica al vuelo a vela:** los ejemplos y riesgos son genuinamente de planeador —pérdida/barrena en circuito, lanzamiento a torno, presión social del club, cinetosis programando el ordenador en térmica, CO en motoveleros (TMG) y tras el remolcador, frío en los pies sobre los pedales en onda invernal, autonomía de sistemas EDS frente a flujo continuo y limitación de cánula a 18.000 ft.
- **Rigor ejemplar en la jerarquía normativa en los puntos clave:** la explicación de `SAO.OP.150` frente a `AMC1 SAO.OP.150` (`cap04:125-132`) y de `SAO.GEN.130 f)`/`SERA.2020`/Ley 209/1964 frente a `AMC1 SAO.GEN.130(f) & SAO.GEN.135(b)` (`cap02:222-225`) es de referencia didáctica.
- **Calidad de la nueva serie gráfica:** 12 de las 15 figuras (`modelo-shell`, `queso-suizo`, `piramide-maslow`, `imsafe`, `escaneo-visual`, `cinetosis-fijacion`, `curva-estres`, `memoria-tipos`, `decide`, `vision-tunel` y `pulsioximetro`, más la geometría válida de `ilusiones-opticas`) presentan una estética coherente, limpia y perfectamente alineada con el texto.
- **Trazabilidad documental:** la incorporación de una sección bibliográfica propia de factores humanos y medicina aeronáutica (`bibliografia.qmd:71-97`) y la nota honesta sobre el alcance de la revisión ✓ de instructores (`reconocimientos.qmd:11`) otorgan gran solidez editorial al manual.

---

## Prioridades

1. **Prioridad 1 (Altas normativas, pedagógicas, técnicas y de coherencia):**
   - Corregir `NOR-01` (distinguir equipos de oxígeno portátiles vs. instalados permanentemente en `cap04:129` conforme a `SAO.IDE.100(a)(3)` y `CS 22.1441/1449`), `NOR-02` (advertir que España no habilita a los GMP y añadir AeMC en `cap02:10` y `cap02.yml:30`), `PED-01` (contextualizar desorientación espacial y ausencia de horizonte artificial en planeadores VFR en `cap02:105, 248` y `cap02.yml:62`), `PED-02` (añadir fijaciones cortas de ~10° / ≥ 1 s y miopía de campo vacío en `cap02:49-56`), `TEC-01` (rehacer `02-cap04-hipoxia-tiempo-conciencia.png` por código con escalas reales en ambos ejes), `COH-01` (corregir el check verde `✓` en `02-cap01-cadena-error.jpg`) y `COH-02` (corregir `glosario.qmd:60` + `en/` y completar post-it y mazos Anki con ley de Henry, buceo/donación 24 h, pasos de DECIDE, antídotos de actitudes peligrosas y queso suizo/violaciones).
2. **Prioridad 2 (Medias de rigor, cobertura, estructura y unidad editorial):**
   - Aplicar `NOR-03` (`MED.A.030 c) 4)`, `AMC14/AMC11 MED.B.095`, `SFCL.210` TMG y «no supere 0,2 g/l»), `TEC-02` (armonizar el mecanismo de la hiperventilación entre `cap02:175` y `cap04:90`, y retirar *black out* de `cap02:207`), `SYL-01` (añadir bloque breve de aceleraciones `+Gz/−Gz` en `cap02` y validar `cap04:163` con FI(S) de onda), `PED-03` (eliminar duplicaciones `cap02`/`cap03`/`cap04` y añadir un micro-caso resuelto de ADM en `cap03`), `PED-04` (rehacer `02-cap04-cianosis.jpg` en dibujo plano sin cabina abierta), `ED-01` (unificar al tuteo en `cap01`, `cap02` y `cap04`) y `COH-03` (limpiar `glosario.qmd`, desplegar siglas, corregir post-it IMSAFE en Libro 06 `cap01:172` y unificar «tiempo útil de conciencia»).
3. **Prioridad 3 (Pulido editorial y actualización):**
   - Aplicar `ED-02` (actualizar estadísticas de `cap01:34` a `ASR 2025`, citar `GM1 MED.A.020` en `cap02:233`, homogeneizar subíndices, espacios en `%`, comillas angulares, «al implicado» → «al piloto», revisar Código WADA 2027 al publicar en 2027 y retoques menores de figuras).

---

## Pendiente de verificar

Se mantienen las cuestiones abiertas dependientes de criterio de especialista registradas en `recursos/auditorias/seguimiento-libro-02.md:193-217`, más dos cuestiones operacionales surgidas en esta auditoría:

- **Médico aeronáutico:** redacción clínica final de hiperventilación y si el oxígeno puede agravar algún caso (`TEC-04`, `TEC-18`, `TEC-02`); uso de bolsa de mareo en cabina monoplaza (`COH-06`); umbral de SpO₂ y límites del pulsioxímetro (`TEC-19`); tasa realista de pérdida hídrica en cabina (`TEC-11`); signos del CO y ejemplos de hipoxia histotóxica (`TEC-23`, `TEC-24`); umbral nocturno único para toda la colección (5.000 vs. 8.000–9.000 ft, `COH-12` / Libro 01 `COH-09`); pie de `02-cap04-cianosis.jpg` («extremidades» vs. «labios y uñas»).
- **Instructor FI(S) con experiencia en onda / DTO:** validación de la técnica de salida de entrada inadvertida en nube para alumnos SPL sin horizonte artificial (`PED-01`, nueva); uso operativo real del pulsioxímetro en cabina monoplaza frente a llevarlo fijo en el índice todo el vuelo (`SYL-01`, nueva); mandos del EDS y flujo continuo ante sospecha de hipoxia y altitud práctica de mascarilla (`TEC-05`, `TEC-16`, `TEC-25`); secuencia exacta de vigilancia antes de virar (`TEC-02`); pertinencia del agujero negro para la SPL (`TEC-22`).
- **Especialista en factores humanos:** sobrecarga de trabajo (`TEC-12`), conciencia situacional como primer eslabón en vuelo a vela (`COH-08`), analogía de Selye a escala de minutos (`TEC-09`), interfaz L–L en Edwards 1972 (`TEC-20`) y visión de túnel atencional vs. periférica (`PED-04` histórico).
- **Autor / proveedor / AESA:** procedencia de la cita de Frank Borman (`PED-07`), especificación exacta del oxígeno de aviación frente al medicinal en España (`TEC-27`) y comprobación común de `FES(A)` en `reconocimientos.qmd:22`.

---

## Fuentes consultadas

| Fuente | Edición o vigencia | Apartados usados | Naturaleza | Fuerza | Consulta |
| --- | --- | --- | --- | --- | --- |
| EASA — *Easy Access Rules for Sailplanes* | Rev. sept. 2020 (PDF nov. 2022) | `AMC1 SFCL.130` (2.1–2.4), `AMC1 SFCL.135`, `SFCL.210`, `SFCL.215`, `SAO.GEN.130/135` + AMC/GM, `SAO.OP.150` + AMC1, `SAO.IDE.100/105/115`, `CS 22.1441/1449` | primaria | vinculante (IR) / no vinculante (AMC/GM/CS) | 2026-12-11 |
| Reglamento de Ejecución (UE) 2018/1976 | Consolidado `15.11.2021` (`02018R1976`) | `SAO.GEN.130`, `SAO.OP.150`, `SAO.IDE.100`, `SAO.IDE.115` | primaria | vinculante | 2026-12-11 |
| Reglamento (UE) n.º 1178/2011 (Parte MED) | Consolidado `30.04.2026` (`02011R1178`) | `MED.A.020`, `MED.A.030`, `MED.A.040`, `MED.B.055`, `MED.B.075`, `MED.B.095` | primaria | vinculante | 2026-12-11 |
| EASA — *AMC & GM to Part-MED* | Issue 2 (`2019/002/R`) + Amdt 1 (`2025/002/R`) | `GM1 MED.A.020`, `AMC11 MED.B.095`, `AMC14 MED.B.095`, `AMC1/AMC2 MED.B.070` | primaria | no vinculante (AMC/GM) | 2026-12-11 |
| Reglamento de Ejecución (UE) n.º 923/2012 (SERA) | Consolidado `01.05.2025` (`02012R0923`) | `SERA.2020` | primaria | vinculante | 2026-12-11 |
| Reglamento (UE) n.º 376/2014 | Consolidado `11.09.2018` (`02014R0376`) | Art. 2.12 (cultura justa) | primaria | vinculante | 2026-12-11 |
| Ley 209/1964, Penal y Procesal de la Navegación Aérea | BOE consolidado (`BOE-A-1964-21509`) | Art. 31 | primaria | vinculante | 2026-12-11 |
| AESA — Información oficial certificados médicos LAPL | Web oficial vigente a dic. 2026 | Autorización exclusiva a AeMC/AME (no GMP) en España | primaria | informativa oficial | 2026-12-11 |
| EASA — *Annual Safety Review* | 2019 y 2025 | Cap. 5 (*Sailplanes*), Figs. 65 y 67 (2019); Tablas 5.1–5.2 y Figs. 5.1–5.6 (2025) | primaria | estadística oficial | 2026-12-11 |
| OACI — *Manual of Civil Aviation Medicine* (Doc 8984) | 3.ª ed., 2012 | Parte II cap. 1 (Tabla II-1-2, hipoxia, descompresión) y p. 564 (hiperventilación, donación) | primaria | orientación internacional | 2026-12-11 |
| FAA — *Pilot's Handbook of Aeronautical Knowledge* (FAA-H-8083-25C) | 2023 | Cap. 17 (pp. 17-4 y 17-5, Fig. 17-1 TUC, hiperventilación) | secundaria (otra jurisdicción) | formativa no vinculante | 2026-12-11 |
| FAA — *Aeronautical Information Manual (AIM)* | Cap. 8, sec. 1 (2026) | `8-1-2`, `8-1-3`, `8-1-6` (visión nocturna, hiperventilación, escaneo 10° / 16 s) | secundaria (otra jurisdicción) | formativa no vinculante | 2026-12-11 |
| FAA — `AC 61-107B CHG 1` y `AC 90-48E` | 2015 / 2022 | Fig. 2-3 (TUC), descompresión; Tabla 1 (`12,5 s`), secciones `8.1.4–8.1.5` | secundaria (otra jurisdicción) | formativa no vinculante | 2026-12-11 |
| FAA CAMI — *Oxygen Equipment: Use in General Aviation Operations* | Folleto CAMI | Oxígeno ABO vs. medicinal, cánula 18.000 ft, flujo continuo 25.000/28.000 ft | secundaria (otra jurisdicción) | formativa no vinculante | 2026-12-11 |
| Mountain High — *EDS-2G Operating Manual* | Manual de fabricante | Cánula hasta 18.000 ft, mascarilla por encima, pilas AA | primaria (equipo) | documentación técnica | 2026-12-11 |
| WADA — *World Anti-Doping Code* | Ed. 2021 (vigente) y ed. 2027 (entrada en vigor `01.01.2027`) | Vigencia y papel de CELAD / FAI / AUT | primaria (deportiva) | vinculante en competición FAI | 2026-12-11 |

---

## Alcance y límites

- **Fuentes revisadas:** todos los `.qmd` en español del libro 02, las 15 figuras de `02-factores-humanos/imagenes/` y sus fichas de `prompts/`, los 4 mazos Anki de `tools/anki/mazos/02-factores-humanos/` y rastreo de derivados en los otros ocho libros y en `en/02-human-performance/`.
- **Fuera de alcance:** inspección visual página a página del PDF/EPUB compilado (requiere compilación con Quarto/Typst), revisión del banco de examen y lecciones en `examenes/`, guiones de audiolibro y auditoría lingüística completa de la edición inglesa `en/02-human-performance/`.
- **Límite de competencia:** esta auditoría documental, pedagógica y editorial no sustituye la validación de un médico aeronáutico, un instructor FI(S) con experiencia en vuelo de onda, un especialista en factores humanos ni la interpretación oficial de AESA o EASA en las cuestiones abiertas.
