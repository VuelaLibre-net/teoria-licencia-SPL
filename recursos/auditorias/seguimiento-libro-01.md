# Seguimiento de la auditoría del libro 01

Estado de cada hallazgo de `informe-auditoria-libro-01-derecho-aereo-2026-12-11.md`. El informe no
se toca: es el registro de lo que se encontró. Aquí se anota qué se ha hecho con cada hallazgo. El
seguimiento de la ronda anterior (octubre de 2026) queda archivado en
`seguimiento-libro-01-2026-10-01.md`.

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
| 4 | Derivados en otros libros (07 y 09) y texto común a los nueve (`bibliografia.qmd` y `reconocimientos.qmd`) |
| 5 | Bajas |
| 6 | Edición inglesa (skill `traduccion-spl`) |
| 7 | Fichas de figuras en `prompts/`, banco de examen (`examenes/`) y preguntas a expertos |

**Reglas de todas las fases:**

- Cada cambio de contenido lleva su línea en `[En curso]` de `CHANGELOG-01.md` (y del libro afectado
  en fase 4), sin subir la versión.
- Los `id` de Anki nunca se renombran. Una tarjeta que enseña algo falso se reescribe, no se borra.
- El banco de examen (`examenes/`, repositorio local aparte; nunca se sube a remoto) sale sólo de
  los post-it. Si cambia un post-it, se revisan sus preguntas y se regenera el JSON web.
- Las figuras las rehace Ramón (o se regeneran por código en `tools/figuras/`). Mientras, llevan la
  clase `.corregir`, la marca «EN REVISIÓN» y, al final del pie, *(CORREGIR: …)* (ver
  `GUIA_ILUSTRACIONES.md`).
- En lo que «requiere experto» se aplica sólo la parte verificada en el informe, y el resto queda
  abajo como pregunta abierta.
- Los preliminares comunes y la bibliografía común se editan en el libro 01 y se propagan a los
  otros ocho libros (idénticos byte a byte, salvo `epigrafe.qmd`).
- Cada fase se verifica compilando los libros tocados, con `make anki`, con los guardianes
  `.github/comprobar-*.py` y regenerando el espejo indexable con `make espejo`.

## Altas

