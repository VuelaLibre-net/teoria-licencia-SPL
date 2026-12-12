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
| NOR-01 | Prórroga del ARC (`cap02`): omisión de mantenimiento en organización aprobada (`ML.A.902 b) 2)`) | 2 | pendiente | | `cap02:31` y `01-cap02-ciclo-arc.png` (`tools/figuras/01_derecho_aereo.py`): añadir la 2.ª condición acumulativa (Parte 145 o CAO, salvo tareas de piloto-propietario); `en/` en fase 6 |
| NOR-02 | Recencia «5-15-2» (`cap04`): omisión de «solo bajo supervisión de un FI(S)» y `FE(S)` sólo en el resumen | 2 | pendiente | | `cap04:40, 46, 80` (alinear fórmula exacta `SFCL.160 a) 1)` e introducir `FE(S)` en el cuerpo), Anki `cap04.yml:57`, revisar post-it en `examenes/`, `en/` en fase 6 |
| NOR-03 | Umbral VMC de 8 km mal acotado en `cap06`, figura y Anki («Hasta FL 100» / «Por encima de FL 100») | 2 | pendiente | | `cap06:18, 27, 29, 97` (`SERA.5001` Tabla S5-1: ≥ 10.000 ft AMSL, o FL 100 si TA < 10.000 ft), `01-cap06-minimos-vmc.png` (`tools/figuras/01_derecho_aereo.py`), Anki `cap06.yml:19`, `examenes/`, `en/` en fase 6 |
| SYL-01 | Omisión del Nivel de Transición (TL) y la Capa de Transición en `cap06` | 2 | pendiente | | `cap06:37, 54, 64, 99` (ascenso en TA, descenso en TL y Capa de Transición ≥ 1.000 ft), `glosario.qmd` (`TA`, `TL`, `Capa de transición`), Anki `cap06.yml:49-58`, `examenes/`, `en/` en fase 6 |
| SYL-02 | Ausencia de los volúmenes estructurales del espacio aéreo (FIR/UIR, CTR, TMA, CTA, AWY, ATZ) en `cap07` | 2 | pendiente | | Subsección en `cap07:40` (contraste táctico CTR vs. TMA para planeadores), post-it, `glosario.qmd` (`UIR`), Anki `cap07.yml`, integrar al rehacer `01-cap07-clases-espacio-aereo.jpg` (con `PED-02`), `examenes/`, `en/` en fase 6 |
| NOR-04 | `cap07` afirma «por encima de FL195 todo es clase C» sin advertir la prohibición general de VFR | 2 | pendiente | | `cap07:40` y Anki `cap07.yml:35-36`: añadir prohibición VFR sobre FL195 salvo espacio reservado o hasta FL285 con autorización ATS (`SERA.5005 d) 2)`); `en/` en fase 6 |
| COH-01 | Contradicción frontal entre Libro 01 (`cap07`) y Libro 09 (`cap07`) sobre el transpondedor | 2 / 4 | pendiente | | Fase 2: tarjeta nueva en `cap07.yml` y matiz opcional «espacios aéreos delegados» en `01/cap07:37`; fase 4: alinear `09-navegacion/cap07-uso-de-ats.qmd:44, 95` con AIP `ENR 1.6` y Libro 01; `en/` en fase 6 |
| PED-01 | `cap10` y `01-cap10-circuito-transito.jpg` simplifican el tramo final a «con frenos fuera» | 2 | pendiente | | `cap10:25` (controlar la senda modulando frenos en apertura intermedia) y marcar `.corregir` / editar `01-cap10-circuito-transito.jpg` («Final: senda controlada con frenos»); `en/` en fase 6 |
| COH-02 | El mazo Anki `cap10.yml` omite por completo los campos externos y las tomas fuera de campo | 2 | pendiente | | Añadir 2–3 tarjetas nuevas en `cap10.yml` sin renombrar `id` (`SAO.OP.100`, RD 1189/2011 40/año y 15/mes, permiso, `SERA.4020`, Reg. 785/2004) y depurar `area-de-senales`; `en/` en fase 6 |
| NOR-05 | `cap12` encuadra una obligación legal vinculante (`SFCL.045`) como «buena práctica» y omite los datos del libro de vuelo | 2 | pendiente | | `cap12:28, 32`: sacar la documentación fuera de la lista de buenas prácticas e incluir el 4.º requisito (`SFCL.045 a) 4)`, datos suficientes del libro de vuelo); `en/` en fase 6 |
| COH-03 | `cap12` (post-it y Anki) vuelve a meter las mercancías peligrosas dentro de *security* | 2 | pendiente | | Separar *security* y mercancías peligrosas (*safety*, `SAO.GEN.150`) en post-it `cap12:53` y en `cap12.yml:20-28` (`deberes-de-security` + tarjeta nueva artículos prohibidos vs. mercancías peligrosas), revisar `examenes/`, `en/` en fase 6 |
| NOR-06 | `cap13` excluye «el revestimiento» de la definición de accidente sin el matiz de daños menores (composite) | 2 | pendiente | | `cap13:17`: precisar «daños menores en el revestimiento (pequeñas abolladuras o perforaciones)» y avisar sobre rotura/deslaminación en composite monocasco (`Reg. 996/2010 art. 2.1 b)`); `en/` en fase 6 |

