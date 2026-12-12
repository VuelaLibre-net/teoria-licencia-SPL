# Seguimiento de la auditoría del libro 06

Estado de cada hallazgo de `informe-auditoria-libro-06-procedimientos-operativos-2026-12-11.md`. El
informe no se toca: es el registro de lo que se encontró. Aquí se anota qué se ha hecho con cada hallazgo.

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
| 2 | Altas (`NOR-01`, `TEC-01`–`TEC-07`) y marca `.corregir` en las tres figuras graves (`TEC-08`–`TEC-10`). |
| 3 | Medias, capítulo a capítulo, con la introducción, el glosario, el apéndice y la bibliografía (`TEC-11`–`TEC-14`, `COH-01`, `PED-01`, `SYL-01`, `ED-01`). |
| 4 | Derivados en otros libros y texto común a los nueve: libro 08 (`08-aeronave-sistemas/cap13-paracaidas-de-emergencia.qmd:60`, alineación de la altura mínima de abandono tras resolver `TEC-06`) y coordinación con el libro 05 (`cap07:42`) en el uso de aerofrenos (`TEC-05`). |
| 5 | Bajas (`PED-02`, `ED-02`). |
| 6 | Edición inglesa (skill `traduccion-spl`) en `en/06-operational-procedures/`, mazos `tools/anki/mazos/en/06-operational-procedures/` y derivado en `en/08-aircraft-general-knowledge/`. |
| 7 | Fichas de las figuras en `06-procedimientos-operativos/prompts/`, revisión del banco de examen local (`examenes/`) y preguntas abiertas a expertos `FI(S)` / `FE(S)` y especialista en paracaídas de emergencia. |

**Reglas de todas las fases:**

- Cada cambio de contenido lleva su línea en `[En curso]` de `CHANGELOG-06.md`, sin subir la versión (separando cambios de contenido de *Maqueta y producción* cuando corresponda).
- Los `id` de Anki nunca se renombran. Una tarjeta que enseña algo falso se reescribe, no se borra (cautela además con el `titulo` del mazo `cap05.yml` por `id_estable`).
- El banco de examen (`examenes/`, repositorio local aparte y nunca a remoto) sale sólo de los post-it. Si cambia un post-it, se revisan sus preguntas en una rama local de `examenes/` y se regenera con `make web-json` (guardianes: `make check` y `make lecciones-check`).
- Las figuras las rehace Ramón (o por código con scripts en `tools/figuras/`). Mientras, llevan la clase `.corregir`, la marca «EN REVISIÓN» y, al final del pie, *(CORREGIR: …)* (ver `GUIA_ILUSTRACIONES.md`).
- En lo que «requiere experto» se aplica sólo la parte verificada en el informe, y el resto queda abajo como pregunta abierta.
- Los preliminares y la bibliografía comunes a los nueve libros se editan en `01-derecho-aereo-atc/` y se propagan a los otros ocho.
- Cada fase se verifica compilando los libros tocados, pasando `make anki` y los guardianes `.github/comprobar-*.py`, y regenerando el espejo indexable con `make espejo`.

## Altas

