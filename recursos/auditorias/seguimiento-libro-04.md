# Seguimiento de la auditoría del libro 04

Estado de cada hallazgo de `informe-auditoria-libro-04-comunicaciones-2026-12-11.md`. El informe no se
toca: es el registro de lo que se encontró. Aquí se anota qué se ha hecho con cada hallazgo.

**Estados posibles:**

| Estado | Significado |
| --- | --- |
| `pendiente` | Sin empezar. |
| `aplicado` | Corregido; la columna «Commit» dice dónde. |
| `parcial` | Aplicada la parte verificada; el resto espera a un experto o a una figura. |
| `figura` | Sólo falta la figura, que rehace Ramón. |
| `experto` | No se toca hasta tener respuesta. |
| `descartado` | Revisado y no se aplica; la nota dice por qué. |

**Fases:**

| Fase | Contenido |
| --- | --- |
| 1 | Bloqueantes y normas derogadas: `NOR-01` (Reglamento (UE) n.º 1079/2012 derogado el 5-10-2023 por el Reglamento de Ejecución (UE) 2023/1770, y código `ETSO-C169a` → `ETSO-2C169a`/`ETSO-2C169b`). |
| 2 | Altas restantes (`NOR-02`–`NOR-06`, `COH-01`) y marca `.corregir` en las cuatro figuras graves (`TEC-01`–`TEC-04`). |
| 3 | Medias, capítulo a capítulo, con el glosario, los apéndices y la bibliografía (`NOR-07`–`NOR-11`, `PED-01`–`PED-03`, `TEC-05`, `COH-02`, `COH-03`, `ED-01`, `SYL-01`). |
| 4 | Derivados en otros libros y texto común a los nueve: `bibliografia.qmd` común a los 9 libros (`01`–`09`, editada en el libro 01 y propagada) y limpieza opcional del comentario no canónico en `tools/anki/mazos/01-derecho-aereo-atc/cap07.yml:104`. |
| 5 | Bajas (`ED-02`). |
| 6 | Edición inglesa (skill `traduccion-spl`) en `en/04-communications/`, mazos `tools/anki/mazos/en/04-communications/` y `en/*/bibliography.qmd`. |
| 7 | Fichas de las figuras en `04-comunicaciones/prompts/`, revisión del banco de examen local (`examenes/`) y preguntas abiertas a expertos `FI(S)` / `FE(S)`. |

**Reglas de todas las fases:**

- Cada cambio de contenido lleva su línea en `[En curso]` de `CHANGELOG-04.md`, sin subir la versión.
- Los `id` de Anki nunca se renombran. Una tarjeta que enseña algo falso se reescribe, no se borra.
- El banco de examen (`examenes/`, repositorio local aparte y nunca a remoto) sale sólo de los post-it. Si cambia un post-it, se revisan sus preguntas en una rama local de `examenes/` y se regenera con `make web-json` (guardianes: `make check` y `make lecciones-check`).
- Las figuras las rehace Ramón (o por código con scripts en `tools/figuras/`). Mientras, llevan la clase `.corregir`, la marca «EN REVISIÓN» y, al final del pie, *(CORREGIR: …)* (ver `GUIA_ILUSTRACIONES.md`).
- En lo que «requiere experto» se aplica sólo la parte verificada en el informe, y el resto queda abajo como pregunta abierta.
- Los preliminares y la bibliografía comunes a los nueve libros se editan en `01-derecho-aereo-atc/` y se propagan a los otros ocho.
- Cada fase se verifica compilando los libros tocados, pasando `make anki` y los guardianes `.github/comprobar-*.py`, y regenerando el espejo indexable con `make espejo`.

## Altas

