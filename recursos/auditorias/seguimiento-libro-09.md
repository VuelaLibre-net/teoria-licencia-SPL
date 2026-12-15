# Seguimiento de la auditoría del libro 09

Estado de cada hallazgo de `informe-auditoria-libro-09-navegacion-2026-12-11.md`. El informe no se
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
| 1 | Bloqueantes y normas derogadas. **Sin contenido:** el informe no tiene bloqueantes ni normas derogadas. |
| 2 | Altas; marca `.corregir` en las figuras graves |
| 3 | Medias, capítulo a capítulo, con el glosario, el apéndice y la bibliografía |
| 4 | Derivados en otros libros (04 y 07) y texto común a los nueve (bibliografía) |
| 5 | Bajas |
| 6 | Edición inglesa (skill `traduccion-spl`; `en/09-navigation/` aún no tiene capítulos traducidos, sí los derivados de 04, 07 y bibliografía común) |
| 7 | Fichas de figuras en `prompts/`, banco de examen (`examenes/`) y preguntas a expertos |

**Reglas de todas las fases:**

- Cada cambio de contenido lleva su línea en `[En curso]` del `CHANGELOG-09.md` del libro (y en los
  CHANGELOG de otros libros que se toquen en fase 4), sin subir la versión.
- Los `id` de Anki nunca se renombran. Una tarjeta que enseña algo falso se reescribe, no se borra.
- El banco de examen (`examenes/`, repositorio local aparte que nunca va a remoto) sale sólo de los
  post-it. Si cambia un post-it, se revisan sus preguntas y se regenera con `make web-json` (o
  `node scripts/export_lecciones_json.js`). Los guardianes son `make check` y `make lecciones-check`.
- Los diagramas del libro 09 se generan por código en `tools/figuras/09_navegacion.py`; las figuras
  externas o fotográficas las sustituye Ramón. Mientras, las graves llevan la clase `.corregir`, la
  marca «EN REVISIÓN» y, al final del pie, *(CORREGIR: …)* (ver `GUIA_ILUSTRACIONES.md`).
- En lo que «requiere experto» se aplica sólo la parte verificada en el informe, y el resto queda
  abajo como pregunta abierta.
- Los preliminares comunes y la bibliografía común a los nueve libros se editan en el libro 01 y se
  propagan a los otros ocho.
- Cada fase se verifica compilando los libros tocados, con `make anki`, con los guardianes
  `.github/comprobar-*.py` y regenerando el espejo indexable (`make espejo`).

## Altas

