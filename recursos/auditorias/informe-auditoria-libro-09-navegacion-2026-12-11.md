# Auditoría del libro 09: *Navegación*

**Libro:** 09. Navegación  
**Fuente:** `09-navegacion/`: `cap01`…`cap07-*.qmd`, `index.qmd`, `licencia.qmd`, `dedicatoria.qmd`, `epigrafe.qmd`, `reconocimientos.qmd`, `introduccion.qmd`, `apendice-syllabus-oficial-easa---navegacion.qmd`, `glosario.qmd`, `bibliografia.qmd`, `colofon.qmd`, `contracubierta.qmd`  
**Versión:** `1.0-rc.2` (`09-navegacion/_quarto.yml:6`), más los cambios comunes registrados en `[En curso]` de `CHANGELOG-09.md` (nota de la marca `✓` en reconocimientos, ediciones y anexos OACI en bibliografía)  
**Estado editorial:** Candidato de versión (`make estados`)  
**Fecha:** 2026-12-11  
**Modalidad:** completa (pedagógica, editorial y de rigor técnico/normativo sobre todo el libro)  
**Base de comparación:** `main` en `0ae4a3e` (no existe informe de auditoría previo del libro 09 en `recursos/auditorias/`; sí constan las reformas históricas de `0.9.3` y `0.9.6` en `CHANGELOG-09.md`)  
**Verificación externa:** completa en las fuentes primarias europeas, españolas y manuales técnicos de referencia vigentes a 2026-12-11, comprobados en copia íntegra local en `recursos/fuentes/` y consultas web complementarias: Reglamento de Ejecución (UE) 2018/1976 (Part-SAO y Part-SFCL, consolidado a 2021-11-15), EASA *Easy Access Rules for Sailplanes* (ed. nov. 2022, con `SFCL.135`, `AMC1 SFCL.130`, `AMC1 SFCL.135`, `SFCL.210`, `SAO.IDE.105`/`110`/`135` y **CS-22** `22.1327`/`22.1547`), Reglamento de Ejecución (UE) n.º 923/2012 (SERA, consolidado a 2025-05-01: Art. 2(97), `SERA.4001`, `4015`, `4020`, `6001`, `8001`, `13001`, `13005`), AIP España de ENAIRE (`ENR 1.6` AIRAC AMDT 02/26, `ENR 1.10` AIRAC AMDT 11/26, `GEN 2.7` e Insignia VFR / ICARO), Instituto Geográfico Nacional (IGN, modelo geomagnético 2025–2026 y geoide `EGM08-REDNAP`), FAA *Pilot's Handbook of Aeronautical Knowledge* (`FAA-H-8083-25C`, 2023, caps. 8 y 16) y FAA *Glider Flying Handbook* (`FAA-H-8083-13B`, 2024). Queda un punto operacional práctico pendiente de criterio de `FI(S)` / controlador ATS (fraseología recomendada para planeador VFR ante incertidumbre de posición en `cap05:176`).

**Derivados revisados:**
- mazos Anki `tools/anki/mazos/09-navegacion/cap01.yml`…`cap07.yml` (**83 tarjetas vivas**);
- inspección visual directa de las **14 imágenes** de `09-navegacion/imagenes/` y auditoría del código generador `tools/figuras/09_navegacion.py`;
- `09-navegacion/index.typ` (verificación de maqueta Typst/PDF, referencias cruzadas y preliminares comunes);
- edición inglesa `en/09-navigation/` (sólo contiene `cover/`, sin capítulos traducidos aún);
- banco de examen local (`examenes/lecciones/09-navegacion-leccion-01.md`…`07.md` y `examenes/oficial/09-navegacion-examen-50.md`) y remisiones cruzadas en los 9 libros de la colección (`01`…`09`).

---

## Resumen ejecutivo

El libro 09 (*Navegación*) dio un salto pedagógico notable en la versión `0.9.3`: pasó de un texto esquemático a un manual práctico de 7 capítulos con **14 figuras todas citadas en el texto**, **4 tablas bien integradas**, **20 ejercicios resueltos paso a paso** y un tono muy aterrizado en el vuelo a vela real (gestión de la energía, cono de alcance, error deliberado, dependencia crítica del viento a TAS bajas, desconfianza sana frente al GNSS). A nivel editorial y de maqueta, destaca frente a otros volúmenes de la colección: todas las figuras y tablas están referenciadas con `@fig-` / `@tbl-`, `index.typ` no tiene referencias sin resolver ni fugas de `GUÍA-DE-LECTURA`, los cuatro preliminares comunes son idénticos byte a byte al libro 01 y las comprobaciones normativas de `cap01` (`SAO.IDE.105(a)(1)`, `SFCL.210`, `SERA` Art. 2(97) y `AIP GEN 2.7`) son impecables.

Sin embargo, la auditoría técnica, matemática, visual y normativa revela **10 hallazgos de severidad alta** confirmados en fuentes primarias, recálculo independiente e inspección visual directa (sin bloqueantes por orden ilegal directa, pero que impiden publicar la `1.0.0` tal como está):

- **Cálculos y geometría de vuelo (4 altas confirmadas):**
  1. **Signo invertido en el viraje hacia el Norte (`TEC-01`, `cap02` Ej. 2.2(a)):** al virar por la izquierda desde `090º` hacia `360º`, los números bajan (`090 → 060 → 040 → 360`), de modo que nivelar **antes** del Norte significa nivelar en **`040º`**, no en `360 − 40 = 320º` (en `320º` ya se ha rebasado el Norte en 40º).
  2. **Confusión de trayectoria (`TC`) y rumbo (`TH`) en fórmulas y resumen (`COH-01`, `cap04`):** tras advertir expresamente de separarlos, escribe `MH = TC + VAR_W` / `MH = TC - VAR_E` (`cap04:64`, `cap04.yml:74`) en lugar de `TH`, y el post-it (`cap04:326`) llama **`TC (Rumbo Verdadero)`** a la trayectoria verdadera.
  3. **Geometría falsa del cono de alcance con viento y omisión de $\cos(\text{WCA})$ (`TEC-05`, `cap04`, `cap05`, `09-cap05-cono-de-alcance.png`):** `tools/figuras/09_navegacion.py:403` traza $r(\theta) = R_{\text{calma}}(\text{TAS}+W\cos\theta)/\text{TAS}$ (una limaçon de Pascal), dibujando el alcance perpendicular al viento **mayor** que en aire en calma (`31,7 km` frente a `30 km`), cuando a TAS constante la huella exacta es un **círculo del mismo radio (`30 km`) desplazado `10 km` a favor del viento** (alcance a 90° = `28,3 km`, menor). El mismo olvido de $\cos(\text{WCA})$ en `cap04:122, 297` sobrestima la GS del Ejercicio 4.6 (`60 kt` frente a `57,8 kt` exactos; ETE `42` vs `43,6 min`) sin advertir que es una aproximación para derivas pequeñas.
  4. **Error de proyección angular en el cálculo del viento por GNSS (`TEC-06`, `cap06` Ej. 6.2):** combina componentes proyectadas sobre la trayectoria `097º` con un ángulo restado al rumbo `090º`, perdiendo la deriva de `7º` y obteniendo **`050º / 18 km/h`** frente al valor vectorial exacto **`056º / 19 km/h`** (`056,5º / 18,8 km/h`).
- **Figuras graves y datos geomagnéticos obsoletos (3 altas confirmadas):**
  5. **Declinación magnética obsoleta en España (`TEC-02`, `cap02:31`, `09-cap02-tres-nortes.png`):** afirma «de 1º a 3º W según la zona», dato desfasado ~15–20 años; en 2025–2026 (IGN) la línea ágona (`0º`) atraviesa el centro-oeste peninsular, con ~`1º W` en Galicia, ~`0º` a `0,7º E` en el centro y hasta ~`2º E` en Cataluña y Baleares, lo que invierte el signo en toda la mitad oriental.
  6. **Carta aeronáutica falsa generada por IA haciéndose pasar por carta ENAIRE (`TEC-03`, `cap03:32, 116`, `09-cap03-carta-enaire-ama.png`):** contiene texto corrupto y datos aeronáuticos ficticios (`PISTA 11-29 7500 x 150 m`, `120.95516`, `LECINA`, `FIR DROPECAUX`, `ZONA FIO FL245`, `E8FL145-FL195`), carece de la barra de escala que el texto manda leer (`cap03:32`) y rotula las AMA en **subíndice** (`13₂`, `7₈`) contradiciendo el **superíndice** del texto (`4^7^`, `7^4^`).
  7. **Esquema geométricamente imposible de la cara del viento del computador circular (`TEC-04`, `cap04:177`, `09-cap04-computador-cara-viento.png`):** dibuja los arcos de TAS (`60, 80, 100`) como círculos concéntricos centrados en el ojal fijo, haciendo imposible deslizar la regleta para leer la velocidad suelo bajo el ojal y omitiendo las líneas radiales de deriva.
- **Rigor normativo y operativo en ATS (`cap07`, 3 altas confirmadas):**
  8. **Transpondedor: normativa `SERA.13001` convertida en consejo y contradicción directa con Libro 1 cap. 7 y `AIP ENR 1.6` (`NOR-01`, `cap07:44, 135`, `cap07.yml:46-57`):** presenta llevar encendido el transpondedor operativo como «la práctica correcta» cuando **`SERA.13001(a)`** lo exige en todo momento (con exención expresa en `SERA.13001(c)` por batería limitada fuera de zonas obligatorias), y afirma que en España «las clases A y C lo requieren, y la D generalmente; véase el Libro 1, cap. 7», contradiciendo directamente al propio `01-derecho-aereo-atc/cap07:37` (*«El transpondedor no depende de la clase de espacio»*) y a `AIP España ENR 1.6` (≥ FL145, 7 TMA y TMZ). El error se propaga además a `04-comunicaciones/cap07:87, 103`.
  9. **Presentación de FPL y briefing meteorológico atribuidos erróneamente a Insignia VFR (`NOR-02`, `cap07:59-65, 140`, `cap07.yml:111-121`):** en España el AIP (`ENR 1.10`) establece **ICARO** (`https://notampib.enaire.es` / app ICARO) o la **Oficina ARO** para presentar planes de vuelo y mensajes asociados; Insignia VFR es el visor cartográfico/AIP VFR con capa NOTAM, y AEMET/AMA es la meteorología oficial.
  10. **Cita normativa errónea de `SERA.8001` en vez de `SERA.6001` (`NOR-03`, `cap07:81`, `cap07.yml:91-100`):** la clasificación de espacios A–G con requisitos y servicios VFR corresponde a **`SERA.6001` y Apéndice 4** (no a `SERA.8001`, que sólo regula la aplicación general del servicio de control ATC).

A ello se suman **7 hallazgos medios** (préstamo sexagesimal invertido en Ej. 1.1; requisitos reales de brújula y tablilla en `CS 22.1327/1547` y `SAO.IDE.105(a)(4)` más aviso de Hemisferio Norte; Mercator vs. UTM y fuga de «paralelos estándar» al post-it en `cap03`; causa real de la diferencia altitud GNSS vs. barométrica por temperatura ISA/QNH además del geoide y principio de 3 satélites en `cap06`; lagunas del syllabus en viento verdadero/magnético, EGNOS/RAIM, umbrales `DLA`/`ARR`, `IDENT` y formato de examen `20 preg. / 75 min` en el apéndice; confusión `dog-leg` vs. *aiming off*, fraseología UOP pendiente de `FI(S)` y redondeo `8 km` vs. `8,7 km` en `cap04`; y 0/14 figuras con `fig-alt`, defectos visuales menores en 4 figuras secundarias y anexos OACI 4, 5 y 10 ausentes en `bibliografia.qmd`) y **1 hallazgo bajo** (`ED-01`).