| ID | Hallazgo | Fase | Estado | Commit | Nota |
| --- | --- | --- | --- | --- | --- |
| NOR-01 | Prórroga del ARC (`cap02`): omisión de mantenimiento en organización aprobada (`ML.A.902 b) 2)`) | 2 | aplicado | `7ee3ea1` / `2419590` | Aplicado en `cap02`, `01-cap02-ciclo-arc.png` (ES/EN, `tools/figuras/01_derecho_aereo.py`) y `en/cap02` |
| NOR-02 | Recencia «5-15-2» (`cap04`): omisión de «solo bajo supervisión de un FI(S)» y `FE(S)` sólo en el resumen | 2 | aplicado | `7ee3ea1` / `2419590` | Aplicado en `cap04`, `cap04.yml` (ES/EN), `en/cap04` y `examenes/` |
| NOR-03 | Umbral VMC de 8 km mal acotado en `cap06`, figura y Anki («Hasta FL 100» / «Por encima de FL 100») | 2 | aplicado | `7ee3ea1` / `2419590` | Aplicado en `cap06`, `01-cap06-minimos-vmc.png` (ES/EN), `cap06.yml` (ES/EN), `en/cap06` y `examenes/` |
| SYL-01 | Omisión del Nivel de Transición (TL) y la Capa de Transición en `cap06` | 2 | aplicado | `7ee3ea1` / `2419590` | Aplicado en `cap06`, `glosario.qmd`, `cap06.yml` (ES/EN), `en/cap06` y `examenes/` |
| SYL-02 | Ausencia de los volúmenes estructurales del espacio aéreo (FIR/UIR, CTR, TMA, CTA, AWY, ATZ) en `cap07` | 2 | parcial | `7ee3ea1` / `2419590` | Texto, post-it, glosario (`UIR`), `cap07.yml`, `en/cap07` y `examenes/` aplicados; `01-cap07-clases-espacio-aereo.jpg` marcada `.corregir` (Lote 1 `#90`) |
| NOR-04 | `cap07` afirma «por encima de FL195 todo es clase C» sin advertir la prohibición general de VFR | 2 | aplicado | `7ee3ea1` / `2419590` | Aplicado en `cap07`, `cap07.yml` (ES/EN) y `en/cap07` |
| COH-01 | Contradicción frontal entre Libro 01 (`cap07`) y Libro 09 (`cap07`) sobre el transpondedor | 2 / 4 | parcial | `7ee3ea1` / `2419590` | Fase 2 aplicada (`cap07`, `cap07.yml` ES/EN, `en/cap07`); fase 4 (`09/cap07`) queda en la issue transversal `#89` |
| PED-01 | `cap10` y `01-cap10-circuito-transito.jpg` simplifican el tramo final a «con frenos fuera» | 2 | parcial | `7ee3ea1` / `2419590` | Texto corregido en ES y EN; `01-cap10-circuito-transito.jpg` marcada `.corregir` con ficha actualizada (Lote 1 `#90`) |
| COH-02 | El mazo Anki `cap10.yml` omite por completo los campos externos y las tomas fuera de campo | 2 | aplicado | `7ee3ea1` / `2419590` | Añadidas 2 tarjetas nuevas y depurada `area-de-senales` en ES y EN conservando todos los `id` |
| NOR-05 | `cap12` encuadra una obligación legal vinculante (`SFCL.045`) como «buena práctica» y omite los datos del libro de vuelo | 2 | aplicado | `7ee3ea1` / `2419590` | Aplicado en `cap12` y `en/cap12` |
| COH-03 | `cap12` (post-it y Anki) vuelve a meter las mercancías peligrosas dentro de *security* | 2 | aplicado | `7ee3ea1` / `2419590` | Separadas en post-it, `cap12.yml` (ES/EN), `en/cap12` y `examenes/` |
| NOR-06 | `cap13` excluye «el revestimiento» de la definición de accidente sin el matiz de daños menores (composite) | 2 | aplicado | `7ee3ea1` / `2419590` | Aplicado en `cap13`, `cap13.yml` (ES/EN) y `en/cap13` |

## Medias

| ID | Hallazgo | Fase | Estado | Commit | Nota |
| --- | --- | --- | --- | --- | --- |
| SYL-03 | Huecos de cobertura examinable del syllabus en `cap01`, `cap02`, `cap03`, `cap04`, `cap05`, `cap06`, `cap08`, `cap09` y `cap14` | 3 | aplicado | `7ee3ea1` / `2419590` | Aplicadas las 9 píldoras en ES, EN, glosario y Anki |
| PED-02 | Figuras con defectos conceptuales, gráficos o terminológicos (`cap01`, `cap03`, `cap05`, `cap07`, `cap09`, `cap11`) | 3 | parcial | `7ee3ea1` / `2419590` | `01-cap01-estructura-normativa-easa.png` corregida por código (ES/EN); las 7 manuales marcadas `.corregir` (ES/EN) con fichas completas en `prompts/` |
| NOR-07 | Matices normativos verificados en `cap02`, `cap04`, `cap05`, `cap07`, `cap10` y `cap14` | 3 | aplicado | `7ee3ea1` / `2419590` | Aplicados los 6 bloques en ES, EN y `cap10.yml` |
| ED-01 | Tres figuras nuevas sin ninguna cita `@fig-` en el texto y tablas sin `{#tbl-...}` | 3 | aplicado | `7ee3ea1` / `2419590` | Citadas `@fig-01-cap10-manga-viento` (reubicada), `@fig-01-cap13-flujo-notificacion` y `@fig-01-cap14-infracciones`; añadidas `{#tbl-...}` y `@tbl-` en `cap07`, `cap10` y `cap11` (ES y EN) |
| COH-04 | Desajustes internos en glosario, aperturas, resúmenes, Anki y remisión al Libro 07 | 3 / 4 | parcial | `7ee3ea1` / `2419590` | Fase 3 aplicada (glosario ampliado y depuradas 14 entradas sin uso, aperturas/resúmenes/Anki ES y EN, `examenes/`); derivado `07/cap04` queda en `#89` |
| PED-03 | Oportunidades pedagógicas específicas para pilotos de planeador (`cap06`, `cap07`, `cap11`, `cap12`) | 3 | aplicado | `7ee3ea1` / `2419590` | Aplicados los 4 bloques (incluyendo micro-casos en `cap06` y `cap07`) en ES y EN |

