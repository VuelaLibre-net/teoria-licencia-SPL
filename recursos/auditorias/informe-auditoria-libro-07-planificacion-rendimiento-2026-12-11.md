# Auditoría del libro 07: *Planificación y Rendimiento de Vuelo*

**Libro:** 07. Planificación y Rendimiento de Vuelo  
**Fuente:** `07-planificacion-rendimiento/`: `cap01`…`cap05-*.qmd`, `licencia.qmd`, `dedicatoria.qmd`, `epigrafe.qmd`, `reconocimientos.qmd`, `introduccion.qmd`, `apendice-syllabus-oficial-easa---planificacion-y-rendimiento-de-vuelo.qmd`, `glosario.qmd`, `bibliografia.qmd`, `colofon.qmd`, `contracubierta.qmd`  
**Versión:** `1.0-rc.6` (`07-planificacion-rendimiento/_quarto.yml:6`), más los ajustes registrados en `[En curso]` de `CHANGELOG-07.md` (remisión de `cap03` al libro 03, reconocimientos y ediciones/anexos en bibliografía)  
**Estado editorial:** Candidato de versión (`make estados`)  
**Fecha:** 2026-12-11  
**Modalidad:** completa (pedagógica, editorial y de rigor técnico/normativo sobre todo el libro)  
**Base de comparación:** `main` en `2f8adae` (no existe informe de auditoría previo del libro 07 en `recursos/auditorias/`)  
**Verificación externa:** completa en las fuentes primarias europeas, españolas y manuales técnicos de referencia vigentes a 2026-12-11, verificados en copia íntegra local en `recursos/fuentes/` y consultas web complementarias: Reglamento de Ejecución (UE) 2018/1976 (Part-SAO y Part-SFCL, consolidado a 2021-11-15), EASA *Easy Access Rules for Sailplanes* (ed. nov. 2022, con `AMC1 SFCL.130`, `AMC1 SFCL.135`, Part-SAO/SFCL y **CS-22** Amendment 3 / `ED Decision 2021/013/R`), Reglamento de Ejecución (UE) n.º 923/2012 — SERA (consolidado a 2025-05-01), Reglamento de Ejecución (UE) 2017/373 (consolidado a 2026-10-04, `ATS.TR.405`), Real Decreto 1180/2018 (BOE consolidado), **AIP España** (`ENR 1.10` AIRAC AMDT 11/26 WEF 26-11-2026; `GEN 3.3` AMDT 411/26 WEF 01-10-2026; `ENR 1.2` y `ENR 1.4`), FAA *Glider Flying Handbook* (`FAA-H-8083-13B`, 2024), OACI Doc 8643 (*Aircraft Type Designators*), FAI *Sporting Code Section 3* y reglas vigentes del Online Contest (OLC). Quedan dos cuestiones operacionales locales (validez práctica en España del convenio de autonomía solar en `E/` de ICARO y criterios formativos de altura de seguridad en planeo final / umbrales de MTOW en la explicación) señaladas para confirmación de `FI(S)` / `FE(S)`.

**Derivados revisados:**
- mazos Anki `tools/anki/mazos/07-planificacion-rendimiento/cap01.yml`…`cap05.yml` (**42 tarjetas vivas**);
- inspección visual directa de las **10 figuras** de `07-planificacion-rendimiento/imagenes/`, sus 3 fichas `prompts/*.prompt.md` y su script generador `tools/figuras/07_planificacion.py`;
- `07-planificacion-rendimiento/index.typ` (verificación de maqueta Typst/PDF, referencias cruzadas, tabla y figuras);
- edición inglesa `en/07-flight-performance-planning/` (rastreada como derivado de propagación, no auditada como traducción);
- banco de examen local (`examenes/lecciones/07-planificacion-leccion-01.md`…`05.md` y `examenes/oficial/07-planificacion-examen-50.md`) y remisiones cruzadas en los 9 libros de la colección (`01`…`09`).

---

## Resumen ejecutivo

El libro 07 (*Planificación y Rendimiento de Vuelo*) tiene una excelente voz didáctica orientada al piloto de planeador real: estructura limpiamente los cinco epígrafes de `AMC1 SFCL.130` (`7.1`–`7.5`), calcula con total exactitud aritmética sus ejemplos de masa y centrado en `cap01` (pilotos de `85` y `60 kg`, y ejercicio con `5 L` y `6 L` de lastre de cola), separa correctamente las tareas deportivas mediante la marca *«Más allá del examen»* (`cap03`), incorpora criterios muy valiosos para el vuelo en España (orografía, valles ciegos, zonas de sombra, método de los 3 puntos en el planeo final, degradación cognitiva por hipoxia y fatiga), y mantiene una maqueta Typst limpia (`index.typ` sin figuras huérfanas ni referencias rotas) y los cuatro preliminares comunes idénticos byte a byte al libro 01.

Esta auditoría no detecta ningún hallazgo bloqueante, pero sí **7 hallazgos de severidad alta** —3 de rigor técnico y figuras graves, 3 normativos en CS-22 / SERA / AIP España ENR 1.10 y 1 pedagógico de secuenciación y conclusión aritmética— que conviene corregir antes de publicar la versión `1.0`:

- **Rigor técnico y figuras graves (3 altas confirmadas):**
  1. **Física invertida de la deriva con la altitud y afirmación falsa sobre el alcance en aire en calma (`TEC-01`, `cap02:64`, `07-cap02-ias-tas-altitud.png`):** `cap02:64` afirma que al subir y aumentar la TAS *«tu deriva con viento también es mayor de lo que sugiere el instrumento»*, cuando para un mismo viento cruzado $W_c$, un aumento de TAS **reduce** el ángulo de deriva ($\arcsin(W_c/\mathrm{TAS})$: de `11,5°` a `100 km/h` a `9,6°` a `120 km/h`). Además, el pie incrustado en `07-cap02-ias-tas-altitud.png` afirma que al crecer la TAS *«cambia la velocidad real sobre el terreno y, con ella, el alcance»*, cuando en aire en calma $V_{\mathrm{TAS}}$ y $w_{\mathrm{TAS}}$ escalan en el mismo factor $\sqrt{\rho_0/\rho}$ y el coeficiente de planeo $L/D$ —y por tanto el **alcance**— **no cambian con la altitud**.
  2. **Tres figuras clave no muestran el concepto anunciado por el texto y el pie (`TEC-02`, `cap01:34,44-48,95`, `cap02:31-37`):** `07-cap01-datum-momento.png` (anunciada como *«el balancín del centrado»*) es en realidad una **tabla de cálculo en libras y pulgadas** con formato numérico estadounidense y brazos todos positivos (datum delante del morro); `07-cap01-limites-cg.jpg` (titulada *«Efecto de la posición del CG en la estabilidad longitudinal»*) es un **diagrama de pesos por asiento de un biplaza** insertado en la sección de MTOW; y `07-cap02-polar-peso.png` (presentada como *«explicación gráfica»* del desplazamiento de la polar sobre la tangente) es una **tabla numérica de 3 filas** sin ninguna curva polar ni tasas de descenso.
  3. **Formulario FPL (`07-cap04-fpl-casillas.png`) y ejemplos de casillas con errores graves de formato OACI Doc 4444 / AIP ENR 1.10 (`TEC-03`, `cap04:35-41`):** la figura corrompe `E` (ELT) en `R/` como **`R.T.`**, tacha con `X` las tres casillas de `R/` y **deja sin tachar `S/ P D M J`, `J/ L F U V` y `D/`** (declarando en sintaxis OACI que el planeador lleva equipo polar, desierto, marítimo, selva, chalecos completos y botes neumáticos), escribe **`DNGHIES/Botes nurmaticos`** y **`S/... PLB/SI`** en `N/`, y deja vacías las casillas obligatorias `7`, `9 WTC (L)`, `10`, `13`, `15 LEVEL (VFR)` y `16 EET`. Además, tanto `cap04:36,38` como la figura usan una ruta inválida con guiones (`DCT VTC-1 DCT VTC-2 DCT`) y un `DEST/AREA DE LA TAREA` sin coordenadas pese a pedirlas en la misma frase.
- **Rigor normativo en CS-22, SERA y AIP España (3 altas confirmadas):**
  4. **Atribución errónea de la placa de $V_{NE}$ por altitud a `CS 22.1505` y confusión de $V_A$ con $V_{RA}$ (`NOR-01`, `cap02:72`):** `CS 22.1505` no prescribe la placa ni la tabla por altitud; el requisito de indicar la variación de $V_{NE}$ con la altitud figura en **`CS 22.1545(a)`** y **`AMC 22.1545(a)`** (que admite placa **o** marcas en el propio anemómetro). Además, la velocidad en aire turbulento en CS-22 es **$V_{RA}$** (`CS 22.1517`), distinta de la velocidad de maniobra **$V_A$** (`CS 22.1507`).
  5. **Plazos del FPL, supuesto de `12 NM` y omisión del plazo de `10 min` en AFIL atribuidos a `AIP-España, ENR 1.10` (`NOR-02`, `cap04:23,27,50`):** el `AIP España ENR 1.10` vigente (`AIRAC AMDT 11/26`, WEF `26-11-2026`) **no contiene** la reducción a *«30 minutos desde un aeródromo controlado que no opere H24»* ni el supuesto de *«más de 12 millas náuticas de la costa»*; en cambio sí establece **60 min** tanto para ATC como para **vuelos transfronterizos** (`SERA.4001(d)(3)`), **al menos 10 minutos antes** de la entrada/cruce en espacio controlado para **AFIL** (`SERA.4001(d)(4)`, omitido en `cap04:27,50`), y las **Zonas de Presentación Obligatoria de Plan de Vuelo (FPMZ)** españolas (`ENR 1.10-2/3`), omitidas en el capítulo.
  6. **Redacción engañosa sobre el cierre del FPL (`NOR-03`, `cap04:65`):** afirmar *«tienes 30 minutos desde la hora estimada de llegada antes de que empiecen a preocuparse»* confunde el umbral de declaración de fase de incertidumbre **INCERFA** (`ATS.TR.405(a)(1)(ii)`) con un plazo de cortesía del piloto, cuando **`SERA.4020(a),(c)`** exige dar el aviso de llegada **«lo antes posible después de aterrizar, y por los medios más rápidos de que se disponga»** (o inmediatamente antes de tomar si no habrá comunicaciones en tierra, `SERA.4020(d)`).
- **Secuencia pedagógica y conclusión numérica (1 alta confirmada):**
  7. **Ejercicio 2 («Planeo final con viento») desplazado en `cap01` y error en su conclusión sobre el margen (`PED-01`, `cap01:166-218`):** se pide calcular un planeo final con `L/D`, `GS`, `TAS`, viento de cara y altura de seguridad de `300 m` al final del capítulo de masa y centrado, antes de que el capítulo 2 defina ninguno de esos conceptos (mientras `cap02` queda sin ejercicios). Además, al subir el viento de `20` a `40 km/h`, la altura de llegada cae de `450 m` (`+150 m` sobre los `300 m` de seguridad) a **`200 m`** (**`100 m` por debajo** de la altura de seguridad), por lo que la frase *«el margen se ha comido dos tercios»* (`cap01:209`) es aritméticamente falsa y minimiza un incumplimiento del criterio de seguridad.

A ello se suman **6 hallazgos medios** (imprecisiones aerodinámicas sobre MTOW/turbulencia y ausencia de masa máxima de partes no sustentadoras; geometría del «cono invertido» / «elipse desplazada», velocidad con viento de cola y ausencia de distinción MacCready vs. viento; matices normativos/deportivos en `cap03`–`cap04` incluida la omisión de «de Ejecución» en `2018/1976`, `sc3_2024.pdf` vs. `sc3_2025.pdf`, umbral `500 km` OLC vs. `750 km` FAI, excepciones en Clase E, `Sevilla Información` y designadores Doc 8643 de TMG; lagunas parciales de cobertura en `7.1`–`7.5` y formato de examen ausente en el apéndice; contradicciones cuerpo–post-it–Anki incluida `300 m` vs. `200 m`, regresión «avioneta» en `cap04.yml` y dos remisiones entrantes erróneas desde los Libros 05 y 09; y solapamientos de texto / desajuste cuantitativo en las tres figuras de matplotlib y `07-cap02-polar-anotada.png`) y **1 hallazgo bajo** (`ED-01`: accesibilidad `0/10` `fig-alt`, fichas `prompts/`, ortotipografía menor y bibliografía).

| Dimensión | Veredicto | Motivo breve |
| --- | --- | --- |
| Calidad pedagógica | **requiere correcciones** | Muy buena voz práctica y ejemplos claros en `cap01`, pero tres figuras no muestran lo anunciado (`TEC-02`), el Ejercicio 2 está desplazado a `cap01` con conclusión numérica errónea (`PED-01`), falta práctica cuantitativa en `cap02` y la deriva/alcance en altura están invertidos (`TEC-01`). |
| Calidad editorial | **correcto con mejoras** | Maqueta Typst (`index.typ`) muy limpia sin figuras huérfanas ni referencias rotas y preliminares comunes exactos; quedan defectos visuales en 3 figuras (`PED-02`), `0/10` `fig-alt`, 7 figuras sin ficha `.prompt.md` y detalles menores de ortotipografía y bibliografía (`ED-01`). |
| Fiabilidad técnica y normativa | **requiere correcciones** *(verificación normativa completa; 2 consultas operacionales a `FI(S)`)* | Deriva y alcance en altura erróneos (`TEC-01`), tres figuras desajustadas (`TEC-02`), formulario FPL con errores de sintaxis OACI (`TEC-03`), `CS 22.1505` vs. `22.1545(a)` y $V_A/V_{RA}$ (`NOR-01`), plazos FPL y `12 NM` no concordantes con `AIP ENR 1.10` (`NOR-02`) y cierre de FPL (`NOR-03`). |
| Cobertura del syllabus | **correcto con mejoras** | Los 5 epígrafes de `AMC1 SFCL.130` (`7.1`–`7.5`) se corresponden 1 a 1 con los 5 capítulos; faltan subtemas relevantes como masa máxima de partes no sustentadoras, `SAO.POL.100/105`, `SAO.OP.120/135`, lectura cuantitativa de la polar, insectos/flaps, casillas obligatorias del FPL y mensajes `DLA/CHG/CNL` (`SYL-01`). |
| Coherencia y derivados | **requiere correcciones** | Inconsistencia `300 m` vs. `200 m` entre cuerpo y post-it/Anki de `cap02`, regresión de «avioneta» en `cap04.yml:72`, `V_NE`/`V_A` en texto plano en `cap02.yml`, dos remisiones entrantes erróneas desde Libro 05 `cap02:47` y Libro 09 `cap05:44` (`COH-01`) y propagación confirmada a `en/07-flight-performance-planning/` y banco de examen local. |