| ID | Hallazgo | Fase | Estado | Commit | Nota |
| --- | --- | --- | --- | --- | --- |
| TEC-01 | Signo invertido en el Ejercicio 2.2(a): nivelar en `320º` en lugar de `040º` al virar por la izquierda hacia el Norte | 2 | aplicado | 7762b8b | `cap02:113-119`: corregir `360 − 40 = 320º` a `000 + 40 = 040º` (en torno a `035º–040º` según alabeo en el Hemisferio Norte) y añadir nota de comprobación |
| TEC-02 | Declinación magnética obsoleta para la Península Ibérica («1º a 3º W») | 2 | aplicado | 7762b8b y el commit de ajuste de la declinación | Contrastado con WMM2025 (NOAA/BGS), IGRF-14 y las isógonas de la carta LE2 de ENAIRE: la agónica pasa por el oeste de la Meseta (Madrid ya es 0,5º E), Canarias va de 2,6º a 4,3º W y el cambio anual es de 7'–10' E. `cap02:31` y `tools/figuras/09_navegacion.py:372-373` (`09-cap02-tres-nortes.png`): actualizar al modelo IGN 2025–2026 (`~1º W` en Galicia, línea ágona `0º` en centro-oeste, hasta `~2º E` en Cataluña/Baleares; `3º–4º W` en Canarias; variación secular `~6'–8'/año` hacia el Este) |
| TEC-03 | Carta aeronáutica falsa generada por IA haciéndose pasar por carta oficial de ENAIRE (`09-cap03-carta-enaire-ama.png`) | 2 | aplicado | 7762b8b, 868fa05 | Recorte real de la hoja LE2 (Área Nordeste) 2025. La carta real lleva la cifra pequeña de la AMA abajo a la derecha, no en superíndice: corregidos texto, tabla y Ej. 3.2. Marcar `.corregir` y sustituir `09-cap03-carta-enaire-ama.png` por recorte oficial real de carta VFR `1:500.000` de ENAIRE (hoja `LE2` o `LE4`, citando procedencia y edición/AIRAC) con AMA en superíndice; añadir recorte de barra de escala o ajustar `cap03:32,114-116` |
| COH-01 | Confusión de trayectoria (`TC`) y rumbo (`TH`) en la fórmula de variación y en el resumen de `cap04` | 2 | aplicado | 7762b8b | `cap04:64,75,326`, Anki `cap04.yml:74`, banco (`leccion-04:200`): corregir `MH = TC ± VAR` → `MH = TH + VAR_W` / `MH = TH - VAR_E` (también en Ej. 4.1) y `TC (Rumbo Verdadero)` → `TC (Trayectoria Verdadera)` |
| TEC-04 | Esquema geométricamente imposible de la cara del viento del computador de vuelo (`09-cap04-computador-cara-viento.png`) | 2 | aplicado | 7762b8b | Rehecha por código, sin `.corregir`; revisada por Ramón. Marcar `.corregir` y rehacer en `tools/figuras/09_navegacion.py:200-263` con regleta deslizante rectangular, arcos de velocidad casi paralelos y líneas radiales de deriva (`5º, 10º, 15º`) coherentes con `@fig-09-cap04-triangulo-velocidades`; fijar un único método (*wind-down* o *wind-up*) en los 5 pasos de `cap04:169-177` |
| TEC-05 | Modelo geométrico falso del cono de alcance con viento y omisión de $\cos(\text{WCA})$ en la fórmula de velocidad suelo | 2 / 4 | aplicado | 7762b8b, 70357f6 | Derivado del 07 ya aplicado (3407b1f). Rehacer `09-cap05-cono-de-alcance.png` en `tools/figuras/09_navegacion.py:400-407` como círculo exacto de radio `30 km` centrado en `(+10, 0)` (corte `−20`/`+40 km`, `28,3 km` a `90º`); actualizar `cap05:54-62` y `glosario.qmd:39`; corregir «rumbo» → `TC` y explicitar el límite de validez de `GS ≈ TAS ± V·cos α` en `cap04:107,122,297`; fase 4: armonizar `07-planificacion-rendimiento/cap05:19` |
| TEC-06 | Error de proyección angular en el Ejercicio 6.2 (viento deducido del GNSS: `050º` frente a `056º` exacto) | 2 | aplicado | 70357f6 | `cap06:94-114`: corregir el cálculo proyectando en un único sistema de ejes para obtener **`056º / 18–19 km/h`** y precisar en el enunciado «rumbo verdadero de 090º (ya corregido de variación y desvío)» |
| NOR-01 | Obligación legal del transpondedor (`SERA.13001`) rebajada a «práctica correcta» y contradicción con Libro 1 cap. 7 y `AIP España ENR 1.6` | 2 / 4 | aplicado | 70357f6 | Incluye L01 COH-01 de #89. Derivado del 04 ya aplicado (6495632, efe6a77). `cap07:44,135`, Anki `cap07.yml:46-57`, banco (`leccion-07:245-251`): citar obligación `SERA.13001(a)` y exención `SERA.13001(c)`, y alinear supuestos en España con `AIP ENR 1.6` y Libro 1 `cap07:37` (`≥ FL145`, 7 TMA y TMZ); fase 4: propagar a `04-comunicaciones/cap07:87,103` (y su Anki si aplica) |
| NOR-02 | Presentación de FPL y briefing meteorológico atribuidos erróneamente a «Insignia VFR» en lugar de ICARO / ARO y AEMET | 2 | aplicado | 70357f6 | `cap07:59-65,140`, Anki `cap07.yml:111-121`: separar **Insignia VFR** (visor cartográfico/AIP/capa NOTAM), **ICARO** (`https://notampib.enaire.es` / app) o **Oficina ARO** (PIB y presentación de FPL/mensajes) y **AEMET / AMA** (meteorología oficial) |
| NOR-03 | Cita normativa errónea: atribuye a `SERA.8001` la clasificación y requisitos VFR por clase de espacio aéreo (`SERA.6001` y Apéndice 4) | 2 | aplicado | 70357f6 | `cap07:81` y Anki `cap07.yml:91-100`: sustituir `SERA.8001` por **`SERA.6001` y Apéndice 4** |