## Bajas

| ID | Hallazgo | Fase | Estado | Commit | Nota |
| --- | --- | --- | --- | --- | --- |
| ED-02a | Carácter invisible `U+200B` tras puntos suspensivos | 5 | aplicado | `7ee3ea1` / `2419590` | Eliminados todos los `U+200B` en el libro 01 |
| ED-02b | Alternancia `transponder` / `transpondedor` | 5 | aplicado | `7ee3ea1` / `2419590` | Unificado a `transpondedor` en `cap07` |
| ED-02c | Símbolo ordinal `º` en lugar de grado `°` | 5 | aplicado | `7ee3ea1` / `2419590` | Sustituido por `°` en `cap10` y `cap06.yml` |
| ED-02d | Punto decimal anglosajón `121.5 MHz` | 5 | aplicado | `7ee3ea1` / `2419590` | Unificado a `121,5 MHz` en `cap11` |
| ED-02e | Prefijos con guion (`pre-vuelo`, `pre-aterrizaje`) | 5 | aplicado | `7ee3ea1` / `2419590` | Soldados a `prevuelo` / `preaterrizaje` en `cap02`, `cap06`, `cap10` y `cap12` |
| ED-02f | Estilo y citas menores (`IRs`, `CS-22`, `923/2012`, `Mnemotécnico`, `p. ej.`, `solo`/`sólo`) | 5 | aplicado | `7ee3ea1` / `2419590` | Ajustado en `cap01`, `cap03`, `cap13` y `cap14` (más pasada de notas al pie normativas y prosa) |
| ED-02g | Pies de figura sin punto final, espacio en `(A,C,D,E,G)` y equivalencias en pies | 5 | aplicado | `7ee3ea1` / `2419590` | Homogeneizados pies en `cap03`, `cap05`, `cap07`, `cap09`, `cap11` y equivalencias `(1.000 ft)` / `(500 ft)` en `cap05` |
| ED-02h | Doble dos puntos en `cap08`, cabecera de `cap14` y recuadro `Airmanship` en `cap14:30` | 5 | parcial | `7ee3ea1` / `2419590` | `01-cap14-escala-infracciones.png` regenerada por código (ES/EN) y recuadro `cap14:30` pasado a prosa; `01-cap08-dependencias-atc.jpg` marcada `.corregir` (Lote 2) |
| ED-02i | Título de apéndice syllabus, normas faltantes en bibliografía común y sigla `FES(A)` | 5 / 4 | parcial | `7ee3ea1` / `2419590` | Título de apéndice unificado (`— Derecho aéreo`); bibliografía común y `reconocimientos.qmd` quedan en Fase 4 `#89` |
| ED-02j | Afinaciones menores en mazos Anki | 5 | aplicado | `7ee3ea1` / `2419590` | Refinados `cap01.yml`–`cap13.yml` en ES y EN conservando todos los `id` |

## Derivados en otros libros y texto común

| Ubicación | Hallazgo | Asunto | Fase | Estado | Commit |
| --- | --- | --- | --- | --- | --- |
| `09-navegacion/cap07-uso-de-ats.qmd:44, 95` | `COH-01` | Alinear obligatoriedad de transpondedor con AIP `ENR 1.6` y Libro 01; retirar remisión a columna inexistente en la tabla del Libro 01 | 4 | pendiente | |
| `07-planificacion-rendimiento/cap04-plan-de-vuelo-icao.qmd:47` | `COH-04` | Corregir la denominación `FIC` para Madrid y Barcelona Información (en Península el FIS en ruta lo presta el ACC; sólo Canarias tiene FIC según AIP `GEN 3.3`) | 4 | pendiente | |
| `bibliografia.qmd` (los 9 libros; editar en libro 01 y propagar) | `ED-02i` | Añadir el Reglamento (UE) n.º 748/2012 (Parte 21) y el Real Decreto 141/2026 | 4 | pendiente | |
| `reconocimientos.qmd:22` (los 9 libros; editar en libro 01 y propagar si procede) | `ED-02i` | Comprobar si `FES(A)` es intencionado o errata de `FE(S)`/`FE(A)` y actualizar en los nueve libros si corresponde | 4 | aplicado | `036b85f` (rama `correccion-02-dic26`) |

