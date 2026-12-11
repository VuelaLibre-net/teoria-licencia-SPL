# Auditoría del libro 04: *Comunicaciones*

**Libro:** 04. Comunicaciones  
**Fuente:** `04-comunicaciones/`: `cap01`…`cap07-*.qmd`, `licencia.qmd`, `dedicatoria.qmd`, `epigrafe.qmd`, `reconocimientos.qmd`, `introduccion.qmd`, `apendice-syllabus-oficial-easa---comunicaciones.qmd`, `apendice-codigos-q-esenciales-para-el-piloto-de-planeador.qmd`, `glosario.qmd`, `bibliografia.qmd`, `colofon.qmd`, `contracubierta.qmd`  
**Versión:** `1.0-rc.18` (`04-comunicaciones/_quarto.yml:6`), más los ajustes registrados en `[En curso]` de `CHANGELOG-04.md` (VOLMET, validez del SIGMET, glosario TAF, reconocimientos y bibliografía)  
**Estado editorial:** Candidato de versión (`make estados`)  
**Fecha:** 2026-12-11  
**Modalidad:** completa (pedagógica, editorial y de rigor técnico/normativo sobre todo el libro)  
**Base de comparación:** `main` en `bffa664` (no existe informe de auditoría previo del libro 04 en `recursos/auditorias/`)  
**Verificación externa:** completa en las fuentes primarias europeas, españolas, operativas y OACI vigentes a 2026-12-11, todas descargadas y verificadas en `recursos/fuentes/`: Reglamento de Ejecución (UE) n.º 923/2012 SERA consolidado a 2025-05-01 (confirmada mediante SPARQL en Cellar como última consolidación vigente, incluyendo la reforma de `SERA.14083` por el Reglamento 2024/404), Reglamentos de Ejecución (UE) 2023/1770 y 2023/1771 (DOUE L 228 de 15-09-2023) junto al Reglamento (UE) n.º 1079/2012 consolidado a fecha de derogación (2023-10-05), Reglamento de Ejecución (UE) 2017/373 consolidado a 2026-10-04, Reglamento de Ejecución (UE) 2018/1976 Part-SAO/Part-SFCL consolidado a 2021-11-15, EASA *Easy Access Rules for Sailplanes* (rev. sept. 2020), EASA *Easy Access Rules for SERA* (ago. 2025), EASA CS-ETSO Amendment 18 (`ED Decision 2025/017/R`, `ETSO-2C169b`), Real Decreto 1180/2018, Ley Orgánica 10/1995 (Código Penal, art. 561), AESA *Guía de Buenas Prácticas en Fraseología y Comunicaciones* (`A-ASA-FRAS-01`), AIP España (`GEN 2.1` AMDT 413/26, `GEN 3.3`, `GEN 3.4` AMDT 03/26, `GEN 3.5` AMDT 10/26, `ENR 1.2`, `ENR 1.6`, `ENR 1.8` AMDT 05/24, `ENR 1.10` AMDT 11/26, `AD 2-LESA VAC 1` y consulta en línea de `ENR 6.11`/`6.12`), OACI Anexo 10 Vol. II (7.ª ed. 2016 con Enm. 91, copia oficial BAZL/FOCA) y OACI Doc 9432 (3.ª ed. 2006, copia alternativa de consulta). Quedan únicamente cuestiones de práctica operacional de club pendientes de validación por instructor `FI(S)`/`FE(S)`.

**Derivados revisados:**
- mazos Anki `tools/anki/mazos/04-comunicaciones/cap01.yml`…`cap07.yml` (tarjetas vivas);
- inspección visual directa de las **12 figuras** de `04-comunicaciones/imagenes/`;
- `04-comunicaciones/index.typ` (verificación de maqueta Typst/PDF);
- edición inglesa `en/04-communications/` y sus mazos Anki en `tools/anki/mazos/en/04-communications/` (rastreada como derivado de propagación, no auditada como traducción);
- banco de examen local (`examenes/lecciones/04-*.md` y `examenes/oficial/04-comunicaciones-examen-50.md`/`.xml`) y remisiones en los otros ocho libros de la colección (`01`–`09`).

---

## Resumen ejecutivo

El libro 04 (*Comunicaciones*) ofrece una base pedagógica muy bien orientada al piloto de planeador: desbloquea el miedo inicial a la radio, estructura los 7 capítulos exactamente como el syllabus `AMC1 SFCL.130` (tras la reorganización de 9 a 7 capítulos en la `1.0-rc.5`) y traslada los procedimientos al entorno real del vuelo a vela (autoinformación, torno, remolque aéreo, FIS en travesía, bloqueo orográfico y relé en montaña). El bloque de interceptación en `cap06` (con `@fig-04-cap06-interceptacion-serie1`) y los tres ejercicios de fraseología de `cap02` marcan el estándar de calidad que conviene extender al resto del volumen.

Esta auditoría no detecta **ningún hallazgo bloqueante**, pero sí **11 hallazgos de severidad alta confirmados** —6 normativos/procedimentales, 4 técnicos en figuras con errores graves y 1 de coherencia estructural— que deben resolverse antes de cerrar la versión `1.0`:

- **Rigor normativo y procedimental (6 altas confirmadas):**
  1. Se cita como vigente el **Reglamento (UE) n.º 1079/2012** (8,33 kHz), **derogado** el 5 de octubre de 2023 por el **Reglamento de Ejecución (UE) 2023/1770** (como constata además `AIP España ENR 1.8`), y se cita el código inexistente **`ETSO-C169a`** en lugar del estándar europeo **`ETSO-2C169a` / `ETSO-2C169b`** (`NOR-01`).
  2. Las reglas de **transmisión de números y canales VHF** en `cap01` omiten que distintivo, rumbo, viento y pista se dicen siempre dígito a dígito (`SERA.14035(a)(1)`) y enseñan de forma antirreglamentaria la pronunciación de frecuencias acabadas en `.x00` (`123,500`, `124,400`), que conforme a `SERA.14035(a)(6)` se transmiten con **4 dígitos** y no con 5 ni 6 (`NOR-02`).
  3. `cap03:19` enseña que el indicativo se abrevia «a **las tres últimas letras**» (incumpliendo `SERA.14050(b)(1)` y contradiciendo `cap01:121`), y su ejemplo abrevia `D-KIAV` a `Alfa Victor` (solo dos letras) además de colacionar el viento (`NOR-03`).
  4. El **acuse de recibo de señales luminosas en vuelo** (`cap05:56`) prescribe «guiñadas con el timón o balanceos de alas» y **omite la exclusión de seguridad de `SERA Apéndice 1 §3.1.2(a)(1)`** (*«alabeando, excepto en los tramos básicos y final de la aproximación»*), además de omitir los dos destellos nocturnos (`NOR-04`).
  5. La **transmisión a ciegas** (`cap05:59-68`) omite el requisito obligatorio de anunciar la **hora prevista de la siguiente transmisión** (`SERA.14085(b)(2)`), y el capítulo no incorpora el marco vigente de fallo de radio (**`SERA.14083`**, aplicable desde 1-05-2025) ni las notas de permiso diferido de las señales luminosas (`NOR-05`).
  6. El **uso del transpondedor operativo** (`cap07:87`) se presenta como mera «práctica correcta» fuera de TMZ y clases A/C/D, cuando **`SERA.13001(a)`** lo impone como obligación general en vuelo, y **omite la exención específica para planeadores** sin suministro eléctrico suficiente de **`SERA.13001(c)`** (`NOR-06`).
- **Figuras con errores técnicos graves (4 altas confirmadas):**
  7. `04-cap02-puntos-notificacion.jpg` es una **carta VAC generada por IA** que falsifica la VAC oficial de Salamanca/Matacán (`AD 2-LESA VAC 1`) con aberraciones técnicas (`CTE SALAMANCA SFC - FL500` donde la real dice `CTR SALAMANCA SFC - FL100`, rumbo `910°`, `NAT A11`, radioayudas y topónimos inventados) (`TEC-01`).
  8. `04-cap04-viento-mag-geo.jpg` presenta una **rosa de rumbos corrupta** (faltan `70`, `190`, `210`, `220`; repite `240`), flechas de viento mal orientadas y el arco de declinación colocado en el cuadrante sur (`TEC-02`).
  9. `04-cap02-frecuencia-correcta.jpg` muestra sintonizada **`123.45`** (frecuencia de charla aire-aire) para el circuito de un aeródromo, con trayectorias contradictorias en pista 27 y un velero puro despegando solo «subiendo 2.000 pies» (`TEC-03`).
  10. `04-cap07-bloqueo-montana.jpg` dibuja las ondas VHF del relé **curvándose** sobre la montaña (contradiciendo la línea de mira VHF), antenas flotantes, una torre de control de **`800 m`** y frecuencias inventadas (`TEC-04`).
- **Coherencia estructural (1 alta confirmada):**
  11. Permanecen **cuatro remisiones internas rotas** tras la renumeración de 9 a 7 capítulos: tres envían al inexistente **capítulo 9** (`cap01:11`, `cap02:255`, `cap03:153`) y el post-it de `cap02:299` remite al **cap. 7** para fallo de radio (hoy cap. 5) (`COH-01`).

A ello se suman **13 hallazgos medios confirmados**: límite superior antiguo de banda VHF (`136,975 MHz` vs `117,975–137 MHz` / canal `136,990`); atribuciones normativas erróneas al Anexo 10 y a Part-SAO; sufijo «Radio» y confusión `zona de tránsito de aeródromo (CTR)`; atribución falsa de la tabla de frecuencias de `cap07:63-73` a `AIP GEN 3.4` (que no contiene dichas frecuencias), omisión de la excepción `AD 1.3-1` en la exención hasta `31-12-2028` (`ENR 1.8-2`) y falta del plazo AFIL de 10 min (`ENR 1.10`); omisión de cancelación de emergencia y `TRÁNSITO DE SOCORRO TERMINADO` en `cap06`; falta de ejercicios en 4 capítulos procedimentales; mezcla sin aviso de metros y pies en llamadas ATC/FIS en España; fraseología `SERA.14045`/`14075` incompleta e idioma inglés de ATIS/VOLMET en España (`GEN 3.4 §3.4`); defectos visuales en otras 6 figuras; desalineaciones cuerpo–post-it–Anki; saltos frecuentes al tratamiento de *usted*, una figura sin citar y lista de interceptación fragmentada en Typst; omisión del Anexo 10 y de `2023/1770` en `bibliografia.qmd`; y lagunas parciales de syllabus (`SYL-01`). Los detalles menores de ortotipografía y estilo se agrupan en `ED-02`.

| Dimensión | Veredicto | Motivo breve |
| --- | --- | --- |
| Calidad pedagógica | requiere correcciones | Excelente adaptación al planeador, pero faltan ejercicios en 4 capítulos (`PED-01`), se mezclan metros/pies sin aviso (`PED-02`), falta fraseología básica y ejemplos ATIS/AIREP (`PED-03`), y 4 figuras generan modelos mentales falsos (`TEC-01`–`TEC-04`). |
| Calidad editorial | requiere correcciones | Preliminares comunes idénticos byte a byte al libro 01, pero hay 4 remisiones a capítulos inexistentes/erróneos (`COH-01`), saltos reiterados a *usted* (todo el post-it de `cap05`), 1 figura sin citar (`@fig-`), flechas perdidas en `cap01` y omisión del Anexo 10 en `bibliografia.qmd` (`COH-03`, `ED-01`, `ED-02`). |
| Fiabilidad técnica y normativa | requiere correcciones *(verificación normativa completa; 2 consultas operacionales a `FI(S)`)* | 6 altas normativas confirmadas (`NOR-01`–`NOR-06`), 4 altas técnicas en figuras (`TEC-01`–`TEC-04`) y atribución refutada en `GEN 3.4` (`NOR-10`). Todas las normas primarias UE, EASA, España, AIP y OACI Anexo 10 Vol. II han sido verificadas en texto íntegro local. |
| Cobertura del syllabus | correcto con mejoras | Los 7 epígrafes y 3 subepígrafes de `AMC1 SFCL.130` están presentes; faltan elementos clave en 4.1 (`SERA.14035`), 4.3 (`SERA.14075(c)`), 4.4 (nubes/visibilidad en voz, idioma inglés ATIS/VOLMET, ejemplo ATIS/AIREP), 4.5 (`SERA.14083`/`14085`), 4.6 (cancelación MAYDAY) y 4.7 ($1{,}23(\sqrt{H_1}+\sqrt{H_2})$). |
| Coherencia y derivados | requiere correcciones | Remisiones rotas (`COH-01`), contradicción `cap01` vs `cap03` en abreviación y `cap02` vs `cap03` en colación del viento (`NOR-03`), fórmula VHF sin unidades en post-it/Anki, CAVOK/luces/POB recortados en post-it/Anki (`COH-02`), e impactos en `en/04-communications/` y banco de examen. |

**Recomendación editorial:** **`apto con correcciones`.** La estructura y el enfoque del manual son sólidos y no requieren reescritura general; resolviendo las 11 incidencias altas de prioridad 1 y los ajustes medios de prioridad 2 —junto a las dos consultas operacionales a `FI(S)`— el libro quedará listo para la versión `1.0`.

### Veredicto por capítulo

| Cap. | Título | Peor hallazgo | Recomendación |
| --- | --- | --- | --- |
| 01 | Definiciones | alta (`NOR-01`, `NOR-02`, `COH-01`); media (`NOR-07`, `NOR-08`, `NOR-09`, `PED-01`, `PED-03`, `COH-03`) | apto con correcciones |
| 02 | Comunicaciones VFR | alta (`TEC-01`, `TEC-03`, `COH-01`); media (`NOR-09`, `NOR-10`, `PED-02`, `COH-02`, `COH-03`) | apto con correcciones |
| 03 | Procedimientos operativos generales | alta (`NOR-01`, `NOR-03`, `COH-01`); media (`NOR-07`, `NOR-11`, `PED-01`, `PED-03`, `TEC-05`, `COH-03`) | apto con correcciones |
| 04 | Términos de información meteorológica relevantes (VFR) | alta (`TEC-02`); media (`PED-03`, `TEC-05`, `COH-02`) | apto con correcciones |
| 05 | Acciones ante fallo de comunicaciones | alta (`NOR-04`, `NOR-05`); media (`PED-01`, `COH-02`, `COH-03`) | apto con correcciones |
| 06 | Procedimientos de socorro (*distress*) y urgencia (*urgency*) | media (`NOR-11`, `PED-01`, `PED-02`, `TEC-05`, `COH-03`) | apto con mejoras |
| 07 | Principios generales de propagación VHF y asignación de frecuencias | alta (`NOR-01`, `NOR-06`, `TEC-04`); media (`NOR-07`, `NOR-10`, `COH-02`, `SYL-01`) | apto con correcciones |
| — | Apéndices (Syllabus y Códigos Q) | baja (`ED-02`) | apto con mejoras |
| — | Glosario | alta (`NOR-01`); media (`NOR-07`, `NOR-08`) | apto con correcciones |
| — | Bibliografía | media (`ED-01`) | apto con mejoras |
| — | Preliminares comunes | — | apto |