## Medias

| ID | Hallazgo | Fase | Estado | Commit | Nota |
| --- | --- | --- | --- | --- | --- |
| SYL-03 | Huecos de cobertura examinable del syllabus en `cap01`, `cap02`, `cap03`, `cap04`, `cap05`, `cap06`, `cap08`, `cap09` y `cap14` | 3 | pendiente | | 9 píldoras breves: Anexos/SARPS/EUROCONTROL/art. 5 (`cap01`); CAMO/CAO/TC/AD/CRS/Anexo 8/Anexo I (`cap02`); combinaciones prohibidas/orientación/art. 18 (`cap03`); requisitos SPL `SFCL.130`/`145`/`050`/`125`/`200–215`/Anexo 1 (`cap04`); térmica en grupo/`SERA.3210 c)`/70°/`SERA.3215`/Sec. 2–3 (`cap05`); VMC CTR/SVFR/`+500 ft`/crucero/E–O (`cap06`); TSA vs. TRA/AUP-UUP/radio FIZ/DETRESFA directa (`cap08`); AIP AMDT/campos D-F-G NOTAM/portales AIS-ICARO-Insignia (`cap09`); AIP `GEN 1.7` (`cap14`); glosario, Anki y `en/` |
| PED-02 | Figuras con defectos conceptuales, gráficos o terminológicos (`cap01`, `cap03`, `cap05`, `cap07`, `cap09`, `cap11`) | 3 | pendiente | | Prioritarias: `01-cap07-clases-espacio-aereo.jpg`, `01-cap05-alturas-minimas.jpg`, `01-cap01-estructura-normativa-easa.png`; secundarias: `01-cap01-libertades-chicago.jpg`, `01-cap03-ubicacion-matricula.jpg`, `01-cap09-estructura-aip.jpg`, `01-cap11-actuacion-accidente.jpg`, `01-cap11-senales-socorro.jpg`. Marcar `.corregir`, fichas en fase 7 y `en/` en fase 6 |
| NOR-07 | Matices normativos verificados en `cap02`, `cap04`, `cap05`, `cap07`, `cap10` y `cap14` | 3 | pendiente | | `SAO.GEN.155 d)`, ruido y `SFCL.045 b)` (`cap02:55-57`); TMG no retráctil, *car launch* y `SFCL.160 e) 2)` (`cap04:18, 57, 65`); excepción emergencia en `SERA.3210 c) 4) iii)` (`cap05:59`); asesoramiento anticolisión Clase D (`cap07:26-33`); panel rojo/SERA 3.2/flecha acodada/`SERA.3225`/toma vs. despegue (`cap10:33-48, 60-63` y `cap10.yml`); AESA supervisa/sanciona, no regula (`cap14:36`); `en/` |
| ED-01 | Tres figuras nuevas sin ninguna cita `@fig-` en el texto y tablas sin `{#tbl-...}` | 3 | pendiente | | Citar `@fig-01-cap10-manga-viento` (reubicarla tras párrafo introductorio), `@fig-01-cap13-flujo-notificacion` y `@fig-01-cap14-infracciones`; añadir `{#tbl-...}` y `@tbl-` a tablas en `cap07:26`, `cap10:48` y `cap11:54`; `en/` |
| COH-04 | Desajustes internos en glosario, aperturas, resúmenes, Anki y remisión al Libro 07 | 3 / 4 | pendiente | | Fase 3: añadir `PLB`, `ARCC`, `ATO`/`DTO`, `AltMoC`, `Transpondedor`, `TA`, `TL`, `UIR`, `AUP` y médico en `LAPL` (`glosario.qmd`, decidir destino de 21 entradas sin uso); alinear `cap05` (dirigibles, tomas fuera de campo), `cap06` (apertura, `SAO.IDE.105` en Anki, aviso `QFE`), `cap07` (P/R/D en post-it), `cap11` (5.ª señal `→`), `cap13` (post-it, Cultura Justa, RD 1088/2020, SNS/ECCAIRS 2, lesión grave); fase 4: corregir `FIC` en `07-planificacion-rendimiento/cap04-plan-de-vuelo-icao.qmd:47`; `examenes/` y `en/` |
| PED-03 | Oportunidades pedagógicas específicas para pilotos de planeador (`cap06`, `cap07`, `cap11`, `cap12`) | 3 | pendiente | | Sustituir ejemplos de motor/aceite y añadir litio/oxígeno/bengalas en `cap12:17, 31, 38`; explicar SAR sin plan de vuelo y FLARM/inReach vs. 406 MHz en `cap11`; enseñar lectura `TECHO / SUELO` y afinar pie rojo/magenta en `cap07:64`; añadir 2–3 micro-casos prácticos en `cap06`–`cap07`; `en/` |