## Banco de examen

Las correcciones de `examenes/` van en su propia rama local y **nunca se suben a remoto**. El
informe no audita directamente `examenes/`, pero varios hallazgos modifican post-it amarillos de los
que dependen las lecciones y el examen general; al aplicarlos hay que revisar preguntas,
fundamentos y regenerar el JSON web (`make check` y `make lecciones-check`).

| Fase | Commit en `examenes/` | Revisión prevista |
| --- | --- | --- |
| 2 | `4002a6d` (rama local `auditoria-01`) | Revisar citas y preguntas afectadas por los cambios de post-it de `cap04` (`NOR-02`), `cap06` (`NOR-03`, `SYL-01`), `cap07` (`SYL-02`) y `cap12` (`COH-03`) |
| 3 | `4002a6d` (rama local `auditoria-01`) | Revisar citas y preguntas afectadas por los cambios de post-it de `cap05`, `cap07`, `cap11` y `cap13` (`COH-04`) |
| 4 | | Comprobar si `09/cap07` (`COH-01`) o `07/cap04` (`COH-04`) afectan a preguntas del banco de los libros 09 y 07 |

## Edición inglesa

Estado: `aplicado` en `2419590` (`origen-commit: 7ee3ea1` en los catorce capítulos, el glosario y el apéndice; los derivados transversales de otros libros quedan en Fase 4 `#89`).

- **Capítulos y anexos de `en/01-air-law-atc/`:** portar los cambios de las fases 2, 3 y 5 en
  `cap01`–`cap14` (en particular `cap02:36` `NOR-01`, `cap04` `NOR-02`, `cap06:32, 34, 102` `NOR-03`
  y `SYL-01`, `cap07:45` `NOR-04` y `SYL-02`, `cap10` `PED-01`, `cap12:37` `NOR-05` y `COH-03`,
  `cap13` `NOR-06`, además de `SYL-03`, `NOR-07`, `ED-01`, `COH-04`, `PED-03` y `ED-02`),
  `glossary.qmd`, `bibliography.qmd` y `appendix-official-easa-syllabus-air-law.qmd`.
- **Mazos Anki ingleses (`tools/anki/mazos/en/01-air-law-atc/`):** propagar las correcciones y
  tarjetas nuevas de `cap01.yml`–`cap13.yml` (destacando `cap04`, `cap06`, `cap07`, `cap10` y
  `cap12`) conservando los `id`.
- **Figuras en `en/01-air-law-atc/imagenes/`:** actualizar las figuras regeneradas por código o
  rehechas en las fases 2, 3 y 7 (y usar «IN REVIEW» / *(FIX: …)* mientras lleven `.corregir`).
- **Derivados en otros libros ingleses:** `en/09-navigation/cap07-use-of-ats.qmd` (`COH-01`),
  `en/07-flight-performance-planning/cap04-icao-flight-plan.qmd` (`COH-04`), y las bibliografías y
  reconocimientos comunes de los libros ingleses (`ED-02i`).
- **Terminología:** incorporar a `en/terminologia.yml` los términos nuevos (`TL`, `Transition Layer`,
  `PLB`, `ARCC`, `UIR`, `AUP`/`UUP`, etc.) como `propuesta` para revisión humana.

## Figuras a corregir o revisar

Cada figura con defecto grave lleva la clase `.corregir`, la marca «EN REVISIÓN» y, al final del
pie, *(CORREGIR: …)* (ver `GUIA_ILUSTRACIONES.md`); las generadas por código se actualizan en
`tools/figuras/01_derecho_aereo.py`.