---

## Hallazgos

Los hallazgos se ordenan por severidad y, dentro de cada nivel, por capítulo de aparición. Los defectos menores de ortotipografía, grafía oficial y formato se agrupan en una tabla compacta (`ED-02`) al final de la sección.

### Bloqueante

Ninguno.

---

### Alta

#### [NOR-01] Cita del Reglamento (UE) n.º 1079/2012 (derogado) como norma vigente y código europeo erróneo `ETSO-C169a`

**Categoría:** normativa  
**Dimensiones afectadas:** normativa, técnica, coherencia  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `04-comunicaciones/cap01-definiciones-y-tecnica-de-comunicacion.qmd:154`, `04-comunicaciones/cap03-procedimientos-operativos-generales.qmd:153,165`, `04-comunicaciones/cap07-principios-generales-de-propagacion-vhf-y-asignacion-de-frecuencias.qmd:25,28`, `04-comunicaciones/glosario.qmd:114`

> `cap01:154`: * **Introducción**: Las comunicaciones aeronáuticas de voz se realizan en VHF (118–136,975 MHz), reguladas por el Anexo 10 de la OACI. El espaciado de canales en Europa es de 8,33 kHz (Reglamento UE 1079/2012). La estación en tierra es la «estación aeronáutica»; el piloto opera desde la «estación de aeronave».  
> `cap03:153`: En la práctica, ese requisito se reconoce por el marcado **ETSO-C169a**, el estándar técnico europeo que certifica una radio VHF para el espaciado de 8,33 kHz.  
> `cap07:25`: El Reglamento de ejecución (UE) N.º 1079/2012 impuso la transición en toda Europa. En España, desde el **31 de diciembre de 2022**, los vuelos VFR tienen que ir equipados con radios «compatibles con 8,33» (**8,33 compliant**). Los IFR cumplieron antes.

**Problema:** Dos errores normativos vigentes sobre canalización de 8,33 kHz:
1. El **Reglamento de Ejecución (UE) n.º 1079/2012** fue **derogado el 5 de octubre de 2023** por el **Reglamento de Ejecución (UE) 2023/1770** de la Comisión, de 12 de septiembre de 2023 (DOUE L 228 de 15-09-2023), que traslada el régimen de equipos de a bordo de 8,33 kHz a su Anexo I, Título 2 (`AUR.COM.3001`–`AUR.COM.3005`), mientras el Reglamento de Ejecución (UE) 2023/1771 conserva las exenciones notificadas. Aunque `cap07:28` menciona `Reg. 2023/1770 y 2023/1771` de pasada para las exenciones, `cap01:154`, `cap03:165`, `cap07:25` y `glosario:114` presentan al 1079/2012 como norma en vigor. Además, según `AIP España ENR 1.8-1`, la resolución DGAC de exención VFR expiró el **1 de enero de 2023** (cubría hasta el 31-12-2022 / 01-01-2023).
2. En `cap03:153,165` se denomina **`ETSO-C169a`** al estándar técnico europeo. En el catálogo CS-ETSO de EASA, el prefijo `2C` distingue los estándares europeos con requisitos propios adicionales respecto a la TSO estadounidense (precisamente EUROCAE ED-23C / 8,33 kHz): el código correcto es **`ETSO-2C169a`** y su actualización vigente **`ETSO-2C169b`** (`ED Decision 2025/017/R`); `TSO-C169a` es el código FAA.

**Impacto:** El alumno memoriza una norma derogada en 2023 y una designación ETSO inexistente, ambos evaluados en el mazo Anki (`cap01.yml`, `cap03.yml`) y en el banco de examen local.