## Bajas

| ID | Hallazgo | Fase | Estado | Commit | Nota |
| --- | --- | --- | --- | --- | --- |
| ED-02a | Carácter invisible `U+200B` tras puntos suspensivos | 5 | pendiente | | Eliminar `U+200B` en `cap02:75` y `cap09:39` |
| ED-02b | Alternancia `transponder` / `transpondedor` | 5 | pendiente | | Unificar a `transpondedor` en `cap07:10, 11, 50, 78` |
| ED-02c | Símbolo ordinal `º` en lugar de grado `°` | 5 | pendiente | | Sustituir `º` por `°` (`U+00B0`) en `cap10:19, 24` y `cap06.yml:36-37` |
| ED-02d | Punto decimal anglosajón `121.5 MHz` | 5 | pendiente | | Unificar a `121,5 MHz` en `cap11:61` |
| ED-02e | Prefijos con guion (`pre-vuelo`, `pre-aterrizaje`) | 5 | pendiente | | Soldar según Ortografía RAE (`prevuelo`, `preaterrizaje`) en `cap02:11, 47, 61, 75`, `cap10:23` y `cap12:31` |
| ED-02f | Estilo y citas menores (`IRs`, `CS-22`, `923/2012`, `Mnemotécnico`, `p. ej.`, `solo`/`sólo`) | 5 | pendiente | | Ajustar en `cap01:43, 55, 82, 85`, `cap03:56`, `cap13` y `cap14:59` |
| ED-02g | Pies de figura sin punto final, espacio en `(A,C,D,E,G)` y equivalencias en pies | 5 | pendiente | | Homogeneizar pies en `cap03:49`, `cap05:57`, `cap07:43`, `cap09:27`, `cap11:35, 58`; añadir `(1.000 ft)` y `(500 ft)` en `cap05:66-67` |
| ED-02h | Doble dos puntos en `cap08`, cabecera de `cap14` y recuadro `Airmanship` en `cap14:30` | 5 | pendiente | | Pulir textos gráficos de `01-cap08-dependencias-atc.jpg` y `01-cap14-escala-infracciones.png`; cambiar recuadro `cap14:30` a nota o prosa |
| ED-02i | Título de apéndice syllabus, normas faltantes en bibliografía común y sigla `FES(A)` | 5 / 4 | pendiente | | Revisar `# Syllabus oficial EASA - derecho aéreo`; añadir Reglamento (UE) n.º 748/2012 (Parte 21) y RD 141/2026 en `bibliografia.qmd` (los 9 libros); verificar `FES(A)` en `reconocimientos.qmd:22` (los 9 libros) |
| ED-02j | Afinaciones menores en mazos Anki | 5 | pendiente | | Refinar `cap01.yml`–`cap04.yml`, `cap08.yml`, `cap09.yml` y `cap13.yml` (sistema EASA, gelcoat, 50/30 cm, plazos 60/24/12 y 42/51, AFIS/FIZ y 30/5 min, PIB/NOTAM, «aeronave» y «o incidente grave»), conservando todos los `id` |