| Capítulo | Figura | Hallazgo | Acción prevista | Marcada en | Sustituida en |
| --- | --- | --- | --- | --- | --- |
| cap02 | `01-cap02-ciclo-arc.png` | `NOR-01` | Ajuste puntual por código (`tools/figuras/01_derecho_aereo.py`): añadir la 2.ª condición de prórroga (`ML.A.902 b) 2)`, mantenimiento en organización aprobada Parte 145 o CAO) | — | `7ee3ea1` / `2419590` |
| cap06 | `01-cap06-minimos-vmc.png` | `NOR-03` | Ajuste puntual por código (`tools/figuras/01_derecho_aereo.py`): cambiar frontera a «Por debajo de / A y por encima de 10.000 ft AMSL (FL 100)» | — | `7ee3ea1` / `2419590` |
| cap10 | `01-cap10-circuito-transito.jpg` | `PED-01`, `ED-02e` | Rehacer o editar (prioritaria): cambiar `Final: frenos fuera` por «Final: senda controlada con frenos», soldar `preaterrizaje` y retirar flecha `N` innecesaria | `7ee3ea1` / `2419590` | |
| cap07 | `01-cap07-clases-espacio-aereo.jpg` | `PED-02`, `SYL-02` | Rehacer (prioritaria): sustituir la pirámide por corte vertical real SFC–FL195+ con CTR, TMA, AWY, Clase G, separación C vs. D y planeadores | `7ee3ea1` / `2419590` | |
| cap05 | `01-cap05-alturas-minimas.jpg` | `PED-02` | Rehacer (prioritaria): dibujar el planeador en barlovento paralelo a la cresta (no cuesta arriba con viento en cola) y acotar `150 m (500 ft)` desde la copa del árbol | `7ee3ea1` / `2419590` | |
| cap01 | `01-cap01-estructura-normativa-easa.png` | `PED-02` | Ajuste puntual por código (`tools/figuras/01_derecho_aereo.py`): añadir «Mayor / Menor» en flecha `Fuerza legal` y pulir rótulo `otra cosa: certificación` | — | `7ee3ea1` / `2419590` |
| cap01 | `01-cap01-libertades-chicago.jpg` | `PED-02` | Rehacer (secundaria): viñeta 1 cruzando el país extranjero hacia un tercero; viñeta 2 con fronteras y país extranjero visibles | `7ee3ea1` / `2419590` | |
| cap03 | `01-cap03-ubicacion-matricula.jpg` | `PED-02` | Ajuste secundario de rótulos: `NACIONALIDAD` al prefijo `EC` (no a la bandera) y sustituir `CÓDIGO DE COMPETENCIA` por «indicativo de competición» bien definido (y *winglet* simétrico opcional) | `7ee3ea1` / `2419590` | |
| cap09 | `01-cap09-estructura-aip.jpg` | `PED-02` | Rehacer (secundaria): eliminar triple `GEN - General` (usar `Generalidades`) y retirar flecha bidireccional `FLUJO DE INFORMACIÓN` | `7ee3ea1` / `2419590` | |
| cap11 | `01-cap11-actuacion-accidente.jpg` | `PED-02` | Rehacer (secundaria): sustituir el avión comercial con sirena por un planeador y rotular correctamente PLB frente a ELT | `7ee3ea1` / `2419590` | |
| cap11 | `01-cap11-senales-socorro.jpg` | `PED-02` | Rehacer (secundaria): añadir la 5.ª señal (`→`) y corregir el subtítulo «Vistas desde el planeador» | `7ee3ea1` / `2419590` | |
| cap08 | `01-cap08-dependencias-atc.jpg` | `ED-02h` | Retoque menor (al editar): eliminar doble dos puntos en el panel inferior TWR | `7ee3ea1` / `2419590` | |
| cap14 | `01-cap14-escala-infracciones.png` | `ED-02h` | Retoque menor por código (`tools/figuras/01_derecho_aereo.py`): desambiguar la cabecera («Incumples alguna obligación de seguridad…») | — | `7ee3ea1` / `2419590` |

