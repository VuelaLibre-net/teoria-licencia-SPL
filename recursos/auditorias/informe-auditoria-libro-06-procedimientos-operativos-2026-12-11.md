# Auditoría del libro 06: *Procedimientos Operativos*

**Libro:** 06. Procedimientos Operativos  
**Fuente:** `06-procedimientos-operativos/`: `cap01`…`cap08-*.qmd`, `licencia.qmd`, `dedicatoria.qmd`, `epigrafe.qmd`, `reconocimientos.qmd`, `introduccion.qmd`, `apendice-syllabus-oficial-easa---procedimientos-operativos.qmd`, `glosario.qmd`, `bibliografia.qmd`, `colofon.qmd`, `contracubierta.qmd`  
**Versión:** `1.0-rc.6` (`06-procedimientos-operativos/_quarto.yml:6`), más los ajustes registrados en `[En curso]` de `CHANGELOG-06.md` (entrada de turbulencia de estela en glosario, reconocimientos y ediciones de bibliografía)  
**Estado editorial:** Candidato de versión (`make estados`)  
**Fecha:** 2026-12-11  
**Modalidad:** completa (pedagógica, editorial y de rigor técnico/normativo sobre todo el libro)  
**Base de comparación:** `main` en `a4dc6ae` (no existe informe de auditoría previo del libro 06 en `recursos/auditorias/`)  
**Verificación externa:** completa en las fuentes primarias europeas y manuales técnicos de referencia vigentes a 2026-12-11, verificados en copia íntegra local en `recursos/fuentes/` y consultas web complementarias: Reglamento de Ejecución (UE) 2018/1976 (Part-SAO y Part-SFCL, consolidado a 2021-11-15), EASA *Easy Access Rules for Sailplanes* (ed. nov. 2022, con `AMC1 SFCL.130`, `AMC1 SFCL.135`, Part-SAO/SFCL y **CS-22** Amendment 3 / `ED Decision 2021/013/R`), Reglamento de Ejecución (UE) n.º 923/2012 — SERA (consolidado a 2025-05-01), FAA *Glider Flying Handbook* (`FAA-H-8083-13B`, 2024), FAA *Pilot's Handbook of Aeronautical Knowledge* (`FAA-H-8083-25C`, 2023), FAA `AC 90-48E` (2022), FAA `AC 90-23G` (2014), Helmut Reichmann (*Cross-Country Soaring* / *Vuelo sin motor: técnicas avanzadas*), FLARM Technology (Classic FLARM vs. PowerFLARM) y documentación de fabricantes (DG Flugzeugbau sobre amerizaje, Tost Flugzeuggerätebau, Alexander Schleicher ASK 21). Quedan cuatro cuestiones de doctrina operativa y técnica de pilotaje (dirección de salto en barrena y desprendimiento de cúpula, uso de aerofrenos en *flutter*, umbrales/alabeos de retorno tras rotura de cable y prelación barbecho/rastrojo) señaladas para validación de `FI(S)` / `FE(S)` o especialista en paracaídas de emergencia.

**Derivados revisados:**
- mazos Anki `tools/anki/mazos/06-procedimientos-operativos/cap01.yml`…`cap08.yml` (**74 tarjetas vivas**);
- inspección visual directa de las **20 figuras** de `06-procedimientos-operativos/imagenes/`;
- `06-procedimientos-operativos/index.typ` (verificación de maqueta Typst/PDF, referencias cruzadas, tablas y listas);
- edición inglesa `en/06-operational-procedures/` (rastreada como derivado de propagación, no auditada como traducción);
- banco de examen local (`examenes/lecciones/06-procedimientos-leccion-01.md`…`08.md` y `examenes/oficial/06-procedimientos-examen-50.md`) y remisiones cruzadas en los 9 libros de la colección (`01`…`09`).

---

## Resumen ejecutivo

El libro 06 (*Procedimientos Operativos*) ofrece un manual muy bien enfocado a la práctica real del piloto de planeador: combina criterios de decisión claros (escalera `600 / 450 / 300 m` en fuera de campo, las 5 reglas del torno, *emergency briefing*, listas europeas `CB-SIFT-CBE` y `FUSTALL` emparejadas con las tradicionales españolas `CRISE` y `WULF`, comportamiento de los buitres ibéricos, doctrina moderna de amerizaje con tren extendido), sigue exactamente los 8 epígrafes de `AMC1 SFCL.130` (`6.1`–`6.8`) y mantiene las 14 remisiones entrantes desde otros libros de la colección y los cuatro preliminares comunes alineados byte a byte con el libro 01.

Esta auditoría no detecta ningún bloqueante normativo de norma derogada, pero sí **11 hallazgos de severidad alta** —7 errores técnicos/físicos o de seguridad en el texto, 3 figuras con errores técnicos o pedagógicos graves y 1 hallazgo normativo en documentación— que deben corregirse antes de cerrar la versión `1.0`:

- **Rigor técnico y seguridad en el texto (7 altas):**
  1. **Centrado de térmicas invertido (`TEC-01`, `cap03:35,111`):** la *Regla de oro* y el resumen post-it prescriben *«Cierra el viraje cuando el vario sube, ábrelo cuando baja»*, exactamente al revés del propio cuerpo (`cap03:28`), de `@fig-06-cap03-centrado-termica` y de la regla clásica de Reichmann (abrir/aplanar cuando mejora el ascenso para avanzar hacia el núcleo; cerrar cuando empeora).
  2. **Infravaloración en un factor de 4 del tiempo de evasión de colisiones (`TEC-02`, `cap06:23-30`):** «La regla de los 3 segundos» afirma que bastan `1,5 s` de reacción humana + `1,5 s` de respuesta del planeador (`> 250 m` a `300 km/h` de cierre), contradiciendo frontalmente la fuente primaria `FAA AC 90-48E` (Tabla 1: **`12,5 segundos`** = `10,5 s` humanos + `2,0 s` aeronave → **`1.042 m`** a `300 km/h`) y al propio Libro 2 (`02-factores-humanos/cap02:64`).
  3. **Física invertida del cable flojo (`TEC-03`, `cap02:111`):** afirma que el cable se afloja *«cuando el planeador **desacelera**»*, cuando desacelerar **tensa** el cable y lo que produce seno es que el planeador **acelere** o se acerque al remolcador (contradiciendo además el propio `cap02:115-116`).
  4. **Bloqueo de Pitot y toma estática incompleto y con riesgo crítico omitido (`TEC-04`, `cap07:109-114`):** confunde obstrucción parcial y total del tubo Pitot (*«de forma invertida, actuando como un altímetro»*) y **omite el peligro mortal del bloqueo estático en aproximación**: al descender, el anemómetro marca **más velocidad de la real**, induciendo la pérdida cerca del suelo (`FAA-H-8083-25C`, pp. 8-10 a 8-11).
  5. **Uso incondicional de aerofrenos en *flutter* (`TEC-05`, `cap07:102,164,186`, `parcial` / `requiere experto`):** ordena *«sube el morro suavemente y abre los aerofrenos»* sin advertir las limitaciones de apertura de aerofrenos a velocidades próximas o superiores a $V_{NE}$ ni la reducción del factor de carga límite a **`+3,5 g`** con aerofrenos extendidos (`CS 22.345(a)`).
  6. **Aritmética contradictoria en la altura mínima de abandono (`150 m`) y espera de 3 s (`TEC-06`, `cap08:28-34,47`):** declara que el abandono consume `100 m` y deja `50 m` de margen, cuando el paracaídas necesita `50–90 m` para abrirse (margen insuficiente o negativo) y además ordena contar «mil uno, mil dos, mil tres» (`~44–90 m` adicionales de caída libre) sin excepción de baja altura.
  7. **Salto «hacia el lado interior de la rotación» en barrena (`TEC-07`, `cap08:46,109`, `requiere experto`):** prescribe de forma categórica saltar hacia el interior de la rotación y empujar la cúpula «desde el borde de salida hacia adelante» (`cap08:44`), cuando la fuerza centrífuga expulsa hacia el exterior y la doctrina mayoritaria de seguridad advierte del riesgo de impacto con el fuselaje/cola al saltar hacia el eje interior; la cinemática de cúpula depende además de cada AFM.
- **Figuras con errores graves de física o procedimiento (3 altas confirmadas):**
  8. **`06-cap07-lastre-asimetrico.png` (`TEC-08`, `cap07:146`):** contradicción física directa entre dibujo y rótulos: rotula el ala izquierda como *«Ala con agua retenida: más pesada, cae»*, pero dibuja el planeador inclinado hacia la **derecha** (ala pesada *arriba*, ala ligera *abajo*) y señala con la flecha azul una deflexión **hacia abajo** del alerón del ala ligera (que inclinaría aún más hacia el ala pesada).
  9. **`06-cap07-emergencia-altura.jpg` (`TEC-09`, `cap02:208`, `cap07:34,45`):** prometida para *ambos* métodos de lanzamiento, pero omite el torno; Panel 3 fija `200 pies` (`61 m`) frente a `70 m` (`230 ft`) del texto con flechas contradictorias; Panel 4 ordena **«A 800 pies sobre la pista [244 m], gire contra el viento para invertir el rumbo y aterrice con viento de cola»**, contradiciendo `cap07:43` (circuito normal de cara al viento por encima de `150 m`), y repite la errata *«Aterríce»* en tres paneles.
  10. **`06-cap04-resbale-lateral.png` (`TEC-10`, `cap04:95`):** lámina **huérfana** (sin `@fig-`) sobre *«Errores durante el viraje: El derrape y el resbale»* (materia del Libro 5 cap. 4), que no ilustra el resbale lateral intencionado de aproximación y propone corregir un derrape aumentando alabeo (desaconsejado a baja altura).
- **Rigor normativo en documentación (1 alta confirmada):**
  11. **`NOR-01` (`cap01:17,23-33,85,170`):** presenta `Part-SFCL` y `Part-SAO` como *«Dos reglamentos»* (son Anexos III y II del mismo **Reglamento de Ejecución (UE) 2018/1976**), omite el plan de vuelo ATS (`SAO.GEN.155(a)(2)`), la declaración `SAO.DEC.100` (`SAO.GEN.155(b)`) y el certificado de ruido (`SAO.GEN.155(c)(4)`), no distingue la validez de copias/formato electrónico (`SAO.GEN.155(a)`, `AMC1 SAO.GEN.155(b)`, `AMC1 SFCL.045(a)(4)`) y añade en el post-it documentación de alumno atribuida a `SFCL.125` (es `SFCL.045(b)`) sin desarrollarla en el cuerpo.

A ello se suman **8 hallazgos medios** (confusión FLARM clásico vs. PowerFLARM/ADS-B; redacción de racha en aproximación y salida de resbale; alturas y alabeos de retorno en torno vs. aerotow; matices técnicos en sustentación «dinámica», MacCready, estela, viento cruzado, fuego en motor retráctil, barbecho/rastrojo y equivalencia de impacto del paracaídas; contradicciones cuerpo–post-it–Anki incluida la regresión «Un solo sí» de IMSAFE y «diedro con alabeo»; defectos en otras 6 figuras como PIO en despegue, circuito de 3 tramos y PLF sin paracaídas; lagunas parciales de syllabus incluida la **ausencia del tren atascado prometido en `introduccion.qmd:7`** y del **sentido de giro en térmica**; y problemas de maqueta en `index.typ` y Anki: 5 figuras huérfanas, 3 títulos de tabla perdidos en PDF, 2 listas aplanadas en `cap07` y errores HTML en Anki) y **2 hallazgos bajos** (`PED-02` y `ED-02`).

| Dimensión | Veredicto | Motivo breve |
| --- | --- | --- |
| Calidad pedagógica | **requiere correcciones** | Excelente voz de vuelo a vela y criterios de decisión, pero la regla de oro/post-it de térmicas está invertida (`TEC-01`), la aritmética del salto contradice los propios datos (`TEC-06`), 3 figuras graves + 6 secundarias confunden el modelo mental (`TEC-08`–`TEC-10`, `PED-01`) y falta el procedimiento de tren atascado prometido en la introducción (`SYL-01`). |
| Calidad editorial | **requiere correcciones** | Preliminares comunes idénticos byte a byte y 14 remisiones externas exactas, pero hay 5 figuras huérfanas, 3 pies de tabla perdidos en `index.typ`, 2 listas mal indentadas en `cap07`, 0 de 20 figuras con `fig-alt` y fallos de renderizado HTML en Anki (`ED-01`, `ED-02`). |
| Fiabilidad técnica y normativa | **requiere correcciones** *(verificación normativa completa; 4 consultas operacionales a `FI(S)` / especialista)* | 7 errores técnicos/seguridad altos en el texto (`TEC-01`–`TEC-07`), 3 figuras graves (`TEC-08`–`TEC-10`), imprecisiones de Part-SAO/SFCL (`NOR-01`), FLARM vs. PowerFLARM (`TEC-11`), racha/resbale (`TEC-12`) y matices técnicos en `cap03`–`cap08` (`TEC-13`, `TEC-14`). |
| Cobertura del syllabus | **correcto con mejoras** | Los 8 epígrafes de `AMC1 SFCL.130` (`6.1`–`6.8`) se mapean 1 a 1 con los 8 capítulos; faltan `SAO.OP.135/140/145`, `SFCL.155` (habilitación de lanzamientos), sentido de giro en térmica y alcance `SERA.3210(c)(3)(i)`, fallo de tren de aterrizaje y tráfico mixto/vuelo en nube (`SYL-01`). |
| Coherencia y derivados | **requiere correcciones** | Regresión de «Un solo sí» en post-it/Anki de `cap01`, omisión de «bajo y a la izquierda» en post-it/Anki de `cap02`, contradicción directa `3 s` vs. `12,5 s` con el Libro 2 (`TEC-02`), «diedro con alabeo» en `cap07:163`, omisiones críticas en 4 tarjetas Anki (`COH-01`) y propagación confirmada a `en/06-operational-procedures/` y banco de examen local. |

**Recomendación editorial:** **`apto con correcciones`.** La estructura por escenarios y el criterio práctico del manual son muy sólidos, pero las 11 incidencias altas —en especial las reglas invertidas de centrado de térmicas y cable flojo, la contradicción de `3 s` frente a `12,5 s`, el bloqueo estático, la aritmética/dirección de salto en paracaídas y las 3 figuras con errores graves— requieren corrección y validación de `FI(S)` antes de publicar la versión `1.0`.

### Veredicto por capítulo

| Cap. | Título | Peor hallazgo | Recomendación |
| --- | --- | --- | --- |
| 01 | Requisitos generales | alta (`NOR-01`); media (`COH-01`, `SYL-01`, `ED-01`); baja (`PED-02`, `ED-02`) | apto con correcciones |
| 02 | Métodos de lanzamiento | alta (`TEC-03`, `TEC-09`); media (`TEC-13`, `COH-01`, `PED-01`, `SYL-01`, `ED-01`); baja (`ED-02`) | apto con correcciones |
| 03 | Técnicas de planeo | alta (`TEC-01`); media (`TEC-14`, `SYL-01`, `ED-01`); baja (`ED-02`) | apto con correcciones |
| 04 | Circuitos y aterrizaje | alta (`TEC-10`); media (`TEC-12`, `COH-01`, `PED-01`, `ED-01`); baja (`PED-02`, `ED-02`) | apto con correcciones |
| 05 | Aterrizaje fuera de campo (*outlanding*) | media (`TEC-14`, `SYL-01`, `ED-01`); baja (`PED-02`, `ED-02`) | apto con mejoras |
| 06 | Procedimientos operativos especiales y peligros | alta (`TEC-02`); media (`TEC-11`, `TEC-14`, `COH-01`, `PED-01`, `SYL-01`); baja (`PED-02`, `ED-02`) | apto con correcciones |
| 07 | Procedimientos de emergencia | alta (`TEC-04`, `TEC-05`, `TEC-08`, `TEC-09`); media (`TEC-13`, `TEC-14`, `COH-01`, `SYL-01`, `ED-01`); baja (`ED-02`) | apto con correcciones |
| 08 | Uso y aterrizaje con paracaídas de emergencia | alta (`TEC-06`, `TEC-07`); media (`TEC-14`, `PED-01`, `ED-01`); baja (`ED-02`) | apto con correcciones |
| — | Introducción | media (`SYL-01`: promete fallo de tren ausente en `cap07`) | apto con mejoras |
| — | Apéndice (Syllabus oficial EASA) | baja (`ED-02`: falta formato de examen `10 preg., 20 min` y guion/mayúscula) | apto con mejoras |
| — | Glosario | baja (`ED-02`: definición parcial de paracaídas de emergencia) | apto con mejoras |
| — | Bibliografía | media (`ED-01`: añadir `FAA AC 90-48E`, `AC 90-23G` y nota DG) | apto con mejoras |
| — | Preliminares comunes | — | apto |