## Derivados en otros libros y texto común

| Ubicación | Hallazgo | Asunto | Fase | Estado | Commit |
| --- | --- | --- | --- | --- | --- |
| `09-navegacion/cap07-uso-de-ats.qmd:44, 95` | `COH-01` | Alinear obligatoriedad de transpondedor con AIP `ENR 1.6` y Libro 01; retirar remisión a columna inexistente en la tabla del Libro 01 | 4 | pendiente | |
| `07-planificacion-rendimiento/cap04-plan-de-vuelo-icao.qmd:47` | `COH-04` | Corregir la denominación `FIC` para Madrid y Barcelona Información (en Península el FIS en ruta lo presta el ACC; sólo Canarias tiene FIC según AIP `GEN 3.3`) | 4 | pendiente | |
| `bibliografia.qmd` (los 9 libros; editar en libro 01 y propagar) | `ED-02i` | Añadir el Reglamento (UE) n.º 748/2012 (Parte 21) y el Real Decreto 141/2026 | 4 | pendiente | |
| `reconocimientos.qmd:22` (los 9 libros; editar en libro 01 y propagar si procede) | `ED-02i` | Comprobar si `FES(A)` es intencionado o errata de `FE(S)`/`FE(A)` y actualizar en los nueve libros si corresponde | 4 | pendiente | |

## Banco de examen

Las correcciones de `examenes/` van en su propia rama local y **nunca se suben a remoto**. El
informe no audita directamente `examenes/`, pero varios hallazgos modifican post-it amarillos de los
que dependen las lecciones y el examen general; al aplicarlos hay que revisar preguntas,
fundamentos y regenerar el JSON web (`make check` y `make lecciones-check`).

| Fase | Commit en `examenes/` | Revisión prevista |
| --- | --- | --- |
| 2 | | Revisar citas y preguntas afectadas por los cambios de post-it de `cap04` (`NOR-02`), `cap06` (`NOR-03`, `SYL-01`), `cap07` (`SYL-02`) y `cap12` (`COH-03`) |
| 3 | | Revisar citas y preguntas afectadas por los cambios de post-it de `cap05`, `cap07`, `cap11` y `cap13` (`COH-04`) |
| 4 | | Comprobar si `09/cap07` (`COH-01`) o `07/cap04` (`COH-04`) afectan a preguntas del banco de los libros 09 y 07 |

## Edición inglesa