| ID | Hallazgo | Fase | Estado | Commit | Nota |
| --- | --- | --- | --- | --- | --- |
| NOR-01 | Imprecisiones normativas sobre Part-SAO/Part-SFCL y documentación obligatoria a bordo y en tierra | 2 | pendiente | | `cap01:17,23-33,85,170` y Anki `cap01.yml:25-33`: Part-SFCL y Part-SAO como Anexos III y II del Reglamento de Ejecución (UE) 2018/1976; añadir plan de vuelo ATS (`SAO.GEN.155(a)(2)`), declaración `SAO.DEC.100`, certificado de ruido (`(c)(4)`), copias/formato electrónico (`AMC1 SAO.GEN.155(b)`, `AMC1 SFCL.045(a)(4)`) y documentos de alumno (`SFCL.045(b)` / `SFCL.125(a)`) en el cuerpo. |
| TEC-03 | Física invertida del cable flojo (*slack line*) en remolque por avión | 2 | pendiente | | `cap02:111`: corregir causa del seno —se afloja cuando el planeador se acerca/acelera respecto al remolcador (no al desacelerar)— alineado con `cap02:115-116`. |
| TEC-01 | Regla de centrado de térmicas invertida en la *Regla de oro* y el resumen post-it | 2 | pendiente | | `cap03:35,111`, Anki `cap03.yml` (`centrado-de-termica`) y `examenes/` (`leccion-03`, `examen-50`): corregir a «abre/aplana el viraje cuando el ascenso mejora y ciérralo cuando empeora» (Reichmann, `cap03:28`) y explicar en `cap03:28` la lectura de `@fig-06-cap03-centrado-termica`. |
| TEC-10 | Figura `06-cap04-resbale-lateral.png` inadecuada (errores en viraje en lugar de resbale de aproximación), huérfana y con corrección arriesgada a baja altura | 2 | pendiente | | `cap04:78-96` y figura `06-cap04-resbale-lateral.png`: marcar con `.corregir` en fase 2 y citar `@fig-06-cap04-resbale-lateral` en `cap04:90-91`; sustituir por esquema de resbale lateral intencionado en aproximación recta. |
| TEC-02 | «La regla de los 3 segundos» infravalora por un factor de 4 el tiempo real de detección y evasión y contradice al Libro 2 y a `FAA AC 90-48E` | 2 | pendiente | | `cap06:9,21-30` y `bibliografia.qmd`: sustituir por los `12,5 segundos` de `FAA AC 90-48E` (`~1.042 m` a `300 km/h` de cierre), remitiendo al Libro 2 `cap02:64`. |
| TEC-09 | Figura `06-cap07-emergencia-altura.jpg` omite el torno, contradice las alturas y procedimientos del texto (aterrizar en cola a `800 ft`) y tiene erratas | 2 | pendiente | | `cap02:208`, `cap07:34,43,45` y figura `06-cap07-emergencia-altura.jpg`: marcar con `.corregir` en fase 2; rehacer en metros AGL cubriendo torno y remolque, corregir Panel 4 a circuito de cara al viento y quitar tilde errónea en «Aterríce». |
| TEC-05 | Prescripción incondicional de abrir aerofrenos en *flutter* sin advertir límites de velocidad ni caída del factor límite a `+3,5 g` (`CS 22.345(a)`) | 2 | pendiente | | `cap07:102,164,186`, Anki `cap07.yml` y `examenes/` (`leccion-07:360`, `examen-50`): añadir advertencia confirmada de `+3,5 g` (`CS 22.345(a)`) y límites del AFM; validar redacción operativa con `FI(S)`/`FE(S)` y coordinar con Libro 5 `cap07:42`. |
| TEC-04 | Explicación incompleta y parcialmente errónea del bloqueo de Pitot y omisión del riesgo mortal de sobreindicación en bloqueo de toma estática | 2 | pendiente | | `cap07:109-114,187` y Anki `cap07.yml`: diferenciar Pitot obstruido con drenaje libre (cae a cero) vs. Pitot + drenaje obstruidos (actúa como altímetro, sin «de forma invertida»), y explicitar que en bloqueo estático el anemómetro marca más velocidad de la real al descender (riesgo de pérdida en final). |
| TEC-08 | Figura del lastre asimétrico (`06-cap07-lastre-asimetrico.png`) físicamente invertida | 2 | pendiente | | `cap07:144-146` y figura `06-cap07-lastre-asimetrico.png`: marcar con `.corregir` en fase 2; rehacer con el ala izquierda cargada caída, alerón izquierdo deflectado abajo y alerón derecho ligero deflectado arriba. |
| TEC-06 | Aritmética imposible en la altura mínima de abandono (`150 m`) y orden de contar 3 segundos sin excepción a baja altura | 2 / 4 | pendiente | | `cap08:10,28-34,47,108-109`, Anki `cap08.yml:22-37` y `examenes/` (`leccion-08`): distinguir altura mínima de apertura (`~100–150 m` fuera) vs. altura mínima para iniciar abandono (`~250–300 m` AGL), cuadrar la suma y excluir la cuenta de 3 s a baja altura; alinear Libro 8 `cap13:60` (fase 4). |
| TEC-07 | Instrucción categórica de saltar «hacia el lado interior de la rotación» en barrena y cinemática genérica de cúpula | 2 | pendiente | | `cap08:44,46,109`, Anki `cap08.yml:34` y `examenes/` (`leccion-08`): requiere validación de `FI(S)`/`FE(S)` y especialista en paracaídas de emergencia sobre el lado de salto en barrena y la remisión al AFM para el desprendimiento de cúpula. |