---

## Hallazgos

Los hallazgos se ordenan por severidad y, dentro de ella, por orden de aparición en el libro. Los defectos menores de ortotipografía, unidades, accesibilidad y formato se agrupan en `ED-02`.

### Bloqueante

Ninguno.

---

### Alta

#### [NOR-01] Imprecisiones normativas sobre Part-SAO/Part-SFCL y documentación obligatoria a bordo y en tierra

**Categoría:** normativa  
**Dimensiones afectadas:** normativa, coherencia, syllabus  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `06-procedimientos-operativos/cap01-requisitos-generales.qmd:17,23-33,85,170`

> `cap01:17`: Dos reglamentos se reparten la tarea: **Part-SFCL** (SFCL.045) fija los documentos del piloto, y **Part-SAO** (SAO.GEN.155) los de la aeronave.  
> `cap01:25`: * **Licencia del piloto (SPL (Sailplane Pilot Licence)):** original y en vigor. Una fotocopia no tiene validez legal.  
> `cap01:33`: El resto de los papeles de la aeronave —certificado de matrícula, certificado de aeronavegabilidad con sus anexos, ARC, licencia de radio si lleva equipo, certificado del seguro y diario de a bordo— no necesitan volar contigo: SAO.GEN.155 exige que estén disponibles en el aeródromo o lugar de operación.  
> `cap01:85`: Según el Reglamento (UE) 2018/1976, el titular de una SPL...  
> `cap01:170`: Si eres alumno, en las travesías en solitario lleva el médico, el DNI y la prueba de la autorización de tu instructor (SFCL.125).

**Problema:** Se acumulan cuatro inexactitudes normativas en la sección de documentación:
1. **`Part-SFCL` y `Part-SAO` no son dos reglamentos distintos** (`cap01:17`): son dos anexos (Anexo III y Anexo II, respectivamente) del mismo **Reglamento de Ejecución (UE) 2018/1976** (Part-SFCL se incorporó mediante el Reglamento de Ejecución (UE) 2020/358). Además, `cap01:85` omite «de Ejecución» en el título del reglamento.
2. **Omisiones en la lista de `SAO.GEN.155`:** en `cap01:23-31` faltan los **detalles del plan de vuelo ATS presentado** cuando sea exigible conforme a la Sección 4 de SERA (`SAO.GEN.155(a)(2)`) y la **copia de la declaración** cuando sea exigible conforme a `SAO.DEC.100` (`SAO.GEN.155(b)`); y en `cap01:33` falta el **certificado de ruido** si se ha expedido para un planeador motorizado (`SAO.GEN.155(c)(4)`).
3. **Originales frente a copias y formato electrónico:** es correcto exigir el original de la licencia SPL (`SFCL.045(a)(1)`), pero el texto no aclara que los documentos de la aeronave enumerados en `SAO.GEN.155(a)` y `(c)` pueden llevarse **«como originales o copias»** (incluso en **soporte electrónico** fiable según `AMC1 SAO.GEN.155(b)`), y que los datos del libro de vuelo (`SFCL.045(a)(4)`) admiten extractos o copias en papel o formato electrónico (`AMC1 SFCL.045(a)(4)`).
4. **Contenido ausente en el cuerpo y cita imprecisa en el post-it (`cap01:170`):** los documentos del alumno en travesías en solitario aparecen por primera vez en el resumen sin haberse explicado en el desarrollo, y la obligación de portarlos está en **`SFCL.045(b)`** (que exige el médico, el DNI/documento con foto y la prueba de la autorización de `SFCL.125(a)`).

**Impacto:** El alumno interioriza una arquitectura normativa errónea, puede fallar preguntas tipo test sobre `SAO.GEN.155(a)(2)`, copias electrónicas o `SFCL.045(b)` y recibe en el resumen un requisito que no vio explicado en el cuerpo.

**Evidencia:** Reglamento de Ejecución (UE) 2018/1976 consolidado a 2021-11-15 y EASA *Easy Access Rules for Sailplanes* (nov. 2022, `recursos/fuentes/easa/easa-easy-access-rules-sailplanes-2022-11.pdf`):
- `SAO.GEN.155(a)` (p. 37): *«All of the following documents, manuals and information shall be carried on each flight as originals or copies: (1) the AFM... (2) details of the filed ATS flight plan, when required... (3) current and suitable aeronautical charts... (4) any other documentation... (5) procedures and visual signals information for use by intercepting and intercepted aircraft.»* `(b)` copia de declaración `SAO.DEC.100`; `(c)(4)` *«the noise certificate, if a noise certificate has been issued for a powered sailplane»*; `AMC1 SAO.GEN.155(b)` (p. 38): *«An electronic storage medium should be acceptable if accessibility, usability and reliability can be assured.»*
- `SFCL.045(a)–(b)` y `AMC1 SFCL.045(a)(4)` (p. 60): *«Student pilots shall carry on all solo cross-country flights: (1) the documents as specified in paragraphs (a)(2) and (a)(3); (2) evidence of the authorisation required by point SFCL.125(a).»* Consulta: `2026-12-11`.

**Propuesta:**
- En `cap01:17`, escribir: *«Dos anexos del mismo Reglamento de Ejecución (UE) 2018/1976 se reparten la tarea: **Part-SFCL** (Anexo III, `SFCL.045`) fija los documentos del piloto, y **Part-SAO** (Anexo II, `SAO.GEN.155`) los de la aeronave.»*
- Completar `cap01:23-33` con el plan de vuelo ATS presentado (cuando proceda), la declaración `SAO.DEC.100` (en operaciones comerciales declaradas), el certificado de ruido (si existe en motoveleros) y la validez de copias/formato electrónico (`SAO.GEN.155(a)` y `AMC1 SAO.GEN.155(b)` / `AMC1 SFCL.045(a)(4)`).
- Incorporar en el cuerpo un breve párrafo con los documentos del alumno en travesías en solitario (`SFCL.045(b)`, autorización de `SFCL.125(a)`) y ajustar `cap01:85` («Reglamento de Ejecución (UE) 2018/1976») y `cap01:170` (`SFCL.045(b)` / `SFCL.125(a)`).

