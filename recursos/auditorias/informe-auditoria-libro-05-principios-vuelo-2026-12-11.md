# Auditoría del libro 05: *Principios de Vuelo*

**Libro:** 05. Principios de Vuelo  
**Fuente:** `05-principios-vuelo/`: `cap01`…`cap07-*.qmd`, `licencia.qmd`, `dedicatoria.qmd`, `epigrafe.qmd`, `reconocimientos.qmd`, `introduccion.qmd`, `apendice-syllabus-oficial-easa---principios-de-vuelo.qmd`, `glosario.qmd`, `bibliografia.qmd`, `colofon.qmd`, `contracubierta.qmd`  
**Versión:** `1.0-rc.11` (`05-principios-vuelo/_quarto.yml:6`), más los ajustes registrados en `[En curso]` de `CHANGELOG-05.md` (presentación del glosario, reconocimientos y ediciones de bibliografía)  
**Estado editorial:** Candidato de versión (`make estados`)  
**Fecha:** 2026-12-11  
**Modalidad:** completa (pedagógica, editorial y de rigor técnico/normativo sobre todo el libro)  
**Base de comparación:** `main` en `fcbaff9` (no existe informe de auditoría previo del libro 05 en `recursos/auditorias/`)  
**Verificación externa:** completa en las fuentes primarias europeas y manuales técnicos de referencia vigentes a 2026-12-11, verificados en copia íntegra local en `recursos/fuentes/` y consultas web complementarias: Reglamento de Ejecución (UE) 2018/1976 (Part-SAO y Part-SFCL, consolidado a 2021-11-15), EASA *Easy Access Rules for Sailplanes* (ed. nov. 2022, que integra Part-SAO, Part-SFCL, `AMC1 SFCL.130`, `AMC1 SFCL.135` y el texto completo de **CS-22** hasta Amendment 3 / `ED Decision 2021/013/R`), FAA *Glider Flying Handbook* (`FAA-H-8083-13B`, 2024), FAA *Pilot's Handbook of Aeronautical Knowledge* (`FAA-H-8083-25C`, 2023) y especificaciones oficiales de fabricante (Alexander Schleicher ASK 21). Quedan únicamente dos matices de técnica de instrucción y procedimiento en vuelo (recuperación de pérdida y momento de uso de aerofrenos en picado en espiral) y un criterio de lastre pendientes de validación por instructor `FI(S)` / `FE(S)`.

**Derivados revisados:**
- mazos Anki `tools/anki/mazos/05-principios-vuelo/cap01.yml`…`cap07.yml` (tarjetas vivas);
- inspección visual directa de las **14 figuras** de `05-principios-vuelo/imagenes/`;
- `05-principios-vuelo/index.typ` (verificación de maqueta Typst/PDF);
- edición inglesa `en/05-principles-of-flight/` y sus mazos Anki en `tools/anki/mazos/en/05-principles-of-flight/` (rastreada como derivado de propagación, no auditada como traducción);
- banco de examen local (`examenes/lecciones/05-principios-leccion-01.md`…`07.md` y `examenes/oficial/05-principios-examen-50.md`) y capítulos relacionados de la colección (`06-procedimientos-operativos`, `07-planificacion-rendimiento`, `08-aeronave-sistemas`).

---

## Resumen ejecutivo

El libro 05 (*Principios de Vuelo*) destaca por un tono claro, directo y genuinamente enfocado al piloto de planeador: desmiente mitos clásicos (como la falsa suma de Bernoulli y Newton en `cap01:12`), integra los conceptos al vuelo a vela real (perfiles laminares y mosquitos en el borde de ataque, turbuladores, gran alargamiento, *winglets*, hilo de lana, lastre de agua, vuelo de onda y reducción de $V_{NE}$ con altitud) y sigue exactamente los 7 epígrafes de `AMC1 SFCL.130`. Los preliminares comunes son idénticos byte a byte a los del libro 01 y la compilación Typst (`index.typ`) es limpia.

Esta auditoría no detecta **ningún hallazgo bloqueante**, pero sí **10 hallazgos de severidad alta** —6 técnicos en figuras con errores graves o contradictorios, 1 contradicción técnica directa en el texto (`resbale` vs. `derrape`), 2 normativos sobre CS-22 y 1 pedagógico estructural— que conviene resolver antes de cerrar la versión `1.0`:

- **Figuras con errores técnicos o procedimentales graves (6 altas confirmadas):**
  1. `05-cap01-efecto-suelo.jpg` dibuja líneas de corriente con flechas apuntando **hacia delante** (en el sentido de avance del planeador) y contradice al texto con cotas geométricas incoherentes (`h > b/2` arriba y `h < c` —cuerda, ~20 veces menor que la envergadura— abajo) (`TEC-01`).
  2. `05-cap02-factor-de-carga-alabeo.png` representa una curva matemáticamente falsa de $n = 1/\cos\phi$: sitúa **`2 g` en `54°`** (no en `60°`), marca `~2,5 g` a `60°` y `4 g` a `70°` (real `2,92 g`), permanece plana en `1 g` hasta `30°` y extiende el eje horizontal hasta **`100°`** (`TEC-02`).
  3. `05-cap03-efecto-veleta.png` ilustra un despegue en remolque con viento cruzado (propio del Libro 6) en lugar de la estabilidad direccional en vuelo libre, y su panel 3 dibuja el planeador desplazado a la **derecha** de la pista mientras su propio texto dice *«se desplaza a la **izquierda** por efecto del viento»* (`TEC-03`).
  4. `05-cap05-diagrama-vn.png` reproduce el gráfico estadounidense del SGS 1-35 **en inglés y unidades imperiales (`mph`, `FPS`)**, incompatible con la envolvente CS-22 del texto (no se estrecha hacia $V_D$, no rotula $V_A/V_{RA}/V_{NE}/V_D$), arrastra errores gráficos (`Cond 3 Pos. Gust L.F. = 3.55` dibujado en `+5,6 g`; `V_G = 154 MPH` dibujado en `~167 mph`) y colisiona con el glosario, donde `V_G` significa velocidad de mejor planeo (`TEC-05`).
  5. `05-cap06-recuperacion-barrena.png` **omite dos pasos críticos de seguridad** —empujar la palanca hacia adelante (panel 5 dice solo *«centramos la palanca»*) y neutralizar el pedal antes de recoger—, muestra en el panel 6 tirar de palanca con un **alabeo de ~45°** y además queda **sin citar** (`@fig-`) en el texto (`TEC-06`).
  6. `05-cap07-espiral-vs-barrena.png` **no compara espiral y barrena** (muestra únicamente 9 viñetas de una espiral hasta rotura, con alabeos contradictorios y «falla estructural») y su pie (`cap07:18`) atribuye el diagnóstico al **«altímetro»** en lugar del **«anemómetro»**, contradiciendo al párrafo inmediato (`TEC-07`).
- **Rigor técnico y normativo en el texto (3 altas confirmadas):**
  7. `cap04:18` (y Anki `cap04.yml:29`) afirma que el pedal en un viraje corrige la guiñada adversa *«forzando al morro a seguir la curva suavemente **sin derrapar**»*, confundiendo **resbale (*slip*, falta de pedal)** con **derrape (*skid*, exceso de pedal)** y contradiciendo al propio `cap04:31` (`TEC-04`).
  8. `glosario.qmd:117` cita un apartado **inexistente** de CS-22 (**`CS 22.1585(o)(2)`**; `CS 22.1585` termina en `(n)`) para la limitación de 1/3 de mando cerca de $V_{NE}$, que procede realmente de `AMC 22.423(c)–(d)`, `CS 22.441(b)`, `CS 22.455(b)` y `AMC 22.1581` §2.2 (`CS 22.1583(a)(1)`), donde es **limitación aprobada** del AFM y no mero *Airmanship* como en `cap05:46-48` (`NOR-01`).
  9. `cap05` presenta los factores de carga de `CS 22.337` como fijos en vez de mínimos de certificación, **omite la caída del factor límite a `+3,5 g` con aerofrenos extendidos (`CS 22.345(a)`)** y la **dependencia de $V_A$ con el peso**, mezcla $V_A$ con $V_{RA}$ en turbulencia (`cap05:29,62`) y no introduce la distinción carga límite / carga última (`1,5`, `CS 22.303`) ni la envolvente de ráfagas (`CS 22.333(c)`) (`NOR-02`).
- **Estructura pedagógica (1 alta pedagógica):**
  10. `cap01` utiliza **cuerda**, **ángulo de ataque** y **viento relativo** sin definirlos previamente (ni incluye la ecuación de sustentación pese a citar sus cuatro variables en el glosario), y `cap04` arranca directamente en la guiñada adversa sin presentar los **tres ejes de giro**, los **tres mandos primarios** ni sus **efectos secundarios** (`PED-01`).

A ello se suman **9 hallazgos medios**: contradicciones internas entre capítulos y glosario (`fugoide` de amortiguamiento débil en `cap03` frente a «bien amortiguado» en `glosario:72`, y Bernoulli/Newton aditivo en `glosario:18,96`); remisión errónea al Libro 7 (`cap02:47` apunta al cap. 2 en lugar del cap. 1) e incoherencias post-it/Anki («noche» inventado en `cap07:50`, omisión de L/D invariante con lastre en `cap02:78`); salto causal en la explicación CG/CP/estabilizador horizontal; matices técnicos en recuperación de pérdida/barrena/espiral (dos puntos para validación `FI(S)`); defectos secundarios en otras 4 figuras; matices sobre descarga de lastre, fineza del ASK 21 (`34:1`) y plazo de la espiral; repetición casi literal del bloque `60° / 2 g / +41 %` en tres capítulos y ausencia total de ejercicios guiados; lagunas parciales de syllabus (`SYL-01`); y omisión de `CS-22` en `bibliografia.qmd` junto al título incompleto del Reglamento de Ejecución (UE) 2018/1976 (`cap03:50`). Los detalles menores de ortotipografía, unidades y grafía se agrupan en `ED-02` y `PED-03`.

| Dimensión | Veredicto | Motivo breve |
| --- | --- | --- |
| Calidad pedagógica | requiere correcciones | Enfoque excelente para planeadores, pero faltan definiciones base en `cap01` y los tres ejes/mandos en `cap04` (`PED-01`), se repite el bloque `60°/2 g` en tres capítulos sin ningún ejercicio práctico (`PED-02`) y 6 figuras transmiten modelos mentales o procedimientos erróneos (`TEC-01`–`TEC-03`, `TEC-05`–`TEC-07`). |
| Calidad editorial | requiere correcciones | Preliminares comunes alineados byte a byte y Typst limpio, pero falta `CS-22` en `bibliografia.qmd` (`ED-01`), hay 1 remisión errónea al Libro 7 (`COH-02`), 1 figura huérfana sin `@fig-` (`TEC-06`), 13 de 14 figuras sin `fig-alt` y grafía heterogénea (`1g`/`2 Gs`/`60º`) (`ED-02`). |
| Fiabilidad técnica y normativa | requiere correcciones *(verificación normativa completa; 2 consultas operacionales a `FI(S)`)* | 6 figuras con errores graves (`TEC-01`–`TEC-03`, `TEC-05`–`TEC-07`), confusión resbale/derrape (`TEC-04`), cláusula inexistente `CS 22.1585(o)(2)` (`NOR-01`), omisiones de `CS 22.345(a)` y `V_A`/`V_RA` (`NOR-02`) y contradicción del fugoide en glosario (`COH-01`). |
| Cobertura del syllabus | correcto con mejoras | Los 7 epígrafes de `AMC1 SFCL.130` (`5.1`–`5.7`) se corresponden 1 a 1 con los 7 capítulos; faltan elementos clave en `5.1` (geometría del perfil y ecuación de sustentación), `5.2` (descomposición de fuerzas en planeo y $n = 1/\cos\phi$), `5.3` (corto periodo y balanceo holandés), `5.4` (ejes, mandos primarios y efecto secundario del timón) y `5.5` (ráfagas, aerofrenos `+3,5 g` y `V_A` con masa) (`SYL-01`). |
| Coherencia y derivados | requiere correcciones | Contradicciones cuerpo–glosario (`COH-01`), remisión errónea al Libro 7 cap. 2 y «noche» inventado en post-it/Anki de `cap07` (`COH-02`), choque de `V_G` entre glosario y figura V-n (`TEC-05`, `PED-03`), e impactos confirmados en Anki, `en/05-principles-of-flight/` y banco de examen local. |

**Recomendación editorial:** **`apto con correcciones`.** La arquitectura del manual y su voz pedagógica orientada al vuelo a vela son muy valiosas; resolviendo los 10 hallazgos altos (en especial la retirada/sustitución de las 6 figuras con errores graves y las correcciones de `cap04`, `cap05` y `glosario`) y los ajustes medios prioritarios —junto con las dos consultas operacionales a `FI(S)`—, el volumen quedará listo para la versión `1.0`.

### Veredicto por capítulo

| Cap. | Título | Peor hallazgo | Recomendación |
| --- | --- | --- | --- |
| 01 | Aerodinámica (flujo de aire) | alta (`TEC-01`, `PED-01`); media (`COH-01`, `TEC-08`, `TEC-10`, `SYL-01`) | apto con correcciones |
| 02 | Mecánica de vuelo | alta (`TEC-02`); media (`COH-02`, `TEC-10`, `TEC-11`, `PED-02`, `SYL-01`) | apto con correcciones |
| 03 | Estabilidad | alta (`TEC-03`); media (`COH-01`, `TEC-08`, `TEC-10`, `TEC-11`, `ED-01`, `SYL-01`) | apto con correcciones |
| 04 | Control | alta (`TEC-04`, `PED-01`); media (`SYL-01`) | apto con correcciones |
| 05 | Limitaciones (factor de carga y maniobras) | alta (`NOR-01`, `NOR-02`, `TEC-05`); media (`PED-02`, `SYL-01`) | apto con correcciones |
| 06 | Pérdida de sustentación (*stalling*) y autorrotación (*spinning*) | alta (`TEC-06`); media (`COH-02`, `TEC-09`, `PED-02`, `SYL-01`) | apto con correcciones |
| 07 | Picado en espiral (*spiral dive*) | alta (`TEC-07`); media (`COH-02`, `TEC-09`) | apto con correcciones |
| — | Apéndice (Syllabus oficial EASA) | baja (`ED-02`) | apto con mejoras |
| — | Glosario | alta (`NOR-01`); media (`COH-01`, `TEC-08`); baja (`PED-03`, `ED-02`) | apto con correcciones |
| — | Bibliografía | media (`ED-01`) | apto con mejoras |
| — | Preliminares comunes | — | apto |