## Medias

| ID | Hallazgo | Fase | Estado | Commit | Nota |
| --- | --- | --- | --- | --- | --- |
| TEC-11 | Confusión entre FLARM clásico y PowerFLARM respecto a detección de ADS-B Out, Modo S y FANET | 3 | pendiente | | `cap06:45-46`: diferenciar FLARM clásico (`1–3 km`, sin ADS-B/Modo S) de PowerFLARM (`1090ES ADS-B`, Modo S/C no direccional, `> 10 km`), aclarar `FANET+`/FLARM en parapentes y actualización de base de datos de obstáculos. |
| TEC-12 | Fórmula ambigua del incremento por rachas en aproximación y salida confusa del resbale lateral | 3 | pendiente | | `cap04:54,93,131,133` y Anki `cap04.yml:52-56,93-95`: definir factor de racha (`racha − viento sostenido`) con ejemplo numérico sin doble conteo y corregir salida del resbale (actitud de morro baja, nivelar alas y liberar pedal simultáneamente). |
| TEC-13 | Umbrales y alabeos asimétricos de retorno en rotura de cable (`150 m` / `30°` en torno frente a `70 m` / `45°` en remolque) | 3 | pendiente | | `cap02:208`, `cap07:36-43,52,153,176-184`, Anki `cap07.yml:22-37` y `examenes/` (`leccion-07`): unificar conversión `150 m ≈ 490 ft` / `500 ft`; validar con `FI(S)`/`FE(S)` la cota de `70 m` y los alabeos (`30°` vs. `45°`). |
| TEC-14 | Siete imprecisiones técnicas localizadas en `cap03`, `cap05`, `cap06`, `cap07` y `cap08` | 3 | pendiente | | `cap03:4,40,44-48,105` (térmica convectiva, definición de MacCready + energía total + nudos en foto, matiz de aterrizaje con lastre), `cap05:49-50,81,121` (orientación al viento en tierra; validar barbecho vs. rastrojo con `FI(S)`), `cap06:83,112,116,148` (estela desde rotación en toda aeronave, «sin deriva lateral», *wing-low*), `cap07:73-79` (no retraer motor en llamas, cerrar combustible) y `cap08:61,69,110` (`1,3–2,5 m`, campanas direccionales vs. simétricas). |
| COH-01 | Contradicciones entre cuerpo, resúmenes post-it, tabla resumen y mazos Anki (incluida regresión de IMSAFE) | 3 | pendiente | | `cap01:172` y `cap01.yml:52` («Un solo punto desfavorable»); `cap02:84,219` y `cap02.yml:65` (suelta desde remolcador y «bajo y a la izquierda»); `cap07:163` («alabeo con timón (efecto diedro)»); completar 4 omisiones en `cap02.yml`, `cap04.yml`, `cap06:148` y `cap06.yml` (incl. `3 diámetros de rotor` y alerón al viento) sin renombrar `id`. |
| PED-01 | Defectos pedagógicos y de desajuste texto–imagen en otras 6 figuras del libro | 3 | pendiente | | Marcar con `.corregir` en fase 3 las 6 figuras de `cap02`, `cap04`, `cap06` y `cap08` que requieren edición/sustitución (`fusibles-tost`, `circuito-estandar`, `pio-cabeceo`, `viento-cruzado`, `secuencia-salto`, `paracaidas`) y describir *low tow* en `cap02:73-74` para `06-cap02-aerotow-posicion.jpg`. |
| SYL-01 | Lagunas parciales del syllabus (`AMC1 SFCL.130`), promesa incumplida en la introducción (fallo de tren) y duplicación `cap03`/`cap06` | 3 | pendiente | | Añadir subapartado de fallo del tren de aterrizaje en `cap07` (prometido en `introduccion.qmd:7`), sentido de giro en térmica y alcance `SERA.3210(c)(3)(i)` en `cap03`/`cap06` (eliminando duplicación literal de ladera), `SAO.OP.135/140/145`, `SFCL.155` (o remisión al Libro 1), fases del torno y señal del remolcador que no puede soltar, `SAO.IDE.125`, tráfico mixto y vuelo en nube (`SFCL.215`, `SAO.IDE.105(b)`). |
| ED-01 | Defectos estructurales de maqueta (`index.typ`), figuras huérfanas, pies de tabla perdidos, listas aplanadas y renderizado roto en Anki | 3 | pendiente | | Añadir `{#tbl-…}` y `@tbl-` a las 3 tablas (`cap02:190`, `cap05:57`, `cap07:168`); citar con `@fig-` las 5 figuras huérfanas; sangrar subviñetas en `cap07:36-43,109-114`; corregir formato en `cap01.yml:59-63`, `cap02.yml:16-21`, `cap04.yml:56`, `cap08.yml:32-36` (valorar `cap05.yml:10` sin romper `id_estable`); añadir `FAA AC 90-48E`, `AC 90-23G`, `FAA-H-8083-25C` y DG Flugzeugbau a `bibliografia.qmd`. |