| Dimensión | Veredicto | Motivo breve |
| --- | --- | --- |
| Calidad pedagógica | **requiere correcciones** *(incompleta en `PED-02` por fraseología UOP)* | Excelente enfoque práctico para vuelo a vela, ejercicios muy bien seleccionados y tono claro; pero el signo invertido en Ej. 2.2(a), las dos figuras geométricamente falsas (`cap04`, `cap05`), la carta IA corrupta (`cap03`) y las confusiones `TC`/`TH` y `dog-leg`/*aiming off* enseñan modelos erróneos. |
| Calidad editorial | **requiere correcciones** | Maqueta Typst (`index.typ`) limpia, 14/14 figuras y 4/4 tablas citadas y preliminares comunes idénticos al libro 01; sin embargo, `0/14` figuras tienen `fig-alt`, hay una carta IA corrupta en `cap03`, una tablilla en alemán en `cap02` y omisión de Anexos OACI 4/5/10 en bibliografía. |
| Fiabilidad técnica y normativa | **requiere correcciones** *(verificación normativa completa; 1 punto operativo para `FI(S)`)* | Errores confirmados en cálculo de viraje (`cap02`), declinación española actual (`cap02`), carta IA (`cap03`), computador y `TC`/`TH`/GS (`cap04`), cono de alcance (`cap05`), viento GNSS (`cap06`), `SERA.13001`/`AIP ENR 1.6`, `AIP ENR 1.10` (ICARO vs. Insignia VFR) y `SERA.6001` vs. `SERA.8001` (`cap07`). |
| Cobertura del syllabus | **correcto con mejoras** | Los 7 capítulos cubren 1 a 1 los 7 epígrafes de `AMC1 SFCL.130` (`9.1`–`9.7`) con buena base práctica; faltan matices examinables clave (viento verdadero vs. magnético, EGNOS/RAIM, umbrales `DLA`/`ARR`, `IDENT`, puntos de notificación VFR y formato `20 preg. / 75 min` en el apéndice). |
| Coherencia y derivados | **requiere correcciones** | Contradicción directa entre `cap07:44` y `01-derecho-aereo-atc/cap07:37` (propagada también a `04-comunicaciones/cap07`), `TC`/`TH` contradictorio dentro de `cap04` y su Anki, fugas menores cuerpo→post-it en `cap03`, y propagación confirmada a `cap04.yml`, `cap07.yml` y banco de exámenes local. |

**Recomendación editorial:** **`apto con correcciones`**. La arquitectura, la voz didáctica y la colección de ejercicios resueltos hacen de este volumen uno de los más útiles de la colección para un alumno SPL, pero las 10 incidencias altas (en especial la retirada/sustitución de la carta IA de `cap03` y del esquema del computador de `cap04`, el recálculo de Ej. 2.2(a) y Ej. 6.2, la figura del cono de alcance y las correcciones normativas/operativas de `cap07`) deben corregirse antes de liberar la versión `1.0.0`.

### Veredicto por capítulo

| Cap. | Título | Peor hallazgo | Recomendación |
| --- | --- | --- | --- |
| 01 | Fundamentos de navegación | media (`PED-01`, `COH-02`); baja (`ED-01`) | apto con mejoras |
| 02 | Magnetismo y brújulas | alta (`TEC-01`, `TEC-02`); media (`NOR-04`, `COH-02`) | apto con correcciones |
| 03 | Cartas aeronáuticas | alta (`TEC-03`); media (`TEC-07`, `SYL-01`, `COH-02`); baja (`ED-01`) | apto con correcciones |
| 04 | Navegación por estima (*dead reckoning*) | alta (`COH-01`, `TEC-04`, `TEC-05`); media (`SYL-01`, `PED-02`, `COH-02`) | apto con correcciones |
| 05 | Navegación en vuelo | alta (`TEC-05`); media (`PED-02`, `COH-02`); baja (`ED-01`) | apto con correcciones |
| 06 | Uso de GNSS | alta (`TEC-06`); media (`TEC-08`, `SYL-01`, `COH-02`); baja (`ED-01`) | apto con correcciones |
| 07 | Uso de ATS | alta (`NOR-01`, `NOR-02`, `NOR-03`); media (`SYL-01`, `COH-02`); baja (`ED-01`) | apto con correcciones |
| — | Introducción | — | apto |
| — | Apéndice (Syllabus oficial EASA) | media (`SYL-01`: falta asignación específica `SFCL.135(a)(2)(v)` y formato `20 preg., 75 min`) | apto con mejoras |
| — | Glosario | media (`TEC-08`: altitud geométrica; `PED-02`: `dog-leg`); baja (`ED-01`: `Ortodrómica`) | apto con mejoras |
| — | Bibliografía | media (`COH-02`: faltan Anexos OACI 4, 5 y 10 en relevantes, AIP España y Reg. 2023/1770) | apto con mejoras |
| — | Preliminares comunes y epígrafe | — | apto |

---

## Hallazgos

Los hallazgos se ordenan por severidad y, dentro de ella, por orden de aparición en el libro.

### Bloqueante

Ninguno.

---

### Alta

#### [TEC-01] Signo invertido en el Ejercicio 2.2(a): nivelar en `320º` en lugar de `040º` al virar por la izquierda hacia el Norte

**Categoría:** técnica  
**Dimensiones afectadas:** técnica, pedagogía  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `09-navegacion/cap02-magnetismo-y-brujulas.qmd:113-119`

> `cap02:113`: Vuelas rumbo **090º** sobre la meseta castellana (**40º N** aproximadamente) y quieres virar por la izquierda hasta **360º**. (a) ¿En qué lectura de brújula empiezas a nivelar?  
> `cap02:115-119`: Virando por la izquierda desde 090º, los números **bajan** (090 → 060 → 030 → 360), así que empiezas a nivelar cuando la brújula marque unos: $360 - 40 = \mathbf{320^\circ}$.

**Problema:** El razonamiento geométrico está invertido justo al plantear la operación. Al virar por la izquierda desde `090º` hacia `360º`, la secuencia decreciente de rumbos es `090º → 060º → 040º → 030º → 360º → 320º`. Como al virar hacia el Norte (en el Hemisferio Norte) la brújula **se queda atrás**, detener el viraje **antes** de que la brújula alcance `360º` significa empezar a nivelar cuando la brújula marca **`040º`** (`360º + 40º` en la secuencia descendente, o `000º + 40º`), **no `320º`**. Si el piloto espera a ver `320º`, ya ha rebasado el `360º` en 40º en la brújula (y, sumado el retraso real, estaría ya en torno al rumbo `280º`, un error de ~80º). El apartado (b) del mismo ejercicio (`180 + 40 = 220º` virando por la derecha desde `090º`) sí tiene el signo correcto.

*(Nota técnica adicional sobre la magnitud, vinculada a `NOR-04`: la regla habitual de manual para virajes estándar de 15–20° de alabeo a 40° N es detener el viraje unos `30°–35°` antes —`15° + latitud/2` según FAA PHAK p. 8-26—, aunque la regla aproximada «del orden de la latitud» se utiliza en varios manuales europeos; conviene al menos precisar que depende del alabeo y que es una aproximación para el Hemisferio Norte.)*

**Impacto:** El único ejercicio numérico del libro sobre errores de viraje enseña al alumno a **pasarse** del Norte en lugar de quedarse corto, contradiciendo directamente el mnemotécnico «NO me paso» del recuadro inmediato superior (`cap02:103-105`) y llevándolo a fallar cualquier pregunta de cálculo de viraje en el examen teórico.

**Evidencia:** Geometría elemental de la rosa de rumbos (`090 → 040 → 000/360 → 320`) y FAA *Pilot's Handbook of Aeronautical Knowledge* (`FAA-H-8083-25C`, 2023, `recursos/fuentes/faa/faa-h-8083-25c-phak-2023.pdf`, cap. 8, p. 8-26: *«Because of this lead [lag] of the compass card, a northerly turn should be stopped prior to arrival at the desired heading. One rule of thumb […] is to stop the turn 15 degrees plus half of the latitude (i.e., near 40 degrees latitude, the turn should be stopped 15+20=35 degrees prior to the desired heading)»*). Consulta: `2026-12-11`.

**Propuesta:** Sustituir `cap02:115-119` por:
> *«Viras **hacia el Norte**, así que la brújula **se queda atrás**: cuando marque 360º ya te habrás pasado. Hay que nivelar antes —unos 35–40º antes en un viraje moderado a 40º N—. Virando por la izquierda desde 090º, los números **bajan** (090 → 060 → 040 → 030 → 360), así que el valor que llega **antes** de 360º es: $000 + 40 = \mathbf{040^\circ}$ (en torno a `035º–040º`).»*  
(Y añadir una nota breve de comprobación: *«Si hubieras esperado a `320º`, ya te habrías pasado el Norte.»*)

**Derivados afectados:** ninguno (Anki `cap02.yml:81-95` no copia el valor `320º`, y el banco de exámenes no pregunta por `320º`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-09.md`.

---

#### [TEC-02] Declinación magnética obsoleta para la Península Ibérica («1º a 3º W»)

**Categoría:** técnica  
**Dimensiones afectadas:** técnica, pedagogía, coherencia  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `09-navegacion/cap02-magnetismo-y-brujulas.qmd:31`; `09-navegacion/imagenes/09-cap02-tres-nortes.png` (`tools/figuras/09_navegacion.py:372-373`)

> `cap02:31`: En la Península la variación es pequeña —del orden de 1º a 3º W según la zona— y cambia unos pocos minutos de arco al año.  
> `09-cap02-tres-nortes.png`: en la Península la variación ronda 1º-3º

**Problema:** El dato «1º a 3º W» está desfasado unos 15–20 años. Debido a la variación secular hacia el Este (~6'–9' de arco por año en España), en **2025–2026** la línea ágona (`0º`) atraviesa el centro-oeste peninsular: la declinación va aproximadamente desde **`~1º W`** en Galicia hasta **`~0º`–`0,7º E`** en la meseta central / Madrid y **`~2º E`** en Cataluña y Baleares (y en Canarias sí sigue siendo Oeste, en torno a `3º–4º W`). Presentar toda la Península como `1º a 3º W` induce al alumno a aplicar el **signo contrario** en toda la mitad oriental española (donde la variación es Este y **resta**, no suma).

**Impacto:** El alumno interioriza un dato operativo caducado que contradice las cartas ENAIRE vigentes en 2026 (y su propia advertencia de `cap02:31` de que «la variación no es un dato eterno») y puede invertir el signo de la declinación al planificar vuelos en el centro, Levante, Pirineos o Baleares.

**Evidencia:** Instituto Geográfico Nacional (IGN), Servicio de Geomagnetismo — Mapa y calculadora de declinación magnética para España 2025–2026 (<https://www.ign.es/web/ign/portal/gmt-declinacion-magnetica>) y cartas VFR ENAIRE vigentes (variación peninsular de `~0,8º W` en Galicia, `~0,2º–0,7º E` en Madrid y hasta `~2º E` en Cataluña, variación secular `~+0,1º/año` hacia el Este). Consulta: `2026-12-11`.

**Propuesta:** Actualizar `cap02:31` y el texto inferior de `09-cap02-tres-nortes.png` (`tools/figuras/09_navegacion.py:372-373`) para indicar que, en la actualidad, la variación en la Península es muy pequeña y **cambia de signo de oeste a este**: ronda `1º W` en el extremo occidental, pasa por `0º` (línea ágona) cerca del centro peninsular y alcanza unos `2º E` en el nordeste y Baleares (mientras en Canarias ronda `3º–4º W`), desplazándose hacia el Este unos `6'–8'` de arco al año. Por eso **siempre** se lee en la carta vigente y se actualiza con el ritmo anual.

**Derivados afectados:** figura (`09-cap02-tres-nortes.png` y `tools/figuras/09_navegacion.py:372-373`). Comprobado: no aparece en Anki ni en el glosario.

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-09.md`.

---

#### [TEC-03] Carta aeronáutica falsa generada por IA haciéndose pasar por carta oficial de ENAIRE (`09-cap03-carta-enaire-ama.png`)

**Categoría:** técnica  
**Dimensiones afectadas:** técnica, pedagogía, editorial, coherencia  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `09-navegacion/cap03-cartas-aeronauticas.qmd:32, 114-116` (`09-navegacion/imagenes/09-cap03-carta-enaire-ama.png`)

> `cap03:32`: Con una simple regla de navegación medimos sobre la carta y trasladamos la distancia al terreno; la barra de escala de la @fig-09-cap03-carta-enaire permite hacerlo de un vistazo.  
> `cap03:116`: `![Carta de vuelo visual de ENAIRE del Pirineo aragonés (zona de Santa Cilia de Jaca): la cuadrícula AMA sobre terreno de alta montaña](imagenes/09-cap03-carta-enaire-ama.png){#fig-09-cap03-carta-enaire}`

**Problema:** La inspección visual directa demuestra que `09-cap03-carta-enaire-ama.png` **no es una carta real de ENAIRE**, sino una imagen sintética generada por IA sobre una mesa de madera repleta de texto corrupto, simbología inventada y contradicciones directas con el capítulo:
1. **Sin barra de escala:** `cap03:32` remite expresamente a «la barra de escala de la @fig-09-cap03-carta-enaire», pero la imagen **no contiene ninguna barra de escala**.
2. **AMA en subíndice en lugar de superíndice:** las cifras de cuadrícula salen impresas como subíndice (`13₂`, `13₆`, `7₈`, `8₈`, `11₆`, `11₈`, `9₀`), contradiciendo tanto el texto (`cap03:114`: *«un número grande acompañado de uno más pequeño en superíndice (ej: 4^7^)»*), como `@tbl-09-cap03-lecturas-carta` (`7^4^`) y la convención real de las cartas VFR 1:500.000 de ENAIRE.
3. **Datos aeronáuticos y toponimia corruptos:** rotula `PISTA 11-29 / 7500 x 150 m` (una pista imposible de 7,5 km × 150 m), frecuencia ilegal `120.95516` en Huesca-Pirineos, código ficticio `LECINA` sobre Santa Cilia (`LECI`), `FIR DROPECAUX`, `ZONA FIO / FL245 / 95 - FL145 / ET > 8200 ft AGL`, `ZONA FIR MADRID EEFL145-FL195`, `ZONA FIR BARCELONA E8FL145-FL195`, `FL4 / 5900 ft AGL / SFC`, `LER152 FL210 SFC`, `Montes Malditos`, `Sarises Manitos` y `TREOECER`.

**Impacto:** Un capítulo dedicado a enseñar a leer con precisión una carta oficial VFR 1:500.000 —y que advierte de usar exclusivamente cartas oficiales de ENAIRE— ilustra todo el tema con una carta ficticia con simbología errónea y datos absurdos.

**Evidencia:** Inspección visual directa de `09-navegacion/imagenes/09-cap03-carta-enaire-ama.png` y contraste con la cartografía oficial VFR 1:500.000 de ENAIRE (<https://aip.enaire.es/AIP/CartasInsigniaImpresas-es.html>, descarga gratuita oficial en PDF/GeoTIFF). Consulta: `2026-12-11`.

**Propuesta:** Retirar provisionalmente `09-cap03-carta-enaire-ama.png` y sustituirla por un recorte real y nítido de la carta oficial VFR 1:500.000 de ENAIRE (hoja `LE2 - Nordeste` o `LE4 - Centronorte`, citando procedencia y edición/AIRAC en el pie) que muestre claramente la cuadrícula AMA en superíndice, simbología de obstáculos/espacio aéreo y, o bien incluir un segundo recorte con la barra de escala oficial, o bien ajustar `cap03:32` si la barra de escala no aparece en el recorte.

**Derivados afectados:** figura (`09-cap03-carta-enaire-ama.png`), `cap03:32, 116`.

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-09.md`.

---

#### [COH-01] Confusión de trayectoria (`TC`) y rumbo (`TH`) en la fórmula de variación y en el resumen del capítulo 4

**Categoría:** coherencia  
**Dimensiones afectadas:** coherencia, técnica, pedagogía  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `09-navegacion/cap04-navegacion-por-estima.qmd:64, 75, 326`; `tools/anki/mazos/09-navegacion/cap04.yml:74`; `examenes/lecciones/09-navegacion-leccion-04.md:200`

> `cap04:64`: La misma idea también se expresa como $MH = TC + VAR_W$ o $MH = TC - VAR_E$; es la misma convención con distinta notación.  
> `cap04:75`: $MH = TC - VAR = 100 - (-5) = 105^\circ$  
> `cap04:326`: **La Fórmula Mágica**: TC (Rumbo Verdadero) $\pm$ WCA = TH (Rumbo Verdadero de Proa).  
> `cap04.yml:74`: Equivale a `MH = TC + VAR_W` o `MH = TC − VAR_E`.

**Problema:** El capítulo hace muy bien en separar explícitamente **trayectoria (`TC`)** de **rumbo (`TH`)** en `cap04:27` y `cap04:324` (*«Trayectoria no es rumbo: la trayectoria (TC) es la línea sobre el terreno; el rumbo (TH) es hacia dónde apunta el morro»*). Sin embargo:
1. En `cap04:64` y en Anki `cap04.yml:74` escribe **`MH = TC + VAR_W`** / **`MH = TC - VAR_E`**, saltándose el eslabón `TH` (`MH` sale de **`TH`**, no de `TC`; si aplicas la variación a `TC` obtienes **`MC`**, trayectoria magnética, no rumbo magnético `MH`).
2. En el Ejercicio 4.1 (`cap04:75`) vuelve a escribir `MH = TC - VAR` (aunque allí `WCA = 0` hace que `TH = TC`, escribir `TC` en la fórmula refuerza el error de `cap04:64`).
3. En el resumen (`cap04:326`), justo dos líneas por debajo de insistir en que trayectoria no es rumbo, define **`TC (Rumbo Verdadero)`** en lugar de **Trayectoria Verdadera** (error también arrastrado en `examenes/lecciones/09-navegacion-leccion-04.md:200`).

**Impacto:** Contradice la distinción más preguntada y más proclive a error de todo el examen de Navegación (aplicar variación antes de WCA o confundir TC, TH y MC).

**Evidencia:** FAA *Pilot's Handbook of Aeronautical Knowledge* (`FAA-H-8083-25C`, 2023, `recursos/fuentes/faa/faa-h-8083-25c-phak-2023.pdf`, cap. 16, p. 16-16: *«after the TC is measured, and wind correction applied resulting in a TH, the sequence TH ± variation (V) = magnetic heading (MH) ± deviation (D) = compass heading (CH) is followed»*) y consistencia interna con `cap04:27, 54-57, 290, 324`. Consulta: `2026-12-11`.

**Propuesta:**
- En `cap04:64` y `cap04.yml:74`, sustituir `TC` por `TH`: `$MH = TH + VAR_W$` y `$MH = TH - VAR_E$`.
- En `cap04:75`, escribir `$MH = TH - VAR = 100 - (-5) = 105^\circ$`.
- En `cap04:326`, sustituir `TC (Rumbo Verdadero)` por `TC (Trayectoria Verdadera)`.

**Derivados afectados:** resumen (`cap04:326`), Anki (`cap04.yml:74`), banco de examen local (`examenes/lecciones/09-navegacion-leccion-04.md:200`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-09.md`.

---

#### [TEC-04] Esquema geométricamente imposible de la cara del viento del computador de vuelo (`09-cap04-computador-cara-viento.png`)

**Categoría:** técnica  
**Dimensiones afectadas:** técnica, pedagogía  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `09-navegacion/cap04-navegacion-por-estima.qmd:169-177` (`09-navegacion/imagenes/09-cap04-computador-cara-viento.png`; `tools/figuras/09_navegacion.py:200-263`)

> `cap04:174-175`: 4. Desliza la regleta hasta que la marca del viento caiga sobre **el arco de tu TAS**. 5. Lee los dos resultados: la **velocidad suelo** bajo el ojal central, y el **ángulo de corrección de deriva** en la separación lateral de la marca respecto al eje.  
> `cap04:177`: `![La cara del viento del computador circular: el índice para la trayectoria, los arcos de TAS, la marca del viento y el desplazamiento lateral que da el ángulo de corrección](imagenes/09-cap04-computador-cara-viento.png){#fig-09-cap04-computador-cara-viento width="100%"}`

**Problema:** La figura `09-cap04-computador-cara-viento.png` dibuja los «arcos de TAS (`60`, `80`, `100`)» como **círculos concéntricos completos centrados en el ojal central** (`(0, 0)`). Eso es geométricamente imposible en un computador de vuelo real (E6B / CRP-1 / Aristo):
1. En un computador real, los arcos de velocidad pertenecen a una **regleta deslizante** tras el disco giratorio transparente; son arcos casi paralelos cuyo centro está muy abajo (fuera del disco), de modo que al deslizar la regleta el **ojal central** recorre la escala vertical de velocidades y permite leer la **velocidad suelo (`GS`)** directamente bajo el ojal.
2. Si los círculos `60, 80, 100` estuvieran centrados en el ojal como en el dibujo, **el ojal estaría siempre en `0`**, no existiría ninguna escala que deslizar ni velocidad suelo que leer bajo el ojal, y poner la marca del viento sobre el círculo `100` significaría un viento de **100 km/h** (no una TAS de 100 km/h!).
3. Además, la figura omite las **líneas radiales de ángulo de deriva** (que abren en abanico desde abajo) y traza una línea horizontal suelta etiquetada `desplazamiento lateral = WCA`, y el paso 2 del texto (`cap04:172`: *«en la dirección que corresponde a que el viento sopla desde ahí»*) resulta ambiguo porque no concreta si se marca **hacia abajo** desde el ojal (método clásico *wind-down* del E6B) o **hacia arriba** (donde en el método *wind-up* el procedimiento lee la GS de forma distinta).

**Impacto:** El alumno que nunca haya tenido un computador circular en la mano construye un modelo visual completamente erróneo de la herramienta que puede necesitar en el examen oficial de 75 minutos.

**Evidencia:** Inspección visual directa de `09-cap04-computador-cara-viento.png`, código en `tools/figuras/09_navegacion.py` y FAA *Pilot's Handbook of Aeronautical Knowledge* (`FAA-H-8083-25C`, 2023, `recursos/fuentes/faa/faa-h-8083-25c-phak-2023.pdf`, cap. 16, Fig. 16-18, p. 16-18). Consulta: `2026-12-11`.

**Propuesta:** Rehacer `09-cap04-computador-cara-viento.png` en `tools/figuras/09_navegacion.py` dibujando la **regleta deslizante rectangular** debajo de la ventana circular giratoria, con **arcos de velocidad ligeramente curvados** (`60, 70, 80, 90, 100, 110`) y **líneas radiales de deriva** (`5º, 10º, 15º` a izquierda y derecha del eje vertical), mostrando el ojal sobre la lectura de `GS` (p. ej. `78`) mientras la marca del viento (trazada hacia abajo desde el ojal en el método estándar *wind-down*, o hacia arriba en el método *wind-up* — elegir uno solo y mantenerlo coherente en los 5 pasos de `cap04:171-175`) cae sobre el arco `TAS = 100` y sobre la línea de deriva `13º` (reproduciendo los mismos números que `@fig-09-cap04-triangulo-velocidades`!).

**Derivados afectados:** figura (`09-cap04-computador-cara-viento.png`, `tools/figuras/09_navegacion.py`), `cap04:171-175`.

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-09.md`.

---

#### [TEC-05] Modelo geométrico falso del cono de alcance con viento y omisión de $\cos(\text{WCA})$ en la fórmula de velocidad suelo

**Categoría:** técnica  
**Dimensiones afectadas:** técnica, pedagogía, coherencia  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `09-navegacion/cap05-navegacion-en-vuelo.qmd:54-62`; `09-navegacion/imagenes/09-cap05-cono-de-alcance.png` (`tools/figuras/09_navegacion.py:400-407`); `09-navegacion/cap04-navegacion-por-estima.qmd:107, 122, 297`

> `cap05:60`: Con esos mismos 30 km de alcance teórico, volando a 90 km/h de TAS, un viento de 30 km/h en cara te deja en 20 km, y el mismo viento en cola te lleva a 40 km. El cono deja de ser un círculo y se convierte en un óvalo desplazado a favor del viento (@fig-09-cap05-cono-de-alcance).  
> `tools/figuras/09_navegacion.py:402-403`: `componente = viento * np.cos(th)` / `radio = r_calma * (tas + componente) / tas`  
> `cap04:107, 122`: siendo $\alpha$ el ángulo entre el rumbo y la dirección de donde viene el viento […] $GS = TAS \pm V \cdot \cos\alpha$

**Problema:** La misma simplificación (omitir el factor $\cos(\text{WCA})$ en la velocidad suelo) produce dos errores técnicos enlazados:
1. **Cono de alcance con viento (`cap05:60` y `09-cap05-cono-de-alcance.png`):** Al volar a `TAS` constante (`90 km/h`) y tasa de descenso constante ($t = 30 / 90 = 1/3\text{ h}$), la masa de aire deriva $W \cdot t = 30 \times (1/3) = 10\text{ km}$ a favor del viento durante el planeo. Por tanto, el conjunto de puntos alcanzables en el suelo **sigue siendo un círculo perfecto del mismo radio ($R = 30\text{ km}$), desplazado $10\text{ km}$ a favor del viento** (en contra: $30 - 10 = 20\text{ km}$; a favor: $30 + 10 = 40\text{ km}$; a `90º` respecto a la posición actual: $\sqrt{30^2 - 10^2} = \mathbf{28{,}3\text{ km}}$, **menor** que `30 km`, y su semi-anchura máxima es exactamente `30 km` en $x = +10\text{ km}$). Sin embargo, `09_navegacion.py:403` usa la fórmula aproximada $r(\theta) = R_{\text{calma}}(\text{TAS} + W\cos\theta)/\text{TAS}$ (una **limaçon de Pascal**), lo que dibuja una curva **más alta que el círculo de aire en calma** ($y_{\max} = \mathbf{31{,}7\text{ km}} > 30\text{ km}$): visualmente sugiere que el viento cruzado **aumenta** el alcance lateral respecto al aire en calma, cuando en realidad **siempre lo reduce** por el ángulo de deriva! Además, `cap05:60` llama «óvalo» a lo que bajo TAS constante es un círculo desplazado (y en `07-planificacion-rendimiento/cap05:19` se describe también como «elipse»). *(Sólo si el piloto varía la velocidad según MacCready —acelerando contra el viento y frenando a favor según la polar— la huella deja de ser un círculo exacto, pero incluso entonces nunca supera los 30 km de alcance lateral respecto al aire en calma).*
2. **Aproximación de `GS` en `cap04:107, 122, 297`:** La fórmula exacta de velocidad suelo sobre la trayectoria deseada es $GS = TAS \cdot \cos(\text{WCA}) \pm V \cdot \cos\alpha$, donde $\alpha$ es el ángulo entre la **trayectoria (`TC`)** y el viento (no «el rumbo», como dice erróneamente `cap04:107`). La expresión $GS = TAS \pm V\cos\alpha$ es una buena regla mental sólo cuando el WCA es pequeño (`< 10º`). En el Ejercicio 4.6 (`cap04:264-303`), con `TAS = 70 kt`, viento `310º/20 kt` sobre `TC = 250º` (`WCA = 14,3º`), el libro obtiene `GS = 60 kt` y `ETE = 42 min`, cuando el triángulo exacto da **`GS = 57,8 kt`** (`70·cos 14,33° − 10`) y **`ETE = 43,6 min ≈ 44 min`** — un sesgo optimista de `+2,2 kt` sin advertir al alumno que está usando una aproximación.

**Impacto:** La figura de `cap05` induce un error de seguridad física (creer que con viento de costado se llega más lejos que en aire en calma), y `cap04` omite el dominio de validez de la fórmula mental de `GS` justo donde más importa en planeador (vientos fuertes respecto a la TAS).

**Evidencia:** Demostración geométrica y recálculo Python verificado (`r_exact(90°) = sqrt(30^2 - 10^2) = 28,284 km`; máximo vertical de la limaçon dibujada: `max(30*(1 + (1/3)*cos(th))*sin(th)) = 31,68 km` en `th = 72,7°`; Ejercicio 4.6 exacto: `WCA = arcsin(17,321/70) = 14,326°`, `GS = 70·cos(14,326°) − 10 = 57,823 kt`, `ETE = 42/57,823·60 = 43,58 min`). Consulta: `2026-12-11`.

**Propuesta:**
- En `tools/figuras/09_navegacion.py:400-407`, dibujar el cono con viento a TAS constante como el **círculo exacto de radio `r_calma = 30 km` centrado en `(+10, 0)`** (`x = 10 + 30*cos(th), y = 30*sin(th)`), de modo que corte el eje en `−20 km` y `+40 km` y muestre claramente que a 90° el alcance baja a `28,3 km`. Ajustar `cap05:60` («el círculo se desplaza a favor del viento: pierdes alcance tanto de cara como de costado y sólo ganas a favor»).
- En `cap04:107`, corregir «entre el rumbo» por «entre la trayectoria deseada (`TC`)». En `cap04:122` y `cap04:297`, añadir una frase breve señalando que $GS \approx TAS \pm V\cos\alpha$ es una aproximación mental excelente para derivas pequeñas (`< 10º`), mientras que con WCA grandes (como los `15º` del Ej. 4.6) el ángulo de deriva resta un par de nudos adicionales (`TAS·cos(WCA)` ≈ `58 kt` reales).

**Derivados afectados:** figura (`09-cap05-cono-de-alcance.png`, `tools/figuras/09_navegacion.py:400-407`), glosario (`glosario.qmd:39`), otro libro (`07-planificacion-rendimiento/cap05:19`, comprobar coherencia).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-09.md`.

---

#### [TEC-06] Error de proyección angular en el Ejercicio 6.2 (viento deducido del GNSS: `050º` publicado frente a `056º` exacto)

**Categoría:** técnica  
**Dimensiones afectadas:** técnica, pedagogía  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `09-navegacion/cap06-uso-de-gnss.qmd:94-114`

> `cap06:94`: Vuelas con la brújula estabilizada en un **rumbo verdadero de 090º** y una **TAS de 100 km/h**. El GNSS indica una **trayectoria de 097º** y una **velocidad suelo de 85 km/h**.  
> `cap06:99, 105, 111, 114`: $V_{cruzado} = \frac{7 \times 100}{60} \approx \text{11,7 km/h}$ […] $V_{frente} = TAS \cdot \cos 7^\circ - GS \approx \text{99,3} - 85 \approx \text{14,3 km/h}$ […] $V \approx 18\text{ km/h}$ […] $\arctan(\text{11,7}/\text{14,3}) \approx 39^\circ$ hacia la izquierda de 090º, es decir, viento de unos **050º / 18 km/h**.

**Problema:** El cálculo mezcla dos sistemas de ejes distintos:
1. $V_{\text{frente}} = \text{TAS}\cdot\cos 7^\circ - \text{GS} = 14{,}25\text{ km/h}$ y $V_{\text{cruzado}} = \text{TAS}\cdot\sin 7^\circ = 12{,}19\text{ km/h}$ (aproximado por `7×100/60 = 11,67`) son las componentes del viento proyectadas sobre la **trayectoria `097º`**, no sobre el rumbo `090º`.
2. Por tanto, el ángulo $\arctan(12{,}19 / 14{,}25) = 40{,}5^\circ$ (o `39,3°` con `11,7`) debe restarse de **`097º`**, no de **`090º`** (`097° − 40,5° = 056,5° ≈ 056°`).
3. Si se proyecta respecto al **morro (`090º`)** como anuncia el texto, las componentes exactas son $V_{\text{cruz}\perp\text{TH}} = \text{GS}\cdot\sin 7^\circ = 10{,}36\text{ km/h}$ y $V_{\text{frente}\parallel\text{TH}} = \text{TAS} - \text{GS}\cdot\cos 7^\circ = 15{,}63\text{ km/h}$, que dan $\arctan(10{,}36/15{,}63) = 33{,}5^\circ$ a la izquierda de `090º` → **`056,5º / 18,8 km/h`** (≈ **`056º / 19 km/h`**).

Al restar el ángulo respecto a la trayectoria desde el rumbo, el libro pierde exactamente los `7º` de deriva y publica `050º` (`−6,5º` de error). *(Además, el enunciado dice «con la brújula estabilizada en un rumbo verdadero de 090º», cuando la brújula marca rumbo de brújula, no verdadero; conviene decir «rumbo verdadero de 090º (ya corregido de variación y desvío)».)*

**Impacto:** El alumno que compruebe el ejercicio con un computador E6B o con un triángulo vectorial exacto obtiene `056º / 19 km/h` y no puede reproducir el `050º / 18 km/h` del libro.

**Evidencia:** Recálculo vectorial exacto: $\vec{V}_{\text{TAS}} = (100, 0)$, $\vec{V}_{\text{GS}} = (85\sin 97^\circ, 85\cos 97^\circ) = (84{,}366, -10{,}359)$; $\vec{W}_{\text{desde}} = \vec{V}_{\text{TAS}} - \vec{V}_{\text{GS}} = (15{,}634, 10{,}359)$ → módulo $\sqrt{15{,}634^2 + 10{,}359^2} = \mathbf{18{,}75\text{ km/h}}$, dirección $\operatorname{atan2}(15{,}634, 10{,}359) = \mathbf{056{,}47^\circ}$. Consulta: `2026-12-11`.

**Propuesta:** Corregir la línea `cap06:114` para restar el ángulo respecto a la **trayectoria `097º`** (manteniendo el método sencillo de `1-en-60`): `097° − 39° ≈ 058°` (o usando las componentes exactas sobre `090º`: $V_{\text{cruz}} \approx 7 \times 85 / 60 \approx 10\text{ km/h}$, $V_{\text{frente}} \approx 100 - 85 = 15\text{ km/h}$, $V \approx 18\text{ km/h}$, $\arctan(10/15) \approx 34^\circ$ a la izquierda de `090º` → **`056º / 18–19 km/h`** — ¡fíjate que con `GS` en la fórmula 1-en-60 y `TAS − GS` la cuenta mental es todavía más simple y clava el valor exacto `056º`!).

**Derivados afectados:** ninguno.

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-09.md`.

---

#### [NOR-01] Obligación legal del transpondedor (`SERA.13001`) rebajada a «práctica correcta» y contradicción directa con el Libro 1 cap. 7 y `AIP España ENR 1.6`

**Categoría:** normativa  
**Dimensiones afectadas:** normativa, técnica, coherencia  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `09-navegacion/cap07-uso-de-ats.qmd:44, 135`; `tools/anki/mazos/09-navegacion/cap07.yml:46-57`; derivado en `04-comunicaciones/cap07-principios-generales-de-propagacion-vhf-y-asignacion-de-frecuencias.qmd:87, 103`

> `cap07:44`: Si tu transpondedor está instalado y operativo, la práctica correcta es **mantenerlo encendido y en modo "ALT"** (transmisión de altitud) para que el radar te vea. Su uso es **obligatorio en las zonas de uso de transpondedor (TMZ) y allí donde lo exijan la clase de espacio aéreo o el AIP-España (ENR 1.6)** —las clases A y C lo requieren, y la D generalmente; véase la tabla del **Libro 1 — Derecho Aéreo y Procedimientos de Control de Tránsito Aéreo (ATC)**, capítulo 7— […] Solo en planeadores con batería muy limitada cabe valorar apagarlo fuera de esos espacios, y siempre como decisión deliberada.

**Problema:** Hay dos errores normativos y una contradicción interna grave con el volumen hermano al que remite:
1. **Obligación vs. consejo (`SERA.13001(a)` y `(c)`):** Llevar encendido un transpondedor SSR operativo **no es sólo «la práctica correcta»**: es una **obligación legal** (*«el piloto lo utilizará en todo momento durante el vuelo, independientemente de si la aeronave se encuentra o no en un espacio aéreo en el que se utiliza el SSR con fines ATS»*). Y la posibilidad de no llevarlo encendido en planeadores con batería limitada fuera de espacios obligatorios no es una mera «valoración deliberada», sino la **exención legal expresa** de `SERA.13001(c)` (*«las aeronaves que no dispongan de suministro eléctrico suficiente quedan exentas del requisito de utilizar el transpondedor en todo momento»*, salvo en espacio designado de uso obligatorio).
2. **Contradicción con `AIP España ENR 1.6` y con el propio Libro 1 cap. 7:** Afirma que «las clases A y C lo requieren, y la D generalmente» y remite a `01-derecho-aereo-atc/cap07`. Sin embargo, **`01-derecho-aereo-atc/cap07:37`** (ya alineado con `AIP España ENR 1.6`) establece exactamente lo contrario: *«**El transpondedor no depende de la clase de espacio.** En España es obligatorio, salvo las excepciones que conceda la Dirección General de Aviación Civil, en tres casos: a **FL145 o superior**, dentro de los TMA de Madrid, Zaragoza, Sevilla, Barcelona, Palma, Valencia y Canarias a cualquier nivel, y en las **TMZ** (AIP España, ENR 1.6).»*

**Impacto:** El alumno aprende un criterio normativo falso sobre cuándo es obligatorio llevar/encender el transpondedor en España (por ejemplo, puede creer que en un CTR/TMA clase D fuera de los 7 TMA o en espacio clase G por encima de FL145 en onda rige la regla de «clase de espacio»), y encuentra una contradicción frontal entre el Libro 9 (y el Libro 4) y el Libro 1.

**Evidencia:**
- Reglamento de Ejecución (UE) n.º 923/2012 (SERA, consolidado a 2025-05-01, `recursos/fuentes/ue/reg-923-2012-sera-consol-2025-05-01.pdf`), `SERA.13001(a)` y `(c)` (p. 70).
- AIP España (ENAIRE), `ENR 1.6`, apartado `2.1 Uso del transpondedor` (`recursos/fuentes/aip/aip-espana-ENR_1_6_es.pdf`, AIRAC AMDT 02/26): obligatorio en FIR/UIR Madrid, Barcelona y Canarias a ≥ FL145; TMA de Madrid, Zaragoza, Sevilla, Barcelona, Palma de Mallorca, Valencia (+ delegados) y Canarias a cualquier nivel; y TMZ.
- Contraste interno con `01-derecho-aereo-atc/cap07-reglamentacion-de-transito-aereo-estructura-del-espacio-aereo.qmd:37`. Consulta: `2026-12-11`.

**Propuesta:** Sustituir el contenido de `cap07:44` (y propagar a `cap07:135`, `cap07.yml:46-57` y `04-comunicaciones/cap07:87, 103`) para:
1. Citar **`SERA.13001(a)`**: si el planeador lleva transpondedor SSR operativo, es **obligatorio** llevarlo encendido (con transmisión de altitud / modo ALT) durante todo el vuelo; sólo las aeronaves sin suministro eléctrico suficiente están exentas fuera de zonas de uso obligatorio (`SERA.13001(c)`).
2. Alinear los supuestos obligatorios en España con `AIP España ENR 1.6` y `Libro 1, cap. 7`: a **FL145 o superior** (clave en vuelos de onda), dentro de los **TMA** de Madrid, Zaragoza, Sevilla, Barcelona, Palma de Mallorca, Valencia y Canarias a cualquier nivel, y en las **TMZ** (salvo exención expresa de la DGAC).

**Derivados afectados:** resumen (`cap07:135`), Anki (`cap07.yml:46-57`), otro libro (`04-comunicaciones/cap07-principios-generales-de-propagacion-vhf-y-asignacion-de-frecuencias.qmd:87, 103` y su Anki si aplica), banco de examen local (`examenes/lecciones/09-navegacion-leccion-07.md:245-251` — revisar cita textual).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-09.md` (y `CHANGELOG-04.md` al corregir el Libro 4).

---

#### [NOR-02] Presentación de planes de vuelo (FPL) y briefing meteorológico atribuidos erróneamente a «Insignia VFR» en lugar de ICARO / ARO y AEMET

**Categoría:** normativa  
**Dimensiones afectadas:** normativa, técnica, coherencia  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `09-navegacion/cap07-uso-de-ats.qmd:59-65, 140`; `tools/anki/mazos/09-navegacion/cap07.yml:111-121`

> `cap07:59-61`: En España, el servicio oficial para el VFR es **Insignia VFR**, de ENAIRE. Desde ahí se hace el briefing previo —NOTAM de la ruta y de los aeródromos, meteorología— y se presenta el plan de vuelo: `https://insigniavfr.enaire.es/`  
> `cap07:140`: **Fuentes oficiales**: los NOTAM y el plan de vuelo, en **Insignia VFR** de ENAIRE; las cartas, en el AIP.

**Problema:** El capítulo confunde las dos plataformas oficiales de ENAIRE y añade la meteorología oficial donde no corresponde:
1. **Presentación del FPL:** Según `AIP España ENR 1.10` (AIRAC AMDT 11/26), en España la presentación del plan de vuelo (FPL) y sus mensajes asociados (`DEP`, `DLA`, `CHG`, `CNL`) se realiza a través de **ICARO** (`https://notampib.enaire.es`, o la app de ICARO) —previo registro— o ante la **Oficina ARO** correspondiente (y por radio en vuelo como `AFIL` en casos excepcionales), **no** en `insigniavfr.enaire.es`.
2. **Papel real de Insignia VFR:** `Insignia VFR` es el visor cartográfico oficial interactivo de ENAIRE para consultar el AIP/espacio aéreo VFR con capa de NOTAM integrada (conectada con ICARO).
3. **Meteorología oficial:** La fuente meteorológica aeronáutica oficial en España es **AEMET / AMA** (*Autoservicio Meteorológico Aeronáutico*), no Insignia VFR.

**Impacto:** El alumno que intente presentar un FPL en `insigniavfr.enaire.es` siguiendo el manual (y memorizándolo en Anki) no encontrará allí la presentación del plan de vuelo y desconocerá el sistema oficial **ICARO** exigido por el AIP España.

**Evidencia:** AIP España (ENAIRE), `ENR 1.10` (`recursos/fuentes/aip/aip-espana-ENR_1_10_es.pdf`, AIRAC AMDT 11/26, «PRESENTACIÓN DEL PLAN DE VUELO»: *«1. A través de la página web de ICARO (https://notampib.enaire.es) o en la App de ICARO para dispositivos móviles Android e iOS, o en la Oficina de Notificación de los Servicios de Tránsito Aéreo (ARO)…»*) y documentación oficial de ENAIRE sobre Insignia VFR e ICARO XXI (<https://insigniavfr.enaire.es/>, <https://notampib.enaire.es>). Consulta: `2026-12-11`.

**Propuesta:** Corregir `cap07:59-65`, `cap07:140` y `cap07.yml:111-121` separando con claridad las fuentes oficiales en España:
- **Cartas y espacio aéreo VFR (con capa NOTAM):** AIP España y visor **Insignia VFR** de ENAIRE (`https://insigniavfr.enaire.es/`).
- **Boletines NOTAM (PIB) y presentación de planes de vuelo (FPL y mensajes asociados):** portal/app **ICARO** de ENAIRE (`https://notampib.enaire.es/`) o la **Oficina ARO** correspondiente.
- **Meteorología aeronáutica oficial:** **AEMET / AMA** (enlazado con el Libro 3).

**Derivados afectados:** resumen (`cap07:140`), Anki (`cap07.yml:111-121`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-09.md`.

---

#### [NOR-03] Cita normativa errónea: atribuye a `SERA.8001` la clasificación y requisitos VFR por clase de espacio aéreo (`SERA.6001` y Apéndice 4)

**Categoría:** normativa  
**Dimensiones afectadas:** normativa, coherencia  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `09-navegacion/cap07-uso-de-ats.qmd:81`; `tools/anki/mazos/09-navegacion/cap07.yml:91-100`

> `cap07:81`: Resumen de servicios al VFR según **SERA.8001**: en **C y D** hay autorización ATC y radio obligatoria; en **E** ni autorización ni radio (solo información de tráfico si la hay); en **F y G** solo servicio de información de vuelo.  
> `cap07.yml:99`: *Fundamento: SERA.8001.*

**Problema:** El precepto citado es incorrecto. **`SERA.8001`** (*Aplicación del servicio de control de tránsito aéreo*) únicamente enumera a qué vuelos se suministra control ATC (IFR en A–E, VFR en B–D, VFR especiales y aeródromos controlados), sin mencionar ni autorizaciones, ni radio obligatoria, ni las clases F y G, ni la información de tráfico en clase E. La clasificación de los espacios aéreos A–G, la exigencia de autorización ATC y comunicación bilateral, la separación y los servicios al VFR en cada clase están en **`SERA.6001` y el Apéndice 4 de SERA** (y el FIS en `SERA.9001`), exactamente como sí cita correctamente el `Libro 1, cap. 7` (`01-derecho-aereo-atc/cap07:22`).

**Impacto:** El alumno memoriza (vía recuadro `Normativa` y tarjeta Anki) un número de artículo falso de SERA y pierde trazabilidad con la norma real y con el Libro 1.

**Evidencia:** Reglamento de Ejecución (UE) n.º 923/2012 (SERA, consolidado a 2025-05-01, `recursos/fuentes/ue/reg-923-2012-sera-consol-2025-05-01.pdf`), `SERA.6001` (pp. 40–42), Apéndice 4 y `SERA.8001` (p. 44). Contraste interno con `01-derecho-aereo-atc/cap07:22` y `examenes/oficial/09-navegacion-examen-50.md:2121, 2164`. Consulta: `2026-12-11`.

**Propuesta:** Sustituir `SERA.8001` por **`SERA.6001` (y Apéndice 4)** en `cap07:81` y `cap07.yml:99`.

**Derivados afectados:** Anki (`cap07.yml:99`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-09.md`.

---

### Media

#### [PED-01] Explicación invertida del «préstamo de un grado» en la resta sexagesimal del Ejercicio 1.1

**Categoría:** pedagógica  
**Dimensiones afectadas:** pedagogía, técnica  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `09-navegacion/cap01-fundamentos-de-navegacion.qmd:46-52`

> `cap01:46-52`: el primero en **41º 30' N** y el segundo en **40º 12' N**. […] **Como el segundo tiene menos minutos que el primero, tomamos prestado un grado (60 minutos):** $41^\circ 30' - 40^\circ 12' = 1^\circ 18' = 60 + 18 = 78'$.

**Problema:** En `41º 30' − 40º 12'`, el minuendo (`30'`) tiene **más** minutos que el sustraendo (`12'`), así que **no se toma prestado ningún grado** (`41 − 40 = 1º` y `30 − 12 = 18'`, y después se convierte `1º 18'` a `60 + 18 = 78'`). El préstamo de 1º (60') sólo se necesita al revés, cuando el sustraendo tiene *más* minutos que el minuendo (p. ej. `41º 12' − 40º 30' = 40º 72' − 40º 30' = 42'`).

**Impacto:** Confunde a alumnos que aprenden a restar latitudes en base sexagesimal y hace menos creíble una explicación pensada precisamente para evitar errores de base 60.

**Evidencia:** Aritmética sexagesimal directa (`30' > 12'`; `41° 30' − 40° 12' = 1° 18' = 78'`). Consulta: `2026-12-11`.

**Propuesta:** O bien cambiar los minutos del enunciado para que realmente requiera préstamo (p. ej. `41º 12' N` y `39º 54' N`, manteniendo `1º 18' = 78 NM` y toda la continuación igual: `41º 12' = 40º 72'`, `40º 72' − 39º 54' = 1º 18'`), o bien corregir el texto de `cap01:48` a: *«Restamos grados y minutos por separado y convertimos el grado sobrante en 60 minutos»*.

**Derivados afectados:** ninguno.

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-09.md`.

---

#### [NOR-04] Alcance normativo de la brújula y tablilla de desvíos (`CS 22.1327/1547`, `SAO.IDE.105`) y condición de Hemisferio Norte en errores dinámicos

**Categoría:** normativa  
**Dimensiones afectadas:** normativa, técnica, pedagogía  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `09-navegacion/cap02-magnetismo-y-brujulas.qmd:41, 66, 95-140`

> `cap02:41`: Para compensarlo, cada aeronave debe tener una **Tablilla de Desvíos** instalada a la vista del piloto.  
> `cap02:66`: Un salto brusco entre dos filas contiguas, o desvíos de más de 10º, no son un dato: son un aviso…  
> `cap02:97-137`: Viraje al Norte / Sur y ANDS (sin indicar que rigen en el Hemisferio Norte).

**Problema:**
1. En certificación de planeadores (**`CS 22.1547`**), la tablilla de desvíos en incrementos ≤ 30º es obligatoria **salvo que el desvío sea inferior a `5º` en todos los rumbos**, mientras que **`CS 22.1327(b)`** fija el límite de certificación en **`10º`** en vuelo nivelado (y hasta **`15º`** con la radio transmitiendo o el motor en marcha en un motovelero) — fundamento normativo exacto que conviene citar en `cap02:66`. Además, **`SAO.IDE.105(a)(4)`** exige brújula magnética en VFR diurno únicamente en planeadores motorizados (en planeadores puros sólo cuando aplica `SAO.IDE.105(b)`: vuelo en nubes, nocturno o condiciones donde no pueda mantenerse la trayectoria sin instrumentos adicionales).
2. Ni `cap02:95-140`, ni el resumen, ni el glosario advierten que las reglas **NO me paso / SÍ me paso** y **ANDS** sólo son válidas en el **Hemisferio Norte** (en el Hemisferio Sur la inclinación del campo se invierte hacia arriba y ambos errores se invierten) y que la magnitud del error de viraje aumenta con el ángulo de alabeo (en virajes suaves de navegación a 40º N ronda `30º–35º` según `FAA PHAK` p. 8-26; en térmicas a `35º–45º` de alabeo la brújula queda prácticamente inutilizable).

**Impacto:** El alumno puede sobre-generalizar una exigencia de `CS-22`/`Part-SAO` en preguntas normativas del examen y desconoce el dominio de validez hemisférico y de alabeo de los errores dinámicos.

**Evidencia:** EASA *Easy Access Rules for Sailplanes* (nov. 2022, `recursos/fuentes/easa/easa-easy-access-rules-sailplanes-2022-11.pdf`), `SAO.IDE.105(a)(4)` y `(b)` (pp. 48–49), `CS 22.1327(b)` (p. 257) y `CS 22.1547` (p. 266); FAA PHAK (`FAA-H-8083-25C`, p. 8-26). Consulta: `2026-12-11`.

**Propuesta:** Precisar en `cap02:41, 66` las referencias a `CS 22.1327(b)` (`≤ 10º` nivelado; `≤ 15º` con radio/motor) y `CS 22.1547` (tablilla obligatoria si el desvío alcanza `5º` en algún rumbo, aunque buena práctica llevarla siempre), mencionar brevemente `SAO.IDE.105(a)(4)`, y añadir en `cap02:93` que las reglas del capítulo corresponden al **Hemisferio Norte** y a virajes de alabeo moderado.

**Derivados afectados:** glosario (`glosario.qmd:20-21, 59-60`), Anki (`cap02.yml:48-58`), banco de examen local (`examenes/lecciones/09-navegacion-leccion-02.md:159`, que atribuye la tablilla a `CS 22.1327` en vez de `CS 22.1547`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-09.md`.

---

#### [TEC-07] Precisiones cartográficas en `cap03`: Mercator vs. UTM, fuga de «paralelos estándar» al post-it y naturaleza de la AMA

**Categoría:** técnica  
**Dimensiones afectadas:** técnica, pedagogía, coherencia  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `09-navegacion/cap03-cartas-aeronauticas.qmd:16, 21, 118-120, 145`

> `cap03:16`: Las **cilíndricas** (como la Mercator/UTM) mantienen los rumbos como líneas rectas pero deforman mucho las distancias al alejarse del ecuador  
> `cap03:21`: **Escala constante**: Podemos usar una regla de navegación en cualquier parte de la carta  
> `cap03:145`: La escala es prácticamente constante entre los dos paralelos estándar de la proyección (la zona útil de la carta).

**Problema:**
1. **Mercator vs. UTM (`cap03:16`):** La proyección **UTM** es una *Mercator Transversa* (cilindro tangente a un meridiano, no al ecuador), donde las loxodrómicas **no** son líneas rectas ni la escala se deforma al alejarse del ecuador sino al alejarse del meridiano central del huso. Sólo la **Mercator normal** cumple la propiedad descrita.
2. **Fuga cuerpo → post-it (`cap03:21` vs. `cap03:145`):** El cuerpo promete «Escala constante» sin matiz y sin explicar qué son los **dos paralelos estándar**, que aparecen por primera vez en el resumen (`cap03:145`) y en Anki (`cap03.yml:19-20`).
3. **Naturaleza de la AMA (`cap03:118-120`):** El recuadro de AMA lleva etiqueta `Normativa`, pero no distingue entre la AMA (margen de franqueamiento de obstáculos en cuadrícula de `30' × 30'`, pensado principalmente para IMC/emergencias, con `2.000 ft` en zonas montañosas —habitualmente elevaciones `> 5.000 ft`— y `1.000 ft` en el resto) y las **alturas mínimas VFR legales** de `SERA.5005(f)` (`500 ft` AGL general / `1.000 ft` sobre aglomeraciones, con excepción de vuelo de ladera/aterrizaje). Un alumno puede pensar erróneamente que en VFR es ilegal volar por debajo de la AMA.

**Impacto:** Consolida una confusión cartográfica (UTM ≠ Mercator normal), rompe la regla de no introducir términos nuevos en el post-it y puede inducir a confundir la AMA con el mínimo legal VFR.

**Evidencia:** OACI Anexo 4 (*Cartas aeronáuticas*) y `SERA.5005(f)` (`recursos/fuentes/ue/reg-923-2012-sera-consol-2025-05-01.pdf`). Consulta: `2026-12-11`.

**Propuesta:**
- En `cap03:16`, eliminar `/UTM` (dejar «como la Mercator clásica»).
- En `cap03:21`, introducir la explicación de «escala prácticamente constante entre los dos paralelos estándar» en el cuerpo antes de que aparezca en el post-it.
- En `cap03:118-120`, cambiar la etiqueta del recuadro de `Normativa` a `Seguridad` (o aclarar dentro que la AMA no sustituye ni eleva los mínimos legales VFR de `SERA.5005(f)`, sino que es la referencia segura de franqueamiento si pierdes visibilidad o cruzas terreno complejo).

**Derivados afectados:** ninguno si el post-it y Anki conservan «paralelos estándar».

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-09.md`.

---

#### [TEC-08] Explicación incompleta de la discrepancia altitud GNSS vs. barométrica (omisión de temperatura ISA y QNH) y precisión sobre los 3 satélites

**Categoría:** técnica  
**Dimensiones afectadas:** técnica, pedagogía  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `09-navegacion/cap06-uso-de-gnss.qmd:16, 31`; `09-navegacion/glosario.qmd:11-12`

> `cap06:16`: Con tres satélites sabría dónde estás sobre el mapa, pero no sabría a qué altura vuelas.  
> `cap06:31`: El GNSS da una altitud **geométrica**, medida sobre el elipsoide de referencia del WGS-84 […] la diferencia entre el elipsoide y el nivel medio del mar ronda los **50 metros** en la Península, y a eso se suma el error propio de la medida vertical del GNSS

**Problema:**
1. **Altitud GNSS vs. barométrica (`cap06:31`, `glosario:11-12`):** El valor de ~50 m para la ondulación del geoide en la Península Ibérica (`40–60 m` en `EGM08-REDNAP`) es correcto, pero la explicación es incompleta en la práctica moderna: casi todos los ordenadores de planeo y apps GNSS actuales aplican ya el modelo del **geoide** y muestran altitud geométrica sobre el nivel medio del mar (**MSL**), **y aun así NO coinciden con el altímetro barométrico**. La razón física fundamental en vuelo de verano es que la altitud barométrica depende de la **temperatura real frente a la atmósfera estándar ISA** (y del **QNH** local o `1013 hPa` por encima de la altitud de transición): un día caluroso de julio (`ISA +15 °C`) a `3.000 m` hace que la altitud geométrica MSL del GNSS sea unos **`+150–180 m` mayor** que la altitud de presión/barométrica. Si el alumno cree que la diferencia se debe sólo a los 50 m del elipsoide y ve que su ordenador ya corrige el geoide, puede fiarse erróneamente del GNSS cerca de un TMA o nivel de vuelo.
2. **Tres satélites (`cap06:16`):** En rigor, con tres satélites un receptor sólo puede dar una posición 2D **asumiendo una altitud fija** (conocida o barométrica), porque sigue teniendo tres incógnitas (`latitud, longitud, error del reloj del receptor`). El párrafo de `cap06:23` explica muy bien la 4.ª incógnita del reloj, pero contradice ligeramente la frase intuitiva de `cap06:16`.

**Impacto:** El alumno puede creer que un receptor GNSS configurado en «MSL (geoide)» ya equivale al altímetro barométrico, justo en los días térmicos calurosos en que la divergencia por temperatura es mayor.

**Evidencia:** IGN España, modelo oficial `EGM08-REDNAP` (ondulación del geoide `40–60 m` en la Península) y física de la altimetría barométrica (~4 % de error de altitud verdadera por cada `10 °C` de desviación respecto a ISA, Libro 3 / Libro 8). Consulta: `2026-12-11`.

**Propuesta:** En `cap06:31` (y brevemente en `glosario:11-12`), añadir que, **incluso cuando el receptor corrige el geoide y muestra altitud MSL**, la altitud GNSS sigue siendo **geométrica** y no coincide con la barométrica del altímetro (que depende del QNH/1013 hPa y de la temperatura real frente a ISA —en verano en altura las diferencias superan fácilmente los `100–150 m`—). En `cap06:16`, matizar: *«Con tres satélites sólo podría estimar una posición en el mapa asumiendo una altitud fija»*.

**Derivados afectados:** glosario (`glosario.qmd:11-12`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-09.md`.

---

#### [SYL-01] Lagunas de cobertura examinable (`AMC1 SFCL.130` 9.1–9.7) y omisión del formato de examen (`20 preguntas / 75 min`) en el apéndice

**Categoría:** syllabus  
**Dimensiones afectadas:** syllabus, pedagogía, técnica  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `09-navegacion/apendice-syllabus-oficial-easa---navegacion.qmd:1-14`; `cap02`; `cap03`; `cap04:127`; `cap06`; `cap07:52, 67, 86-93`

> `apendice:3`: El siguiente programa de estudios (Syllabus) corresponde a la asignatura de **Navegación** para la obtención de la licencia de piloto de planeador (SPL), conforme al AMC1 SFCL.130.

**Problema:** Aunque la correspondencia 1 a 1 con los 7 epígrafes de `AMC1 SFCL.130` es muy buena, faltan contenidos concretos frecuentemente evaluados en el examen de Navegación SPL (`AMC1 SFCL.135`: **20 preguntas, 75 minutos**, la prueba más extensa de toda la licencia):
1. **Apéndice del syllabus (`apendice:1-14`):** No indica que Navegación pertenece a las asignaturas **específicas de planeadores** (`SFCL.135(a)(2)(v)`) ni su estructura oficial de examen (**20 preguntas de opción múltiple en 75 minutos**, con mínimo del 75 % para aprobar según `SFCL.135(c)(1)` y `AMC1 SFCL.135(c)`).
2. **Viento verdadero vs. viento magnético (`cap02` / `cap04`):** El manual nunca enseña la regla fundamental de examen: el viento dado en partes de superficie (**METAR, ATIS, TWR**) es **magnético** (o en texto METAR verdadero y hablado magnético — precisar: en METAR/TAF escritos y mapas de viento en altura el viento es **verdadero**; en ATIS y comunicaciones habladas TWR/AFIS es **magnético**). No saber esto provoca errores sistemáticos en los ejercicios de estima con carta.
3. **Cartas (`cap03`):** Faltan en la simbología los **puntos de notificación VFR** (triángulo relleno obligatorio / hueco facultativo), la distinción básica de símbolos de aeródromo civil/militar/restringido/ULM y el grafismo de **RMZ/TMZ** en la carta VFR 1:500.000.
4. **Regla del reloj (`cap04:127`):** No declara explícitamente que la regla del reloj (`15° → 0,25`, `30° → 0,5`, `45° → 0,7`, `60° → 1`) aproxima el **seno** (es decir, la componente **cruzada**, y el ángulo complementario la de frente/cola), y escribe «45º tres cuartos (0,7)» mezclando `0,75` con `0,7` (`sin 45° = 0,707`).
5. **GNSS (`cap06`):** No menciona **EGNOS / SBAS** (sistema europeo de aumentación que mejora precisión e integridad), **RAIM** (supervisión autónoma de integridad en el receptor, que requiere `5` satélites para detectar un fallo y `6` para aislarlo), ni las interferencias intencionadas (*jamming* y *spoofing*), relevantes hoy en Europa.
6. **ATS y FPL (`cap07:52, 67, 86-93`):**
   - `cap07:52` omite dos supuestos de `SERA.4001(b)` (áreas/rutas designadas por la autoridad —que sí aparecen en `glosario:81`— y vuelos nocturnos fuera de las proximidades del aeródromo, `SERA.4001(b)(3)–(6)`).
   - `cap07:67` enumera `DEP`, `DLA`, `CHG`, `CNL` pero omite **`ARR`** (aviso de llegada) y no da los umbrales de demora de `AIP España ENR 1.10` (`> 30 min` para VFR controlado y `> 60 min` para VFR no controlado, tras los cuales el FPL se cancela automáticamente) ni la antelación en vuelo (`AFIL`: al menos `10 min` antes del punto de entrada).
   - `cap07:30-45` omite la regla expresa de `SERA.13001(b)` (**no activar `IDENT`** sin instrucción ATC).
   - `cap07:86-93` omite en la tabla el **asesoramiento anticolisión a petición** en clases C y D y la limitación de velocidad (`250 kt IAS` por debajo de `FL100` en C, D y E, `SERA.6001`).

**Impacto:** El alumno llega al examen oficial de 75 minutos sin haber repasado varias preguntas clásicas de la asignatura (viento verdadero/magnético, RAIM/EGNOS, umbrales `DLA`, `IDENT`, puntos de notificación VFR) y desconoce la duración y número de preguntas de la prueba.

**Evidencia:** EASA *Easy Access Rules for Sailplanes* (`recursos/fuentes/easa/easa-easy-access-rules-sailplanes-2022-11.pdf`), `SFCL.135(a)(2)(v)` y `(c)(1)` (pp. 75–76) y `AMC1 SFCL.135(c)` (p. 77: `Navigation: 20 questions, 75 minutes`); `SERA.4001(b)`, `SERA.6001`, `SERA.13001(b)` (`recursos/fuentes/ue/reg-923-2012-sera-consol-2025-05-01.pdf`); `AIP España ENR 1.10` (`recursos/fuentes/aip/aip-espana-ENR_1_10_es.pdf`, L82–87 y L2607–2611). Consulta: `2026-12-11`.

**Propuesta:** Añadir un recuadro o párrafo breve en el apéndice con el formato oficial (`20 preguntas, 75 min, 75 % para aprobar`) y completar de forma concisa los seis puntos citados en los capítulos 3, 4, 6 y 7 sin perder la brevedad actual del libro.

**Derivados afectados:** apéndice del syllabus, `cap03`, `cap04`, `cap06`, `cap07`, y eventualmente nuevas tarjetas Anki de repaso.

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-09.md`.

---

#### [PED-02] Imprecisión terminológica (`dog-leg` vs. *aiming off*), redondeo optimista en `cap04:60` y fraseología UOP en `cap05:176`

**Categoría:** pedagógica  
**Dimensiones afectadas:** pedagogía, técnica  
**Severidad:** media  
**Confianza:** alta *(en `dog-leg` y `8 km`)* / moderada *(en fraseología UOP)*  
**Verificación:** parcial *(terminología y cálculo confirmados; fraseología UOP para planeador VFR requiere experto `FI(S)` / ATC)*  
**Ubicación:** `09-navegacion/cap04-navegacion-por-estima.qmd:60`; `09-navegacion/cap05-navegacion-en-vuelo.qmd:155, 176`; `09-navegacion/glosario.qmd:62`; `tools/anki/mazos/09-navegacion/cap04.yml:98-99`; `tools/anki/mazos/09-navegacion/cap05.yml:102`

> `cap04:60`: un error de 5 grados puede sacarte de ruta 8 km tras volar 100 km.  
> `cap05:155`: La solución clásica se llama **error deliberado** (*deliberate error* o *dog-leg*)  
> `cap05:176`: Si tienes radio y estás en contacto con un servicio ATC, no dudes en preguntar: "Madrid, EC-XYZ, dudo de mi posición, solicito vector o confirmación".

**Problema:**
1. **`dog-leg` vs. *aiming off* (`cap05:155`, `glosario:62`):** En terminología aeronáutica anglosajona (OACI/UK CAA/FAA), apuntar intencionadamente a un lado de una referencia lineal para saber sin duda hacia qué lado girar se llama ***aiming off*** (o *deliberate offset* / *deliberate error*). El término ***dog-leg*** designa otra maniobra distinta: una trayectoria quebrada con un punto de viraje intermedio para rodear un obstáculo, una zona restringida o corregir una deriva grande.
2. **Redondeo de `5º` en `100 km` (`cap04:60`, `cap04.yml:98-99`):** $100 \cdot \sin 5^\circ = 8{,}72\text{ km}$ (casi **9 km**; por la regla 1-en-60, $5 \times 100 / 60 = 8{,}33\text{ km}$). Redondear a `8 km` subestima el desvío real casi en un 10 %, a diferencia de `cap02:34` que sí redondea bien `3,49 → 3,5 km`.
3. **Fraseología ante incertidumbre de posición (`cap05:176`, `cap05.yml:102`):** El ejemplo llama simplemente `"Madrid"` (sin sufijo de dependencia: `Madrid Información` o `Madrid Control`) y pide `"vector"` (guía vectorial radar, que sólo proporcionan dependencias con servicio de vigilancia radar autorizado para VFR, no un servicio puramente procedimental). Además, en situación real de pérdida de orientación con peligro inminente existe la llamada `PAN PAN` (Libro 4).

**Impacto:** El alumno aprende un equivalente inglés equivocado (`dog-leg`) que puede confundirle al leer documentación o exámenes en inglés, y utiliza una llamada radio incompleta en una situación real de UOP.

**Evidencia:** Trigonometría directa (`100·sin 5° = 8,716 km`); manuales de navegación VFR (UK CAA / FAA PHAK: *aiming off* vs. *dog-leg*); AESA *Guía de Fraseología* (`recursos/fuentes/espana/aesa-guia-fraseologia-a-asa-fras-01.pdf`) y `AIP España ENR 1.6` (guía vectorial VFR). Consulta: `2026-12-11`.

**Propuesta:**
- En `cap05:155` y `glosario:62`, sustituir `*dog-leg*` por ***aiming off*** (o *deliberate offset*).
- En `cap04:60` y `cap04.yml:99`, cambiar «8 km» por «casi 9 km» (`8,7 km`).
- En `cap05:176` y `cap05.yml:102`, someter a validación de un **`FI(S)` / especialista en comunicaciones** la fraseología exacta recomendada para un planeador VFR en España ante UOP (ej. `"Madrid Información, EC-XYZ, posición incierta, solicito asistencia de posición"` o mención al sufijo de la dependencia y a `PAN PAN` si la situación compromete la seguridad).

**Derivados afectados:** glosario (`glosario.qmd:62`), Anki (`cap04.yml:98-99`, `cap05.yml:102`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-09.md`.

---

#### [COH-02] Defectos visuales menores en figuras secundarias, ausencia total de `fig-alt` (0/14) y bibliografía incompleta para Navegación

**Categoría:** coherencia  
**Dimensiones afectadas:** editorial, coherencia, pedagogía  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `09-navegacion/cap01`…`cap07` (14 figuras); `09-navegacion/cap07-uso-de-ats.qmd:19, 69`; `09-navegacion/bibliografia.qmd:41`

> `cap02:43`: `![Ejemplo de Tablilla de Desvíos de una brújula](imagenes/09-cap02-tablilla-desvios.jpg){#fig-09-cap02-tablilla-desvios}`  
> `cap07:19, 69`: Interactuarás con ellos en aeródromos controlados y espacios aéreos de clase C y D (@fig-09-cap07-control-aereo). […] `![Imagen de la Torre de Control de un aeródromo, pero la presencia de una torre no quiere decir que sea controlado.](imagenes/09-cap07-atc.jpg){#fig-09-cap07-control-aereo}`  
> `bibliografia.qmd:41`: Los más relevantes para el piloto de planeador son los anexos 1, 2, 3, 7, 8, 11, 12, 13, 14 y 15, y los anexos 17 y 18.

**Problema:**
1. **Figuras secundarias con pequeños defectos:**
   - `09-cap02-tablilla-desvios.jpg` (`cap02:43`): está en **alemán** (`für`, `steuer`, `Datum 13.5.2013`, `HS FLIEGER`), con cifras distintas a `@tbl-09-cap02-tablilla-desvios` y un salto hasta `+9º` en `240 → 249` (rozando el umbral sospechoso de `10º` del recuadro `cap02:66`).
   - `09-cap02-tres-nortes.png`: el texto `variación 3º W` pisa la flecha roja de `Norte de la brújula`.
   - `09-cap04-regla-1-en-60.png`: dibuja el desvío hacia la **izquierda** (hacia arriba yendo de izquierda a derecha) mientras el Ejercicio 4.5 inmediato debajo plantea un desvío «2 NM a la **derecha**», y `desvío 2 NM` roza la línea verde.
   - `09-cap05-triangulacion.png`: la línea del río atraviesa los textos `corte casi perpendicular` y `posición fiable`.
   - `cap07:19, 69` (`09-cap07-atc.jpg`): la foto de la torre de Fuentemilanos es muy buena para ilustrar un aeródromo **no controlado** (`cap07:22`), pero citarla en la viñeta de **ATC** (`cap07:19`) y llamarla «Torre de Control» en el pie (si no es controlado, es torre/caseta de aeródromo, no TWR) genera una pequeña disonancia.
2. **Accesibilidad (`fig-alt`):** **Ninguna de las 14 figuras** (`0/14`) incluye atributo `fig-alt` para lectores de pantalla y EPUB.
3. **Bibliografía común (`bibliografia.qmd:41`):** La lista de anexos OACI «más relevantes para el piloto de planeador» omite precisamente el **Anexo 4 (Cartas aeronáuticas)**, el **Anexo 5 (Unidades de medida)** y el **Anexo 10 (Telecomunicaciones aeronáuticas)**, pilares directos de los Libros 09 y 04. Tampoco figuran el **AIP España (ENAIRE)** ni el **Reglamento de Ejecución (UE) 2023/1770** (equipos de comunicación 8,33 kHz y vigilancia Modo S) entre las fuentes normativas/operativas citadas en la colección.

**Impacto:** Restan pulido editorial a un libro muy cuidado en maqueta, reducen la accesibilidad en EPUB/web y dejan sin cobertura bibliográfica expresa las normas de cartografía, unidades y AIP del propio volumen.

**Evidencia:** Inspección visual directa de las 14 imágenes en `09-navegacion/imagenes/`, análisis automatizado de atributos en `09-navegacion/cap01`…`cap07.qmd` y lectura de `09-navegacion/bibliografia.qmd:41`. Consulta: `2026-12-11`.

**Propuesta:**
- Ajustar las coordenadas de texto en `tools/figuras/09_navegacion.py` para `tres-nortes`, `regla-1-en-60` (voltear a la derecha para casar con Ej. 4.5) y `triangulacion`.
- Retirar la cita `@fig-09-cap07-control-aereo` de la viñeta de ATC (`cap07:19`, dejándola en `cap07:22`) y cambiar en el pie «Torre de Control» por «torre de un aeródromo».
- Añadir `fig-alt` descriptivo a las 14 figuras.
- Añadir Anexos OACI `4`, `5` y `10`, `AIP España (ENAIRE)` y `Reglamento de Ejecución (UE) 2023/1770` en `bibliografia.qmd` (propagado a los 9 libros, ya que la bibliografía es común).

**Derivados afectados:** `tools/figuras/09_navegacion.py`, `cap01`…`cap07`, `bibliografia.qmd` (común a los 9 libros).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-09.md` (y en los otros 8 libros si se actualiza la bibliografía común).

---

### Baja

#### [ED-01] Ajustes menores de coherencia terminológica, unidades y ortotipografía

**Categoría:** coherencia  
**Dimensiones afectadas:** editorial, coherencia  
**Severidad:** baja  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `cap01:88, 173`; `cap03:30`; `cap05:198`; `cap06:18-21, 135`; `cap07:19, 52, 81, 86-93`; `glosario.qmd:144`

**Problema:**
1. **Símbolo de nudos:** `cap01:173` y `cap06:135` (y `cap06.yml:111`) escriben `kts`, mientras el resto del libro y el Anexo 5 OACI usan **`kt`** (sin «s»).
2. **Separador decimal:** `cap03:30` escribe `2.7` con punto decimal anglosajón en lugar de `2,7` (como aparece 7 líneas después en `cap03:37`).
3. **Cambio de trato:** `cap05:198` (post-it) escribe «**Oriente** la carta» (usted) en una frase y un manual escritos íntegramente en tuteo («Orienta»).
4. **Hora en España:** `cap01:88` cita la Península y Canarias sin mencionar Baleares, Ceuta y Melilla (misma hora que la Península) ni explicitar `UTC+0 / UTC+1` en Canarias.
5. **Constelaciones GNSS:** `glosario.qmd:84` incluye **BeiDou**, mientras `cap06:18-21` sólo enumera GPS, Galileo y GLONASS.
6. **Tráfico vs. Tránsito:** `cap07:19` escribe «ATC (Control de **Tráfico** Aéreo)», frente a «Control de **Tránsito** Aéreo» en `glosario.qmd:23` y en el texto oficial español de SERA.
7. **Clases B y F en `cap07`:** `cap07:52, 81` mencionan clases B y F, pero `@tbl-09-cap07-clases-espacio` sólo lista A, C, D, E y G; añadir una nota al pie aclarando que B y F no se emplean en España (como hace `Libro 1, cap. 7` y `glosario:69`).
8. **Matiz en `Ortodrómica` (`glosario.qmd:144`):** «el rumbo cambia continuamente al cruzar los meridianos» (salvo si la ruta coincide exactamente con un meridiano o con el ecuador).

**Impacto:** Detalles menores de pulido editorial sin efecto relevante sobre el aprendizaje o la seguridad.

**Evidencia:** Lectura directa de los ficheros citados y OACI Anexo 5 (`kt`). Consulta: `2026-12-11`.

**Propuesta:** Aplicar estos pequeños ajustes puntuales en la misma pasada de corrección de cada capítulo.

**Derivados afectados:** ninguno sustantivo (el mazo `cap06.yml:84` ya usa `kt`).

**Acción editorial al aplicar:** opcional (maqueta/estilo) o agrupar en `[En curso]` de `CHANGELOG-09.md`.

---

## Comprobaciones cuantitativas

Todos los cálculos, conversiones y cifras numéricas de los 7 capítulos han sido recalculados independientemente en Python.

| Ubicación | Datos y fórmula | Resultado recalculado | Valor publicado | Estado |
| --- | --- | --- | --- | --- |
| `cap01:41, 60` | $1' \text{ lon a } 41^\circ\text{ N} = \cos 41^\circ\text{ NM}$ | `0,7547 NM` (`≈ 0,75 NM`) | `0,75 NM` | correcto |
| `cap01:50-58` (Ej. 1.1) | `41°30' − 40°12'`; $78 \times 1{,}852$ | `1°18' = 78 NM`; `144,46 km ≈ 144 km` *(pero texto dice erróneamente «tomamos prestado un grado»)* | `78 NM` / `144 km` | cifra correcta; procedimiento **incorrecto** (`PED-01`) |
| `cap01:74` | Diferencia loxodrómica − ortodrómica E–W a `41° N` ($R=6371\text{ km}$) en `500 km` y `300 km` | `97,02 m` (500 km); `20,95 m` (300 km) | `97 m`; `21 m` | correcto |
| `cap01:120-127` (Tabla) | `1 NM = 1852 m`; `1 km = 0,53996 NM`; `100 km/h = 53,996 kt`; `1 m = 3,2808 ft`; `1000 ft = 304,8 m` | Coincide dentro de redondeo estándar (`305 m`, `0,54 NM`, `54 kt`, `3,28 ft`) | Valores tabla | correcto |
| `cap01:131` | Regla mental `km/h ↔ kt` (`±8 %`) para `100 km/h` y `50 kt` | `100 → 54,0` (exacto `54,0`); `50 → 92,0` (exacto `92,6`, err. −0,6 %) | `54 kt`; `92 km/h` | correcto |
| `cap01:137-149` (Ej. 1.2) | `95 km/h → kt`; `25 kt → km/h`; `4500 ft → m` | `51,30 kt` (regla `51,3`); `46,30 km/h` (regla `46`); `1371,6 m ≈ 1372 m` | `51 kt`; `46 km/h`; `1.372 m` | correcto |
| `cap01:155-163` (Ej. 1.3) | `20:42 Z + 2:00 − 0:30` | `22:42 local` → `22:12 local` (`20:12 Z`) | `22:12 local` (`20:12 Z`) | correcto |
| `cap02:34` | Desvío lateral por `2°` en `100 km`: $100 \sin 2^\circ$ | `3,49 km ≈ 3,5 km` | `3,5 km` | correcto |
| `cap02:72-86` (Ej. 2.1) | `TC 270°`, `VAR 2° W`, tabla `270→273` (`3° W`); `5°` en `60 NM` | `MH = 272°`, `CH = 275°`; `60·sin 5° = 5,23 NM ≈ 9,7 km` (regla 1-en-60: `5 NM ≈ 9,3 km`) | `275°`; `5 NM` (~9 km) | correcto |
| `cap02:93` | Inclinación (*dip*) magnética a `41° N`: $\arctan(2\tan 41^\circ)$ | `60,1°` (real en España ~`55°–58°`) | «unos 60º» | correcto |
| `cap02:113-119` (Ej. 2.2a) | Viraje por la **izquierda** `090° → 360°`, nivelar `40°` **antes** de `360°` | **`040°`** (secuencia `090 → 060 → 040 → 360`) | **`320°`** (`360 − 40`) | **incorrecto** (`TEC-01`, signo invertido) |
| `cap02:121-125` (Ej. 2.2b) | Viraje por la **derecha** `090° → 180°`, dejar pasar `40°` | `180 + 40 = 220°` | `220°` | correcto |
| `cap03:37` | `5 / 1,852` | `2,6998 NM ≈ 2,7 NM` | `2,7 NM` | correcto |
| `cap03:47-69` (Ej. 3.1) | `17,4 cm × 5`; `87 / 1,852`; `87 / 75` | `87 km`; `46,98 NM ≈ 47 NM`; `1,16 h = 1 h 09,6 min ≈ 1 h 10 min` | `87 km`; `47 NM`; `1 h 10 min` | correcto |
| `cap03:125-137` (Ej. 3.2) | `2600 m` a `ft` (`2600/0,3048` vs `2600×3,28`); margen sobre `7400 ft` | `8530,2 ft` (`×3,28 = 8528 ft`); margen `1130 ft = 344,5 m ≈ 345 m` | `8.530 ft`; `1.130 ft ≈ 345 m` | correcto |
| `cap04:33` (`@fig-triangulo`) | `TC=090°`, `TAS=100 km/h (54 kt)`, `W=040°/30 km/h (16 kt)` | `WCA = 13,29° ≈ 13°`; `GS = 78,04 km/h (42,1 kt)` | `13°`; `78 km/h (42 kt)` | correcto |
| `cap04:60` | Desvío lateral por `5°` en `100 km`: $100 \sin 5^\circ$ | `8,72 km` (`8,33 km` por 1-en-60) | `8 km` | subestimado (`PED-02`) |
| `cap04:70-82` (Ej. 4.1) | `TC=100°`, `WCA=0`, `VAR=5° W`, `DEV=2° E` | `MH=105°`, `CH=103°` | `103°` | cifra correcta (`TC` en fórmula: `COH-01`) |
| `cap04:88-100` (Ej. 4.2) | `CH=270°`, `DEV=3° E`, `VAR=4° W`, `WCA=0` | `MH=273°`, `TH=TC=269°` | `269°` | correcto |
| `cap04:130` | `TAS=60 kt`, `V_cruz=20 kt`; `±20 kt` cara/cola | `DA_1in60 = 20°` (exacto `arcsin(20/60) = 19,47°`); `40 kt` / `80 kt` | `20°`; `40 kt`; `80 kt` | correcto |
| `cap04:136-158` (Ej. 4.3) | `TC=060°`, `TAS=75 kt`, `W=100°/15 kt` (`α=40°`) | `V_c=9,64`, `V_f=11,49`; `DA=7,71°≈8°` (exacto `7,39°`); `TH=068°`; `GS_aprox=63,5≈64 kt` (exacto `62,9 kt`) | `068°`; `64 kt` | correcto (aprox. 1-en-60) |
| `cap04:188-200` (Ej. 4.4) | `90 km/h → kt`; `TAS` a `1500 m` (`+2 %/300 m`) | `48,60 kt ≈ 49 kt`; `90 × 1,10 = 99 km/h` | `49 kt`; `99 km/h` | correcto |
| `cap04:213` | `45 NM` a `90 kt` | `0,5 h = 30 min` | `30 min` | correcto |
| `cap04:242-258` (Ej. 4.5) | `2 NM` en `20 NM` (tramo `40 NM` y `60 NM`) | `Error=6°` (exacto `5,71°`); `Cierre=6°` (total `12°`) y `Cierre=3°` (total `9°`) | `6°`; `12°`; `9°` | correcto |
| `cap04:264-317` (Ej. 4.6) | `D=42 NM`, `TC=250°`, `TAS=70 kt`, `W=310°/20 kt`, `VAR=2° W`, `DEV=1° E`; `16 NM` en `20 min` | `WCA_1in60=14,85°≈15°` (exacto `14,33°`); `CH=266°`; `GS_aprox=60 kt` vs **`GS_exact=57,8 kt`** (`ETE 43,6 min`); parte (b): `GS_real=48 kt`, `26/48 h = 32,5 min ≈ 33 min`, `ETA 11:08` | `266°`, `60 kt`, `42 min`, `10:57`; (b) `48 kt`, `33 min`, `11:08` | **parcial** (`GS` omite $\cos\text{WCA}$, `+2,2 kt` optimista: `TEC-05`) |
| `cap05:52, 60` (`@fig-cono`) | `h=1000 m`, `L/D=30`, `TAS=90`, `W=30` | Calma `30 km`; contra `20 km`; favor `40 km`; `90°` real `28,3 km`; figura dibuja `31,7 km` | `30 / 20 / 40 km`; figura supera `30 km` | cifras axiales correctas; **curva de figura incorrecta** (`TEC-05`) |
| `cap05:71-91` (Ej. 5.1) | `L/D=38`, `h=1500 m`, `TAS=110`, `W=−25`, margen `300 m` | `57 km`; `44,05≈44 km`; `35,24≈35 km`; reducción `(57−35)/57 = 38,6 % ≈ 39 %` (exacto `38,2 %`) | `57 km`; `44 km`; `35 km`; `39 %` | correcto |
| `cap05:97-113` (Ej. 5.2) | `L/D=38`, `TAS=110 km/h` (`30,56 m/s`), aire `−1 m/s`, `h=1500 m` | `v_s=0,804 m/s`; total `1,804 m/s`; `L/D_ef=16,94 ≈ 17`; `D=25,41 km ≈ 25 km` | `0,8 m/s`; `17`; `25 km` | correcto |
| `cap05:121-127` (Ej. 5.3) | `h=1200−250=950 m`, `L/D=25`, `GS/TAS=80/100` | `19.000 m = 19 km` | `19 km` | correcto |
| `cap05:168` | `10 min` a `100 km/h` | `16,67 km` | «unos 15-20 km» | correcto |
| `cap06:68-86` (Ej. 6.1) | `3 m × 1,5`; `3 m × 6`; `18 m × 1,5` | `4,5 m`; `18 m`; `27 m` | `4,5 m`; `18 m`; `27 m` | correcto |
| `cap06:94-114` (Ej. 6.2) | `TH=090°`, `TAS=100`, `TC=097°`, `GS=85` | Vectorial exacto: **`056,5° / 18,8 km/h`** (`056° / 19 km/h`) | **`050° / 18 km/h`** | **incorrecto** (`TEC-06`, error de `6,5°`) |
| `cap07:106` (Ej. 7.1) | Rodeo `15 km` a `60 kt` (`111,12 km/h`) | `8,10 min ≈ 8 min` | «unos ocho minutos» | correcto |
| `cap07:114-126` (Ej. 7.2) | `11:30` local agosto (`UTC+2`); `−60 min` | `09:30 Z`; límite `08:30 Z = 10:30 local` | `09:30 Z`; `10:30 local` | correcto |

---

## Rastreo de derivados

| Ruta | Proposición y ámbito | Origen canónico | Estado | Motivo |
| --- | --- | --- | --- | --- |
| `09-navegacion/imagenes/09-cap02-tres-nortes.png` (`tools/figuras/09_navegacion.py:372-373`) | Variación peninsular `1º-3º W` y solapamiento de rótulo | `cap02:31` (`TEC-02`, `COH-02`) | **afectado** | Repite rango obsoleto de variación y solapa texto sobre flecha roja |
| `09-navegacion/imagenes/09-cap03-carta-enaire-ama.png` | Carta VFR ENAIRE del Pirineo con AMA y barra de escala | `cap03:32, 116` (`TEC-03`) | **afectado** | Imagen IA con datos corruptos, sin barra de escala y AMA en subíndice |
| `09-navegacion/imagenes/09-cap04-computador-cara-viento.png` (`tools/figuras/09_navegacion.py:200-263`) | Esquema de cara del viento del computador circular | `cap04:177` (`TEC-04`) | **afectado** | Geometría imposible (arcos centrados en el ojal) |
| `09-navegacion/imagenes/09-cap05-cono-de-alcance.png` (`tools/figuras/09_navegacion.py:400-407`) | Deformación del cono de alcance por el viento | `cap05:60` (`TEC-05`) | **afectado** | Dibuja limaçon de Pascal más ancha que el círculo de aire en calma |
| `tools/anki/mazos/09-navegacion/cap04.yml:74, 98-99` | `MH = TC + VAR_W` y desvío `8 km` por `5°` en `100 km` | `cap04:60, 64` (`COH-01`, `PED-02`) | **afectado** | Confunde `TC` con `TH` y subestima el desvío (`8,7 km`) |
| `tools/anki/mazos/09-navegacion/cap05.yml:102` | Fraseología UOP `"Madrid, EC-XYZ, dudo de mi posición..."` | `cap05:176` (`PED-02`) | **afectado** | Pendiente de ajuste tras validación de `FI(S)` |
| `tools/anki/mazos/09-navegacion/cap07.yml:46-57, 99, 111-121` | Transpondedor (`clases A y C, D generalmente`), `SERA.8001`, FPL en `Insignia VFR` | `cap07:44, 81, 140` (`NOR-01`, `NOR-02`, `NOR-03`) | **afectado** | Propaga los tres hallazgos normativos altos de `cap07` |
| `09-navegacion/glosario.qmd:11-12, 39, 62, 144` | `Altitud geométrica`, `Cono de alcance`, `Error deliberado (dog-leg)`, `Ortodrómica` | `cap05`, `cap06`, `cap01` (`TEC-05`, `TEC-08`, `PED-02`, `ED-01`) | **afectado** | Requiere ajustar `dog-leg`, completar temperatura ISA/geoide y matizar `Ortodrómica` |
| `04-comunicaciones/cap07-principios-generales-de-propagacion-vhf-y-asignacion-de-frecuencias.qmd:87, 103` | Uso del transpondedor: «clases A y C lo requieren, y la D generalmente» y «práctica correcta» | `NOR-01` (otro libro) | **afectado** | Misma redacción errónea y contradictoria con `01-derecho-aereo-atc/cap07:37` y `AIP ENR 1.6` |
| `07-planificacion-rendimiento/cap05-monitoreo-del-vuelo-y-replanificacion-en-vuelo.qmd:19` | Cono de alcance con viento «se deforma en una elipse» | `TEC-05` (otro libro) | **comprobado (matiz menor)** | No dibuja limaçon sobredimensionada; conviene armonizar la descripción con `09-cap05` |
| `01-derecho-aereo-atc/cap07-reglamentacion-de-transito-aereo-estructura-del-espacio-aereo.qmd:22, 37` | `SERA.6001` y requisitos de transpondedor según `AIP ENR 1.6` | Remisión desde `cap07:44, 95` | **comprobado sin cambio** | Ya es correcto; es el Libro 9 el que debe alinearse con él |
| `01`…`08/bibliografia.qmd:41` | Lista común de anexos OACI relevantes (omite 4, 5 y 10) | `09-navegacion/bibliografia.qmd:41` (`COH-02`) | **afectado** | Al ser bibliografía común, conviene propagar la incorporación a los 9 libros |
| `examenes/lecciones/09-navegacion-leccion-02.md:159`, `leccion-04.md:200`, `leccion-07.md:251` | Atribución de tablilla a `CS 22.1327`, `TC (Rumbo Verdadero)`, cita de transpondedor | Banco de examen local (`NOR-04`, `COH-01`, `NOR-01`) | **afectado** *(no va a remoto)* | Revisar cuando se corrijan los post-it/capítulos y regenerar `make web-json` |
| `en/09-navigation/` | Edición inglesa del Libro 9 | — | **no canónico / pendiente** | Sólo contiene `cover/`; los capítulos aún no están traducidos |

---

## Cobertura del syllabus

Contraste frente a `AMC1 SFCL.130` (Subject `9. NAVIGATION`, EASA *Easy Access Rules for Sailplanes*, nov. 2022, p. 67) y `AMC1 SFCL.135(c)` (p. 77).

| Epígrafe oficial (`AMC1 SFCL.130`) | Estado | Evidencia en el libro | Observación |
| --- | --- | --- | --- |
| **9.1. Basics of navigation** | **cubierto** | `cap01:1-174` | Coordenadas, `1' lat = 1 NM`, ortodrómica/loxodrómica, UTC/Zulu, orto/ocaso/crepúsculo civil, unidades y 3 ejercicios. Corregir explicación de préstamo en Ej. 1.1 (`PED-01`). |
| **9.2. Magnetism and compasses** | **cubierto** *(con errores a corregir)* | `cap02:1-153` | Norte verdadero/magnético/brújula, variación, desvío, tablilla, dip, errores de viraje y aceleración (`ANDS`). Corregir Ej. 2.2(a) (`TEC-01`), declinación española actual (`TEC-02`), `CS 22.1327/1547` y aviso Hemisferio Norte (`NOR-04`). |
| **9.3. Charts** | **parcial** | `cap03:1-150` | Lambert, escala `1:500.000`, simbología básica, relieve, AMA y 2 ejercicios. Sustituir la carta IA falsa (`TEC-03`), corregir Mercator/UTM (`TEC-07`) y añadir puntos de notificación VFR y símbolos básicos de aeródromo/RMZ/TMZ (`SYL-01`). |
| **9.4. Dead reckoning navigation** | **parcial** | `cap04:1-331` | Triángulo de velocidades, IAS/TAS/GS, WCA, cadena de rumbos, computador circular, tiempo/distancia/ETE/ETA, regla 1-en-60 con cierre y 6 ejercicios. Corregir `TC`/`TH` (`COH-01`), figura del computador (`TEC-04`), límite de validez de `GS` (`TEC-05`) y añadir viento verdadero vs. magnético (`SYL-01`). |
| **9.5. In-flight navigation** | **cubierto** *(con corrección en cono)* | `cap05:1-204` | Estima/observada/visual, mapa-terreno, cadencia 10–15 min, cono de alcance, triangulación, error deliberado, UOP y desvío, con 3 ejercicios. Corregir curva del cono con viento (`TEC-05`), sustituir `dog-leg` por *aiming off* y validar fraseología UOP (`PED-02`). |
| **9.6. Use of GNSS** | **parcial** | `cap06:1-136` | Constelaciones, trilateración/4 satélites, WGS-84, altitud geométrica vs. barométrica, DOP, limitaciones, backup, 2 ejercicios e IGC como «Más allá del examen». Corregir Ej. 6.2 (`TEC-06`), ampliar ISA/QNH (`TEC-08`) y añadir EGNOS/SBAS, RAIM e interferencias `jamming`/`spoofing` (`SYL-01`). |
| **9.7. Use of ATS** | **parcial** | `cap07:1-141` | ATC vs. FIS, transpondedor/squawk, FPL, NOTAM, clases de espacio y 2 ejercicios. Corregir `SERA.13001`/`AIP ENR 1.6` (`NOR-01`), ICARO vs. Insignia VFR (`NOR-02`), `SERA.6001` (`NOR-03`) y completar `DLA`/`ARR`, `IDENT` y límites `250 kt` (`SYL-01`). |
| *Formato del examen (`AMC1 SFCL.135(c)`)* | **ausente en apéndice** | `apendice-syllabus-oficial-easa---navegacion.qmd` | Añadir `20 preguntas, 75 minutos, 75 % para aprobar` y condición de asignatura específica (`SFCL.135(a)(2)(v)`). |

---

## Lo que funciona

- **Excelente batería de ejercicios resueltos (`::: {.ejercicio}`):** los 20 ejercicios integrados en la `0.9.3` (repartidos en los 7 capítulos) obligan al alumno a practicar las destrezas reales del examen y del vuelo —especialmente Ej. 1.2, 1.3, 3.1, 3.2, 4.2, 4.4, 4.5, 5.1, 5.2, 5.3, 6.1, 7.1 y 7.2, todos aritméticamente correctos y con gran valor operacional (como demostrar que una descendencia de `1 m/s` reduce el alcance de `57 km` a `25 km` en Ej. 5.2, o que doblar el error en 1-en-60 sólo vale a mitad de tramo en Ej. 4.5).
- **Enfoque genuino de vuelo a vela:** el libro no es un manual de motor reciclado; insiste en el peso real del viento a TAS de planeador, en la gestión de la energía y del cono de alcance, en decidir los desvíos con altura y en la separación honesta de la materia deportiva (`Los registradores IGC`, correctamente marcada como `Más allá del examen` en `cap06:37-49`).
- **Rigor normativo en `cap01`:** acierta detalles donde suelen fallar otros manuales, como que `SAO.IDE.105(a)(1)` exige horas y minutos (sin segundos), la definición exacta de noche por `SERA` Art. 2(97), el requisito de `TMG` + habilitación nocturna (`SFCL.210`) y la referencia a `AIP GEN 2.7`.
- **Integración editorial ejemplar:** 14/14 figuras y 4/4 tablas están citadas desde el texto con `@fig-` y `@tbl-`, `index.typ` compila limpio sin referencias sin resolver, los cuatro preliminares comunes son idénticos byte a byte al libro 01 y `@fig-09-cap04-triangulo-velocidades` y `@fig-09-cap06-dilucion-precision` son modelos gráficos claros y exactos.
- **Buen reparto de materia entre volúmenes:** las remisiones al Libro 7 (`cap04:30`, `cap05:44, 136`) y al Libro 1 (`cap07:44, 95`) apuntan a capítulos reales y evitan duplicar teoría de polar/PNR.

---

## Prioridades

1. **Correcciones inmediatas (altas):**
   - Corregir el signo de Ejercicio 2.2(a) (`320º → 040º`, `TEC-01`) y el ángulo de Ejercicio 6.2 (`050º → 056º`, `TEC-06`).
   - Retirar o sustituir `09-cap03-carta-enaire-ama.png` por un recorte oficial real de carta ENAIRE VFR 1:500.000 (`TEC-03`).
   - Rehacer `09-cap04-computador-cara-viento.png` con regleta deslizante real (`TEC-04`) y `09-cap05-cono-de-alcance.png` con el círculo exacto desplazado (`TEC-05`), añadiendo el matiz de $\cos(\text{WCA})$ en `cap04`.
   - Corregir `TC`/`TH` en `cap04:64, 75, 326` y `cap04.yml:74` (`COH-01`).
   - Actualizar la declinación magnética peninsular actual en `cap02:31` y `09-cap02-tres-nortes.png` (`TEC-02`).
   - Corregir los tres fallos normativos/operativos de `cap07` y `cap07.yml`: `SERA.13001`/`AIP ENR 1.6` (y propagar a `04-comunicaciones/cap07`), **ICARO/ARO** frente a Insignia VFR, y **`SERA.6001`** frente a `SERA.8001` (`NOR-01`, `NOR-02`, `NOR-03`).
2. **Mejoras con mayor retorno pedagógico y examinable (medias):**
   - Añadir los contenidos examinables ausentes (`SYL-01`: viento verdadero vs. magnético, EGNOS/RAIM, umbrales `DLA`/`ARR`, `IDENT`, puntos de notificación VFR y formato `20 preg. / 75 min` en el apéndice).
   - Completar la explicación de altitud GNSS vs. barométrica con el efecto de temperatura ISA/QNH (`TEC-08`), precisar `CS 22.1327/1547` y Hemisferio Norte (`NOR-04`), corregir Mercator/UTM y AMA (`TEC-07`) y arreglar la frase del préstamo en Ej. 1.1 (`PED-01`).
   - Cambiar `dog-leg` por *aiming off* y validar con `FI(S)` la fraseología UOP (`PED-02`).
   - Pulir las figuras secundarias, añadir `fig-alt` a las 14 imágenes y actualizar Anexos OACI `4`, `5` y `10` + AIP + Reg. `2023/1770` en `bibliografia.qmd` (`COH-02`).
3. **Pulido opcional (bajas):**
   - Unificar `kt`, coma decimal `2,7`, tuteo en `cap05:198`, «tránsito» en `cap07:19` y nota sobre clases B/F (`ED-01`).

---

## Pendiente de verificar

- **Fraseología recomendada para planeador VFR ante incertidumbre de posición (`cap05:176`, `cap05.yml:102`):** confirmar con un **`FI(S)` / `FE(S)` o controlador ATS** la llamada más adecuada en España (distinguiendo contacto con `Madrid/Barcelona Información` —FIS— frente a una dependencia con vigilancia radar, y cuándo conviene encabezar con `PAN PAN`). Criterio de aceptación: llamada conforme a la *Guía de Fraseología* de AESA (`A-ASA-FRAS-01`) y coherente con el Libro 4.

---

## Fuentes consultadas

| Fuente | Edición o vigencia | Apartados usados | Naturaleza | Fuerza | Consulta |
| --- | --- | --- | --- | --- | --- |
| Reglamento de Ejecución (UE) 2018/1976 (Part-SAO y Part-SFCL) | Consolidado 2021-11-15 (`recursos/fuentes/ue/reg-2018-1976-part-sao-sfcl-consol-2021-11-15.pdf`) | `SAO.IDE.105`, `110`, `135`; `SFCL.135`, `210` | primaria | vinculante | 2026-12-11 |
| EASA *Easy Access Rules for Sailplanes* | Nov. 2022 (`recursos/fuentes/easa/easa-easy-access-rules-sailplanes-2022-11.pdf`) | `AMC1 SFCL.130` (p. 67), `AMC1 SFCL.135` (p. 77), `CS 22.1327` (p. 257), `CS 22.1547` (p. 266) | primaria | AMC/GM y CS (no vinculante salvo certificación) | 2026-12-11 |
| Reglamento de Ejecución (UE) n.º 923/2012 (SERA) | Consolidado 2025-05-01 (`recursos/fuentes/ue/reg-923-2012-sera-consol-2025-05-01.pdf`) | Art. 2(97), `SERA.4001`, `4015`, `4020`, `5005(f)`, `6001`, `8001`, `13001`, `13005`, Apéndice 4 | primaria | vinculante | 2026-12-11 |
| AIP España (ENAIRE) — `ENR 1.6` y `ENR 1.10` | AIRAC AMDT 02/26 y 11/26 (`recursos/fuentes/aip/aip-espana-ENR_1_6_es.pdf`, `ENR_1_10_es.pdf`) | `ENR 1.6` 2.1, 4.1–4.4; `ENR 1.10` presentación FPL, ICARO, DLA, ARR | primaria | información aeronáutica oficial | 2026-12-11 |
| AIP España (ENAIRE) — `GEN 2.7`, Cartas VFR 1:500.000, Insignia VFR e ICARO | Consulta web oficial ENAIRE (`aip.enaire.es`, `insigniavfr.enaire.es`, `notampib.enaire.es`) | Orto/ocaso/crepúsculo, descarga VFR500, funciones Insignia vs. ICARO | primaria | información aeronáutica oficial | 2026-12-11 |
| Instituto Geográfico Nacional (IGN) — Geomagnetismo y Geoide `EGM08-REDNAP` | Modelos 2025–2026 (`ign.es`) | Declinación magnética peninsular 2025–2026 y ondulación del geoide | primaria | referencia científica oficial | 2026-12-11 |
| FAA *Pilot's Handbook of Aeronautical Knowledge* (`FAA-H-8083-25C`) | 2023 (`recursos/fuentes/faa/faa-h-8083-25c-phak-2023.pdf`) | Cap. 8 (p. 8-26: errores de brújula), Cap. 16 (pp. 16-16 a 16-18: cadena de rumbos y E6B) | secundaria | no vinculante | 2026-12-11 |
| AESA *Guía de Fraseología* (`A-ASA-FRAS-01`) | Copia local (`recursos/fuentes/espana/aesa-guia-fraseologia-a-asa-fras-01.pdf`) | Fraseología de asistencia/posición VFR | primaria (guía autoridad) | no vinculante | 2026-12-11 |

---

## Alcance y límites

- Se han revisado íntegramente los 7 capítulos, preliminares, apéndice de syllabus, glosario, bibliografía, `index.typ`, los 7 mazos Anki (`83` tarjetas vivas), las `14` ilustraciones (y su script generador `tools/figuras/09_navegacion.py`) y las remisiones en los 9 libros y banco de exámenes local.
- No se ha modificado ninguna fuente del libro, glosario, Anki, figura ni `CHANGELOG-09.md`.
- La edición inglesa (`en/09-navigation/`) aún no tiene capítulos traducidos (sólo la carpeta `cover/`), por lo que no se audita como traducción.
- Esta auditoría asistida no sustituye la validación final de un `FI(S)` / `FE(S)` o especialista ATS en criterios de técnica de pilotaje o fraseología práctica (en particular el punto abierto de `PED-02`).