---

## Hallazgos

Los hallazgos se ordenan por severidad y, dentro de cada nivel, por orden de aparición en el libro. Los defectos menores de ortotipografía, grafía de unidades y formato se agrupan en `ED-02` al final de la sección.

### Bloqueante

Ninguno.

---

### Alta

#### [TEC-01] Figura del efecto suelo (`05-cap01-efecto-suelo.jpg`) con flujo de aire invertido hacia delante y cotas geométricas incoherentes (`h > b/2` vs. `h < c`)

**Categoría:** técnica  
**Dimensiones afectadas:** técnica, pedagogía, coherencia  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `05-principios-vuelo/cap01-aerodinamica-flujo-de-aire.qmd:60,67` y `05-principios-vuelo/imagenes/05-cap01-efecto-suelo.jpg`

> `cap01:60`: Cuando el planeador vuela a muy baja altura sobre la pista —generalmente por debajo de una envergadura de ala sobre el terreno—, entra en una zona de influencia aerodinámica denominada **efecto suelo**.  
> `cap01:67`: `![El efecto suelo: reducción de torbellinos y mejora transitoria del planeo en proximidad al terreno.](imagenes/05-cap01-efecto-suelo.jpg){#fig-05-cap01-efecto-suelo}`

**Problema:** La inspección visual directa de `05-cap01-efecto-suelo.jpg` revela dos errores físicos graves:
1. **Sentido de flujo físicamente imposible:** el planeador vuela hacia la derecha (morro a la derecha, vórtices detrás de la cola a la izquierda), por lo que el viento relativo debe fluir de derecha a izquierda. Sin embargo, en ambos paneles las líneas de corriente que pasan por debajo del fuselaje y salen hacia la derecha llevan puntas de flecha apuntando **hacia la derecha** (hacia delante, en el mismo sentido de vuelo), mientras en el panel superior las mismas líneas bajo la cola apuntan hacia la izquierda (flujo divergente desde la panza del planeador).
2. **Cotas de altura contradictorias e incorrectas:** el panel superior rotula `FUERA DEL EFECTO SUELO (h > b/2)` y el panel inferior `EN EFECTO SUELO (h < c)`. En aerodinámica, `c` es la **cuerda** alar (~0,6–0,9 m en un planeador), unas 20 veces inferior a la **envergadura** `b` (15–18 m). El efecto suelo depende de la relación $h/b$ (aparece por debajo de una envergadura $h < b$ y se intensifica marcadamente por debajo de media envergadura $h < b/2$), contradiciendo además el texto inmediato (`cap01:60`).

**Impacto:** El alumno interioriza un sentido de flujo imposible y confunde cuerda (`c`) con envergadura (`b`) como escala característica del efecto suelo.

**Evidencia:** FAA, *Glider Flying Handbook* (`FAA-H-8083-13B`, 2024, `recursos/fuentes/faa/faa-h-8083-13b-glider-flying-handbook-2024.pdf`, cap. 3, p. 3-5): *«Operating within one wingspan above the ground modifies the three-dimensional airflow pattern around the glider. This ground effect decreases downwash, reduces the size and effect of wingtip vortices, reduces induced drag, and results in more efficient flight.»*

**Propuesta:** Retirar provisionalmente o rehacer `05-cap01-efecto-suelo.jpg` con todas las líneas de corriente fluyendo consistentemente en sentido opuesto al movimiento (de delante hacia atrás), usando la misma variable geométrica `b` en ambos paneles (`h > b` fuera de efecto suelo y `h < b` / intenso para `h < b/2` en efecto suelo) y añadiendo atributo `fig-alt`.