## Medias

| ID | Hallazgo | Fase | Estado | Commit | Nota |
| --- | --- | --- | --- | --- | --- |
| PED-01 | Explicación invertida del «préstamo de un grado» en la resta sexagesimal del Ejercicio 1.1 | 3 | aplicado | 7762b8b | `cap01:46-52`: cambiar minutos del enunciado para que realmente necesite préstamo (p. ej. `41º 12' N` y `39º 54' N`, manteniendo `1º 18' = 78 NM`) o corregir la explicación |
| NOR-04 | Alcance normativo de la brújula y tablilla de desvíos (`CS 22.1327/1547`, `SAO.IDE.105`) y condición de Hemisferio Norte en errores dinámicos | 3 | aplicado | 7762b8b | `cap02:41,66,95-140`, `glosario.qmd:20-21,59-60`, Anki `cap02.yml:48-58`, banco (`leccion-02:159`): citar `CS 22.1327(b)` (`≤ 10º` / `≤ 15º`), `CS 22.1547` (tablilla obligatoria si desvío `≥ 5º`) y `SAO.IDE.105(a)(4)`; explicitar Hemisferio Norte y dependencia del alabeo en errores de viraje y `ANDS` |
| TEC-07 | Precisiones cartográficas en `cap03`: Mercator vs. UTM, fuga de «paralelos estándar» al post-it y naturaleza de la AMA | 3 | aplicado | 7762b8b | `cap03:16,21,118-120,145`: eliminar `/UTM` en `cap03:16`, introducir «paralelos estándar» en el cuerpo (`cap03:21`) y cambiar etiqueta del recuadro AMA de `Normativa` a `Seguridad` diferenciando AMA de los mínimos legales VFR (`SERA.5005(f)`) |
| TEC-08 | Explicación incompleta de la discrepancia altitud GNSS vs. barométrica (temperatura ISA y QNH) y precisión sobre los 3 satélites | 3 | aplicado | 70357f6 | `cap06:16,31`, `glosario.qmd:11-12`: añadir efecto de temperatura real frente a ISA y QNH/1013 hPa incluso cuando el receptor ya corrige el geoide, y matizar los 3 satélites (posición 2D asumiendo altitud fija) |
| SYL-01 | Lagunas de cobertura examinable (`AMC1 SFCL.130` 9.1–9.7) y omisión del formato de examen (`20 preguntas / 75 min`) en el apéndice | 3 | aplicado | 7762b8b, 70357f6 | Añadir formato `SFCL.135(a)(2)(v)` / `AMC1 SFCL.135(c)` (`20 preg., 75 min, 75 %`) al apéndice; completar brevemente viento verdadero (escrito) vs. magnético (hablado) en `cap02`/`cap04`, puntos de notificación VFR y símbolos aeródromo/RMZ/TMZ en `cap03`, regla del reloj como seno y `0,7` en `cap04:127`, EGNOS/SBAS, RAIM (`5`/`6` sat.) y *jamming*/*spoofing* en `cap06`, y `SERA.4001(b)`, `ARR`, umbrales `DLA` (`30`/`60 min`), `AFIL` `10 min`, `IDENT` (`SERA.13001(b)`), asesoramiento anticolisión a petición y `250 kt` en `cap07` |
| PED-02 | Imprecisión terminológica (`dog-leg` vs. *aiming off*), redondeo optimista en `cap04:60` y fraseología UOP en `cap05:176` | 3 | parcial | 7762b8b, 70357f6 | Aplicados 8,7 km y *aiming off*; la fraseología UOP sigue en #91. Aplicar la parte verificada en `cap04:60` y `cap04.yml:98-99` (`8 km` → «casi 9 km», `8,7 km`), `cap05:155` y `glosario.qmd:62` (`dog-leg` → ***aiming off***); dejar fraseología UOP (`cap05:176`, `cap05.yml:102`) pendiente de respuesta de `FI(S)` / controlador ATS |
| COH-02 | Defectos visuales menores en figuras secundarias, ausencia total de `fig-alt` (0/14) y bibliografía común incompleta | 3 / 4 | parcial | 7762b8b, 70357f6, a05cbad | Figuras y `fig-alt` hechos; tablilla sustituida por una real de un ASK 21. La bibliografía común sigue en #89. Ajustar en `tools/figuras/09_navegacion.py` las figuras `tres-nortes`, `regla-1-en-60` (voltear a la derecha) y `triangulacion`; revisar `09-cap02-tablilla-desvios.jpg` (en alemán); mover cita de `@fig-09-cap07-control-aereo` de `cap07:19` a `:22` y ajustar pie; añadir `fig-alt` a las 14 figuras; fase 4: añadir Anexos OACI `4`, `5` y `10`, `AIP España (ENAIRE)` y `Reglamento de Ejecución (UE) 2023/1770` en `bibliografia.qmd` común a los 9 libros |

## Bajas

| ID | Hallazgo | Fase | Estado | Commit | Nota |
| --- | --- | --- | --- | --- | --- |
| ED-01 | Ajustes menores de coherencia terminológica, unidades y ortotipografía | 5 | aplicado | 7762b8b, 70357f6 | `kts` → `kt` (`cap01:173`, `cap06:135`, `cap06.yml:111`); `2.7` → `2,7` (`cap03:30`); «Oriente» → «Orienta» (`cap05:198`); añadir Baleares, Ceuta, Melilla y `UTC+0 / UTC+1` Canarias (`cap01:88`); añadir BeiDou en `cap06:18-21`; «Tráfico» → «Tránsito» (`cap07:19`); nota al pie sobre clases B y F no usadas en España (`cap07:86-93`); matizar meridiano/ecuador en `Ortodrómica` (`glosario.qmd:144`) |

## Derivados en otros libros y texto común

| Ubicación | Hallazgo | Asunto | Fase | Estado | Commit |
| --- | --- | --- | --- | --- | --- |
| `04-comunicaciones/cap07-principios-generales-de-propagacion-vhf-y-asignacion-de-frecuencias.qmd:87,103` (y su Anki si aplica) | NOR-01 | Misma redacción errónea sobre uso del transpondedor («clases A y C lo requieren, y la D generalmente» y «práctica correcta»); alinear con `SERA.13001(a)/(c)`, `AIP España ENR 1.6` y Libro 01 `cap07:37` | 4 | aplicado | 6495632, efe6a77 (EN 898f499) |
| `07-planificacion-rendimiento/cap05-monitoreo-del-vuelo-y-replanificacion-en-vuelo.qmd:19` | TEC-05 | Armonizar la descripción del cono de alcance con viento («se deforma en una elipse») con el círculo desplazado de `09-navegacion/cap05` (coordinado con `TEC-05` del Libro 07) | 4 | aplicado | 3407b1f (EN 3bbe63d) |
| `01`…`09/bibliografia.qmd:41` (editado en Libro 01 y propagado a los 9) | COH-02 | Añadir Anexos OACI `4` (Cartas), `5` (Unidades) y `10` (Telecomunicaciones), `AIP España (ENAIRE)` y `Reglamento de Ejecución (UE) 2023/1770` | 4 | pendiente | sigue en #89 |

## Banco de examen

Las correcciones de `examenes/` van en una rama local (p. ej. `auditoria-09`), que sale de `main` y
**nunca se sube a remoto**. Se aplican tras actualizar los post-it del libro y se regenera el JSON
web con `make web-json` (o `node scripts/export_lecciones_json.js`).

| Fase | Commit en `examenes/` | Revisión prevista |
| --- | --- | --- |
| 7 | 54ef5b0 | `examenes/lecciones/09-navegacion-leccion-02.md` (`:159`): corregir atribución de la tablilla de desvíos de `CS 22.1327` a `CS 22.1547` (`NOR-04`) |
| 7 | 54ef5b0 | `examenes/lecciones/09-navegacion-leccion-04.md` (`:200`): corregir `TC (Rumbo Verdadero)` → `TC (Trayectoria Verdadera)` y fórmula `MH = TH ± VAR` (`COH-01`), y revisar desvío `8 km` → `8,7 km` (`PED-02`) |
| 7 | 54ef5b0 | `examenes/lecciones/09-navegacion-leccion-05.md`: revisar citas de post-it tras `TEC-05` (cono de alcance), `PED-02` (*aiming off* y fraseología UOP) y `ED-01` («Orienta») |
| 7 | 54ef5b0 | `examenes/lecciones/09-navegacion-leccion-07.md` (`:245-251`) y `examenes/oficial/09-navegacion-examen-50.md` (`:2121,2164`): alinear citas sobre transpondedor (`SERA.13001`/`AIP ENR 1.6`, `NOR-01`), ICARO/ARO frente a Insignia VFR (`NOR-02`) y `SERA.6001` (`NOR-03`) |

Hecho en la rama local `correccion-09-dic26` de `examenes/` (54ef5b0, fusionada en su `main` con e8ea6b2). Se revalidaron todas las citas, porque la línea de trazabilidad seguía en 0.9.5 y 79 fragmentos estaban desfasados, y se completaron las siete lecciones hasta 10 preguntas con los puntos nuevos de los post-it. El desvío de `8 km` no tenía pregunta en el banco, y `SERA.8001` sólo aparece donde corresponde (aplicación del servicio de control, lección 07 P1). Los guardianes del 09 pasan; `make web-json` sigue parado por las lecciones de 05, 06 y 07, desfasadas desde antes, y el JSON del 09 sale con `node scripts/export_lecciones_json.js` (7 capítulos, 70 preguntas).

## Edición inglesa

**Estado:** sin trabajo en esta corrección. `en/09-navigation/` no tiene capítulos traducidos, así que la
traducción partirá del español ya corregido (incluido el apéndice con 20 preguntas, 75 min y 75 %). Los
derivados ingleses ya estaban hechos: `en/04` en 898f499 y `en/07` en 3bbe63d. La bibliografía común sigue
en #89.

- **Libro 09 (`en/09-navigation/`):**
  - actualmente sólo contiene `cover/`, sin capítulos ni mazos Anki en `tools/anki/mazos/en/09-navigation/` traducidos todavía; todas las correcciones de las fases 2 a 5 quedarán ya incorporadas en el original español antes de iniciar la traducción inglesa del volumen (incluidos `fig-alt`, las figuras regeneradas de `tools/figuras/09_navegacion.py` y el apéndice con `20 questions, 75 min, 75 %`).
- **Derivados ingleses de otros libros y común (sí existentes, a portar en fase 6):**
  - `en/04-communications/`: `cap07` y su mazo en `tools/anki/mazos/en/04-communications/` (transpondedor según `SERA.13001` y `AIP ENR 1.6`, `NOR-01`);
  - `en/07-flight-performance-planning/`: `cap05` (armonización de la descripción del cono de alcance con viento, `TEC-05`);
  - `bibliography.qmd` común de los ocho libros ingleses (Anexos OACI 4, 5 y 10, AIP España y Reg. (UE) 2023/1770, `COH-02`).

## Figuras a corregir o revisar

Las figuras graves se marcan en fase 2 con `.corregir`, «EN REVISIÓN» encima y *(CORREGIR: …)* al
final del pie hasta su sustitución o regeneración. Los diagramas generados por código se corrigen
directamente en `tools/figuras/09_navegacion.py`.

| Capítulo | Figura | Hallazgo | Acción prevista | Marcada en | Sustituida en |
| --- | --- | --- | --- | --- | --- |
| cap02 | `09-cap02-tres-nortes.png` | TEC-02, COH-02 | Regenerar en `tools/figuras/09_navegacion.py:372-373`: actualizar rango de declinación peninsular 2025–2026 (`~1º W` a `~2º E`) y despejar el texto `variación 3º W` que pisa la flecha roja | — | 7762b8b |
| cap02 | `09-cap02-tablilla-desvios.jpg` | COH-02 | Sustituir o editar: la imagen actual está en alemán (`für`, `steuer`, `Datum 13.5.2013`), discrepa de `@tbl-09-cap02-tablilla-desvios` y tiene un salto de `+9º` | — | 7762b8b (foto real de un ASK 21) |
| cap03 | `09-cap03-carta-enaire-ama.png` | TEC-03 | Sustituir (marcar `.corregir` en fase 2): recorte oficial real de carta VFR `1:500.000` de ENAIRE (hoja `LE2` o `LE4`, citando edición/AIRAC) con AMA en superíndice; valorar segundo recorte de barra de escala o ajustar `cap03:32` | 7762b8b | 868fa05 (recorte LE2 2025) |
| cap04 | `09-cap04-computador-cara-viento.png` | TEC-04 | Rehacer en `tools/figuras/09_navegacion.py:200-263` (marcar `.corregir` en fase 2): regleta deslizante rectangular con arcos de velocidad casi paralelos y líneas radiales de deriva (`5º, 10º, 15º`), coherente con `cap04:171-175` y `@fig-09-cap04-triangulo-velocidades` | — | 7762b8b |
| cap04 | `09-cap04-regla-1-en-60.png` | COH-02 | Regenerar en `tools/figuras/09_navegacion.py`: voltear desvío hacia la derecha para casar con Ejercicio 4.5 y separar `desvío 2 NM` de la línea verde | — | 7762b8b |
| cap05 | `09-cap05-cono-de-alcance.png` | TEC-05 | Rehacer en `tools/figuras/09_navegacion.py:400-407` (marcar `.corregir` en fase 2): círculo exacto de radio `30 km` centrado en `(+10, 0)` (corte en `−20` / `+40 km` y `28,3 km` a `90º`) en lugar de la limaçon | — | 70357f6 |
| cap05 | `09-cap05-triangulacion.png` | COH-02 | Regenerar en `tools/figuras/09_navegacion.py`: desplazar los textos `corte casi perpendicular` y `posición fiable` para que no los atraviese la línea del río | — | 70357f6, a05cbad |

**Nota sobre el resto de figuras:** las 14 llevan ya `fig-alt` (70357f6). La cita de la ATC se quitó de
`cap07:19` y el pie dice ahora que la torre de Fuentemilanos no hace controlado el aeródromo.

## Preguntas abiertas

| Pregunta | A quién | Hallazgo | Respuesta |
| --- | --- | --- | --- |
| Fraseología recomendada para planeador VFR ante incertidumbre de posición (`cap05:176`, `cap05.yml:102`): confirmar la llamada más adecuada en España (distinguiendo contacto con `Madrid/Barcelona/Sevilla Información` —FIS— frente a una dependencia con vigilancia radar, y cuándo conviene encabezar con `PAN PAN`), conforme a la *Guía de Fraseología* de AESA (`A-ASA-FRAS-01`) y coherente con el Libro 4 | `FI(S)` / `FE(S)` o controlador ATS | PED-02 | |