> **Figuras sin cambios en la imagen (sólo cita `@fig-` o ajuste de pie en el `.qmd`):**
> `01-cap10-manga-viento.png`, `01-cap13-flujo-notificacion.png` y
> `01-cap14-escala-infracciones.png` requieren añadir su cita `@fig-` (`ED-01`);
> `01-cap03-placa-ignifuga.jpg`, `01-cap05-preferencias-paso-ladera.jpeg`,
> `01-cap07-zonas-prd.png` (colores rojo/magenta y lectura `techo / suelo`, `PED-03`) y
> `01-cap10-senales-aerodromo.png` (señales fuera del área de señales, `NOR-07`) sólo requieren
> ajustar el pie (`ED-02g`). `01-cap12-mercancias-peligrosas.jpg` sólo tiene retoques estéticos
> opcionales (subrayado 6/9 y margen en Clases 3 y 9).

## Preguntas abiertas

| Pregunta | A quién | Hallazgo | Respuesta |
| --- | --- | --- | --- |
| ¿Hay exenciones de la DGAC al transpondedor a FL145 para planeadores? | AESA o DGAC | `NOR-07 (oct. 2026)` | |
| ¿Qué artículos entran en la excepción de `SAO.GEN.150 b)`? | AESA o EASA | `NOR-16 (oct. 2026)` | |
| Régimen del despegue ocasional tras una toma fuera de campo; precepto legal exacto del consentimiento del propietario | jurista, AESA o RFAE | `NOR-13 (oct. 2026)` | |
| ¿La Ley 2/2024, art. 9.1 c), obliga a notificar a la Autoridad los incidentes no graves? | jurista | `NOR-05 (oct. 2026)` | |
| ¿Un titular de SPL que vuela con remuneración queda en el art. 55.2 de la LSA? | jurista | `NOR-06 (oct. 2026)` | |
| ¿Puede la Guardia Civil exigir la licencia aeronáutica? | jurista | `NOR-03 (oct. 2026)` | |
| Artículo del Código Penal aplicable a la falsificación de licencias | jurista | `NOR-06 (oct. 2026)` | |
| Redacción sobre cobertura de seguro y ARC caducado | corredor de seguros o jurista | `NOR-14 (oct. 2026)` | |
| Validación de la redacción de `SFCL.155` (métodos de lanzamiento) | FI(S) | `SYL-01 (oct. 2026)` | |
| Altura orientativa de inicio del tramo base (150 m) | FI(S) | `COH-03 (oct. 2026)` | |
| «Convención universal» de la ladera (falta fuente BGA, FFVP o DAeC) | FI(S) | `oct. 2026` | |
| Estadística «la mayoría de colisiones ocurren en días claros» | FI(S) | `oct. 2026` | |
| Armonización de umbrales fisiológicos de hipoxia/oxígeno entre los libros 01 y 02 | médico aeronáutico | `COH-09 (oct. 2026)` | |
| Respaldo documental de la fórmula «Validación por AESA» (`licencia.qmd`) | editor | `NOR-19 (oct. 2026)` | |
| Sigla oficial de la nueva Autoridad de investigación (confirmado que el art. 1 del RD 141/2026 no define sigla; vigilar si adopta acrónimo oficial) | editor | `NOR-04 (oct. 2026)` | |
| Dimensión mínima de 2,5 m de las señales tierra-aire en el texto original del Anexo 12 OACI | consulta del Anexo 12 | `PED-13 (oct. 2026)` | |
| ¿La sigla `FES(A)` en `reconocimientos.qmd:22` es intencionada o errata de `FE(S)`/`FE(A)`? | editor | `ED-02i` | Errata: es `FE(S)` (Ramón, 13 dic 2026). Corregida en `036b85f`. |
| Seguimiento de la sustitución reglamentaria del Reglamento (CE) n.º 2150/2005 (FUA) tras el despliegue del Reglamento (UE) 2024/2803 (SES2+) | consulta normativa / editor | `informe dic. 2026` | |
