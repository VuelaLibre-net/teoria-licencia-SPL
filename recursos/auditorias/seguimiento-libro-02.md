# Seguimiento de la auditoría del libro 02

Estado de cada hallazgo de `informe-auditoria-libro-02-factores-humanos-2026-12-11.md`. El informe
no se toca: es el registro de lo que se encontró. Aquí se anota qué se ha hecho con cada hallazgo.
El seguimiento de la ronda anterior (octubre de 2026) queda archivado en
`seguimiento-libro-02-2026-10-01.md`.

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
| 3 | Medias, capítulo a capítulo, con el glosario y la bibliografía |
| 4 | Derivados en otros libros (06, 07 y 08; más `01/cap06` a la espera de experto) y texto común a los nueve (`reconocimientos.qmd`) |
| 5 | Bajas |
| 6 | Edición inglesa (skill `traduccion-spl`) |
| 7 | Fichas de figuras en `prompts/`, banco de examen (`examenes/`) y preguntas a expertos |

**Reglas de todas las fases:**

- Cada cambio de contenido lleva su línea en `[En curso]` de `CHANGELOG-02.md` (y del libro afectado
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
| COH-01 | Contradicción visual en `02-cap01-cadena-error.jpg` (`cap01`): casilla verde `✓` en el perno sin asegurar | 2 | figura | `076acce` | Marcar `.corregir`, sustituir `✓` verde por marca de fallo (`✗` rojo o casilla vacía «¡Sin asegurar!»), actualizar ficha `prompts/02-cap01-cadena-error.prompt.md`, `en/` en fase 6 Marcada `.corregir` y ficha actualizada (`4bd4f87`); falta que Ramón redibuje la figura. |
| NOR-02 | Consulta al médico de cabecera (`GMP`) en `cap02` sin advertir que España no habilita a los GMP (`MED.A.020`, `MED.A.040 b) 3)`) | 2 | aplicado | `076acce` | `cap02:10` y Anki `cap02.yml:30` (añadir `AeMC` y reserva española sobre `GMP`), `glosario.qmd` (`AeMC`, `GMP`), `en/` en fase 6 |
| PED-02 | Escaneo visual incompleto en `cap02`: ausencia de fijaciones cortas por sectores (~10°, ≥ 1 s) y de miopía de campo vacío | 2 | aplicado | `076acce` | `cap02:49-56` (pausas ≥ 1 s cada ~10°, miopía de campo vacío y 1–2 s de reacomodación), tarjeta nueva en `cap02.yml`, glosario opcional (*miopía de campo vacío*), `en/` en fase 6 |
| PED-01 | Desorientación espacial en `cap02`: «confíe ciegamente en los instrumentos (… y horizonte artificial)» sin contextualizar el planeador VFR | 2 | parcial | `076acce` | `cap02:105, 248`, `glosario.qmd:42`, Anki `cap02.yml:60-66`, revisar post-it en `examenes/`, `en/` en fase 6 (contextualizar `SAO.IDE.105` y `SFCL.215`); redacción concreta de salida de nube, pregunta al FI(S) Aplicados los dos niveles (no perder la referencia visual; si ocurre, instrumentos y salir a VMC). La maniobra concreta de salida queda como pregunta al FI(S). |
| TEC-01 | Gráfico cuantitativo `02-cap04-hipoxia-tiempo-conciencia.png` (`cap04`) generado por IA sin escala real en ambos ejes | 2 | aplicado | `4bd4f87`, `076acce` | Marcar `.corregir` y rehacer por código en `tools/figuras/02_factores_humanos.py` con escalas reales y referencia `13,3 min`; unificar pie `cap04:56` a «Tiempo útil de conciencia» y actualizar ficha `prompts/02-cap04-hipoxia-tiempo-conciencia.prompt.md`; `en/` en fase 6 Figura dibujada por código (valores de la FAA, eje de tiempo logarítmico, descenso de 13,3 min); no hizo falta `.corregir`. Texto con 20.000 y 28.000 ft y pie unificado en `076acce`. |
| NOR-01 | Equipamiento de oxígeno en `cap04` (`SAO.IDE.115`): atribución de `CS 22.1441/1449` a todo equipo sin distinguir portátiles de instalaciones fijas | 2 | aplicado | `076acce` | `cap04:129`: distinguir `SAO.IDE.100 a) 3)` (instalados permanentemente, con `CS 22.1441(c)-(d)` cantidad disponible y sujeción ante impacto) frente a equipos portátiles; `en/` en fase 6 |
| COH-02 | Contradicción sin propagar en `glosario.qmd` (hipoxia histotóxica) y omisiones troncales en los post-it y mazos Anki | 2 | aplicado | `076acce` | Corregir `glosario.qmd:60` (retirar «medicamentos»), completar post-it (`cap01:117-124`, `cap02:247`, `cap04:174`) y añadir tarjetas en `cap01.yml`–`cap04.yml` sin renombrar `id` (queso suizo, error/violación, buceo/donación 24 h, pasos DECIDE, 3P y antídotos, ley de Henry/enfermedad descompresiva, visión/escaneo/Yerkes-Dodson); `examenes/` y `en/` en fase 6 Mazo 02: 66 tarjetas, ningún `id` renombrado. |

## Medias

| ID | Hallazgo | Fase | Estado | Commit | Nota |
| --- | --- | --- | --- | --- | --- |
| NOR-03 | Precisiones normativas en `cap02`: Clase 2 en comercial (`MED.A.030 c) 4)`), `AMC14`/`AMC11 MED.B.095`, vuelo nocturno sólo TMG (`SFCL.210`) y «que no supere 0,2 g/l» | 3 | aplicado | `076acce` | `cap02:44, 229, 254`, `glosario.qmd:72`, Anki `cap02.yml:37-46, 173`, revisar post-it en `examenes/`, `en/` |
| TEC-02 | Mecanismo de la hiperventilación divergente entre `cap02` y `cap04`, y uso impropio de *black out* para el golpe de calor | 3 | parcial | `076acce` | Armonizar `cap02:175` y `cap04:90` (vasoconstricción cerebral + efecto Bohr que *dificulta*, no «impide»), retirar `(**black out**)` en `cap02:207`, `en/`; redacción clínica final abierta a médico aeronáutico Mecanismo armonizado en `cap04` y `cap02` remite; `(black out)` retirado. La redacción clínica final sigue abierta al médico aeronáutico. |
| SYL-01 | Ausencia de un bloque breve sobre aceleraciones (`+Gz/−Gz`) en `cap02` e instrucción poco práctica sobre el pulsioxímetro en `cap04` | 3 | parcial | `076acce` | Añadir subsección breve de fuerzas G (`+Gz/−Gz`) en `cap02` enlazando con `cap04:35` y Libro 05; práctica realista del pulsioxímetro (`cap04:163`), pregunta a FI(S) de onda; `en/` Sección «Aceleraciones y fuerzas G» en `cap02`; pulsioxímetro con comprobaciones a intervalos. El detalle práctico queda como pregunta al FI(S). |
| PED-03 | Redundancia estructural entre `cap02`, `cap03` y `cap04`, y falta de micro-casos de decisión en `cap03` | 3 | aplicado | `076acce` | Asignar lugar canónico a disbarismos, estrés e hiperventilación con remisiones limpias (retirar recuadro duplicado `cap03:134`), revisar solapamiento Anki `cap02.yml`/`cap04.yml`, añadir micro-caso resuelto DECIDE + actitud peligrosa en `cap03`; `en/` Reparto en la tabla «Reparto por epígrafe del syllabus», más abajo. Ejercicio 3.1 nuevo en `cap03`. |
| PED-04 | Nueva figura `02-cap04-cianosis.jpg` con escena aeronáutica incongruente y estilo semifotográfico, y pie desajustado | 3 | parcial | `076acce` | Marcar `.corregir` y rehacer `02-cap04-cianosis.jpg` en estilo vectorial plano sin cabina abierta (ficha `prompts/02-cap04-cianosis.prompt.md`); alinear pie `cap04:48` tras respuesta de médico aeronáutico; mejora estética opcional en `02-cap02-ilusiones-opticas.png`; `en/` Marcada `.corregir` y ficha actualizada; el pie sigue diciendo «extremidades» hasta que responda el médico aeronáutico. |
| ED-01 | Mezcla sistemática de trato de *tú* y *usted* en `cap01`, `cap02` y `cap04` (incluso en la misma frase) | 3 | aplicado | `076acce` | Unificar al tuteo en prosa, recuadros y resúmenes de `cap01`, `cap02` y `cap04`; cambiar «no vuele» por «no vueles» en `02-cap02-imsafe.jpg` cuando se edite; revisar citas de post-it en `examenes/` El «no vuele» de `02-cap02-imsafe.jpg` queda para cuando se edite la figura (ED-02h). |
| COH-03 | Desajustes en `glosario.qmd` (término huérfano y siglas sin entrada) y derivados menores en Libros 06, 07 y 08 | 3 / 4 | aplicado | `076acce`, `2ba636d` | Fase 3: retirar `VFR` de `glosario.qmd` (salvo si vuelve a usarse por `PED-01`), añadir `AMC`, `GM`, `LAPL`, `AeMC`, `GMP`, `SERA`, `FAA`, `FAI`, `CELAD` y desplegar siglas en primera aparición (`FAA`, `SERA`, `FAI`, `CELAD`, `CS-22`); fase 4: corregir polaridad IMSAFE en `06/cap01:172` y unificar «tiempo útil de conciencia» en `07/cap05:75` y `08/cap14:31`; `en/` `VFR` se queda en el glosario: PED-01 lo usa. |

## Reparto por epígrafe del syllabus (PED-03)

Cada tema tiene un capítulo canónico, el que corresponde a su epígrafe de `AMC1 SFCL.130`; los demás
capítulos lo resumen en dos o tres líneas y remiten a él.

| Tema | Capítulo canónico | Epígrafe | En los otros capítulos |
| --- | --- | --- | --- |
| Disbarismos por gas atrapado (Boyle: oídos, senos, dientes, intestino) y «no volar resfriado» | `cap02` | 2.2 Fisiología aeronáutica y mantenimiento de la salud | `cap04`: Boyle en una línea con remisión; retirado su recuadro de resfriado |
| Buceo, donación de sangre (24 h) y enfermedad descompresiva | `cap02` | 2.2 | `cap04`: ley de Henry en una línea con remisión |
| Fuerzas G (+Gz y −Gz) | `cap02` | 2.2 | `cap04`: hipoxia por estancamiento; Libro 05 para el factor de carga |
| Estrés fisiológico (respuesta del organismo, Selye, Yerkes-Dodson) | `cap02` | 2.2 | `cap03`: remisión al cap. 2 en lugar de reintroducirlo |
| Estrés cognitivo, carga de trabajo, exceso de confianza y «primeras veces» | `cap03` | 2.3 Psicología aeronáutica básica | `cap02`: retirados «Exceso de confianza…» y el recuadro de las «primeras veces», que pasan al `cap03` (fusionado con el recuadro SRM) |
| Toma de decisiones (DECIDE, 3 P, actitudes peligrosas) | `cap03` | 2.3 | Ejercicio 3.1 nuevo |
| Leyes de los gases (Dalton completa; Boyle y Henry breves) | `cap04` | 2.4 Uso del oxígeno | `cap02`: efectos clínicos de Boyle y Henry |
| Hipoxia e hiperventilación (mecanismo, diagnóstico diferencial, «oxígeno primero») | `cap04` | 2.4 | `cap02`: hiperventilación en tres o cuatro líneas con remisión |

## Bajas

| ID | Hallazgo | Fase | Estado | Commit | Nota |
| --- | --- | --- | --- | --- | --- |
| ED-02a | Cifras de siniestralidad de la `ASR 2019` frente a `ASR 2025` ya en bibliografía | 5 | aplicado | `076acce` | Actualizar `cap01:34-37` y `cap01.yml:47` con la serie 2014–2023 de la `EASA Annual Safety Review 2025` El desglose de 2014–2018 se conserva, fechado en la ASR 2019. |
| ED-02b | Asimetría de entradillas en `cap02:3` y `cap04:3` | 5 | aplicado | `076acce` | Añadir lista breve «En este capítulo aprenderás:» en `cap02:3` y `cap04:3` (opcional) |
| ED-02c | Mezcla de subíndices Unicode (`O₂`, `CO₂`, `SpO₂`) frente a Pandoc (`~2~`) | 5 | aplicado | `076acce` | Unificar convención en `cap02`, `cap04` y `glosario.qmd:78`, verificando salida PDF/EPUB |
| ED-02d | Porcentajes sin espacio (`78%`, `21%`, `90%`) | 5 | aplicado | `076acce` | Corregir a `78 %`, `21 %` y `90 %` en `cap04:9, 165, 183` |
| ED-02e | Comillas rectas inglesas `"..."` mezcladas con angulares `«...»` | 5 | aplicado | `076acce` | Unificar a comillas angulares `«...»` en `cap01:123`, `cap02:13, 41, 49, 186` y `cap03:79-105, 116, 141` |
| ED-02f | «al implicado» en `cap02:251` y viñeta larga en post-it `cap01:123` | 5 | aplicado | `076acce` | Cambiar «al implicado» por «al piloto» (`cap02:251`) y dividir `cap01:123` en dos viñetas breves |
| ED-02g | Código Mundial Antidopaje WADA 2027 en `bibliografia.qmd:97` | 5 | pendiente |  | Revisar y actualizar la edición de referencia del Código WADA al publicar la versión `1.0` en 2027 El Código de 2021 sigue vigente al 13 dic 2026. |
| ED-02h | Detalles cosméticos en `maslow.png` e `imsafe.jpg` y comprobación común de `FES(A)` | 5 / 4 | parcial | `036b85f` | Retoques opcionales al editar `02-cap01-piramide-maslow.png` y `02-cap02-imsafe.jpg`; comprobar `FES(A)` en `reconocimientos.qmd:22` junto con los otros ocho libros `FES(A)` era errata de `FE(S)`: corregida en los nueve libros, en la edición inglesa y en el volumen completo. Los retoques de Maslow e IMSAFE, opcionales, pasan a `figuras-pendientes-2026-12.md`. |
| ED-02i | Referencia exacta faltante en `cap02:233` | 5 | aplicado | `076acce` | Citar explícitamente `GM1 MED.A.020` (*Medication — guidance for pilots*) |

## Derivados en otros libros y texto común

| Ubicación | Hallazgo | Asunto | Fase | Estado | Commit |
| --- | --- | --- | --- | --- | --- |
| `06-procedimientos-operativos/cap01-requisitos-generales.qmd:172` | `COH-03` | Corregir polaridad del post-it IMSAFE («Un solo "sí"» → «Un solo punto desfavorable», coherente con sus preguntas positivas F y E en `:60-61`) | 4 | aplicado | `2ba636d` |
| `07-planificacion-rendimiento/cap05-monitoreo-del-vuelo-y-replanificacion-en-vuelo.qmd:75` | `COH-03` | Unificar terminología «Tiempo de Conciencia Útil» → «Tiempo útil de conciencia» | 4 | aplicado | `2ba636d` |
| `08-aeronave-sistemas/cap14-equipo-de-evacuacion-de-emergencia.qmd:31` | `COH-03` | Unificar terminología «tiempo de conciencia útil» → «tiempo útil de conciencia» | 4 | aplicado | `2ba636d` |
| `reconocimientos.qmd:22` (los 9 libros; editar en libro 01 y propagar si procede) | `ED-02h` | Verificar si `FES(A)` es intencionado o errata de `FE(S)`/`FE(A)` y actualizar en los nueve libros si corresponde | 4 | aplicado | `036b85f` |

> **Nota:** `01-derecho-aereo-atc/cap06:75, 79` (umbral fisiológico nocturno de oxígeno único para la
> colección, heredado de `COH-12` oct. 2026 / `COH-09` libro 01) sigue pendiente de respuesta del
> médico aeronáutico antes de tocar el texto.

## Banco de examen

Las correcciones de `examenes/` van en su propia rama local y **nunca se suben a remoto**. El
informe no audita directamente `examenes/`, pero los hallazgos de las fases 2 y 3 modifican varios
post-it del libro 02 (y el post-it IMSAFE del Libro 06); al aplicarlos conviene revisar preguntas,
citas y regenerar el JSON web (`make check` y `make lecciones-check`).

Hecho en `409c271`: 42 citas de post-it puestas al día, línea de versión a `1.0-rc.18` y retoques en
las preguntas de desorientación espacial, alcohol, hipoxia histotóxica, consulta al AME e
hiperventilación. `make check` y el guardián de las lecciones pasan para el libro 02; los demás
libros fallan por versiones anotadas antiguas, ajenas a esta corrección.

| Fase | Commit en `examenes/` | Revisión prevista |
| --- | --- | --- |
| 2 | `409c271` (rama local `correccion-02-dic26`) | Revisar preguntas y citas afectadas por los cambios de post-it de `cap01` (`COH-02`: queso suizo y error/violación), `cap02` (`PED-01`: desorientación/horizonte artificial; `COH-02`: buceo y donación 24 h) y `cap04` (`COH-02`: ley de Henry y enfermedad descompresiva) |
| 3 | `409c271` | Revisar citas afectadas por `NOR-03` («no supere 0,2 g/l» en `cap02:254`) y por la unificación al tuteo en los post-it de `cap01`, `cap02` y `cap04` (`ED-01`) |
| 4 | `409c271` | Revisar la pregunta de IMSAFE en el banco del Libro 06 al corregir la polaridad del post-it `06/cap01:172` (`COH-03`) |

## Edición inglesa

Estado: `aplicado` en `ff53794` (edición inglesa 0.8.5, `cfba327`). Las figuras de la cadena del
error y de la cianosis llevan «IN REVIEW» y *(FIX: …)* hasta que Ramón las redibuje; la del tiempo
útil de conciencia se genera en inglés con `--lang en`. `origen-commit` actualizado en cap01–cap04,
el glosario y los derivados de 06, 07 y 08.

- **Capítulos y anexos de `en/02-human-performance/`:** portar los cambios de las fases 2, 3 y 5 en
  `cap01`–`cap04` (en especial `cap02:15, 54-60, 110, 180, 212, 253, 259` por `NOR-02`, `PED-02`,
  `PED-01`, `TEC-02`, `NOR-03`, `SYL-01`, `PED-03`; `cap04:53, 95, 134` por `TEC-01`, `NOR-01`,
  `TEC-02`, `PED-04`; `cap01` y `cap03` por `COH-02` y `PED-03`), `glossary.qmd` (en particular
  `:53` hipoxia histotóxica y nuevas entradas) y `bibliography.qmd`.
- **Mazos Anki ingleses (`tools/anki/mazos/en/02-human-performance/`):** propagar las correcciones y
  tarjetas nuevas de `cap01.yml`–`cap04.yml` (`NOR-02`, `PED-01`, `PED-02`, `COH-02`, `NOR-03`,
  `ED-02a`) conservando todos los `id`.
- **Figuras en `en/02-human-performance/imagenes/`:** actualizar las copias inglesas de
  `02-cap01-cadena-error.jpg`, `02-cap04-hipoxia-tiempo-conciencia.png` (por código) y
  `02-cap04-cianosis.jpg` (y las opcionales que se editen), usando «IN REVIEW» y *(FIX: …)*
  mientras lleven `.corregir`.
- **Derivados en otros libros ingleses:** `en/06-operational-procedures/cap01-general-requirements.qmd`
  (`COH-03`), `en/07-flight-performance-planning/cap05-…`, `en/08-aircraft-general-knowledge/cap14-…`
  (si procede en inglés) y reconocimientos comunes (`ED-02h`).
- **Terminología:** incorporar a `en/terminologia.yml` los términos nuevos (*empty-field myopia*,
  `AeMC`, etc.) como `propuesta` para revisión humana.

## Figuras a corregir o revisar

Cada figura con error lleva la clase `.corregir`, la marca «EN REVISIÓN» y, al final del pie,
*(CORREGIR: …)* (ver `GUIA_ILUSTRACIONES.md`); las fichas correspondientes en
`02-factores-humanos/prompts/` se actualizan en fase 7.

| Capítulo | Figura | Hallazgo | Acción prevista | Marcada en | Sustituida en |
| --- | --- | --- | --- | --- | --- |
| cap01 | `02-cap01-cadena-error.jpg` | `COH-01` | Corregir (prioritaria): sustituir el `✓` verde en «Pernos de las alas asegurados» por marca de fallo (`✗` rojo o casilla vacía «¡Sin asegurar!»); actualizar ficha `prompts/02-cap01-cadena-error.prompt.md` | `076acce` | |
| cap04 | `02-cap04-hipoxia-tiempo-conciencia.png` | `TEC-01` | Rehacer por código (prioritaria, `tools/figuras/02_factores_humanos.py`): eje vertical a escala real de altitud (10.000–35.000 ft) y eje horizontal explícito de tiempo con línea de referencia en `13,3 min`; actualizar ficha `prompts/02-cap04-hipoxia-tiempo-conciencia.prompt.md` | — | `4bd4f87` |
| cap04 | `02-cap04-cianosis.jpg` | `PED-04` | Rehacer (prioritaria): dibujo vectorial plano sobre fondo blanco (busto neutro + mano ampliada, sin cabina abierta ni sombreado fotorrealista); actualizar ficha `prompts/02-cap04-cianosis.prompt.md` y alinear pie tras médico aeronáutico | `076acce` | |
| cap02 | `02-cap02-ilusiones-opticas.png` | `PED-04` | Mejorable (opcional): adaptar al estilo plano de la colección y añadir contraste azul/marrón al horizonte artificial | | |
| cap01 | `02-cap01-piramide-maslow.png` | `ED-02h` | Retoque cosmético (opcional): sustituir el icono superior de reactor por un planeador y despegar la línea del nivel 1 de la coma tras «alimentación» | | |
| cap02 | `02-cap02-imsafe.jpg` | `ED-01`, `ED-02h` | Retoque menor (opcional): cambiar «no vuele» por «no vueles» y sustituir la silueta de avión comercial por un planeador | | |

> **Figuras sin cambios en la imagen:** las otras 9 figuras del libro 02 se verificaron correctas y
> citadas con `@fig-` (sin huérfanas). En `cap04:56`, el pie de la figura TUC se unifica a «Tiempo
> útil de conciencia» (`TEC-01`/`COH-03`).

## Preguntas abiertas

| Pregunta | A quién | Hallazgo | Respuesta |
| --- | --- | --- | --- |
| ¿Puede el oxígeno «agravar» una hiperventilación en algún caso? Redacción clínica final del recuadro y mecanismo fisiológico | médico aeronáutico | `TEC-04, TEC-18 (oct. 2026)`, `TEC-02` | |
| ¿Apnea breve o bolsa sobre nariz y boca en la hiperventilación (en cabina monoplaza)? | médico aeronáutico | `COH-06 (oct. 2026)` | |
| Umbral de SpO₂ y redacción de los límites del pulsioxímetro | médico aeronáutico | `TEC-19 (oct. 2026)` | |
| Tasa realista de pérdida hídrica en cabina; los 20 minutos | médico aeronáutico | `TEC-11 (oct. 2026)` | |
| Signos del CO; ejemplos de hipoxia histotóxica | médico aeronáutico | `TEC-23, TEC-24 (oct. 2026)` | |
| Umbral nocturno único para la colección (5.000 frente a 8.000–9.000 ft) | médico aeronáutico | `COH-12 (oct. 2026)` (y `COH-09` libro 01) | |
| Pie de la figura de la cianosis: ¿«extremidades» o «labios y uñas»? | médico aeronáutico | `COH-13 (oct. 2026)`, `PED-04` | |
| Mandos del EDS y del flujo continuo ante sospecha de hipoxia; altitud práctica a partir de la que se exige mascarilla | FI(S) con experiencia de onda | `TEC-05, TEC-16, TEC-25 (oct. 2026)` | |
| Secuencia de vigilancia antes de virar que enseña la DTO | FI(S) | `TEC-02 (oct. 2026)` | |
| ¿Tiene sentido el agujero negro para una SPL? | FI(S) | `TEC-22 (oct. 2026)` | |
| Validación de la redacción operativa de la salida de entrada inadvertida en nube para alumnos SPL sin horizonte artificial (p. ej., mención o no a frenos aerodinámicos) | FI(S) | `PED-01` | |
| Uso operativo realista del pulsioxímetro en cabina monoplaza (frente a llevarlo fijo en el dedo índice durante todo el vuelo) | FI(S) con experiencia de onda | `SYL-01` | |
| Sobrecarga cuantitativa y cualitativa | especialista en factores humanos o manual EASA de HPL | `TEC-12 (oct. 2026)` | |
| ¿Hay datos de vuelo a vela sobre la conciencia situacional como primer eslabón? | especialista en factores humanos | `COH-08 (oct. 2026)` | |
| ¿Se acepta Selye a escala de minutos como analogía? | especialista en factores humanos | `TEC-09 (oct. 2026)` | |
| ¿El original de Edwards (1972) incluía la interfaz L-L? | especialista en factores humanos | `TEC-20 (oct. 2026)` | |
| Visión de túnel: ¿estrechamiento atencional o periférico? | especialista en factores humanos | `PED-04 (oct. 2026)` | |
| Fuente del «formulario de AESA» sobre alcoholemia en rampa (frase retirada provisionalmente en oct. 2026) | autor | `NOR-01 (oct. 2026)` | |
| Fuente de «hay controles al aterrizar» (frase retirada provisionalmente en oct. 2026) | autor | `NOR-06 (oct. 2026)` | |
| Fuente primaria de la cita de Frank Borman | autor | `PED-07 (oct. 2026)` | |
| Oxígeno medicinal frente al aeronáutico en España; especificación aplicable | proveedor de gases o AESA | `TEC-27 (oct. 2026)` | |
| ¿La sigla `FES(A)` en `reconocimientos.qmd:22` (común a los nueve libros) es intencionada o errata de `FE(S)`/`FE(A)`? | autor / editor | `ED-02h` | Errata: es `FE(S)` (Ramón, 13 dic 2026). Corregida en `036b85f`. |