**Derivados afectados:** resumen (`cap01:170`), Anki (`tools/anki/mazos/06-procedimientos-operativos/cap01.yml:25-33`), edición inglesa (`en/06-operational-procedures/cap01-general-requirements.qmd:22,175`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-06.md`.

---

#### [TEC-03] Física invertida del cable flojo (*slack line*) en remolque por avión

**Categoría:** técnica  
**Dimensiones afectadas:** técnica, pedagogía, coherencia  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `06-procedimientos-operativos/cap02-metodos-de-lanzamiento.qmd:111`

> `cap02:111`: El peligro reside en que, cuando el planeador desacelera y el cable se afloja, la cuerda puede enredarse en las alas o en el tren del planeador. Además, al acelerar de nuevo, el cable se tensará de golpe, provocando un tirón violento (**snap**) que puede romper el fusible de seguridad o causar daños estructurales en el planeador o en el remolcador.

**Problema:** La relación causal física está **invertida**. En un remolque por avión, si el planeador **desacelera** respecto al remolcador, se distancia de él y el cable se **tensa** (no se afloja). El cable se afloja (*slack line*) cuando el planeador **acelera** por encima de la velocidad del remolcador (por ejemplo al picar para bajar desde una posición demasiado alta), cuando **recorta por el interior** del viraje del remolcador o cuando el remolcador reduce bruscamente potencia/velocidad. De hecho, el propio texto cuatro líneas después contradice `:111` al explicar correctamente que el seno se corrige reabsorbiendo *«el exceso de velocidad»* (`cap02:115`) y que el resbale o los aerofrenos *«ralentizarán el planeador y estirarán el cable»* (`cap02:116`).

**Impacto:** El alumno construye un modelo físico al revés sobre qué provoca un cable flojo y puede dudar en vuelo sobre si debe frenar o acelerar al ver combarse el cable.

**Evidencia:** FAA, *Glider Flying Handbook* (`FAA-H-8083-13B`, 2024, `recursos/fuentes/faa/faa-h-8083-13b-glider-flying-handbook-2024.pdf`, cap. 7, p. 7-14 y cap. 8, p. 8-7): *«As a result, the glider pilot pitches the glider over to regain the proper tow position. A resulting increase in airspeed creates the slack tow line.»* (Fig. 8-8: *«Glider, having risen too high above towplane, dives toward towplane, inducing slack towline.»*). Consulta: `2026-12-11`.

**Propuesta:** Sustituir `cap02:111` por: *«El peligro reside en que, cuando el planeador se acerca al remolcador (por exceso de velocidad, por recortar un viraje o por reducción de potencia del avión tractor) y el cable pierde tensión, la cuerda puede enredarse en las alas o en el tren. Al separarse de nuevo ambas aeronaves, el cable se tensará de golpe, provocando un tirón violento (**snap**) que puede romper el fusible de seguridad o causar daños estructurales en el planeador o en el remolcador.»*

**Derivados afectados:** edición inglesa (`en/06-operational-procedures/cap02-launch-methods.qmd:116`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-06.md`.

---

#### [TEC-01] Regla de centrado de térmicas invertida en la *Regla de oro* y el resumen post-it

**Categoría:** técnica  
**Dimensiones afectadas:** técnica, pedagogía, coherencia  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `06-procedimientos-operativos/cap03-tecnicas-de-planeo.qmd:35,111` (en contraste con `:28` y `@fig-06-cap03-centrado-termica`)

> `cap03:28`: Observa el vario durante el giro: si el ascenso es mayor en un sector del círculo, el núcleo está desplazado hacia ese lado. Ensancha el viraje durante 2-3 segundos en esa dirección —reduciendo el alabeo momentáneamente— y vuelve a cerrarlo.  
> `cap03:35`: Una vez establecido el giro, no inviertas nunca el sentido: ajusta. **Cierra el viraje cuando el vario sube, ábrelo cuando baja.**  
> `cap03:111`: **Cierra el viraje cuando el vario sube, ábrelo cuando baja.** Con práctica, este ciclo se vuelve automático.

**Problema:** La frase destacada en la *Regla de oro* (`cap03:35`) y repetida en el post-it (`cap03:111`) es **exactamente opuesta** a la aerodinámica del centrado de térmicas, al desarrollo del propio `cap03:28` y a la figura `06-cap03-centrado-termica.jpg` (que muestra abrir/enderezar el círculo hacia el lago donde la ascendencia es máxima). Según el método clásico de Helmut Reichmann (obra incluida en `bibliografia.qmd:73`), para desplazar el centro del círculo hacia el núcleo se hace exactamente lo contrario:
- **Cuando el ascenso mejora (el vario sube):** **abre / aplana el viraje** (reduce alabeo durante unos segundos) para desplazarte hacia la zona de mayor ascendencia.
- **Cuando el ascenso empeora (el vario baja):** **cierra el viraje** (aumenta el alabeo) para salir cuanto antes del borde débil o descendente y volver hacia el núcleo.

*(Solo cuando el piloto ya está centrado en un núcleo muy estrecho mantiene un alabeo cerrado constante; pero como regla de ajuste en función de si el vario sube o baja durante el círculo, «cerrar cuando sube y abrir cuando baja» expulsa sistemáticamente al planeador del núcleo hacia el aire descendente.)*

**Impacto:** El alumno memoriza desde el post-it y el recuadro *Regla de oro* una maniobra inversa que le hace perder térmicas sistemáticamente en vuelo y contradice el párrafo y la figura inmediatamente anteriores.

**Evidencia:** Helmut Reichmann, *Cross-Country Soaring* / *Vuelo sin motor: técnicas avanzadas* (Paraninfo, 1992, método 3 de centrado): *«Climb improves → flatten/decrease bank (shallow); climb deteriorates → steepen/increase bank.»* Coherente con la figura de desplazamiento de círculo de FAA *Glider Flying Handbook* (`FAA-H-8083-13B`, cap. 10) reproducida en `06-cap03-centrado-termica.jpg`. Consulta: `2026-12-11`.

**Propuesta:** Corregir `cap03:35` y `cap03:111` (y sus derivados en Anki y `en/`) a: *«**Abre (aplana) el viraje cuando el ascenso mejora** para desplazarte hacia el núcleo, y **ciérralo cuando el ascenso empeora** para volver hacia la zona buena.»* Añadir además una frase en `cap03:28` que enseñe a leer `@fig-06-cap03-centrado-termica` (uso de la referencia visual del «lago» y del ala alta).

**Derivados afectados:** resumen (`cap03:111`), Anki (`tools/anki/mazos/06-procedimientos-operativos/cap03.yml` — comprobar `centrado-de-termica`), banco de examen local (`examenes/lecciones/06-procedimientos-leccion-03.md`, `examenes/oficial/06-procedimientos-examen-50.md`), edición inglesa (`en/06-operational-procedures/cap03-soaring-techniques.qmd:40,116`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-06.md`.

---

#### [TEC-10] Figura `06-cap04-resbale-lateral.png` inadecuada (errores en viraje en lugar de resbale de aproximación), huérfana y con corrección arriesgada a baja altura

**Categoría:** técnica  
**Dimensiones afectadas:** técnica, pedagogía, coherencia  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `06-procedimientos-operativos/cap04-circuitos-y-aterrizaje.qmd:78-96` y `06-procedimientos-operativos/imagenes/06-cap04-resbale-lateral.png`

> `cap04:95`: `![Errores durante el viraje: El derrape y el resbale.](imagenes/06-cap04-resbale-lateral.png){#fig-06-cap04-resbale-lateral}`

**Problema:** La inspección visual de `06-cap04-resbale-lateral.png` revela tres defectos graves:
1. **No ilustra el tema del apartado:** el apartado `cap04:78-99` enseña a **ejecutar deliberadamente un resbale lateral (*sideslip* / *forward slip*)** en aproximación recta para perder altura sin ganar velocidad. Sin embargo, la figura pertenece a la aerodinámica básica del viraje (Libro 5, cap. 4): muestra tres columnas tituladas `VIRAJE DERRAPANDO`, `VIRAJE COORDINADO` y `VIRAJE RESBALANDO`, explicando cómo *corregir* errores de coordinación en giro.
2. **Propuesta de corrección arriesgada en contexto de aproximación:** bajo `VIRAJE DERRAPANDO` (donde el planeador ya está inclinado), la figura indica *«Desplazamos la palanca hacia el hueco de la bola, desplazamos la palanca hacia donde indica la lana»* (aumentar el alabeo para coordinar un derrape), lo cual en un viraje de circuito a baja altura incrementa el factor de carga y la velocidad de pérdida en vez de reducir pedal/recuperar coordinación con seguridad.
3. **Figura huérfana:** `#fig-06-cap04-resbale-lateral` no se cita con `@fig-` en ninguna línea del libro.

**Impacto:** El alumno confunde el resbale involuntario en viraje con el resbale lateral intencionado de aproximación y carece de un esquema visual de los mandos cruzados (ala baja al viento + pedal contrario) y la trayectoria recta resultante.

**Evidencia:** FAA, *Glider Flying Handbook* (`FAA-H-8083-13B`, 2024, cap. 7, p. 7-36, *Forward Slip* y *Sideslip*): distingue expresamente la maniobra deliberada de aproximación (*forward slip* / *sideslip*, manteniendo trayectoria recta con ala baja y timón opuesto) de los errores involuntarios de coordinación en viraje (*slip*/*skid*, cap. 3 y 4). Consulta: `2026-12-11`.

**Propuesta:** Retirar provisionalmente o sustituir `06-cap04-resbale-lateral.png` por un esquema de **resbale lateral en aproximación** (trayectoria sobre el eje de pista, morro desviado a sotavento, ala baja a barlovento, palanca al viento y pedal contrario) y citarla explícitamente con `@fig-06-cap04-resbale-lateral` en `cap04:90-91`.

**Derivados afectados:** figura (`06-procedimientos-operativos/imagenes/06-cap04-resbale-lateral.png`), edición inglesa (`en/06-operational-procedures/cap04-circuits-and-landing.qmd` e `imagenes/`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-06.md`.

---

#### [TEC-02] «La regla de los 3 segundos» infravalora por un factor de 4 el tiempo real de detección y evasión y contradice al Libro 2 y a `FAA AC 90-48E`

**Categoría:** técnica  
**Dimensiones afectadas:** técnica, pedagogía, coherencia  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `06-procedimientos-operativos/cap06-procedimientos-operativos-especiales-y-peligros.qmd:21-30`

> `cap06:25-30`: Para evitar una colisión, un piloto necesita aproximadamente **3 segundos** desde que detecta visualmente la aeronave conflictiva hasta que su planeador ha respondido físicamente a la maniobra de evasión:  
> * **1,5 segundos** para detectar la otra aeronave, reconocer el peligro, decidir la maniobra y ejecutarla.  
> * **1,5 segundos** para que el planeador responda físicamente y comience a cambiar su trayectoria.  
> Esta regla tiene una consecuencia directa: las aeronaves deben detectarse a **mucho más de 250 metros** para que la evasión sea posible con margen.

**Problema:** Afirmar que el ciclo completo *ver → reconocer aeronave → tomar conciencia del rumbo de colisión → decidir evasión → reacción muscular → respuesta física de la aeronave* dura **3 segundos** (y solo `1,5 s` la parte humana) **infravalora gravemente el tiempo humano real** y **contradice frontalmente** tanto la evidencia oficial de seguridad aérea como el propio **Libro 2** de esta misma colección (`02-factores-humanos/cap02-fisiologia-aeronautica-basica-y-mantenimiento-de-salud.qmd:64`), que cifra correctamente el proceso en **`12,5 segundos`** conforme a `FAA AC 90-48E`. A `300 km/h` de cierre (`83,33 m/s`), `12,5 s` equivalen a **`1.042 metros`** (más de **1 km**), no `250 m`.

**Impacto:** El alumno adquiere una falsa sensación de margen en encuentros frontales (creyendo que detectar un planeador a 300–400 m permite esquivarlo con holgura) y estudia cifras incompatibles entre el Libro 2 (`12,5 s`) y el Libro 6 (`3 s`).

**Evidencia:**
- FAA, *Pilots' Role in Collision Avoidance* (`AC 90-48E`, 2022-10-20, `recursos/fuentes/faa/faa-ac-90-48e-ver-y-evitar-2022.pdf`, §8.1.4, Table 1, p. 6): *See Object* `0,1 s` + *Recognize Aircraft* `1,0 s` + *Become Aware of Collision Course* `5,0 s` + *Decision to Turn Left or Right* `4,0 s` + *Muscular Reaction* `0,4 s` + *Aircraft Lag Time* `2,0 s` = **TOTAL `12,5` segundos** antes de que la aeronave empiece a cambiar de trayectoria (datos procedentes de TSB Canada A99P0168 / U.S. Naval Aviation Safety Center).
- Coherencia interna de colección: `02-factores-humanos/cap02-fisiologia-aeronautica-basica-y-mantenimiento-de-salud.qmd:64`: *«Entre ver un punto en el cielo y que el planeador empiece a apartarse pasan unos 12,5 segundos (FAA, AC 90-48E): hay que detectar pronto.»* Consulta: `2026-12-11`.

**Propuesta:** Sustituir «La regla de los 3 segundos» en `cap06:23-30` por la secuencia documentada de **`12,5 segundos`** (`FAA AC 90-48E`, remitiendo al Libro 2 cap. 2), mostrando que a `300 km/h` de velocidad de cierre (`83,3 m/s`) se recorre **más de 1 km** (`~1.042 m`) antes de que el planeador empiece a apartarse, por lo que detectar un tráfico a `300 m` (`3,6 s`) deja prácticamente nulo margen de reacción. Actualizar la apertura (`cap06:9`).

**Derivados afectados:** apertura (`cap06:9`), `bibliografia.qmd` (añadir `AC 90-48E`, ya presente en el Libro 2), edición inglesa (`en/06-operational-procedures/cap06-special-operational-procedures-and-hazards.qmd:9,28-35`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-06.md`.

---

#### [TEC-09] Figura `06-cap07-emergencia-altura.jpg` omite el torno, contradice las alturas y procedimientos del texto (ordena aterrizar en cola a 800 ft) y presenta erratas

**Categoría:** técnica  
**Dimensiones afectadas:** técnica, pedagogía, coherencia  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `06-procedimientos-operativos/cap07-procedimientos-de-emergencia.qmd:34,43,45`, `cap02:208` y `06-procedimientos-operativos/imagenes/06-cap07-emergencia-altura.jpg`

> `cap07:43`: **Altura de seguridad (más de 150 m ≈ 500 ft AGL):** realiza un circuito recortado o normal de aproximación.  
> `cap07:45`: `![Opciones de aterrizaje según la altura y el método de lanzamiento en caso de rotura de cable](imagenes/06-cap07-emergencia-altura.jpg){#fig-06-cap07-emergencia-altura}`

**Problema:** La inspección visual de `06-cap07-emergencia-altura.jpg` (traducción directa de la Fig. 8-6 de `FAA-H-8083-13B`) presenta cuatro fallos importantes:
1. **Omisión del torno:** tanto el pie (`cap07:45`) como las dos citas (`cap02:208`, `cap07:34`) afirman que ilustra las opciones según altura **y método de lanzamiento**, pero los cuatro paneles representan únicamente **remolque por avión (*aerotow*)**; el lanzamiento por torno no aparece.
2. **Contradicción directa en Panel 4 (`800 ft` = `244 m`):** el rótulo del Panel 4 dice *«A **800 pies** sobre la pista, si es adecuado, gire contra el viento para invertir el rumbo y **aterrice con viento de cola**»* (arrastrando un texto anómalo de la fuente FAA). Eso contradice frontalmente `cap07:43` (que por encima de `150 m ≈ 500 ft` prescribe un **circuito recortado o normal de cara al viento**) y enseña al alumno a aterrizar con viento de cola incluso disponiendo de `244 m` de altura sobre el aeródromo.
3. **Desajuste de umbrales y flechas en Panel 3:** fija *«Por encima de **200 pies**»* (`61 m`, frente a `70 m ≈ 230 ft` del texto), y la trayectoria punteada lleva dos puntas de flecha en direcciones incoherentes con el vector de viento dibujado.
4. **Faltas ortográficas dentro de la imagen:** *«Aterríce»* / *«aterríce»* con tilde incorrecta en Paneles 1, 2 y 3.

**Impacto:** El alumno se enfrenta a una figura que contradice las franjas de decisión que acaba de estudiar en `cap07:36-43` y le sugiere un aterrizaje con viento de cola innecesario a `800 ft`.

**Evidencia:** Contraste directo entre `06-procedimientos-operativos/imagenes/06-cap07-emergencia-altura.jpg`, `cap07:34-45` y `FAA-H-8083-13B` (2024, p. 8-5, Fig. 8-6). Consulta: `2026-12-11`.

**Propuesta:** Retirar provisionalmente o rehacer `06-cap07-emergencia-altura.jpg` con un diagrama unificado en **metros AGL** coherente con el texto (o dos paneles claros: torno y remolque por avión), corrigiendo el Panel 4 a circuito recortado/normal de cara al viento y eliminando la tilde errónea en «aterrice».

**Derivados afectados:** figura (`06-procedimientos-operativos/imagenes/06-cap07-emergencia-altura.jpg`), `cap02:208`, edición inglesa (`en/06-operational-procedures/cap02:213`, `cap07:39,50` e `imagenes/`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-06.md`.

---

#### [TEC-05] Prescripción incondicional de abrir aerofrenos en *flutter* sin advertir límites de velocidad ni caída del factor límite a `+3,5 g` (`CS 22.345(a)`)

**Categoría:** técnica  
**Dimensiones afectadas:** técnica, normativa, pedagogía  
**Severidad:** alta  
**Confianza:** moderada  
**Verificación:** parcial *(límite `+3,5 g` y `CS 22.345(a)` confirmados; criterio operacional de extensión de aerofrenos en *flutter* requiere experto `FI(S)` / `FE(S)`)*  
**Ubicación:** `06-procedimientos-operativos/cap07-procedimientos-de-emergencia.qmd:102,164,186`

> `cap07:102`: Si experimentas una vibración fuerte y descontrolada, **reduce la velocidad de inmediato**: sube el morro suavemente y abre los aerofrenos para frenar aerodinámicamente.  
> `cap07:164`: | Flutter | Sube el morro y abre aerofrenos para frenar de inmediato; nunca aceleres. |  
> `cap07:186`: **Flutter**: ante una vibración destructiva, **sube el morro y abre los aerofrenos** para reducir la velocidad de inmediato.

**Problema:** El texto prescribe abrir los aerofrenos como instrucción incondicional ante *flutter* (fenómeno que, según el propio `:99`, ocurre al aproximarse o superar $V_{NE}$). Omite tres cautelas críticas:
1. Con los aerofrenos extendidos, el factor de carga positivo límite garantizado por certificación cae de `+5,3 g` / `+4,0 g` a **`+3,5 g`** (`CS 22.345(a)`), por lo que combinar tirón de palanca (*subir el morro*) con apertura de aerofrenos a velocidad próxima o superior a $V_{NE}$ puede sobrecargar la estructura.
2. En muchos planeadores existen velocidades máximas de apertura de aerofrenos o succión aerodinámica brusca a altas velocidades, y el *flutter* puede afectar a los propios mecanismos/cubiertas de aerofrenos o producirse en el régimen de $V_{NE}$ donde la prioridad inmediata es **reducir la velocidad tirando suavemente de la palanca sin cargas bruscas en $g$** (y evitando sujetar rígidamente los mandos si oscilan con violencia), usando aerofrenos solo conforme a las limitaciones del AFM.
3. En `FAA-H-8083-13B` (cap. 3, p. 3-10), la instrucción ante *flutter* es estrictamente *«reduce the airspeed sufficiently to stop any flutter»*, sin prescribir universalmente abrir aerofrenos.

**Impacto:** El alumno memoriza (y practica en el banco de examen local, `leccion-07.md:360`) abrir aerofrenos de forma refleja a velocidades superiores a $V_{NE}$ junto con un tirón de cabeceo, exponiéndose a superar los `+3,5 g` de `CS 22.345(a)` o la velocidad límite de aerofrenos del AFM.

**Evidencia:**
- EASA, *Easy Access Rules for Sailplanes* (nov. 2022, `recursos/fuentes/easa/easa-easy-access-rules-sailplanes-2022-11.pdf`, `CS 22.345(a)`): factor de carga límite de maniobra con aerofrenos extendidos `+3,5 g` / `-1,5 g` (frente a `+5,3 g` / `+4,0 g` limpios en `CS 22.337`).
- FAA, *Glider Flying Handbook* (`FAA-H-8083-13B`, 2024, cap. 3, p. 3-10): *«Since prolonged flutter may cause structural failure, the pilot should reduce the airspeed sufficiently to stop any flutter.»* Consulta: `2026-12-11`.

**Propuesta:** Consultar con un **`FI(S)` / `FE(S)`** la redacción óptima para `cap07:102,164,186` con este criterio de aceptación: (1) priorizar la **reducción inmediata y suave de la velocidad** subiendo suavemente el morro sin sobrecargar en $g$; (2) matizar el uso de aerofrenos como ayuda subordinada a los límites del AFM y advirtiendo la reducción del factor límite a `+3,5 g` (`CS 22.345(a)`), evitando tirones bruscos simultáneos; y (3) alinear con el hallazgo equivalente del Libro 5 (`cap07:42`).

**Derivados afectados:** tabla (`cap07:164`), resumen (`cap07:186`), Anki (`tools/anki/mazos/06-procedimientos-operativos/cap07.yml`), banco de examen local (`examenes/lecciones/06-procedimientos-leccion-07.md:360`, `examenes/oficial/06-procedimientos-examen-50.md`), edición inglesa (`en/06-operational-procedures/cap07-emergency-procedures.qmd:107,169,191`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-06.md`.

---

#### [TEC-04] Explicación incompleta y parcialmente errónea del bloqueo de Pitot y omisión del riesgo mortal de sobreindicación en bloqueo de toma estática

**Categoría:** técnica  
**Dimensiones afectadas:** técnica, pedagogía  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `06-procedimientos-operativos/cap07-procedimientos-de-emergencia.qmd:109-114`

> `cap07:109-110`: **Fallo del tubo de Pitot (presión total):** **Síntoma:** el anemómetro cae a cero en vuelo nivelado, o bien se comporta de forma invertida, actuando como un altímetro (la velocidad indicada aumenta al subir y disminuye al descender).  
> `cap07:112-113`: **Fallo de las tomas de presión estática:** **Síntoma:** el altímetro se congela en un valor fijo y el variómetro se queda a cero, sin responder a los ascensos o descensos. El anemómetro también dará indicaciones erróneas debido a la presión estática atrapada en las tuberías instrumentales.

**Problema:**
1. **Confusión en el bloqueo del tubo Pitot (`cap07:110`):** no explica la causa física de los dos comportamientos distintos —si se obstruye **solo la entrada del Pitot** con el **orificio de drenaje libre**, la presión interna se iguala a la estática y el anemómetro cae a **cero**; solo si se obstruyen **ambos** (entrada y drenaje) queda la presión atrapada y el anemómetro actúa como un altímetro (marca más al subir y menos al bajar). Además, llamarlo *«de forma invertida, actuando como un altímetro»* es autocontradictorio (actuar como un altímetro significa subir al ascender y bajar al descender, es decir, *en el mismo sentido* que un altímetro).
2. **Omisión crítica de seguridad en el bloqueo de toma estática (`cap07:113`):** se limita a decir que *«el anemómetro también dará indicaciones erróneas»*, **omitiendo el signo del error**, que constituye una pregunta clásica de examen y una trampa letal en aproximación: al **descender** hacia la pista con la toma estática bloqueada (presión estática baja atrapada en la caja del instrumento mientras la presión exterior que entra por el Pitot sube), el anemómetro indica una velocidad **superior a la real** (y al ascender, inferior a la real). Un piloto que confíe en esa sobreindicación en final tirará de palanca para frenar y entrará en pérdida cerca del suelo.

**Impacto:** El alumno no aprende el signo real del error del anemómetro en bloqueo estático —el escenario más peligroso de los dos durante un descenso y aterrizaje— ni comprende por qué un Pitot bloqueado puede marcar cero o comportarse como un altímetro.

**Evidencia:** FAA, *Pilot's Handbook of Aeronautical Knowledge* (`FAA-H-8083-25C`, 2023, `recursos/fuentes/faa/faa-h-8083-25c-phak-2023.pdf`, cap. 8, pp. 8-10 y 8-11, *Blocked Pitot System* y *Blocked Static System*):
- Pitot bloqueado con drenaje libre → cae a cero; Pitot + drenaje bloqueados → actúa como altímetro (aumenta al subir, disminuye al bajar).
- Toma estática bloqueada: *«The airspeed indicates lower than the actual airspeed when the aircraft is operated above the altitude where the static ports became blocked [...] When operating at a lower altitude, a faster than actual airspeed is displayed due to the relatively low static pressure trapped in the system.»* Consulta: `2026-12-11`.

**Propuesta:**
- En `cap07:110`, distinguir claramente: entrada del Pitot obstruida con drenaje libre (cae a cero) frente a entrada y drenaje obstruidos (actúa como un altímetro: sube al ascender y baja al descender), eliminando «de forma invertida».
- En `cap07:113`, añadir explícitamente: *«El anemómetro marca **menos velocidad de la real al ascender** y **más velocidad de la real al descender**: este es el mayor peligro en aproximación, porque puede inducirte a frenar el planeador hasta entrar en pérdida.»*

**Derivados afectados:** resumen (`cap07:187`), Anki (`tools/anki/mazos/06-procedimientos-operativos/cap07.yml`), edición inglesa (`en/06-operational-procedures/cap07-emergency-procedures.qmd:114-119`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-06.md`.

---

#### [TEC-08] Figura del lastre asimétrico (`06-cap07-lastre-asimetrico.png`) físicamente invertida: el ala «pesada que cae» aparece arriba y el alerón del ala ligera apunta hacia abajo

**Categoría:** técnica  
**Dimensiones afectadas:** técnica, pedagogía, coherencia  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `06-procedimientos-operativos/cap07-procedimientos-de-emergencia.qmd:144-146` y `06-procedimientos-operativos/imagenes/06-cap07-lastre-asimetrico.png`

> `cap07:146`: `![Vaciado asimétrico del lastre: el ala cargada cae y exige mando cruzado sostenido](imagenes/06-cap07-lastre-asimetrico.png){#fig-06-cap07-lastre-asimetrico}`

**Problema:** La inspección visual directa de `06-cap07-lastre-asimetrico.png` revela una **inversión física completa** entre el dibujo y sus propios rótulos:
1. El rótulo inferior izquierdo señala con una gran flecha roja hacia abajo el **ala izquierda** con el texto **«Ala con agua retenida: más pesada, cae»**; sin embargo, el planeador está dibujado **inclinado hacia la derecha**, con el ala izquierda **levantada** y el ala derecha **caída hacia el suelo**.
2. En el ala derecha (la supuesta «ala ligera», que aparece caída), una flecha azul rotulada **«Alerón y pedal sostenidos hacia el ala ligera»** apunta **hacia abajo** sobre el alerón derecho. Aerodinámicamente, bajar el alerón derecho aumenta la curvatura y sustentación del ala derecha, provocando un momento de alabeo hacia la **izquierda** (hacia el ala pesada), exactamente al revés de la acción correctiva (el alerón del ala ligera debe subir y el del ala pesada bajar para nivelar las alas).

**Impacto:** Un esquema cuya imagen contradice frontalmente su leyenda y la física de los alerones confunde el modelo mental del alumno en una emergencia de control lateral crítico.

**Evidencia:** Inspección visual directa de `06-procedimientos-operativos/imagenes/06-cap07-lastre-asimetrico.png` y principios básicos de alabeo (Libro 5, `cap04`). Consulta: `2026-12-11`.

**Propuesta:** Retirar provisionalmente o rehacer `06-cap07-lastre-asimetrico.png` dibujando el planeador con el **ala izquierda (cargada de agua) claramente caída** o en intento de caída, el alerón del ala izquierda **deflectado hacia abajo** (flecha de sustentación hacia arriba) y el alerón del ala derecha ligera **deflectado hacia arriba** (palanca y pedal sostenidos hacia la derecha / ala ligera).

**Derivados afectados:** figura (`06-procedimientos-operativos/imagenes/06-cap07-lastre-asimetrico.png`), edición inglesa (`en/06-operational-procedures/cap07-emergency-procedures.qmd` e `imagenes/`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-06.md`.

---

#### [TEC-06] Aritmética imposible en la altura mínima de abandono (`150 m`) y orden de contar 3 segundos sin excepción a baja altura

**Categoría:** técnica  
**Dimensiones afectadas:** técnica, pedagogía  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `06-procedimientos-operativos/cap08-uso-y-aterrizaje-con-paracaidas-de-emergencia.qmd:28-34,47,108-109`

> `cap08:28-32`: Se recomienda iniciar el abandono con un mínimo de **150 metros** sobre el terreno. Esta cifra no es arbitraria:  
> * Un paracaídas de emergencia necesita entre 50 y 90 metros para abrirse completamente desde el momento en que se acciona la anilla.  
> * El proceso de abandono —desmontar la cúpula, soltar cinturones, saltar y alejarse del planeador— consume entre 5 y 10 segundos adicionales.  
> * Con 150 metros de altura disponibles y un proceso de abandono que consume los primeros 100 metros, quedan apenas 50 metros de margen de seguridad antes de tocar tierra.  
> `cap08:47`: 4. **Separación del planeador:** cuenta «**mil uno, mil dos, mil tres**» para asegurarte de estar completamente separado del planeador antes de abrir el paracaídas.

**Problema:** Las cifras de los tres puntos se contradicen matemáticamente:
1. Si el piloto inicia el abandono a `150 m` y la salida de cabina consume `100 m` (5–10 s en un planeador fuera de control que cae a `15–30+ m/s`), al quedar libre del planeador solo le restan **`50 m`** hasta el suelo. Pero el primer punto acaba de afirmar que el paracaídas necesita **`50 a 90 metros`** para abrirse desde que se tira de la anilla: con `50 m` restantes, el margen **no es de 50 m de seguridad**, sino de **0 a −40 m** (impacto antes de la apertura completa).
2. Más grave aún: el paso 4 (`cap08:47`) ordena contar **«mil uno, mil dos, mil tres»** (`3 segundos` de caída libre) sin ninguna salvedad por baja altura. Solo esos `3 segundos` en caída libre consumen **`44 m`** adicionales partiendo desde reposo vertical ($h = \tfrac{1}{2}g t^2 = 44{,}1\text{ m}$), y **`~89 m`** si el planeador ya descendía a `15 m/s` ($15 \times 3 + 44{,}1 = 89{,}1\text{ m}$). Sumando salida (`~100 m`) + cuenta de 3 s (`~44–89 m`) + apertura (`50–90 m`), el total requerido supera los **`200–280 m`** (en la práctica, la recomendación de fabricantes y escuelas para *decidir* el salto con margen real suele ser **≥ 300 m / 1.000 ft AGL**, mientras `150 m` o `~100 m` es la altura mínima *de apertura* / límite absoluto de supervivencia en salto inmediato, nunca con 3 s de demora).

**Impacto:** El alumno cree disponer de un margen cómodo a `150 m` para iniciar la secuencia y contar tres segundos antes de tirar de la anilla, cuando esa secuencia garantiza el impacto contra el suelo antes de inflarse la campana.

**Evidencia:** Recálculo cinemático reproducible ($g = 9{,}80665\text{ m/s}^2$: $\tfrac{1}{2}g \cdot 3^2 = 44{,}13\text{ m}$; con $v_0 = 15\text{ m/s}$, $\Delta h = 89{,}13\text{ m}$) y documentación de seguridad de vuelo a vela (BGA / Gliding Australia / fabricantes de paracaídas de emergencia: `~100–150 m` es el mínimo de apertura efectiva *ya fuera* del planeador; la altura mínima recomendada para *iniciar* el abandono desde cabina en pérdida de control suele situarse en **`300 m` / `1.000 ft` AGL**, y a baja altura se tira de la anilla tan pronto se queda libre de la estructura). Consulta: `2026-12-11`.

**Propuesta:**
- Distinguir con precisión **altura mínima de apertura** (tras salir del planeador: ~`100–150 m`) frente a **altura mínima recomendada para iniciar el abandono** (teniendo en cuenta los `5–10 s` de salida en un planeador que cae rápido: **mínimo ~`250–300 m` AGL** para tener margen real; por debajo, cada segundo cuenta y no existe margen de sobra).
- Corregir la suma de `cap08:32` para que las cifras sean aritméticamente consistentes.
- En `cap08:47` y `cap08:109`, precisar que contar «mil uno, mil dos, mil tres» aplica solo cuando hay altura sobrada para separarse del planeador; **a baja altura, tira de la anilla en cuanto estés libre del fuselaje y de la cola** (sin esperar 3 segundos).

**Derivados afectados:** apertura (`cap08:10`), resumen (`cap08:108-109`), Anki (`tools/anki/mazos/06-procedimientos-operativos/cap08.yml:22-37`), Libro 8 (`08-aeronave-sistemas/cap13-paracaidas-de-emergencia.qmd:60` menciona `150 m AGL`), banco de examen local (`examenes/lecciones/06-procedimientos-leccion-08.md`), edición inglesa (`en/06-operational-procedures/cap08-emergency-parachute-operation-and-landing.qmd:33-39,52,113-114`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-06.md`.

---

#### [TEC-07] Instrucción categórica de saltar «hacia el lado interior de la rotación» en barrena y cinemática genérica de cúpula

**Categoría:** técnica  
**Dimensiones afectadas:** técnica, pedagogía  
**Severidad:** alta  
**Confianza:** moderada  
**Verificación:** requiere experto *(FI(S) / especialista en paracaídas de emergencia)*  
**Ubicación:** `06-procedimientos-operativos/cap08-uso-y-aterrizaje-con-paracaidas-de-emergencia.qmd:44,46,109`

> `cap08:44`: La cúpula puede resistir por la presión dinámica del aire: empuja desde el borde de salida hacia adelante, no directamente hacia arriba.  
> `cap08:46`: salta hacia el **lado interior de la rotación** si el planeador gira (donde la velocidad relativa es menor), o por el lateral más despejado de obstáculos.  
> `cap08:109`: (3) saltar alejándote de la cola por el interior del giro

**Problema:**
1. **Lado de salida en barrena (`cap08:46,109`):** existe un debate técnico real en instrucción de abandono de emergencia entre saltar hacia el **exterior** de la rotación (a favor de la fuerza centrífuga, que ayuda a expulsar al piloto fuera de la órbita del fuselaje/ala/cola y evita caer en el eje del giro) frente a escuelas que mencionan el interior (menor velocidad del ala interior en ciertas geometrías). Presentar de manera categórica *«salta hacia el lado interior de la rotación»* sin explicar que la fuerza centrífuga en barrena rápida empuja hacia el exterior —y puede impedir físicamente escalar hacia el lado interior o hacer caer al piloto contra el fuselaje/cola— supone un riesgo de instrucción relevante.
2. **Desprendimiento de cúpula (`cap08:44`):** *«empuja desde el borde de salida hacia adelante»* asume una cúpula articulada por delante o de apertura trasera específica; muchos planeadores modernos tienen bisagra lateral (p. ej. ASK 21 plaza delantera, Discus/Ventus) o palancas dobles de desprendimiento total (*jettison*) donde la corriente de aire exige levantar el borde delantero o liberar ambos pasadores según el AFM del modelo concreto.

**Impacto:** Un piloto en emergencia real que intente vencer las G centrífugas hacia el lado incorrecto o empuje la cúpula contra su bisagra pierde segundos vitales a baja altura.

**Evidencia:** Literatura de seguridad de paracaídas de emergencia y clubes (BGA, FAA, instrucción de abandono en barrena: la salida hacia el exterior aprovecha la fuerza centrífuga para alejarse del eje de giro; existen excepciones por geometría de ala baja/cabina). Consulta: `2026-12-11`.

**Propuesta:** Validar con un **`FI(S)` / `FE(S)` y un instructor o plegador especialista en paracaídas de emergencia**:
- Pregunta 1: En el contexto de planeadores CS-22 modernos en barrena irrecuperable, ¿debe prescribirse salir hacia el **exterior** del giro (a favor de la fuerza centrífuga), hacia el lado más accesible/despejado según el giro y la inclinación, o mantener algún matiz específico?
- Pregunta 2: Reformular `cap08:44` para remitir al procedimiento de desprendimiento de emergencia del **AFM de cada planeador** (entrenado en tierra antes de volar el modelo), evitando una única dirección de empuje universal.

**Derivados afectados:** resumen (`cap08:109`), Anki (`tools/anki/mazos/06-procedimientos-operativos/cap08.yml:34`), banco de examen local (`examenes/lecciones/06-procedimientos-leccion-08.md`), edición inglesa (`en/06-operational-procedures/cap08-emergency-parachute-operation-and-landing.qmd:49,51,114`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-06.md`.

---

### Media

#### [TEC-11] Confusión entre FLARM clásico y PowerFLARM respecto a la detección de ADS-B Out, Modo S y FANET

**Categoría:** técnica  
**Dimensiones afectadas:** técnica, pedagogía  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `06-procedimientos-operativos/cap06-procedimientos-operativos-especiales-y-peligros.qmd:45-46`

> `cap06:45-46`: * **¿Qué detecta?** Aeronaves equipadas con FLARM o dispositivos compatibles (PowerFLARM, SoftRF, FANET), algunos aviones con ADS-B Out, y obstáculos fijos programados en su base de datos...  
> * **¿Qué NO detecta?** Aeronaves sin FLARM ni ADS-B (muchos aviones ultraligeros, helicópteros militares, parapentes, globos sin equipar), objetos no incluidos en su base de datos, y tráfico fuera de su alcance de radio (habitualmente 3-5 km horizontal).

**Problema:** El texto atribuye al «FLARM» en general la capacidad de detectar aviones con `ADS-B Out` y dispositivos `FANET`, cuando:
- El **FLARM clásico** (*Classic FLARM*, todavía presente en muchos planeadores de club, aunque con soporte oficial cerrado en 2026) **no recibe ADS-B Out ni transpondedores Modo S/C**, tiene un alcance típico de **1–3 km** y una sola antena (vulnerable al apantallamiento de fuselajes de carbono).
- Solo **PowerFLARM** incorpora receptor `1090ES ADS-B` y receptor de transpondedor Modo S/C (que solo estima distancia aproximada sin marcación direccional) y alcance ampliado (`~10 km+`).
- **FANET** es un protocolo distinto de vuelo libre (LoRa); un FLARM solo ve a un parapente si este lleva un módulo **FANET+** con transmisor FLARM compatible (y la base de datos de obstáculos requiere suscripción/actualización periódica vigente).

**Impacto:** Un alumno que vuele un velero de club con FLARM clásico puede asumir equivocadamente que su equipo le avisará de tráfico comercial o de aviación general con ADS-B Out.

**Evidencia:** FLARM Technology (`https://www.flarm.com/`): especificaciones de *Classic FLARM* (sin receptor ADS-B/Mode-S, 1–3 km) frente a *PowerFLARM* (receptor integrado 1090ES ADS-B y Modo S/C no direccional, doble antena, > 10 km) y especificación FANET / FANET+. Consulta: `2026-12-11`.

**Propuesta:** Distinguir en dos líneas **FLARM clásico** (solo protocolo FLARM/compatibles, alcance típico 1–3 km) de **PowerFLARM** (añade recepción ADS-B Out 1090 MHz y avisos no direccionales de transpondedor Modo S/C), aclarar que los parapentes solo se detectan si llevan emisor compatible (`FANET+`/FLARM) y recordar que la base de datos de obstáculos debe mantenerse actualizada.

**Derivados afectados:** edición inglesa (`en/06-operational-procedures/cap06-special-operational-procedures-and-hazards.qmd:50-51`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-06.md`.

---

#### [TEC-12] Fórmula ambigua del incremento por rachas en aproximación y salida confusa del resbale lateral

**Categoría:** técnica  
**Dimensiones afectadas:** técnica, pedagogía  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `06-procedimientos-operativos/cap04-circuitos-y-aterrizaje.qmd:54,93,131,133`

> `cap04:54`: **Viento de cara en final:** añade a tu velocidad base la **mitad de la velocidad del viento** (y la mitad de la racha máxima prevista). Un viento de 20 km/h justifica añadir 10 km/h a tu velocidad normal.  
> `cap04:93`: **Salida:** para finalizar la maniobra, relaja primero la presión en la palanca de profundidad (morro abajo) y luego neutraliza suavemente los alerones y el pedal de dirección.

**Problema:**
1. **Factor de racha (`cap04:54`):** escribir *«la mitad de la velocidad del viento (y la mitad de la racha máxima prevista)»* induce a sumar el viento sostenido dos veces (p. ej., con viento `20 km/h` y rachas de `30 km/h`, el alumno podría sumar `10 + 15 = 25 km/h`!). En realidad, el **factor de racha** (*gust factor*) es la **diferencia** entre la racha y el viento sostenido (`30 − 20 = 10 km/h`), y según la doctrina (`FAA-H-8083-13B` p. 7-35 usa `½ factor de racha`; muchas escuelas europeas/BGA usan `½ viento sostenido + factor de racha completo`, que algebraicamente equivale a `½ viento sostenido + (racha − viento)` o simplemente `½ racha` en las fórmulas que no suman dos veces el viento). Hay que formularlo sin ambigüedad y con un ejemplo numérico concreto.
2. **Salida del resbale lateral (`cap04:93`):** escribir *«relaja primero la presión en la palanca de profundidad (morro abajo)»* es ambiguo y potencialmente peligroso: si el piloto estaba empujando la palanca hacia adelante para mantener el morro bajo, «relajar la presión» hace **subir** el morro; solo baja el morro si estaba tirando hacia atrás. La salida estándar en `FAA-H-8083-13B` (p. 7-36) consiste en nivelar las alas y liberar suavemente el timón de dirección al tiempo que se ajusta (manteniendo actitud de planeo segura) el cabeceo sin dejar caer la velocidad.

**Impacto:** Riesgo de añadir exceso de velocidad desproporcionado en pistas cortas (doble conteo de viento y racha) o de encabritar involuntariamente el planeador al salir de un resbale a baja altura.

**Evidencia:** FAA, *Glider Flying Handbook* (`FAA-H-8083-13B`, 2024, cap. 7, pp. 7-35 y 7-36): *«add one-half the reported gust factor (the difference between the sustained wind and reported gusts)»*; salida del resbale: *«The pilot discontinues a slip by leveling the wings and by smoothly and simultaneously releasing the rudder pressure, while readjusting the pitch attitude for a normal glide.»* Consulta: `2026-12-11`.

**Propuesta:**
- En `cap04:54` (y `:131`), precisar la definición de **factor de racha** (`racha − viento sostenido`) y mostrar un ejemplo resuelto (p. ej. viento `20 km/h` con rachas de `30 km/h`: `+10 km/h` por el viento + `+5` a `+10 km/h` por el factor de racha de `10 km/h`, siguiendo siempre la regla del AFM o club).
- En `cap04:93` (y `:133`), sustituir *«relaja primero la presión en la palanca de profundidad (morro abajo)»* por *«asegura una actitud de morro baja (sin tirar de palanca), nivela suavemente las alas y neutraliza de forma simultánea el pedal de dirección, reajustando el cabeceo a la velocidad de aproximación»*.

**Derivados afectados:** resumen (`cap04:131,133`), Anki (`tools/anki/mazos/06-procedimientos-operativos/cap04.yml:52-56,93-95`), edición inglesa (`en/06-operational-procedures/cap04-circuits-and-landing.qmd:59,98,136,138`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-06.md`.

---

#### [TEC-13] Umbrales y alabeos asimétricos de retorno en rotura de cable (`150 m` / `30°` en torno frente a `70 m` / `45°` en remolque)

**Categoría:** técnica  
**Dimensiones afectadas:** técnica, pedagogía  
**Severidad:** media  
**Confianza:** moderada  
**Verificación:** requiere experto *(FI(S) / FE(S))*  
**Ubicación:** `06-procedimientos-operativos/cap02-metodos-de-lanzamiento.qmd:208` y `cap07-procedimientos-de-emergencia.qmd:36-43,52,153`

> `cap07:37-38`: **Baja altura (menos de 150 m AGL):** [...] **Está terminantemente prohibido intentar virar de vuelta a pista por debajo de esta cota** [...] **Altura crítica (entre 150 m y 200 m AGL):** [...] Vira inicialmente con un alabeo coordinado medio (máximo 30°)...  
> `cap07:41-42`: **Baja altura (menos de 70 m, ≈230 ft AGL):** aterriza recto por delante [...] **Altura crítica (entre 70 m ≈230 ft y 150 m ≈490 ft AGL):** [...] inicia el viraje **hacia la componente de viento cruzado**, coordinado y con un alabeo franco de unos 45°...

**Problema:** Aunque el recuadro de `cap07:153` acierta al aclarar que son «valores formativos de referencia» y no cotas legales, la combinación de umbrales y alabeos presenta dos tensiones técnicas que conviene validar con instructores:
1. En **remolque por avión**, a solo **`70 m` (`230 ft`) AGL** el planeador ya ha avanzado varios cientos de metros más allá del inicio de la pista; un viraje de retorno de ~`210°–240°` (*teardrop*) con **`45°` de alabeo** eleva la velocidad de pérdida un `+19 %` ($1/\sqrt{\cos 45^\circ} = 1{,}189$) y consume normalmente `60–100 m` contando la transición tras la rotura. Aunque `200 ft` (`61 m`) figura en `FAA-H-8083-13B` como cota *mínima absoluta* en condiciones ideales, muchos instructores europeos sitúan el mínimo operativo prudente para alumnos SPL en `90–100 m` (`300 ft`) y solo en campos concretos.
2. Resulta difícil de justificar pedagógicamente limitar el alabeo a **máximo `30°`** en torno a `150–200 m` (donde el planeador está casi encima de la pista) y prescribir **`45°`** en remolque a solo `70 m` (mucho más cerca del suelo), sin explicar por qué cambia el criterio de alabeo (en torno se busca un circuito abreviado; en aerotow un giro de retorno de menor radio). Además, en `cap07:42-43` convierte `150 m` primero como `≈490 ft` y en la línea siguiente como `≈ 500 ft` (exacto: `492,1 ft`).

**Impacto:** Un alumno novel puede interpretar `70 m` en aerotow como una cota segura universal para intentar un viraje de 180° a `45°` de alabeo en cualquier campo y planeador.

**Evidencia:** FAA, *Glider Flying Handbook* (`FAA-H-8083-13B`, 2024, cap. 8, pp. 8-4 a 8-6): sitúa `200 ft AGL` como mínimo típico *en condiciones ideales* con la advertencia expresa de que el margen varía según viento, pista y planeador. Consulta: `2026-12-11`.

**Propuesta:** Consultar con un **`FI(S)` / `FE(S)`** si conviene: (a) explicitar que `70 m` (`~230 ft`) en remolque es un límite absoluto teórico en condiciones ideales (y que en formación SPL suele fijarse una cota más conservadora, p. ej. `100 m` / `300 ft`, según campo y AFM); (b) explicar brevemente la razón de los distintos alabeos (`30°` en circuito recortado vs. `45°` en giro de retorno con velocidad garantizada); y (c) unificar la equivalencia `150 m ≈ 490 ft` (o `≈ 500 ft`) en `cap07:42-43`.

**Derivados afectados:** `cap02:208`, resumen (`cap07:176-184`), Anki (`tools/anki/mazos/06-procedimientos-operativos/cap07.yml:22-37`), banco de examen local (`examenes/lecciones/06-procedimientos-leccion-07.md`), edición inglesa (`en/06-operational-procedures/cap02:213`, `cap07:42-48,57,181-189`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-06.md`.

---

#### [TEC-14] Siete imprecisiones técnicas localizadas en `cap03`, `cap05`, `cap06`, `cap07` y `cap08`

**Categoría:** técnica  
**Dimensiones afectadas:** técnica, pedagogía  
**Severidad:** media  
**Confianza:** alta *(salvo prelación barbecho/rastrojo en `cap05:49`, confianza moderada y `requiere experto`)*  
**Verificación:** confirmado *(parcial en `cap05:49`)*  
**Ubicación:** `cap03:4,40,44-46,105`; `cap05:49-50,81`; `cap06:83,112,116`; `cap07:73-79`; `cap08:61,69`

**Problema:** Se agrupan siete imprecisiones técnicas concretas que conviene depurar:
1. **`cap03:4` — Sustentación «dinámica»:** denomina a térmica, ladera y onda *«las tres grandes familias de sustentación dinámica»*; la térmica es **convectiva** (térmica), no dinámica (la dinámica es la ladera).
2. **`cap03:40,44-46` — Anillo MacCready:** presenta el anillo respondiendo a *«¿A qué velocidad debo volar para llegar lo más lejos posible antes de la próxima térmica?»*, cuando maximizar la distancia de planeo se logra a $V_G$ (`MC = 0`), no con el anillo MacCready, que maximiza la **velocidad media de travesía** (como dice el propio `:46`). Además, no indica que el anillo trabaja sobre un variómetro compensado de **energía total** ni explica que la foto de `cap03:48` (`06-cap03-el-anillo-maccready.png`, sin citar) está graduada en **nudos**.
3. **`cap05:49-50,81` — Barbecho vs. rastrojo y orientación al viento en tierra:** la tabla coloca el **barbecho** como *«Excelente — Primera opción»* por encima del **rastrojo** (*«Muy bueno»*); en la agricultura española el barbecho suele estar **labrado/arado** y blando (con terrones o surcos), siendo el **rastrojo segado** la primera opción más consistente *(validar criterio con `FI(S)`)*. Asimismo, `cap05:81` dice *«oriéntalo con el ala que tiene el viento de cara en el suelo, o bien perpendicular al viento»* (redacción redundante: orientado perpendicular al viento, se apoya en el suelo y se lastra el **ala de barlovento** para que el viento la presione contra el suelo y no la levante, y difiere sin explicación de `cap01:120`, que indica morro al viento en amarre fijo).
4. **`cap06:83` — Origen de la estela turbulenta:** dice que los vórtices *«generados por aeronaves pesadas [...] se forman en el momento del despegue»*. Según `FAA AC 90-23G`, los genera **toda aeronave al producir sustentación** (como el propio `:85` y `:88` admiten) y aparecen **desde la rotación** (no al iniciar la carrera) hasta la toma.
5. **`cap06:112,116` — Viento cruzado:** `cap06:112` escribe *«Eleva el planeador **sin viento lateral**»* (debe decir **«sin deriva lateral»**, manteniendo el eje); y `cap06:116` describe solo *cangrejo + alineación*, omitiendo la técnica alternativa de **ala baja (*wing-low*)** en final y la advertencia específica de planeadores sobre **no bajar en exceso el ala de barlovento** por riesgo de tocar la pista con la punta alar.
6. **`cap07:73-79` — Incendio en planeador autolanzable:** omite la regla vital de **no retraer nunca un motor ardiendo o humeante dentro del fuselaje** (donde el fuego destruiría la estructura y llenaría la cabina de humo tóxico) y no indica que, según el AFM, suele cerrarse la válvula de combustible manteniendo el motor en marcha unos segundos para agotar el combustible de las líneas antes de cortar encendido.
7. **`cap08:61,69` — Paracaídas (equivalencia de impacto y maniobrabilidad):** `5–7 m/s` equivale por $h = v^2/(2g)$ a saltar desde **`1,3 a 2,5 metros`** (no `1,5 m`, que corresponde exactamente a `5,42 m/s`); y `cap08:69` atribuye capacidad de giro tirando de una banda a todos los paracaídas redondos, sin matizar que solo las campanas con **rendijas direccionales (*steerable*)** giran con eficacia, mientras las redondas simétricas sin rendijas principalmente se deslizan (*slip*) hacia el lado tirado. *(En `cap03:105`, igual que se señaló en el Libro 5, conviene matizar que «Nunca aterrices con lastre completo» es la doctrina prudente general y obligatoria fuera de campo o cuando `MLW < MTOW`, aunque algunos veleros modernos están certificados para aterrizar con lastre en pista larga según AFM.)*

**Impacto:** Pequeñas fisuras conceptuales y omisiones operativas que restan precisión al manual y pueden confundir al alumno en preguntas específicas o en transición a motovelero/paracaídas concretos.

**Evidencia:** `FAA AC 90-23G` (2014, §6–7); `FAA-H-8083-13B` (2024, cap. 6 p. 6-2, cap. 7 pp. 7-28 y 7-37, cap. 8 p. 8-24); cálculo $h = v^2/(2g)$ con $g = 9{,}80665\text{ m/s}^2$. Consulta: `2026-12-11`.

**Propuesta:** Aplicar los siete ajustes puntuales indicados en sus líneas correspondientes (validando con `FI(S)` la ordenación rastrojo/barbecho en `cap05:49-50`).

**Derivados afectados:** resumen (`cap05:121`, `cap06:148`, `cap08:110`), edición inglesa (`en/06-operational-procedures/`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-06.md`.

---

#### [COH-01] Contradicciones entre cuerpo, resúmenes post-it, tabla resumen y mazos Anki (incluida regresión de IMSAFE)

**Categoría:** coherencia  
**Dimensiones afectadas:** coherencia, pedagogía, técnica  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `cap01:172` y `cap01.yml:52`; `cap02:84,219` y `cap02.yml:65`; `cap07:163`; `cap02.yml:37-46,67-71`; `cap04.yml:52-56`; `cap06.yml:61-62`

> `cap01:63` (cuerpo): Un solo punto desfavorable en cualquiera de estas preguntas es razón suficiente para no volar ese día.  
> `cap01:172` (post-it) y `cap01.yml:52`: Un solo «sí» es suficiente para quedarte en tierra.  
> `cap02:219` (post-it) y `cap02.yml:65`: Si no puedes soltar, vuela a un lado y alabea.  
> `cap07:163` (tabla): | Bloqueo de mandos | Sustituye el mando perdido (**diedro con alabeo**, cabeceo con trim + aerofrenos). |

**Problema:**
1. **Regresión en IMSAFE (`cap01:172` y Anki `cap01.yml:52`):** en `1.0-rc.4` se corrigió el cuerpo (`cap01:63`) a *«Un solo punto desfavorable»* porque las preguntas **F** (*«¿He descansado lo suficiente?»*) y **E** (*«¿Estoy emocionalmente estable? ¿He comido y estoy correctamente hidratado?»*) están formuladas en positivo; pero el post-it y la tarjeta Anki siguen diciendo *«Un solo «sí» es suficiente para quedarte en tierra»* (un «sí» a haber descansado y comido significa estar apto!).
2. **Fallo de suelta incompleto y contradictorio entre `cap02` y `cap07`:** `cap02:84` dice que el planeador pide *«que el remolcador le lleve de vuelta al aeródromo»*, sin explicar que primero el remolcador intenta **soltar el cable desde su lado** (`cap07:62-63`) y solo en caso de doble atasco se desciende en formación (`cap07:65`). Además, el post-it `cap02:219` y Anki `cap02.yml:65` borran la condición de seguridad **«bajo y a la izquierda»** (dejándolo en *«vuela a un lado y alabea»*, que permitiría subir y provocar *kiting*).
3. **Inversión léxica en tabla resumen (`cap07:163`):** *«diedro con alabeo»* está al revés; debe decir **«alabeo con pedal/timón (efecto diedro)»**.
4. **Cuatro omisiones críticas en tarjetas Anki:** `cap02.yml:37-46` (`rotura-de-cable-prioridad`) omite la prohibición de retorno por debajo de `150 m` en torno; `cap02.yml:67-71` (`cable-flojo`) omite la suelta inmediata ante seno crítico; `cap04.yml:52-56` (`velocidad-de-aproximacion`) omite que prevalece el AFM y que el incremento aplica a viento de cara; y `cap06.yml:61-62` (`viento-cruzado-despegue-y-toma`, heredado de `cap06:148`) omite bajar el ala de barlovento con alerón al alinear antes del contacto.

**Impacto:** Los alumnos que repasan con los post-it y las tarjetas Anki memorizan reglas recortadas sin sus condiciones críticas de seguridad.

**Evidencia:** Contraste literal entre los ocho `.qmd` y los ocho `tools/anki/mazos/06-procedimientos-operativos/cap01..08.yml`. Consulta: `2026-12-11`.

**Propuesta:** Alinear `cap01:172` y `cap01.yml:52` a *«Un solo punto desfavorable»*; completar `cap02:84`, `cap02:219` y `cap02.yml:65` con «bajo y a la izquierda» y la suelta desde el remolcador; corregir `cap07:163` a *«alabeo con timón (efecto diedro)»*; e incorporar las cuatro condiciones omitidas en `cap02.yml`, `cap04.yml`, `cap06:148` y `cap06.yml` (sin renombrar ningún `id` de tarjeta).

**Derivados afectados:** resúmenes (`cap01:172`, `cap02:219`, `cap06:148`), tabla (`cap07:163`), Anki (`cap01.yml`, `cap02.yml`, `cap04.yml`, `cap06.yml`), edición inglesa (`en/06-operational-procedures/cap01:177`, `cap02:89,224`, `cap06:153`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-06.md`.

---

#### [PED-01] Defectos pedagógicos y de desajuste texto–imagen en otras 6 figuras del libro

**Categoría:** pedagógica  
**Dimensiones afectadas:** pedagogía, coherencia, técnica  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `cap02:76,192`; `cap04:26,124`; `cap06:118`; `cap08:53,63`

**Problema:** Además de las tres figuras con errores altos (`TEC-08`, `TEC-09`, `TEC-10`), la inspección visual directa detecta desajustes relevantes en otras seis láminas:
1. **`06-cap04-pio-cabeceo.png` (`cap04:124`):** se titula **«DESPEGUES PREMATUROS Y PIO»** y explica e ilustra un PIO **durante el despegue** (causado por compensador o flaps), mientras el texto de `cap04:115-123` trata exclusivamente del PIO **en la aproximación final y la toma de tierra**. El pie oculta el título de la imagen.
2. **`06-cap04-circuito-estandar.jpg` (`cap04:26`):** representa un circuito de entrada de **3 tramos** (tramo de entrada al Punto Inicial + viento en cola + base + final, con un avión motorizado y un ángulo de `45°` en la entrada al IP), cuando el texto (`cap04:19-24`) explica un circuito de **4 tramos** (empezando por viento cruzado y situando los `45°` en el giro de cola a base).
3. **`06-cap08-paracaidas.jpeg` (`cap08:63`):** figura **huérfana** (sin `@fig-`), colocada bajo el pie *«Descenso y toma de tierra con paracaídas de emergencia»* antes de la sección de PLF, pero muestra a un joven en pantalón corto y gorro saltando desde un murete de ladrillos **sin paracaídas** ni rótulos de los 5 puntos de contacto del PLF (y con saltos de continuidad propios de generación por IA entre las poses 2 y 3).
4. **`06-cap08-secuencia-salto.jpg` (`cap08:53`):** contiene la errata **«liberació de arnés»** en el panel 2, dibuja al piloto saltando hacia atrás cerca de la cola en el panel 3, muestra cinco flechas apuntando en todas direcciones en el panel 4 y omite visualmente el tirón de la anilla D del paso 5.
5. **`06-cap06-viento-cruzado.png` (`cap06:118`):** el pie promete *««cangrejo» en final y **alineación antes de la toma**»*, pero la lámina no dibuja la fase de alineación; emplea **nudos (`kt`)** frente a `km/h` del texto; los ángulos de corrección de los dos primeros recuadros (`aprox. 4°` y `aprox. 6°`) subestiman el valor trigonométrico real (`4,78° ≈ 5°` y `6,77° ≈ 7°`) y el dibujo muestra un ángulo visual cercano a `30°`.
6. **`06-cap02-aerotow-posicion.jpg` (`cap02:76`) y `06-cap02-fusibles-tost.png` (`cap02:192`):** la primera ilustra la *Posición de remolque baja* que el texto (`cap02:73-74`) no describe; la segunda es una tabla íntegramente **en inglés** que duplica la tabla Markdown de `cap02:181-190` sin estar citada con `@fig-` (aunque su foto del abanico de colores sí aporta valor visual).

**Impacto:** El lector encuentra contradicciones entre lo que lee y lo que ve (PIO de despegue en capítulo de aterrizaje, circuito de 3 tramos en texto de 4, «paracaídas» sin paracaídas), debilitando la función didáctica de las ilustraciones.

**Evidencia:** Inspección visual directa de los archivos en `06-procedimientos-operativos/imagenes/` y recálculo trigonométrico (ver *Comprobaciones cuantitativas*). Consulta: `2026-12-11`.

**Propuesta:**
- Reubicar o rehacer `06-cap04-pio-cabeceo.png` (ilustrar PIO en recogida/aterrizaje, o explicar brevemente que el PIO aparece tanto en despegue prematuro como en aterrizaje).
- Alinear `cap04:19-26` con `06-cap04-circuito-estandar.jpg` (o rehacer la figura con planeador y los 4 tramos + referencia de `45°` en base).
- Sustituir `06-cap08-paracaidas.jpeg` por un diagrama rotulado de los 5 puntos del PLF (colocado en `cap08:76` y citado con `@fig-`), corregir la errata «liberació» y los paneles 3–5 de `06-cap08-secuencia-salto.jpg`, ajustar pie y cálculos de `06-cap06-viento-cruzado.png`, describir *low tow* en `cap02:73-74` y recortar `06-cap02-fusibles-tost.png` al abanico fotográfico (citándolo con `@fig-`) o traducir su tabla.

**Derivados afectados:** 7 figuras de `06-procedimientos-operativos/imagenes/` y copias en `en/06-operational-procedures/imagenes/`.

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-06.md`.

---

#### [SYL-01] Lagunas parciales del syllabus (`AMC1 SFCL.130`), promesa incumplida en la introducción (fallo de tren) y duplicación `cap03`/`cap06`

**Categoría:** syllabus  
**Dimensiones afectadas:** syllabus, pedagogía, coherencia  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `introduccion.qmd:7`; `cap01`, `cap02`, `cap03:74-77`, `cap05`, `cap06:128-134`, `cap07`

> `introduccion.qmd:7`: Para los segundos —un lanzamiento que no progresa, un campo fuera más corto de lo que parecía, **un tren de aterrizaje que no baja**— la técnica de pilotaje no es suficiente.

**Problema:** Aunque la correspondencia de alto nivel con los 8 epígrafes de `AMC1 SFCL.130` es exacta, faltan elementos operativos propios de cada epígrafe SPL:
1. **Promesa incumplida (`introduccion.qmd:7` vs. `cap07`):** la introducción promete explícitamente el procedimiento ante **«un tren de aterrizaje que no baja»**, pero `cap07` (*Procedimientos de emergencia*) no incluye ningún apartado sobre fallo/bloqueo del tren de aterrizaje ni sobre la técnica de aterrizaje con tren retraído (*belly landing*).
2. **Regla operativa fundamental ausente (`6.3` / `6.6`):** todo el libro omite el **sentido de giro en térmica** (todos los planeadores que entran en una térmica giran en el mismo sentido que el primero que la ocupó) y el **alcance entre planeadores** (`SERA.3210(c)(3)(i)`: un planeador puede adelantar a otro por la derecha o por la izquierda, matizando en ladera el lado del valle). En contraste, las reglas de preferencia en ladera y no virar hacia la montaña están **duplicadas casi literalmente** en `cap03:74-77` y `cap06:128-134`.
3. **Otros elementos clave de `Part-SAO` / `Part-SFCL`:**
   - En `6.1`: requisitos operativos de `SAO.OP.135` (opción de aterrizaje seguro según meteo), `SAO.OP.140` (despegue libre de hielo/contaminantes) y `SAO.OP.145` (gestión de combustible/energía en motoveleros).
   - En `6.2`: requisitos de habilitación por método de lanzamiento (`SFCL.155`: 10+5 en torno/coche, 5+5 en aerotow/autolanzamiento, 3 en goma — o remisión explícita al Libro 1), explicación de las 5 fases del torno mostradas en `@fig-06-cap02-torno-fases` (en especial la transición suave hasta `50–70 m`), y señal visual cuando el **remolcador** no puede soltar (`FAA-H-8083-13B`, Fig. 8-1: alabeo + guiñadas repetidas).
   - En `6.5`: criterio de `SAO.IDE.125` sobre equipo de supervivencia y ELT/PLB en zonas donde el SAR sea especialmente difícil.
   - En `6.6`: mención breve a operaciones en **aeródromos con tráfico mixto** (aviones, planeadores, paracaidistas) y requisitos básicos de **vuelo en nube** (`SFCL.215` y `SAO.IDE.105(b)`).

**Impacto:** El alumno detecta una incoherencia directa con la introducción (busca el fallo de tren y no existe) y llega al examen y al vuelo térmico sin una regla esencial de seguridad compartida en térmica.

**Evidencia:** EASA *Easy Access Rules for Sailplanes* (nov. 2022, `AMC1 SFCL.130` 6.1–6.8, `SAO.OP.135`, `SAO.OP.140`, `SAO.OP.145`, `SAO.IDE.105(b)`, `SAO.IDE.125`, `SFCL.155`); Reglamento de Ejecución (UE) n.º 923/2012 (`SERA.3210(c)(3)(i)`). Consulta: `2026-12-11`.

**Propuesta:** Añadir un subapartado breve de **fallo del tren de aterrizaje** en `cap07`, incorporar el **sentido de giro en térmica** y el alcance `SERA.3210(c)(3)(i)` en `cap03`/`cap06` (evitando la duplicación literal de ladera entre ambos capítulos mediante una remisión cruzada) y cubrir brevemente `SAO.OP.135/140/145`, `SFCL.155` (o remisión al Libro 1) y las fases del torno.

**Derivados afectados:** `cap01`, `cap02`, `cap03`, `cap06`, `cap07`, `glosario.qmd`, edición inglesa (`en/06-operational-procedures/`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-06.md`.

---

#### [ED-01] Defectos estructurales de maqueta (`index.typ`), figuras huérfanas, pies de tabla perdidos, listas aplanadas y renderizado roto en Anki

**Categoría:** coherencia  
**Dimensiones afectadas:** coherencia, pedagogía  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `cap01:138`; `cap02:190,192`; `cap03:48`; `cap04:95`; `cap05:57`; `cap07:36-43,109-114,168`; `cap08:63`; `bibliografia.qmd`; `tools/anki/mazos/06-procedimientos-operativos/cap01.yml:59-63`, `cap02.yml:16-21`, `cap04.yml:56`, `cap05.yml:10`, `cap08.yml:32-36`

**Problema:** La inspección de `06-procedimientos-operativos/index.typ` y de los 8 mazos Anki detecta cinco fallos editoriales/técnicos de producción:
1. **5 figuras huérfanas (sin `@fig-` en el texto):** `#fig-06-cap01-checklist-prevuelo` (`cap01:138`), `#fig-06-cap02-fusibles-tost` (`cap02:192`), `#fig-06-cap03-el-anillo-maccready` (`cap03:48`), `#fig-06-cap04-resbale-lateral` (`cap04:95`) y `#fig-06-cap08-paracaidas` (`cap08:63`). Contradice la guía de lectura de `introduccion.qmd:44` (*«los dibujos y esquemas van numerados y se citan desde el texto»*).
2. **3 pies de tabla perdidos en el PDF (`index.typ`):** las tres tablas del libro (`cap02:190`, `cap05:57`, `cap07:168`) carecen de identificador `{#tbl-...}`, por lo que Quarto/Typst las compila como `#table(...)` sin `#figure` y **elimina completamente sus títulos** (`index.typ:1939`, `:2691`, `:3476`).
3. **2 listas anidadas aplanadas en `cap07`:** en `cap07:36-43` (franjas de torno y aerotow) y `cap07:109-114` (Pitot y estática), las subviñetas carecen de sangría y se renderizan al mismo nivel jerárquico que los encabezados padre (`index.typ:3134-3141`, `:3328-3333`).
4. **Fallos de renderizado HTML en los mazos Anki:**
   - `cap01.yml:59-63` (`requisitos-para-llevar-pasajeros`): las líneas envueltas rompen la detección de lista en `tools/anki/modelo.py:76` y muestran asteriscos `* ` literales en HTML.
   - `cap04.yml:56` (`velocidad-de-aproximacion`): `V_S` sale literal (`<b>1,5 × V_S</b>`) porque `modelo.py` no convierte subíndices Markdown.
   - `cap02.yml:16-21` y `cap08.yml:32-36`: listas numeradas colapsadas en un único `<p>` seguido.
   - `cap05.yml:10`: `titulo: "Aterrizaje fuera de campo (*outlanding*)"` muestra asteriscos literales en el nombre del mazo y en el pie `Fuente` *(valorar con cuidado porque cambiar `titulo` altera `id_estable(nombre_mazo)` según `construir.py:176-179`)*.
5. **Trazabilidad en `bibliografia.qmd`:** faltan `FAA AC 90-48E` (ver y evitar, ya presente en el Libro 2), `FAA AC 90-23G` (estela turbulenta, citada en `CHANGELOG-06.md:22-23`), `FAA-H-8083-25C` (PHAK) y la referencia de DG Flugzeugbau sobre amerizaje citada en `cap06:140`.

**Impacto:** Títulos de tabla invisibles en el PDF, jerarquía de emergencias aplanada en `cap07` y tarjetas Anki con sintaxis cruda (`* `, `V_S`).

**Evidencia:** Inspección directa de `06-procedimientos-operativos/index.typ` y `tools/anki/modelo.py` / `construir.py` / `cap01..08.yml`. Consulta: `2026-12-11`.

**Propuesta:** Añadir `{#tbl-...}` y citas `@tbl-` a las 3 tablas; citar con `@fig-` las figuras conservadas/sustituidas; sangrar con dos espacios las subviñetas de `cap07:37-39,41-43,110-111,113-114`; corregir el formato de `cap01.yml:59-63` (cada viñeta en una línea) y `cap04.yml:56` (`V<sub>S</sub>` o `Vs` según soporte de `modelo.py`); y completar `bibliografia.qmd`.

**Derivados afectados:** `06-procedimientos-operativos/index.typ`, PDF/EPUB, `tools/anki/mazos/06-procedimientos-operativos/`, `bibliografia.qmd`.

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-06.md` (separando contenido de *Maqueta y producción*).

---

### Baja

#### [PED-02] Oportunidades didácticas de práctica cuantitativa y precisión en `CB-SIFT-CBE`

**Categoría:** pedagógica  
**Dimensiones afectadas:** pedagogía  
**Severidad:** baja  
**Confianza:** alta  
**Verificación:** no aplicable *(mejora pedagógica; `cap01:142` confirmado)*  
**Ubicación:** `cap01:142`; `cap04:50-55`; `cap05:39`; `cap06:21`

> `cap01:142`: la lista de comprobación de cabina según su AFM, adaptada al español **CB-SIFT-CBE**:

**Problema:**
1. `cap01:142` llama a `CB-SIFT-CBE` «adaptada al español», pero las nueve letras corresponden íntegramente a palabras en **inglés** (`Controls`, `Ballast`, `Straps`, `Instruments`, `Flaps`, `Trim`, `Canopy`, `Brakes`, `Eventualities`). Lo adaptado al español es la tradicional **CRISE** del recuadro siguiente (`cap01:154`).
2. El libro promete calcular la velocidad de aproximación con viento y rachas (`cap04:11`), evaluar obstáculos con la regla `1:10` (`cap05:39`) y valorar distancias de cierre (`cap06:21`), pero apenas ofrece un microcálculo trivial (`20 km/h → +10 km/h`). Incluir 2–3 microejemplos resueltos de 3 líneas (p. ej. aproximación con viento `20 km/h` y rachas `30 km/h`, pista de `350 m` con árboles de `12 m` en cabecera → `120 m` perdidos = `230 m` útiles, y cierre a `300 km/h` durante `12,5 s`) reforzaría la transferencia práctica.

**Impacto:** Menor fricción de lectura en `cap01` y mejor consolidación de las tres reglas numéricas operativas clave del volumen.

**Propuesta:** Cambiar `cap01:142` a *«la mnemotecnia europea **CB-SIFT-CBE** (por sus siglas en inglés)»* y valorar la inclusión de 2–3 microejemplos resueltos breves en `cap04`, `cap05` y `cap06`.

**Derivados afectados:** edición inglesa (`en/06-operational-procedures/cap01-general-requirements.qmd:147`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-06.md`.

---

#### [ED-02] Detalles menores de ortotipografía, unidades, accesibilidad (`fig-alt`), apéndice de syllabus y glosario

**Categoría:** coherencia  
**Dimensiones afectadas:** coherencia, pedagogía  
**Severidad:** baja  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** varios ficheros de `06-procedimientos-operativos/` y `tools/anki/mazos/06-procedimientos-operativos/`

| Ubicación | Texto / situación actual | Corrección propuesta |
| --- | --- | --- |
| `cap01`–`cap08` (20 de 20 figuras) | Ninguna figura lleva atributo `fig-alt="..."` (y en `index.typ` faltan los 22 `alt:`) | Añadir `fig-alt` descriptivo a todas las figuras (accesibilidad y EPUB). |
| `cap01:138` | `manual de vuelo de un ASK-21 (Y recuerda: Usa las listas oficiales de tu propio avión)` | Sustituir «avión» por **«planeador»**, usar minúscula tras paréntesis/dos puntos (`y recuerda: usa...`) y unificar `ASK 21` (sin guion, como en las imágenes) frente a `ASK-21` (`cap01:136,138`). |
| `cap02:19` | `Fases del lanzamiento por torno o vehiculo` | Corregir tilde: **«vehículo»**. |
| `cap03:86` vs. `06-cap03-onda-esquema.png` | `nubes de rotor` en texto vs. `Nube rodillo` en la imagen | Aclarar en el texto «nubes de rotor (o nube rodillo)» para enlazar la lectura con la figura. |
| `cap06:34` | `95 %` y `99,9%` en la misma frase | Unificar espacio antes de `%` (`99,9 %`). |
| `cap07:117` | `previene el pérdida` | Corregir género: **«la pérdida»**. |
| `cap07:42-43` | `150 m ≈490 ft` y en la línea siguiente `150 m ≈ 500 ft` | Unificar redondeo y espacio (`150 m ≈ 490 ft` o `500 ft` de forma coherente). |
| `cap08:37` | `fuerzas G ... 3-4 G` | Unificar con la notación SI/colección (`3–4 g`, «factores de carga»). |
| `tools/anki/mazos/06-procedimientos-operativos/cap02.yml:45`, `cap07.yml:35,41` | `180º`, `45º`, `180º` (indicador ordinal `U+00BA`) | Sustituir por símbolo de grado `°` (`U+00B0`), como ya usan los `.qmd`. |
| `apendice-syllabus-oficial-easa---procedimientos-operativos.qmd:1,14` | `# Syllabus oficial EASA - procedimientos operativos`; sin formato de examen | Usar raya y mayúscula (`# Syllabus oficial EASA — Procedimientos operativos`) y añadir el formato oficial de **`AMC1 SFCL.135(c)`**: **10 preguntas tipo test, 20 minutos** (combinable con asignaturas 5, 7 y 8 en un cuadernillo de 40 preguntas / 80 minutos). |
| `glosario.qmd:72` | `Paracaídas de emergencia: Dispositivo individual de salvamento de accionamiento manual...` | Añadir «o automático mediante cinta estática» para alinear con `cap08:51`. |

**Derivados afectados:** edición inglesa (`en/06-operational-procedures/`), Anki (`cap02.yml`, `cap07.yml`).

**Acción editorial al aplicar:** registrar en `[En curso]` de `CHANGELOG-06.md` si se aplica.

---

## Comprobaciones cuantitativas

| Ubicación | Datos y fórmula | Resultado recalculado | Valor publicado | Estado |
| --- | --- | --- | --- | --- |
| `cap02:181-189` vs. `06-cap02-fusibles-tost.png` | Resistencias nominales Tost No. 1–7 (`daN`, tolerancia `±10 %`). | No. 1 negro `1000±100`, No. 2 marrón `850±85`, No. 3 rojo `750±75`, No. 4 azul `600±60`, No. 5 blanco `500±50`, No. 6 amarillo `400±40`, No. 7 verde `300±30`. | `1000, 850, 750, 600, 500, 400, 300 daN` | **correcto** *(conviene indicar tolerancia `±10 %`)* |
| `cap02:174` | `CS 22.581(b)(2)`: $Q_{\text{nom}} \ge 1{,}3 \cdot W_{\max}$ y $\ge 500\text{ daN}$. | `1,3 × peso máximo` y `≥ 500 daN`. | `1,3 veces el peso máximo` ni a `500 daN` | **correcto** |
| `cap03:91` | Conversión `10.000 ft` (`AMC1 SAO.OP.150`): $10000 \times 0{,}3048$. | `3.048 m`. | `10.000 ft, unos 3.000 m` | **correcto** |
| `cap04:54` | Corrección viento de cara: `20 km/h / 2`. | `+10 km/h`. | `+10 km/h` | **correcto** *(redacción de rachas ambigua: `TEC-12`)* |
| `cap04:107` | Velocidad suelo en viento de cola: $90 + 20\text{ km/h}$. | `110 km/h`. | `110 km/h` | **correcto** |
| `cap05:39` | Regla `1:10`: obstáculo $h = 10\text{ m} \Rightarrow d = 10 \times 10\text{ m}$. | `100 m`. | `100 metros` | **correcto** |
| `cap06:21` | Velocidad de cierre frontal: $150 + 150 = 300\text{ km/h} = 300/3{,}6\text{ m/s}$; tiempo para `300 m`: $300 / 83{,}33$. | `83,33 m/s`; `3,60 s`. | `83 metros por segundo`; «algo menos de cuatro segundos» | **correcto** |
| `cap06:25-30` | Distancia recorrida a `83,33 m/s` durante `3 s` (texto) vs. `12,5 s` (`FAA AC 90-48E`). | `3 s → 250,0 m`; **`12,5 s → 1.041,7 m`**. | `3 s` / «mucho más de 250 metros» | **incorrecto** *(contradice `FAA AC 90-48E` y Libro 2: `TEC-02`)* |
| `cap06:118` (`06-cap06-viento-cruzado.png`) | $V = 60\text{ kt}$, viento $10\text{ kt}$ a $30^\circ, 45^\circ, 90^\circ$: $\text{WCA} = \arcsin(\frac{10\sin\theta}{60})$, $GS = 60\cos(\text{WCA}) - 10\cos\theta$. | $30^\circ$: **`4,78°` (`≈5°`)**, `51,1 kt`; $45^\circ$: **`6,77°` (`≈7°`)**, `52,5 kt`; $90^\circ$: `9,59°` (`≈9,5°`), `59,2 kt`. | `aprox. 4°` / `51 kt`; `aprox. 6°` / `52 kt`; `aprox. 9,5°` / `59 kt` | **parcial** *(recuadros 1 y 2 redondeados a la baja: `PED-01`)* |
| `cap07:41-43` | Conversiones: `70 m`, `150 m`, `200 ft`, `800 ft` (`1 ft = 0,3048 m`). | `70 m = 229,7 ft`; `150 m = 492,1 ft`; `200 ft = 61,0 m`; `800 ft = 243,8 m`. | `70 m ≈ 230 ft`; `150 m ≈ 490 ft` (`:42`) y `≈ 500 ft` (`:43`); figura usa `200 ft` y `800 ft` | **parcial** *(inconsistencia de redondeo `:42` vs `:43` y desajuste con figura: `TEC-09`, `TEC-13`)* |
| `cap08:28-32,47` | Suma de alturas en salto desde `150 m`: salida `100 m` + cuenta `3 s` ($\tfrac{1}{2}g\cdot 3^2 = 44{,}1\text{ m}$ desde $v_0=0$, o `89,1 m` con $v_0=15\text{ m/s}$) + apertura `50–90 m`. | Total requerido `194–279 m`; con `50 m` restantes tras salir, margen real `0` a `−40 m` (sin contar los `3 s`). | `150 m` − `100 m` = «50 metros de margen de seguridad» + contar `3 s` | **incorrecto** *(aritmética contradictoria: `TEC-06`)* |
| `cap08:61` | Altura de caída equivalente a $v = 5\text{–}7\text{ m/s}$: $h = v^2/(2g)$ ($g = 9{,}80665\text{ m/s}^2$). | `5 m/s → 1,27 m`; `5,42 m/s → 1,50 m`; `6 m/s → 1,84 m`; **`7 m/s → 2,50 m`**. | «equivalente a saltar al suelo desde una altura de 1,5 metros» | **parcial** *(subestima el extremo superior de `7 m/s`: `TEC-14`)* |

---

## Rastreo de derivados

| Ruta | Proposición y ámbito | Origen canónico | Estado | Motivo |
| --- | --- | --- | --- | --- |
| `tools/anki/mazos/06-procedimientos-operativos/cap01.yml:25-33,52,59-63` | Documentos piloto/alumno (`SFCL.125`), IMSAFE «Un solo sí» y lista con asteriscos literales | `cap01` | **afectado** | Arrastra `NOR-01`, `COH-01`, `ED-01`. |
| `tools/anki/mazos/06-procedimientos-operativos/cap02.yml:16-21,37-46,65,67-71` | Listas colapsadas, `180º`, omisión `< 150 m`, «ponte a un lado», omisión seno crítico | `cap02` | **afectado** | Arrastra `COH-01`, `ED-01`, `ED-02`. |
| `tools/anki/mazos/06-procedimientos-operativos/cap03.yml` | Centrado de térmicas y oxígeno en onda (sin referencia `SAO.OP.150` / `10.000 ft`) | `cap03` | **afectado** | Verificar/alinear con `TEC-01` y actualización de `cap03:91`. |
| `tools/anki/mazos/06-procedimientos-operativos/cap04.yml:52-56,93-95` | `V_S` literal, omisión AFM y viento de cara, racha y salida de resbale | `cap04` | **afectado** | Arrastra `TEC-12`, `COH-01`, `ED-01`. |
| `tools/anki/mazos/06-procedimientos-operativos/cap05.yml:10` | `titulo` con `(*outlanding*)` crudo en nombre de mazo y pie | `cap05` | **afectado** *(cautela por `id_estable`)* | Arrastra `ED-01`. |
| `tools/anki/mazos/06-procedimientos-operativos/cap06.yml:44-53,61-62` | Omite `3 diámetros de rotor` y alerón al viento en toma cruzada | `cap06` | **afectado** | Arrastra `COH-01`. |
| `tools/anki/mazos/06-procedimientos-operativos/cap07.yml:22-37,41,65,108-117` | `45º`/`180º` ordinales, alturas/alabeos retorno, flutter con aerofrenos, Pitot/estática | `cap07` | **afectado** | Arrastra `TEC-04`, `TEC-05`, `TEC-13`, `ED-02`. |
| `tools/anki/mazos/06-procedimientos-operativos/cap08.yml:22-37` | Lista numerada colapsada, altura `150 m`, «interior del giro» y cuenta `1-2-3` | `cap08` | **afectado** | Arrastra `TEC-06`, `TEC-07`, `ED-01`. |
| `en/06-operational-procedures/cap01..08` e `imagenes/` | Traducción inglesa íntegra de texto y copia de las figuras | `06-procedimientos-operativos/` | **afectado** | Replica `NOR-01`, `TEC-01`–`TEC-12`, `COH-01`, `PED-01`. |
| `examenes/lecciones/06-procedimientos-leccion-01..08.md` y `examenes/oficial/06-procedimientos-examen-50.md` | Preguntas basadas en post-it (`leccion-07:55-360` sobre `150 m`/`70 m` y aerofrenos en flutter; `leccion-03` térmicas; `leccion-08` salto) | post-it de `06-procedimientos-operativos/` | **afectado** *(local, no va a remoto)* | Revisar tras modificar post-it y regenerar `make web-json` / `make lecciones-check`. |
| `02-factores-humanos/cap02:64` | Cita correctamente `12,5 segundos` (`FAA AC 90-48E`) | `02-factores-humanos/` | **comprobado sin cambio** | El Libro 2 es correcto; es el Libro 6 (`cap06:25-30`) el que debe alinearse (`TEC-02`). |
| `08-aeronave-sistemas/cap13-paracaidas-de-emergencia.qmd:60` | Cita `Mínimo recomendado: 150 m AGL` en el resumen y remite al Libro 6 cap. 8 (`08-cap13-secuencia-salto.jpg` es distinta a la del Libro 6) | `08-aeronave-sistemas/` | **afectado** *(revisar al auditar Libro 8)* | Alinear la cota mínima de abandono tras resolver `TEC-06`. |
| 14 remisiones entrantes desde Libros `01`, `03`, `04`, `05`, `07`, `08` hacia el Libro 6 | Capítulos `1, 2, 3, 4, 5, 7, 8` del Libro 6 | colección | **comprobado sin cambio** | Todas las 14 remisiones apuntan al capítulo y contenido correctos. |

---

## Cobertura del syllabus (`AMC1 SFCL.130`, ED Decision 2020/004/R)

| Epígrafe oficial | Estado | Evidencia en el libro | Observación |
| --- | --- | --- | --- |
| **6.1.** General requirements | **parcial** | `cap01:1-176` | Cubre documentación (`SFCL.045`, `SAO.GEN.155`), PIC (`SAO.GEN.130`), IMSAFE, pasajeros (`SFCL.115(a)(2)`, `SFCL.160(e)`), montaje/PCC, remolque en carro, anclaje, traslado, prevuelo y `CB-SIFT-CBE`/`CRISE`. Corregir `NOR-01` (dos anexos, plan de vuelo ATS, copias electrónicas, `SFCL.045(b)`), regresión «Un solo sí» (`COH-01`) y añadir `SAO.OP.135/140/145` (`SYL-01`). |
| **6.2.** Launch methods | **parcial** | `cap02:1-223` | Cubre torno (5 reglas, fraseología, rotura), aerotow (posición alta, señales, *Boxing the Wake*, *slack line*), autolanzamiento, coche, goma, inspección de equipo, ganchos, fusibles Tost y *emergency briefing*. Corregir física invertida de *slack line* (`TEC-03`), completar fallo de suelta y señal del remolcador (`COH-01`, `SYL-01`), añadir *low tow*, fases del torno y remisión a `SFCL.155` (`PED-01`, `SYL-01`). |
| **6.3.** Soaring techniques | **parcial** | `cap03:1-117` | Cubre térmicas, anillo MacCready, hilo lateral, ladera, onda (`SAO.OP.150` / `10.000 ft`) y lastre de agua. Corregir regla invertida de centrado de térmicas (`TEC-01`), «sustentación dinámica» y definición de MacCready (`TEC-14`), y añadir **sentido de giro en térmica** y alcance `SERA.3210(c)(3)(i)` (`SYL-01`). |
| **6.4.** Circuits and landing | **parcial** | `cap04:1-135` | Cubre circuito, `FUSTALL`/`WULF`, gestión de velocidad/gradiente, aerofrenos, resbale lateral, viento de cola y PIO. Sustituir `06-cap04-resbale-lateral.png` (`TEC-10`), alinear `06-cap04-circuito-estandar.jpg` y `06-cap04-pio-cabeceo.png` (`PED-01`), y precisar factor de racha y salida de resbale (`TEC-12`). |
| **6.5.** Outlanding | **cubierto** | `cap05:1-122` | Cobertura excelente y práctica: escalera `600/450/300 m`, 7 S, superficies, aproximación conservadora, *ground loop* deliberado y post-aterrizaje (aseguramiento, GPS/ELT, supervivencia, propietario). Revisar prelación barbecho/rastrojo y orientación al viento (`TEC-14`), añadir `SAO.IDE.125` (`SYL-01`) y ID de tabla (`ED-01`). |
| **6.6.** Special operational procedures and hazards | **parcial** | `cap06:1-152` | Cubre colisiones/escaneo, FLARM, aves/buitres, estela turbulenta (incl. helicópteros `3` diámetros), engelamiento/lluvia, viento cruzado, horizonte falso, ladera y amerizaje (doctrina DG). Corregir `3 s` → `12,5 s` (`TEC-02`), distinguir FLARM/PowerFLARM (`TEC-11`), añadir *wing-low* y corregir «sin viento lateral» (`TEC-14`), eliminar duplicado de ladera y mencionar tráfico mixto/vuelo en nube (`SYL-01`). |
| **6.7.** Emergency procedures | **parcial** | `cap07:1-190` | Cubre rotura de cable, fallo de suelta, fuego a bordo, bloqueo de mandos, *flutter*, Pitot/estática, apertura de cúpula y vaciado asimétrico. Rehacer `06-cap07-lastre-asimetrico.png` (`TEC-08`) y `06-cap07-emergencia-altura.jpg` (`TEC-09`), corregir Pitot/estática (`TEC-04`), matizar aerofrenos en *flutter* (`TEC-05`), validar umbrales/alabeos (`TEC-13`), añadir **fallo de tren** (`SYL-01`) y prohibición de retraer motor en llamas (`TEC-14`). |
| **6.8.** Emergency parachute operation and landing | **parcial** | `cap08:1-112` | Cubre decisión de abandono, altura mínima, secuencia de 5 pasos, giro/PLF, viento fuerte, obstáculos (árboles, agua, líneas eléctricas) e inspección/mantenimiento. Corregir aritmética de `150 m` y cuenta `1-2-3` (`TEC-06`), validar con experto el lado de salto en barrena y cúpula (`TEC-07`), sustituir `06-cap08-paracaidas.jpeg` y corregir `06-cap08-secuencia-salto.jpg` (`PED-01`). |

---

## Lo que funciona

- **Orientación operativa genuina para el piloto de planeador:** la escalera de decisión `600 / 450 / 300 m` en fuera de campo (`cap05:23-25`), las cinco reglas del torno con explicación física de cada una (`cap02:25-44`), el protocolo ante alertas FLARM (`cap06:52-55`), la regla de pasar **por encima** de los buitres ibéricos (`cap06:69-73`) y la doctrina moderna de **amerizaje con tren extendido** respaldada por los ensayos de DG Flugzeugbau (`cap06:140`) son piezas de enorme valor real en cabina.
- **Convivencia natural entre estándar europeo y tradición española:** emparejar `CB-SIFT-CBE` con `CRISE` (`cap01:140-164`) y `FUSTALL` con `WULF` (`cap04:28-46`) prepara al alumno tanto para el examen europeo como para la instrucción diaria en aeroclubs españoles.
- **Correcciones recientes bien consolidadas:** la selección de ganchos por AFM/placas y exigencia de suelta automática (`back-release`) en torno (`cap02:144,162`), la referencia exacta de `SAO.OP.150` / `AMC1 SAO.OP.150` (`10.000 ft`, `cap03:91`), la alineación del procedimiento de fallo de suelta en `glosario.qmd:42` y la corrección de la entrada de turbulencia de estela (`glosario.qmd:93`) son rigurosas y deben preservarse.
- **Figuras de alta calidad que conviene conservar intactas:** `06-cap01-prevuelo.jpg`, `06-cap02-torno-fases.jpg`, `06-cap02-boxing-wake.jpg`, `06-cap03-centrado-termica.jpg`, `06-cap03-onda-esquema.png`, `06-cap04-aerofrenos-angulo.jpg`, `06-cap05-7s-campo.jpg` y `06-cap06-escaneo-visual.jpg`.
- **Integridad de preliminares y remisiones de colección:** los cuatro preliminares comunes son idénticos byte a byte a los del libro 01, la remisión saliente (`cap01:31` → Libro 4 cap. 6) y las 14 remisiones entrantes desde otros seis libros son todas exactas.

---

## Prioridades

1. **Prioridad 1 — Correcciones obligatorias antes de cerrar `1.0` (11 hallazgos altos):**
   - **Errores técnicos y de seguridad en texto:** `TEC-01` (invertir la regla de oro/post-it de centrado de térmicas), `TEC-02` (`3 s` → `12,5 s` de `FAA AC 90-48E` alineado con el Libro 2), `TEC-03` (física invertida del cable flojo), `TEC-04` (bloqueo Pitot parcial/total y sobreindicación letal del anemómetro al descender con estática bloqueada), `TEC-06` (aritmética de `150 m` y excepción de baja altura en la cuenta `1-2-3`), `TEC-05` (validar y matizar aerofrenos en *flutter* con `+3,5 g` de `CS 22.345(a)`), `TEC-07` (validar con experto lado de salto en barrena y cúpula según AFM).
   - **Figuras graves (retirada provisional o sustitución):** `TEC-08` (`06-cap07-lastre-asimetrico.png` invertida), `TEC-09` (`06-cap07-emergencia-altura.jpg` sin torno y aterrizaje en cola a `800 ft`) y `TEC-10` (`06-cap04-resbale-lateral.png` de viraje en lugar de resbale de aproximación).
   - **Normativa:** `NOR-01` (Part-SAO/SFCL como anexos del Reglamento de Ejecución 2018/1976, lista completa de `SAO.GEN.155`, copias electrónicas y `SFCL.045(b)` en el cuerpo).
2. **Prioridad 2 — Mejoras medias de mayor retorno técnico, pedagógico y editorial (8 hallazgos medios):**
   - `COH-01` (corregir regresión «Un solo sí» en `cap01:172`/Anki, completar «bajo y a la izquierda» en `cap02:219`/Anki, corregir «diedro con alabeo» en `cap07:163` y subsanar omisiones críticas en 4 tarjetas Anki), `SYL-01` (añadir fallo de tren de aterrizaje prometido en `introduccion.qmd:7`, sentido de giro en térmica y alcance `SERA.3210(c)(3)(i)`), `TEC-11` (FLARM clásico vs. PowerFLARM/ADS-B), `TEC-12` (factor de racha sin doble conteo y salida de resbale), `TEC-13` (validación `FI(S)` de `150 m`/`70 m` y alabeos), `TEC-14` (siete ajustes técnicos menores), `PED-01` (revisión de las otras 6 figuras) y `ED-01` (IDs `{#tbl-}` para recuperar los 3 pies de tabla en PDF, citar figuras huérfanas, sangrar listas de `cap07`, arreglar HTML en Anki y completar `bibliografia.qmd`).
3. **Prioridad 3 — Ajustes menores (`PED-02`, `ED-02`):** añadir `fig-alt` a las 20 figuras, corregir erratas puntuales («el pérdida», «vehiculo», «avión», `99,9%`, `180º`/`45º` en Anki), corregir «adaptada al español» en `CB-SIFT-CBE`, añadir `10 preguntas / 20 min` en el apéndice de syllabus y actualizar `glosario.qmd:72`.

---

## Pendiente de verificar (criterio de experto `FI(S)` / `FE(S)`)

- **Dirección de salto en barrena y desprendimiento de cúpula (`cap08:44,46`, `TEC-07`):** confirmar con un **`FI(S)` / `FE(S)`** y un especialista en paracaídas de emergencia si la instrucción estándar para planeadores modernos en barrena debe prescribir salir hacia el **exterior** de la rotación (a favor de la fuerza centrífuga) o hacia el lado más despejado según geometría/giro, y aprobar la redacción dependiente del AFM para el desprendimiento de cúpula.
- **Uso de aerofrenos durante un episodio de *flutter* (`cap07:102,164,186`, `TEC-05`):** validar con un **`FI(S)` / `FE(S)`** la redacción que prioriza la reducción suave de velocidad sin sobrecargar en $g$ y subordina los aerofrenos al límite del AFM y al factor de carga reducido `+3,5 g` (`CS 22.345(a)`).
- **Cotas de retorno y alabeos en fallo de lanzamiento (`cap07:36-43`, `TEC-13`):** validar con un **`FI(S)` / `FE(S)`** si mantener `70 m` / `45°` como referencia en remolque por avión junto a `150 m` / `30°` en torno, o elevar la referencia formativa de remolque para alumnos SPL (p. ej. `100 m` / `300 ft`) explicando las condiciones del campo.
- **Prelación de superficies barbecho vs. rastrojo (`cap05:49-50`, `TEC-14`):** confirmar con un **`FI(S)`** con experiencia en fuera de campo en la península ibérica si el **rastrojo segado** debe figurar como primera opción por encima del **barbecho** (a menudo labrado o blando).

---

## Fuentes consultadas

| Fuente | Edición o vigencia | Apartados usados | Naturaleza | Fuerza | Consulta |
| --- | --- | --- | --- | --- | --- |
| Reglamento de Ejecución (UE) 2018/1976 (`recursos/fuentes/ue/reg-2018-1976-part-sao-sfcl-consol-2021-11-15.pdf`) | Consolidado 2021-11-15 (vigente a 2026) | `SAO.GEN.130`, `SAO.GEN.155`, `SAO.OP.135/140/145/150`, `SAO.IDE.100/105/125/130/135`; `SFCL.045`, `SFCL.115(a)(2)`, `SFCL.125`, `SFCL.155`, `SFCL.160(e)` | primaria | vinculante | 2026-12-11 |
| EASA *Easy Access Rules for Sailplanes* (`recursos/fuentes/easa/easa-easy-access-rules-sailplanes-2022-11.pdf`) | Publicado nov. 2022 (incl. Part-SAO/SFCL y CS-22 Amendment 3 / `ED Decision 2021/013/R`) | `AMC1 SFCL.130` (`6.1`–`6.8`), `AMC1 SFCL.135(c)` (`10 preg., 20 min`), `AMC1 SAO.GEN.130(f)` (`8 h` / `0,2 g/l`), `AMC1 SAO.GEN.155`, `AMC1 SAO.OP.150` (`10.000 ft`), `AMC1 SFCL.045(a)(4)`; `CS 22.345(a)`, `CS 22.581`, `CS 22.583`, `CS 22.585`, `CS 22.1583`, `CS 22.1585` | primaria (compilación oficial EASA) | Reglamento/CS vinculante; AMC/GM no vinculante | 2026-12-11 |
| Reglamento de Ejecución (UE) n.º 923/2012 — SERA (`recursos/fuentes/ue/reg-923-2012-sera-consol-2025-05-01.pdf`) | Consolidado 2025-05-01 (vigente a 2026) | `SERA.3210` (derecho de paso y alcance entre planeadores `c)(3)(i)`), `SERA.11015` (interceptación) | primaria | vinculante | 2026-12-11 |
| FAA `AC 90-48E` *Pilots' Role in Collision Avoidance* (`recursos/fuentes/faa/faa-ac-90-48e-ver-y-evitar-2022.pdf`) | 2022-10-20 | §8.1.4, Table 1, p. 6 (`12,5 s` totales de detección y reacción) | primaria (autoridad EE. UU.) | no vinculante | 2026-12-11 |
| FAA `AC 90-23G` *Aircraft Wake Turbulence* (`recursos/fuentes/faa/faa-ac-90-23g-estela-turbulenta-2014.pdf`) | 2014-02-10 | §6–7 (generación de vórtices desde la rotación), §10 p. 13 (helicópteros, `3` diámetros de rotor) | primaria (autoridad EE. UU.) | no vinculante | 2026-12-11 |
| FAA *Glider Flying Handbook* (`FAA-H-8083-13B`, `recursos/fuentes/faa/faa-h-8083-13b-glider-flying-handbook-2024.pdf`) | 2024 | Cap. 3 (flutter p. 3-10), Cap. 6 (amarre/traslado pp. 6-2 a 6-3), Cap. 7 (señales Fig. 7-2, *slack line* p. 7-14, *Boxing the Wake* Fig. 7-15, aproximación/rachas/resbale pp. 7-33 a 7-37), Cap. 8 (*cannot release* Fig. 8-1, rotura Fig. 8-6 p. 8-5, fuego p. 8-24), Cap. 10 (térmicas) | secundaria (autoridad EE. UU.) | no vinculante | 2026-12-11 |
| FAA *Pilot's Handbook of Aeronautical Knowledge* (`FAA-H-8083-25C`, `recursos/fuentes/faa/faa-h-8083-25c-phak-2023.pdf`) | 2023 | Cap. 8, pp. 8-10 a 8-11 (*Blocked Pitot System* y *Blocked Static System*) | secundaria (autoridad EE. UU.) | no vinculante | 2026-12-11 |
| Helmut Reichmann, *Cross-Country Soaring* / *Vuelo sin motor: técnicas avanzadas* | Paraninfo, 1992 (y ed. inglesa) | Método 3 de centrado de térmicas (aplanar al mejorar ascenso, cerrar al empeorar) | secundaria (referencia clásica) | no vinculante | 2026-12-11 |
| FLARM Technology (`https://www.flarm.com/`) | Documentación técnica vigente 2026 | Diferencias *Classic FLARM* vs. *PowerFLARM* (ADS-B Out 1090ES, Modo S/C, alcance y FANET+) | primaria (fabricante) | no vinculante | 2026-12-11 |
| DG Flugzeugbau (AFM serie DG-1000/1001 y notas técnicas de amerizaje) | Vigente | Procedimiento de amerizaje con tren extendido (*gear down*) para evitar efecto succión/buceo de la cabina | primaria (fabricante) | no vinculante (específico de modelo) | 2026-12-11 |
| TOST GmbH Flugzeuggerätebau (tabla de fusibles reproducida en `06-cap02-fusibles-tost.png`) | Catálogo vigente | Resistencias nominales No. 1–7 (`1000`–`300 daN ±10 %`) | primaria (fabricante) | no vinculante | 2026-12-11 |

---

## Alcance y límites

- **Cobertura documental:** la normativa europea operativa y de licencias (`Reglamento de Ejecución (UE) 2018/1976`, `AMC1 SFCL.130`, `AMC1 SFCL.135`, `CS-22` hasta Amendment 3, `SERA` consolidado a 2025-05-01) y las fuentes técnicas FAA (`AC 90-48E`, `AC 90-23G`, `FAA-H-8083-13B` 2024 y `FAA-H-8083-25C` 2023) se han verificado en texto íntegro local en `recursos/fuentes/`. Las especificaciones de FLARM, DG Flugzeugbau, Reichmann y doctrina BGA de abandono se contrastaron por consulta web vigente a 2026-12-11.
- **Alcance excluido:** no se ha auditado la calidad lingüística de la traducción inglesa `en/06-operational-procedures/` (solo se ha rastreado como derivado de propagación), ni se ha modificado ningún fichero del libro, mazo Anki, figura ni `CHANGELOG-06.md`.
- **Límite de competencia:** esta auditoría asistida no sustituye la validación operativa de un instructor `FI(S)`, un examinador `FE(S)` ni un plegador/especialista certificado de paracaídas de emergencia, ni prevalece en ningún caso sobre el Manual de Vuelo aprobado (AFM) de cada planeador concreto.