**Recomendación editorial:** **`apto con correcciones`.** La arquitectura del libro y su enfoque operativo son excelentes, pero las 7 incidencias altas —en especial las tres figuras desajustadas, el formulario FPL inválido, la física invertida de la deriva y el alcance en altura, las atribuciones inexactas a `CS 22.1505` y `AIP ENR 1.10`, y la reubicación/corrección del Ejercicio 2— deben corregirse antes de cerrar la versión `1.0`.

### Veredicto por capítulo

| Cap. | Título | Peor hallazgo | Recomendación |
| --- | --- | --- | --- |
| 01 | Masa y centro de gravedad | alta (`TEC-02`, `PED-01`); media (`TEC-04`, `SYL-01`, `PED-02`); baja (`ED-01`) | apto con correcciones |
| 02 | Polar de velocidades (*speed polar*) de planeadores o velocidad de crucero | alta (`TEC-01`, `TEC-02`, `NOR-01`); media (`TEC-05`, `SYL-01`, `COH-01`, `PED-02`); baja (`ED-01`) | apto con correcciones |
| 03 | Planificación de vuelo y definición de tareas | media (`NOR-04`, `SYL-01`, `COH-01`); baja (`ED-01`) | apto con mejoras |
| 04 | Plan de vuelo ICAO (*ATS flight plan*) | alta (`TEC-03`, `NOR-02`, `NOR-03`); media (`NOR-04`, `SYL-01`, `COH-01`); baja (`ED-01`) | apto con correcciones |
| 05 | Monitoreo del vuelo y replanificación en vuelo | media (`TEC-05`, `SYL-01`, `COH-01`, `PED-02`); baja (`ED-01`) | apto con mejoras |
| — | Introducción | — | apto |
| — | Apéndice (Syllabus oficial EASA) | media (`SYL-01`: falta formato de examen `10 preg., 20 min`); baja (`ED-01`) | apto con mejoras |
| — | Glosario | media (`NOR-04`: excepciones de clase E en `FPL`) | apto con mejoras |
| — | Bibliografía | baja (`ED-01`: añadir AIP España y mencionar CS-22 en EAR) | apto con mejoras |
| — | Preliminares comunes | — | apto |

---

## Hallazgos

Los hallazgos se ordenan por severidad y, dentro de ella, por orden de aparición en el libro. Los defectos menores de accesibilidad, ortotipografía, fichas de procedencia y bibliografía se agrupan en `ED-01`.

### Bloqueante

Ninguno.

---

### Alta

#### [TEC-01] Física invertida de la deriva con la altitud y afirmación falsa sobre el alcance en aire en calma

**Categoría:** técnica  
**Dimensiones afectadas:** técnica, pedagogía, coherencia  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `07-planificacion-rendimiento/cap02-polar-de-velocidades-de-planeadores-o-velocidad-de-crucero.qmd:59,64,67,69`; `tools/figuras/07_planificacion.py:164-171` (`07-cap02-ias-tas-altitud.png`)

> `cap02:64`: * **Pero recorres más terreno del que crees**: a 3.000 m, una IAS de 100 km/h son unos 120 km/h de TAS. Tu planeo final cubre más kilómetros por minuto y tu deriva con viento también es mayor de lo que sugiere el instrumento.  
> `tools/figuras/07_planificacion.py:165-167` (texto incrustado en `07-cap02-ias-tas-altitud.png`): Regla del capítulo: la TAS supera a la IAS un 2 % por cada 300 m. La polar del manual está trazada en IAS, así que el anemómetro sigue sirviendo para volarla; lo que cambia es la velocidad real sobre el terreno y, con ella, el alcance.

**Problema:** Se producen dos errores aerodinámicos directos al explicar la separación entre IAS y TAS con la altitud, acompañados de una precisión cuantitativa necesaria:
1. **Deriva invertida (`cap02:64`):** Para un viento cruzado dado $W_c$, el ángulo de deriva es $\alpha = \arcsin(W_c / \mathrm{TAS})$. Cuanto **mayor** es la TAS respecto a la IAS, **menor** es el ángulo de deriva para el mismo viento: con $W_c = 20\ \mathrm{km/h}$, a `100 km/h` la deriva sería `11,5°`, mientras que a `120 km/h` de TAS (`3.000 m`) baja a **`9,6°`**. Lo que sí crece en altura al volar a igual IAS es el **radio de giro** en térmica ($R = \mathrm{TAS}^2 / (g \tan\phi)$) y la distancia recorrida por unidad de tiempo (y, por meteorología, el viento suele soplar más fuerte en altura, pero no por efecto de la TAS).
2. **Falso efecto de la altitud sobre el alcance en aire en calma (`07-cap02-ias-tas-altitud.png`):** A IAS constante (igual ángulo de ataque, $C_L$ y $C_D$), tanto la velocidad horizontal verdadera ($\mathrm{TAS} = \mathrm{IAS}\sqrt{\rho_0/\rho}$) como la tasa de descenso verdadera ($w_{\mathrm{TAS}} = w_{\mathrm{IAS}}\sqrt{\rho_0/\rho}$) aumentan exactamente en el mismo factor. Por tanto, el coeficiente de planeo $L/D = \mathrm{TAS}/w_{\mathrm{TAS}}$ y el **alcance en aire en calma no cambian con la altitud**: se recorre más terreno *por minuto*, pero también se pierde más altura *por minuto* en la misma proporción.
3. **Aproximación lineal `2 % / 300 m` frente a atmósfera ISA (`cap02:59,64,67,72`):** La regla del `2 % por cada 300 m` (traslación de la regla FAA de `2 % por 1.000 ft`) es válida como cálculo mental rápido, pero sobrestima progresivamente el valor ISA exacto ($\sqrt{\rho_0/\rho}$): `+6,7 %` frente a `+5,0 %` a `1.000 m`; `+20,0 %` frente a `+16,1 %` a `3.000 m`; `+26,7 %` frente a `+22,3 %` a `4.000 m`. Y en el ejemplo de $V_{NE}$ de `cap02:72`, a `6.000 m` en ISA una $V_{NE}$ constante en TAS de `250 km/h` desde nivel del mar quedaría en **`183,5 km/h` indicados** (`250 / 1,363`), no `200 km/h` (el valor de `~200 km/h` a `6.000 m` corresponde a planeadores certificados con $V_{NE}$ constante en IAS hasta `2.000–3.000 m` y reducida por encima).

**Impacto:** El alumno interioriza dos modelos mentales falsos evaluables en el examen SPL: creer que una mayor TAS en altura aumenta la deriva para el mismo viento y creer que volar alto mejora el alcance de planeo en aire en calma.

**Evidencia:** Física del planeo equilibrado ($V_{\mathrm{TAS}}/w_{\mathrm{TAS}} = V_{\mathrm{IAS}}/w_{\mathrm{IAS}} = L/D$; $\alpha = \arcsin(W_c/\mathrm{TAS})$) y FAA *Glider Flying Handbook* (`FAA-H-8083-13B`, 2024, `recursos/fuentes/faa/faa-h-8083-13b-glider-flying-handbook-2024.pdf`, caps. 4 y 5: regla aproximada del `2 % por 1.000 ft` y conservación de la relación de planeo con la densidad del aire). Consulta: `2026-12-11`.

**Propuesta:**
- En `cap02:64`, corregir la segunda frase a: *«Tu planeo final cubre más kilómetros por minuto —pero también pierdes más metros por minuto en la misma proporción, así que el alcance en aire en calma no cambia—, tu radio de giro en térmica aumenta y, para un mismo viento cruzado, tu ángulo de deriva es en realidad ligeramente menor (aunque en altura el viento suele soplar más fuerte).»*
- En `tools/figuras/07_planificacion.py:165-167`, corregir la nota incrustada (o eliminarla para no duplicar el pie) para que diga *«lo que cambia es la velocidad real sobre el terreno (y el tiempo del tramo, no el alcance en aire en calma)»* y regenerar `07-cap02-ias-tas-altitud.png` (y su versión inglesa).
- En `cap02:59` y `:72`, anotar brevemente que `2 % por 300 m` es una aproximación rápida ligeramente por encima de la atmósfera estándar (donde a `4.000 m` el aumento real es de ~`22 %`), y ajustar el ejemplo de `cap02:72` a *«puede quedar limitado a unos 185–200 km/h indicados a 6.000 m según la altitud a partir de la cual empiece la reducción en su AFM»*.