Estado: `pendiente` (fase 6, aplicando la skill `traduccion-spl` y actualizando `origen-commit` en
cada archivo).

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
| cap02 | `01-cap02-ciclo-arc.png` | `NOR-01` | Ajuste puntual por código (`tools/figuras/01_derecho_aereo.py`): añadir la 2.ª condición de prórroga (`ML.A.902 b) 2)`, mantenimiento en organización aprobada Parte 145 o CAO) | | |
| cap06 | `01-cap06-minimos-vmc.png` | `NOR-03` | Ajuste puntual por código (`tools/figuras/01_derecho_aereo.py`): cambiar frontera a «Por debajo de / A y por encima de 10.000 ft AMSL (FL 100)» | | |
| cap10 | `01-cap10-circuito-transito.jpg` | `PED-01`, `ED-02e` | Rehacer o editar (prioritaria): cambiar `Final: frenos fuera` por «Final: senda controlada con frenos», soldar `preaterrizaje` y retirar flecha `N` innecesaria | | |
| cap07 | `01-cap07-clases-espacio-aereo.jpg` | `PED-02`, `SYL-02` | Rehacer (prioritaria): sustituir la pirámide por corte vertical real SFC–FL195+ con CTR, TMA, AWY, Clase G, separación C vs. D y planeadores | | |
| cap05 | `01-cap05-alturas-minimas.jpg` | `PED-02` | Rehacer (prioritaria): dibujar el planeador en barlovento paralelo a la cresta (no cuesta arriba con viento en cola) y acotar `150 m (500 ft)` desde la copa del árbol | | |
| cap01 | `01-cap01-estructura-normativa-easa.png` | `PED-02` | Ajuste puntual por código (`tools/figuras/01_derecho_aereo.py`): añadir «Mayor / Menor» en flecha `Fuerza legal` y pulir rótulo `otra cosa: certificación` | | |
| cap01 | `01-cap01-libertades-chicago.jpg` | `PED-02` | Rehacer (secundaria): viñeta 1 cruzando el país extranjero hacia un tercero; viñeta 2 con fronteras y país extranjero visibles | | |
| cap03 | `01-cap03-ubicacion-matricula.jpg` | `PED-02` | Ajuste secundario de rótulos: `NACIONALIDAD` al prefijo `EC` (no a la bandera) y sustituir `CÓDIGO DE COMPETENCIA` por «indicativo de competición» bien definido (y *winglet* simétrico opcional) | | |
| cap09 | `01-cap09-estructura-aip.jpg` | `PED-02` | Rehacer (secundaria): eliminar triple `GEN - General` (usar `Generalidades`) y retirar flecha bidireccional `FLUJO DE INFORMACIÓN` | | |
| cap11 | `01-cap11-actuacion-accidente.jpg` | `PED-02` | Rehacer (secundaria): sustituir el avión comercial con sirena por un planeador y rotular correctamente PLB frente a ELT | | |
| cap11 | `01-cap11-senales-socorro.jpg` | `PED-02` | Rehacer (secundaria): añadir la 5.ª señal (`→`) y corregir el subtítulo «Vistas desde el planeador» | | |
| cap08 | `01-cap08-dependencias-atc.jpg` | `ED-02h` | Retoque menor (al editar): eliminar doble dos puntos en el panel inferior TWR | | |
| cap14 | `01-cap14-escala-infracciones.png` | `ED-02h` | Retoque menor por código (`tools/figuras/01_derecho_aereo.py`): desambiguar la cabecera («Incumples una obligación de seguridad…») | | |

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
| ¿La sigla `FES(A)` en `reconocimientos.qmd:22` es intencionada o errata de `FE(S)`/`FE(A)`? | editor | `ED-02i` | |
| Seguimiento de la sustitución reglamentaria del Reglamento (CE) n.º 2150/2005 (FUA) tras el despliegue del Reglamento (UE) 2024/2803 (SES2+) | consulta normativa / editor | `informe dic. 2026` | |