## Bajas

| ID | Hallazgo | Fase | Estado | Commit | Nota |
| --- | --- | --- | --- | --- | --- |
| PED-02 | Oportunidades didácticas de práctica cuantitativa y precisión en `CB-SIFT-CBE` | 5 | pendiente | | `cap01:142` (cambiar «adaptada al español» por «por sus siglas en inglés») y valorar 2–3 microejemplos resueltos breves en `cap04:50-55` (viento/rachas), `cap05:39` (regla `1:10`) y `cap06:21` (cierre `12,5 s`). |
| ED-02 | Detalles menores de ortotipografía, unidades, accesibilidad (`fig-alt`), apéndice de syllabus y glosario | 5 | pendiente | | Añadir `fig-alt` a las 20 figuras; erratas (`cap01:138` «planeador»/`ASK 21`, `cap02:19` «vehículo», `cap06:34` `99,9 %`, `cap07:117` «la pérdida», `cap07:42-43` redondeo `150 m`, `cap08:37` `3–4 g`); aclarar «nube rodillo» en `cap03:86`; cambiar `º` → `°` en `cap02.yml` y `cap07.yml`; añadir «o automático mediante cinta estática» en `glosario.qmd:72`; título con raya y formato de examen (`10 preguntas, 20 min`, `AMC1 SFCL.135(c)`) en `apendice-syllabus`. |

## Derivados en otros libros y texto común

| Ubicación | Hallazgo | Asunto | Fase | Estado | Commit |
| --- | --- | --- | --- | --- | --- |
| `08-aeronave-sistemas/cap13-paracaidas-de-emergencia.qmd:60` | TEC-06 | Alinear la mención `Mínimo recomendado: 150 m AGL` en el resumen con la distinción altura de apertura vs. inicio del abandono que se adopte al resolver `TEC-06`. | 4 | pendiente | |

*(El Libro 2 `02-factores-humanos/cap02:64` ya cita correctamente `12,5 segundos` según `FAA AC 90-48E` y no requiere cambio; tampoco las 14 remisiones entrantes desde los libros `01`, `03`, `04`, `05`, `07` y `08`. La coordinación sobre aerofrenos en `05-principios-vuelo/cap07:42` se gestiona en `TEC-09` del seguimiento del libro 05.)*

## Banco de examen

Las correcciones del banco de examen van en una rama local de `examenes/` (repositorio aparte, nunca a
remoto). Cuando cambie un post-it del libro 06, se revisan las preguntas afectadas y se regenera el JSON
web con `make web-json` (verificando con `make check` y `make lecciones-check`).