**Derivados afectados:** figura (`05-principios-vuelo/imagenes/05-cap01-efecto-suelo.jpg`), edición inglesa (`en/05-principles-of-flight/imagenes/05-cap01-efecto-suelo.jpg` y `cap01-aerodynamics-airflow.qmd`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-05.md`.

---

#### [TEC-02] Gráfica del factor de carga en viraje (`05-cap02-factor-de-carga-alabeo.png`) con curva matemáticamente falsa (`2 g` en `54°`, eje hasta `100°`)

**Categoría:** técnica  
**Dimensiones afectadas:** técnica, pedagogía, coherencia  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `05-principios-vuelo/cap02-mecanica-de-vuelo.qmd:62-64` y `05-principios-vuelo/imagenes/05-cap02-factor-de-carga-alabeo.png`

> `cap02:62`: En un viraje de 60° de inclinación, la estructura —y el piloto— soportan **2g**: el planeador pesa estructuralmente el doble, y el ala debe generar el doble de sustentación. A 75° la carga llega casi a 4g (@fig-05-cap02-factor-de-carga-alabeo).  
> `cap02:64`: `![El factor de carga en función del ángulo de alabeo](imagenes/05-cap02-factor-de-carga-alabeo.png){#fig-05-cap02-factor-de-carga-alabeo}`

**Problema:** La figura no representa la función $n = 1/\cos\phi$ y contradice directamente al texto que la cita:
- La línea discontinua horizontal en `2` corta la curva roja y baja al eje horizontal en **`~54°`**, no en `60°`.
- En **`60°`**, la curva marca **`~2,5 g`** (valor real: $2{,}00\text{ g}$).
- En **`70°`**, la curva marca **`~4,0 g`** (valor real: $1/\cos 70^\circ = 2{,}92\text{ g}$).
- En **`80°`**, la curva marca **`~7,1 g`** (valor real: $1/\cos 80^\circ = 5{,}76\text{ g}$).
- Entre `0°` y `30°` la curva permanece prácticamente plana en `1,0 g` (valor real en `30°`: $1{,}155\text{ g}$).
- El eje de abscisas llega hasta **`100°`** (con `90°` y `100°` apiñados al borde derecho), pese a que $1/\cos\phi$ tiene una asíntota vertical en `90°`.

Además, el texto de `cap02:62` (y `cap05:52`) omite enunciar la fórmula $n = 1/\cos\phi$ y su condición de validez imprescindible: **viraje coordinado y nivelado (o a tasa de descenso constante)**. Un alabeo de 60° sin tirar de palanca no produce necesariamente `2 g`, mientras un tirón brusco con menos alabeo puede superarlos.

**Impacto:** El alumno lee una gráfica falsa que contradice el dato examinable más básico de mecánica de vuelo (`60° → 2 g`) y aprende $n(\phi)$ sin su condición de vuelo nivelado/estabilizado.

**Evidencia:** Cálculo reproducible de $n = 1/\cos\phi$ (ver tabla de *Comprobaciones cuantitativas*); coherente con FAA *Glider Flying Handbook* (`FAA-H-8083-13B`, 2024, cap. 3) y con la tabla correcta del propio Libro 8 (`08-aeronave-sistemas/cap02-diseno-de-sistemas-cargas-y-tensiones.qmd:23-25`: `0°→1g, 30°→1,15g, 45°→1,41g, 60°→2g`).

**Propuesta:** Sustituir `05-cap02-factor-de-carga-alabeo.png` por una gráfica generada programáticamente (p. ej. con `matplotlib`) de $n = 1/\cos\phi$ en el rango `0°–85°` (con asíntota marcada en `90°`), señalando explícitamente `(30°, 1,15 g)`, `(45°, 1,41 g)`, `(60°, 2,00 g)` y `(75°, 3,86 g)` y el aumento porcentual de $V_S$ ($\sqrt{n}$). En `cap02:62`, añadir la condición *«en un viraje coordinado manteniendo la trayectoria (sin dejar caer el morro)»* y la fórmula $n = 1/\cos\phi$.

**Derivados afectados:** figura (`05-principios-vuelo/imagenes/05-cap02-factor-de-carga-alabeo.png`), `cap05:52` (condición de viraje coordinado nivelado), edición inglesa (`en/05-principles-of-flight/imagenes/05-cap02-factor-de-carga-alabeo.png` y `cap02-flight-mechanics.qmd`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-05.md`.

---

#### [TEC-03] Figura del efecto veleta (`05-cap03-efecto-veleta.png`) muestra un despegue con viento cruzado cuyo panel 3 contradice su propio texto

**Categoría:** técnica  
**Dimensiones afectadas:** técnica, pedagogía, coherencia  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `05-principios-vuelo/cap03-estabilidad.qmd:67-69` y `05-principios-vuelo/imagenes/05-cap03-efecto-veleta.png`

> `cap03:67`: La deriva actúa exactamente como una veleta. Al estar situada a gran distancia por detrás del Centro de Gravedad, cualquier guiñada no deseada expone la superficie lateral de la cola al viento relativo. La presión del aire sobre la aleta genera una fuerza que empuja la cola de vuelta, alineando automáticamente el morro del planeador con la dirección del avance (@fig-05-cap03-efecto-veleta).  
> `cap03:69`: `![Efecto veleta: la deriva alinea el morro con el viento relativo](imagenes/05-cap03-efecto-veleta.png){#fig-05-cap03-efecto-veleta}`

**Problema:** Dos defectos sustantivos en la figura:
1. **Error técnico interno en el panel 3:** los tres paneles describen viento de la derecha (confirmado por la manga de viento en los tres recuadros, con la boca abierta a la derecha y la punta hacia la izquierda). En el panel 3, el pie interior dice: *«Despegamos; en el aire, el velero se desplaza a la **izquierda** por efecto del viento...»*. Sin embargo, el dibujo sitúa al velero **a la derecha del eje discontinuo de pista** (con el cable de remolque tirando desde el remolcador hacia abajo-derecha), exactamente al revés de lo que dice el texto y de la física de la deriva del viento.
2. **Desajuste conceptual con el capítulo:** el capítulo explica la **estabilidad direccional en vuelo libre** (guiñada respecto al viento relativo pivoteando alrededor del CG), mientras la figura muestra el **procedimiento de despegue en remolque aéreo con viento cruzado** (efecto veleta en tierra pivoteando sobre la rueda principal, materia del Libro 6 `cap02`). Además presenta abreviaturas informales (`der.`, `izq.`), doble espacio (`efecto  del viento...`) y puntos suspensivos cortados.

**Impacto:** El alumno no visualiza cómo la deriva corrige una guiñada en vuelo libre (fuerza aerodinámica sobre la cola y brazo de palanca respecto al CG) y recibe un diagrama de deriva por viento cruzado invertido espacialmente.

**Evidencia:** Inspección visual directa de `05-principios-vuelo/imagenes/05-cap03-efecto-veleta.png` contrastada con `cap03:65-69` y FAA *Glider Flying Handbook* (`FAA-H-8083-13B`, 2024, cap. 3, *Directional Stability*, y cap. 7, *Crosswind Aerotow*).

**Propuesta:** Sustituir la figura de `cap03:69` por un diagrama en planta de un planeador en vuelo libre con guiñada inicial, viento relativo oblicuo, centro de gravedad (CG), fuerza lateral sobre la deriva y momento restaurador que alinea el morro con el viento relativo.

**Derivados afectados:** figura (`05-principios-vuelo/imagenes/05-cap03-efecto-veleta.png`), edición inglesa (`en/05-principles-of-flight/imagenes/05-cap03-efecto-veleta.png`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-05.md`.

---

#### [TEC-04] Contradicción técnica en la guiñada adversa: confunde resbale (*slip*) con derrape (*skid*)

**Categoría:** técnica  
**Dimensiones afectadas:** técnica, pedagogía, coherencia  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `05-principios-vuelo/cap04-control.qmd:18` (y derivados en `tools/anki/mazos/05-principios-vuelo/cap04.yml:29` y `en/05-principles-of-flight/cap04-control.qmd:23`)

> `cap04:18`: La solución a la guiñada adversa es la **Coordinación Pie-Mano**. Se debe aplicar palanca y pedal hacia el mismo lado y al mismo tiempo. El timón de dirección contrarresta el freno abrupto del ala exterior, forzando al morro a seguir la curva suavemente **sin derrapar**.

**Problema:** Cuando se alabea con los alerones sin aplicar suficiente pedal hacia el interior del viraje, la guiñada adversa desvía el morro hacia el **exterior** de la curva: el planeador cae lateralmente hacia el interior y el viento relativo incide desde el lado interior (hilo de lana desviado hacia el exterior). Eso es un **resbale (*slip*)**, **no un derrape (*skid*)** (que se produce por el error contrario: *exceso* de pedal interior). La frase de `cap04:18` contradice frontalmente al propio capítulo trece líneas más abajo (`cap04:31`: *«Hilo caído hacia el interior del giro: derrape (skid), llevas demasiado pedal interior. Hilo hacia el exterior: resbale (slip), te falta pedal»*).

**Impacto:** Un recuadro «Regla de oro» y su tarjeta Anki fijan en la memoria del alumno el término contrario al correcto justo antes de explicar por qué el derrape —y no el resbale— desencadena la pérdida asimétrica en viraje.

**Evidencia:** FAA, *Glider Flying Handbook* (`FAA-H-8083-13B`, 2024, `recursos/fuentes/faa/faa-h-8083-13b-glider-flying-handbook-2024.pdf`, cap. 3 p. 3-13, cap. 4 p. 4-18 y cap. 7 p. 7-13): *«During a slipping turn, the tail (unattached end) of the yaw string offsets toward the outside of the turn. During a skidding turn, the tail of the yaw string offsets toward the inside of the turn.»* La falta de pedal interior para vencer la guiñada adversa produce un *slip* (resbale), no un *skid* (derrape).

**Propuesta:** Sustituir en `cap04:18` *«sin derrapar»* por **«sin resbalar (vuelo coordinado)»** (o *«sin deslizamiento lateral»*). Actualizar igual `tools/anki/mazos/05-principios-vuelo/cap04.yml:29` y `en/05-principles-of-flight/cap04-control.qmd:23` (*«without slipping»* / *«in coordinated flight»*).

**Derivados afectados:** Anki (`tools/anki/mazos/05-principios-vuelo/cap04.yml:29`), edición inglesa (`en/05-principles-of-flight/cap04-control.qmd:23` y su mazo Anki).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-05.md`.

---

#### [NOR-01] Cita de un apartado inexistente de CS-22 (`CS 22.1585(o)(2)`) y calificación de mero «Airmanship» para la limitación de 1/3 de mando a `V_NE`

**Categoría:** normativa  
**Dimensiones afectadas:** normativa, técnica, coherencia  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `05-principios-vuelo/glosario.qmd:117` y `05-principios-vuelo/cap05-limitaciones-factor-de-carga-y-maniobras.qmd:46-48`

> `glosario.qmd:117`: Cerca de la V~NE~, las deflexiones de mando deben limitarse a un tercio de su recorrido total. La velocidad la regula CS 22.1505 y su línea roja, CS 22.1545(a); el límite de un tercio del recorrido es una advertencia que **CS 22.1585(o)(2)** obliga a incluir en el Manual de Vuelo.  
> `cap05:46-48`: `::: {.callout-note title="Airmanship"}` Cerca de la V~NE~, mantén las deflexiones de mando limitadas a aproximadamente **un tercio** de su recorrido total.

**Problema:**
1. **Apartado normativo inexistente:** en EASA CS-22 (hasta Amendment 3 vigente), `CS 22.1585` (*Operating data and procedures*) sólo comprende los apartados `(a)` a `(n)` (siendo `(n)` *Information on the use of water ballast*). **No existe `CS 22.1585(o)(2)`.**
2. **Ubicación real en CS-22:** el límite de **un tercio del recorrido** a alta velocidad responde a dos bases de certificación reales:
   - **Cargas de diseño estructural a $V_D$:** `AMC 22.423(c)–(d)` (timón de profundidad), `CS 22.441(b)` (timón de dirección) y `CS 22.455(b)` (alerones) exigen diseñar las superficies de mando para **un tercio de la deflexión máxima a $V_D$** (frente a deflexión completa a $V_A$).
   - **Manual de Vuelo (Sección 2 — Limitaciones aprobadas):** `CS 22.1583(a)(1)` exige explicar el significado de los límites de velocidad en el AFM, y el modelo oficial de **`AMC 22.1581`** (Sección 2.2 *Airspeed*, p. 283) incluye textualmente en la fila de $V_{NE}$: *«Do not exceed this speed in any operation and do not use more than 1/3 of control deflection»*.
3. **Fuerza operacional mal encuadrada:** al colocar la regla en `cap05:46-48` dentro de un recuadro `Airmanship` (definido en `introduccion.qmd:39` como *«el juicio que no está escrito en ninguna norma»*) y decir «aproximadamente un tercio», se diluye una **limitación operativa aprobada del AFM** cuyo respeto es obligatorio por `SAO.GEN.130(d)(6)`.

**Impacto:** El alumno memoriza una cita normativa falsa (ya propagada al glosario inglés y al banco de examen local) y puede interpretar la limitación de 1/3 de deflexión cerca de $V_{NE}$ como un simple consejo de pericia en lugar de un límite estructural y del AFM.

**Evidencia:**
- EASA, *Easy Access Rules for Sailplanes* (`recursos/fuentes/easa/easa-easy-access-rules-sailplanes-2022-11.pdf`, Cap. 3 CS-22, Nov. 2022, consultado 2026-12-11):
  - `AMC 22.423(c)–(d)` (p. 199): *«speed VD, one-third maximum upward/downward deflection»*;
  - `CS 22.441(b)` (p. 204): *«At speed VD, one-third of full deflection of the rudder»*;
  - `CS 22.455(b)` (p. 207): *«at speed VD, one-third of the full deflection of the aileron»*;
  - `AMC 22.1581`, Specimen Flight Manual, Section 2.2 *Airspeed* (p. 283): *«VNE | Never exceed speed | Do not exceed this speed in any operation and do not use more than 1/3 of control deflection»*;
  - `CS 22.1585` (p. 304): párrafos `(a)` a `(n)` únicamente.
- Reglamento de Ejecución (UE) 2018/1976 (`recursos/fuentes/ue/reg-2018-1976-part-sao-sfcl-consol-2021-11-15.pdf`, p. 11), `SAO.GEN.130(d)(6)`.

**Propuesta:** Corregir `glosario.qmd:117` sustituyendo la mención a `CS 22.1585(o)(2)` por las referencias reales (**`AMC 22.423` / `CS 22.441(b)` / `CS 22.455(b)`** en el diseño estructural a $V_D$, y **`CS 22.1583(a)(1)` / `AMC 22.1581` §2.2** en la sección de Limitaciones del AFM). En `cap05:46-48`, convertir el recuadro a `Seguridad` o `Normativa` eliminando «aproximadamente» e indicando que es una limitación aprobada del AFM derivada del diseño a $V_D$.

**Derivados afectados:** glosario (`glosario.qmd:117`), Anki (`tools/anki/mazos/05-principios-vuelo/cap05.yml:90-99`, cambiar etiqueta `[Airmanship]` y «aproximadamente»), edición inglesa (`en/05-principles-of-flight/glossary.qmd:116`, `cap05`), banco de examen local (`examenes/oficial/05-principios-examen-50.md:1212`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-05.md`.

---

#### [NOR-02] Omisiones y confusiones normativas sobre la envolvente CS-22 en `cap05`: límites mínimos vs. fijos, reducción a `+3,5 g` con aerofrenos (`CS 22.345`), dependencia de `V_A` con el peso y mezcla de `V_A` con `V_RA` en turbulencia

**Categoría:** normativa  
**Dimensiones afectadas:** normativa, técnica, pedagogía  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `05-principios-vuelo/cap05-limitaciones-factor-de-carga-y-maniobras.qmd:13-30,61-63` (y `glosario.qmd:42,105`; `tools/anki/mazos/05-principios-vuelo/cap05.yml:20-27,101-106`)

> `cap05:15`: Bajo la normativa CS-22, los planeadores de categoría Utility (U) están diseñados para soportar de +5,3g a −2,65g a la velocidad de maniobra (V~A~); ambos límites se estrechan a medida que aumenta la velocidad, hasta +4,0g y −1,5g a la velocidad de picado (V~D~). Los de categoría Acrobática (A) soportan de +7,0g a −5,0g.  
> `cap05:29`: En turbulencia fuerte, reduce enseguida la velocidad por debajo de la V~A~ para proteger la estructura. Tu referencia visual está en el anemómetro: quédate en el arco verde, que termina en la V~RA~ (velocidad máxima en aire turbulento).  
> `cap05:62`: * **Velocidad de maniobra (V~A~)**: la velocidad «segura» para turbulencia o mandazos individuales.

**Problema:** El desarrollo normativo de `cap05` acumula cuatro lagunas o imprecisiones críticas respecto a CS-22:
1. **Límites mínimos de certificación, no cifras únicas:** `CS 22.337` exige que los factores de carga límite de maniobra tengan **«al menos»** (*must have at least*) `+5,3 / −2,65` (y `+4,0 / −1,5` en $V_D$) en categoría U, y `+7,0 / −5,0` en categoría A, y son válidos con **aerofrenos cerrados y flaps en crucero** (`CS 22.333(b)`). Los límites reales dependen de cada AFM (p. ej. ASK 21 está certificado a `+6,5 / −4,0 g` en $V_A$).
2. **Omisión crítica de seguridad — aerofrenos y flaps (`CS 22.345`):** con **aerofrenos extendidos**, el factor de carga límite positivo mínimo de certificación desciende a **`+3,5 g`** (y `−1,5 g`) hasta $V_D$ (`CS 22.345(a)(1)`), y con flaps positivos extendidos a **`+4,0 g`** (y `0 g` o `−1,0 g`, `CS 22.345(b)`). No mencionarlo deja sin base estructural la advertencia de aerofrenos en `cap07:42` y el aterrizaje en turbulencia.
3. **Mezcla de $V_A$ con $V_{RA}$ y omisión de la masa en $V_A$:** aunque `cap05:26` diferencia con acierto $V_A$ (deflexión completa de un mando) de $V_{RA}$ (ráfagas), `cap05:29` y el post-it `cap05:62` (y Anki `cap05.yml:105`) vuelven a presentar $V_A$ como *«la velocidad "segura" para turbulencia»* y equiparan bajar de $V_A$ con mantenerse en el arco verde (`≤ V_RA`). En CS-22, $V_B \ge V_A$ (`CS 22.335(c)`) y $V_{RA} \le V_B$ (`CS 22.1517`), por lo que el arco verde puede terminar por encima de $V_A$; y además, según `CS 22.335(a)` ($V_A = V_{S1}\sqrt{n_1}$), **$V_A$ se calcula a masa máxima y disminuye cuando el planeador vuela ligero** (vuelo en solo o sin lastre de agua): volar a la $V_A$ publicada con poca carga alar no garantiza entrar en pérdida antes de alcanzar el límite de `g` (si bien las cargas de momento flector en la raíz alar se escalan con el peso, la carga en los empenajes y el factor de carga `n` sí superan el límite).
4. **Carga límite vs. carga última (`1,5`) y envolvente de ráfagas:** `cap05:13` mezcla «deformaciones permanentes o rotura estructural» sin explicar la diferencia entre **carga límite** (sin deformación permanente, `CS 22.305`) y **carga última** (factor de seguridad `1,5`, `CS 22.303`, que sí aparece en Libro 8 `cap02` sin remisión desde aquí), ni menciona la **envolvente de ráfagas** (`±15 m/s` en $V_B$ y `±7,5 m/s` en $V_D$, `CS 22.333(c)`).

**Impacto:** El alumno desconoce que sacar aerofrenos recorta el límite positivo hasta `+3,5 g`, que $V_A$ baja con el peso ligero y que $V_{RA}$ (y no $V_A$) es el límite certificado frente a aire turbulento.

**Evidencia:** EASA, *Easy Access Rules for Sailplanes* (`recursos/fuentes/easa/easa-easy-access-rules-sailplanes-2022-11.pdf`, Cap. 3 CS-22, Nov. 2022, consultado 2026-12-11): `CS 22.303` (p. 189, factor `1.5`), `CS 22.305` (p. 189), `CS 22.333(b)–(c)` (pp. 190–191, ráfagas `15 m/s` en `VB` y `7.5 m/s` en `VD`), `CS 22.335(a),(c)` (pp. 192–193, $V_A = V_{S1}\sqrt{n_1}$ y $V_B \ge V_A$), `CS 22.337` (pp. 193–194, *«must have at least»*), `CS 22.345(a)` (p. 194, aerofrenos extendidos: `−1.5` a `+3.5` hasta `VD`) y `CS 22.1517` (p. 262).

**Propuesta:**
- En `cap05:15`: precisar que los valores de `CS 22.337` son **mínimos de certificación en configuración limpia** (remitiendo al AFM de cada modelo), añadir el límite con **aerofrenos extendidos (`+3,5 g / −1,5 g`, `CS 22.345(a)`)**, la envolvente de ráfagas (`±15 m/s` en $V_B$ y `±7,5 m/s` en $V_D$) y una mención breve (con remisión al Libro 8 `cap02`) a carga límite frente a carga última (`1,5`).
- En `cap05:26-30,62`: dejar claro que en turbulencia fuerte el límite es **`V_RA`** (arco verde) —reduciendo además por debajo de `V_A` si es menor— y añadir una frase explicando que **`V_A` disminuye al volar ligero** ($V_A = V_{S1}\sqrt{n_1}$).

**Derivados afectados:** resumen (`cap05:61-62`), glosario (`glosario.qmd:42,105`), Anki (`tools/anki/mazos/05-principios-vuelo/cap05.yml:20-27,101-106`), edición inglesa (`en/05-principles-of-flight/cap05`, `glossary`), banco de examen local (`examenes/lecciones/05-principios-leccion-05.md:71`, donde además se afirma erróneamente que la categoría A también estrecha sus límites hacia $V_D$).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-05.md`.

---

#### [TEC-05] Figura del diagrama V-n (`05-cap05-diagrama-vn.png`) en inglés/imperial, incompatible con la envolvente CS-22 del texto y con errores gráficos internos

**Categoría:** técnica  
**Dimensiones afectadas:** técnica, pedagogía, editorial, coherencia  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `05-principios-vuelo/cap05-limitaciones-factor-de-carga-y-maniobras.qmd:15-17` y `05-principios-vuelo/imagenes/05-cap05-diagrama-vn.png`

> `cap05:17`: `![El diagrama V-n o envolvente de vuelo: límites estructurales del planeador. Las líneas curvas amarillas representan la sustentación máxima que el planeador puede generar a diferentes velocidades del aire en Gs. (Fuente: FAA Glider Flying Handbook)](imagenes/05-cap05-diagrama-vn.png){#fig-05-cap05-diagrama-vn}`

**Problema:** La figura insertada (Fig. 5-17 del FAA GFH, Schweizer SGS 1-35) presenta cuatro defectos técnicos y didácticos acumulados:
1. **Incompatible con CS-22 y con el idioma/unidades del manual:** está íntegramente en inglés y en unidades imperiales (`mph`, `FPS`), no muestra el estrechamiento de CS-22 categoría U de `+5,3 / −2,65` en $V_A$ a `+4,0 / −1,5` en $V_D$ que acaba de explicar `cap05:15`, y **no identifica ninguna de las velocidades del capítulo** ($V_A$, $V_{RA}$, $V_{NE}$, $V_D$, $V_{S1}$).
2. **Erratas gráficas heredadas del original FAA:** el punto `3` está situado por encima de **`+5,5 g`** en el eje vertical pero su rótulo dice `Cond 3 Pos. Gust L.F. = 3.55`; el punto `4` omite el signo negativo (`Cond 4 Neg. Gust L.F. = 3.55` sobre `−3,55`); y la línea vertical derecha está etiquetada **`V_G = 154 MPH`** pero dibujada sobre **`~167 mph`** en el eje horizontal.
3. **Colisión de siglas con el glosario:** la figura usa `V_G` como velocidad límite/de ráfaga en `mph`, mientras `05-principios-vuelo/glosario.qmd:107` define **`V~G~`** como *«Velocidad de mejor planeo»*.
4. **Pie impreciso:** dice *«Las líneas curvas amarillas representan la sustentación máxima»*, cuando en el gráfico hay seis líneas amarillas y sólo las dos parábolas izquierdas representan la pérdida positiva/negativa (las rectas diagonales son las líneas de ráfaga de ±24 fps y las horizontales/vertical el límite estructural).

**Impacto:** El alumno no puede leer en la figura ninguno de los conceptos que explica `cap05` (límites CS-22 en $V_A$ y $V_D$, $V_{NE}$, $V_{RA}$), lee cifras contradictorias con los propios ejes del gráfico y se topa con una contradicción directa en la sigla `V_G`.

**Evidencia:** Inspección visual directa de `05-principios-vuelo/imagenes/05-cap05-diagrama-vn.png`, comparada con EASA `CS 22.333(b)` Figura 1 (*Manoeuvring Envelope*, `recursos/fuentes/easa/easa-easy-access-rules-sailplanes-2022-11.pdf`, p. 191) y `FAA-H-8083-13B` Fig. 5-17 (p. 5-13).

**Propuesta:** Sustituir `05-cap05-diagrama-vn.png` por un diagrama V-n limpio, en español y en `km/h`, fiel a la envolvente **CS-22 Categoría U** (`CS 22.333(b)` + `CS 22.337`): parábolas de pérdida positiva y negativa, `V_S1`, `V_A` (`+5,3 g / −2,65 g`), líneas inclinadas hacia `V_D` (`+4,0 g / −1,5 g`), marcas de `V_RA` y `V_NE`, y líneas de ráfaga (`±15 m/s` en `V_B` y `±7,5 m/s` en `V_D`) en trazo discontinuo.

**Derivados afectados:** figura (`05-principios-vuelo/imagenes/05-cap05-diagrama-vn.png`), pie (`cap05:17`), edición inglesa (`en/05-principles-of-flight/imagenes/05-cap05-diagrama-vn.png`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-05.md`.

---

#### [TEC-06] Figura de recuperación de barrena (`05-cap06-recuperacion-barrena.png`) omite pasos críticos de seguridad (palanca adelante y neutralizar pedal), muestra recoger del picado con ~45° de alabeo y no está citada en el texto

**Categoría:** técnica  
**Dimensiones afectadas:** técnica, pedagogía, coherencia, editorial  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `05-principios-vuelo/cap06-perdida-de-sustentacion-y-autorrotacion.qmd:57-61` y `05-principios-vuelo/imagenes/05-cap06-recuperacion-barrena.png`

> `cap06:57-61`:  
> 1. **Pedal contrario a fondo:** […]  
> 2. **Palanca al centro y adelante:** centra los alerones (neutro lateral) y empuja la palanca hacia adelante para reducir el ángulo de ataque y romper la pérdida profunda en ambas alas por igual.  
> 3. **Recuperación del picado:** en cuanto cese la rotación, **neutraliza el pedal** antes de tirar de la palanca. […]  
> `![Método estándar de recuperación de una barrena (método universal, pero ¡Consulta el manual de TU planeador!)](imagenes/05-cap06-recuperacion-barrena.png){#fig-05-cap06-recuperacion-barrena}`

**Problema:** La inspección visual de `05-cap06-recuperacion-barrena.png` detecta tres deficiencias críticas de seguridad y dos defectos editoriales:
1. **Omite empujar la palanca hacia adelante:** la viñeta 5 reza *«Aplicamos pedal izq. a fondo, **centramos la palanca**, cesa el giro»*. No indica empujar la palanca hacia adelante para romper la pérdida, contradiciendo tanto `cap06:58` como el paso (3) de `AMC 22.221(c),(d),(e) and (f)` (*«Ease the control column forward until rotation ceases»*).
2. **Omite neutralizar el pedal antes de recuperar del picado:** entre la viñeta 5 y la 6 nunca se indica neutralizar los pedales al parar la rotación, contradiciendo el aviso de seguridad de `cap06:59` y el paso (4) de `AMC 22.221(c),(d),(e) and (f)` (*«Centralise rudder and ease out of the ensuing dive»*).
3. **Recogida con alabeo pronunciado:** la viñeta 6 ordena *«Recuperamos la posición de vuelo tirando suavemente de la palanca»*, pero el horizonte visible por el parabrisas muestra todavía un **alabeo de ~45° a la derecha** —enseñando visualmente justo lo que `cap07:27` prohíbe (*«Nunca tires de la palanca […] si las alas del planeador se encuentran inclinadas»*).
4. **Incoherencia numérica y tipográfica:** la viñeta 7 escribe `Pérdida de 60 a 100 m. de altura.` (punto incorrecto tras el símbolo SI `m`, y rango `60–100 m` frente a `50 y 100 metros` en `cap06:51,69`).
5. **Figura huérfana:** `@fig-05-cap06-recuperacion-barrena` es la única figura de todo el libro que **no se cita nunca desde el texto**.

**Impacto:** Una secuencia visual memorable —precisamente la que el alumno fija como esquema mental de emergencia— omite dos acciones indispensables de la salida de barrena y dibuja una recogida alabeada peligrosa.

**Evidencia:** EASA, *Easy Access Rules for Sailplanes* (`recursos/fuentes/easa/easa-easy-access-rules-sailplanes-2022-11.pdf`, Cap. 3 CS-22, p. 186), **`AMC 22.221(c),(d),(e) and (f) Spinning`**: *«The standard procedure to recover from a spin is as follows: Where applicable, close throttle. Sequentially: (1) Check ailerons neutral. (2) Apply rudder opposite to the direction of the spin. (3) Ease the control column forward until rotation ceases. (4) Centralise rudder and ease out of the ensuing dive.»* Confirmado asimismo con FAA *Glider Flying Handbook* (`FAA-H-8083-13B`, 2024, cap. 8, p. 8-12).

**Propuesta:** Retirar provisionalmente o rehacer `05-cap06-recuperacion-barrena.png` para que muestre explícitamente: alerones al centro → pedal contrario a fondo → palanca adelante hasta cesar el giro → neutralizar pedales y nivelar alas → recoger suavemente del picado con alas niveladas (`50–100 m` sin punto tras `m`), y citar `@fig-05-cap06-recuperacion-barrena` en `cap06:55`.

**Derivados afectados:** figura (`05-principios-vuelo/imagenes/05-cap06-recuperacion-barrena.png`), edición inglesa (`en/05-principles-of-flight/imagenes/05-cap06-recuperacion-barrena.png` y `cap06-stalling-and-spinning.qmd`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-05.md`.

---

#### [TEC-07] Figura de `cap07` (`05-cap07-espiral-vs-barrena.png`) no compara espiral y barrena y su pie atribuye el diagnóstico al «altímetro» en lugar del «anemómetro»

**Categoría:** técnica  
**Dimensiones afectadas:** técnica, pedagogía, coherencia  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `05-principios-vuelo/cap07-picado-en-espiral.qmd:13-18` y `05-principios-vuelo/imagenes/05-cap07-espiral-vs-barrena.png`

> `cap07:13`: La herramienta de diagnóstico más rápida y fiable es el **anemómetro** (@fig-05-cap07-espiral-vs-barrena):  
> `cap07:18`: `![Espiral descendente vs. barrena: diagnóstico por actitud, altímetro y trayectoria.](imagenes/05-cap07-espiral-vs-barrena.png){#fig-05-cap07-espiral-vs-barrena}`

**Problema:** Doble fallo grave de exactitud técnica y correspondencia texto–imagen:
1. **Error técnico en el pie de figura:** atribuye el diagnóstico diferencial al **«altímetro»** (`cap07:18`), contradiciendo al propio `cap07:13-16`. El **altímetro** desciende rápidamente tanto en la barrena como en el picado en espiral y **no permite distinguirlos**; el instrumento discriminante es el **anemómetro** (velocidad baja y estable en barrena vs. velocidad alta y creciente en espiral).
2. **Imagen ajena a lo que promete el pie y el texto:** `05-cap07-espiral-vs-barrena.png` no contiene ninguna comparación entre espiral y barrena ni ningún instrumento de cabina. Es una secuencia de 9 viñetas exclusivamente sobre el agravamiento de un picado en espiral al tirar de la palanca sin nivelar (con el agravante visual de que el planeador cambia de alabeo izquierdo a derecho entre las viñetas 1, 2, 6 y 8, y el panel 9 usa el americanismo «falla estructural» en lugar de *fallo estructural*).

**Impacto:** El alumno busca la comparación clave entre barrena y espiral —cuya confusión el propio capítulo califica de letal— y se encuentra con un pie erróneo («altímetro») y una figura que ni siquiera muestra una barrena.

**Evidencia:** FAA, *Glider Flying Handbook* (`FAA-H-8083-13B`, 2024, cap. 8, p. 8-12): *«A high or increasing airspeed indicates a spiral dive. In a spin, the airspeed reads at or below stalling speed.»* Inspección visual directa de `05-principios-vuelo/imagenes/05-cap07-espiral-vs-barrena.png`.

**Propuesta:** Corregir de inmediato el pie de `cap07:18` cambiando «altímetro» por **«anemómetro»** (o reubicar la secuencia de la espiral al epígrafe `El peligro mortal del instinto` una vez corregida su coherencia de alabeo y «fallo estructural»), y crear una figura comparativa real en dos columnas (**Barrena** vs. **Picado en espiral**) que contraste estado del ala (en pérdida asimétrica vs. volando), **anemómetro** (bajo y constante vs. alto y creciente), factor de carga (~1 g/bajo vs. alto y creciente), trayectoria (vertical cerrada vs. helicoidal amplia) y secuencia de salida.

**Derivados afectados:** pie (`cap07:18`), figura (`05-principios-vuelo/imagenes/05-cap07-espiral-vs-barrena.png`), edición inglesa (`en/05-principles-of-flight/cap07-spiral-dive.qmd:23`, que traduce textualmente *«altimeter»*, y su imagen).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-05.md`.

---

#### [PED-01] Ausencia de definiciones aerodinámicas fundacionales en `cap01` y de ejes y mandos primarios en `cap04`

**Categoría:** pedagógica  
**Dimensiones afectadas:** pedagogía, syllabus  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** no aplicable  
**Ubicación:** `05-principios-vuelo/cap01-aerodinamica-flujo-de-aire.qmd:5-39` y `05-principios-vuelo/cap04-control.qmd:1-65`

> `cap01:22`: El punto de la **cuerda** donde el flujo laminar pasa a ser turbulento se llama **punto de transición** […] Si el **ángulo de ataque** aumenta en exceso, el flujo entra en fase de **separación** […]  
> `cap04:9-13`: `## Guiñada adversa: el precio del alabeo` En los planeadores, la guiñada adversa es un efecto secundario aerodinámico muy pronunciado al intentar virar usando los alerones […]

**Problema:** El manual da por sabidos conceptos básicos que nunca ha definido previamente en el desarrollo del libro:
1. **En `cap01`:** se razona con **cuerda** (`:22,28,54`), **ángulo de ataque** (`:22,32,50`) y más adelante **viento relativo** (`cap03:65` —ni siquiera aparece en `cap01` ni `cap02`) sin presentar antes la anatomía del perfil alar (borde de ataque, borde de salida, cuerda, curvatura, extradós, intradós, viento relativo y ángulo de ataque $\alpha$, diferenciándolo de la actitud del morro). En `Principio de Bernoulli y sustentación` (`cap01:5-13`) ni siquiera se menciona el papel del ángulo de ataque ni la **ecuación de sustentación** ($L = \frac{1}{2}\rho V^2 S C_L$), pese a que `glosario.qmd:96` enumera sus cuatro factores (`densidad`, `velocidad al cuadrado`, `superficie alar` y `coeficiente de sustentación`) como si ya se hubieran enseñado.
2. **En `cap04` (*Control*, epígrafe `5.4`):** el capítulo arranca directamente con la guiñada adversa sin haber presentado nunca en el libro los **tres ejes de giro** (longitudinal, transversal y vertical, que pasan por el CG —ninguno de los tres términos aparece en `cap01`–`cap07`), el funcionamiento aerodinámico de los **tres mandos primarios** (profundidad, alerones y timón de dirección; el timón de profundidad ni siquiera tiene apartado) ni el **efecto secundario del timón de dirección** (guiñar induce alabeo secundario hacia el mismo lado por diferencia de velocidad entre alas y efecto diedro). Aunque el Libro 8 `cap05` describe el accionamiento mecánico (varillas/cables) y enumera brevemente los tres ejes, la aerodinámica del control y de los ejes pertenece al Libro 5 (`5.3` y `5.4`).

**Impacto:** El alumno que estudia el manual desde cero en orden sufre prerrequisitos ocultos desde el capítulo 1, tiene dificultades para distinguir actitud de ángulo de ataque o para comprender de dónde sale la relación $V^2$ de la velocidad de pérdida, y llega a `cap04` sin un esquema organizado de ejes, mandos y efectos primarios/secundarios.

**Propuesta:**
- En `cap01`: añadir al inicio un apartado breve (10–15 líneas + esquema limpio de perfil) definiendo cuerda, curvatura, viento relativo, ángulo de ataque ($\alpha$) y la fórmula cualitativa/cuantitativa de la sustentación ($L = \frac{1}{2}\rho V^2 S C_L$), mostrando de paso que también un perfil simétrico genera sustentación con $\alpha > 0$.
- En `cap04`: añadir una sección inicial concisa con los **tres ejes de giro** (pasando por el CG), la acción aerodinámica de los **tres mandos primarios** (remitiendo al Libro 8 `cap05` para varillas, cables y colores de cabina) y una tabla compacta de **efectos primarios y secundarios** (alerones → alabeo + guiñada adversa; dirección → guiñada + alabeo secundario).

**Derivados afectados:** opcionalmente tarjetas nuevas en `cap01.yml` y `cap04.yml`; edición inglesa (`en/05-principles-of-flight/cap01`, `cap04`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-05.md`.

---

### Media

#### [COH-01] Contradicciones técnicas entre capítulos y glosario: amortiguamiento del modo fugoide y naturaleza de Bernoulli/Newton

**Categoría:** coherencia  
**Dimensiones afectadas:** técnica, coherencia, pedagogía  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `05-principios-vuelo/cap03-estabilidad.qmd:33` vs. `05-principios-vuelo/glosario.qmd:72`; `05-principios-vuelo/cap01-aerodinamica-flujo-de-aire.qmd:12` vs. `05-principios-vuelo/glosario.qmd:18,96`

> `cap03:33`: **Modo fugoide:** […] Su amortiguamiento es **débil**, pero el ciclo es tan lento que lo corriges sin darte cuenta […]  
> `glosario.qmd:72`: **Fugoide (modo fugoide):** […] Generalmente **bien amortiguado** y apenas perceptible si el piloto mantiene los mandos sujetos.  
> `cap01:12`: La sustentación admite dos descripciones del **mismo** fenómeno, **no dos fuerzas que se sumen**: la diferencia de presión (Bernoulli) y la deflexión del aire hacia abajo en el borde de salida (acción-reacción, tercera ley de Newton).  
> `glosario.qmd:18`: En aerodinámica explica **parte** de la sustentación […] **Se complementa** con el efecto acción-reacción de Newton […]  
> `glosario.qmd:96`: Se genera por la diferencia de presión […] **combinada con** la deflexión del flujo hacia abajo […]

**Problema:** Dos contradicciones directas entre el cuerpo corregido y el glosario:
1. En dinámica de vuelo, el amortiguamiento del modo fugoide sigue aproximadamente $\zeta \approx \frac{1}{\sqrt{2}\,(L/D)}$: cuanto mayor es la fineza $L/D$ de un planeador, **menor** es su amortiguamiento (para un ASK 21 de $L/D = 34$, $\zeta \approx 0{,}021$; para un velero de competición de $L/D = 50$, $\zeta \approx 0{,}014$). Por eso `cap03:33` acierta al decir *«amortiguamiento débil»* (y por eso `CS 22.181` sólo exige fuerte amortiguamiento a las oscilaciones de **corto periodo**). La entrada `glosario.qmd:72` (*«Generalmente bien amortiguado»*, propagada a `en/05-principles-of-flight/glossary.qmd:83`) es físicamente errónea y contradice a `cap03:33`.
2. Las entradas `Bernoulli` (`glosario:18`) y `Sustentación` (`glosario:96`) siguen expresando el enfoque aditivo («explica parte», «se complementa», «combinada con») que el propio `cap01:12` se esfuerza en desmontar.

**Impacto:** El alumno que consulta el glosario recibe exactamente la idea contraria a la enseñada en `cap01` y `cap03`.

**Evidencia:** Dinámica del vuelo estándar (aproximación de Lanchester: $T \approx \frac{\sqrt{2}\pi V}{g}$, $\zeta \approx \frac{1}{\sqrt{2}(L/D)}$); EASA `CS 22.181` (*Dynamic stability*, `recursos/fuentes/easa/easa-easy-access-rules-sailplanes-2022-11.pdf`, p. 180): *«Any short period oscillations occurring between the stalling speed and VDF must be heavily damped»*.

**Propuesta:** En `glosario.qmd:72`, sustituir *«Generalmente bien amortiguado»* por **«Su amortiguamiento es débil (a mayor fineza, menor amortiguamiento), pero su lentitud hace que el piloto lo corrija sin esfuerzo»**. En `glosario.qmd:18` y `:96`, alinear la redacción con `cap01:12` (*«dos descripciones equivalentes del mismo fenómeno físico, no dos fuerzas que se sumen»*).

**Derivados afectados:** glosario (`glosario.qmd:18,72,96`), edición inglesa (`en/05-principles-of-flight/glossary.qmd:83` y entradas de Bernoulli/Lift).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-05.md`.

---

#### [COH-02] Remisión interna errónea al Libro 7 (capítulo 2 en lugar del 1) y desalineaciones cuerpo–post-it–Anki («noche» en `cap07`, lastre sin `L/D` constante en `cap02`)

**Categoría:** coherencia  
**Dimensiones afectadas:** coherencia, editorial, pedagogía  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `05-principios-vuelo/cap02-mecanica-de-vuelo.qmd:47,78`; `05-principios-vuelo/cap06-perdida-de-sustentacion-y-autorrotacion.qmd:66`; `05-principios-vuelo/cap07-picado-en-espiral.qmd:50`

> `cap02:47`: El cálculo de masa y centrado que hace posible cargar ese lastre se desarrolla en el **Libro 7 — Planificación y Rendimiento de Vuelo**, capítulo 2.  
> `cap07:50`: * **Causa típica**: pérdida de referencia visual (nubes, **noche**) y distracción.

**Problema:**
1. **Remisión errónea entre libros:** en el Libro 7, la masa y el centrado corresponden al **capítulo 1** (`07-planificacion-rendimiento/cap01-masa-y-centro-de-gravedad.qmd`); el capítulo 2 trata sobre la polar de velocidades y la teoría MacCready (`cap02-polar-de-velocidades-de-planeadores-o-velocidad-de-crucero.qmd`).
2. **Materia ausente e impropia introducida en el resumen (`cap07:50`):** el cuerpo de `cap07:32-34` habla únicamente de entrada inadvertida en nube / pérdida de VMC; el post-it (`cap07:50`) y la tarjeta Anki (`cap07.yml:47`) añaden **«noche»** entre las causas típicas, pese a que los planeadores SPL operan en VFR diurno (Part-SFCL no incluye habilitación nocturna para planeadores).
3. **Recorte de idea clave en `cap02:78` y Anki `cap02.yml:56-65`:** el cuerpo (`cap02:47`) destaca en negrita como «el punto clave» que **el lastre no cambia el L/D máximo**, y menciona el aumento de la tasa de descenso mínima (`cap02:43`); ambos matices desaparecen en el post-it (`cap02:78`) y en la tarjeta Anki `lastre-de-agua-en-la-polar`.
4. **Elemento nuevo en post-it de `cap06:66`:** *«al ceder el ala, cae el morro»* no se describe en los síntomas del cuerpo (`cap06:11-15`).

**Impacto:** El alumno que sigue la remisión al Libro 7 acaba en un capítulo equivocado, estudia en el post-it/Anki de `cap07` un escenario ajeno al vuelo a vela diurno y pierde en Anki el principio examinable más importante del lastre de agua (invariancia del $L/D$ máximo).

**Evidencia:** Verificación directa en `07-planificacion-rendimiento/_quarto.yml` / `cap01`–`cap02` y Reglamento de Ejecución (UE) 2018/1976 Part-SFCL (`recursos/fuentes/ue/reg-2018-1976-part-sao-sfcl-consol-2021-11-15.pdf`, donde existen habilitaciones de vuelo en nubes `SFCL.215` y acrobacia `SFCL.200`, no habilitación nocturna para planeadores).

**Propuesta:** Cambiar `capítulo 2` por **`capítulo 1`** en `cap02:47`; retirar `noche` de `cap07:50` y `cap07.yml:47` (sustituir por *«entrada inadvertida en nube, bruma densa o distracción»*); incorporar en `cap02:78` y `cap02.yml:60` que el lastre desplaza la polar **hacia la derecha y hacia abajo sin cambiar el L/D máximo**; y añadir la caída del morro al ceder el ala en el cuerpo de `cap06:15`.

**Derivados afectados:** Anki (`cap02.yml:56-65`, `cap07.yml:47`), edición inglesa (`en/05-principles-of-flight/cap02-flight-mechanics.qmd:52`, `cap07-spiral-dive.qmd:55` y sus mazos Anki).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-05.md`.

---

#### [TEC-08] Salto causal en la explicación de la estabilidad longitudinal (CG delante del CP vs. acción del estabilizador horizontal y punto neutro)

**Categoría:** técnica  
**Dimensiones afectadas:** técnica, pedagogía  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `05-principios-vuelo/cap01-aerodinamica-flujo-de-aire.qmd:32-39`, `05-principios-vuelo/cap03-estabilidad.qmd:42-46` y `05-principios-vuelo/glosario.qmd:24`

> `cap01:32-38`: Más ángulo de ataque → CP avanza hacia el borde de ataque. […] Debido a la movilidad del CP, el diseño de la aeronave obliga a situar el centro de gravedad (CG) por delante del centro de presiones en las condiciones normales de vuelo. Esa configuración proporciona **estabilidad longitudinal positiva**. Para contrarrestar la tendencia a picar (hundir el morro) que produce el CG adelantado, el estabilizador horizontal genera una fuerza descendente que mantiene el equilibrio en cabeceo.

**Problema:** Aunque muchos manuales introductorios (incluido el FAA GFH, p. 3-8) simplifican la estabilidad longitudinal hablando del CG delante del centro de presiones del ala y fuerza descendente en la cola, unir directamente `cap01:32` y `cap01:38` produce una paradoja lógica para cualquier alumno atento: si al subir el ángulo de ataque el CP del ala **avanza** hacia el CG, el momento picador del ala **disminuye** (el perfil con curvatura positiva es por sí solo *inestable* en cabeceo). Quien realmente genera el momento restaurador cuando sube el ángulo de ataque (o baja la velocidad) es el **estabilizador horizontal** situado detrás del CG —cuya carga descendente disminuye o pasa a positiva, bajando el morro—, y el criterio riguroso de estabilidad estática longitudinal es que el **CG esté por delante del punto neutro** de la aeronave completa (no simplemente delante del CP del ala, cuya fuerza de cola puede incluso llegar a ser nula o ligeramente positiva en planeadores con CG cercano al límite trasero o con flaps positivos a baja velocidad).

**Impacto:** El alumno no comprende *por qué* el CG adelantado estabiliza realmente el cabeceo ni por qué el límite posterior del CG existe antes de que el CG alcance el punto neutro.

**Evidencia:** FAA *Pilot's Handbook of Aeronautical Knowledge* (`FAA-H-8083-25C`, 2023, `recursos/fuentes/faa/faa-h-8083-25c-phak-2023.pdf`, cap. 5, *Longitudinal Stability*) y teoría aerodinámica clásica (centro aerodinámico del ala al ~25 % de la cuerda y punto neutro de la aeronave completa).

**Propuesta:** Mantener la explicación accesible de `cap03:42-46`, pero añadir dos frases que cierren el mecanismo causal: (a) aclarar que se habla del **CP del ala** y que el momento restaurador frente a una racha encabritadora lo produce el **estabilizador horizontal** (al aumentar el ángulo de ataque o perder velocidad, la cola pierde fuerza descendente o genera sustentación hacia arriba y baja el morro); y (b) mencionar que la frontera real de estabilidad del conjunto ala + cola es el **punto neutro**, por delante del cual debe permanecer siempre el CG.

**Derivados afectados:** `cap01:38`, `cap03:42-44`, `glosario.qmd:24`.

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-05.md`.

---

#### [TEC-09] Precisiones técnicas y procedimentales en pérdida, barrena y picado en espiral (`cap06` y `cap07`), con dos puntos para validación de `FI(S)`

**Categoría:** técnica  
**Dimensiones afectadas:** técnica, normativa, pedagogía  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** parcial *(tres puntos confirmados documentalmente; dos cuestiones de técnica de pilotaje requieren experto `FI(S)`)*  
**Ubicación:** `05-principios-vuelo/cap06-perdida-de-sustentacion-y-autorrotacion.qmd:23,43,51,55-59` y `05-principios-vuelo/cap07-picado-en-espiral.qmd:40-42`

> `cap06:23`: Empuja la palanca hacia **adelante** hasta centrarla: el morro baja, el ángulo de ataque disminuye […]  
> `cap06:43`: […] cerca de la velocidad de mínima sustentación.  
> `cap06:51`: Puede durar desde un cuarto de vuelta hasta varios giros, según el planeador.  
> `cap07:42`: 3. **Controlar la velocidad:** si la velocidad se aproxima a la V~NE~ (Velocidad Nunca Exceder), extiende los aerofrenos para frenar la aceleración; pero hazlo con suavidad, porque a alta velocidad y con factor de carga elevado una extensión brusca añade carga a la estructura.

**Problema:**
1. **Confirmado (imprecisión técnica, `cap06:43`):** hablar de *«velocidad de mínima sustentación»* es incorrecto: a baja velocidad el ala trabaja en su coeficiente de sustentación **máximo** ($C_{L,\max}$), no mínimo. Debe decirse **velocidad de pérdida** (o *velocidad mínima de vuelo sustentado*).
2. **Confirmado (requisito CS-22, `cap06:51`):** decir que la recuperación dura *«hasta varios giros, según el planeador»* (copiado del FAA GFH) omite que en Europa **`CS 22.221(c)–(d)`** exige que cualquier planeador certificado recupere en **como máximo 1 vuelta adicional** (autorizado para barrenas intencionales) o **1,5 vueltas adicionales** (no autorizado). Tardar varios giros suele revelar error de recuperación o CG fuera de límites.
3. **Confirmado (`AMC 22.221`, `cap06:55-59`):** la secuencia estándar de recuperación de barrena omite comprobar **aerofrenos cerrados** (caso típico en barrena accidental en circuito) y **motor al ralentí** en motoveleros (*«Where applicable, close throttle»*).
4. **Requiere experto `FI(S)` (dos puntos operacionales):**
   - En `cap06:23`, *«Empuja la palanca hacia adelante **hasta centrarla**»* puede quedarse corto en pérdida profunda o con CG próximo al límite trasero (donde conviene ceder/empujar palanca *lo necesario* hasta romper la pérdida, no necesariamente parar en el punto neutro).
   - En `cap07:42`, situar la extensión de aerofrenos como **paso 3** (después de iniciar la recogida del picado) conviene revisarlo con un `FI(S)` cuando la velocidad ya se aproxima a $V_{NE}$ durante el alabeo/picado, recordando que al abrir aerofrenos el factor límite de diseño baja a **`+3,5 g`** (`CS 22.345(a)`), por lo que nunca deben abrirse bajo alto factor de carga y siempre siguiendo el AFM.

**Impacto:** El alumno puede memorizar un término erróneo («mínima sustentación»), no reconocer un comportamiento anómalo en barrena respecto a CS-22, olvidar cerrar aerofrenos o abrirlos en espiral con `g` elevados.

**Evidencia:** EASA, *Easy Access Rules for Sailplanes* (`recursos/fuentes/easa/easa-easy-access-rules-sailplanes-2022-11.pdf`, Cap. 3 CS-22, Nov. 2022): `CS 22.221(b)–(e)` (p. 185), `AMC 22.221(c),(d),(e) and (f)` (p. 186), `CS 22.223` (p. 186, recuperación de espiral tras barrena sin aerofrenos), `CS 22.345(a)` (p. 194, límite `+3,5 g / −1,5 g` con aerofrenos).

**Propuesta:** Aplicar de inmediato las tres correcciones confirmadas (`velocidad de pérdida` en `cap06:43`; límite de `1` / `1,5` vueltas de `CS 22.221` en `cap06:51`; cierre de aerofrenos y ralentí en motoveleros en `cap06:55-59`; mención al límite de `+3,5 g` de `CS 22.345(a)` en `cap07:42`) y someter las dos cuestiones operacionales a validación de un `FI(S)`.

**Derivados afectados:** `cap06:23,43,51,55-59`, `cap07:42`, edición inglesa (`en/05-principles-of-flight/cap06`, `cap07`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-05.md`.

---

#### [TEC-10] Defectos secundarios en otras cinco figuras (`05-cap01-capa-limite`, `vortices-punta-ala`, `curva-polar`, `curva-polar-viento-de-cara`, `efecto-diedro`)

**Categoría:** técnica  
**Dimensiones afectadas:** técnica, pedagogía, editorial  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `cap01:24,52`, `cap02:22,32`, `cap03:61`

**Problema:** La inspección visual de las demás figuras del libro muestra defectos localizados (menores que los de `TEC-01`–`TEC-03` y `TEC-05`–`TEC-07`, pero que conviene pulir):
- `05-cap01-capa-limite.jpg` (`cap01:24`): en el panel izquierdo, tanto la lupa `CAPA LÍMITE LAMINAR` como la lupa `Efecto de la suciedad` tienen sus líneas indicadoras apuntando al **mismo mosquito** del borde de ataque, mientras la tercera lupa (`Superficie limpia`) carece de línea indicadora y repite la primera; en el panel derecho (*Pérdida*), las flechas azules del flujo incidente entran inclinadas hacia abajo casi paralelas a la cuerda del perfil, ocultando visualmente el elevado ángulo de ataque.
- `05-cap01-vortices-punta-ala.png` (`cap01:52`): en el panel 3, el flujo descendente (*downwash*) detrás del ala lleva la etiqueta errónea **`Presión atmosférica`** (desplazada/mal traducida), y el panel 2 duplica innecesariamente el triángulo de fuerzas del panel 4 sin rotular el viento relativo.
- `05-cap02-curva-polar.jpg` (`cap02:22`): las etiquetas verticales `Vi: pérdida`, `Vi: mín. desc.` y `Vi: máx. planeo` colisionan visualmente con las marcas numéricas `80` y `100` del eje X.
- `05-cap02-curva-polar-viento-de-cara.png` (`cap02:32`): la llave superior dice `Cambio de viento de cara` (calco literal de *Headwind change*; más natural: `Viento de cara (40 km/h)`).
- `05-cap03-efecto-diedro.jpg` (`cap03:61`): sólo muestra la geometría estática del ángulo diedro en vuelo nivelado, no el *efecto autonivelador* (resbale lateral y mayor ángulo de ataque efectivo en el ala baja) descrito en el pie y en `cap03:59`.

**Impacto:** Restan claridad visual a conceptos centrales (transición laminar, *downwash*, lectura de la polar y mecanismo del diedro).

**Evidencia:** Inspección visual directa de las cinco imágenes en `05-principios-vuelo/imagenes/`.

**Propuesta:** Corregir las etiquetas y flechas en `05-cap01-capa-limite.jpg`, `05-cap01-vortices-punta-ala.png`, `05-cap02-curva-polar.jpg` y `05-cap02-curva-polar-viento-de-cara.png`, y ajustar el pie de `05-cap03-efecto-diedro.jpg` (o añadir un segundo panel alabeado que muestre el resbale y la diferencia de sustentación).

**Derivados afectados:** imágenes en `05-principios-vuelo/imagenes/` y `en/05-principles-of-flight/imagenes/`.

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-05.md`.

---

#### [TEC-11] Precisiones técnicas en `cap02` y `cap03`: descarga del lastre antes de aterrizar, fineza oficial del ASK 21 y acoplamiento/plazo de la tendencia espiral

**Categoría:** técnica  
**Dimensiones afectadas:** técnica, pedagogía  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** parcial *(datos de ASK 21 y dinámica espiral confirmados; matiz operacional de aterrizaje con lastre conviene contrastarlo con `FI(S)`)*  
**Ubicación:** `05-principios-vuelo/cap02-mecanica-de-vuelo.qmd:26,43-45` y `05-principios-vuelo/cap03-estabilidad.qmd:34,37`

> `cap02:26`: Un planeador de escuela como el ASK 21 ronda 35:1 […]  
> `cap02:43-45`: […] eso empuja la curva polar hacia la derecha. […] Antes de aterrizar, el lastre se larga.  
> `cap03:37`: Un planeador abandonado con cinco grados de alabeo puede, en cuestión de minutos, desarrollar una espiral descendente fatal.

**Problema:**
1. **Fineza oficial del ASK 21 (`cap02:26`):** Alexander Schleicher publica para el ASK 21 / ASK 21 B una fineza máxima de **`34:1`** (a 90 km/h, tasa de descenso mínima `0,65 m/s`). Aunque «ronda 35:1» es muy próximo, citar el dato exacto del fabricante (`34:1`) evita discrepancias con el AFM que muchos alumnos vuelan en escuela.
2. **Desplazamiento de la polar y descarga del lastre (`cap02:43-45`):** conviene decir que el lastre desplaza la polar **hacia la derecha y hacia abajo** (como hace con gran claridad el Libro 7 `cap02:31`) para que el lector visualice el aumento de tasa de descenso. Además, afirmar sin matiz *«Antes de aterrizar, el lastre se larga»* generaliza en exceso: es la práctica habitual —y obligatoria en tomas fuera de campo, pistas cortas/irregulares o cuando la masa máxima de aterrizaje es menor que la de despegue—, pero diversos veleros modernos están certificados en su AFM para aterrizar con agua en pista larga y lisa.
3. **Dinámica y escala temporal de la espiral (`cap03:34,37`):** no se explica que la tendencia espiral resulta del **acoplamiento entre estabilidad direccional fuerte y estabilidad lateral moderada** (y se omiten los dos modos complementarios: las **oscilaciones de corto periodo** de `CS 22.181` y el **balanceo holandés**). Además, decir *«en cuestión de minutos»* (`cap03:37` y Anki `cap03.yml:40-41`) subestima la rapidez con que un velero sin referencias puede escalar hacia una espiral crítica (con frecuencia en **decenas de segundos**).

**Impacto:** Imprecisiones menores en cifras de referencia y posible subestimación del tiempo disponible ante una entrada inadvertida en nube.

**Evidencia:** Alexander Schleicher GmbH, ficha técnica oficial ASK 21 / ASK 21 B (`34:1`, `0,65 m/s`, consultada 2026-12-11); FAA *Glider Flying Handbook* (`FAA-H-8083-13B`, 2024, cap. 5 p. 5-17, *«The pilot routinely dumps water ballast before landing»*); EASA `CS 22.181` (`recursos/fuentes/easa/easa-easy-access-rules-sailplanes-2022-11.pdf`, p. 180).

**Propuesta:** Precisar `34:1` para el ASK 21 (`cap02:26`); matizar el desplazamiento *«hacia la derecha y hacia abajo»* y el vaciado de lastre según condiciones y AFM (`cap02:43-45`); en `cap03:34,37`, mencionar brevemente el corto periodo (`CS 22.181`) y el balanceo holandés, y cambiar *«en cuestión de minutos»* por *«en menos de un minuto (a menudo en decenas de segundos)»*.

**Derivados afectados:** Anki (`cap02.yml:34,64`, `cap03.yml:40-41`), edición inglesa (`en/05-principles-of-flight/cap02`, `cap03`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-05.md`.

---

#### [PED-02] Repetición casi literal del bloque «viraje a 60° = 2 g = +41 % / base-final» en tres capítulos y ausencia total de ejemplos trabajados o ejercicios

**Categoría:** pedagógica  
**Dimensiones afectadas:** pedagogía, editorial  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** no aplicable  
**Ubicación:** `05-principios-vuelo/cap02-mecanica-de-vuelo.qmd:58-70`, `05-principios-vuelo/cap05-limitaciones-factor-de-carga-y-maniobras.qmd:50-56`, `05-principios-vuelo/cap06-perdida-de-sustentacion-y-autorrotacion.qmd:29-37`

**Problema:**
1. **Redundancia triplicada:** tres secciones distintas (`El factor de carga (n)` en `cap02`, `La trampa del factor de carga y la pérdida` en `cap05` y `La pérdida acelerada: el peligro del viraje` en `cap06`) repiten casi los mismos párrafos (`60° → 2 g → +41 %`, `70 km/h → casi 100 km/h`, escenario letal `base a final`). Reforzar ideas de seguridad es útil, pero clonar tres veces la misma explicación ocupa espacio que falta para contenidos hoy ausentes (ecuaciones básicas, lectura práctica de la polar, envolvente de ráfagas).
2. **Ausencia total de práctica activa:** las aperturas prometen habilidades explícitas (*«aprenderás a interpretar la curva polar […] a ajustar la velocidad según el viento […] a interpretar el diagrama V-n […] a distinguirlo de una barrena»*), pero en los 7 capítulos no hay **ni un solo ejercicio trabajado ni caso de diagnóstico**, y ni siquiera se escriben explícitamente las dos fórmulas cuantitativas usadas (`n = 1 / cos φ` y `V_S,n = V_S,1 · √n`).

**Impacto:** El alumno lee prosa pasiva sin entrenar la lectura numérica de la polar, el cálculo de velocidades de pérdida en viraje ni el diagnóstico rápido de barrena vs. espiral.

**Propuesta:** Concentrar el desarrollo completo del factor de carga en `cap02` (mecánica del viraje: $n = 1/\cos\phi$) y sus límites estructurales en `cap05`, dejando en `cap06` el foco específico en la pérdida acelerada y el viraje base-final con una remisión breve. Incorporar **3–4 microejemplos resueltos paso a paso** en el libro: (1) lectura de $V_{z\,\min}$, $V_{\max\text{ planeo}}$, $L/D$ y ajuste con viento de cara/descendencia en la polar (`cap02`); (2) cálculo de $n$ y $V_{S,n}$ para `45°` y `60°` (`cap02`/`cap05`); (3) lectura de un punto operativo en el diagrama V-n CS-22 (`cap05`); y (4) dos minicasos de diagnóstico rápido barrena vs. picado en espiral (`cap07`).

**Derivados afectados:** ninguno obligatorio (oportunidad de enriquecer `cap02`, `cap05`, `cap06`, `cap07`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-05.md`.

---

#### [SYL-01] Lagunas parciales respecto al alcance habitual del syllabus `AMC1 SFCL.130` (asignatura 5)

**Categoría:** syllabus  
**Dimensiones afectadas:** syllabus, pedagogía  
**Severidad:** media  
**Confianza:** moderada  
**Verificación:** confirmado *(el texto oficial de `AMC1 SFCL.130` sólo enumera los 7 títulos `5.1`–`5.7`, todos presentes; los elementos listados corresponden al alcance estándar SPL en CS-22 / FAA GFH / DAeC)*  
**Ubicación:** `05-principios-vuelo/cap01`–`cap06`

**Problema:** Aunque los 7 epígrafes de `AMC1 SFCL.130` (`5.1`–`5.7`) se cubren en sendos capítulos, faltan varios conceptos propios del nivel teórico SPL:
- **`5.1` (`cap01`):** geometría del perfil (cuerda, curvatura, viento relativo, ángulo de ataque), ecuación de sustentación ($L = \frac{1}{2}\rho V^2 S C_L$) y gráfica cualitativa $C_L$–$\alpha$.
- **`5.2` (`cap02`):** descomposición vectorial de fuerzas en planeo estacionario ($L = W\cos\gamma$, $D = W\sin\gamma$, $\tan\gamma = D/L$) y en viraje coordinado ($n = 1/\cos\phi$, relación entre velocidad, alabeo y radio de viraje).
- **`5.3` (`cap03`):** los tres ejes de referencia, modo de corto periodo (`CS 22.181`), acoplamiento lateral-direccional (balanceo holandés frente a divergencia espiral) y efecto de la posición del ala (alta/media) en la estabilidad lateral.
- **`5.4` (`cap04`):** acción aerodinámica de los tres mandos primarios y efecto secundario del timón de dirección (alabeo inducido).
- **`5.5` (`cap05`):** envolvente de ráfagas (`CS 22.333(c)`), reducción de factor de carga con aerofrenos/flaps (`CS 22.345`), carga límite vs. última (`1,5`, `CS 22.303`), dependencia de $V_A$ con el peso y remisión explícita al Libro 8 `cap06` para el resto de marcas del anemómetro de `CS 22.1545` (arco blanco y triángulo amarillo).
- **`5.6` (`cap06`):** factores que modifican la velocidad de pérdida (masa, flaps, aerofrenos, contaminación del borde de ataque: lluvia, insectos, hielo/escarcha) y cierre de aerofrenos / ralentí en motoveleros al salir de barrena (`AMC 22.221`).

**Impacto:** El alumno puede encontrarse preguntas de examen sobre la ecuación de sustentación, el efecto secundario del timón, el factor de seguridad `1,5`, la reducción de `g` con aerofrenos o el efecto del peso/flaps en la pérdida sin haberlo estudiado en el Libro 5.

**Propuesta:** Integrar de forma concisa estos puntos en `cap01`–`cap06` (aprovechando el espacio liberado al eliminar la triple repetición de `PED-02` y remitiendo explícitamente a los libros 7 y 8 en los aspectos ya cubiertos allí).

**Derivados afectados:** opcionalmente tarjetas nuevas en `cap01.yml`–`cap06.yml`.

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-05.md`.

---

#### [ED-01] Omisión de `CS-22` en `bibliografia.qmd` y denominación incompleta del Reglamento de Ejecución (UE) 2018/1976 en `cap03:50`

**Categoría:** coherencia  
**Dimensiones afectadas:** editorial, normativa, coherencia  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `05-principios-vuelo/bibliografia.qmd:9-38` y `05-principios-vuelo/cap03-estabilidad.qmd:50`

> `cap03:50`: El **Reglamento (UE) 2018/1976**, Part-SAO, punto SAO.GEN.130 d)4), establece que […]

**Problema:**
1. El libro 05 cita repetidamente las especificaciones **`CS-22`** (`cap05:15,26,61,63,64`, `glosario.qmd:42,117,120`), pero `05-principios-vuelo/bibliografia.qmd` **no incluye la entrada de CS-22** (a diferencia de `06-procedimientos-operativos/bibliografia.qmd:13` y `08-aeronave-sistemas/bibliografia.qmd:13`, que sí incorporan `CS-22 Amendment 3 — Sailplanes and Powered Sailplanes`, EASA 2021/2022). Tampoco menciona que el compendio *Easy Access Rules for Sailplanes* (PDF nov. 2022) incluye el texto completo de CS-22 en su Capítulo 3.
2. `cap03:50` omite *«de Ejecución»* en *«Reglamento (UE) 2018/1976»*, contradiciendo `bibliografia.qmd:11` y la corrección aplicada tras la auditoría del libro 01 (`CHANGELOG-05.md:84`).

**Impacto:** Falta trazabilidad bibliográfica de la principal fuente técnica de `cap05` y queda un resto de denominación incompleta en `cap03`.

**Evidencia:** Comparación directa con `08-aeronave-sistemas/bibliografia.qmd:13`, `06-procedimientos-operativos/bibliografia.qmd:13` y `recursos/fuentes/ue/reg-2018-1976-part-sao-sfcl-consol-2021-11-15.pdf` (*Reglamento de Ejecución (UE) 2018/1976 de la Comisión, de 14 de diciembre de 2018*).

**Propuesta:** Añadir a `05-principios-vuelo/bibliografia.qmd` la entrada **`CS-22 Amendment 3 — Sailplanes and Powered Sailplanes`** (alineada con los libros 06 y 08, indicando que es la base de certificación de envolvente V-n, factores de carga, velocidades límite y marcas del anemómetro, también compilada en el Cap. 3 de *Easy Access Rules for Sailplanes*), y corregir `cap03:50` a **`Reglamento de Ejecución (UE) 2018/1976`**.

**Derivados afectados:** `05-principios-vuelo/bibliografia.qmd`, `cap03:50`, edición inglesa (`en/05-principles-of-flight/bibliography.qmd`, `cap03-stability.qmd`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-05.md`.

---

### Baja

#### [PED-03] Sigla `V_G` en el glosario ausente del cuerpo y en colisión con el diagrama V-n

**Categoría:** coherencia  
**Dimensiones afectadas:** coherencia, pedagogía  
**Severidad:** baja  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `05-principios-vuelo/glosario.qmd:107` vs. `05-principios-vuelo/cap02-mecanica-de-vuelo.qmd:20`

> `glosario.qmd:107`: **Velocidad de mejor planeo (V~G~)**

**Problema:** El cuerpo de `cap02` designa siempre la velocidad de mejor planeo como `V~max planeo~` y nunca usa `V~G~`, mientras el glosario la rotula `V~G~` (notación inglesa *best glide*), que además colisionaba con `V_G = 154 MPH` en `05-cap05-diagrama-vn.png`.

**Propuesta:** Rotular `glosario.qmd:107` como **`Velocidad de mejor planeo (V~max planeo~ / V~G~)`** (o alinear una única notación con `cap02` y el Libro 7 `cap02`).

**Derivados afectados:** `glosario.qmd:107`.

**Acción editorial al aplicar:** opcional (ajuste menor en `[En curso]` de `CHANGELOG-05.md`).

---

#### [ED-02] Defectos menores de ortotipografía, unidades, estilo y accesibilidad

**Categoría:** coherencia  
**Dimensiones afectadas:** editorial, coherencia  
**Severidad:** baja  
**Confianza:** alta  
**Verificación:** confirmado

| Ubicación | Texto actual | Defecto y propuesta mínima |
| --- | --- | --- |
| `cap01:54` | «un planeador planea tan distinto a **un avión de turismo** […] **razón de aspecto** […] de `30:1` o más» | Resto de la corrección de la `1.0-rc.8` (`CHANGELOG-05.md:105`): cambiar «avión de turismo» a «avión ligero de aviación general». Unificar «razón de aspecto» con «relación de aspecto» (`glosario:90`) mencionando el término español estándar **alargamiento** y escribir el valor adimensional (`30`, no `30:1`, para no confundirlo con `L/D`). |
| `cap01:65` | «Durante el despegue en **aeroplano remolcado**» | Expresión confusa (parece un avión remolcado): sustituir por «Durante el despegue en **remolque aéreo**». |
| `cap03:74,77` | «el **avión** tiende a volver […] ayuda a nivelar el **avión** solo» | Dos restos de «avión» en el post-it; sustituir por **«planeador»**. |
| `cap05:55`; `cap06:7`; `cap07:41` (y Anki `cap02.yml:70`, `cap06.yml:15,34`) | `60º`, `15º y 18º`, `0º` | Indicador ordinal masculino `º` (`U+00BA`) en lugar del símbolo de grado `°` (`U+00B0`), mezclado con `60°` en el mismo texto. Unificar a `°`. |
| `cap02`, `cap05`, `cap06`, `cap07`, `glosario` | `1g`, `2g`, `1 G`, `2 G`, `2 Gs`, `en Gs`, `fuerzas G`, `las Gs`, `50%`, `41%` | Grafía heterogénea del factor de carga y porcentajes sin espacio. Unificar según SI/Ortografía RAE: número + espacio + `g` minúscula cursiva o redonda (`1 g`, `2 g`, `+5,3 g`, *«factores de carga»* o *«g»* en vez del anglicismo plural `Gs`) y espacio antes del símbolo `%` (`50 %`, `41 %`, como ya usan los mazos Anki). |
| `cap01`–`cap07` (13 figuras de 14) | Sólo `cap02:22` lleva `fig-alt="..."` | Añadir atributo `fig-alt` descriptivo a las otras 13 figuras (especialmente en EPUB y accesibilidad). |
| `cap01`–`cap07` | `**drag**`, `**stall**`, `**skid**`, `**slip**` vs. `*sideslip*`, `*stalling*`; mayúsculas en «Ángulo de Ataque Crítico» (`cap06:7`), «Centro de Gravedad» (`cap03:3,42,67`), «Velocidad de Maniobra» (`cap05:5`), «Coordinación Pie-Mano» (`cap04:18`) | Unificar extranjerismos no adaptados en cursiva y aplicar minúsculas en sustantivos comunes conforme a la Ortografía de la RAE. |
| `apendice-syllabus-oficial-easa---principios-de-vuelo.qmd:1` | `# Syllabus oficial EASA - principios de vuelo` | Usar raya y mayúscula tras ella (`Syllabus oficial EASA — Principios de vuelo`) e incluir el formato oficial de examen de **`AMC1 SFCL.135(c)`** (**10 preguntas tipo test, 20 minutos**; combinable con asignaturas 6, 7 y 8 en un cuadernillo de 40 preguntas / 80 minutos). |

---

## Comprobaciones cuantitativas

| Ubicación | Datos y fórmula | Resultado recalculado | Valor publicado | Estado |
| --- | --- | --- | --- | --- |
| `cap01:54` | Alargamiento $AR = b^2 / S$. Cessna 172S: $b = 11{,}0\text{ m}$, $S = 16{,}2\text{ m}^2$. Piper PA-28-181: $b = 10{,}7\text{ m}$, $S = 15{,}8\text{ m}^2$. ASG 29 (18 m): $18^2 / 10{,}5$. EB29R: $29{,}3^2 / 16{,}8$. | C172S: `7,47`; PA-28-181: `7,25`; ASG 29: `30,86`; EB29R: `51,10`. | C172/PA-28 «entre 7 y 8»; regata «30:1 o más» | **correcto** *(notación `30:1` mejorable en `ED-02`)* |
| `cap02:26` | Fineza máxima ASK 21 (Alexander Schleicher). | `34:1` a `90 km/h` (descenso mín. `0,65 m/s`). | «ronda 35:1» | **parcial** *(muy próximo; mejor `34:1`, ver `TEC-11`)* |
| `cap02:62`, `cap05:52` | Viraje coordinado nivelado: $n = 1/\cos\phi$ para $\phi = 60^\circ$ y $\phi = 75^\circ$. | $\phi = 60^\circ \Rightarrow 2{,}000\text{ g}$; $\phi = 75^\circ \Rightarrow 3{,}864\text{ g}$. | `2g` (60°); «casi a 4g» (75°) | **correcto** *(falta condición de viraje nivelado y la figura `05-cap02-factor-de-carga-alabeo.png` es **incorrecta**: ver `TEC-02`)* |
| `cap02:67`, `cap05:55`, `cap06:31` | Incremento de velocidad de pérdida: $V_{S,n} = V_{S,1}\sqrt{n}$ con $n = 2\text{ g}$, para $V_{S,1} = 60\text{ km/h}$ y $70\text{ km/h}$. | $\sqrt{2} = 1{,}4142$ (`+41,4 %`); $60\sqrt{2} = 84{,}85 \approx 85\text{ km/h}$; $70\sqrt{2} = 98{,}99 \approx 99\text{ km/h}$. | `+41 %`; `85 km/h`; «casi 100 km/h» | **correcto** |
| `cap02:22` (`05-cap02-curva-polar.jpg`) | Punto 3 en la gráfica: $V \approx 95\text{ km/h} = 26{,}39\text{ m/s}$, $V_z \approx 0{,}84\text{ m/s}$. | $L/D = 26{,}39 / 0{,}84 = 31{,}4$. | Tangente consistente con `~31–33:1` | **correcto** *(solape de rótulos en `TEC-10`)* |
| `cap03:33`, `glosario:72` | Periodo modo fugoide (aproximación de Lanchester): $T \approx \frac{\sqrt{2}\pi V}{g}$ ($g = 9{,}80665\text{ m/s}^2$) para $V = 80\text{–}120\text{ km/h}$ ($22{,}22\text{–}33{,}33\text{ m/s}$). Amortiguamiento $\zeta \approx \frac{1}{\sqrt{2}(L/D)}$ para $L/D = 34\text{–}50$. | $T = 10{,}1\text{–}15{,}1\text{ s}$; $\zeta = 0{,}021\text{–}0{,}014$ (muy débil). | `10 a 15 segundos`; `cap03:33` «débil», `glosario:72` «bien amortiguado» | **periodo correcto; amortiguamiento incorrecto en `glosario:72`** (`COH-01`) |
| `cap05:15`, `glosario:42` | Factores de carga límite de maniobra en `CS 22.337`. | Cat. U: $n_1 = +5{,}3$, $n_2 = +4{,}0$, $n_3 = -1{,}5$, $n_4 = -2{,}65$; Cat. A: $+7{,}0 / -5{,}0$ (mínimos de certificación en configuración limpia; con aerofrenos $+3{,}5 / -1{,}5$, `CS 22.345(a)`). | `+5,3g / −2,65g` a `+4,0g / −1,5g`; cat. A `+7,0g / −5,0g` | **valores correctos; condiciones incompletas** (`NOR-02`) |
| `cap06:43,51` | Tasa de descenso en barrena: `50–100 m` por vuelta de `~4 s`. | $50/4 = 12{,}5\text{ m/s}$ a $100/4 = 25{,}0\text{ m/s}$. | `50 y 100 metros`, «unos 4 segundos» | **correcto** *(orden de magnitud realista)* |

---

## Rastreo de derivados

| Ruta | Proposición y ámbito | Origen canónico | Estado | Motivo |
| --- | --- | --- | --- | --- |
| `tools/anki/mazos/05-principios-vuelo/cap02.yml:56-65,70` | Lastre de agua sin mencionar `L/D` constante ni descenso; `60º` ordinal | `cap02` | **afectado** | Arrastra `COH-02`, `TEC-11`, `ED-02`. |
| `tools/anki/mazos/05-principios-vuelo/cap03.yml:40-41` | Espiral «en minutos» | `cap03` | **afectado** | Arrastra `TEC-11`. |
| `tools/anki/mazos/05-principios-vuelo/cap04.yml:29` | «sigue la curva **sin derrapar**» (guiñada adversa) | `cap04:18` | **afectado** | Arrastra `TEC-04` (confusión resbale/derrape). |
| `tools/anki/mazos/05-principios-vuelo/cap05.yml:20-27,90-106` | Límites CS-22 sin indicar mínimos/aerofrenos; `1/3` como `[Airmanship]`; turbulencia con `V_A` y arco verde | `cap05` | **afectado** | Arrastra `NOR-01`, `NOR-02`. |
| `tools/anki/mazos/05-principios-vuelo/cap06.yml:15,34` | `15-18º`, `60º` ordinales | `cap06` | **afectado** | Arrastra `ED-02`. |
| `tools/anki/mazos/05-principios-vuelo/cap07.yml:47` | «(nubes, **noche**)» como causa de espiral | `cap07:50` | **afectado** | Arrastra `COH-02`. |
| `en/05-principles-of-flight/cap02:52, cap04:23, cap07:23,55, glossary:83,116` y `tools/anki/mazos/en/05-principles-of-flight/` | `Book 7 chapter 2`, `without skidding`, `altimeter`, `night`, `well damped` (phugoid), `CS 22.1585(o)(2)`, y las 6 figuras con errores graves | `05-principios-vuelo/` | **afectado** | Replica `TEC-01`–`TEC-07`, `NOR-01`, `NOR-02`, `COH-01`, `COH-02`. |
| `examenes/oficial/05-principios-examen-50.md:1212` y `examenes/lecciones/05-principios-leccion-04.md:157`, `leccion-05.md:71` | Cita `CS 22.1585(o)(2)` (`examen-50:1212`); explicación de flujo del hilo invertida (`leccion-04:157`); afirma que cat. A también estrecha límites a `V_D` (`leccion-05:71`) | post-it de `05-principios-vuelo/` | **afectado** *(local, no va a remoto)* | Revisar tras aplicar cambios en post-it (`make web-json` / `make lecciones-check`). |
| `08-aeronave-sistemas/cap02:34`, `cap06:44,59,87` | Remisiones al Libro 5 (`cap04`, `cap05`) y tabla `n(φ)` + CS 22.303/337 | `08-aeronave-sistemas/` | **comprobado sin cambio** | Todas las remisiones desde el Libro 8 hacia el Libro 5 son exactas y coherentes. |
| `07-planificacion-rendimiento/cap02:72` | Menciona `V_A en aire turbulento` y atribuye a `CS 22.1505` la placa de `V_NE` por altitud (que es `CS 22.1545(a)` / `AMC 22.1545(a)`) | `07-planificacion-rendimiento/` | **afectado** *(otro libro; registrar para auditoría del Libro 7)* | Conviene alinear `V_A`/`V_RA` y `CS 22.1545(a)` al auditar el Libro 7. |
| `01`–`04`, `06`, `09/glosario.qmd` | Entradas compartidas (`IAS`, `Flutter`, `Factor de carga`, `V_RA`) | `05-principios-vuelo/glosario.qmd` | **comprobado sin cambio** | Coherentes con la versión revisada (ninguna arrastra `CS 22.1585(o)(2)` ni `fugoide bien amortiguado`). |

---

## Cobertura del syllabus (`AMC1 SFCL.130`, ED Decision 2020/004/R)

| Epígrafe oficial | Estado | Evidencia en el libro | Observación |
| --- | --- | --- | --- |
| **5.1.** Aerodynamics (airflow) | **parcial** | `cap01:1-81` | Cubre Bernoulli/Newton, capa límite laminar/turbulenta/separación, CP, resistencia parásita e inducida, alargamiento, *winglets* y efecto suelo. Faltan definiciones iniciales de perfil/cuerda/viento relativo/$\alpha$ y la ecuación de sustentación (`PED-01`, `SYL-01`); rehacer `05-cap01-efecto-suelo.jpg` (`TEC-01`) y pulir otras 2 figuras (`TEC-10`). |
| **5.2.** Flight mechanics | **parcial** | `cap02:1-80` | Cubre gravedad como energía, curva polar ($V_{z\,\min}$, $V_{\max\text{ planeo}}$), L/D, viento/descendencias, lastre de agua, aerofrenos/flaps y factor de carga en viraje. Faltan descomposición vectorial del planeo y fórmulas $n = 1/\cos\phi$ y $V_{S,n} = V_{S,1}\sqrt{n}$ (`SYL-01`, `PED-02`); rehacer `05-cap02-factor-de-carga-alabeo.png` (`TEC-02`) y corregir remisión a Libro 7 cap. 1 (`COH-02`). |
| **5.3.** Stability | **parcial** | `cap03:1-79` | Cubre estabilidad estática y dinámica, fugoide, tendencia espiral, estabilidad longitudinal (CG) con `SAO.GEN.130(d)(4)`, lateral (diedro) y direccional (efecto veleta). Faltan ejes de referencia, corto periodo (`CS 22.181`) y balanceo holandés (`SYL-01`), completar causalidad CG/estabilizador (`TEC-08`), corregir fugoide en glosario (`COH-01`) y sustituir `05-cap03-efecto-veleta.png` (`TEC-03`). |
| **5.4.** Control | **parcial** | `cap04:1-65` | Cubre guiñada adversa, mando diferencial, hilo de lana (resbale/derrape), compensador y eficacia de mando. Faltan ejes de giro, mandos primarios y efecto secundario del timón de dirección (`PED-01`, `SYL-01`); corregir «sin derrapar» en `cap04:18` (`TEC-04`). |
| **5.5.** Limitations (load factor and manoeuvres) | **parcial** | `cap05:1-66` | Cubre diagrama V-n, CS-22 U/A, $V_A$ (incl. entradas combinadas en varios ejes), $V_{RA}$ vs. $V_A$, $V_{NE}$/flutter y reducción con altitud. Faltan envolvente de ráfagas (`CS 22.333(c)`), límite `+3,5 g` con aerofrenos (`CS 22.345(a)`), carga límite vs. última (`1,5`, `CS 22.303`) y variación de $V_A$ con la masa (`NOR-02`); corregir `CS 22.1585(o)(2)` (`NOR-01`) y sustituir `05-cap05-diagrama-vn.png` (`TEC-05`). |
| **5.6.** Stalling and spinning | **parcial** | `cap06:1-71` | Cubre ángulo de ataque crítico, progresión encastre→puntas, síntomas, recuperación de pérdida, pérdida acelerada en base-final, fases y recuperación estándar de barrena. Faltan factores sobre $V_S$ (flaps, aerofrenos, peso, contaminación) y cierre de aerofrenos / ralentí (`AMC 22.221`) (`TEC-09`, `SYL-01`); rehacer y citar `05-cap06-recuperacion-barrena.png` (`TEC-06`). |
| **5.7.** Spiral dive | **cubierto** | `cap07:1-51` | Excelente contraste diagnóstico por anemómetro, explicación del peligro de tirar sin nivelar, pérdida de referencias visuales y secuencia de salida. Sustituir `05-cap07-espiral-vs-barrena.png` y corregir «altímetro» en el pie (`TEC-07`), retirar «noche» del post-it (`COH-02`) y añadir límite `+3,5 g` de aerofrenos (`TEC-09`). |

---

## Lo que funciona

- **Desmontaje riguroso de mitos clásicos:** el recuadro de `cap01:12` (Bernoulli y Newton como dos descripciones del mismo fenómeno, no dos fuerzas que se sumen) y la aclaración de `cap05:26` ($V_A$ no es una marca del anemómetro; el arco verde acaba en $V_{RA}$) resuelven dos confusiones endémicas de la formación aeronáutica.
- **Voz genuinamente de vuelo a vela:** la presencia constante de perfiles laminares, mosquitos en el borde de ataque, turbuladores en zigzag, *winglets*, hilo de lana (incluida su lectura correcta en `cap04:31` y su gráfica `05-cap04-hilo-lana-estados.png`), lastre de agua, vuelo de onda y reducción de $V_{NE}$ indicada con la altitud convierten la teoría en criterio de cabina real.
- **Advertencias de seguridad certeras:** destacan especialmente el aviso sobre entradas simultáneas en varios ejes por debajo de $V_A$ (`cap05:33`), la prohibición de usar alerones para levantar un ala caída en pérdida (`cap06:26`), el foco en el viraje base-final (`cap06:36`) y la prohibición de tirar de palanca con alas inclinadas en espiral (`cap07:27`).
- **Correcciones previas bien asentadas:** el periodo del modo fugoide recalculado por Lanchester (`10–15 s` en `cap03:33`), la alineación del orden de recuperación de la espiral en el glosario (`1.0-rc.9`), la precisión de la figura del hilo de lana (`05-cap04-hilo-lana-estados.png`) y la correcta representación vectorial de `05-cap04-guinada-adversa.png` y `05-cap03-estabilidad-dinamica.png` deben conservarse intactas.
- **Preliminares y compilación Typst:** los cuatro preliminares comunes (`licencia`, `dedicatoria`, `colofon`, `reconocimientos`) son idénticos byte a byte a los del libro 01 y `index.typ` compila limpiamente sin errores de referencia ni subíndices rotos.

---

## Prioridades

1. **Prioridad 1 — Correcciones obligatorias antes de cerrar `1.0` (10 hallazgos altos):**
   - **Figuras graves (retirada provisional o sustitución):** `TEC-06` (barrena: pasos faltantes y recogida alabeada + citar `@fig-`), `TEC-07` (espiral vs. barrena + «altímetro» en el pie), `TEC-02` (gráfica `n(φ)` falsa con `2 g` en `54°`), `TEC-05` (diagrama V-n en inglés/mph incompatible con CS-22 y con errores gráficos), `TEC-01` (efecto suelo con flujo invertido y `h < c`) y `TEC-03` (efecto veleta en despegue con deriva invertida).
   - **Rigor técnico y normativo:** `TEC-04` («sin derrapar» → «sin resbalar» en `cap04:18` y Anki), `NOR-01` (retirar `CS 22.1585(o)(2)` y elevar el límite de `1/3` de mando en $V_{NE}$ a limitación de AFM / CS-22) y `NOR-02` (límites mínimos de `CS 22.337`, caída a `+3,5 g` con aerofrenos en `CS 22.345(a)`, $V_A$ dependiente de la masa, separación limpia entre $V_A$ y $V_{RA}$ en turbulencia, carga límite/última `1,5` y ráfagas).
   - **Base pedagógica:** `PED-01` (añadir definiciones iniciales de perfil/$\alpha$/ecuación de sustentación en `cap01` y los tres ejes/mandos primarios/efecto secundario del timón en `cap04`).
2. **Prioridad 2 — Mejoras medias de mayor retorno pedagógico y editorial (9 hallazgos medios):**
   - `COH-01` (corregir fugoide y Bernoulli/Newton en `glosario.qmd`), `COH-02` (remisión a Libro 7 cap. 1, retirar «noche» de `cap07:50`/Anki y restaurar `L/D` constante con lastre en post-it/Anki de `cap02`), `TEC-09` (término «velocidad de pérdida», límite `1/1,5` vueltas `CS 22.221`, cierre de aerofrenos/ralentí en barrena y consulta `FI(S)`), `ED-01` (añadir `CS-22` a `bibliografia.qmd` y «de Ejecución» en `cap03:50`), `PED-02` (eliminar triple copia de `60°/2 g` y añadir 3–4 microejemplos resueltos), `TEC-08` (cerrar causalidad CG/estabilizador/punto neutro), `TEC-10` (pulir 5 figuras secundarias), `TEC-11` (`34:1` ASK 21, lastre, corto periodo/balanceo holandés y plazo espiral) y `SYL-01`.
3. **Prioridad 3 — Ajustes menores (`PED-03`, `ED-02`):** alinear sigla `V_G` del glosario, retirar restos de «avión de turismo» (`cap01:54`) y «avión» (`cap03:74,77`), unificar `°`, `g` y `%`, añadir `fig-alt` a las 13 figuras restantes y añadir formato de examen (`10 preguntas, 20 min`) en el apéndice de syllabus.

---

## Pendiente de verificar (criterio de experto `FI(S)` / `FE(S)`)

- **Redacción de la recuperación de pérdida (`cap06:23`, `TEC-09`):** confirmar con un **`FI(S)` / `FE(S)`** si conviene sustituir *«Empuja la palanca hacia adelante hasta centrarla»* por una formulación centrada en el resultado aerodinámico (*«cede o empuja la palanca hacia adelante lo necesario hasta romper la pérdida y bajar el morro»*) para cubrir pérdidas profundas o CG atrasado.
- **Momento de extensión de aerofrenos en picado en espiral (`cap07:42`, `TEC-09`):** validar con un **`FI(S)` / `FE(S)`** la redacción del paso 3 cuando la velocidad ya se acerca a $V_{NE}$ durante el alabeo/picado, conciliando la necesidad de frenar la aceleración con la reducción del factor límite a **`+3,5 g`** (`CS 22.345(a)`) y el comportamiento de cabeceo de cada modelo según su AFM.
- **Matiz operativo sobre aterrizaje con lastre de agua (`cap02:45`, `TEC-11`):** confirmar con un **`FI(S)`** la redacción recomendada para la formación SPL (vaciado rutinario antes de aterrizar y obligatorio fuera de campo o cuando lo prescriba el AFM, frente a los modelos certificados para aterrizar con lastre en pista larga y lisa).

---

## Fuentes consultadas

| Fuente | Edición o vigencia | Apartados usados | Naturaleza | Fuerza | Consulta |
| --- | --- | --- | --- | --- | --- |
| Reglamento de Ejecución (UE) 2018/1976 (`recursos/fuentes/ue/reg-2018-1976-part-sao-sfcl-consol-2021-11-15.pdf`) | Consolidado 2021-11-15 (vigente a 2026) | `SAO.GEN.130(d)(4),(6)`; Part-SFCL (`SFCL.200`, `SFCL.215`, ausencia de habilitación nocturna) | primaria | vinculante | 2026-12-11 |
| EASA *Easy Access Rules for Sailplanes* (`recursos/fuentes/easa/easa-easy-access-rules-sailplanes-2022-11.pdf`) | Publicado nov. 2022 (incl. Part-SAO/SFCL rev. sept. 2020 y CS-22 Amendment 3 / `ED Decision 2021/013/R`) | `AMC1 SFCL.130` (`5.1`–`5.7`), `AMC1 SFCL.135(c)` (`10 preg., 20 min`); `CS 22.73`, `22.175`, `22.181`, `22.201`, `22.203`, `22.221`, `AMC 22.221`, `CS 22.223`, `22.303`, `22.305`, `22.333` (Fig. 1–2), `22.335`, `22.337`, `22.341`, `22.345`, `AMC 22.423`, `CS 22.441`, `22.455`, `22.629`, `22.1505`, `22.1517`, `22.1545`, `AMC 22.1581` §2.2, `CS 22.1583`, `22.1585` | primaria (compilación oficial EASA) | CS-22 certificación / AMC no vinculante | 2026-12-11 |
| EASA página oficial `CS-22 Amendment 3` (`https://www.easa.europa.eu/en/document-library/certification-specifications/cs-22-amendment-3`) | Amendment 3 (`ED Decision 2021/013/R`, corr. feb. 2022) | Confirmación de última enmienda vigente de CS-22 | primaria | vinculante (certificación) | 2026-12-11 |
| FAA *Glider Flying Handbook* (`FAA-H-8083-13B`, `recursos/fuentes/faa/faa-h-8083-13b-glider-flying-handbook-2024.pdf`) | 2024 | Cap. 3 (efecto suelo, alargamiento, estabilidad, guiñada adversa), Cap. 4 (hilo de lana p. 4-18), Cap. 5 (polar, viento, lastre, Fig. 5-17 SGS 1-35 p. 5-13), Cap. 7–8 (espiral y barrena pp. 8-10 a 8-12) | secundaria (autoridad EE. UU.) | no vinculante | 2026-12-11 |
| FAA *Pilot's Handbook of Aeronautical Knowledge* (`FAA-H-8083-25C`, `recursos/fuentes/faa/faa-h-8083-25c-phak-2023.pdf`) | 2023 | Cap. 5 (aerodinámica del vuelo, estabilidad longitudinal y lateral) | secundaria (autoridad EE. UU.) | no vinculante | 2026-12-11 |
| Alexander Schleicher GmbH (`https://www.alexander-schleicher.de/`) | Ficha técnica oficial vigente | Datos de rendimiento del ASK 21 / ASK 21 B (`L/D = 34:1`, descenso mín. `0,65 m/s`) | primaria (fabricante) | no vinculante | 2026-12-11 |

---

## Alcance y límites

- **Cobertura documental:** todas las especificaciones de certificación (`CS-22` hasta Amendment 3), la normativa europea operativa y de licencias (`Reglamento de Ejecución (UE) 2018/1976`, `AMC1 SFCL.130`, `AMC1 SFCL.135`) y los manuales técnicos de contraste (`FAA-H-8083-13B` 2024 y `FAA-H-8083-25C` 2023) se han verificado en texto íntegro local en `recursos/fuentes/`, sin fuentes primarias inaccesibles.
- **Alcance excluido:** no se ha auditado la calidad de traducción de `en/05-principles-of-flight/` (solo se ha rastreado como derivado de propagación), ni se ha editado ningún fichero del libro, mazo Anki, figura ni `CHANGELOG-05.md`.
- **Límite de competencia:** esta auditoría asistida no sustituye la validación práctica de un instructor `FI(S)` ni de un examinador `FE(S)` sobre técnica de instrucción en cabina, ni prevalece sobre el Manual de Vuelo aprobado (AFM) de cada planeador concreto.