| ID | Hallazgo | Fase | Estado | Commit | Nota |
| --- | --- | --- | --- | --- | --- |
| NOR-01 | Cita del Reglamento (UE) n.º 1079/2012 (derogado) como norma vigente y código europeo erróneo `ETSO-C169a` | 1 / 4 | parcial | `6495632` | Aplicado en ES (`cap01:154`, `cap03:153,165`, `cap07:25,28`, `glosario.qmd:114` y Anki `cap01.yml`, `cap03.yml`). Pendiente: `bibliografia.qmd` común (fase 4 / #89), `en/` (fase 6) y `examenes/` (lecciones 03, 07 y examen-50). |
| NOR-02 | Reglas incompletas e incorrectas de transmisión de números y canales VHF (`SERA.14035(a)(1)` y `(a)(6)`) | 2 | aplicado | `6495632` | Aplicado en `cap01` (cuerpo y post-it) y `cap01.yml` (`transmision-de-numeros` y `transmision-de-frecuencias`). Portar a `en/` en fase 6 y revisar `examenes/`. |
| NOR-03 | Regla de abreviación de indicativos errónea en `cap03` y ejemplo que incumple `SERA.14050(b)(1)` y colaciona el viento | 2 | aplicado | `6495632` | Aplicado en `cap03:19-23` (`SERA.14050(b)(1)`, `Delta Alfa Victor`, sin viento). Portar a `en/` en fase 6. |
| NOR-04 | Acuse de recibo de señales luminosas en vuelo erróneo y sin exclusión de seguridad en base y final (`SERA Apéndice 1, §3.1.2`) | 2 | aplicado | `6495632` | Aplicado en `cap05:56` y `cap05.yml` (`acusar-recibo-de-senal-luminosa`). Portar a `en/` en fase 6 y revisar `examenes/`. |
| NOR-05 | Transmisión a ciegas incompleta (`SERA.14085(b)(2)`) y fallo de radio sin actualizar a `SERA.14083` | 2 | parcial | `6495632` | Aplicada toda la parte normativa verificada en `cap05`, `glosario.qmd` y `cap05.yml` (`SERA.14083(a)`, nota diferida Tabla AP 1-1 y hora siguiente transmisión `SERA.14085(b)(2)`). Maniobra de `cap05:25` abierta a `FI(S)`/`FE(S)` (#91); `en/` en fase 6. |
| NOR-06 | Uso del transpondedor operativo degradado a recomendación y omisión de la exención eléctrica de planeadores (`SERA.13001(a)` y `(c)`) | 2 | aplicado | `6495632` | Aplicado en `cap07` (cuerpo y post-it) y `cap07.yml` (`ENR 6.11`, `ENR 1.6`, `SERA.13001(a)` y `(c)`). Portar a `en/` en fase 6 y revisar `examenes/`. |
| TEC-01 | Carta VAC falsificada por IA en `04-cap02-puntos-notificacion.jpg` (`FL500`, `910°`, `NAT A11`, topónimos corruptos) | 2 | figura | `6495632` | Marcada con `.corregir` en `cap02` (filtro activado en `_quarto.yml`); sustituir en Lote 1 (#90) por recorte oficial anotado de `AD 2-LESA VAC 1` (ENAIRE) o esquema vectorial limpio. |
| TEC-02 | Rosa de rumbos corrupta, flechas de viento desalineadas y arco de declinación erróneo en `04-cap04-viento-mag-geo.jpg` | 2 | aplicado | `6495632` | Sustituida por diagrama programático en `tools/figuras/04_comunicaciones.py` (`04-cap04-viento-mag-geo.png`, `width="100%"`, retirado el `.jpg`). Generar `--lang en` en fase 6. |
| TEC-03 | Figura `04-cap02-frecuencia-correcta.jpg` usa `123.45` en circuito y presenta geometría de tráfico imposible | 2 | figura | `6495632` | Marcada con `.corregir` en `cap02`; rehacer en Lote 1 (#90) con frecuencia de campo (`123.500` o `123.400`), circuito a izquierdas coherente con pista 27, remolque alineado y matrículas `EC-…`. |
| TEC-04 | Figura `04-cap07-bloqueo-montana.jpg` dibuja ondas VHF curvas, antenas flotantes, torre de `800 m` y frecuencias inventadas | 2 | figura | `6495632` | Marcada con `.corregir` en `cap07`; rehacer en Lote 1 (#90) con rayos VHF rectilíneos (enlace cortado + dos segmentos rectos vía aeronave puente), sin antenas flotantes, sin torre de `800 m` ni frecuencias inventadas. |
| COH-01 | Cuatro remisiones internas rotas tras la renumeración de 9 a 7 capítulos (`capítulo 9` y `cap. 7` por `cap. 5`) | 2 | aplicado | `6495632` | Corregidas las 4 remisiones en `cap01:11`, `cap02:255,299` y `cap03:153`. Portar `cap02:304` en `en/04-communications/` (fase 6) y comentario en `01/cap07.yml` (fase 4 / #89). |

## Medias

| ID | Hallazgo | Fase | Estado | Commit | Nota |
| --- | --- | --- | --- | --- | --- |
| NOR-07 | Límite superior antiguo de la banda VHF (`136,975 MHz`) sin precisar `117,975–137 MHz` ni canal `136,990` | 3 | aplicado | | Aplicado en `cap01`, `cap03`, `cap07`, `glosario.qmd` y `cap01.yml`. Portar a `en/` (fase 6) y revisar `examenes/` (lección 01 y examen-50). |
| NOR-08 | Atribuciones normativas imprecisas: colación y grabaciones de 30 días al Anexo 10 OACI, y AIREP a Part-SAO | 3 | aplicado | | Aplicado en `cap01`, `glosario.qmd` y `cap01.yml` (`SERA.8015(e)`, Reg. 2017/373 `ATS.OR.455`, `SERA.12005`). Portar a `en/` en fase 6. |
| NOR-09 | Sufijo «Radio» generalizado a toda estación aeronáutica (`cap01:13`) y confusión «zona de tránsito de aeródromo (CTR)» (`cap02:139`) | 3 | aplicado | | Aplicado en `cap01:13` y `cap02:139`. Portar a `en/` en fase 6. |
| NOR-10 | Atribución refutada de frecuencias de vuelo a vela a `AIP GEN 3.4`, omisión de excepción `AD 1.3-1` en `ENR 1.8` y plazo AFIL ausente en `cap02` | 3 | aplicado | | Aplicado en `cap02`, `cap07` y `cap07.yml` (60 min FPL, 10 min AFIL, `AD 1.3-1`, retirada cita `GEN 3.4` y aclaración de `123,450 MHz`). Portar a `en/` y revisar `examenes/`. |
| NOR-11 | Omisión de cancelación de emergencia y fin de silencio radio (`SERA.14095(b)(5)`), orden invertido en `cap06` y pérdida de «personas a bordo» | 3 | aplicado | | Aplicado en `cap03`, `cap06` y `cap06.yml` (`CESE DE TRANSMITIR — MAYDAY`, orden `SERA.14095(b)(1)(ii)` con POB, cancelación y `TRÁNSITO DE SOCORRO TERMINADO`). Figura marcada en `TEC-05`; portar a `en/` en fase 6. |
| PED-01 | Escasez de práctica guiada en capítulos procedimentales (`cap01`, `cap03`, `cap05`, `cap06`) | 3 | aplicado | | Añadidos 2 ejercicios `::: {.ejercicio}` con solución razonada en cada capítulo (`cap01`, `cap03`, `cap05` y `cap06`). |
| PED-02 | Mezcla sin advertencia de metros y pies en llamadas ATC/FIS en España | 3 | parcial | | Añadido recuadro `Airmanship` en `cap02` y unificadas a pies las llamadas a Torre/FIS en `cap02` y `cap06`. Criterio en autoinformación local (`cap02:18`) abierto a `FI(S)` (#91). |
| PED-03 | Fraseología estándar (`SERA.14045`/`14075`) reducida y falta de ejemplos de ATIS/AIREP e idioma de emisiones en `cap04` | 3 | aplicado | | Ampliada fraseología en `cap01` (8 términos `SERA.14045`/`14075`), añadidos ejemplos de ATIS (en inglés según `GEN 3.4`) y AIREP especial y vocabulario de nubes/visibilidad en `cap04`. |
| TEC-05 | Defectos técnicos y artefactos IA en otras seis figuras del libro | 3 | figura | | Marcadas con `.corregir` las 6 figuras en `cap01`, `cap02`, `cap03`, `cap04` (×2) y `cap06`; pendientes de rehacer/editar en Lote 2 (#90 / `figuras-pendientes-2026-12.md`). |
| COH-02 | Desalineaciones entre cuerpo, post-it, Anki y glosario (`cap02`, `cap04`, `cap05`, `cap07`) | 3 | aplicado | | Corregidos los 6 desajustes en `cap02`, `cap04`, `cap05`, `cap06`, `cap07` y sus mazos Anki (`[NM]`/`[pies]`, CAVOK completo, señales luminosas completas, `November`, `EC-DPE`, torno y `SERA.3210(c)(2)(iv)`). |
| COH-03 | Saltos frecuentes al tratamiento de *usted*, una figura y una tabla sin citar, y lista de interceptación fragmentada en Typst | 3 | aplicado | | Unificado el tuteo en todos los pasajes, citadas `@fig-04-cap06-interceptacion-serie1` y `@tbl-tabla-alfabeto-fonetico`, y reestructurada con sangría la lista de interceptación de `cap06`. |
| ED-01 | Omisión del Anexo 10 OACI y de las fuentes clave de Comunicaciones en `bibliografia.qmd` común | 3 / 4 | pendiente | | Reservado para la PR transversal de Fase 4 (#89) al editar `01-derecho-aereo-atc/bibliografia.qmd` y propagar a los 9 libros. |
| SYL-01 | Cobertura parcial en propagación VHF (`4.7`) y procedimientos/términos (`4.3`, `4.4`) | 3 | aplicado | | Añadida $d\,[\text{NM}] = 1{,}23(\sqrt{H_1}+\sqrt{H_2})$, ejemplo aire-aire y fibra de carbono/ducting en `cap07`; `SERA.14075(b)–(c)` + tarjeta `correccion-y-repeticion-parcial` en `cap03`/`cap03.yml`; nubes/techo/visibilidad en `cap04`. |

## Bajas

| ID | Hallazgo | Fase | Estado | Commit | Nota |
| --- | --- | --- | --- | --- | --- |
| ED-02 | Defectos menores de ortotipografía, grafía oficial, formato y uniformidad editorial | 5 | pendiente | | Grafía oficial `Echo` (`cap01:132`); matiz `AFIRMO`/`AFIRMA` (`cap01:49`); restaurar flechas `→` perdidas en `cap01`; unificar coma decimal y comillas latinas `«…»`; retirar caracteres `U+200B`; erratas (`cap02:26` «delegues», `cap06:22` «aéreas», `cap07:50` «de Gredos»); precisar QFU en `apendice-codigos-q:23`; alinear títulos y añadir formato de examen (`10 preguntas, 20 min`, `AMC1 SFCL.135(b)–(c)`) en `apendice-syllabus`. |

## Derivados en otros libros y texto común

| Ubicación | Hallazgo | Asunto | Fase | Estado | Commit |
| --- | --- | --- | --- | --- | --- |
| `01`–`09/bibliografia.qmd` (edición en `01-derecho-aereo-atc/bibliografia.qmd` y propagación) | NOR-01, ED-01 | Añadir Anexo 10 OACI en la lista de anexos relevantes (`:41`) e incorporar Reg. (UE) 2023/1770 (y 2023/1771), AIP España, guía AESA `A-ASA-FRAS-01` y OACI Doc 9432. | 4 | pendiente | |
| `tools/anki/mazos/01-derecho-aereo-atc/cap07.yml:104` | COH-01 | Comentario no canónico de origen (`Libro 4, capítulo 8` por `capítulo 6`, no es tarjeta viva); limpieza menor opcional. | 4 | pendiente | |

*(Las remisiones vivas al Libro 4 en `01-derecho-aereo-atc/cap06:92`, `cap07:67`, `cap08:68`, `cap10:33` y `06-procedimientos-operativos/cap01:31` se comprobaron correctas y no requieren cambio.)*

## Banco de examen

Las correcciones del banco de examen van en una rama local de `examenes/` (repositorio aparte, nunca a
remoto). Cuando cambie un post-it del libro 04, se revisan las preguntas afectadas y se regenera el JSON
web con `make web-json` (verificando con `make check` y `make lecciones-check`).

| Fase | Commit en `examenes/` | Revisión prevista |
| --- | --- | --- |
| 1 / 7 | | `examenes/lecciones/04-comunicaciones-leccion-03.md`, `04-comunicaciones-leccion-07.md` y `examenes/oficial/04-comunicaciones-examen-50.md`: sustituir Reg. `1079/2012` por `2023/1770` y `ETSO-C169a` por `ETSO-2C169a`/`b` (`NOR-01`). |
| 2 / 3 / 7 | | `examenes/lecciones/04-comunicaciones-leccion-01.md`, `02.md`, `05.md`, `06.md`, `07.md` y `examenes/oficial/04-comunicaciones-examen-50.md`/`.xml`: actualizar banda VHF `117,975–137 MHz` (`NOR-07`), reglas de canales 4/6 dígitos (`NOR-02`), plazos FPL/AFIL y `AD 1.3-1` (`NOR-10`), luces y transmisión a ciegas (`NOR-04`, `NOR-05`), `ENR 6.11`/`SERA.13001` (`NOR-06`), MAYDAY/POB (`NOR-11`), unidades de `1,23 × √H` y CAVOK (`COH-02`), y corregir el feedback rezagado de `VOLMET` en `examen-50.xml:868` (aún dice «METAR, TAF y SIGMET»). |

## Edición inglesa

Pendiente para la **fase 6** (aplicar siguiendo la skill `traduccion-spl`, actualizando `origen-commit` en cada fichero):

- **Libro 04 (`en/04-communications/`):** portar todos los cambios de las fases 1 a 5 a `cap01-definitions.qmd`, `cap02-vfr-communications.qmd` (incluida la remisión `see chapter 7` → `see chapter 5` en `:304`), `cap03-general-operating-procedures.qmd` (incl. `last three letters` en `:24`), `cap04-relevant-weather-information-terms-vfr.qmd`, `cap05-action-required-to-be-taken-in-case-of-communication-failure.qmd`, `cap06-distress-and-urgency-procedures.qmd`, `cap07-general-principles-of-vhf-propagation-and-allocation-of-frequencies.qmd`, `glossary.qmd`, `appendix-easa-syllabus-communications.qmd`, `appendix-essential-q-codes-for-glider-pilots.qmd`, `bibliography.qmd` y `CHANGELOG-04-en.md`.
- **Mazos Anki ingleses (`tools/anki/mazos/en/04-communications/`):** sincronizar `cap01.yml`…`cap07.yml` conservando todos los `id`.
- **Figuras (`en/04-communications/imagenes/`):** replicar las marcas `.corregir` (`IN REVIEW` / *(FIX: …)*) y, al entregarlas Ramón, las 10 figuras rehechas o editadas.
- **Derivados en otros libros ingleses:** propagar `en/*/bibliography.qmd` (Anexo 10, Reg. 2023/1770, AIP España, guía AESA y Doc 9432) a los ocho libros de la edición inglesa.

## Figuras a corregir o revisar

Cada figura con error técnico o de contenido lleva mientras se rehace la clase `.corregir`, la marca
«EN REVISIÓN» encima y, al final del pie, *(CORREGIR: …)* (en inglés, «IN REVIEW» y *(FIX: …)*). Sus
fichas de rediseño se crearán en `04-comunicaciones/prompts/` en la fase 7.

| Capítulo | Figura | Hallazgo | Acción prevista | Marcada en | Sustituida en |
| --- | --- | --- | --- | --- | --- |
| cap02 | `04-cap02-puntos-notificacion.jpg` | TEC-01 | Sustituir la carta VAC IA falsificada por recorte oficial anotado de `AD 2-LESA VAC 1` (ENAIRE, con cita y aviso no apta para navegación) o esquema vectorial limpio. | `6495632` | |
| cap02 | `04-cap02-frecuencia-correcta.jpg` | TEC-03 | Rehacer con frecuencia de aeródromo no controlado a 3 decimales (`123.500` o `123.400`), circuito a izquierdas coherente en pista 27, remolque alineado y matrículas válidas (`EC-…`). | `6495632` | |
| cap04 | `04-cap04-viento-mag-geo.png` | TEC-02 | Rehacer por código (`tools/figuras/04_comunicaciones.py`, matplotlib): rosa exacta cada 10° (`000°–350°`), flecha de viento entrando desde su procedencia y declinación magnética acotada en el Norte. | — | `6495632` |
| cap07 | `04-cap07-bloqueo-montana.jpg` | TEC-04 | Rehacer con propagación VHF rectilínea (enlace directo cortado + dos segmentos rectos vía aeronave puente), sin antenas flotantes, sin cota de `800 m`, sin matrícula `SE BLO` ni frecuencias inventadas. | `6495632` | |
| cap01 | `04-cap01-disciplina-radio.jpg` | TEC-05 | Editar/rehacer: corregir rótulos IA corruptos (`OPR/IMP SOL`, `SOL` → `SQL`) y posición lateral del micrófono (`cap03:134`). | fase 3 (pendiente commit) | |
| cap02 | `04-cap02-cambio-frecuencia.jpg` | TEC-05 | Editar: sustituir corchetes literales `[123.500 / la que corresponda en la zona]` por una frecuencia concreta y corregir `auto-información` → `autoinformación`. | fase 3 (pendiente commit) | |
| cap03 | `04-cap03-luz-tx.jpg` | TEC-05 | Editar/rehacer: corregir diales corruptos del anemómetro y altímetro y pasar el texto de *usted* a tuteo. | fase 3 (pendiente commit) | |
| cap04 | `04-cap04-atis-escucha.jpg` | TEC-05 | Rehacer/editar: cabina de planeador (sin panel multimotor), una radio con 3 decimales, eliminar texto duplicado y unificar indicativo a `EC-DPE`. | fase 3 (pendiente commit) | |
| cap04 | `04-cap04-qnh-qfe.png` | TEC-05 | Rehacer/editar: aeronave en tierra sobre pista elevada respecto al nivel del mar (QFE = 0 en tierra), agujas coherentes y ventanilla Kollsman visible. | fase 3 (pendiente commit) | |
| cap06 | `04-cap06-estructura-emergencia.jpg` | TEC-05, NOR-11 | Rehacer/editar: alinear al orden de `SERA.14095(b)(1)(ii)`, retirar `e.g.` y «Llamativo» (→ Indicativo), incluir «Personas a bordo» y corregir flechas. | fase 3 (pendiente commit) | |

*Nota sobre figuras sin cambio de imagen:* `04-cap06-interceptacion-serie1.png` (`COH-03`) no requiere
modificar la imagen; basta citar `@fig-04-cap06-interceptacion-serie1` desde `cap06:74`.

## Preguntas abiertas

| Pregunta | A quién | Hallazgo | Respuesta |
| --- | --- | --- | --- |
| En llegada NORDO a un aeródromo controlado (`cap05:25`), ¿la maniobra descrita («colócate paralelo a la pista, por delante de la torre») concuerda con la práctica enseñada en las DTO españolas sin entrar en conflicto con procedimientos locales de circuitos controlados? | FI(S) / FE(S) | NOR-05, informe «Pendiente de verificar» | |
| En fallo de suelta en remolque aéreo (`cap02:121`), ¿la señal de cable atascado («bajo y a la izquierda del remolcador», remitiendo al Libro 6 `cap07`) refleja la convención aplicada en los clubes españoles? | FI(S) / FE(S) | informe «Pendiente de verificar» | |
| En autoinformación local de campos de vuelo a vela (`cap02:18`), ¿conviene mantener los metros (enunciando siempre la unidad explícitamente) y reservar los pies para todas las comunicaciones con Torre controlada y FIS? | FI(S) | PED-02 | |