| Fase | Commit en `examenes/` | Revisión prevista |
| --- | --- | --- |
| 2 / 7 | | `examenes/lecciones/06-procedimientos-leccion-03.md` y `examenes/oficial/06-procedimientos-examen-50.md` (invertir centrado de térmicas, `TEC-01`), `leccion-07.md:55-360` y `examen-50.md` (aerofrenos en *flutter* `TEC-05`, Pitot/estática `TEC-04`, cotas/alabeos `TEC-13`) y `leccion-08.md` (altura mínima de salto y cuenta `1-2-3` `TEC-06`, lado de salto en barrena `TEC-07`). |
| 2 / 3 / 7 | | `examenes/lecciones/06-procedimientos-leccion-01.md`, `02.md`, `04.md`, `05.md`, `06.md` y `examen-50.md`: revisar tras actualizar post-it de documentación/IMSAFE (`NOR-01`, `COH-01`), fallo de suelta (`COH-01`), rachas y salida de resbale (`TEC-12`), regla de `12,5 s` (`TEC-02`) y viento cruzado (`COH-01`, `TEC-14`). |

## Edición inglesa

Pendiente para la **fase 6** (aplicar siguiendo la skill `traduccion-spl`, actualizando `origen-commit` en cada fichero):

- **Libro 06 (`en/06-operational-procedures/`):** portar todos los cambios de las fases 2 a 5 a `introduction.qmd`, `cap01-general-requirements.qmd`, `cap02-launch-methods.qmd`, `cap03-soaring-techniques.qmd`, `cap04-circuits-and-landing.qmd`, `cap05-outlanding.qmd`, `cap06-special-operational-procedures-and-hazards.qmd`, `cap07-emergency-procedures.qmd`, `cap08-emergency-parachute-operation-and-landing.qmd`, `glossary.qmd`, `appendix-easa-syllabus-operational-procedures.qmd`, `bibliography.qmd` y `CHANGELOG-06-en.md`.
- **Mazos Anki ingleses (`tools/anki/mazos/en/06-operational-procedures/`):** sincronizar `cap01.yml`…`cap08.yml` conservando todos los `id` (y corrigiendo también los fallos de formato de `ED-01`).
- **Figuras (`en/06-operational-procedures/imagenes/`):** replicar las marcas `.corregir` (`IN REVIEW` / *(FIX: …)*) y, al entregarlas Ramón, las 9 figuras rehechas, editadas o sustituidas.
- **Derivados en otros libros ingleses:** portar el ajuste de fase 4 a `en/08-aircraft-general-knowledge/cap13-*.qmd`.

## Figuras a corregir o revisar

Cada figura con error técnico o de contenido lleva mientras se rehace la clase `.corregir`, la marca
«EN REVISIÓN» encima y, al final del pie, *(CORREGIR: …)* (en inglés, «IN REVIEW» y *(FIX: …)*). Sus
fichas de rediseño se crearán en `06-procedimientos-operativos/prompts/` en la fase 7.