**Evidencia:**
- Comisión Europea, *Reglamento de Ejecución (UE) 2023/1770 de la Comisión, de 12 de septiembre de 2023* (`recursos/fuentes/ue/reg-2023-1770-equipos-espacio-aereo-833khz.pdf`, DOUE L 228 de 15-09-2023, pp. 39–48; BOE/DOUE https://www.boe.es/doue/2023/228/L00039-00048.pdf, consultado 2026-12-11): deroga los Reglamentos (CE) n.º 29/2009 y (UE) n.º 1206/2011, 1207/2011 y **1079/2012**, y fija las reglas de separación de canales vocales en Anexo I, Título 2 (`AUR.COM.3001`, `AUR.COM.3005`).
- Comisión Europea, *Reglamento de Ejecución (UE) n.º 1079/2012* consolidado a `2023-10-05` (`recursos/fuentes/ue/reg-1079-2012-espaciado-833khz-DEROGADO-consol-2023-10-05.pdf`, Cellar UE, consultado 2026-12-11): consta derogado el 05-10-2023.
- ENAIRE, *AIP España ENR 1.8-1* (`recursos/fuentes/aip/aip-espana-ENR_1_8_en.pdf`, AIRAC AMDT 05/24, WEF 13-06-2024, consultado 2026-12-11): *«La vigencia de esta resolución expiró el 1 de enero de 2023. Si bien el Reglamento (UE) nº 1079/2012 […] ha sido derogado por el Reglamento de Ejecución (UE) 2023/1770 […]»*.
- EASA, *CS-ETSO Amendment 18* (`recursos/fuentes/easa/easa-cs-etso-amdt18-2025.pdf`, anexo de `ED Decision 2025/017/R`, 08-09-2025, Subpart B, pp. 100–104; https://www.easa.europa.eu/en/downloads/142453/en, consultado 2026-12-11): **`ETSO-2C169b`** — *«VHF RADIO COMMUNICATIONS EQUIPMENT OPERATING WITHIN THE RADIO FREQUENCY RANGE 117.975 TO 137.000 MEGAHERTZ […] This includes 25 and 8.33 kHz channel spacing capabilities.»*

**Propuesta:** Referenciar el **Reglamento de Ejecución (UE) 2023/1770** como norma vigente de 8,33 kHz (mencionando en `cap07:25` que sustituyó al histórico Reglamento 1079/2012 y que la exención VFR española expiró el 1 de enero de 2023), y sustituir `ETSO-C169a` por **`ETSO-2C169a` (o la revisión vigente `ETSO-2C169b`)**.

**Derivados afectados:** resumen (`cap01:154`, `cap03:165`), glosario (`glosario.qmd:114`), Anki (`tools/anki/mazos/04-comunicaciones/cap01.yml:16-17`, `cap03.yml:100-102`), bibliografía (`bibliografia.qmd`), edición inglesa (`en/04-communications/cap01`, `cap03`, `cap07`, `glossary` y sus mazos Anki), banco de examen local (`examenes/lecciones/04-comunicaciones-leccion-03.md`, `07.md`, `examenes/oficial/04-comunicaciones-examen-50.md`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-04.md`.

---

#### [NOR-02] Reglas incompletas e incorrectas de transmisión de números y canales VHF (`SERA.14035(a)(1)` y `(a)(6)`)

**Categoría:** normativa  
**Dimensiones afectadas:** normativa, técnica, pedagogía  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `04-comunicaciones/cap01-definiciones-y-tecnica-de-comunicacion.qmd:67-77,88-91,158`

> `cap01:72-77`: La excepción: centenas y miles exactos se dicen como unidades:  
> * «200»  «*doscientos*»  
> * «2000»  «*dos mil*»  
> * «2600»  «*dos mil seiscientos*»  
> * «25000»  «*dos cinco mil*»  
> `cap01:90-91`: * 123.500  «*uno dos tres coma cinco cero cero*»  
> * 124.400  «*uno dos cuatro coma cuatro cero cero*»  
> `cap01:158`: Frecuencias con «coma»: «*uno dos cuatro coma cuatro cero*».

**Problema:**
1. La excepción de centenas y millares redondos se presenta sin restringir a qué magnitudes se aplica. Según **`SERA.14035(a)(1)`**, los números empleados en **distintivo de llamada, rumbo, dirección y velocidad del viento, y pista** se transmiten **siempre dígito a dígito** (un rumbo `200°` o viento `200°` es *«dos cero cero»*, nunca *«doscientos»*). El reglaje de altímetro se dice dígito a dígito salvo `1 000 hPa` (*«mil»*), los niveles de vuelo salvo centenas redondas (`FL 100` → *«cien»*) y los códigos de transpondedor salvo millares redondos (`7000` → *«siete mil»*). Solo las demás magnitudes (altitudes, alturas de nubes, visibilidad, RVR — `SERA.14035(a)(2)`) siguen la regla general de centenas y millares redondos.
2. En transmisión de canales VHF, el cuerpo (`:90-91`) transmite `123.500` y `124.400` con **6 dígitos** (*«cinco cero cero»*, *«cuatro cero cero»*), mientras el post-it (`:158`) y la tarjeta Anki (`cap01.yml:88`) lo hacen con **5 dígitos** (*«cuatro cero»*). **Ambas formas incumplen `SERA.14035(a)(6)`**: se pronuncian los seis dígitos del designador del canal VHF, **salvo cuando tanto el 5.º como el 6.º dígito son cero**, en cuyo caso se transmiten **únicamente los cuatro primeros dígitos** (`123,500` → *«uno dos tres coma cinco»*; `124,400` → *«uno dos cuatro coma cuatro»*). En cambio, canales de 8,33 kHz (`118,005`, `118,010`) y canales de 25 kHz acabados en `.x25`, `.x50` o `.x75` sí se transmiten con los seis dígitos completos (*«uno uno ocho coma cero cero cinco»*, *«uno uno ocho coma cero cinco cero»*).

**Impacto:** El alumno aplica una regla antirreglamentaria a rumbos y vientos redondos y aprende al revés la regla de 4 frente a 6 dígitos para canales VHF de 25 kHz y 8,33 kHz.

**Evidencia:** Reglamento de Ejecución (UE) n.º 923/2012 (SERA), consolidado a 2025-05-01 (`recursos/fuentes/ue/reg-923-2012-sera-consol-2025-05-01.pdf`, pp. 73–74), **`SERA.14035(a)(1)–(2)` y `(a)(6)`**: *«Los seis dígitos del designador numérico se utilizarán para identificar el canal de transmisión de comunicaciones radiotelefónicas en muy alta frecuencia (VHF), salvo que tanto el quinto como el sexto dígito sean cero, en cuyo caso únicamente se utilizarán los cuatro primeros dígitos.»* Confirmado con la tabla de ejemplos de **`GM1 SERA.14035(a)(6)`** en EASA *Easy Access Rules for SERA* (`recursos/fuentes/easa/easa-easy-access-rules-sera-2025-08.pdf`, ago. 2025, p. 189). URL: https://eur-lex.europa.eu/legal-content/ES/TXT/?uri=CELEX:02012R0923-20250501 (consultada 2026-12-11).

**Propuesta:** Explicitar en `cap01:65-78` qué magnitudes van siempre dígito a dígito (`SERA.14035(a)(1)`) y cuáles admiten centenas/millares redondos (`SERA.14035(a)(2)`), y sustituir `:88-91` por la regla de 6 dígitos con la excepción del 5.º y 6.º dígito cero (`123,500` → 4 dígitos; `123,375`, `118,005`, `118,050` → 6 dígitos). Alinear el post-it (`:158`) y la tarjeta Anki (`cap01.yml:84-92`).

**Derivados afectados:** resumen (`cap01:158`), Anki (`tools/anki/mazos/04-comunicaciones/cap01.yml:77-92`), edición inglesa (`en/04-communications/cap01-definitions.qmd`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-04.md`.

---

#### [NOR-03] Regla de abreviación de indicativos errónea en `cap03` y ejemplo que incumple `SERA.14050(b)(1)` y colaciona el viento

**Categoría:** normativa  
**Dimensiones afectadas:** normativa, coherencia, pedagogía  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `04-comunicaciones/cap03-procedimientos-operativos-generales.qmd:17-23`

> `cap03:17`: *— «Sabadell Torre, Delta Kilo India Alfa Victor, en punto de espera pista uno dos, listo para salida.»*  
> `cap03:19`: El controlador responde. A partir del segundo intercambio puedes abreviar el indicativo a las tres últimas letras, pero solo si la dependencia lo ha iniciado primero.  
> `cap03:23`: *— «Autorizado despegar pista uno dos, viento cero nueve cero grados seis nudos, Alfa Victor.»*

**Problema:** Reúne tres errores en siete líneas:
1. Afirma que el indicativo se abrevia **«a las tres últimas letras»**, lo que contraviene **`SERA.14050(b)(1)`** (primer carácter de la matrícula + al menos los dos últimos caracteres) y contradice `cap01:121` (`EC-DPE` → `Eco Papa Eco`).
2. El ejemplo de `:23` abrevia `Delta Kilo India Alfa Victor` (`D-KIAV`) a **`Alfa Victor`** (solo las dos últimas letras, suprimiendo el primer carácter `Delta`; la forma reglamentaria es **`Delta Alfa Victor`** o `Delta India Alfa Victor`, salvo si llevase prefijo de fabricante/modelo conforme a `GM1 SERA.14050`, que aquí no se usa).
3. El ejemplo de colación repite **`viento cero nueve cero grados seis nudos`**, contradiciendo directamente lo enseñado en `cap02:186` («El viento no hace falta colacionarlo»), `cap02:293` y `cap02.yml:126` («sin el viento»).

**Impacto:** Enseña una abreviación no reglamentaria (riesgo de confusión de identidad entre aeronaves) y contradice las reglas de colación enseñadas en el capítulo anterior.

**Evidencia:** Reglamento de Ejecución (UE) n.º 923/2012 (SERA), consolidado a 2025-05-01 (`recursos/fuentes/ue/reg-923-2012-sera-consol-2025-05-01.pdf`, p. 77), **`SERA.14050(b)(1)`**: *«Tipo a): el primero de los caracteres de la matrícula y por lo menos los dos últimos del distintivo de llamada»*; y `GM2 SERA.14050` en EASA *Easy Access Rules for SERA* (`recursos/fuentes/easa/easa-easy-access-rules-sera-2025-08.pdf`, p. 193). Consultadas 2026-12-11.

**Propuesta:** Corregir `:19` a «el primer carácter de la matrícula seguido de al menos las dos últimas letras» (coherente con `cap01:121`), y cambiar `:23` a *«Autorizado a despegar pista uno dos, Delta Alfa Victor.»* (o unificar el ejemplo a `EC-DPE` → `Eco Papa Eco`).

**Derivados afectados:** edición inglesa (`en/04-communications/cap03-general-operating-procedures.qmd:24`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-04.md`.

---

#### [NOR-04] Acuse de recibo de señales luminosas en vuelo erróneo y sin la exclusión de seguridad en base y final (`SERA Apéndice 1, §3.1.2`)

**Categoría:** normativa  
**Dimensiones afectadas:** normativa, técnica, pedagogía  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `04-comunicaciones/cap05-acciones-ante-fallo-de-comunicaciones.qmd:56`

> `cap05:56`: Al recibir una señal de la Torre en vuelo, acusa recibo de la única forma posible: de día, guiñadas con el timón o balanceos de alas bien visibles. De noche, encendiendo y apagando las luces de aterrizaje o de navegación. En tierra, moviendo los alerones o el timón de dirección.

**Problema:** Presenta tres inexactitudes respecto a **`SERA Apéndice 1, §3.1.2`**, una de ellas con riesgo directo de seguridad operacional:
1. Incluye **«guiñadas con el timón»** en vuelo de día, cuando SERA prescribe únicamente **alabear** (mover el timón de dirección o los alerones corresponde exclusivamente a aeronaves **en tierra**).
2. **Omite la excepción de seguridad obligatoria de SERA:** *«alabeando, **excepto en los tramos básicos y final de la aproximación**»*. Alabear deliberadamente en base o final en un planeador a baja altura y velocidad de aproximación implica riesgo real de pérdida asimétrica o impacto de punta de ala.
3. De noche, omite que deben emitirse **dos destellos** (encender y apagar **dos veces** los faros de aterrizaje o, en su defecto, las luces de navegación).

**Impacto:** Enseña una señal inexistente en vuelo y puede inducir a un alumno a alabear en base o final para confirmar la luz verde fija de autorización de aterrizaje.

**Evidencia:** Reglamento de Ejecución (UE) n.º 923/2012 (SERA), consolidado a 2025-05-01 (`recursos/fuentes/ue/reg-923-2012-sera-consol-2025-05-01.pdf`, p. 95), **Apéndice 1, §3.1.2**: *«a) En vuelo: 1) durante las horas de luz diurna: — alabeando, excepto en los tramos básicos y final de la aproximación; 2) durante las horas de oscuridad: — emitiendo destellos dos veces con los faros de aterrizaje de la aeronave, o si no dispone de ellos, encendiendo y apagando, dos veces, las luces de navegación. b) En tierra: 1) durante las horas de luz diurna: — moviendo los alerones o el timón de dirección; […]»*. Consultada 2026-12-11.

**Propuesta:** Sustituir `cap05:56` por: «Al recibir una señal de la Torre en vuelo, acusa recibo conforme a SERA (Apéndice 1, 3.1.2): de día, **alabeando —excepto en los tramos base y final de la aproximación—**; de noche, **emitiendo dos destellos** con los faros de aterrizaje o encendiendo y apagando **dos veces** las luces de navegación. En tierra, de día, moviendo los alerones o el timón de dirección.» Actualizar la tarjeta Anki `cap05.yml:48-55`.

**Derivados afectados:** Anki (`tools/anki/mazos/04-comunicaciones/cap05.yml:52-54`), edición inglesa (`en/04-communications/cap05-action-required-to-be-taken-in-case-of-communication-failure.qmd`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-04.md`.

---

#### [NOR-05] Transmisión a ciegas incompleta (`SERA.14085(b)(2)`) y fallo de radio sin actualizar a `SERA.14083`

**Categoría:** normativa  
**Dimensiones afectadas:** normativa, pedagogía  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `04-comunicaciones/cap05-acciones-ante-fallo-de-comunicaciones.qmd:15-26,42-44,59-68`

> `cap05:42`: * [●●●]{.luz-verde} **Serie de destellos verdes**: Regrese para aterrizar.  
> `cap05:44`: * ○○○ **Serie de destellos blancos**: Aterrice en este aeródromo.  
> `cap05:65`: *«Transmitiendo a ciegas debido a fallo del receptor. Transmitiendo a ciegas. Torre de San Javier, planeador EC-EPE, a 5 millas del punto Sierra a 2.000 pies, intención entrar en zona y proceder a inicial de pista 23 para toma completa.»*

**Problema:**
1. En la transmisión a ciegas por fallo de receptor, **`SERA.14085(b)`** establece tres obligaciones: (1) transmitir el mensaje seguido de una repetición completa, (2) **comunicar la hora de su siguiente transmisión prevista**, y (3) cuando se preste ATS, informar de las intenciones del piloto al mando. Tanto el texto (`:67`) como el ejemplo (`:65`) omiten el punto (2) (hora de la siguiente transmisión).
2. El capítulo no incorpora la reforma vigente de **`SERA.14083(a)`** (Reglamento (UE) 2024/404, aplicable desde el **1 de mayo de 2025**): antes de ejecutar el procedimiento NORDO, el piloto intentará contacto en el canal usado previamente, en otro canal adecuado para la ruta y con la dependencia ATS, otras dependencias ATS u otras aeronaves utilizando **todos los medios disponibles** (incluidos teléfonos móviles si hay cobertura).
3. En `cap05:42,44`, se omite la nota clave `(*)` de **SERA Apéndice 1, Tabla AP 1-1** en destellos verdes («Regrese para aterrizar») y destellos blancos («Aterrice en este aeródromo y diríjase a la plataforma»): **«A su debido tiempo se le dará permiso para aterrizar y para el rodaje»** — es decir, ninguna de las dos señales autoriza todavía a aterrizar (el permiso de aterrizaje es la luz verde fija).

**Impacto:** El alumno deja fuera un elemento obligatorio y examinable de la transmisión a ciegas (`SERA.14085(b)(2)`), desconoce el procedimiento europeo vigente (`SERA.14083`) y puede confundir destellos verdes o blancos con autorización inmediata de aterrizaje.

**Evidencia:** Reglamento de Ejecución (UE) n.º 923/2012 (SERA), consolidado a 2025-05-01 (`recursos/fuentes/ue/reg-923-2012-sera-consol-2025-05-01.pdf`), **`SERA.14083(a)` y `(c)`** (pp. 80–82), **`SERA.14085(b)(1)–(3)`** (p. 83) y **Apéndice 1, Tabla AP 1-1** (p. 94). Consultada 2026-12-11.

**Propuesta:** Incorporar en `cap05:65-67` la obligación de indicar la **hora prevista de la siguiente transmisión** (`SERA.14085(b)(2)`), añadir la secuencia previa de intentos de contacto por todos los medios de `SERA.14083(a)`, y añadir en `:42,44` la nota de autorización diferida (`*`) y el texto completo de destellos blancos («… y diríjase a la plataforma»).

**Derivados afectados:** resumen (`cap05:75`), Anki (`tools/anki/mazos/04-comunicaciones/cap05.yml:57-64`), glosario (`glosario.qmd:95-96`), edición inglesa (`en/04-communications/cap05-*.qmd`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-04.md`.

---

#### [NOR-06] Uso del transpondedor operativo degradado a recomendación y omisión de la exención eléctrica de planeadores (`SERA.13001(a)` y `(c)`)

**Categoría:** normativa  
**Dimensiones afectadas:** normativa, pedagogía  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `04-comunicaciones/cap07-principios-generales-de-propagacion-vhf-y-asignacion-de-frecuencias.qmd:87,103`

> `cap07:87`: Llevarlo operativo es obligatorio dentro de una **TMZ** (*Transponder Mandatory Zone*) y allí donde lo exijan la clase de espacio aéreo o el AIP-España (ENR 1.6): las clases A y C lo requieren, y la D generalmente (véase la tabla del **Libro 1 — Derecho Aéreo y Procedimientos de Control de Tránsito Aéreo (ATC)**, capítulo 7). Fuera de esos espacios sigue siendo muy recomendable en cualquier zona con tráfico: si está instalado y operativo, la práctica correcta es llevarlo encendido y en modo ALT (transmisión de altitud).

**Problema:**
1. **`SERA.13001(a)`** no trata llevar encendido un transpondedor instalado como una mera «práctica correcta»: impone la **obligación legal** de utilizarlo **en todo momento durante el vuelo** si la aeronave dispone de un transpondedor SSR operativo, independientemente de si el espacio aéreo utiliza SSR con fines ATS.
2. **Omite la exención específica más relevante para planeadores (`SERA.13001(c)`):** fuera de los espacios designados como de uso obligatorio de transpondedor (TMZ / áreas de `ENR 1.6`), las aeronaves **que no dispongan de suministro eléctrico suficiente** quedan exentas de utilizarlo en todo momento.
3. Al remitir a `AIP-España (ENR 1.6)`, resume de forma imprecisa «clases A y C, y la D generalmente», omitiendo las áreas concretas establecidas en **`AIP España ENR 1.6 §2.1`**: obligatorio en las FIR/UIR Madrid, Barcelona y Canarias a **FL145 o superior**, dentro de las **TMAs de Madrid, Zaragoza, Sevilla, Barcelona, Palma de Mallorca, Valencia** (con espacios delegados) y **Canarias** a cualquier nivel, y en las **TMZ** (publicadas en la carta **`ENR 6.11`**, no genéricamente «carta ENR 6» como dice `cap07:103` y `cap07.yml:80`).

**Impacto:** Rebaja una obligación reglamentaria europea a simple recomendación y oculta al piloto de planeador la exención por autonomía eléctrica que ampara la gestión de baterías en vuelos largos fuera de TMZ/TMA.

**Evidencia:**
- Reglamento de Ejecución (UE) n.º 923/2012 (SERA), consolidado a 2025-05-01 (`recursos/fuentes/ue/reg-923-2012-sera-consol-2025-05-01.pdf`, p. 70), **`SERA.13001(a)` y `(c)`**: *«a) Cuando una aeronave esté equipada con un transpondedor SSR operativo, el piloto lo utilizará en todo momento durante el vuelo, independientemente de si la aeronave se encuentra o no en un espacio aéreo en el que se utiliza el SSR con fines ATS. […] c) Salvo en los casos de que una aeronave se encuentre en un espacio aéreo designado por la autoridad competente como de uso obligatorio del transpondedor, las aeronaves que no dispongan de suministro eléctrico suficiente quedan exentas del requisito de utilizar el transpondedor en todo momento.»*
- ENAIRE, *AIP España ENR 1.6* (`recursos/fuentes/aip/aip-espana-ENR_1_6_es.pdf`, §2.1) y carta TMZ `ENR 6.11` (`insignia.enaire.es/?TYPE=TMZ`). Consultadas 2026-12-11.

**Propuesta:** Reformular `cap07:87` para distinguir: (a) dónde es obligatorio llevar y operar transpondedor (TMZ —carta `ENR 6.11`— y áreas de `AIP España ENR 1.6`: FL145+, TMAs principales y espacios delegados); (b) obligación general de llevarlo encendido si está instalado y operativo (`SERA.13001(a)`), con la exención por suministro eléctrico limitado fuera de zonas obligatorias (`SERA.13001(c)`). Precisar `ENR 6.11` en `cap07:103` y `cap07.yml:80`.

**Derivados afectados:** resumen (`cap07:103`), Anki (`tools/anki/mazos/04-comunicaciones/cap07.yml:76-83`), edición inglesa (`en/04-communications/cap07-*.qmd`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-04.md`.

---

#### [TEC-01] Carta VAC falsificada por IA en `04-cap02-puntos-notificacion.jpg` con aberraciones aeronáuticas (`FL500`, `910°`, `NAT A11`, topónimos corruptos)

**Categoría:** técnica  
**Dimensiones afectadas:** técnica, pedagogía, editorial  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `04-comunicaciones/imagenes/04-cap02-puntos-notificacion.jpg`, citada en `04-comunicaciones/cap02-comunicaciones-vfr.qmd:160,164`

> `cap02:160`: `![Puntos de notificación visual (VFR) en un CTR](imagenes/04-cap02-puntos-notificacion.jpg){#fig-04-cap02-puntos-notificacion}`

**Problema:** Inspección visual directa y contraste con la carta oficial real de ENAIRE (`recursos/fuentes/aip/aip-espana-AD_2_LESA_VAC_1_en.pdf`) confirman que la figura es una imitación generada por IA de la VAC de Salamanca/Matacán (`LESA`) plagada de errores técnicos graves y texto corrupto:
- **`CTE SALAMANCA [D] SFC - FL500`** (un CTR hasta 50.000 pies y siglas erróneas), donde la carta real publica **`CTR SALAMANCA [D] SFC - FL100`**.
- **`ATZ SALAMANCA [D] SFC - 3800 ft AGL (1)`**, donde la real publica **`ATZ SALAMANCA [D] SFC - 3000 ft HGT (1)`**.
- Rumbos imposibles o contradictorios: **`910°`** en el pasillo sur, **`281°`** rotulado sobre una flecha que apunta hacia el ESE (~105°), **`1013`** en mitad de una ruta y **`299°`** junto a **`005°`** en un tramo vertical (los rumbos reales de la VAC son `013°/193°`, `281°/101°`, `353°/173°`).
- Rótulos de altitud corruptos: **`NAT A11 1600 AGL`**, **`NAT A11 T106 AGL`**, **`NAT A11 T010 AGL`**, **`NAT 111 10FT TTV`**, donde la carta real indica **`MAX ALT 1000 AGL`** / **`MAX ALT 500 AGL`**.
- Zonas restringidas y radioayudas deformadas: **`LESTLA`** y **`LESY1B VOR/D1 AGL`** (reales: `LER71A`, `LER71B`), **`DBE DME`** y **`TACAN CERAL TCE 92X`** (reales: `VOR/DME 112.20 BBI`, `TACAN CH80X TSC`).
- Escala rota (`0 — 5 — 250.000 — 10 Km`) y topónimos corruptos: `ESTRECHÓN DE HUEMBOS` (real: *Estación de Huelmos*), `PELDEPORTIVO BELMÁRTECN` (*Polideportivo Helmántico*), `N. U. DE SALAMANCA` (*H. U. de Salamanca*), `PEÑASANDA DE BRACAMONTE` (*Peñaranda de Bracamonte*) y `Acd. de Rétortillo` (*Azud de Riolobos*).

**Impacto:** Expone al alumno a leer una carta aeronáutica falsa llena de límites, rumbos y simbología imposibles justo al explicarle cómo consultar las cartas VAC oficiales del AIP España.

**Evidencia:** Inspección visual directa de `04-comunicaciones/imagenes/04-cap02-puntos-notificacion.jpg` y contraste con ENAIRE, *AIP España AD 2-LESA VAC 1* (`recursos/fuentes/aip/aip-espana-AD_2_LESA_VAC_1_en.pdf`, descargada 2026-12-11).

**Propuesta:** Sustituir la imagen IA por un **recorte oficial anotado de la carta real `AD 2-LESA VAC 1` de ENAIRE** (citando fuente y fecha AIRAC y aclarando que es solo ilustrativa y no apta para navegación), o bien por un esquema vectorial limpio creado a propósito sin artefactos.

**Derivados afectados:** figura `04-comunicaciones/imagenes/04-cap02-puntos-notificacion.jpg`, edición inglesa `en/04-communications/imagenes/04-cap02-puntos-notificacion.jpg`.

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-04.md`.

---

#### [TEC-02] Rosa de rumbos corrupta, flechas de viento desalineadas y arco de declinación erróneo en `04-cap04-viento-mag-geo.jpg`

**Categoría:** técnica  
**Dimensiones afectadas:** técnica, pedagogía  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `04-comunicaciones/imagenes/04-cap04-viento-mag-geo.jpg`, citada en `04-comunicaciones/cap04-terminos-de-informacion-meteorologica-relevantes-vfr.qmd:54,59`

> `cap04:59`: `![Diferencia entre viento magnético (radio) y geográfico (mapas)](imagenes/04-cap04-viento-mag-geo.jpg){#fig-04-cap04-viento-magnetico-geografico}`

**Problema:** Inspección visual directa detecta cuatro defectos técnicos graves:
1. La **graduación de la rosa de rumbos está rota**: faltan `70`, `190`, `210` y `220`, y **duplica `240`** en secuencia incoherente (`230, 240, 250, 240, 260`).
2. La flecha gris rotulada `240° Norte geográfico` apunta hacia **`215°–220°`** de la rosa, mientras la flecha azul (`240° M Norte magnético`) apunta hacia **`235°–240°`** (una separación exagerada de ~20° sin explicar que está amplificada para visualización).
3. El arco rotulado **`DECLINACIÓN MAGNÉTICA`** está colocado en el cuadrante sur (entre `180°` y `215°`) y no entre el Norte verdadero y el Norte magnético ni entre los dos vectores.
4. Las flechas salen desde el centro hacia fuera (como un rumbo) en lugar de mostrar la convención meteorológica aeronáutica (un viento de `240°` **procede de** `240°` y sopla hacia `060°`).

**Impacto:** Confunde un concepto esencial de meteorología y navegación (referencia magnética frente a geográfica y sentido del vector viento), consolidando una lectura geométricamente errónea.

**Evidencia:** Inspección visual directa de `04-comunicaciones/imagenes/04-cap04-viento-mag-geo.jpg` (2026-12-11); `AIP España GEN 2.1-1` (`recursos/fuentes/aip/aip-espana-GEN_2_1_es.pdf`, AMDT 413/26) y Reglamento (UE) 2017/373 (`MET.TR.205`).

**Propuesta:** Rehacer la figura de forma programática (p. ej. con matplotlib): rosa exacta cada 10° (`000°–350°`), vector de viento entrando **desde** su dirección de procedencia y doble referencia Norte Geográfico (`NG`) / Norte Magnético (`NM`) con el ángulo de declinación acotado en el Norte.

**Derivados afectados:** figura `04-comunicaciones/imagenes/04-cap04-viento-mag-geo.jpg`, edición inglesa `en/04-communications/imagenes/04-cap04-viento-mag-geo.jpg`.

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-04.md`.

---

#### [TEC-03] Figura `04-cap02-frecuencia-correcta.jpg` usa la frecuencia de charla (`123.45`) en circuito y presenta geometría de tráfico imposible

**Categoría:** técnica  
**Dimensiones afectadas:** técnica, pedagogía, coherencia  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `04-comunicaciones/imagenes/04-cap02-frecuencia-correcta.jpg`, citada en `04-comunicaciones/cap02-comunicaciones-vfr.qmd:38,44`

> `cap02:38`: `![Escucha activa de la frecuencia antes de la llegada: A lo largo del tiempo ha ido escuchando los eventos 1, 2, 3, etc.](imagenes/04-cap02-frecuencia-correcta.jpg){#fig-04-cap02-escucha-previa}`

**Problema:**
1. La radio de cabina muestra **`123.45`** (además con solo 2 decimales), que el propio libro (`cap07:69`) define como frecuencia de «charla» aire-aire y no de aeródromo no controlado (`123,500` o la publicada del campo).
2. La geometría de tráfico alrededor de la pista `27` es contradictoria: el designador `27` aparece abajo a la izquierda (despegues y aterrizajes hacia arriba-derecha), pero el Velero Bravo (`3`, «Final pista 27») vuela de través desde la derecha en sentido contrario; el Remolcador Sierra (`2`, «Remolque despegando, pista 27») vuela hacia la izquierda en sentido contrario a la pista; y el Velero Alfa (`4`, «Despegue 27, subiendo 2.000 pies») es un planeador puro sin remolcador ni motor ascendiendo solo.
3. Los cinco indicativos (`VELERO DELTA`, `VELERO BRAVO`, `VELERO ALFA`, `VELERO CHARLIE`, `REMOLCADOR SIERRA`) no son matrículas ni indicativos válidos conforme a `cap01:116-123`.

**Impacto:** Contradice simultáneamente las reglas de frecuencias (`cap07`), circuito (`cap02`) e indicativos (`cap01`), dificultando que el alumno construya una imagen mental coherente del circuito.

**Evidencia:** Inspección visual directa de `04-comunicaciones/imagenes/04-cap02-frecuencia-correcta.jpg` (2026-12-11); contraste con `cap01:116-123`, `cap02:58-64` y `cap07:69-70`.

**Propuesta:** Rehacer la ilustración con una frecuencia de aeródromo no controlado en formato 3 decimales (`123.500` o `123.400`), circuito a izquierdas coherente con la cabecera `27`, remolque alineado en sentido de despegue y matrículas válidas (`EC-…`).

**Derivados afectados:** figura `04-comunicaciones/imagenes/04-cap02-frecuencia-correcta.jpg`, edición inglesa `en/04-communications/imagenes/04-cap02-frecuencia-correcta.jpg`.

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-04.md`.

---

#### [TEC-04] Figura `04-cap07-bloqueo-montana.jpg` dibuja ondas VHF curvas, antenas flotantes, torre de `800 m` y frecuencias de relé incoherentes

**Categoría:** técnica  
**Dimensiones afectadas:** técnica, pedagogía  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `04-comunicaciones/imagenes/04-cap07-bloqueo-montana.jpg`, citada en `04-comunicaciones/cap07-principios-generales-de-propagacion-vhf-y-asignacion-de-frecuencias.qmd:46,52`

> `cap07:46`: `![Bloqueo orográfico de la señal VHF](imagenes/04-cap07-bloqueo-montana.jpg){#fig-04-cap07-bloqueo-montana}`

**Problema:**
1. Dibuja la señal del relé VHF como **grandes arcos curvos** que rodean la cima de la montaña, contradiciendo visualmente la tesis central del capítulo (`cap07:9,52`): las ondas VHF se propagan **en línea recta** (*line of sight*), por lo que el relé debe representarse con **dos segmentos rectilíneos** (planeador → aeronave puente → estación terrestre).
2. Coloca dos **torres de antena flotando en el aire** (una sobre la cima de `5000 m` y otra encima del avión comercial), sugiriendo un repetidor físico en la cumbre además del avión puente.
3. Acota el edificio de la **Torre de Control en `800 m`** de altura, muestra la matrícula corrupta **`SE BLO`** en el planeador e inventa una leyenda `FRECUENCIA: 122.5 MHz / RELÉ: 130.0 MHz` sin correspondencia con el ejemplo del texto (`123,500` → `Madrid Información`).

**Impacto:** Fija la idea físicamente falsa de que las ondas VHF se curvan por encima de las montañas o requieren un repetidor en la cumbre para el relé aéreo.

**Evidencia:** Inspección visual directa de `04-comunicaciones/imagenes/04-cap07-bloqueo-montana.jpg` (2026-12-11); principio de propagación VHF en línea de mira (`cap07:9-13`).

**Propuesta:** Rehacer la figura dibujando **trazos rectos** (línea roja cortada contra la ladera para el enlace directo; dos segmentos rectos azules planeador → aeronave puente en altura → estación terrestre), eliminando las antenas flotantes, la cota de `800 m` en la torre, la matrícula `SE BLO` y las frecuencias inventadas.

**Derivados afectados:** figura `04-comunicaciones/imagenes/04-cap07-bloqueo-montana.jpg`, edición inglesa `en/04-communications/imagenes/04-cap07-bloqueo-montana.jpg`.

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-04.md`.

---

#### [COH-01] Cuatro remisiones internas rotas tras la renumeración de 9 a 7 capítulos (`capítulo 9` y `cap. 7` por `cap. 5`)

**Categoría:** coherencia  
**Dimensiones afectadas:** coherencia, editorial  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `04-comunicaciones/cap01-definiciones-y-tecnica-de-comunicacion.qmd:11`, `04-comunicaciones/cap02-comunicaciones-vfr.qmd:255,299`, `04-comunicaciones/cap03-procedimientos-operativos-generales.qmd:153`

> `cap01:11`: El espaciado de canales en Europa es **8,33 kHz** (la parte técnica y la normativa están en el capítulo 9).  
> `cap02:255`: Los códigos de emergencia los encontrarás en el capítulo 9.  
> `cap02:299`: Emergencias: **7700** (emergencia activa — **Mayday**) y **7600** (fallo de radio — ver cap. 7).  
> `cap03:153`: Los detalles técnicos y la normativa sobre el espaciado de canales VHF se desarrollan en el capítulo 9.

**Problema:** Al reorganizar el libro de 9 a 7 capítulos en la versión `1.0-rc.5` (17-07-2026), cuatro remisiones internas quedaron sin actualizar en la fuente española: el libro **no tiene capítulo 9** (el contenido de 8,33 kHz y códigos del transpondedor está en el **capítulo 7**), y el fallo de radio (`7600`) está en el **capítulo 5**, no en el 7. En `en/04-communications/` se corrigió `chapter 9` → `chapter 7`, pero en `en/04-communications/cap02-vfr-communications.qmd:304` persiste `7600 (radio failure, see chapter 7)`.

**Impacto:** Envía al alumno a un capítulo inexistente o equivocado dentro del propio manual.

**Evidencia:** Comprobación en `04-comunicaciones/_quarto.yml:21-27` (7 capítulos: `cap01`–`cap07`) y `CHANGELOG-04.md:246-251`.

**Propuesta:** Sustituir `capítulo 9` → `capítulo 7` en `cap01:11`, `cap02:255` y `cap03:153`, y `ver cap. 7` → `ver cap. 5` en `cap02:299` (y en `en/04-communications/cap02-vfr-communications.qmd:304`).

**Derivados afectados:** resumen (`cap02:299`), edición inglesa (`en/04-communications/cap02-vfr-communications.qmd:304`), comentario no vivo en `tools/anki/mazos/01-derecho-aereo-atc/cap07.yml:104`.

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-04.md`.

---

### Media

#### [NOR-07] Límite superior antiguo de la banda VHF (`136,975 MHz`) sin precisar la banda `117,975–137 MHz` ni el último canal 8,33 kHz (`136,990`)

**Categoría:** normativa  
**Dimensiones afectadas:** técnica, normativa  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `04-comunicaciones/cap01-definiciones-y-tecnica-de-comunicacion.qmd:11,154`, `04-comunicaciones/cap03-procedimientos-operativos-generales.qmd:139`, `04-comunicaciones/cap07-principios-generales-de-propagacion-vhf-y-asignacion-de-frecuencias.qmd:7`, `04-comunicaciones/glosario.qmd:114`

> `cap01:11`: Las comunicaciones de voz van en la banda de VHF (*Very High Frequency*), entre **118 MHz y 136,975 MHz**, con modulación de amplitud (AM).

**Problema:** `118,000–136,975 MHz` corresponde al último canal de la antigua separación de **25 kHz**. La banda asignada al servicio móvil aeronáutico VHF en la normativa europea vigente es **`117,975–137,000 MHz`**, y con el espaciado de **8,33 kHz** los canales vocales alcanzan hasta el canal **`136,990`** (frecuencia portadora `136,99166… MHz`).

**Impacto:** Perpetúa un dato de la era de 25 kHz justo junto a la explicación de 8,33 kHz, generando confusión frente a documentación y bancos de preguntas actualizados.

**Evidencia:** Reglamento de Ejecución (UE) 2023/1770 (`recursos/fuentes/ue/reg-2023-1770-equipos-espacio-aereo-833khz.pdf`), Anexo I, Título 2, `AUR.COM.3001` (`117,975–137 MHz`); EASA CS-ETSO Amendment 18 (`recursos/fuentes/easa/easa-cs-etso-amdt18-2025.pdf`, p. 100), `ETSO-2C169b` (`117.975 to 137.000 MHz`). Consultadas 2026-12-11.

**Propuesta:** Indicar la banda `117,975–137 MHz` (canales de voz de `118,000` a `136,975 MHz` en 25 kHz y hasta el canal `136,990` en 8,33 kHz) en `cap01`, `cap03`, `cap07` y `glosario`.

**Derivados afectados:** resumen (`cap01:154`), glosario (`glosario.qmd:114`), Anki (`cap01.yml:16`), edición inglesa (`en/04-communications/`), banco de examen local (`examenes/lecciones/04-comunicaciones-leccion-01.md`, `examenes/oficial/04-comunicaciones-examen-50.md`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-04.md`.

---

#### [NOR-08] Atribuciones normativas imprecisas: colación y grabaciones de 30 días atribuidas al Anexo 10 OACI, y AIREP atribuido a Part-SAO

**Categoría:** normativa  
**Dimensiones afectadas:** normativa, coherencia  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `04-comunicaciones/cap01-definiciones-y-tecnica-de-comunicacion.qmd:25-36`, `04-comunicaciones/glosario.qmd:12`

> `cap01:36`: La obligación de colacionar autorizaciones e instrucciones críticas está establecida en el Anexo 10 al Convenio sobre Aviación Civil Internacional de la OACI. Las comunicaciones grabadas se conservan un mínimo de 30 días, y pueden retenerse indefinidamente si son relevantes para una investigación o reclamación.  
> `glosario:12`: : Informe meteorológico oral que el piloto transmite por radio al FIS o ATC al encontrar condiciones peligrosas no pronosticadas: turbulencia fuerte, engelamiento severo, ondas orográficas intensas, tormentas o ceniza volcánica. Obligatorio conforme al Reglamento SERA y la normativa EASA Part-SAO.

**Problema:**
1. En la UE, la obligación vinculante de colación para pilotos está en **`SERA.8015(e)`** —que incluye además autorizaciones de ruta, instrucciones para mantenerse en espera a distancia/retroceder en pista y **niveles de transición** (incluso en emisiones ATIS), elementos omitidos en `cap01:27-33`— y en OACI procede principalmente del Anexo 11 y PANS-ATM (Doc 4444).
2. La conservación de grabaciones de comunicaciones durante un mínimo de 30 días (y durante más tiempo si son pertinentes para investigaciones) está establecida en el **Reglamento de Ejecución (UE) 2017/373, `ATS.OR.455`** (y OACI Anexo 11 §6.4), no en el Anexo 10.
3. El **Reglamento de Ejecución (UE) 2018/1976 (Part-SAO)** no regula ni menciona el AIREP; la obligación proviene exclusivamente de **`SERA.12005`** (y `SERA.12010`).

**Impacto:** Atribuye obligaciones legales a normas que no las contienen y omite elementos obligatorios de colación (`SERA.8015(e)(1)(iv)`: niveles de transición).

**Evidencia:**
- SERA consolidado a 2025-05-01 (`recursos/fuentes/ue/reg-923-2012-sera-consol-2025-05-01.pdf`), `SERA.8015(e)` (p. 47) y `SERA.12005` (p. 67).
- Reglamento de Ejecución (UE) 2017/373 consolidado a 2026-10-04 (`recursos/fuentes/ue/reg-2017-373-ats-ais-met-consol-2026-10-04.pdf`), `ATS.OR.455` (p. 192).
- Reglamento de Ejecución (UE) 2018/1976 consolidado a 2021-11-15 (`recursos/fuentes/ue/reg-2018-1976-part-sao-sfcl-consol-2021-11-15.pdf`): cero ocurrencias de `AIREP`. Consultadas 2026-12-11.

**Propuesta:** Atribuir la colación a **`SERA.8015(e)`** (completando la lista con autorizaciones de ruta, espera a distancia y niveles de transición), atribuir la conservación de 30 días al **Reglamento (UE) 2017/373 (`ATS.OR.455`)** y corregir `glosario.qmd:12` dejando únicamente **`SERA.12005`**.

**Derivados afectados:** glosario (`glosario.qmd:12,30`), Anki (`cap01.yml:30-35,59-65`), edición inglesa (`en/04-communications/cap01`, `glossary`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-04.md`.

---

#### [NOR-09] Sufijo «Radio» generalizado a toda estación aeronáutica (`cap01:13`) y confusión «zona de tránsito de aeródromo (CTR)» (`cap02:139`)

**Categoría:** normativa  
**Dimensiones afectadas:** técnica, normativa, coherencia  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `04-comunicaciones/cap01-definiciones-y-tecnica-de-comunicacion.qmd:13`, `04-comunicaciones/cap02-comunicaciones-vfr.qmd:139`

> `cap01:13`: En el vocabulario OACI, la estación en tierra es la **estación aeronáutica** (**aeronautical station**), identificada por el sufijo «Radio» en las llamadas.  
> `cap02:139`: * Entrada, vuelo o cruce en la zona de tránsito de aeródromo (CTR).

**Problema:**
1. En OACI/SERA, *estación aeronáutica* es el término genérico para toda estación terrestre del servicio móvil aeronáutico (SERA Art. 2 §15), pero las dependencias ATS se identifican por el sufijo del servicio prestado (`Torre`, `Aproximación`, `Control`, `Información`, `Rodadura`, `Autorizaciones`); el sufijo **`RADIO`** corresponde específicamente a estaciones aeronáuticas aire-tierra no ATS (`Anexo 10 Vol. II`, §5.2.1.7.1.1).
2. En `cap02:139`, llama «zona de tránsito de aeródromo (CTR)» a la **zona de control (CTR)**; «zona de tránsito de aeródromo» es la definición legal de **ATZ**, con la que el propio texto (`cap02:164`) advierte que no debe confundirse el CTR.

**Impacto:** Induce confusión en definiciones básicas y frecuentes de examen (CTR vs ATZ; sufijos de estaciones aeronáuticas).

**Evidencia:** Reglamento (UE) n.º 923/2012 (SERA), Art. 2 definiciones; OACI Anexo 10 Vol. II (`recursos/fuentes/oaci/oaci-anexo-10-vol2-7ed-2016.pdf`, 7.ª ed., §5.2.1.7.1.1, tabla de sufijos de estaciones aeronáuticas). Consultadas 2026-12-11.

**Propuesta:** En `cap01:13`, precisar que la estación en tierra adopta el sufijo de su servicio (`Torre`, `Información`, `Aproximación`, `Control`, o `Radio` cuando es estación aeronáutica aire-tierra no ATS). En `cap02:139`, cambiar «zona de tránsito de aeródromo (CTR)» por «zona de control (CTR)».

**Derivados afectados:** edición inglesa (`en/04-communications/cap01`, `cap02`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-04.md`.

---

#### [NOR-10] Atribución refutada de frecuencias de vuelo a vela a `AIP GEN 3.4`, omisión de excepción `AD 1.3-1` en `ENR 1.8` y plazo AFIL ausente en `cap02`

**Categoría:** normativa  
**Dimensiones afectadas:** normativa, coherencia  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `04-comunicaciones/cap02-comunicaciones-vfr.qmd:148-158,291`, `04-comunicaciones/cap07-principios-generales-de-propagacion-vhf-y-asignacion-de-frecuencias.qmd:28,63-73`

> `cap02:291`: * **Plan de Vuelo (FPL)**: Tu billete de entrada. Preséntalo con al menos 60 minutos de antelación; los plazos exactos, en el AIP-España ENR 1.10.  
> `cap07:28`: […] unas **sub-bandas nacionales en 25 kHz para comunicaciones aire-aire y aire-tierra hasta el 31-12-2028** —precisamente las de vuelo a vela que aparecen en la tabla de este capítulo (122,600; 123,375; 123,400; 123,450; 123,500)—.  
> `cap07:73`: La propia tabla de arriba procede del AIP-España (GEN 3.4 y ENR 1.8).

**Problema:** La verificación directa en los PDF oficiales de AIP España confirma tres inexactitudes concretas:
1. **`AIP España GEN 3.4` (`AMDT 03/26`, WEF `16-APR-26`) no contiene ninguna tabla de frecuencias de vuelo a vela** (`122,600`, `123,375`, `123,400`, `123,450`, `123,500` tienen cero ocurrencias en `GEN 3.4`). La atribución de `cap07:73` («La propia tabla de arriba procede del AIP-España (GEN 3.4 y ENR 1.8)») es falsa: en realidad esas cinco frecuencias caen dentro de las sub-bandas nacionales citadas en `ENR 1.8-2` (`122,000–123,050` y `123,150–123,675 MHz`), pero sus asignaciones concretas pertenecen a fichas locales de aeródromos y Guía VFR (p. ej., `122,600` Ocaña, `123,375` Lillo, `123,400` Fuentemilanos, `123,500` múltiples aeródromos restringidos/RMZ), y `123,45 MHz` solo aparece en `ENR 1.8-4` §5 como frecuencia aire-aire de **contingencia RVSM en la Región NAT** (no como frecuencia oficial de «charla» sobre tierra).
2. **`cap07:28` omite la exclusión expresa de `AIP España ENR 1.8-2`:** la exención en 25 kHz hasta el 31-12-2028 para las tres sub-bandas nacionales (`122,000–123,050`, `123,150–123,675` y `129,700–130,875 MHz`) aplica **«a excepción de aquellas utilizadas en los aeródromos y helipuertos de uso público listados en AD 1.3-1 de la AIP»**.
3. **Plazos FPL y AFIL en `cap02`:** `AIP España ENR 1.10` (`AMDT 11/26`, WEF `26-NOV-26`) confirma el mínimo de **60 minutos** antes de la salida para vuelos controlados/transfronterizos (dato que aparece en el post-it `:291` pero falta en el cuerpo `:148-158`) y exige **al menos 10 minutos antes** de entrar en área de control o cruzar aerovía para **AFIL** en vuelo (`SERA.4001(d)(4)` y `ENR 1.10`), plazo omitido en `cap02:153`. Además, `cap02:148` omite los supuestos de cruce de frontera y áreas designadas de `SERA.4001(b)` (que sí constan en `glosario.qmd:42`).

**Impacto:** Atribuye a `GEN 3.4` una tabla que no existe allí, puede llevar a usar `123,450` o frecuencias asignadas a aeródromos activos como si fueran canales libres de charla, y omite el plazo de 10 min del AFIL y la exclusión `AD 1.3-1`.

**Evidencia:**
- ENAIRE, *AIP España ENR 1.8-1, 1.8-2 y 1.8-4* (`recursos/fuentes/aip/aip-espana-ENR_1_8_en.pdf`, AIRAC AMDT 05/24, WEF 13-06-2024): texto literal de la exención hasta `31-12-2028` con excepción `AD 1.3-1` y uso de `123.45 MHz` en contingencia NAT RVSM.
- ENAIRE, *AIP España GEN 3.4* (`recursos/fuentes/aip/aip-espana-GEN_3_4_es.pdf`, AIRAC AMDT 03/26, WEF 16-04-2026): documento completo revisado (6 pp.), ausencia total de la tabla de frecuencias de vuelo a vela.
- ENAIRE, *AIP España ENR 1.10* (`recursos/fuentes/aip/aip-espana-ENR_1_10_es.pdf`, AIRAC AMDT 11/26, WEF 26-11-2026) y `SERA.4001(b),(d)` (`reg-923-2012-sera-consol-2025-05-01.pdf`, pp. 31–32). Consultadas 2026-12-11.

**Propuesta:** En `cap02:148-158`, trasladar al cuerpo el mínimo de 60 minutos de `ENR 1.10`, añadir los 10 minutos de antelación al recuadro de AFIL (`:153`) y alinear `:148` con `SERA.4001(b)`. En `cap07:28`, añadir la excepción de aeródromos de uso público (`AD 1.3-1`); en `cap07:63-73`, retirar la atribución a `GEN 3.4`, aclarar que esas frecuencias pertenecen a las sub-bandas nacionales (`ENR 1.8`) pero pueden estar asignadas a aeródromos locales (consultar siempre Guía VFR / VAC), y advertir que `123,450 MHz` es oficialmente frecuencia aire-aire en áreas oceánicas/remotas y no debe saturarse sobre zonas con tráfico local.

**Derivados afectados:** resumen (`cap07:102`), Anki (`cap07.yml:38-59`), edición inglesa (`en/04-communications/cap02`, `cap07`), banco de examen local (`examenes/lecciones/04-comunicaciones-leccion-02.md`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-04.md`.

---

#### [NOR-11] Omisión de cancelación de emergencia y fin de silencio radio (`SERA.14095(b)(5)`), orden invertido en `cap06` y pérdida de «personas a bordo» en derivados

**Categoría:** normativa  
**Dimensiones afectadas:** normativa, pedagogía, coherencia  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `04-comunicaciones/cap03-procedimientos-operativos-generales.qmd:118`, `04-comunicaciones/cap06-procedimientos-de-socorro-y-urgencia.qmd:39-44,124-126`

> `cap03:118`: La frase para imponer el silencio es: *«Cesen transmisiones, Mayday»* (*«Stop transmitting, Mayday»*).  
> `cap06:39-44`: 1. **A QUIÉN:** […] 2. **QUIÉN:** […] 3. **DÓNDE:** […] 4. **QUÉ PASA:** […] 5. **QUÉ SOLICITA:** […] 6. **PERSONAS:** Personas a bordo […]  
> `cap06:126`: * **Estructura del mensaje**: A QUIÉN (Estación) + QUIÉN (Indicativo) + DÓNDE (Posición) + QUÉ PASA (Problema) + QUÉ SOLICITA (Intenciones y asistencia).

**Problema:**
1. `cap06` no enseña cómo **cancelar** un MAYDAY o PAN PAN si cesa la situación de peligro (`SERA.14095(b)(5)(i)`) ni la frase obligatoria de levantamiento de silencio radio **`TRÁNSITO DE SOCORRO TERMINADO` / `DISTRESS TRAFFIC ENDED`** (`SERA.14095(b)(5)(iii)`), reservada a la dependencia ATS que controla el tránsito de socorro.
2. En `cap03:118`, el literal oficial en español de **`SERA.14095(b)(3)(i)`** es **`CESE DE TRANSMITIR — MAYDAY`** (no «Cesen transmisiones»).
3. El orden oficial preferente de **`SERA.14095(b)(1)(ii)`** y `(c)(1)(ii)` es: A) estación llamada, B) identificación, **C) naturaleza del peligro/urgencia, D) intención del piloto al mando, E) posición actual, nivel y rumbo** (el texto invierte posición antes que naturaleza e intención). Además, el 6.º elemento del cuerpo (`PERSONAS`) desaparece en el post-it (`cap06:126`), en la tarjeta Anki (`cap06.yml:43-44`) y en la figura `04-cap06-estructura-emergencia.jpg`.
4. En `cap06:124` y `cap06.yml:16` se restringe MAYDAY a peligro grave e inminente «con riesgo vital», cuando `SERA.14095(a)(1)(i)` lo define como «sentirse amenazado por un peligro grave y/o inminente y necesidad de ayuda inmediata».

**Impacto:** El piloto no aprende a anular una emergencia resuelta ni reconoce `DISTRESS TRAFFIC ENDED`, y puede fallar preguntas sobre el orden oficial SERA/OACI.

**Evidencia:** Reglamento de Ejecución (UE) n.º 923/2012 (SERA), consolidado a 2025-05-01 (`recursos/fuentes/ue/reg-923-2012-sera-consol-2025-05-01.pdf`, pp. 84–87), **`SERA.14095(a)(1)`, `(b)(1)(ii)`, `(b)(3)(i)`, `(b)(5)(i)–(iii)` y `(c)(1)(ii)`**. Consultada 2026-12-11.

**Propuesta:** Añadir un bloque breve en `cap06` sobre cancelación de emergencia y `TRÁNSITO DE SOCORRO TERMINADO` (`DISTRESS TRAFFIC ENDED`), alinear `:39-44` con el orden de `SERA.14095(b)(1)(ii)` (recuperando «personas a bordo» en post-it, Anki y figura), corregir `:118` de `cap03` a `CESE DE TRANSMITIR — MAYDAY` y ajustar `cap06:124`.

**Derivados afectados:** resumen (`cap06:124-126`), Anki (`cap06.yml:16,43-44`), figura `04-cap06-estructura-emergencia.jpg`, edición inglesa (`en/04-communications/cap03`, `cap06`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-04.md`.

---

#### [PED-01] Escasez de práctica guiada en capítulos procedimentales (`cap01`, `cap03`, `cap05`, `cap06`)

**Categoría:** pedagógica  
**Dimensiones afectadas:** pedagogía  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** no aplicable  
**Ubicación:** `04-comunicaciones/cap01`, `cap03`, `cap05`, `cap06` (en contraste con `04-comunicaciones/cap02-comunicaciones-vfr.qmd:192-218`)

> `cap02:194`: En comunicaciones, la teoría no basta: hay que practicar la voz.

**Problema:** El manual acierta al afirmar que en comunicaciones «la teoría no basta» e incluye tres bloques `::: {.ejercicio}` muy logrados en `cap02.2`. Sin embargo, carece de ejercicios en todos los demás capítulos procedimentales: no hay práctica de números y canales 8,33 kHz (`cap01`), reporte de posición y `CORRECCIÓN`/`REPITA` (`cap03`), decisión NORDO / pistola de luces / transmisión a ciegas (`cap05`), ni formulación y cancelación de MAYDAY/PAN PAN (`cap06`). `AMC1 SFCL.135(b)` contempla incluso prueba práctica en aula para esta asignatura.

**Impacto:** El alumno lee reglas de forma pasiva sin practicar la producción oral ni la toma de decisiones rápida en las situaciones de mayor carga de trabajo.

**Propuesta:** Añadir 2 ejercicios cortos `::: {.ejercicio}` con solución razonada en `cap01`, `cap03`, `cap05` y `cap06`.

**Derivados afectados:** ninguno.

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-04.md`.

---

#### [PED-02] Mezcla sin advertencia de metros y pies en llamadas ATC/FIS en España

**Categoría:** pedagógica  
**Dimensiones afectadas:** pedagogía, técnica  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** confirmado *(en la incoherencia interna y la tabla de unidades de `AIP España GEN 2.1-1`)*  
**Ubicación:** `04-comunicaciones/cap02-comunicaciones-vfr.qmd:18,170,209,236`, `04-comunicaciones/cap03-procedimientos-operativos-generales.qmd:74`, `04-comunicaciones/cap06-procedimientos-de-socorro-y-urgencia.qmd:47,50`

> `cap02:209`: *«Torre de [aeródromo], Eco Papa Eco, planeador, sobre November, 900 metros QNH, solicito entrada al CTR para tránsito hacia el sur.»*  
> `cap02:236`: *"Madrid Información, velero EC-DPE, sobre la sierra de Ayllón a 2000 metros, rumbo sur hacia Fuentemilanos, solicito información de tráfico."*

**Problema:** El manual alterna sin explicación entre **metros** (`cap02:18,209,236`, `cap06:47,50`) y **pies** (`cap02:170-171`, `cap03:74`, `cap05:65`), incluso en llamadas a una Torre controlada o a Madrid Información. Aunque `AIP España GEN 2.1-1` recoge «Metros y pies» para altitudes y alturas conforme al Anexo 5 de OACI, en la operación real las cartas VAC, los límites de espacio aéreo (CTR/TMA) y los servicios ATC/FIS en España trabajan sistemáticamente en **pies (ft)** y niveles de vuelo (FL), mientras muchos planeadores llevan altímetros en **metros**. El texto nunca advierte de esta convivencia ni enseña a convertir a pies al trabajar con ATC/FIS (o a anunciar inequívocamente la unidad).

**Impacto:** Un alumno acostumbrado a altímetro en metros que notifique «dos mil» sin unidad o sin convertir frente a límites en pies se expone a errores de separación vertical de factor `3,28`.

**Evidencia:** ENAIRE, *AIP España GEN 2.1-1* (`recursos/fuentes/aip/aip-espana-GEN_2_1_es.pdf`, AMDT 413/26, WEF 26-11-2026) y *AD 2-LESA VAC 1* (`ALT, ELEV & HGT: FT`). Consultadas 2026-12-11.

**Propuesta:** Añadir un recuadro `Airmanship` en `cap01` o `cap02` explicando la convivencia entre altímetros métricos de planeador y trabajo en pies de ATC/FIS/cartas en España, y unificar a **pies** los ejemplos con Torre controlada y FIS (manteniendo metros solo en campos locales con indicación explícita de unidad o mostrando la conversión).

**Derivados afectados:** edición inglesa (`en/04-communications/cap02`, `cap06`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-04.md`.

---

#### [PED-03] Fraseología estándar (`SERA.14045`/`14075`) reducida y falta de ejemplos de ATIS/AIREP e idioma de emisiones en `cap04`

**Categoría:** pedagógica  
**Dimensiones afectadas:** pedagogía, syllabus  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `04-comunicaciones/cap01-definiciones-y-tecnica-de-comunicacion.qmd:43-53`, `04-comunicaciones/cap04-terminos-de-informacion-meteorologica-relevantes-vfr.qmd:5-42,70-78`

> `cap01:47-53`: Los términos que tienes que conocer desde el primer día: […] **Afirma** […] **Negativo** […] **Wilco** […] **Solicito** […] **Recibido**

**Problema:**
1. En `cap01` faltan términos esenciales de `SERA.14045` Tabla S14-4 y `SERA.14075(c)`: **`IMPOSIBLE` (*Unable*)** (imprescindible en planeador sin motor ante una espera o altitud inalcanzable), **`ESPERE` (*Standby*, aclarando que no es aprobación ni denegación, `GM7 SERA.14045`)**, **`CORRECCIÓN` (*Correction*)**, **`REPITA` (*Say again*)**, **`CONFIRME` (*Confirm*)**, **`ANULE` (*Disregard*)**, **`HABLE MÁS LENTO` (*Speak slower*)** y **`SEPARACIÓN` (*Break*)**.
2. En `cap04` no hay **ningún ejemplo transcrito de un ATIS** ni un **ejemplo oral de AIREP especial** (`SERA.12005` / Apéndice 5), falta el vocabulario radiotelefónico básico de nubosidad (`FEW/SCT/BKN/OVC`, techo) y visibilidad en VFR, y se omite un dato práctico confirmado en **`AIP España GEN 3.4 §3.4`**: las radiodifusiones **ATIS y VOLMET en España se emiten en inglés**.

**Impacto:** El alumno carece de vocabulario clave para rechazar una instrucción imposible en planeador o gestionar malentendidos, y se sorprende al descubrir que el ATIS/VOLMET en España suena en inglés.

**Evidencia:** Reglamento (UE) n.º 923/2012 (SERA), `SERA.14045(b)` Tabla S14-4 (pp. 75–76), `GM7 SERA.14045`, `SERA.14075(c)` (p. 79), `SERA.12005(c)` (p. 68); ENAIRE *AIP España GEN 3.4-3* §3.4 (`recursos/fuentes/aip/aip-espana-GEN_3_4_es.pdf`, WEF 16-04-2026): *«Radiodifusión Meteorológica VOLMET. Radiodifusión de Área Terminal ATIS. Idioma usado: inglés.»* Consultadas 2026-12-11.

**Propuesta:** Ampliar la lista de `cap01:47-53` con esos 7–8 términos de `SERA.14045`/`14075(c)`, añadir en `cap04` un ejemplo breve de ATIS (indicando que en España se emite en inglés) y otro de AIREP especial oral, y repasar los términos básicos de nubes y visibilidad en radiotelefonía VFR.

**Derivados afectados:** edición inglesa (`en/04-communications/cap01`, `cap04`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-04.md`.

---

#### [TEC-05] Defectos técnicos y artefactos IA en otras seis figuras del libro

**Categoría:** técnica  
**Dimensiones afectadas:** técnica, pedagogía, editorial  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `04-comunicaciones/imagenes/04-cap04-qnh-qfe.png` (`cap04:50`), `04-cap04-atis-escucha.jpg` (`cap04:21`), `04-cap06-estructura-emergencia.jpg` (`cap06:52`), `04-cap03-luz-tx.jpg` (`cap03:112`), `04-cap01-disciplina-radio.jpg` (`cap01:59`), `04-cap02-cambio-frecuencia.jpg` (`cap02:251`)

**Problema:** Inspección visual directa de las figuras restantes identifica defectos de menor gravedad que `TEC-01`–`TEC-04`, pero que afectan a la precisión y coherencia:
1. `04-cap04-qnh-qfe.png`: el avión aparece **en vuelo sobre la pista** mientras el altímetro QFE rotula **`AGUJA APUNTANDO A CERO`** (solo marca cero en tierra; en vuelo sobre la pista marcaría altura > 0), la aguja corta del altímetro QFE apunta hacia el `6` (lectura incoherente), el mar y la pista están a la misma línea horizontal y falta la ventanilla Kollsman.
2. `04-cap04-atis-escucha.jpg`: dos radios duplicadas a `118.90 MHz` (2 decimales), panel inferior de avión multimotor con palancas de gases, texto «Cuatro Vientos Torre, velero EC-ABC, información BRAVO…» **duplicado** dos veces e indicativo `EC-ABC` ajeno al resto del libro.
3. `04-cap06-estructura-emergencia.jpg`: usa el anglicismo `e.g.` tres veces, inventa la palabra **`Llamativo`** en lugar de *Indicativo*, omite `Personas a bordo` y dibuja flechas de retorno sin sentido lógico.
4. `04-cap03-luz-tx.jpg`: diales corruptos en el anemómetro (`0, 50, 100, 150, 150, 250`) y altímetro (`2, 3, 4, 3, 3, 5`), y tratamiento de *usted* (`Suelte… verifique`).
5. `04-cap01-disciplina-radio.jpg`: rótulos IA corruptos en la radio (`OPR/IMP SOL`, `PUSH SOL`, `SOL` en lugar de `SQL`), y micrófono frontal frente a la posición lateral indicada en `cap03:134`.
6. `04-cap02-cambio-frecuencia.jpg`: corchetes literales de plantilla `[123.500 / la que corresponda en la zona]` en el bocadillo del controlador y guion impropio en `auto-información`.

**Impacto:** Degrada el acabado visual del manual y, en `qnh-qfe` y `estructura-emergencia`, contradice lo explicado en el cuerpo.

**Evidencia:** Inspección visual directa de los seis ficheros en `04-comunicaciones/imagenes/` (2026-12-11).

**Propuesta:** Priorizar la corrección de `04-cap04-qnh-qfe.png` (avión en tierra sobre pista elevada respecto al mar y ventanilla Kollsman), `04-cap06-estructura-emergencia.jpg` (orden `SERA.14095`, español limpio sin `e.g.` ni «Llamativo», con POB) y `04-cap04-atis-escucha.jpg`; después pulir las tres restantes.

**Derivados afectados:** las 6 figuras y sus copias en `en/04-communications/imagenes/`.

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-04.md`.

---

#### [COH-02] Desalineaciones entre cuerpo, post-it, Anki y glosario (`cap02`, `cap04`, `cap05`, `cap07`)

**Categoría:** coherencia  
**Dimensiones afectadas:** coherencia, pedagogía  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `04-comunicaciones/cap02-comunicaciones-vfr.qmd:71,88-92,166,194,282-292`, `04-comunicaciones/cap04-terminos-de-informacion-meteorologica-relevantes-vfr.qmd:40,86`, `04-comunicaciones/cap05-acciones-ante-fallo-de-comunicaciones.qmd:45-53,74`, `04-comunicaciones/cap07-principios-generales-de-propagacion-vhf-y-asignacion-de-frecuencias.qmd:15,98`

**Problema:** Seis desajustes concretos entre desarrollo, resúmenes y mazos Anki:
1. **Fórmula de alcance VHF sin unidades en resumen y Anki:** `cap07:15` da `Alcance Máximo [NM] = 1.23 × √H [pies]`, pero `cap07:98` y `cap07.yml:19` ponen solo `1,23 × √H` sin especificar ni `NM` ni `pies`.
2. **CAVOK recortado en post-it y Anki:** `cap04:86` y `cap04.yml:43` reducen la condición nubosa a «sin nubes bajas», borrando el umbral `5.000 ft / MSA más alta` y la exclusión de **CB y TCU a cualquier altura** (`cap04:40`, `glosario:27`).
3. **Señales luminosas incompletas en post-it y Anki:** `cap05:74` y `cap05.yml:32-46` omiten la **luz pirotécnica roja** en vuelo y 3 de las 5 señales en tierra (roja fija = Alto, destellos rojos = Apártese del área de aterrizaje, destellos blancos = Regrese al punto de partida).
4. **Puntos de notificación e indicativos incoherentes:** `cap02:166` dice «Noviembre para el norte» y `cap02:292` / `cap02.yml:135` dicen «Norte» en vez de **`November`**; la matrícula del velero cambia sin motivo entre `EC-DPE`, `EC-EPE`, `EC-BRT` (`cap02:282`, `cap02.yml:19`) y `EC-ABC`, pese a que `CHANGELOG-04.md:158` señala `EC-DPE` como indicativo unificado del libro.
5. **Fraseología de torno divergente:** `cap02:88,92` usa «listo para tensar» y «Velero libre», mientras el post-it `cap02:286` y `cap02.yml:89` usan «Listo tensando» y «Cable libre».
6. **Prioridad de paso sin el caso de remolque:** `cap02:71` y `cap02.yml:64-73` citan `SERA.3210` (`globos > planeadores > dirigibles > motor`) omitiendo `SERA.3210(c)(2)(iv)`: las aeronaves con motor ceden el paso a las que **remolquen** otras aeronaves (muy pertinente en el mismo capítulo que explica el remolque aéreo).

**Impacto:** Los resúmenes y tarjetas Anki pierden condiciones críticas (unidades de `√H`, CB/TCU en CAVOK, señales en tierra) justo en el material de repaso rápido previo al examen.

**Propuesta:** Restaurar `[NM]` y `[pies]` en `cap07:98` y `cap07.yml:19`, precisar «sin nubes < 5.000 ft/MSA ni CB/TCU» en `cap04:86` y `cap04.yml:43`, completar señales en `cap05:74`/`cap05.yml`, cambiar `Noviembre`/`Norte` → `November`, unificar la matrícula a `EC-DPE`, armonizar torno y añadir `SERA.3210(c)(2)(iv)`.

**Derivados afectados:** resúmenes, Anki (`cap02.yml`, `cap04.yml`, `cap05.yml`, `cap07.yml`), edición inglesa (`en/04-communications/`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-04.md`.

---

#### [COH-03] Saltos frecuentes al tratamiento de *usted*, una figura y una tabla sin citar, y lista de interceptación fragmentada en Typst

**Categoría:** coherencia  
**Dimensiones afectadas:** editorial, coherencia  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `04-comunicaciones/cap01-definiciones-y-tecnica-de-comunicacion.qmd:40,56,109,137,148`, `04-comunicaciones/cap02-comunicaciones-vfr.qmd:258`, `04-comunicaciones/cap03-procedimientos-operativos-generales.qmd:126,153`, `04-comunicaciones/cap05-acciones-ante-fallo-de-comunicaciones.qmd:72-75`, `04-comunicaciones/cap06-procedimientos-de-socorro-y-urgencia.qmd:74-94`

**Problema:**
1. **Saltos al tratamiento de *usted*:** el libro tutea al lector, pero salta a *usted* en 8 pasajes —entre ellos **todo el post-it de `cap05:72-75`** (*seleccione, Mantenga, Aterrice, sobrevuele, efectúe, observe, Notifique, transmita, Repítalo*), los recuadros `cap01:40,56,109,148`, `cap02:258`, `cap03:126` y el párrafo `cap03:153` (*compruebe que su equipo*). (En `cap05:40-53` el *usted* es legítimo porque cita la tabla oficial de SERA).
2. **Referencias cruzadas omitidas:** `@fig-04-cap06-interceptacion-serie1` (`cap06:94`) es la única de las 12 figuras del libro que nunca se cita en el texto; `#tbl-tabla-alfabeto-fonetico` (`cap01:137`) tiene ID pero no se cita con `@tbl-` (las otras 4 tablas carecen de ID).
3. **Lista numerada fragmentada en `cap06:74-90`:** los párrafos de significado y respuesta entre `1.`, `2.` y `3.` no llevan sangría, rompiendo el bloque en tres `#enum` separados en `04-comunicaciones/index.typ:2960-2986` y dificultando distinguir visualmente señal, significado y respuesta.

**Impacto:** Inconsistencia de voz editorial entre cuerpo y recuadros/resúmenes, y peor legibilidad visual de las tres series de interceptación en PDF y EPUB.

**Propuesta:** Unificar al tuteo en los 8 pasajes, citar `@fig-04-cap06-interceptacion-serie1` en `cap06:74` y `@tbl-tabla-alfabeto-fonetico` en `cap01:120`, y sangrar/etiquetar (**Significado:** / **Tu respuesta:**) los tres elementos de `cap06:74-90` (o presentarlos en tabla).

**Derivados afectados:** `04-comunicaciones/index.typ` al recompilar.

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-04.md`.

---

#### [ED-01] Omisión del Anexo 10 OACI y de las fuentes clave de Comunicaciones en `bibliografia.qmd` común

**Categoría:** coherencia  
**Dimensiones afectadas:** editorial, normativa, coherencia  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `04-comunicaciones/bibliografia.qmd:20-41` *(fichero común a los 9 libros)*

> `bibliografia.qmd:41`: Los más relevantes para el piloto de planeador son los anexos 1, 2, 3, 7, 8, 11, 12, 13, 14 y 15, y los anexos 17 (seguridad frente a actos ilícitos) y 18 (mercancías peligrosas).

**Problema:** En la relación de anexos OACI más relevantes se omite el **Anexo 10 (Telecomunicaciones aeronáuticas)**, pese a ser el documento central del Libro 04. Asimismo, faltan en el listado de normas y referencias el **Reglamento de Ejecución (UE) 2023/1770** (y 2023/1771), el **AIP España (ENAIRE)**, la **Guía de Buenas Prácticas en Fraseología y Comunicaciones de AESA (`A-ASA-FRAS-01`)** citada en `cap01:49`, y el **OACI Doc 9432** (*Manual de radiotelefonía*).

**Impacto:** Deja sin respaldo bibliográfico específico en el apéndice de fuentes las normas centrales del libro 04.

**Propuesta:** Incorporar el **Anexo 10** en `01-derecho-aereo-atc/bibliografia.qmd:41`, añadir el Reglamento de Ejecución (UE) 2023/1770 (`CELEX:32023R1770`), el AIP España, la guía `A-ASA-FRAS-01` de AESA y el Doc 9432 OACI, y propagar `bibliografia.qmd` a los 9 libros.

**Derivados afectados:** `bibliografia.qmd` de los 9 libros y `en/*/bibliography.qmd`.

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-04.md` (y en los demás libros al propagar).

---

#### [SYL-01] Cobertura parcial en propagación VHF (`4.7`) y procedimientos/términos (`4.3`, `4.4`)

**Categoría:** syllabus  
**Dimensiones afectadas:** syllabus, pedagogía  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `04-comunicaciones/cap03`, `cap04`, `04-comunicaciones/cap07-principios-generales-de-propagacion-vhf-y-asignacion-de-frecuencias.qmd:13-17`

**Problema:** Aunque los 7 epígrafes y 3 subepígrafes de `AMC1 SFCL.130` tienen sección dedicada, quedan tres huecos propios del nivel SPL:
- **4.7 (`cap07`):** la fórmula de alcance VHF $1{,}23\sqrt{H}$ solo se muestra para estación en el suelo; falta la fórmula para **dos estaciones elevadas** $d\,[\text{NM}] = 1{,}23(\sqrt{H_1} + \sqrt{H_2})$ (esencial en vuelo a vela para enlace planeador–planeador o hacia un repetidor FIS en sierra) y una mención breve a la atenuación de antenas en fuselajes de **fibra de carbono** y propagación anómala.
- **4.3 (`cap03`):** faltan procedimientos de terminación de comunicación (`SERA.14075(b)`), corrección (`CORRECCIÓN` / `CORRECCIÓN, REPITO`) y petición parcial de repetición (`REPITA TODO LO ANTERIOR A…`, `SERA.14075(c)`).
- **4.4 (`cap04`):** falta el vocabulario radiotelefónico básico de capas de nubes (`FEW/SCT/BKN/OVC`, techo) y visibilidad en comunicaciones VFR.

**Impacto:** El alumno puede enfrentarse a preguntas de examen sobre alcance entre dos aeronaves elevadas o sobre fraseología de corrección/repetición sin haberlas estudiado en el manual.

**Propuesta:** Añadir $1{,}23(\sqrt{H_1}+\sqrt{H_2})$ con un ejemplo aire-aire y una nota sobre fuselajes de carbono en `cap07:17`, y completar `cap03` y `cap04` con los elementos indicados.

**Derivados afectados:** opcionalmente 1–2 tarjetas nuevas en `cap03.yml` y `cap07.yml`.

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-04.md`.

---

### Baja

#### [ED-02] Defectos menores de ortotipografía, grafía oficial, formato y uniformidad editorial

**Categoría:** coherencia  
**Dimensiones afectadas:** editorial, coherencia  
**Severidad:** baja  
**Confianza:** alta  
**Verificación:** confirmado

| Ubicación | Texto actual | Defecto y propuesta mínima |
| --- | --- | --- |
| `cap01:132` | `E \| Eco` | En la tabla oficial `SERA.14020` (Tabla S14-2) la palabra es **`Echo`** (pronunciación `E CO`); mantener grafía oficial como en `Charlie`, `Whiskey`, `Juliett`. |
| `cap01:49` | «**Afirma**… Es la palabra normalizada en español…» | Precisar que la tabla en español de SERA (`SERA.14045(b)`, Tabla S14-4) recoge **`AFIRMO-AFFIRM`**, mientras el **RD 1180/2018** y la Guía `A-ASA-FRAS-01` de AESA usan **`AFIRMA`**. |
| `cap01:69,70,74-77,83,84,90,91` | `«34»  «*tres cuatro*»`, `09:20  «*dos cero*»` | Flechas `→` perdidas en la migración AsciiDoc (quedan dobles espacios). Restaurar `→`. |
| `cap01:90,91`; `cap02:248,249,298`; `cap03:52`; `cap06:56,62,64,127`; `cap07:7,15,98,99` | `123.500`, `121.500`, `1.23`, `8.33` frente a `121,500`, `1,23`, `8,33` | Unificar separador decimal en texto español a **coma decimal** (`121,500`, `1,23`, `8,33`), como ya usan `cap06:102` y `cap07:65`. |
| `cap01:103`; `cap02:17,18,292,297`; `cap04:18`; `cap06:15` | `…​` (con carácter `U+200B`) | Retirar el carácter invisible `U+200B` pegado tras los puntos suspensivos. |
| `cap02:26` | «nunca la delega en la radio» | Error de concordancia de persona: cambiar a «nunca la **delegues** en la radio» (o «nunca **se** delega en la radio»). |
| `cap02:35,60-64,170-171,182,185,189,234,236,248-249,297-298`; `cap03:52-54,134`; `cap07:99-100` | `"..."` mezclado con `«...»` | Unificar comillas tipográficas a comillas latinas `«…»` en diálogos de radio y citas. |
| `cap06:22` | «estaciones **áreas** y terrestres» | Errata: «estaciones **aéreas** y terrestres». |
| `cap07:50` | «valles **del Gredos**» | Topónimo: «valles **de Gredos**» (o «de la sierra de Gredos»). |
| `apendice-codigos-q:23` | «Es el número de pista multiplicado por diez (pista 23 → QFU 230°)» | Precisar que el QFU es la dirección magnética real de la pista en grados (p. ej. `234°`) y el número de pista (`23`) es su redondeo a la decena más próxima dividido entre diez. |
| `apendice-syllabus-oficial-easa---comunicaciones.qmd:1,14` | `EASA - comunicaciones`, `(Distress)` y `(Urgency)` | Alinear mayúsculas y cursivas con `cap06` (`EASA — Comunicaciones`, `(*distress*)`, `(*urgency*)`) e incorporar el formato oficial de examen de **`AMC1 SFCL.135(b)–(c)`** (**10 preguntas tipo test, 20 minutos**, con posibilidad de prueba práctica en aula). |

---

## Comprobaciones cuantitativas

| Ubicación | Datos y fórmula | Resultado recalculado | Valor publicado | Estado |
| --- | --- | --- | --- | --- |
| `cap07:15-17` | Horizonte radioeléctrico VHF con refracción troposférica estándar $k = 4/3$, $R_E = 3.440{,}065\text{ NM}$, $1\text{ NM} = 6.076{,}115\text{ ft}$: $d\,[\text{NM}] = \sqrt{\frac{2kR_E}{6076{,}115}}\sqrt{H\,[\text{ft}]} = 1{,}22872\sqrt{H}$. Para $H = 10.000\text{ ft}$ ($\sqrt{H}=100$). | Coeficiente exacto: $1{,}22872 \approx 1{,}23$. Con $1{,}23$: $123{,}00\text{ NM} = 227{,}80\text{ km} \approx 228\text{ km}$. Exacto: $122{,}87\text{ NM} = 227{,}56\text{ km} \approx 228\text{ km}$. *(El horizonte puramente geométrico $k=1$ sería $1{,}064\sqrt{H}$).* | `123 millas náuticas, unos 228 km` | **correcto** *(falta indicar `[NM]` y `[pies]` en `cap07:98` y `cap07.yml:19`)* |
| `cap07:23` | Factor de multiplicación al reducir separación de `25 kHz` a `8,33 kHz`: $25 / 8{,}33\overline{3} = 3$. | Exactamente `3` veces el número de canales vocales (salvo canales no convertibles como `121,500 MHz`). | «se triplicó» | **correcto** |
| `apendice-codigos-q:23` | `pista 23 → QFU 230°` | Aproximación a la decena: $23 \times 10 = 230°$ (el QFU exacto está entre `225°` y `234°`). | `230°` | **parcial** *(matizar en `ED-02`)* |

---

## Rastreo de derivados

| Ruta | Proposición y ámbito | Origen canónico | Estado | Motivo |
| --- | --- | --- | --- | --- |
| `tools/anki/mazos/04-comunicaciones/cap01.yml:16-17,88` | Banda `118–136,975 MHz`, Reg. `1079/2012`, frecuencia 5 dígitos «cuatro cero» | `cap01` | **afectado** | Arrastra `NOR-01`, `NOR-02`, `NOR-07`. |
| `tools/anki/mazos/04-comunicaciones/cap02.yml:19,67-68,89,135` | `EC-BRT`, prioridad sin remolque, fraseología torno, «Norte» por «November» | `cap02` | **afectado** | Arrastra `COH-02`. |
| `tools/anki/mazos/04-comunicaciones/cap03.yml:100-102` | `ETSO-C169a` y Reg. `1079/2012` | `cap03` | **afectado** | Arrastra `NOR-01`. |
| `tools/anki/mazos/04-comunicaciones/cap04.yml:43` | CAVOK simplificado a «sin nubes bajas» | `cap04` | **afectado** | Arrastra `COH-02`. |
| `tools/anki/mazos/04-comunicaciones/cap05.yml:34-46,52,57-64` | Luces incompletas, «guiñadas con el timón» sin exclusión base/final, transmisión a ciegas sin hora siguiente | `cap05` | **afectado** | Arrastra `NOR-04`, `NOR-05`, `COH-02`. |
| `tools/anki/mazos/04-comunicaciones/cap06.yml:16,43-44` | «riesgo vital» en MAYDAY y falta «personas a bordo» | `cap06` | **afectado** | Arrastra `NOR-11`. |
| `tools/anki/mazos/04-comunicaciones/cap07.yml:19,40-59,80` | `1,23 × √H` sin unidades, frecuencias/exención 25 kHz sin excepción `AD 1.3-1`, «carta ENR 6» por `ENR 6.11` | `cap07` | **afectado** | Arrastra `NOR-06`, `NOR-10`, `COH-02`. |
| `en/04-communications/cap01…cap07, glossary` y `tools/anki/mazos/en/04-communications/` | Reg. `1079/2012`, `ETSO-C169a`, `136.975 MHz`, «last three letters» (`cap03:24`), `see chapter 7` (`cap02:304`), luces/blind transmission | `04-comunicaciones/` | **afectado** | Replica `NOR-01`–`NOR-07`, `COH-01`, `COH-02` y las 10 figuras con defectos. |
| `examenes/lecciones/04-comunicaciones-leccion-01,02,03,07.md` y `examenes/oficial/04-comunicaciones-examen-50.md`/`.xml` | Preguntas/feedback con `118–136,975 MHz`, Reg. `1079/2012`, `ETSO-C169a`, y feedback XML de `VOLMET` (`examen-50.xml:868` aún dice «METAR, TAF y SIGMET») | post-it de `04-comunicaciones/` | **afectado** *(local, no va a remoto)* | Revisar tras aplicar cambios en post-it (`make web-json` / `make lecciones-check`). |
| `01-derecho-aereo-atc/cap06:92`, `cap07:67`, `cap08:68`, `cap10:33` y `06-procedimientos-operativos/cap01:31` | Remisiones al Libro 4 (caps. 2, 5 y 6) | `01`, `06` | **comprobado sin cambio** | Todas las remisiones vivas en otros libros apuntan ya a la numeración vigente de 7 capítulos. |
| `tools/anki/mazos/01-derecho-aereo-atc/cap07.yml:104` | Comentario `# (SERA.11015) se estudian en el Libro 4, capítulo 8` | comentario de origen | **no canónico** | Comentario de material de origen, no tarjeta viva. |
| `01`–`09/bibliografia.qmd` | Lista de anexos OACI sin Anexo 10 y falta Reg. 2023/1770 | `01-derecho-aereo-atc/bibliografia.qmd` | **afectado** | Común a los 9 libros (`ED-01`). |

---

## Cobertura del syllabus (`AMC1 SFCL.130`, ED Decision 2020/004/R)

| Epígrafe oficial | Estado | Evidencia en el libro | Observación |
| --- | --- | --- | --- |
| **4.1.** Definitions | **parcial** | `cap01:1-160`, `glosario.qmd` | Cubre estación aeronáutica/de aeronave, colación, fraseología, alfabeto, números, horas, frecuencias e indicativos; corregir `SERA.14035(a)(1),(6)` (`NOR-02`), sufijo «Radio» (`NOR-09`), `Echo` y ampliar fraseología `SERA.14045`/`14075` (`PED-03`). |
| **4.2.1.** VFR communication at uncontrolled airfields | **cubierto** | `cap02:5-125` | Muy bien adaptado a planeadores (autoinformación, AFIS, ver y evitar, circuito, torno y remolque). Corregir figura `04-cap02-frecuencia-correcta.jpg` (`TEC-03`) y añadir `SERA.3210(c)(2)(iv)`. |
| **4.2.2.** VFR communication at controlled airfields | **cubierto** | `cap02:127-218` | Buena cobertura de autorizaciones, FPL/AFIL, puntos de notificación, colación y 3 ejercicios. Corregir figura VAC (`TEC-01`), `ATZ/CTR` (`NOR-09`), plazo AFIL 10 min (`NOR-10`) y metros/pies (`PED-02`). |
| **4.2.3.** VFR communication with ATC (en-route) | **cubierto** | `cap02:220-275` | Cubre FIS, cambio/abandono de frecuencia, transpondedor y RMZ (`ENR 6.12`). Corregir remisiones rotas (`COH-01`) y metros/pies (`PED-02`). |
| **4.3.** General operating procedures | **parcial** | `cap03:1-166` | Cubre esquema de llamada, prueba de radio, reportes de posición, bloqueo mutuo, PTT atascado, prioridad de mensajes, micrófono y radios. Corregir abreviación/colación (`NOR-03`), `2023/1770` y `ETSO-2C169a`/`b` (`NOR-01`), y añadir `CORRECCIÓN`/`REPITA`/terminación (`SERA.14075(b)–(c)`). |
| **4.4.** Relevant weather information terms (VFR) | **parcial** | `cap04:1-90` | Cubre ATIS, VOLMET, CAVOK, QNH/QFE, viento magnético vs verdadero, SIGMET/AIRMET y AIREP. Corregir figuras (`TEC-02`, `TEC-05`), indicar el idioma inglés de ATIS/VOLMET en España (`GEN 3.4 §3.4`) y añadir ejemplos de ATIS/AIREP y términos de nubes/visibilidad (`PED-03`). |
| **4.5.** Action required to be taken in case of communication failure | **parcial** | `cap05:1-76` | Cubre 7600, procedimiento VFR, pistola de luces y transmisión a ciegas. Corregir acuse de recibo (`NOR-04`), añadir hora de siguiente transmisión (`SERA.14085(b)(2)`) y actualizar a `SERA.14083` (`NOR-05`). |
| **4.6.** Distress and urgency procedures | **parcial** | `cap06:1-129` | Excelente distinción MAYDAY/PAN PAN, frecuencia de emergencia e interceptación (`SERA.11015`). Añadir cancelación de emergencia y `TRÁNSITO DE SOCORRO TERMINADO` (`NOR-11`) y alinear orden `SERA.14095(b)(1)` y POB en derivados. |
| **4.7.** General principles of VHF propagation and allocation of frequencies | **parcial** | `cap07:1-104` | Cubre línea de mira, fórmula $1{,}23\sqrt{H}$, 8,33 kHz, *squelch*, bloqueo orográfico/relé, frecuencias y transpondedor. Corregir `2023/1770` (`NOR-01`), `SERA.13001(a),(c)` (`NOR-06`), figura de montaña (`TEC-04`), atribución `GEN 3.4` y excepción `AD 1.3-1` (`NOR-10`), y añadir $1{,}23(\sqrt{H_1}+\sqrt{H_2})$ (`SYL-01`). |

---

## Lo que funciona

- **Estructura espejo del syllabus:** la reorganización a 7 capítulos (`1.0-rc.5`) sigue punto por punto `AMC1 SFCL.130` (4.1–4.7).
- **Voz genuinamente orientada al vuelo a vela:** la integración de torno, remolque aéreo, autoinformación, FIS en travesía, bloqueo orográfico y relé aéreo convierte un temario tradicionalmente de aviación de motor en un manual propio de planeadores.
- **Bloques de seguridad bien enfocados:** los avisos de `cap02:143` («entrar y alinear ≠ despegar» y uso exclusivo de «despegar» conforme a `SERA.14045(c)`), `cap02:35` (no fiarse del silencio de radio en el viraje base-final), `cap03:101-110` (PTT atascado en la palanca), `cap06:58` («la mejor frecuencia es en la que ya estás») y `cap06:110` (prevalencia del interceptor en `SERA.11015(c)–(d)`) transmiten criterio operativo real.
- **Ejercicios de `cap02:192-218` e ilustración `04-cap06-interceptacion-serie1.png`:** constituyen el estándar didáctico y gráfico al que elevar el resto del volumen.
- **Correcciones recientes en `[En curso]` y `1.0-rc.16`:** VOLMET español (`AIP GEN 3.5`), validez del SIGMET (`MET.OR.250`), aclaración de CAVOK como retroacrónimo no oficial, art. 561 del Código Penal en falsas emergencias y atribución correcta del epígrafe a William H. Whyte (1950) están bien resueltos.
- **Preliminares comunes y apéndice de códigos Q:** los preliminares comunes son idénticos byte a byte a los del libro 01 y el apéndice de códigos Q acota con acierto los cinco de uso efectivo en vuelo a vela.

---

## Prioridades

1. **Prioridad 1 — Correcciones obligatorias antes de cerrar `1.0` (11 hallazgos altos):**
   - Normativa y seguridad procedimental: `NOR-04` (acuse de recibo luces sin alabeo en base/final), `NOR-05` (`SERA.14083` y hora siguiente en `SERA.14085`), `NOR-02` (`SERA.14035` números y canales 4 vs 6 dígitos), `NOR-03` (abreviación `SERA.14050` y ejemplo `cap03`), `NOR-06` (`SERA.13001(a),(c)` transpondedor y exención eléctrica de planeadores) y `NOR-01` (Reg. `2023/1770` y `ETSO-2C169a`/`b`).
   - Coherencia estructural: `COH-01` (4 remisiones rotas a capítulos 9 y 7).
   - Figuras graves: `TEC-01` (sustituir carta VAC IA por recorte oficial `AD 2-LESA VAC 1` o esquema limpio), `TEC-02` (rehacer rosa de viento), `TEC-03` (rehacer `123.45` y tráfico pista 27) y `TEC-04` (rehacer propagación VHF rectilínea en montaña).
2. **Prioridad 2 — Mejoras medias de mayor retorno pedagógico y editorial (13 hallazgos medios):**
   - `NOR-10` (retirar atribución a `GEN 3.4`, añadir excepción `AD 1.3-1` en `ENR 1.8` y plazo AFIL de 10 min en `cap02`), `NOR-11` (cancelación MAYDAY / `TRÁNSITO DE SOCORRO TERMINADO` / POB), `PED-01` (ejercicios en `cap01`, `cap03`, `cap05`, `cap06`), `PED-02` (metros vs pies ante ATC/FIS en España), `PED-03` (fraseología `SERA.14045`/`14075`, inglés en ATIS/VOLMET y ejemplos), `COH-02` (sincronización post-it/Anki, especialmente unidades de `1,23 × √H` y CAVOK), `NOR-07`–`NOR-09`, `TEC-05` (resto de figuras), `COH-03` (tuteo, `@fig-`/`@tbl-`, lista `cap06`), `ED-01` (Anexo 10 y `2023/1770` en `bibliografia.qmd`) y `SYL-01`.
3. **Prioridad 3 — Ajustes menores (`ED-02`):** grafía `Echo`, matiz `AFIRMO`/`AFIRMA`, flechas `→` en `cap01`, unificación de coma decimal y comillas latinas, erratas puntuales y formato del examen (`10 preguntas, 20 minutos`) en el apéndice de syllabus.

---

## Pendiente de verificar (criterio de experto `FI(S)` / `FE(S)`)

- **Llegada NORDO a aeródromo controlado (`cap05:25`) y señal de fallo de suelta en remolque aéreo (`cap02:121`):** confirmar con un **`FI(S)` / `FE(S)`** español que (a) la maniobra descrita en `cap05:25` («colócate paralelo a la pista, por delante de la torre») concuerda con la práctica enseñada en las DTO españolas sin entrar en conflicto con procedimientos locales de circuitos controlados, y (b) que la señal de cable atascado en `cap02:121` («bajo y a la izquierda del remolcador», coherente con `06-procedimientos-operativos/glosario.qmd`) se remite explícitamente al Libro 6 (`cap07`) y refleja la convención aplicada en los clubes españoles.
- **Criterio pedagógico de unidades en autoinformación local (`cap02:18`, `PED-02`):** validar con un **`FI(S)`** si conviene mantener los metros en ejemplos de autoinformación de campos de vuelo a vela (siempre con la unidad enunciada explícitamente) reservando los pies para todas las comunicaciones con Torre controlada y FIS.

---

## Fuentes consultadas

| Fuente | Edición o vigencia | Apartados usados | Naturaleza | Fuerza | Consulta |
| --- | --- | --- | --- | --- | --- |
| Reglamento de Ejecución (UE) n.º 923/2012 (SERA) (`recursos/fuentes/ue/reg-923-2012-sera-consol-2025-05-01.pdf`) | Consolidado 2025-05-01 (confirmada última en Cellar; incl. Reg. 2024/404) | `SERA.3210`, `4001`, `6005`, `8015(e)`, `9001–9005`, `11015`, `12005`, `13001–13005`, `14001–14095`, Apéndice 1 §3.1, Tablas S11-1/2/3 | primaria | vinculante | 2026-12-11 |
| Reglamento de Ejecución (UE) 2023/1770 (`recursos/fuentes/ue/reg-2023-1770-equipos-espacio-aereo-833khz.pdf`) | DOUE L 228 de 15-09-2023 (en vigor 05-10-2023) | Derogación del Reg. 1079/2012; Anexo I Título 2 (`AUR.COM.3001`, `3005`, banda `117,975–137 MHz`) | primaria | vinculante | 2026-12-11 |
| Reglamento de Ejecución (UE) 2023/1771 (`recursos/fuentes/ue/reg-2023-1771-proveedores-ats-833khz.pdf`) | DOUE L 228 de 15-09-2023 | Modificación del 2017/373; vigencia de exenciones 8,33 kHz notificadas | primaria | vinculante | 2026-12-11 |
| Reglamento de Ejecución (UE) n.º 1079/2012 (`recursos/fuentes/ue/reg-1079-2012-espaciado-833khz-DEROGADO-consol-2023-10-05.pdf`) | Consolidado a derogación (05-10-2023) | Constatación de derogación; arts. 4.5, 5.4, 6.10, 14.2 | primaria | derogada | 2026-12-11 |
| Reglamento de Ejecución (UE) 2017/373 (`recursos/fuentes/ue/reg-2017-373-ats-ais-met-consol-2026-10-04.pdf`) | Consolidado 2026-10-04 | `ATS.OR.455` (30 días), `ATS.TR.305`, `MET.TR.205` (CAVOK y viento), def. ATIS/VOLMET | primaria | vinculante | 2026-12-11 |
| Reglamento de Ejecución (UE) 2018/1976 (`recursos/fuentes/ue/reg-2018-1976-part-sao-sfcl-consol-2021-11-15.pdf`) | Consolidado 2021-11-15 | `SAO.GEN.155(a)(5)`, comprobación de ausencia de AIREP en Part-SAO | primaria | vinculante | 2026-12-11 |
| EASA *Easy Access Rules for Sailplanes* (`recursos/fuentes/easa/easa-easy-access-rules-sailplanes-2022-11.pdf`) | Rev. sept. 2020 (PDF nov. 2022; vigente a 2026) | `AMC1 SFCL.130` (4.1–4.7), `AMC1 SFCL.135` (10 preguntas, 20 min) | primaria (compilación oficial) | no vinculante (AMC) | 2026-12-11 |
| EASA *Easy Access Rules for SERA* (`recursos/fuentes/easa/easa-easy-access-rules-sera-2025-08.pdf`) | Agosto 2025 | `GM1 SERA.14035(a)(6)`, `GM1–GM8 SERA.14045`, `AMC1/GM1–GM2 SERA.14050`, `GM1–GM2 SERA.14083` | primaria (compilación oficial) | no vinculante (AMC/GM) | 2026-12-11 |
| EASA *CS-ETSO Amendment 18* (`recursos/fuentes/easa/easa-cs-etso-amdt18-2025.pdf`) | 08-09-2025 (`ED Decision 2025/017/R`) | Subpart B, `ETSO-2C169b` (pp. 100–104; banda `117.975–137.000 MHz`, 25 y 8,33 kHz) | primaria | vinculante (certificación) | 2026-12-11 |
| Real Decreto 1180/2018 (`recursos/fuentes/espana/rd-1180-2018-reglamento-del-aire.pdf`) | BOE 10-11-2018 (consolidado) | Fraseología española 8,33 kHz (`AFIRMA`), `7600` | primaria | vinculante | 2026-12-11 |
| Ley Orgánica 10/1995, del Código Penal (`recursos/fuentes/espana/lo-10-1995-codigo-penal.pdf`) | BOE consolidado | Art. 561 (simulación de peligro / falsa alarma) | primaria | vinculante | 2026-12-11 |
| AESA *Guía de Buenas Prácticas en Fraseología y Comunicaciones* (`recursos/fuentes/espana/aesa-guia-fraseologia-a-asa-fras-01.pdf`) | `A-ASA-FRAS-01` (ago. 2019) | Disciplina de radio y fraseología española (`AFIRMA`) | primaria (guía autoridad) | no vinculante | 2026-12-11 |
| ENAIRE *AIP España* (`GEN 2.1` AMDT 413/26, `GEN 3.3`, `GEN 3.4` AMDT 03/26, `GEN 3.5` AMDT 10/26, `ENR 1.2`, `ENR 1.6`, `ENR 1.8` AMDT 05/24, `ENR 1.10` AMDT 11/26, `AD 2-LESA VAC 1`) | Descarga 2026-12-11 (y previas) | Unidades y viento (`GEN 2.1`), idiomas ATIS/VOLMET y ausencia de tabla (`GEN 3.4`), exención 8,33 kHz hasta 2028 (`ENR 1.8`), plazos FPL/AFIL (`ENR 1.10`), transpondedor (`ENR 1.6`), VAC Salamanca (`AD 2-LESA`), `ENR 6.11`/`6.12` | primaria | vinculante (publicación oficial) | 2026-12-11 |
| OACI Anexo 10, Volumen II (`recursos/fuentes/oaci/oaci-anexo-10-vol2-7ed-2016.pdf`, copia oficial BAZL/FOCA) | 7.ª ed. julio 2016 (incl. Enm. 91) | §5.1.3 (prueba ≤ 10 s), §5.2.1.4.1.8 (horas), §5.2.1.5.3 b (≤ 100 ppm), §5.2.1.7.1.1 (sufijos) | primaria (copia oficial estatal) | estándar OACI (aplicado vía SERA en la UE) | 2026-12-11 |
| OACI Doc 9432, *Manual of Radiotelephony* (`recursos/fuentes/oaci/oaci-doc-9432-radiotelefonia-3ed-2006.pdf`) | 3.ª ed., 2006 (copia alternativa; 4.ª ed. de pago) | Consulta orientativa de fraseología radiotelefónica | secundaria (edición anterior) | no vinculante | 2026-12-11 |

---

## Alcance y límites

- **Cobertura documental:** todas las normas europeas, españolas y secciones del AIP España necesarias para validar las afirmaciones del Libro 04 se han verificado en copia local íntegra (`recursos/fuentes/`). Únicamente el **OACI Doc 9432** se dispone en copia de 3.ª edición (2006) por ser la 4.ª edición de pago, y el **Anexo 10 Vol. V** no está descargado localmente, supliéndose íntegramente sus disposiciones aplicables en España mediante `Reglamento (UE) 2023/1770`, `SERA` y `AIP España`.
- **Alcance excluido:** no se ha auditado la calidad de traducción de `en/04-communications/` (solo se ha rastreado como derivado de propagación) ni se ha modificado ningún `.qmd`, mazo Anki, figura ni `CHANGELOG-04.md`.
- **Límite de competencia:** esta auditoría asistida no sustituye la validación operacional de un instructor `FI(S)` / examinador `FE(S)` ni la consulta de las fichas VAC y Guía VFR vigentes antes del vuelo.