**Derivados afectados:** figura `07-cap02-ias-tas-altitud.png` (`tools/figuras/07_planificacion.py:165-167`), edición inglesa (`en/07-flight-performance-planning/cap02-speed-polar-of-sailplanes-or-cruising-speed.qmd:69` e imagen inglesa).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-07.md`.

---

#### [TEC-02] Tres figuras clave de `cap01` y `cap02` no corresponden al concepto anunciado por el texto y el pie

**Categoría:** técnica  
**Dimensiones afectadas:** técnica, pedagogía, coherencia  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `07-planificacion-rendimiento/cap01-masa-y-centro-de-gravedad.qmd:34,44-48,95`; `07-planificacion-rendimiento/cap02-polar-de-velocidades-de-planeadores-o-velocidad-de-crucero.qmd:31-37`

> `cap01:44,48`: La posición del CG es la media ponderada de todos los momentos (@fig-07-cap01-datum-momento) [...] `![Datum, brazo de palanca y momento: el balancín del centrado](imagenes/07-cap01-datum-momento.png){#fig-07-cap01-datum-momento}`  
> `cap01:34,95`: La @fig-07-cap01-limites-cg resume estos efectos de la posición del CG sobre la estabilidad longitudinal. [...] `![Efecto de la posición del CG en la estabilidad longitudinal](imagenes/07-cap01-limites-cg.jpg){#fig-07-cap01-limites-cg width="70%"}`  
> `cap02:31,37`: Aquí está la explicación gráfica de por qué funciona. Al aumentar el peso (carga alar), la curva polar completa se desplaza hacia la derecha y hacia abajo, deslizándose a lo largo de la tangente desde el origen (@fig-07-cap02-polar-peso). [...] `![Desplazamiento de la curva polar con el peso (lastre de agua)](imagenes/07-cap02-polar-peso.png){#fig-07-cap02-polar-peso}`

**Problema:** La inspección visual directa de las diez imágenes revela que tres de las ilustraciones centrales del manual están completamente desajustadas respecto a lo que el texto explica y el pie anuncia:
1. **`07-cap01-datum-momento.png` (`cap01:48`):** No es un diagrama de *datum*, brazos ni «balancín del centrado», sino una **tabla de cálculo en unidades imperiales** (`Peso (libras)`, `Brazo (pulgadas)`, `Momento (pulgadas·libras)`: `669 lb`, `+93.7`, `+62,685`; `180 lb`, `+43.8`, `+7,884`; `190 lb`, `+74.7`, `+14,193`; total `1,039`, `+81.58`, `+84,762`) con notación decimal anglosajona (punto decimal y coma de millar) y todos los brazos positivos (datum por delante del morro, convención FAA), en contradicción directa con el convenio métrico y de signo negativo por delante del borde de ataque enseñado en `cap01:40-41` y en `@tbl-07-cap01-hoja-centrado`.
2. **`07-cap01-limites-cg.jpg` (`cap01:34,95`):** No resume ningún efecto del CG sobre la estabilidad longitudinal (atrasado vs. adelantado, *trim drag*, barrena plana); es un **gráfico de pesos admisibles por asiento de un biplaza** (*Peso puesto delantero [kg]* vs. *Peso puesto trasero [kg]*, zonas verde/azul y líneas discontinuas sin rotular en `~96/84 kg`, faltando además la marca `60` en ambos ejes). Para colmo, aparece insertada dentro de la sección de MTOW (`cap01:95`), 60 líneas después de ser citada en `cap01:34`.
3. **`07-cap02-polar-peso.png` (`cap02:31,37`):** Presentada como *«la explicación gráfica»* del desplazamiento de la polar hacia abajo y la derecha a lo largo de la tangente desde el origen, **no contiene ninguna gráfica ni curva polar**: es una **tabla numérica de 3 filas** adaptada de `FAA-H-8083-13B` Fig. 5-9 (`800 / 1.200 / 1.600 lb` convertidos a `365 / 545 / 725 kg` —duplicando la masa del planeador, algo irreal en un monoplaza estándar— y `kt` redondeados a `km/h` de 5 en 5) que ni siquiera incluye tasas de descenso ni muestra la constancia de `L/D`.

**Impacto:** El alumno no recibe el apoyo visual prometido en tres conceptos nucleares del temario (`datum`/brazo/momento, estabilidad longitudinal según CG y desplazamiento de la polar con lastre) y se ve expuesto a unidades imperiales, puntuación anglosajona y gráficos fuera de contexto.

**Evidencia:** Inspección visual directa de `07-planificacion-rendimiento/imagenes/07-cap01-datum-momento.png`, `07-cap01-limites-cg.jpg` y `07-cap02-polar-peso.png`; contraste con `FAA-H-8083-13B` (2024, cap. 5, Fig. 5-9, *Effect of added weight on performance airspeeds*). Consulta: `2026-12-11`.

**Propuesta:**
- Sustituir las tres imágenes (mientras se rehacen, retirarlas comentadas o ajustar provisionalmente citas y pies para no engañar al lector):
  - `07-cap01-datum-momento.png`: esquema lateral de un planeador con el *datum* en el borde de ataque del ala, brazos negativos hacia el morro (piloto/lastre) y positivos hacia la cola (planeador vacío/lastre de cola) en metros y kilogramos.
  - `07-cap01-limites-cg.jpg`: diagrama comparativo CG adelantado vs. CG atrasado (estabilidad, deflexión del profundor, *trim drag* y riesgo de barrena), o bien mover el actual diagrama de biplaza a un subapartado de «Centrado en biplaza» con pie correcto y rótulos completos.
  - `07-cap02-polar-peso.png`: gráfica cuantitativa en `tools/figuras/07_planificacion.py` con dos curvas polares reales (seco vs. con lastre de agua) compartiendo la misma tangente desde el origen (mismo `L/D` máximo a mayor velocidad, mayor tasa de mínimo descenso).

**Derivados afectados:** edición inglesa (`en/07-flight-performance-planning/imagenes/` y `cap01`, `cap02`), `tools/figuras/07_planificacion.py` y `prompts/` (si se generan por código).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-07.md`.

---

#### [TEC-03] Formulario de plan de vuelo ICAO (`07-cap04-fpl-casillas.png`) y ejemplos de casillas con errores graves de formato OACI / AIP ENR 1.10

**Categoría:** técnica  
**Dimensiones afectadas:** técnica, normativa, pedagogía  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `07-planificacion-rendimiento/cap04-plan-de-vuelo-icao.qmd:32-41,75` (`imagenes/07-cap04-fpl-casillas.png`)

> `cap04:35`: * **Casilla 9 (tipo de aeronave)**: pon **GLID** (**glider**).  
> `cap04:36`: * **Casilla 15 (velocidad y ruta)**: la casilla pide la **velocidad verdadera (TAS)** de crucero, con **K** para km/h (ej. K0120) o **N** para nudos (ej. N0065); en un planeador se anota la media de crucero estimada de la tarea, que es la única cifra que puedes dar de antemano. Como ruta, los puntos de viraje o áreas (ej. DCT VTC-1 DCT VTC-2 DCT).  
> `cap04:38`: * **Casilla 18 (otros datos)**: aquí desarrollas los ZZZZ de las casillas anteriores con nombre y coordenadas, por ejemplo `DEP/CAMPO DE SANTOS 4035N00407W` o `DEST/AREA DE LA TAREA`. Si no hay nada que indicar, escribe `0` (cero).  
> `cap04:41`: `![Formulario de plan de vuelo ICAO rellenado para un vuelo de distancia en planeador](imagenes/07-cap04-fpl-casillas.png){#fig-07-cap04-fpl-casillas}`

**Problema:** La figura `07-cap04-fpl-casillas.png` y las instrucciones de `cap04:35-39` presentan cuatro errores sustantivos frente a las reglas de cumplimentación de OACI Doc 4444 Apéndice 2 y `AIP España ENR 1.10`:
1. **Casilla 19 corrompida e invertida en la figura:** En el formulario OACI (`AIP España ENR 1.10-26`), las tres casillas de `R/` son `U` (UHF `243,0 MHz`), `V` (VHF `121,5 MHz`) y **`E` (ELT)**, y la regla es **TACHAR lo que NO se lleva**. En `07-cap04-fpl-casillas.png`:
   - la tercera casilla de `R/` aparece corrompida como **`R.T.`** en vez de **`E`**;
   - las tres casillas de `R/` están tachadas con `X`, pero **no se tacha ninguno de los indicadores de `S/ P D M J`, `J/ L F U V` ni `D/ C`**, lo que en formato OACI declararía al SAR que el planeador lleva equipo polar, desértico, marítimo y selvático, chalecos con luz, fluorescencia, UHF y VHF, y botes neumáticos;
   - aparece el texto corrompido **`DNGHIES/Botes nurmaticos`**;
   - en `N/` (Observaciones) se escribe **`S/... PLB/SI`**, sintaxis no normalizada (si se declara PLB en `N/` va en lenguaje claro, p. ej. `PLB 406MHZ CARRIED`, sin `S/...`).
2. **Casilla 15 sin nivel y con sintaxis de ruta inválida (`cap04:36` y figura):** Se omite por completo el subelemento obligatorio **Nivel de crucero** (`VFR` para VFR no controlado, o `A045`/`F085`; la casilla `LEVEL` de la figura queda en blanco). Además, la ruta de ejemplo **`DCT VTC-1 DCT VTC-2 DCT`** es inválida según `AIP España ENR 1.10-20`: no se admiten guiones ni identificadores inventados; los puntos fuera de rutas ATS deben expresarse mediante designadores publicados de 2–5 caracteres, coordenadas `LAT/LONG` (7 u 11 caracteres, p. ej. `4035N00407W`) o marcación/distancia desde un punto significativo (`DUB180040`), y no se cierra con un `DCT` suelto si se indica punto final.
3. **Casilla 18 contradictoria (`cap04:38` y figura):** El texto indica que los `ZZZZ` se desarrollan *«con nombre y coordenadas»*, pero inmediatamente escribe `DEST/AREA DE LA TAREA` **sin coordenadas** (igual que en la figura), incumpliendo `AIP España ENR 1.10-22,24`, que exige indicar la ubicación en `LAT/LONG` o marcación/distancia cuando el lugar no figura en el AIP.
4. **Casillas obligatorias en blanco en la figura y omitidas en el texto:** La figura se presenta como *«Formulario de plan de vuelo ICAO rellenado para un vuelo de distancia en planeador»*, pero deja vacías las casillas obligatorias **7** (identificación, p. ej. `ECXYZ`), **9 Categoría de estela turbulenta** (`L`, también omitida en `cap04:35`), **10** (equipo/vigilancia, p. ej. `Y/N` o `S/N`), **13** (salida y EOBT), **16 Total EET** (4 dígitos `HHMM`) y **19 `A/` y `C/`** (color/marcas y nombre del piloto al mando).

**Impacto:** El alumno aprende una cumplimentación que provocaría el rechazo automático del plan en ARO/ICARO y confunde el significado crítico del tachado en la casilla 19 destinada a los servicios SAR.

**Evidencia:** `AIP España ENR 1.10` (`AIRAC AMDT 11/26`, WEF `26-11-2026`, `recursos/fuentes/aip/aip-espana-ENR_1_10_es.pdf`):
- `ENR 1.10-14` a `1.10-26` (Casillas 7, 8, 9 —`L` para MTOM ≤ 7.000 kg—, 10, 13, 15 —velocidad + nivel `VFR` + convenciones de ruta—, 16, 18 —`DEP/`, `DEST/` con ubicación `LAT/LONG`—, 19 —`R/ U V E`, regla «Debe TACHARSE si no se lleva»—).
- `SERA.4005(a)` (`Reglamento de Ejecución (UE) 923/2012`, consolidado `2025-05-01`, p. 32). Consulta: `2026-12-11`.

**Propuesta:**
- Completar `cap04:34-39` indicando la categoría de estela **`L`** en la casilla 9, el nivel **`VFR`** en la casilla 15, un ejemplo válido de ruta con coordenadas o puntos publicados (p. ej., `DCT 4050N00405W DCT 4115N00340W`), un `DEST/` con nombre y coordenadas (p. ej. `DEST/CAMPO DE SANTOS 4035N00407W` o el campo/aeródromo previsto con `LAT/LONG`), y explicar explícitamente la regla de **tachar lo que NO se lleva** en la casilla 19 (`R/ U V E`, `S/`, `J/`, `D/`).
- Rehacer `07-cap04-fpl-casillas.png` sobre una plantilla oficial limpia de OACI Doc 4444 / ENAIRE con todas las casillas obligatorias rellenas de forma coherente (`7`, `8`, `9 GLID/L`, `10`, `13`, `15 K0120 VFR ...`, `16` + `EET`, `18` con `DOF/` y coordenadas, `19` con tachados correctos, `A/` y `C/`) y sin erratas tipográficas.

**Derivados afectados:** figura `07-cap04-fpl-casillas.png`, resumen (`cap04:75`), edición inglesa (`en/07-flight-performance-planning/cap04-icao-flight-plan.qmd:41-46` e imagen inglesa).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-07.md`.

---

#### [NOR-01] Atribución errónea de la placa de $V_{NE}$ por altitud a `CS 22.1505` y confusión de $V_A$ con $V_{RA}$

**Categoría:** normativa  
**Dimensiones afectadas:** normativa, técnica, coherencia  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `07-planificacion-rendimiento/cap02-polar-de-velocidades-de-planeadores-o-velocidad-de-crucero.qmd:72`

> `cap02:72`: Las limitaciones de velocidad de tu planeador (V~NE~ (Velocidad Nunca Exceder), V~A~ (Velocidad de Maniobra) en aire turbulento) figuran en el **manual de vuelo aprobado (AFM)** y derivan de la certificación europea **CS-22** para planeadores. Atención al volar alto: el **flutter** depende de la TAS, por lo que la V~NE~ **indicada** disminuye con la altitud. Esta reducción está prescrita por la norma **CS 22.1505**, que obliga a que dicha tabla figure como placa visible en la cabina.

**Problema:** El recuadro de `Normativa` comete dos inexactitudes certificatorias verificables en el texto de CS-22:
1. **`CS 22.1505` no obliga a llevar una placa de reducción de $V_{NE}$ con la altitud:** `CS 22.1505` (*Air-speed limitations*) únicamente dispone que todas las velocidades se expresan en IAS y que $V_{NE} \le 0{,}90\,V_{DF}$. La exigencia de disponer de un medio para indicar la variación de $V_{NE}$ con la altitud figura en **`CS 22.1545(a)`** (*Air-speed indicator*), y su medio aceptable **`AMC 22.1545(a)`** especifica que puede cumplirse mediante una placa junto al anemómetro **o mediante marcas adecuadas en la esfera del propio anemómetro** (no únicamente placa).
2. **Confusión entre $V_A$ y $V_{RA}$:** Al escribir *«$V_A$ (Velocidad de Maniobra) en aire turbulento»*, se mezclan dos velocidades certificatorias distintas en CS-22: la **velocidad de maniobra ($V_A$)** está regulada en **`CS 22.1507`**, mientras que la **velocidad máxima en aire turbulento ($V_{RA}$, *rough air speed*)** —que marca el extremo superior del arco verde e inicio del arco amarillo— está regulada en **`CS 22.1517`** y **`CS 22.1545(b)-(c)`** (aunque en muchos modelos coincidan numéricamente).

**Impacto:** El alumno memoriza una cita reglamentaria incorrecta (reforzada además en una tarjeta Anki etiquetada como `Normativa`) y confunde $V_A$ con $V_{RA}$.

**Evidencia:** EASA *Easy Access Rules for Sailplanes* (nov. 2022, `recursos/fuentes/easa/easa-easy-access-rules-sailplanes-2022-11.pdf`):
- `CS 22.1505` (p. 261): *«(a) All flight speeds must be stated in terms of air-speed indicator readings (IAS). (b) The never exceed speed, VNE, must not exceed 0.90 times the maximum speed demonstrated in flight tests (VDF).»*
- `CS 22.1507` (p. 261): *«Manoeuvring speed... VA»*; `CS 22.1517` (p. 262): *«Rough air speed... VRA»*.
- `CS 22.1545(a)` (p. 265): *«For VNE, a radial red line. If VNE varies with altitude, there must be a means to indicate to the pilot the appropriate limitations throughout the operating altitude range. (See AMC 22.1545(a))»*.
- `AMC 22.1545(a)` (p. 266): *«A placard located close to, or suitable markings on the face of, the airspeed indicator, giving reductions of VNE with altitude, are acceptable means of compliance with the second sentence of this paragraph.»* Consulta: `2026-12-11`.

**Propuesta:** Sustituir en `cap02:72` por: *«Las limitaciones de velocidad de tu planeador ($V_{NE}$, velocidad de nunca exceder; $V_A$, velocidad de maniobra; $V_{RA}$, velocidad máxima en aire turbulento) figuran en el **manual de vuelo aprobado (AFM)** y derivan de la especificación de certificación europea **CS-22** (`CS 22.1505`, `22.1507` y `22.1517`). Atención al volar alto: el **flutter** depende de la TAS, por lo que la $V_{NE}$ **indicada** suele reducirse con la altitud. Cuando $V_{NE}$ varía con la altitud, **`CS 22.1545(a)`** exige un medio para indicarlo al piloto en todo el rango de altitudes operativas (una placa junto al anemómetro o marcas en su esfera, según `AMC 22.1545(a)`).»*

**Derivados afectados:** Anki (`tools/anki/mazos/07-planificacion-rendimiento/cap02.yml:55-65`), edición inglesa (`en/07-flight-performance-planning/cap02-speed-polar-of-sailplanes-or-cruising-speed.qmd:77`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-07.md`.

---

#### [NOR-02] Plazos del FPL («30 min en aeródromo controlado no H24»), supuesto de `12 NM` y omisión del plazo de `10 min` en AFIL no concuerdan con `AIP-España, ENR 1.10`

**Categoría:** normativa  
**Dimensiones afectadas:** normativa, coherencia  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `07-planificacion-rendimiento/cap04-plan-de-vuelo-icao.qmd:23,27,50,74`

> `cap04:23`: * **Sobre el mar**: en España, para vuelos que se alejen más de 12 millas náuticas de la costa (supuesto nacional; consulta el valor vigente en el AIP-España, ENR 1.10).  
> `cap04:27`: Los plazos de presentación (AIP-España, ENR 1.10) dependen de qué pidas y desde dónde salgas. Si solicitas **servicio de control de tránsito aéreo**, presenta el FPL al menos **60 minutos antes** de la hora estimada de fuera de calzos (EOBT); desde un aeródromo controlado que no opere H24, el mínimo se reduce a **30 minutos**. Si despegas de un **aeródromo no controlado** y solo solicitas servicio de información y alerta, basta con presentarlo **antes de la salida**. En vuelo (**AFIL**), debe transmitirse con antelación suficiente para que la dependencia ATS lo reciba antes de entrar en espacio aéreo controlado.  
> `cap04:50`: 4. Recuerda el plazo: el AFIL debe transmitirse **con antelación suficiente** para que la dependencia lo reciba antes de que entres en espacio aéreo controlado.

**Problema:** Al cotejar el texto con el `AIP España ENR 1.10` vigente (`AIRAC AMDT 11/26`, WEF `26-11-2026`), `SERA.4001(d)` y el `Real Decreto 1180/2018` se constatan cuatro discrepancias normativas directas:
1. **La reducción a «30 minutos desde un aeródromo controlado que no opere H24» NO existe en `AIP España ENR 1.10` ni en `RD 1180/2018`:** `ENR 1.10-2` y `ENR 1.10-13` (*TIEMPO DE PRESENTACIÓN*) transcriben `SERA.4001(d)`: el plazo general es **al menos 60 minutos antes** de la salida/EOBT (3 horas si sujeto a ATFM; máximo `120 horas` antes, con `DOF/` si excede `24 h`). No existe excepción de `30 minutos` para aeródromos controlados no H24 en el AIP vigente (los `30 minutos` que aparecen en `ENR 1.10-28` y `1.10-32` corresponden a demoras `DLA` en vuelos VFR controlados / IFR con slot y a planes de reemplazo `RFP`, no al plazo inicial de presentación del FPL).
2. **Omisión del plazo reglamentario de `10 minutos` en AFIL (`cap04:27,50`):** Tanto `SERA.4001(d)(4)` como `AIP España ENR 1.10-2` y `1.10-13` fijan un mínimo numérico expreso: **al menos 10 minutos antes** de la hora estimada de llegada al punto previsto de entrada en un área de control o con servicio de asesoramiento, o al punto de cruce de una aerovía. Dejarlo en un vago *«con antelación suficiente»* omite una cifra clásica de examen (que el propio Libro 4, `cap02`, sí cita correctamente).
3. **Omisión de los vuelos transfronterizos en la regla de 60 minutos (`cap04:27`):** El recuadro asocia los `60 minutos` solo a solicitar servicio de control, omitiendo que `SERA.4001(d)(3)` y `ENR 1.10-13` exigen igualmente **al menos 60 minutos** para **cualquier vuelo que vaya a atravesar fronteras internacionales**, incluso si opera fuera de espacio controlado.
4. **«Más de 12 millas náuticas de la costa» no figura en `AIP España ENR 1.10` (`cap04:23`), y se omiten las FPMZ vigentes:** Las `12 NM` corresponden al límite del mar territorial (salida del espacio aéreo soberano español hacia espacio aéreo sobre aguas internacionales, criterio heredado del RCA pre-SERA), pero el `AIP España ENR 1.10` vigente (`AMDT 11/26`) no contiene ninguna mención a «12 millas» ni «costa»; en cambio sí designa en `ENR 1.10-2/3` las **Zonas de Presentación Obligatoria de Plan de Vuelo (FPMZ)** españolas conforme a la Resolución de AESA de 22-12-2020 (entre ellas FIZ Huesca, Burgos, Córdoba, Andorra-La Seu, La Gomera, El Hierro, Son Bonet y Algeciras), muy relevantes para planeadores en España.

**Impacto:** El alumno memoriza un plazo inexistente en el AIP vigente (`30 minutos` en aeródromos no H24, reforzado por la tarjeta Anki `plazos-de-presentacion-fpl`), desconoce el mínimo examinable de `10 minutos` para AFIL y de `60 minutos` para vuelos transfronterizos, e ignora las FPMZ españolas.

**Evidencia:**
- `AIP España ENR 1.10` (`AIRAC AMDT 11/26`, WEF `26-11-2026`, `recursos/fuentes/aip/aip-espana-ENR_1_10_es.pdf`), pp. `ENR 1.10-2` y `1.10-13`: *«Se presentará un plan de vuelo para cualquier vuelo que vaya a volar a través de fronteras internacionales o al que haya de suministrarse servicio de control o de asesoramiento de tránsito aéreo [...] al menos sesenta minutos antes de la salida [...] o, si se presenta durante el vuelo, en un momento en el que se garantice la recepción del mismo por parte de la dependencia de ATS adecuada, al menos diez minutos antes de la hora estimada de llegada de la aeronave: al punto previsto de entrada en un área de control o en un área con servicio de asesoramiento, o al punto de cruce con una aerovía...»*; pp. `ENR 1.10-2/3`: tabla de FPMZ.
- `Reglamento de Ejecución (UE) n.º 923/2012` — SERA (consolidado `2025-05-01`, `recursos/fuentes/ue/reg-923-2012-sera-consol-2025-05-01.pdf`), `SERA.4001(d)` (p. 31).
- `Real Decreto 1180/2018` (`recursos/fuentes/espana/rd-1180-2018-reglamento-del-aire.pdf`), `Anexo III, Adjunto A.1` (p. 134). Consulta: `2026-12-11`.

**Propuesta:**
- En `cap04:23`, sustituir el supuesto no vigente en `ENR 1.10` por una referencia precisa a las **FPMZ** españolas (`AIP España ENR 1.10`, p. ej. FIZ Huesca, Burgos, Córdoba, Andorra-La Seu, Son Bonet) y aclarar que alejarse más allá del mar territorial (`12 NM`) supone entrar en espacio aéreo sobre aguas internacionales (fuera de soberanía nacional), donde procede confirmar requisitos en el AIP/FIR aplicable.
- En `cap04:27`, eliminar la excepción inexistente de los `30 minutos` para aeródromos no H24 y redactar con exactitud según `SERA.4001(d)` y `AIP España ENR 1.10-13`: **al menos 60 minutos antes** de la salida/EOBT para cualquier vuelo con servicio de control/asesoramiento o que cruce fronteras internacionales (máximo `120 h` antes, con `DOF/` si > `24 h`); antes de la salida si solo se solicita FIS/ALRS desde un aeródromo no controlado; y en vuelo (**AFIL**), **al menos 10 minutos antes** de entrar en un área de control o cruzar una aerovía (`cap04:27,50`).

**Derivados afectados:** Anki (`tools/anki/mazos/07-planificacion-rendimiento/cap04.yml:25-37`), resumen (`cap04:74,76`), edición inglesa (`en/07-flight-performance-planning/cap04-icao-flight-plan.qmd:28,32,55`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-07.md`.

---

#### [NOR-03] Redacción engañosa sobre el cierre del plan de vuelo («tienes 30 minutos») frente al aviso inmediato de `SERA.4020`

**Categoría:** normativa  
**Dimensiones afectadas:** normativa, pedagogía  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `07-planificacion-rendimiento/cap04-plan-de-vuelo-icao.qmd:64-65`

> `cap04:65`: * **Plazos**: tienes 30 minutos desde la hora estimada de llegada antes de que empiecen a preocuparse. Si aterrizas en un campo sin cobertura, intenta avisar a alguien del club o busca un teléfono cuanto antes.

**Problema:** Decir al piloto *«tienes 30 minutos desde la hora estimada de llegada»* confunde la **obligación legal del piloto** con el **umbral interno ATS para activar la fase de incertidumbre (`INCERFA`)**:
- `SERA.4020(a)` y `(c)` (y `AIP España ENR 1.10-12/13`) obligan a dar aviso de llegada **«tan pronto como sea posible después del aterrizaje»** / **«lo antes posible después de aterrizar, y por los medios más rápidos de que se disponga»** —no conceden un margen de 30 minutos—.
- Cuando se sabe que no habrá comunicaciones adecuadas en tierra, `SERA.4020(d)` prevé transmitir un mensaje similar al informe de llegada **inmediatamente antes de aterrizar** por radio al FIC/estación ATS correspondiente.
- Los **30 minutos** tras la última ETA (`ATS.TR.405(a)(1)(ii)`) son el plazo tras el cual los servicios ATS declaran la **fase de incertidumbre (INCERFA)** y notifican al ARCC. Si un piloto aterriza retrasado respecto a su ETA original y se confía pensando que «tiene 30 minutos», el dispositivo SAR puede dispararse de inmediato. Además, el capítulo no menciona ni los **5 datos obligatorios** del informe de llegada (`SERA.4020(e)`) ni que en aeródromo con ATS no hace falta transmitirlo si la comunicación o señales visuales confirman que el aterrizaje fue observado (`SERA.4020(a)(1)`).

**Impacto:** El alumno puede fallar preguntas de examen sobre `SERA.4020` y adoptar una conducta relajada tras aterrizar fuera de campo que desencadene una falsa alarma SAR.

**Evidencia:**
- `Reglamento de Ejecución (UE) n.º 923/2012` — SERA (consolidado `2025-05-01`, `recursos/fuentes/ue/reg-923-2012-sera-consol-2025-05-01.pdf`), `SERA.4020(a)-(e)` (p. 35): *«lo antes posible después de aterrizar, y por los medios más rápidos de que se disponga»*.
- `Reglamento de Ejecución (UE) 2017/373` (consolidado `2026-10-04`, `recursos/fuentes/ue/reg-2017-373-ats-ais-met-consol-2026-10-04.pdf`), `ATS.TR.405(a)(1)(ii)`: *«Fase de incertidumbre [...] una aeronave no ha llegado 30 minutos después de la última hora prevista de llegada, notificada o estimada por las dependencias de los servicios de tránsito aéreo, según cual sea posterior.»*
- `AIP España ENR 1.10-12/13` (`AIRAC AMDT 11/26`, WEF `26-11-2026`). Consulta: `2026-12-11`.

**Propuesta:** Reescribir `cap04:65`: *«**Cuándo cerrar (`SERA.4020`)**: **lo antes posible después de aterrizar**, por el medio más rápido disponible (y si sabes que en el destino no habrá comunicaciones, incluso por radio justo antes de aterrizar, `SERA.4020 d)`). No existe un plazo de cortesía: pasados **30 minutos** desde la última hora estimada de llegada sin noticias, los servicios ATS declaran la fase de incertidumbre (`INCERFA`, `ATS.TR.405`) y alertan al centro de salvamento.»* Añadir en una línea los 5 datos del aviso de llegada (`SERA.4020(e)`): identificación, salida, destino (si se aterrizó en otro sitio), lugar de llegada y hora de llegada.

**Derivados afectados:** edición inglesa (`en/07-flight-performance-planning/cap04-icao-flight-plan.qmd:70`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-07.md`.

---

#### [PED-01] Ejercicio 2 («Planeo final con viento») desplazado a `cap01` con prerrequisitos ausentes y conclusión numérica falsa sobre el margen

**Categoría:** pedagógica  
**Dimensiones afectadas:** pedagogía, técnica  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `07-planificacion-rendimiento/cap01-masa-y-centro-de-gravedad.qmd:118,166-218`

> `cap01:118`: Aquí tienes un ejercicio de centrado y otro de planeo final, resueltos paso a paso. Intenta hacerlos tú antes de leer la solución.  
> `cap01:167-169`: **Ejercicio 2 — Planeo final con viento.** Estás a 1.200 m sobre el terreno, a 18 km del aeródromo. Tu planeador tiene una fineza de 30 en aire en calma, pero soplan 20 km/h de viento de cara y vuelas el planeo a 100 km/h. ¿Llegas con la altura de seguridad de 300 m?  
> `cap01:209`: Llegarías justo con 200 m. Momento de subir una térmica más antes de comprometerte con el planeo final: el margen se ha comido dos tercios sin que tú hayas hecho nada.

**Problema:** El ejercicio combina un fallo claro de arquitectura pedagógica con un error aritmético-conceptual en su conclusión:
1. **Prerrequisitos ocultos y ubicación desplazada:** El Ejercicio 2 está al final de `cap01` (*Masa y centro de gravedad*), pero emplea **fineza (`L/D`)**, **viento de cara**, **`GS`**, **`TAS`**, **altura de seguridad de `300 m`** y **cono de alcance**, conceptos que **no se explican hasta `cap02` y `cap05`** —mientras que `cap02`, que es donde pertenece este cálculo, no tiene ni un solo ejercicio resuelto—.
2. **Conclusión aritmética falsa y peligrosa sobre el margen (`cap01:209`):** Con `20 km/h` de viento de cara, la llegada es a `450 m`, es decir, `150 m` de margen por encima de la altura de seguridad de `300 m` (`cap01:197`). Al subir el viento a `40 km/h`, la altura de llegada cae a **`200 m`**: eso **no** es «comerse dos tercios del margen», sino **consumir el 100 % del margen extra de `150 m` e invadir además `100 m` (un tercio) de la altura de seguridad de `300 m`** (`margen = 200 - 300 = -100 m`: **no llegas** con la altura de seguridad). Además, el enunciado debería explicitar el supuesto simplificador de que `L/D = 30` se mantiene constante a `100 km/h` (sin acelerar contra el viento de cara de `40 km/h`, como luego enseña `cap02:51`).

**Impacto:** Un alumno que estudia el libro en orden se encuentra en `cap01` con símbolos (`L/D`, `GS`, `TAS`) no presentados aún, pierde la ocasión de practicar cálculos al terminar `cap02` y lee una conclusión aritméticamente equivocada que suaviza llegar `100 m` por debajo de la altura de seguridad.

**Evidencia:** Recálculo independiente: con $W = 20\ \mathrm{km/h}$, $GS = 80\ \mathrm{km/h}$, $(L/D)_{\text{ef}} = 24$, $h = 750\ \mathrm{m}$, llegada $= 450\ \mathrm{m}$ (margen sobre `300 m`: `+150 m`); con $W = 40\ \mathrm{km/h}$, $GS = 60\ \mathrm{km/h}$, $(L/D)_{\text{ef}} = 18$, $h = 1.000\ \mathrm{m}$, llegada $= 200\ \mathrm{m}$ (margen sobre `300 m`: **`−100 m`**, caída total de `250 m`). Consulta: `2026-12-11`.

**Propuesta:**
- Mover el **Ejercicio 2 — Planeo final con viento** al final de `cap02` (donde se introducen fineza, viento, TAS y altura de seguridad) y actualizar `cap01:118` (dejando el Ejercicio 1 en `cap01`, o añadiendo en su lugar un segundo ejercicio propio de `cap01`, p. ej. calcular los kilos de lastre de cabina necesarios para el piloto de `60 kg`).
- Corregir `cap01:209` a: *«Llegarías a 200 m: **100 m por debajo** de la altura de seguridad de 300 m. No solo ha desaparecido todo el margen extra de 150 m, sino que ya invades la altura de circuito. Momento de subir una térmica más antes de comprometerte con el planeo final (suponiendo además que mantienes 100 km/h sin optimizar velocidad frente al viento).»*

**Derivados afectados:** `cap01:118`, `cap02` (destino), edición inglesa (`en/07-flight-performance-planning/cap01-mass-and-balance.qmd:123,171-223`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-07.md`.

---

### Media

#### [TEC-04] Imprecisiones aerodinámicas sobre MTOW/turbulencia, omisión de la masa máxima de partes no sustentadoras y simplificación de centro de presiones

**Categoría:** técnica  
**Dimensiones afectadas:** técnica, syllabus, pedagogía  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `07-planificacion-rendimiento/cap01-masa-y-centro-de-gravedad.qmd:16,93,226`

> `cap01:16`: El centro de gravedad es el punto donde se concentra todo el peso del planeador. De su posición respecto al centro de presiones depende la estabilidad longitudinal: dónde esté el CG decide cómo responde el avión a la palanca.  
> `cap01:93`: Y por encima del MTOW los márgenes desaparecen: el planeador sufre más con la turbulencia fuerte y los límites de factor de carga se alcanzan mucho antes, con el consiguiente riesgo de fatiga o de fallo estructural.  
> `cap01:226`: * **Peso máximo (MTOW)**: un planeador sobrecargado necesita más pista para despegar, tiene una velocidad de pérdida mayor y sufre más fatiga estructural con menos Gs.

**Problema:** Tres imprecisiones físicas y de certificación en `cap01`:
1. **Factor de carga por ráfaga vs. carga estructural límite (`cap01:93,226`):** Al aumentar la carga alar $W/S$, el incremento de factor de carga inducido por una ráfaga vertical ($\Delta n \propto 1/(W/S)$) en realidad **disminuye**; lo que sucede al sobrepasar el MTOW es que, como la fuerza estructural que soportan las alas y herrajes es $F = n \cdot W$, la **carga estructural límite** ($n_{\text{lim}} \cdot \mathrm{MTOW}$) se alcanza con un factor de carga $n$ **inferior** al certificado ($n_{\max} = n_{\text{lim}} \cdot \mathrm{MTOW}/W$). Explicar que «sufre más con la turbulencia» sin distinguir carga total ($n \cdot W$) de factor de carga por ráfaga ($\Delta n$) induce confusión frente al comportamiento real de un velero lastrado en turbulencia.
2. **Omisión de la masa máxima de partes no sustentadoras (`CS 22.1519(b)`, `CS 22.1583(b)(1)`):** En un planeador con lastre de agua en las alas, el peso del agua se distribuye *a lo largo de la envergadura donde se genera la sustentación*, aliviando el momento flector en el encastre, mientras que sobrecargar las **partes no sustentadoras** (fuselaje, cabina, piloto, equipos, cola) aumenta directamente el momento flector de raíz. Por eso CS-22 exige publicar **dos** límites de masa: el MTOW (con y sin agua) y la **masa máxima de partes no sustentadoras**.
3. **Centro de presiones vs. punto neutro (`cap01:16`):** La estabilidad longitudinal estática depende de la posición del CG respecto al **punto neutro** (que combina el centro aerodinámico del ala y la contribución estabilizadora de la cola), no simplemente respecto al centro de presiones del perfil (que se desplaza con el ángulo de ataque). Aunque la referencia al centro de presiones se usa a menudo como simplificación introductoria, conviene matizarla para alinear con el Libro 5 (`cap03`).

**Impacto:** El alumno puede fallar preguntas SPL sobre masa máxima de partes no sustentadoras (clásico de planeadores con lastre) y mezclar factor de carga de ráfaga con carga estructural absoluta.

**Evidencia:** EASA *Easy Access Rules for Sailplanes* (`recursos/fuentes/easa/easa-easy-access-rules-sailplanes-2022-11.pdf`), `CS 22.1519(a)-(b)` (p. 262) y `CS 22.1583(b)(1)` (p. 303): *«the maximum weight and the maximum weight of non-lifting parts. If the sailplane is equipped for expendable waterballast, the maximum weight with and without waterballast must be furnished.»* Consulta: `2026-12-11`.

**Propuesta:** En `cap01:93`, precisar que superar el MTOW reduce el factor de carga admisible porque la carga estructural real es $n \cdot W$ (alcanzando el límite estructural con menos $g$), añadir un breve párrafo sobre la **masa máxima de partes no sustentadoras** (`CS 22.1583(b)(1)`) y explicar por qué el agua en las alas alivia la raíz alar frente al exceso de peso en cabina; y en `cap01:16` referirse al *centro aerodinámico / punto neutro* (o señalar el carácter simplificado).

**Derivados afectados:** resumen (`cap01:226`), Anki (`tools/anki/mazos/07-planificacion-rendimiento/cap01.yml:37-42`), banco de examen (`examenes/lecciones/07-planificacion-leccion-01.md:232,249`), edición inglesa (`en/07-flight-performance-planning/cap01-mass-and-balance.qmd:21,98,231`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-07.md`.

---

#### [TEC-05] Geometría del cono de alcance («cono invertido» y «elipse desplazada»), velocidad óptima con viento de cola y distinción entre MacCready y efecto del viento

**Categoría:** técnica  
**Dimensiones afectadas:** técnica, pedagogía  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `07-planificacion-rendimiento/cap02-polar-de-velocidades-de-planeadores-o-velocidad-de-crucero.qmd:45,51-53,81,93`; `07-planificacion-rendimiento/cap05-monitoreo-del-vuelo-y-replanificacion-en-vuelo.qmd:17,19`

> `cap02:52`: * **Viento de cola**: un regalo de la naturaleza. Vuela a la velocidad de máximo planeo, o un poco menos, y deja que el viento te empuje.  
> `cap02:81`: * **El cono de alcance**: imagina un cono invertido que baja de tu planeador hasta el suelo. Lo que quede fuera de ese círculo es inalcanzable. Con viento de cara, el círculo se convierte en una elipse desplazada; tenlo siempre presente.  
> `cap02:93`: Con viento de cola, vuela a máximo planeo y déjate empujar.  
> `cap05:17,19`: Imagina que de tu planeador baja un cono invertido hasta el suelo. [...] Con viento de cara fuerte se deforma en una elipse que se encoge por delante y se estira por detrás.

**Problema:** Se agrupan tres imprecisiones geométricas y de teoría de rendimiento de planeo:
1. **«Cono invertido» contradice el texto y `07-cap05-cono-alcance.png` (`cap02:81`, `cap05:17`):** Un cono con vértice en el planeador que baja y se ensancha hasta el suelo (como dibuja correctamente `07-cap05-cono-alcance.png`) es un **cono normal (recto)**, no invertido. El *cono invertido* en vuelo a vela tiene el vértice apoyado en el **aeródromo** y se abre hacia arriba con la altitud.
2. **«Elipse desplazada» con viento (`cap02:81`, `cap05:19`):** A velocidad aire constante (p. ej. mejor planeo), la huella sobre el suelo con viento horizontal constante $\vec{W}$ es un **círculo desplazado** a sotavento (radio $V \cdot t$, centro desplazado $\vec{W} \cdot t$), no una elipse. Si el piloto optimiza la velocidad en cada dirección (acelerando contra el viento y frenando con cola), la envolvente pasa a ser un **óvalo asimétrico (ovoide)** comprimido a barlovento y alargado a sotavento (tampoco una elipse simétrica).
3. **Velocidad óptima con viento de cola y separación entre MacCready y viento (`cap02:45,51-53,93`):**
   - Para maximizar **alcance** ($MC = 0$) con **viento de cola**, la tangente a la polar parte a la izquierda del origen y toca la curva **siempre por debajo** de la velocidad de máximo planeo (entre mínimo descenso y máximo planeo, acercándose al mínimo descenso cuanto mayor sea la cola, para permanecer más tiempo empujado por el viento). En `cap02:93` (post-it) y Anki (`cap02.yml:46`) desaparece el matiz *«o un poco menos»* de `cap02:52`.
   - Más importante aún: el capítulo no advierte al alumno de la **distinción fundamental de la teoría MacCready** (Reichmann): al optimizar la **velocidad media de crucero entre térmicas**, el ajuste del anillo MacCready **no depende del viento horizontal** (sólo de la trepada esperada y del movimiento vertical de la masa de aire), porque el viento afecta por igual mientras planeas y mientras espiraleas; la corrección por viento de cara/cola (`+½ viento` de cara, menos velocidad de cola) se aplica cuando buscas **máximo alcance** (p. ej. planeo final o cruzar un tramo sin térmicas, $MC = 0$).

**Impacto:** El alumno confunde la geometría real del cono de alcance, pierde la razón física de reducir velocidad con viento de cola y puede caer en el error clásico de examen de creer que el viento de cara obliga a subir el anillo MacCready en crucero entre térmicas.

**Evidencia:** Geometría vectorial ($\vec{r}(\theta) = \vec{W}t + Vt(\cos\theta,\sin\theta)$); Helmut Reichmann, *Vuelo sin motor: técnicas avanzadas* (Paraninfo, 1992, teoría MacCready y efecto del viento en crucero vs. alcance); `FAA-H-8083-13B` (2024, cap. 5, *Speed-to-fly* y *Effect of Wind on Glide Ratio*). Consulta: `2026-12-11`.

**Propuesta:**
- En `cap02:81` y `cap05:17,19`: escribir *«un cono que baja de tu planeador hasta el suelo»* (o *«un cono invertido que nace en el aeródromo»* si se adopta el enfoque centrado en el campo) y describir la huella con viento como *«un círculo desplazado a favor del viento (o un óvalo acortado contra el viento y alargado a favor al adaptar la velocidad)»*.
- En `cap02:45,52,93`: añadir una nota clara distinguiendo **velocidad MacCready entre térmicas** (independiente del viento horizontal) de **velocidad de máximo alcance** (más rápida contra viento de cara y **más lenta** —entre mínimo descenso y mejor planeo— con viento de cola) y restaurar ese matiz en el post-it y Anki.

**Derivados afectados:** resumen (`cap02:93`), Anki (`tools/anki/mazos/07-planificacion-rendimiento/cap02.yml:40-47`), edición inglesa (`en/07-flight-performance-planning/cap02:57,86,98`, `cap05:22,24`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-07.md`.

---

#### [NOR-04] Matices normativos y deportivos en `cap03` y `cap04` (Part-SAO, FAI SC3 vs. OLC, Clase E, Sevilla Información y TMG en Doc 8643)

**Categoría:** normativa  
**Dimensiones afectadas:** normativa, coherencia, técnica  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `07-planificacion-rendimiento/cap03-planificacion-de-vuelo-y-definicion-de-tareas.qmd:37,39,45,78,100`; `07-planificacion-rendimiento/cap04-plan-de-vuelo-icao.qmd:20,47,58,74`; `07-planificacion-rendimiento/glosario.qmd:24`

> `cap03:37,39`: el **triángulo**, uno con dos o tres, volados en el orden declarado. `[https://www.fai.org/sites/default/files/sc3_2024.pdf]`  
> `cap03:45`: Sus reglas explican además el criterio que convierte un triángulo cualquiera en un **triángulo FAI**: el lado más corto no puede bajar del **28 %** de la distancia total, ni del **25 %** a partir de 500 km.  
> `cap03:78,100`: El Reglamento (UE) 2018/1976 (**Part-SAO**)... `cap03:100`: el Part-SAO (SAO.IDE.125) exige ELT o PLB...  
> `cap04:20`: Atención al matiz de la clase E: es espacio controlado, pero al VFR no se le presta allí servicio de control, así que no necesita plan de vuelo, ni radio, ni autorización (SERA.4001 b)).  
> `cap04:47`: en España, **Madrid Información**, **Barcelona Información** o **Canarias Información**  
> `cap04:58`: Si vuelas un motovelero de turismo (TMG) y haces la navegación a motor, las reglas cambian: a efectos del plan de vuelo eres una aeronave propulsada normal.

**Problema:** Se agrupan cinco imprecisiones normativas o deportivas de alcance acotado:
1. **Título del reglamento y fuerza de `AMC1 SAO.IDE.125` (`cap03:78,100`):** Falta «**de Ejecución**» en *Reglamento de Ejecución (UE) 2018/1976* (misma errata detectada en Libro 06). Además, `cap03:100` (post-it) atribuye la exigencia específica de ELT/PLB directamente a `SAO.IDE.125`, borrando la distinción de `cap03:78` entre la norma vinculante (`SAO.IDE.125`: equipo adecuado al área) y su medio aceptable no único (`AMC1 SAO.IDE.125`).
2. **Edición FAI SC3 y umbral `500 km` (OLC) vs. `750 km` (FAI) (`cap03:37,39,45`):** `cap03:39` enlaza a `sc3_2024.pdf` mientras `bibliografia.qmd:70-71` cita la edición **2025** (`sc3_2025.pdf`). Además, `cap03:45` cita el umbral de **`500 km`** propio de las reglas del **OLC** (y omite el tope superior del **`45 %`** para el lado más largo), sin advertir que en el **Sporting Code Section 3 de la FAI** (insignias y récords oficiales, §3.1.8) el paso de `≥ 28 %` a `25 %–45 %` se produce a partir de **`750 km`**, no de `500 km`. En `cap03:37`, conviene aclarar en una línea por qué el triángulo tiene «dos o tres» puntos de viraje declarados (dos si salida/llegada coinciden con un vértice; tres si están en un lado o fuera de los vértices).
3. **Excepciones omitidas en espacio aéreo de clase E y clase B en España (`cap04:20,74`, `glosario.qmd:24`):** Decir de forma absoluta que en clase E el VFR *«no necesita plan de vuelo, ni radio, ni autorización»* omite las excepciones cuando existe **RMZ**, **TMZ**, **FPMZ** (`SERA.4001(b)(3)-(4)`, `SERA.6005`) o vuelo transfronterizo/nocturno. Además, conviene aclarar que España no aplica clase B (`AIP España ENR 1.4`).
4. **Omisión de Sevilla Información (`cap04:47`):** España tiene tres FIR (Madrid, Barcelona y Canarias), pero `AIP España GEN 3.3-3` establece que el **Centro de Control Regional de Sevilla** actúa como delegado de Madrid ACC en la provisión de FIS, alerta y control al sur del paralelo `39°00'N` (**Sevilla Información**), frecuencia clave para planeadores en el sur peninsular.
5. **Designador de tipo de TMG en la casilla 9 (`cap04:58`):** Al explicar los TMG, conviene precisar que en la casilla 9 los TMG con designador propio en el **Doc 8643 de OACI** (p. ej. `SF25`, `G109`, `DIMO`) usan ese designador + `/L`, reservando `GLID/L` para planeadores (o modelos sin designador asignado).

**Impacto:** Trazabilidad imperfecta entre texto, bibliografía y normativa española/FAI, y pequeños puntos ciegos operativos para vuelos en Andalucía, vuelos en TMG o declaración de triángulos FAI oficiales entre `500` y `750 km`.

**Evidencia:**
- `Reglamento de Ejecución (UE) 2018/1976` y `AMC1 SAO.IDE.125` (`recursos/fuentes/easa/easa-easy-access-rules-sailplanes-2022-11.pdf`, p. 52).
- `AIP España GEN 3.3-3` (`AMDT 411/26`, WEF `01-10-2026`, `recursos/fuentes/aip/aip-espana-GEN_3_3_es.pdf`): delegación de Madrid ACC a Sevilla al sur de `39°00'N`; `AIP España ENR 1.4` y `SERA.6001` / `SERA.6005`.
- FAI *Sporting Code Section 3* (`§1.4.2`, `§3.1.8`: `≥ 28 %` por debajo de `750 km`; `25 %–45 %` desde `750 km`) frente a reglas OLC (`500 km`).
- OACI Doc 8643 (`SF25`, `G109`, `DIMO` vs. `GLID`). Consulta: `2026-12-11`.

**Propuesta:** Aplicar los cinco ajustes breves en `cap03:37,39,45,78,100`, `cap04:20,47,58,74` y `glosario.qmd:24`.

**Derivados afectados:** resumen (`cap03:100`, `cap04:74`), `glosario.qmd:24`, Anki (`cap04.yml:22,66`), edición inglesa (`en/07-flight-performance-planning/cap03`, `cap04`, `glossary.qmd`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-07.md`.

---

#### [SYL-01] Lagunas parciales de cobertura del syllabus oficial `AMC1 SFCL.130` (`7.1`–`7.5`) y ausencia del formato de examen en el apéndice

**Categoría:** syllabus  
**Dimensiones afectadas:** syllabus, pedagogía  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `07-planificacion-rendimiento/cap01`…`cap05`, `apendice-syllabus-oficial-easa---planificacion-y-rendimiento-de-vuelo.qmd:1-19`

**Problema:** Los cinco epígrafes de `AMC1 SFCL.130` (Subject 7, *Flight performance and planning*) están mapeados 1 a 1 con los cinco capítulos del libro, pero un contraste detallado con Part-SAO, CS-22 y las habilidades prácticas esperadas en un manual teórico SPL revela varias lagunas parciales:
- **7.1 (*Mass and balance*, `cap01`):** Faltan la **masa máxima de partes no sustentadoras** (`CS 22.1519(b)`, `CS 22.1583(b)(1)`), la referencia normativa a **`SAO.POL.100`** (obligación de pesaje inicial y repesado tras modificaciones o reparaciones de efecto desconocido), la clasificación de los tres tipos de lastre de **`CS 22.31`** (fijo, desechable y desmontable de cabina), el centrado en **biplazas** (efecto del asiento delantero vs. trasero y vuelo en solitario, `CS 22.1523`) y una remisión explícita al **CG lateral** (`CS 22.23(a)` / vaciado asimétrico, cubierto en Libro 6 `cap07`).
- **7.2 (*Speed polar of sailplanes or cruising speed*, `cap02`):** Falta enseñar a **leer cuantitativamente la polar** (cálculo de `L/D = V / (3,6 · w)` a cualquier velocidad), explicar la construcción gráfica del **anillo MacCready** (traslación del origen hacia arriba según la trepada esperada), mencionar la degradación real de la polar por **insectos y lluvia** (*bugs/rain*) y el efecto de los **flaps**, e incorporar al menos un **ejercicio resuelto** (trasladando el Ejercicio 2 de `cap01` conforme a `PED-01`).
- **7.3 (*Flight planning and task setting*, `cap03`):** No cita **`SAO.OP.120`** (*Flight preparation*: idoneidad de instalaciones, meteorología y combustible/energía en motoveleros) ni **`SAO.POL.105`** (adecuación del rendimiento y uso de cartas actualizadas). La preparación previa de espacio aéreo/NOTAM/AUP-EAUP y fuentes de planificación es muy somera (`cap03:61`), y falta una nota breve de **planificación de despegue y combustible/energía** para motoveleros (TMG / autolanzables).
- **7.4 (*ICAO flight plan*, `cap04`):** Omite casillas obligatorias del formulario (`7`, `9 WTC`, `10` equipo/vigilancia como `8,33 kHz` y transpondedor, `13` salida/EOBT, `15` nivel `VFR`, `16` Total EET), los **cambios, demoras y cancelación** del plan de vuelo (`CHG`, `DLA` —`30 min` VFR controlado / `60 min` VFR no controlado en `AIP ENR 1.10-28`—, `CNL`) y los **5 elementos del informe de llegada** (`SERA.4020(e)`).
- **7.5 (*Flight monitoring and in-flight re-planning*, `cap05`):** Bien cubierto en los aspectos clave de vuelo a vela; conviene añadir la referencia normativa **`SAO.OP.135`** (*Meteorological conditions*: continuar el vuelo sólo si la información meteorológica más reciente indica que sigue disponible una opción de aterrizaje segura) y una breve nota sobre el control de **combustible/autonomía** en TMG y la vigilancia de activación de espacio aéreo en vuelo.
- **Apéndice de syllabus (`apendice-syllabus-oficial-easa...qmd`):** Omite el formato oficial de examen de **`AMC1 SFCL.135(c)`**: **10 preguntas tipo test, 20 minutos**, `75 %` para aprobar sin penalización (combinable con Principios de vuelo, Procedimientos operativos y Conocimiento general de la aeronave en una prueba conjunta de 40 preguntas / 80 minutos).

**Impacto:** El alumno cubre bien el tronco conceptual, pero puede quedarse corto ante preguntas de examen sobre `SAO.POL.100/105`, `SAO.OP.120/135`, masa de partes no sustentadoras, degradación de la polar por insectos/lluvia, mensajes `DLA/CHG/CNL` o casillas `7/10/13/16` del FPL.

**Evidencia:** EASA *Easy Access Rules for Sailplanes* (nov. 2022, `recursos/fuentes/easa/easa-easy-access-rules-sailplanes-2022-11.pdf`): `AMC1 SFCL.130` (p. 66), `AMC1 SFCL.135(c)` (p. 77), `SAO.OP.120` y `SAO.OP.135` (p. 42), `SAO.POL.100` y `SAO.POL.105` (p. 47), `CS 22.23/25/31/1519/1583`. Consulta: `2026-12-11`.

**Propuesta:** Incorporar breves bloques o viñetas específicos en `cap01`–`cap05` para los subtemas señalados y añadir el formato oficial de examen de `AMC1 SFCL.135(c)` en el apéndice del syllabus.

**Derivados afectados:** `apendice-syllabus-oficial-easa---planificacion-y-rendimiento-de-vuelo.qmd`, `en/07-flight-performance-planning/`.

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-07.md`.

---

#### [COH-01] Incoherencias cuerpo–post-it–Anki (`300 m` vs. `200 m`, regresión «avioneta», `V_NE` en texto plano) y remisiones desajustadas entre libros

**Categoría:** coherencia  
**Dimensiones afectadas:** coherencia, pedagogía  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `07-planificacion-rendimiento/cap02:80,95`, `cap05:88`; `tools/anki/mazos/07-planificacion-rendimiento/cap02.yml:57,62,69,90`, `cap04.yml:72`; `05-principios-vuelo/cap02-mecanica-de-vuelo.qmd:47`; `09-navegacion/cap05-navegacion-en-vuelo.qmd:44`

> `cap02:80`: Fija una altura de llegada (**300 m**, por ejemplo) y trátala como sagrada  
> `cap02:95`: Es mejor llegar a **200 m** sobre el campo y usar los frenos  
> `tools/anki/mazos/07-planificacion-rendimiento/cap04.yml:72`: **Que sigues las reglas de una avioneta: declaras autonomía de combustible real, no solar.**  
> `05-principios-vuelo/cap02-mecanica-de-vuelo.qmd:47`: El cálculo de masa y centrado que hace posible cargar ese lastre se desarrolla en el **Libro 7 — Planificación y Rendimiento de Vuelo**, capítulo 2.  
> `09-navegacion/cap05-navegacion-en-vuelo.qmd:44`: El seguimiento del planeo final, el punto de no retorno y la lectura de la polar pertenecen al rendimiento y se estudian en el **Libro 7 — Planificación y Rendimiento de Vuelo**, capítulo 5.

**Problema:** Se detectan cinco divergencias de coherencia interna y cruzada:
1. **Altura de llegada en planeo final (`300 m` vs. `200 m`):** `cap01:169,197`, `cap02:80`, `cap05:30,40,48,65,89` y `cap05.yml:72` fijan coherentemente **`300 m`** (altura estándar de entrada al circuito); sin embargo, el post-it de `cap02:95`, la tarjeta Anki `planeo-final-con-margen` (`cap02.yml:90`) y el banco de examen local (`07-planificacion-leccion-02.md:378`, `07-planificacion-examen-50.md:969,986`) reducen la referencia a **`200 m`**.
2. **Regresión editorial «avioneta» en Anki (`cap04.yml:72`):** En `1.0-rc.3` (`CHANGELOG-07.md:91-97`) se eliminó *«avioneta»* del resumen de `cap04` (sustituyéndolo por *«avión ligero de aviación general»*), pero la tarjeta viva `tmg-autonomia` (`cap04.yml:72`) nunca se actualizó.
3. **Notación de subíndices en Anki (`cap02.yml:57,62,69`):** Las tarjetas `vne-disminuye-con-altitud` y `donde-estan-las-limitaciones` escriben **`V_NE`** y **`V_A`** con guion bajo literal en lugar de `V<sub>NE</sub>` y `V<sub>A</sub>` (que el renderizador HTML de Anki sí muestra correctamente, frente al `V~NE~` de Quarto).
4. **Dos remisiones entrantes erróneas desde otros libros hacia el Libro 07:**
   - `05-principios-vuelo/cap02-mecanica-de-vuelo.qmd:47` apunta al **capítulo 2** del Libro 7 para el cálculo de masa y centrado, cuando está en el **capítulo 1**.
   - `09-navegacion/cap05-navegacion-en-vuelo.qmd:44` apunta únicamente al **capítulo 5** del Libro 7 para *«el seguimiento del planeo final, el punto de no retorno y la lectura de la polar»*, cuando la lectura de la polar está en el **capítulo 2**.
5. **Remisión saliente imprecisa en `cap05:88`:** En el post-it de `cap05:88`, se remite al **Libro 2, capítulo 4** para hipoxia, deshidratación y fatiga; en el Libro 2, hipoxia y TUC están efectivamente en `cap04` (*Uso de oxígeno*), pero **deshidratación y fatiga** se desarrollan en **`cap02`** (*Fisiología aeronáutica básica y mantenimiento de salud*).

**Impacto:** El alumno recibe cifras contradictorias sobre la altura de seguridad (`200 m` vs. `300 m`) al repasar con Anki o los exámenes, y las remisiones cruzadas erróneas en los Libros 05 y 09 llevan a capítulos equivocados.

**Evidencia:** Cotejo directo en `07-planificacion-rendimiento/`, `tools/anki/mazos/07-planificacion-rendimiento/`, `02-factores-humanos/`, `05-principios-vuelo/`, `09-navegacion/` y `examenes/`. Consulta: `2026-12-11`.

**Propuesta:** Unificar la referencia de planeo final en **`300 m`** (o explicar explícitamente en `cap02:95` que `200 m` es el suelo de seguridad mínimo absoluto y `300 m` la altura planificada de entrada en circuito); actualizar `cap04.yml:72` («avión ligero de aviación general») y `cap02.yml:57,62,69` (`V<sub>NE</sub>`, `V<sub>A</sub>`); precisar `cap05:88` («capítulos 2 y 4» del Libro 2); y anotar la corrección en la fase de derivados de `05-principios-vuelo/cap02:47` (→ capítulo 1) y `09-navegacion/cap05:44` (→ capítulos 2 y 5).

**Derivados afectados:** Anki (`cap02.yml`, `cap04.yml`), banco de examen (`examenes/lecciones/07-planificacion-leccion-02.md`, `examenes/oficial/07-planificacion-examen-50.md`), `05-principios-vuelo/cap02:47`, `09-navegacion/cap05:44`, edición inglesa (`en/07-flight-performance-planning/`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-07.md` (y en los CHANGELOG de los libros 05 y 09 cuando se corrijan sus remisiones).

---

#### [PED-02] Defectos visuales y desajuste cuantitativo en las figuras técnicas restantes (`07-cap05-metodo-tres-puntos.png`, `07-cap02-polar-anotada.png`, `07-cap01-envolvente-centrado.png`)

**Categoría:** pedagógica  
**Dimensiones afectadas:** pedagogía, técnica, coherencia  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `tools/figuras/07_planificacion.py:81-118,187-235`; `07-planificacion-rendimiento/cap01:87`, `cap02:23`, `cap05:46`

**Problema:** La inspección visual directa de las otras figuras técnicas (correctas en concepto general) muestra problemas de legibilidad y un desajuste numérico interno:
1. **`07-cap05-metodo-tres-puntos.png` (`tools/figuras/07_planificacion.py:187-235`, `cap05:46`):**
   - **Solapamiento en el eje X:** las etiquetas `1. al iniciar el planeo final`, `2. en el punto medio` y `3. a 5 km del destino` **pisan directamente** los números `0`, `20` y `35` del eje horizontal.
   - **Desajuste cuantitativo entre la curva y su propia nota:** la gráfica fija `tramo = 40 km` con una caída de `150 m` en los primeros `20 km` (`300 m` en `40 km`), mientras la nota incrustada afirma que representa *«una descendencia continua de 0,5 m/s»*. A `100 km/h` (`27,78 m/s`), `20 km` duran `720 s` y `0,5 m/s` de hundimiento restan **`360 m`**, no `150 m` (perder solo `150 m` en `20 km` con `0,5 m/s` exigiría volar a **`240 km/h`**). Si el tramo ilustrado fuera de `18–20 km` (o la descendencia de `0,25 m/s` a `120 km/h`), gráfica y leyenda serían físicamente consistentes.
2. **`07-cap02-polar-anotada.png` (`cap02:23`):** Las tres líneas discontinuas verticales atraviesan los textos girados `Vi: pérdida`, `Vi: mín. desc.` y `Vi: máx. planeo`, y el rótulo `80` del eje superior colisiona con `Vi: mín. desc.`.
3. **`07-cap01-envolvente-centrado.png` (`tools/figuras/07_planificacion.py:81-118`, `cap01:87`):** El rótulo `con 5 L en la cola` cruza la línea verde vertical `límite atrasado` (`0,38 m`), `piloto 85 kg` toca la flecha discontinua, y el borde superior de la zona sombreada termina en `490 kg` sin etiqueta de MTOW (dando la impresión de un límite no explicado en el capítulo). Además, las tres figuras de `07_planificacion.py` incrustan al pie del PNG un bloque de texto que duplica casi literalmente el pie de figura de Quarto.

**Impacto:** Restan nitidez editorial y, en `07-cap05-metodo-tres-puntos.png`, un lector atento que verifique `0,5 m/s` en `40 km` detecta que los números no cuadran.

**Evidencia:** Inspección visual directa de los tres PNG y recálculo de `tools/figuras/07_planificacion.py:187-235` ($t_{20\text{ km}} = 20000 / 27{,}78 = 720\text{ s}$; $\Delta h = 720 \times 0{,}5 = 360\text{ m}$; para $\Delta h = 150\text{ m}$ con $w = 0{,}5\text{ m/s}$, $t = 300\text{ s} \Rightarrow V = 20000/300 = 66{,}7\text{ m/s} = 240\text{ km/h}$). Consulta: `2026-12-11`.

**Propuesta:** Ajustar en `tools/figuras/07_planificacion.py` el espaciado de etiquetas (desplazar `1.`, `2.`, `3.` por debajo de los ticks o ponerlas arriba dentro del gráfico; alinear `con 5 L en la cola` a la izquierda del límite atrasado; eliminar los subtítulos redundantes incrustados si ya figuran en el pie de Quarto) y cuadrar el tramo de `07-cap05-metodo-tres-puntos.png` (p. ej. tramo de `20 km` a `120 km/h` con descendencia de `0,5 m/s` → `150 m` en el punto medio a `10 km`, o bien `40 km` indicando `0,25 m/s` a `120 km/h`). Limpiar las etiquetas superpuestas de `07-cap02-polar-anotada.png`.

**Derivados afectados:** `tools/figuras/07_planificacion.py`, `en/07-flight-performance-planning/imagenes/`.

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-07.md`.

---

### Baja

#### [ED-01] Accesibilidad (`fig-alt`), fichas de procedencia, ortotipografía y homogeneidad menor

**Categoría:** coherencia  
**Dimensiones afectadas:** coherencia, pedagogía  
**Severidad:** baja  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** varios ficheros de `07-planificacion-rendimiento/`

| Ubicación | Texto / situación actual | Corrección propuesta |
| --- | --- | --- |
| `cap01`–`cap05` (10 de 10 figuras) | Ninguna figura lleva atributo `fig-alt="..."` | Añadir `fig-alt` descriptivo a las 10 figuras para accesibilidad y EPUB. |
| `07-planificacion-rendimiento/prompts/` | Sólo 3 de las 10 figuras tienen ficha `.prompt.md`, con `estado: revision-tecnica` y fechas vacías | Completar las fichas de procedencia al sustituir/validar las figuras (`GUIA_ILUSTRACIONES.md`). |
| `cap01:46` | `**CG = Σ Momentos / Σ Pesos**` en negrita plana | Formatear como ecuación centrada `$$CG = \frac{\sum \text{Momentos}}{\sum \text{Pesos}}$$` en coherencia con `cap01:64,72,78,128`. |
| `cap01:226` | `sufre más fatiga estructural con menos Gs.` | Sustituir el plural anglicista «Gs» por **«G»** o **«g»** (como ya hace `cap01.yml:42`). |
| `cap02:23` | `...tres velocidades clave:  entrada en pérdida; máximo tiempo de vuelo; máximo planeo.` | Eliminar doble espacio tras dos puntos y punto final (para homogeneizar con los otros 9 pies de figura). |
| `cap05:22` y `07-cap05-cono-alcance.png` | `habiendo alcanzado 1000m` (en pie) y `1000 m` / `30 000 m` (en imagen) | Escribir `1.000 m` con punto de millar y espacio duro en el pie (`cap05:22`), coherente con el resto del libro. |
| `apendice-syllabus-oficial-easa---planificacion-y-rendimiento-de-vuelo.qmd:1` | `# Syllabus oficial EASA - planificación y rendimiento de vuelo` | Usar raya y mayúscula: `# Syllabus oficial EASA — Planificación y rendimiento de vuelo`. |
| `cap04:1` y `cap05:1` | `ICAO` (frente a `OACI` en `bibliografia.qmd:38-42`) y `Monitoreo` (frente a `Seguimiento` en español de España) | Mantener si se desea respetar el literal de la traducción del syllabus, pero unificar en el cuerpo `OACI` (con *ICAO* en cursiva o paréntesis en la primera mención) y valorar «seguimiento» en prosa. |
| `bibliografia.qmd:11-12,38` | No lista **AIP España (ENAIRE)** (citado reiteradamente en `cap04`) ni menciona **CS-22** dentro de la entrada de *Easy Access Rules for Sailplanes* | Añadir entrada de **AIP España (ENAIRE)** (`ENR 1.10`, `GEN 3.3`) y mencionar **CS-22** en la entrada de *Easy Access Rules for Sailplanes*. |

**Derivados afectados:** edición inglesa (`en/07-flight-performance-planning/`), `bibliografia.qmd` (si se unifica en la colección).

**Acción editorial al aplicar:** registrar en `[En curso]` de `CHANGELOG-07.md` si se aplica.

---

## Comprobaciones cuantitativas

| Ubicación | Datos y fórmula | Resultado recalculado | Valor publicado | Estado |
| --- | --- | --- | --- | --- |
| `cap01:54-65` | Planeador `265 kg × (+0,55 m)` + Piloto `85 kg × (−0,45 m)`. $CG = \sum M / \sum W$. | `145,75 − 38,25 = +107,50 kg·m`; $107{,}50 / 350 = +0{,}3071\text{ m} \approx +0{,}31\text{ m}$. | `+145,75`, `−38,25`, `+107,50`, `350 kg`, `+0,31 m` | **correcto** |
| `cap01:69-81` | Piloto `60 kg × (−0,45 m)`. $CG = (145{,}75 - 27{,}00) / (265 + 60)$. | `−27,00 kg·m`; $118{,}75 / 325 = +0{,}3654\text{ m} \approx +0{,}37\text{ m}$ (margen real al límite `0,38 m`: `1,46 cm`). | `−27,00`, `118,75 / 325 = +0,37 m` («un centímetro del límite») | **correcto** *(redondeo a 2 decimales)* |
| `cap01:123-163` (`Ejercicio 1`) | `380 × (+0,50) + 80 × (−0,45)`; luego `+5 × (+3,90)` y `+6 × (+3,90)`. | Sin cola: `154,0 / 460 = +0,3348 m` (`+0,335 m`). Con `5 L`: `173,5 / 465 = +0,3731 m` (`+0,373 m`). Con `6 L`: `177,4 / 466 = +0,3807 m` (`+0,381 m`, `0,69 mm` fuera de `0,380 m`). | `+0,335 m`, `+0,373 m`, `+0,381 m` («menos de un milímetro») | **correcto** |
| `cap01:48` (`07-cap01-datum-momento.png`) | Tabla FAA: `669 × 93,7 + 180 × 43,8 + 190 × 74,7`; suma `/ 1039`. | `62.685,3 + 7.884 + 14.193 = 84.762,3 in·lb`; `/ 1.039 = 81,5807 in`. | `62,685`, `7,884`, `14,193`, `84,762`, `+81.58` (en `lb` e `in`) | **aritmética correcta, figura desajustada** *(unidades imperiales y no es diagrama de datum: `TEC-02`)* |
| `cap01:169-209` (`Ejercicio 2`) | $h_0 = 1.200\text{ m}$, $D = 18\text{ km}$, $L/D = 30$, $V = 100\text{ km/h}$; $W = 20$ y $40\text{ km/h}$; altura seguridad `300 m`. | $W=20$: $GS=80$, $(L/D)_{\text{ef}}=24$, $h=750\text{ m}$, llegada `450 m` (`+150 m` sobre `300 m`). $W=40$: $GS=60$, $(L/D)_{\text{ef}}=18$, $h=1.000\text{ m}$, llegada **`200 m`** (**`−100 m`** bajo `300 m`). | Cifras `450 m` (`+150 m`) y `200 m` exactas; texto dice «el margen se ha comido dos tercios» | **parcial / conclusión incorrecta** *(`PED-01`)* |
| `cap02:59,64,67,69` (`IAS` vs. `TAS`) | Regla `2 % / 300 m` vs. ISA exacto ($\sqrt{\rho_0/\rho}$) para `IAS = 100 km/h`. | `1.000 m`: regla `+6,7 %` (`+7 %`), ISA `+5,0 %`; `3.000 m`: regla `+20,0 %` (`120 km/h`), ISA `+16,1 %` (`116,1 km/h`); `4.000 m`: regla `+26,7 %` (`+27 %`), ISA `+22,3 %`. | `+7 %`, `120 km/h` a `3.000 m`, `+27 %` a `4.000 m` | **parcial** *(fiel a la regla lineal, pero sobrestima ISA y `cap02:64`/figura invierten deriva y alcance: `TEC-01`)* |
| `cap02:64` (deriva a `3.000 m`) | Viento cruzado $W_c = 20\text{ km/h}$: $\arcsin(20/\mathrm{TAS})$. | A `100 km/h`: `11,54°`; a `120 km/h`: **`9,59°`** (disminuye). | «tu deriva con viento también es mayor» | **incorrecto** *(`TEC-01`)* |
| `cap02:72` ($V_{NE}$ a `6.000 m`) | $V_{NE,0} = 250\text{ km/h}$ a MSL, constante en TAS en ISA a `6.000 m` ($\sqrt{\rho_0/\rho}=1{,}3627$). | `250 / 1,3627 = 183,5 km/h` IAS (o `~200 km/h` solo si la reducción empieza a `2.000–3.000 m`). | «unos 200 km/h indicados a 6.000 m» | **parcial** *(depende de la altitud de inicio de reducción del AFM: `TEC-01`)* |
| `cap02:37` (`07-cap02-polar-peso.png`) | Escalado $V \propto \sqrt{W}$ desde `365 kg` (`65/90/110 km/h`) a `545` (`×1,222`) y `725 kg` (`×1,409`). | `545 kg`: `79,4 / 110,0 / 134,4 km/h`; `725 kg`: `91,6 / 126,8 / 155,0 km/h` (conversión redondeada de `FAA-H-8083-13B` Fig. 5-9: `800/1200/1600 lb`). | `80/105/135` y `95/125/155 km/h` | **parcial** *(redondeo FAA; además es tabla y no curva polar: `TEC-02`)* |
| `cap03:21` | `6 horas × 50 km/h`. | `300 km`. | `unos 300 km` | **correcto** |
| `cap05:22,28-30` | `100 km/h / 3,6`; `100 km/h / 60`; `1.000 m × 30`; `20.000 m / 30 + 300 m`. | `27,78 m/s`; `1,67 km/min`; `30.000 m = 30 km`; `666,7 + 300 = 966,7 m ≈ 1.000 m`. | `~28 m/s`, `casi 1,7 km`, `30 km`, `670 + 300 = 1.000 m` | **correcto** |
| `cap05:33` | Deriva a `100 km/h` con `10` y `20 km/h` cruzados: $\arcsin(W_c/100)$ (o regla 1-en-60). | `5,74° ≈ 6°`; `11,54° ≈ 12°` (1-en-60: `6°` y `12°`). | `≈ 6°`, `unos 12°` | **correcto** |
| `cap05:46` (`07-cap05-metodo-tres-puntos.png`) | Pérdida en `20 km` (mitad de `40 km`) con `0,5 m/s` de hundimiento continuo a `100–120 km/h`. | A `100 km/h`: `720 s × 0,5 = 360 m`; a `120 km/h`: `600 s × 0,5 = 300 m`. Perder solo `150 m` en `20 km` a `0,5 m/s` requiere `240 km/h`. | `tramo = 40 km`, pérdida `150 m` en `20 km`, nota «0,5 m/s» | **incorrecto** *(desajuste entre tramo inventado `40 km` y `0,5 m/s`: `PED-02`)* |

---

## Rastreo de derivados

| Ruta | Proposición y ámbito | Origen canónico | Estado | Motivo |
| --- | --- | --- | --- | --- |
| `tools/anki/mazos/07-planificacion-rendimiento/cap01.yml:37-42` | Efectos de sobrepasar MTOW («menos G») | `cap01` | **afectado** | Alinear explicación de MTOW/carga estructural si se aplica `TEC-04`. |
| `tools/anki/mazos/07-planificacion-rendimiento/cap02.yml:40-47,55-73,86-91` | Viento de cola sin «menos velocidad»; `CS 22.1505` placa; `V_NE`/`V_A` literales; `200 m` en planeo final | `cap02` | **afectado** | Arrastra `NOR-01`, `TEC-05`, `COH-01`. |
| `tools/anki/mazos/07-planificacion-rendimiento/cap03.yml:38-50` | `SAO.IDE.125` y `AMC1` | `cap03` | **comprobado sin cambio** | La tarjeta sí distingue correctamente `SAO.IDE.125` y su `AMC1` (mejor que el post-it de `cap03:100`). |
| `tools/anki/mazos/07-planificacion-rendimiento/cap04.yml:12-37,68-73` | Plazo «30 minutos» no H24; omite `10 min` AFIL y fronteras en `60 min`; «avioneta» en `cap04.yml:72`; Clase E sin excepciones | `cap04` | **afectado** | Arrastra `NOR-02`, `NOR-04`, `COH-01`. |
| `tools/anki/mazos/07-planificacion-rendimiento/cap05.yml` | Cono, cálculo mental, deriva `6°`, 3 puntos, PNR, `300 m`, factor humano | `cap05` | **comprobado sin cambio** | Coherente y sin errores sustantivos (sólo vigilar el ordinal `6º`/`12º` en `:32,34` si se unifica `°`). |
| `tools/figuras/07_planificacion.py` | Generador de las 3 figuras matplotlib ES/EN | `cap01`, `cap02`, `cap05` | **afectado** | Arrastra `TEC-01` (nota de alcance en `ias_tas_altitud`) y `PED-02` (solapamientos y `40 km` vs. `0,5 m/s`). |
| `en/07-flight-performance-planning/cap01..05`, `glossary.qmd` e `imagenes/` | Traducción inglesa íntegra y copia de figuras | `07-planificacion-rendimiento/` | **afectado** | Replica `TEC-01`–`TEC-05`, `NOR-01`–`NOR-04`, `PED-01`, `PED-02`, `COH-01`. |
| `examenes/lecciones/07-planificacion-leccion-01..05.md` y `examenes/oficial/07-planificacion-examen-50.md` | Preguntas derivadas de post-it (`leccion-02:378` y `examen-50:969,986` con `200 m`; `leccion-01:232,249` y `examen-50:336` con `menos Gs`; `leccion-03:331` y `examen-50:1241` con `Reglamento (UE) 2018/1976`) | post-it de `07-planificacion-rendimiento/` | **afectado** *(local, no va a remoto)* | Revisar tras actualizar los post-it y regenerar `make web-json` / `make lecciones-check`. |
| `05-principios-vuelo/cap02-mecanica-de-vuelo.qmd:47` | Remisión entrante al Libro 7 «capítulo 2» para el cálculo de masa y centrado | `05-principios-vuelo/` | **afectado** | Debe remitir al **capítulo 1** (`COH-01`). |
| `09-navegacion/cap05-navegacion-en-vuelo.qmd:44` | Remisión entrante al Libro 7 «capítulo 5» incluyendo la lectura de la polar | `09-navegacion/` | **afectado** | Debe remitir a los **capítulos 2 y 5** (`COH-01`). |
| Resto de remisiones entrantes (`01/cap06:92`, `01/cap08:68`, `01/cap10:63`, `08/cap04:46`, `08/cap11:19`, `09/cap04:30`, `09/cap05:136`) | Referencias al Libro 7 desde Libros 01, 08 y 09 | colección | **comprobado sin cambio** | Todas apuntan al libro, capítulo y contenido correctos. |
| Remisiones salientes de Libro 07 (`cap01:89`, `cap01:211`, `cap03:70,88`, `cap05:75`) | Remisiones hacia Libros 08 (`cap04`), 09 (`cap05`), 03 (`caps. 2, 4, 8`), 06 (`cap05`) y 02 (`cap04`) | `07-planificacion-rendimiento/` | **comprobado sin cambio** *(salvo `cap05:88` → añadir `cap02` de Libro 02: `COH-01`)* | Títulos y capítulos de destino verificados y exactos. |

---

## Cobertura del syllabus (`AMC1 SFCL.130`, ED Decision 2020/004/R)

| Epígrafe oficial | Estado | Evidencia en el libro | Observación |
| --- | --- | --- | --- |
| **7.1.** Mass and balance | **parcial** | `cap01:1-229` | Excelente cálculo paso a paso de *datum*, brazo, momento, CG, piloto ligero, MTOW, lastre de agua y lastre de cola. Sustituir `07-cap01-datum-momento.png` y `07-cap01-limites-cg.jpg` (`TEC-02`), trasladar el Ejercicio 2 (`PED-01`), precisar MTOW/carga estructural (`TEC-04`) y añadir masa máxima de partes no sustentadoras, `SAO.POL.100`, `CS 22.31` y centrado en biplaza (`SYL-01`). |
| **7.2.** Speed polar of sailplanes or cruising speed | **parcial** | `cap02:1-96` | Cubre polar, mínimo descenso, máximo planeo, efecto del peso, MacCready, viento/hundimiento, IAS/TAS, $V_{NE}$ en altura y planeo final. Corregir deriva y alcance en altura (`TEC-01`), sustituir `07-cap02-polar-peso.png` (`TEC-02`), corregir `CS 22.1505` → `CS 22.1545(a)` y $V_A/V_{RA}$ (`NOR-01`), distinguir MacCready vs. viento (`TEC-05`), unificar `300 m`/`200 m` (`COH-01`) y añadir lectura numérica de la polar, insectos/flaps y ejercicio resuelto (`PED-01`, `SYL-01`). |
| **7.3.** Flight planning and task setting | **parcial** | `cap03:1-102` | Cubre velocidad media, ventana de convección, sondeo, orografía española (valles ciegos, puntos de escape, convergencias, ondas, sombras), `SAO.IDE.125`/`120`, mínimos personales y (como ampliación *Más allá del examen*) triángulo FAI y AAT. Actualizar `sc3_2024.pdf`, precisar `500` vs. `750 km` y «de Ejecución» (`NOR-04`), y añadir `SAO.OP.120`, `SAO.POL.105`, preparación documental (cartas/NOTAM/EAUP) y combustible/despegue TMG (`SYL-01`). |
| **7.4.** ICAO flight plan (ATS flight plan) | **parcial** | `cap04:1-79` | Cubre obligatoriedad (`SERA.4001`), casillas clave, AFIL, TMG y cierre del plan. Rehacer `07-cap04-fpl-casillas.png` y corregir sintaxis de casillas `9/15/18/19` (`TEC-03`), corregir plazos (`30 min` no H24, `10 min` AFIL, fronteras `60 min`), `12 NM` y añadir FPMZ (`NOR-02`), corregir redacción de cierre (`SERA.4020` vs. `INCERFA`, `NOR-03`), añadir `Sevilla Información`, designadores TMG (`NOR-04`) y mensajes `DLA/CHG/CNL` (`SYL-01`). |
| **7.5.** Flight monitoring and in-flight re-planning | **cubierto** | `cap05:1-90` | Cobertura muy práctica y sólida: cono de alcance, cálculo mental (`÷3,6`, `20–30 km/1.000 m`, deriva `6°/10 km/h`), método de los 3 puntos, caja de seguridad, PNR, altura de seguridad y degradación cognitiva por hipoxia/deshidratación/fatiga. Corregir «cono invertido»/«elipse» (`TEC-05`), ajustar `07-cap05-metodo-tres-puntos.png` (`PED-02`), precisar remisión a Libro 02 (`COH-01`) y citar `SAO.OP.135` (`SYL-01`). |

---

## Lo que funciona

- **Cálculos de masa y centrado ejemplares en `cap01`:** la progresión desde la tabla del piloto de `85 kg` (`+0,31 m`) al de `60 kg` (`+0,37 m`), y luego al **Ejercicio 1** de lastre de cola (`+0,335 m` → `+0,373 m` con `5 L` → `+0,381 m` fuera de límite con `6 L`), es aritméticamente impecable y demuestra de forma intuitiva el enorme brazo de palanca del depósito de deriva (`+3,90 m`).
- **Excelente separación de nivel examinable frente a ampliación deportiva:** el bloque *«Más allá del examen»* de `cap03:23-50` delimita con honestidad qué es materia de examen SPL y qué es iniciación al vuelo de distancia y competición (triángulo FAI y AAT).
- **Enfoque práctico adaptado al vuelo a vela en España:** la atención a los aeródromos de la meseta a `~1.000 m`, los valles ciegos, zonas de sombra, convergencias y ondas del Sistema Central (`cap03:64-71`), el método de los 3 puntos con seguimiento de tendencia (`cap05:36-48`), el canto en voz alta del PNR (`cap05:58`) y la conexión entre replanificación y factor humano (`cap05:68-76`) son de altísima utilidad real en cabina.
- **Limpieza de la maqueta Typst (`index.typ`) y preliminares comunes:** a diferencia de otros volúmenes, las 10 figuras están correctamente referenciadas con `@fig-` (cero figuras huérfanas), `@tbl-07-cap01-hoja-centrado` conserva su título en PDF, no hay listas aplanadas ni referencias sin resolver, y los cuatro preliminares comunes (`licencia`, `dedicatoria`, `colofon`, `reconocimientos`) son idénticos byte a byte al libro 01.
- **Reglas mentales de cabina bien verificadas en `cap05`:** las aproximaciones de `cap05:28-33` (`÷3,6`, `1,7 km/min`, `6°` por cada `10 km/h` cruzados a `100 km/h`, `670 + 300 ≈ 1.000 m` para `20 km` a `1:30`) son exactas y directamente aplicables en vuelo.

---

## Prioridades

1. **Prioridad 1 — Correcciones obligatorias antes de cerrar `1.0` (7 hallazgos altos):**
   - **Figuras graves y técnica:** `TEC-02` (sustituir o retirar provisionalmente `07-cap01-datum-momento.png`, `07-cap01-limites-cg.jpg` y `07-cap02-polar-peso.png`), `TEC-03` (rehacer `07-cap04-fpl-casillas.png` y corregir sintaxis de casillas `9`, `15`, `18` y `19` en `cap04:35-41`) y `TEC-01` (corregir deriva invertida en `cap02:64` y nota falsa de alcance en `07-cap02-ias-tas-altitud.png`).
   - **Normativa:** `NOR-01` (`CS 22.1505` → `CS 22.1545(a)` + `AMC 22.1545(a)` y distinguir $V_A$/$V_{RA}$ en `cap02:72`), `NOR-02` (eliminar «30 min no H24», añadir `10 min` en AFIL y fronteras en `60 min`, sustituir `12 NM` no vigente en `ENR 1.10` por FPMZ en `cap04:23,27,50`) y `NOR-03` (corregir «tienes 30 minutos» por aviso inmediato de `SERA.4020` frente a `INCERFA` de `ATS.TR.405` en `cap04:65`).
   - **Pedagogía y aritmética:** `PED-01` (mover el Ejercicio 2 de `cap01` a `cap02` y corregir la conclusión errónea de «dos tercios del margen» en `cap01:209`).
2. **Prioridad 2 — Mejoras medias de mayor retorno técnico, pedagógico y de coherencia (6 hallazgos medios):**
   - `COH-01` (unificar `300 m` vs. `200 m` en `cap02:95`/Anki/exámenes, eliminar «avioneta» de `cap04.yml:72`, pasar `V_NE`/`V_A` a `<sub>` en `cap02.yml`, precisar `cap05:88` y corregir las remisiones entrantes en Libros 05 y 09); `TEC-05` (corregir «cono invertido»/«elipse desplazada», restaurar viento de cola en post-it/Anki y distinguir MacCready vs. viento); `TEC-04` (precisar MTOW/carga estructural y añadir masa máxima de partes no sustentadoras); `NOR-04` («de Ejecución» en `2018/1976`, `sc3_2025.pdf` y `500` vs. `750 km`, excepciones de Clase E, `Sevilla Información` y designadores TMG); `SYL-01` (`SAO.POL.100/105`, `SAO.OP.120/135`, insectos/flaps, mensajes `DLA/CHG/CNL` y formato `10 preg./20 min` en apéndice); y `PED-02` (corregir solapamientos de texto y consistencia de `0,5 m/s` en `07_planificacion.py` y `07-cap02-polar-anotada.png`).
3. **Prioridad 3 — Ajustes menores (`ED-01`):** añadir `fig-alt` a las 10 figuras, completar fichas `.prompt.md`, formatear la fórmula de `cap01:46`, corregir «Gs», `1000m`, doble espacio en `cap02:23`, guion del apéndice y ampliar `bibliografia.qmd` con AIP España y CS-22.

---

## Pendiente de verificar (criterio de experto `FI(S)` / `FE(S)`)

- **Convenio práctico de la casilla `E/` (autonomía) para planeadores puros en ICARO/ENAIRE (`cap04:39,75`):** confirmar con un **`FI(S)` / `FE(S)`** con experiencia reciente presentando FPL VFR de veleros en ICARO XXI si la práctica aceptada en España sigue siendo anotar las horas de luz restantes hasta el ocaso (`E/0430`, etc.) o si ARO Centralizada recomienda algún criterio específico en `RMK/` para evitar falsas alertas SAR.
- **Cota pedagógica unificada de llegada en planeo final (`300 m` vs. `200 m`, `cap02:80,95`, `COH-01`):** confirmar con un **`FI(S)`** si conviene fijar **`300 m AGL`** como única cifra didáctica en todo el libro (alineada con `cap01`, `cap05` y la escalera de decisión del Libro 6) dejando `200 m` fuera del post-it para no diluir el estándar de circuito.

---

## Fuentes consultadas

| Fuente | Edición o vigencia | Apartados usados | Naturaleza | Fuerza | Consulta |
| --- | --- | --- | --- | --- | --- |
| Reglamento de Ejecución (UE) 2018/1976 (`recursos/fuentes/ue/reg-2018-1976-part-sao-sfcl-consol-2021-11-15.pdf`) | Consolidado 2021-11-15 (vigente a 2026) | `SAO.OP.120`, `SAO.OP.135`, `SAO.POL.100`, `SAO.POL.105`, `SAO.IDE.120`, `SAO.IDE.125`; `SFCL.135` | primaria | vinculante | 2026-12-11 |
| EASA *Easy Access Rules for Sailplanes* (`recursos/fuentes/easa/easa-easy-access-rules-sailplanes-2022-11.pdf`) | Publicado nov. 2022 (sin edición posterior a 2026-12-11; incluye `ED Decision 2020/004/R` y CS-22 Amdt 3) | `AMC1 SFCL.130` (`7.1`–`7.5`, p. 66), `AMC1 SFCL.135(c)` (`10 preg., 20 min`, p. 77), `AMC1/GM1 SAO.IDE.120/125` (pp. 51–53); `CS 22.23`, `22.25`, `22.31`, `22.1505`, `22.1507`, `22.1517`, `22.1519`, `22.1523`, `22.1545(a)` + `AMC 22.1545(a)`, `22.1557(g)-(h)`, `22.1583`, `22.1589` | primaria (compilación oficial EASA) | Reglamento/CS vinculante; AMC/GM no vinculante | 2026-12-11 |
| Reglamento de Ejecución (UE) n.º 923/2012 — SERA (`recursos/fuentes/ue/reg-923-2012-sera-consol-2025-05-01.pdf`) | Consolidado 2025-05-01 (vigente a 2026) | `SERA.4001`, `SERA.4005`, `SERA.4020`, `SERA.6001`, `SERA.10001`, Apéndice 4 | primaria | vinculante | 2026-12-11 |
| Reglamento de Ejecución (UE) 2017/373 (`recursos/fuentes/ue/reg-2017-373-ats-ais-met-consol-2026-10-04.pdf`) | Consolidado 2026-10-04 | `ATS.TR.405(a)(1)(ii)` (fase de incertidumbre INCERFA a los `30 min` de ETA) | primaria | vinculante | 2026-12-11 |
| Real Decreto 1180/2018 (`recursos/fuentes/espana/rd-1180-2018-reglamento-del-aire.pdf`) | BOE consolidado vigente | Art. 28 (aviso de llegada), Anexo III Adjunto A (presentación de planes de vuelo) | primaria | vinculante | 2026-12-11 |
| AIP España — `ENR 1.10` (`recursos/fuentes/aip/aip-espana-ENR_1_10_es.pdf`) | `AIRAC AMDT 11/26`, WEF `26-11-2026` | `ENR 1.10-1` a `1.10-29` (requisitos FPL, FPMZ, plazos `60 min`/`10 min`, expiración, casillas `7`–`19`, `DLA`/`ARR`) | primaria (información dinámica) | operativa nacional | 2026-12-11 |
| AIP España — `GEN 3.3`, `ENR 1.2`, `ENR 1.4` (`recursos/fuentes/aip/`) | `AMDT 411/26` (01-10-2026) / `AMDT 03/24` | `GEN 3.3-3` (delegación de Sevilla al sur de `39°00'N`); `ENR 1.2` y `ENR 1.4` (clases de espacio aéreo y requisitos VFR) | primaria (información dinámica) | operativa nacional | 2026-12-11 |
| FAA *Glider Flying Handbook* (`FAA-H-8083-13B`, `recursos/fuentes/faa/faa-h-8083-13b-glider-flying-handbook-2024.pdf`) | 2024 | Cap. 4 (IAS/TAS `2 % / 1.000 ft`), Cap. 5 (Fig. 5-9 pesos/velocidades, constancia de L/D con altitud, efecto del viento y *speed-to-fly*) | secundaria (autoridad EE. UU.) | no vinculante | 2026-12-11 |
| OACI Doc 8643 (*Aircraft Type Designators*) | Consulta web vigente 2026 | Designadores de TMG (`SF25`, `G109`, `DIMO`) frente a `GLID` | primaria (OACI) | referencia técnica | 2026-12-11 |
| FAI *Sporting Code Section 3* y reglas OLC | Vigentes 2025–2026 (consulta web) | `§1.4.2` (circuitos), `§3.1.8` (`≥ 28 %` < `750 km`, `25 %–45 %` ≥ `750 km`) frente a OLC (`500 km`) | primaria deportiva | no vinculante (deportiva) | 2026-12-11 |
| Helmut Reichmann, *Vuelo sin motor: técnicas avanzadas* | Paraninfo, 1992 | Teoría MacCready (independencia del viento horizontal en crucero entre térmicas) | secundaria (referencia clásica) | no vinculante | 2026-12-11 |

---

## Alcance y límites

- **Cobertura documental:** la normativa europea (`Reglamento de Ejecución (UE) 2018/1976`, `AMC1 SFCL.130`, `AMC1 SFCL.135`, `CS-22` Amdt 3, `SERA` consolidado `2025-05-01`, `Reglamento 2017/373` consolidado `2026-10-04`), la española (`RD 1180/2018` y `AIP España ENR 1.10` WEF `26-11-2026`, `GEN 3.3`, `ENR 1.2`, `ENR 1.4`) y el `FAA-H-8083-13B` (2024) se han verificado en texto íntegro local en `recursos/fuentes/`. Las reglas FAI SC3 / OLC y los designadores OACI Doc 8643 se contrastaron por consulta web vigente a `2026-12-11` (los PDF oficiales completos de FAI SC3 2025/2026 y OACI Doc 4444 no están descargados localmente; Doc 4444 Apéndice 2 se ha verificado mediante su transposición íntegra en `AIP España ENR 1.10-14` a `1.10-26`).
- **Alcance excluido:** no se ha auditado la calidad lingüística de la traducción inglesa `en/07-flight-performance-planning/` (solo se ha rastreado como derivado de propagación), ni se ha modificado ningún fichero del libro, mazo Anki, figura ni `CHANGELOG-07.md`.
- **Límite de competencia:** esta auditoría asistida no sustituye la validación operativa de un instructor `FI(S)` ni de un examinador `FE(S)`, ni prevalece en ningún caso sobre el Manual de Vuelo aprobado (AFM) de cada planeador concreto ni sobre el AIP vigente en cada ciclo AIRAC.