| Capítulo | Figura | Hallazgo | Acción prevista | Marcada en | Sustituida en |
| --- | --- | --- | --- | --- | --- |
| cap04 | `06-cap04-resbale-lateral.png` | TEC-10, ED-01 | Retirar y sustituir por esquema de resbale lateral intencionado en aproximación (trayectoria sobre eje de pista, morro a sotavento, ala baja al viento, palanca al viento y pedal contrario) y citar `@fig-` en `cap04:90-91`. | | |
| cap07 | `06-cap07-emergencia-altura.jpg` | TEC-09 | Rehacer en metros AGL coherente con `cap07:36-43` (incluyendo torno y remolque aéreo), corregir el Panel 4 a circuito recortado/normal de cara al viento y eliminar la tilde errónea «Aterríce». | | |
| cap07 | `06-cap07-lastre-asimetrico.png` | TEC-08 | Rehacer con el ala izquierda (cargada) claramente caída, alerón izquierdo deflectado hacia abajo y alerón derecho (ala ligera) deflectado hacia arriba (palanca y pedal hacia ala ligera). | | |
| cap02 | `06-cap02-fusibles-tost.png` | PED-01, ED-01 | Recortar al abanico fotográfico de colores (eliminando la tabla duplicada en inglés) o traducir la tabla, y citar con `@fig-06-cap02-fusibles-tost`. | | |
| cap04 | `06-cap04-circuito-estandar.jpg` | PED-01 | Rehacer con planeador y circuito de 4 tramos + referencia de `45°` en giro cola-base (o alinear `cap04:19-26` con la figura). | | |
| cap04 | `06-cap04-pio-cabeceo.png` | PED-01 | Rehacer para ilustrar PIO en recogida/aterrizaje (o reubicar y explicar en el texto que el PIO aparece tanto en despegue prematuro como en aterrizaje). | | |
| cap06 | `06-cap06-viento-cruzado.png` | PED-01 | Editar/rehacer: añadir la fase de alineación antes de la toma (o ajustar el pie), corregir ángulos de corrección (`4°` → `5°`, `6°` → `7°`) y unificar unidades a `km/h` si se redibuja. | | |
| cap08 | `06-cap08-secuencia-salto.jpg` | PED-01 | Editar/rehacer: corregir la errata «liberació de arnés» en panel 2, corregir dirección de salto y flechas de paneles 3–4 y mostrar visualmente el tirón de la anilla D en panel 5. | | |
| cap08 | `06-cap08-paracaidas.jpeg` | PED-01, ED-01 | Sustituir la imagen sin paracaídas por un diagrama rotulado de los 5 puntos de contacto del PLF, reubicar en `cap08:76` y citar con `@fig-`. | | |

*Nota sobre figuras sin cambio de imagen:* `06-cap02-aerotow-posicion.jpg` (`PED-01`, añadir descripción de
*low tow* en `cap02:73-74`), `checklist-prevuelo.png` (`#fig-06-cap01-checklist-prevuelo`, `ED-01`, añadir cita `@fig-`),
`06-cap03-el-anillo-maccready.png` (`ED-01`, `TEC-14`, añadir cita `@fig-` y aclarar que está graduado en
nudos) y `06-cap03-onda-esquema.png` (`ED-02`, añadir «o nube rodillo» en `cap03:86`) no requieren editar
la imagen. Además, `ED-02` pide incorporar el atributo `fig-alt` en las 20 figuras del libro.

## Preguntas abiertas

| Pregunta | A quién | Hallazgo | Respuesta |
| --- | --- | --- | --- |
| En una barrena irrecuperable en planeadores CS-22 modernos (`cap08:46,109`), ¿debe prescribirse salir hacia el exterior de la rotación (a favor de la fuerza centrífuga), hacia el lado más accesible/despejado según geometría y giro, o mantener algún matiz específico? | FI(S) / FE(S) y especialista en paracaídas de emergencia | TEC-07 | |
| En el desprendimiento de cúpula en emergencia (`cap08:44`), ¿se aprueba sustituir la dirección fija de empuje («desde el borde de salida hacia adelante») por la remisión al procedimiento específico del AFM de cada planeador entrenado en tierra? | FI(S) / FE(S) y especialista en paracaídas de emergencia | TEC-07 | |
| Ante un episodio de *flutter* (`cap07:102,164,186`), ¿se aprueba priorizar la reducción suave de velocidad sin sobrecargar en $g$ y subordinar el uso de aerofrenos al límite del AFM y al factor de carga reducido `+3,5 g` (`CS 22.345(a)`)? | FI(S) / FE(S) | TEC-05 | |
| En rotura de cable tras lanzamiento (`cap07:36-43`), ¿conviene mantener `70 m` / `45°` como referencia formativa en remolque por avión junto a `150 m` / `30°` en torno, o elevar la referencia en remolque para alumnos SPL (p. ej. `100 m` / `300 ft`) explicando las condiciones del campo y la diferencia de alabeos? | FI(S) / FE(S) | TEC-13 | |
| En aterrizaje fuera de campo en la península ibérica (`cap05:49-50`), ¿debe figurar el rastrojo segado como primera opción por encima del barbecho (a menudo labrado o blando)? | FI(S) con experiencia en fuera de campo | TEC-14 | |
