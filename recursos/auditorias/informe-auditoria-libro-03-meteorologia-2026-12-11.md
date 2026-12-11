# Auditoría del libro 03: *Meteorología*

**Libro:** 03. Meteorología  
**Fuente:** `03-meteorologia/`: `cap01…cap10-*.qmd`, `licencia.qmd`, `dedicatoria.qmd`, `epigrafe.qmd`, `reconocimientos.qmd`, `introduccion.qmd`, `apendice-syllabus-oficial-easa---meteorologia.qmd`, `apendice-fuentes-meteorologia.qmd`, `glosario.qmd`, `bibliografia.qmd`, `colofon.qmd`, `contracubierta.qmd`  
**Versión:** `1.0-rc.19` (`03-meteorologia/_quarto.yml:6`), más el amplio paquete de correcciones registrado en `[En curso]` de `CHANGELOG-03.md` (fases 2–7 de `correccion-03`, incluyendo la sustitución de las 12 figuras marcadas con `.corregir` hasta el 11 de diciembre de 2026)  
**Estado editorial:** Candidato de versión (`make estados`)  
**Fecha:** 2026-12-11  
**Modalidad:** completa (pedagógica, editorial y de rigor técnico/normativo sobre todo el libro)  
**Base de comparación:** `main` en `caf6a9a`  
**Diff revisado:** no aplica; la modalidad es completa. Informes y registros previos conciliados: `recursos/auditorias/informe-auditoria-libro-03-meteorologia-2026-11-21.md` y `recursos/auditorias/seguimiento-libro-03.md` (última actualización: 11-12-2026)  
**Verificación externa:** completa en la normativa europea y española vigente a 2026-12-11 (Reglamento de Ejecución (UE) 2017/373 Parte MET consolidado a 2026-10-04, Reglamento de Ejecución (UE) n.º 923/2012 SERA consolidado a 2025-05-01, Reglamento de Ejecución (UE) 2018/1976 Part-SAO/Part-SFCL consolidado a 2021-11-15, Real Decreto 1180/2018, Ley 21/2003, AIP España GEN 3.5 AIRAC AMDT 10/26, EASA *Easy Access Rules for Sailplanes* y *for SERA*, AEMET curso PIB-M 2022 METAR-SPECI, OMM *Atlas Internacional de Nubes* ed. 2017, IGN *Atlas Nacional de España* cap. 4 Clima, Air Weather Service `AWS/TR-79/006`, NWS Louisville, FAA *Glider Flying Handbook* `FAA-H-8083-13B` 2024, FAA *PHAK* 2023, FAA `AC 00-6B`, `AC 00-24C` —cuya cancelación y sustitución por `FAA-H-8083-28`/`28A` se verificó en `faa.gov`—, `AC 90-23G` y comprobación de la migración de `weather.uwyo.edu/upperair/`), con las limitaciones declaradas en «Alcance y límites». Varias heurísticas operativas de vuelo a vela y cuestiones de climatología regional siguen clasificadas como `requiere experto`.

**Derivados revisados:**
- mazos Anki `tools/anki/mazos/03-meteorologia/cap01…cap10.yml` (tarjetas vivas);
- las 26 figuras de `03-meteorologia/imagenes/` (inspección visual directa de todas ellas, incluyendo las 12 figuras renovadas/sustituidas en noviembre–diciembre de 2026) y las 12 fichas de `03-meteorologia/prompts/` más `tools/figuras/03_meteorologia.py`;
- la edición inglesa `en/03-meteorology/` y sus mazos Anki/imágenes, rastreada como derivado de propagación y no auditada como traducción;
- capítulos y glosarios de los otros ocho libros de la colección (`01`, `02`, `04`, `05`, `06`, `07`, `08`, `09`) que comparten definiciones o remiten al libro 03.

---

## Resumen ejecutivo

El libro 03 constituye un manual de meteorología sólido, muy bien adaptado a las decisiones reales del piloto de planeador (SPL) y sustancialmente mejorado tras la aplicación de las correcciones de noviembre–diciembre de 2026 (`[En curso]`). Las cinco incidencias altas de la auditoría del 21 de noviembre han sido resueltas o encauzadas en el cuerpo y en las nuevas figuras: el gráfico ISA (`03-cap01-atmosfera-isa.png`), el de isobaras (`03-cap02-gradiente-isobaras.png`), el de la base de los cúmulos (`03-cap03-base-cumulos-dalr-nca.png`), el perfil OMM de nubes (`03-cap04-familias-nubes-perfil.png`), los tres esquemas frontales del `cap06`, el ciclo trifásico de tormenta (`03-cap09-ciclo-tormenta.png`), la fotografía original de la NASA sobre estela turbulenta (`03-cap09-estela-turbulenta.jpg`) y la carta real anotada de AEMET (`03-cap10-sigwx.png`) elevan de forma decisiva el rigor técnico y visual del manual. También son muy positivos los nuevos apartados de estructura de la atmósfera y altitudes de presión/densidad (`cap01`), formación y tipos de precipitación (`cap05`), radar/satélite/mapas (`cap10`) y el bloque bibliográfico de meteorología.

Esta auditoría independiente no detecta **ningún hallazgo bloqueante**, pero sí **9 hallazgos de severidad alta** —entre ellos dos figuras de `cap02` con física gravemente rota que no se habían marcado antes, dos errores termodinámicos en el CAPE (`cap03`) y en la lectura del techo térmico en Skew-T (`cap10`), un título físicamente invertido en `cap06`, una imprecisión normativa sobre habilitación instrumental vs. `SFCL.215`, una contradicción de seguridad sin propagar en lluvia engelante (`cap05` post-it/Anki, `cap09` y glosario), la ausencia de procedimiento en cizalladura/microrráfaga en final (`cap09`) y la falta total de ejemplos decodificados de TAF/AIRMET/GAMET en `cap10`— que conviene resolver antes de cerrar la versión `1.0`:

- **Rigor técnico y figuras físicas (5 altas confirmadas):**
  1. En `cap02`, `03-cap02-ciclo-anabatico-catabatico.jpg` dibuja una gran térmica ascendente saliendo del «aire más frío» en el **centro del fondo del valle** en el panel anabático diurno, invirtiendo la circulación real (ascenso en laderas soleadas, **subsidencia compensatoria sobre el centro del valle**, `FAA AC 00-6B` §9.6) (`TEC-01`).
  2. En `cap02`, `03-cap02-calles-nubes.jpg` tiene las flechas de los cuatro rodillos convectivos **físicamente rotas**: cada semicírculo lleva dos puntas enfrentadas cabeza con cabeza, sin formar rodillos contrarrotatorios que asciendan bajo los cúmulos y desciendan entre calles (`FAA-H-8083-13B` Fig. 9-12) (`TEC-02`).
  3. En `cap03:148` (cabo suelto de `TEC-26`), la definición de **CAPE** sigue afirmando que `0 J/kg = estabilidad absoluta` (falso: en días de térmicas secas/azules sin LFC el CAPE es `0 J/kg` pese a la inestabilidad de capa límite), omite que es el área **positiva** entre **LFC** y **EL** y deja dos huecos en las bandas (`1–1.000` y `2.500–3.500 J/kg`) (`TEC-03`).
  4. En `cap06:23`, el título `## Frentes cálidos y subsidencia pre-frontal` atribuye **subsidencia** (movimiento descendente que inhibe nubes) al ascenso frontal suave (*overrunning*) delante de un frente cálido (`TEC-04`).
  5. En `cap10:130, 133`, la lectura del **techo térmico en Skew-T** confunde la profundidad de la capa convectiva aprovechable con cuánto sube la adiabática seca *por encima* del LCL («si casi coinciden, el vuelo térmico será débil y corto»; «LCL a 3.000 m con techo a 4.000 da calles de cúmulos»), contradiciendo la termodinámica (encima del LCL rige la SALR dentro de la nube, inaccesible en VFR) y la propia figura `@fig-03-cap10-indices-estabilidad` (`TEC-05`).
- **Seguridad y normativa SPL (2 altas confirmadas):**
  6. **Contradicción de seguridad en lluvia engelante (`FZRA`) y engelamiento** (cabo suelto de `TEC-03`): mientras `cap05:54` y `glosario.qmd:99` ya advierten correctamente que el aire cálido suele estar *encima* y descender puede no sacar de la capa subcero, el post-it de `cap05:71`, `cap05.yml:43-44` («cambiando de altitud»), `cap09:49-50, 86`, `cap09.yml:41-51` y `glosario.qmd:78` (`Engelamiento`, replicado en Libro 06 `glosario.qmd:36` y `en/`) siguen prescribiendo descender a niveles con temperatura positiva sin esa excepción crítica (`COH-01`).
  7. En `cap06:49` y `cap06.yml:63-64`, se atribuye a los planeadores SPL una **«habilitación de vuelo instrumental»** inexistente en Parte SFCL, omitiendo las atribuciones específicas de **vuelo entre nubes con planeadores (`SFCL.215`)** —motor parado, curso en ATO/DTO e instrumentación `SAO.IDE.105(b)`— y la prohibición operativa `SERA.5005(a)` (`NOR-01`).
- **Pedagogía operativa y práctica de examen (2 altas confirmadas):**
  8. En `cap09:72-80, 88`, la sección de **cizalladura (*windshear*) y microrráfaga en final** describe el fenómeno pero no da al piloto de planeador **ningún procedimiento preventivo ni de actuación** (margen de velocidad en aproximación según viento/rachas y AFM, evitar aproximar bajo virga o frentes de racha, y no ceder energía ante el repunte inicial de viento de cara) (`PED-01`).
  9. En `cap10`, pese a prometer en la apertura (`:4-5`) enseñar a interpretar «METARs, TAFs, mapas SIGWX y sondeos», **no existe ni un solo ejemplo decodificado de TAF** (ni de SPECI, TREND activo, SIGMET, AIRMET ni GAMET), ni una secuencia paso a paso de briefing prevuelo (`PED-02`).

A ello se suman **15 hallazgos medios** muy acotados: pérdida del dominio de validez de la regla barométrica lineal (`1 hPa / 30 ft`) en `cap01`; lagunas en el epígrafe 3.2 (*veering/backing*, variación diurna, brisa terrestre, dirección/unidades del viento); figura `03-cap02-fohn-stau.jpg` desfasada tras `TEC-07` y sesgo «sierra al norte»; saltos de secuencia pedagógica (`DALR`/`SALR` antes de definirlos en `cap02`/`cap03`, Buys Ballot con «siempre» y curva «Ambiente» en `24 °C`); desalineación cuerpo ↔ post-it ↔ Anki tras los añadidos de la auditoría anterior (`SYL-01`, `SYL-02`, `SYL-03`, `cap06`, falta del invierno y «tormentas secas de calor» en `cap08`, `CAVOK` incompleto en `cap10` y 6/11 tarjetas de `cap03.yml` sin marca «Más allá del examen»); cabos sueltos de sincronía con `glosario.qmd` (`Cb 10–20 NM`, `Frente cálido`, `Granizo > 2 cm`, `Brisa anabática`, `LCL/NCA`, `e engelamiento`); desajustes en pies/rótulos de figuras (`cap04:12` aún dice «cuatro familias», `CCLS` → `CCSL` en `03-cap04-onda-montana.jpg`, rotor invisible en `cap04:65`, paneles `A/B/C` sin explicar en `flujo-crestas`, leyenda B/C de `sigwx` y artefactos IA en `indices-estabilidad`); errores técnicos localizados en `cap05`–`cap10` («capacidad de ascenso del planeador», contradicción bases `Pm`, vaguada «hacia el ecuador», «Convergencia Pirenaica» como onda, vertiente de sotavento del rotor, *roll cloud* vs. *shelf cloud*, `PROB` omitiendo `TEMPO`); omisión normativa de bandas altas de clase G (`SERA.5001`), de contaminación/escarcha en tierra (`SAO.OP.140`, ausente en toda la colección) y de `SAO.OP.120(b)`/`SAO.OP.135` en `cap10:143`; heurísticas demasiado rígidas (`cap07:25`, `cap03:173`, `cap10:64, 85`); lista numerada colapsada en párrafo corrido en el PDF de `cap07:51-53`; URL `404` de Wyoming, orden incoherente de AMA y cita sin actualizar de `AC 00-6B`/`AC 00-24C` (canceladas en dic. 2022 por `FAA-H-8083-28A`); y derivados puntuales en Libro 04, Libro 06 y `en/03-meteorology/`.

| Dimensión | Veredicto | Motivo breve |
| --- | --- | --- |
| Calidad pedagógica | requiere correcciones | Enfoque genuino a planeadores, pero con 2 altas operacionales/prácticas (`PED-01` sin actuación ante cizalladura/microrráfaga en final; `PED-02` sin ejemplos de TAF/AIRMET/GAMET), saltos de secuencia (`PED-04`), heurísticas rígidas (`PED-05`) y desalineación cuerpo–post-it–Anki (`COH-03`). |
| Calidad editorial | correcto con mejoras | Preliminares comunes idénticos byte a byte, 26/26 figuras citadas con `@fig-`, glosario ordenado sin huérfanas y excelente consistencia de tuteo (sólo 1 salto a *usted* en `cap04:38`); penalizan la lista colapsada en el PDF (`MAQ-01`), la errata `e engelamiento`, la URL `404` de Wyoming y detalles tipográficos (`ED-01`). |
| Fiabilidad técnica y normativa | requiere correcciones *(incompleta en puntos abiertos de experto)* | 6 altas confirmadas (`TEC-01`–`TEC-05`, `NOR-01`, más `COH-01` en seguridad FZRA) y omisión de `SAO.OP.140` y bandas altas de clase G (`NOR-02`, `NOR-03`). Siguen abiertas las consultas a meteorólogo AEMET y FI(S) de montaña/onda. |
| Cobertura del syllabus | correcto con mejoras | Los 10 epígrafes de `AMC1 SFCL.130` están presentes en el cuerpo y el formato de examen (`AMC1 SFCL.135`: 20 preguntas, 40 min) es exacto. Faltan elementos de 3.2 (`SYL-01`: *veering/backing*, variación diurna, brisa terrestre), `SAO.OP.140` en 3.9 (`NOR-03`), ejemplos prácticos en 3.10 (`PED-02`) y reflejar `SYL-01`/`02`/`03` en post-it/Anki (`COH-03`). |
| Coherencia y derivados | requiere correcciones | Contradicción crítica de `FZRA` entre cuerpo y post-it/Anki/`cap09`/glosario (`COH-01`), figura Foehn desfasada (`COH-02`), lagunas en post-it/Anki (`COH-03`), 8 entradas de glosario desincronizadas (`COH-04`), pies/rótulos de figuras (`COH-05`) y derivados en Libros 04, 06 y `en/` (`COH-06`). |

**Recomendación editorial:** **`apto con correcciones`.** No existen hallazgos bloqueantes ni necesidad de reestructurar el manual; resolviendo los 9 hallazgos de prioridad 1 y los ajustes medios de prioridad 2 —junto con las consultas abiertas a meteorólogo y FI(S)— el libro quedará en condiciones óptimas para cerrar la versión `1.0`.

### Veredicto por capítulo

| Cap. | Título | Peor hallazgo | Recomendación |
| --- | --- | --- | --- |
| 01 | La atmósfera | media (`PED-03`, `COH-03`) | apto con mejoras |
| 02 | Viento | alta (`TEC-01`, `TEC-02`); media (`SYL-01`, `COH-02`, `PED-04`) | apto con correcciones |
| 03 | Termodinámica | alta (`TEC-03`); media (`PED-04`, `COH-03`, `COH-04`, `PED-05`) | apto con correcciones |
| 04 | Nubes y niebla | media (`COH-03`, `COH-05`) | apto con mejoras |
| 05 | Precipitación | alta (`COH-01`); media (`COH-03`, `TEC-06`) | apto con correcciones |
| 06 | Masas de aire y frentes | alta (`TEC-04`, `NOR-01`); media (`NOR-02`, `TEC-06`, `COH-03`) | apto con correcciones |
| 07 | Sistemas de presión | media (`TEC-06`, `PED-05`, `MAQ-01`) | apto con mejoras |
| 08 | Climatología | media (`TEC-07`, `COH-03`) | apto con mejoras |
| 09 | Peligros para el vuelo | alta (`COH-01`, `PED-01`); media (`NOR-03`, `TEC-07`, `COH-05`) | apto con correcciones |
| 10 | Información meteorológica | alta (`TEC-05`, `PED-02`); media (`NOR-03`, `TEC-08`, `COH-03`, `COH-05`, `PED-05`) | apto con correcciones |
| — | Apéndice B (Fuentes de meteorología) | media (`TEC-09`) | apto con mejoras |
| — | Glosario | alta (`COH-01`); media (`COH-04`) | apto con correcciones |
| — | Bibliografía | media (`TEC-09`) | apto con mejoras |
| — | Apéndice A (Syllabus) y preliminares | baja (`ED-01f`) | apto |

---

## Hallazgos

Los hallazgos se ordenan por severidad y, dentro de ella, por capítulo de aparición. Los defectos menores de ortotipografía, léxico, siglas y formato se agrupan en una tabla compacta (`ED-01`) al final de la sección.

### Bloqueante

Ninguno.

---

### Alta

#### [TEC-01] Circulación anabática invertida en `03-cap02-ciclo-anabatico-catabatico.jpg` (`cap02`): térmica ascendente saliendo del aire frío del centro del valle

**Categoría:** técnica  
**Dimensiones afectadas:** técnica, pedagogía, coherencia  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `03-meteorologia/imagenes/03-cap02-ciclo-anabatico-catabatico.jpg`, citada en `03-meteorologia/cap02-viento.qmd:45`

> ![Ciclo diurno de brisas de ladera: anabática (mañana) y catabática (tarde/noche)](imagenes/03-cap02-ciclo-anabatico-catabatico.jpg){#fig-03-cap02-ciclo-anabatico-catabatico}

**Problema:** El panel superior de la figura (*VIENTOS ANABÁTICOS (BRISAS DE VALLE)*) dibuja una gran flecha ondulada ascendente en el **centro del fondo del valle**, rotulada `CORRIENTES TÉRMICAS (LIFT)`, naciendo directamente sobre el rótulo `AIRE MÁS FRÍO DEL VALLE ASCIENDE POR LAS LADERAS`. En el ciclo anabático diurno ocurre exactamente lo contrario: el aire caliente asciende por las **laderas soleadas** (donde se disparan las térmicas hacia las crestas) y **desciende por subsidencia compensatoria sobre el centro del valle**. El ascenso en el centro del valle corresponde al atardecer con el flujo catabático convergente (restitución, `cap02:50`), no al régimen anabático diurno. Además, el rótulo traduce «corrientes térmicas» como `(LIFT)`, confundiéndolo con sustentación aerodinámica (*lift*, `cap01:41`).

**Impacto:** Consolida un modelo mental inverso para el vuelo en montaña: induce al alumno a buscar térmicas diurnas sobre el fondo frío del valle en lugar de en las laderas soleadas y crestas, esperando ascenso donde habitualmente hay subsidencia.

**Evidencia:** Inspección visual directa de `03-meteorologia/imagenes/03-cap02-ciclo-anabatico-catabatico.jpg` (2026-12-11). FAA `AC 00-6B` (*Aviation Weather*, 2016), §9.6 *Valley Breeze* (p. 9-8, en `recursos/fuentes/faa/faa-ac-00-6b-aviation-weather-2016.pdf`): *«Thus, the wind blows from the valley up the mountain slopes. Air rises over sloping terrain and sinks over the valley.»*, frente a §9.8 *Mountain Breeze* (p. 9-9): *«Air rises over the valley and sinks over the sloping terrain.»*

**Propuesta:** Marcar la figura con `.corregir` y rehacer el panel superior dibujando las térmicas desprendiéndose desde las laderas soleadas y crestas, con una flecha suave descendente (subsidencia compensatoria) sobre el centro del valle; retirar `(LIFT)` o usar `(térmicas)`.

**Derivados afectados:** figura `03-cap02-ciclo-anabatico-catabatico.jpg`, nueva ficha en `03-meteorologia/prompts/`, edición inglesa `en/03-meteorology/imagenes/03-cap02-ciclo-anabatico-catabatico.jpg`.

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-03.md`.

---

#### [TEC-02] Flechas físicamente rotas en `03-cap02-calles-nubes.jpg` (`cap02`): arcos con doble punta enfrentada en lugar de rodillos contrarrotatorios

**Categoría:** técnica  
**Dimensiones afectadas:** técnica, pedagogía, coherencia  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `03-meteorologia/imagenes/03-cap02-calles-nubes.jpg`, citada en `03-meteorologia/cap02-viento.qmd:93-95`

> L93: Bajo cada hilera de cúmulos hay ascendencia y entre dos hileras, descendencia, así que volar a lo largo de una calle permite avanzar con pocas vueltas (@fig-03-cap02-calles-nubes). La separación entre calles suele ser de unas tres veces la altura de la capa convectiva.  
> L95: ![Circulación a través de una calle de nubes](imagenes/03-cap02-calles-nubes.jpg){#fig-03-cap02-calles-nubes}

**Problema:** Al vectorizar/adaptar la figura original del FAA *Glider Flying Handbook*, todos los semicírculos amarillos de los cuatro rodillos convectivos quedaron dibujados con **dos puntas de flecha en sentidos opuestos**: los cuatro arcos superiores apuntan hacia abajo por ambos extremos y los cuatro arcos inferiores apuntan hacia arriba por ambos extremos. Ninguno de los cuatro rodillos gira y las flechas chocan cabeza con cabeza justo debajo de los cúmulos y en las zonas claras entre calles, contradiciendo visualmente el principio de «ascendencia bajo los cúmulos y descendencia entre hileras». Además, la imagen rotula `H`, `3H` e `Inversión`, pero `cap02:93` nunca explica qué representa `H` ni la inversión techo (que no se define hasta `cap03`).

**Impacto:** El alumno que lee el diagrama de calles de nubes ve una circulación físicamente imposible y contraria a la explicación verbal.

**Evidencia:** Inspección visual directa de `03-meteorologia/imagenes/03-cap02-calles-nubes.jpg` comparada con la figura original en FAA *Glider Flying Handbook* (`FAA-H-8083-13B`, 2024, cap. 9, Fig. 9-12 *Circulation across a cloud street*, p. 9-11 / PDF p. 176, en `recursos/fuentes/faa/faa-h-8083-13b-glider-flying-handbook-2024.pdf`), donde los cuatro rodillos alternan giro antihorario–horario–antihorario–horario, ascendiendo juntos bajo cada cúmulo y descendiendo juntos en el claro intermedio. Consultado el 2026-12-11.

**Propuesta:** Marcar la figura con `.corregir` y regenerarla (preferiblemente por código en `tools/figuras/03_meteorologia.py`) con cuatro rodillos contrarrotatorios limpios (ascenso bajo ambos cúmulos, descenso en los claros y bordes). Añadir en `cap02:93` una frase aclarando que la capa convectiva suele quedar limitada por una inversión a altura `H` (ver Capítulo 3) y que las calles se separan en torno a `3H`.

**Derivados afectados:** figura `03-cap02-calles-nubes.jpg`, nueva ficha en `03-meteorologia/prompts/`, edición inglesa `en/03-meteorology/imagenes/03-cap02-calles-nubes.jpg` y `cap02-wind.qmd`.

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-03.md`.

---

#### [TEC-03] Definición incompleta de CAPE y afirmación falsa «0 J/kg = estabilidad absoluta» en `cap03:148` (cabo suelto de `TEC-26`)

**Categoría:** técnica  
**Dimensiones afectadas:** técnica, coherencia, pedagogía  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `03-meteorologia/cap03-termodinamica.qmd:148` (frente a `cap03:166, 173` y `03-meteorologia/glosario.qmd:39`)

> * **CAPE** (**Convective Available Potential Energy**, Energía Potencial Convectiva Disponible): Cuantifica la energía disponible para la convección. Es el área entre la curva de la parcela y la curva de estado en el diagrama termodinámico. Valores de referencia: 0 J/kg = estabilidad absoluta; 1.000–2.500 J/kg = térmicas potentes, aunque no descarta la tormenta; > 3.500 J/kg = convección severa probable.

**Problema:** Al corregir `TEC-26` en `glosario.qmd:39` («área positiva… desde el LFC hasta el nivel de equilibrio; 0 J/kg = sin energía convectiva»), no se actualizó el desarrollo paralelo de `cap03:148`, dejando tres errores técnicos:
1. **`0 J/kg = estabilidad absoluta` es físicamente falso:** un CAPE de `0 J/kg` indica ausencia de flotabilidad positiva libre (sin LFC o sin área positiva sobre él), algo totalmente normal en días de **térmicas secas (azules)** con capa límite inestable donde la parcela no alcanza la saturación ni un LFC, y también en atmósferas neutras.
2. **Omisión de los límites `LFC`–`EL` y del signo positivo:** decir «el área entre la curva de la parcela y la curva de estado» sin especificar que es el **área positiva** (parcela más cálida que el entorno) entre el **LFC** y el **nivel de equilibrio (EL)** confunde el CAPE con la inhibición convectiva (**CIN**, área negativa por debajo del LFC).
3. **Bandas incompletas e incoherentes con el propio capítulo:** la escala salta de `0` a `1.000–2.500` y de ahí a `> 3.500 J/kg`, omitiendo la banda `1–1.000 J/kg` (marginalmente inestable, donde caen muchos días térmicos normales con cúmulos) y `2.500–3.500 J/kg` (muy inestable, pese a que `cap03:166, 173` y `cap10:131` sitúan la señal de alarma en `> 2.500 J/kg`).

**Impacto:** El alumno que consulte un sondeo real de un excelente día térmico azul o moderado con `CAPE = 0` o `300 J/kg` interpretará erróneamente que la atmósfera es absolutamente estable y no volará, o no sabrá situar los valores entre `2.500` y `3.500 J/kg`.

**Evidencia:** NWS Louisville, *Convective Season Environmental Parameters and Indices* (`recursos/fuentes/otras/nws-louisville-indices-estabilidad-2026-11-21.html`, líneas 1005–1036): *«CAPE is the positive area on a sounding between the parcel's assumed ascent along a moist adiabat and the environmental temperature curve from the level of free convection (LFC) to the equilibrium level (EL)»*; escala: `< 0 Stable`, `0–1000 Marginally unstable`, `1000–2500 Moderately unstable`, `2500–3500 Very unstable`, `> 3500–4000 Extremely unstable`. Contraste interno con `03-meteorologia/glosario.qmd:39` y `cap03:166, 173`. Consultado el 2026-12-11.

**Propuesta:** Corregir `cap03:148`: *«Es el área **positiva** (parcela más cálida que el entorno) entre la curva de la parcela y la curva de estado desde el **nivel de convección libre (LFC)** hasta el **nivel de equilibrio (EL)** en el diagrama termodinámico. Valores de referencia (NWS): `0 J/kg` = sin energía convectiva profunda (puede haber igualmente térmicas secas en la capa límite); `1–1.000 J/kg` = inestabilidad marginal (habitual en días térmicos tranquilos); `1.000–2.500 J/kg` = moderadamente inestable (térmicas potentes, aunque no descarta la tormenta); `2.500–3.500 J/kg` = muy inestable (vigilancia de sobredesarrollo); `> 3.500 J/kg` = extremadamente inestable (convección severa probable).»* Armonizar las bandas en `glosario.qmd:39`.

**Derivados afectados:** `03-meteorologia/glosario.qmd:39`, edición inglesa `en/03-meteorology/cap03-thermodynamics.qmd` y `glossary.qmd`.

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-03.md`.

---

#### [COH-01] Contradicción de seguridad en el procedimiento ante lluvia engelante (`FZRA`) y engelamiento entre cuerpo, post-it, Anki, `cap09` y glosario (cabo suelto de `TEC-03`)

**Categoría:** coherencia  
**Dimensiones afectadas:** coherencia, técnica, pedagogía, seguridad  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado *(contradicción interna y física de la inversión subcero)*; `requiere experto` *(redacción operativa definitiva en planeador, pendiente de FI(S))*  
**Ubicación:** `03-meteorologia/cap05-precipitacion.qmd:71`; `tools/anki/mazos/03-meteorologia/cap05.yml:43-44`; `03-meteorologia/cap09-peligros-para-el-vuelo.qmd:49-50, 86`; `tools/anki/mazos/03-meteorologia/cap09.yml:41-51`; `03-meteorologia/glosario.qmd:78`; `06-procedimientos-operativos/glosario.qmd:36`

> `cap05:71` (post-it): * **Lluvia Engelante (FZRA)**: ... Sal inmediatamente de esa zona (generalmente cambiando de altitud).  
> `cap05.yml:43-44`: Es una emergencia grave. Sal de la zona de inmediato, normalmente cambiando de altitud.  
> `cap09:49-50`: 1. Gira 180° y sal de la zona de nubosidad. / 2. Inicia el descenso hacia niveles con temperatura positiva. (`cap09:86`: Ante hielo, sal de la nube y baja a aire cálido.)  
> `glosario.qmd:78` (`Engelamiento`): Los planeadores no disponen de sistemas antihielo: la medida correctiva es descender a niveles de temperatura positiva.  
> *(Frente a `cap05:54`: «gira 180° hacia donde no llueve. En la lluvia engelante el aire más cálido suele estar **por encima**, y descender puede no sacarte de la capa bajo cero; si no puedes salir de ella, aterriza cuanto antes.»)*

**Problema:** Tras la corrección de `TEC-03` en `cap05:54` y `glosario.qmd:99` (`FZRA`), quedaron sin propagar cuatro puntos críticos de estudio y repaso:
1. En `cap05:71` (post-it) y `cap05.yml:43-44` (`lluvia-engelante`), la frase «generalmente / normalmente cambiando de altitud» es engañosa para un planeador sin motor: no puede subir en lluvia estratiforme para alcanzar la capa cálida superior, por lo que «cambiar de altitud» se interpreta como descender, precisamente la maniobra que puede mantenerlo dentro de la capa bajo cero.
2. En `cap09:49-50`, su post-it `:86` y `cap09.yml:46` (`actuar-ante-engelamiento`), se da como receta universal ante cualquier engelamiento «sal de la nube y baja a aire cálido», sin advertir la excepción fundamental de la lluvia engelante bajo inversión.
3. En `glosario.qmd:78` (`Engelamiento (icing)`, copiado verbatim en `06-procedimientos-operativos/glosario.qmd:36`), la medida correctiva se reduce a «descender a niveles de temperatura positiva», omitiendo tanto salir de la nube (giro de 180°) como la excepción de la `FZRA`.

**Impacto:** Dado que el alumno repasa la víspera del examen con los post-it amarillos, Anki y el glosario (y el banco de examen sale de los post-it), puede memorizar la maniobra contraproducente para la emergencia más grave de engelamiento.

**Evidencia:** FAA `AC 00-6B` (2016), §14.4 Fig. 14-4 (p. 14-4) y §18.3.7 (p. 18-5, en `recursos/fuentes/faa/faa-ac-00-6b-aviation-weather-2016.pdf`): *«Icing in freezing precipitation is especially dangerous because it often extends horizontally over a broad area and a pilot may be unable to escape it by descending to a lower altitude.»* Contraste interno directo con `03-meteorologia/cap05-precipitacion.qmd:54` y `glosario.qmd:99`. Consultado el 2026-12-11.

**Propuesta:** (1) Alinear `cap05:71` y `cap05.yml:43-44` con `cap05:54`: *«Sal de inmediato de la zona de precipitación (giro de 180° hacia donde no llueve); el aire cálido suele estar encima y descender puede no sacarte de la capa bajo cero; si no puedes salir, aterriza cuanto antes.»* (2) En `cap09:49-50`, `:86` y `cap09.yml:46`, distinguir engelamiento en nube (girar 180° para salir de nube y descender a $T > 0\text{ }^\circ\text{C}$) de lluvia engelante bajo inversión (remitiendo al cap. 5). (3) Actualizar `glosario.qmd:78` (y propagar a `06/glosario.qmd:36` y `en/`). Mantener la consulta abierta al FI(S) sobre la redacción operativa final.

**Derivados afectados:** `cap05` (post-it), `cap05.yml`, `cap09` (cuerpo y post-it), `cap09.yml`, `glosario.qmd:78`, `06-procedimientos-operativos/glosario.qmd:36`, `en/03-meteorology/` (`cap05:76`, `cap09`, `glossary:116`), `tools/anki/mazos/en/03-meteorology/`, `examenes/` (lecciones 05 y 09).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-03.md` (y `CHANGELOG-06.md`), validar con `make anki`.

---

#### [TEC-04] Título físicamente invertido en `cap06:23`: «Frentes cálidos y subsidencia pre-frontal»

**Categoría:** técnica  
**Dimensiones afectadas:** técnica, pedagogía, coherencia  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `03-meteorologia/cap06-masas-de-aire-y-frentes.qmd:23`

> ## Frentes cálidos y subsidencia pre-frontal

**Problema:** La **subsidencia** es el movimiento vertical **descendente** de una masa de aire, que la comprime, la calienta adiabáticamente, la reseca e inhibe la nubosidad (tal como enseñan correctamente `cap07:10-12` y `glosario.qmd:18`). Delante de un frente cálido (zona prefrontal) sucede exactamente el proceso físico contrario: el **ascenso gradual y prolongado** (*overrunning* / deslizamiento ascendente) del aire cálido sobre la cuña de aire frío, que produce condensación estratiforme en escala sinóptica (`Ci → Cs → As → Ns`) y lluvia continua. El texto que sigue (`cap06:25-34`) ni siquiera vuelve a mencionar la subsidencia y describe correctamente el ascenso suave. El título confunde el descenso progresivo de la *altura de las bases nubosas* al acercarse el frente con la *subsidencia atmosférica*.

**Impacto:** Graba en un encabezado principal de capítulo una confusión conceptual directa entre ascenso frontal y subsidencia, saboteando el modelo mental que el alumno necesita inmediatamente después en `cap07` (anticiclones y dorsales).

**Evidencia:** FAA `AC 00-6B` (2016), §10.2 (p. 10-4 / PDF p. 99, en `recursos/fuentes/faa/faa-ac-00-6b-aviation-weather-2016.pdf`): *«Warm fronts typically have a gentle slope, so the warm air rising along the frontal surface is gradual (see Figure 10-6). This favors the development of widespread layered or stratiform cloudiness and precipitation along, and ahead of, the front.»* Contraste con `03-meteorologia/cap07-sistemas-de-presion.qmd:10-12`. Consultado el 2026-12-11.

**Propuesta:** Renombrar `cap06:23` a `## Frentes cálidos y nubosidad estratiforme` o `## Frentes cálidos y ascenso frontal progresivo`.

**Derivados afectados:** edición inglesa `en/03-meteorology/cap06-air-masses-and-fronts.qmd` (comprobar el título correspondiente).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-03.md`.

---

#### [NOR-01] Atribución de «habilitación de vuelo instrumental» a planeadores SPL en `cap06:49` en lugar de `SFCL.215` (vuelo entre nubes)

**Categoría:** normativa  
**Dimensiones afectadas:** normativa, técnica, coherencia  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `03-meteorologia/cap06-masas-de-aire-y-frentes.qmd:49`; `tools/anki/mazos/03-meteorologia/cap06.yml:63-64`

> `cap06:49`: Entrar en IMC sin habilitación de vuelo instrumental incumple las reglas del aire —una infracción de la Ley de Seguridad Aérea, cuya gravedad depende de sus consecuencias— y es, sobre todo, una causa clásica de accidente.  
> `cap06.yml:63-64`: Entrar en IMC sin habilitación instrumental incumple las reglas del aire y es una causa clásica de accidente.

**Problema:** En la Parte SFCL (Anexo III del Reglamento de Ejecución (UE) 2018/1976) **no existe ninguna «habilitación de vuelo instrumental» (IR) para planeadores SPL**. La atribución europea que autoriza a un titular de SPL a volar un planeador dentro de nubes son las **atribuciones de vuelo entre nubes con planeadores (`SFCL.215`)**, sujetas a requisitos específicos: vuelo con motor parado, ≥ 30 h como PIC tras la SPL, curso de formación en ATO/DTO, equipamiento instrumental adicional (`SAO.IDE.105(b)`) y respeto a la normativa nacional de espacio aéreo (`AMC1 SFCL.215(a)(4)(vi)`). Además, operar en IMC bajo VFR incumple las reglas del aire (`SERA.5005(a)`) con independencia de las habilitaciones que posea el piloto si no se cumplen las reglas y autorizaciones aplicables al espacio aéreo.

**Impacto:** Enseña al aspirante a SPL una terminología de licencias de avión (Parte FCL) inexistente en Parte SFCL y oculta tanto `SFCL.215` como el requisito operativo/de espacio aéreo.

**Evidencia:** Reglamento de Ejecución (UE) 2018/1976 (`recursos/fuentes/ue/reg-2018-1976-part-sao-sfcl-consol-2021-11-15.pdf`, Anexo III, `SFCL.215`, p. 31); EASA *Easy Access Rules for Sailplanes* (`recursos/fuentes/easa/easa-easy-access-rules-sailplanes-2022-11.pdf`, `SAO.IDE.105(b)` p. 49 y `SFCL.215`/`AMC1 SFCL.215` pp. 104–106); Reglamento (UE) n.º 923/2012 consolidado a `01.05.2025` (`SERA.5005(a)`, p. 36). Consultado el 2026-12-11.

**Propuesta:** Reformular la última frase de `cap06:49`: *«Entrar en IMC operando en VFR incumple las reglas del aire (`SERA.5005`) —una infracción de la Ley de Seguridad Aérea, cuya gravedad depende de sus consecuencias—; en planeador, volar dentro de nubes exige las atribuciones específicas de vuelo entre nubes (`SFCL.215`, con motor parado e instrumentación `SAO.IDE.105 b)`) y que el espacio aéreo y la normativa nacional lo permitan. Sobre todo, la entrada inadvertida en IMC es una causa clásica de accidente.»* Actualizar `cap06.yml:63-66` en consecuencia.

**Derivados afectados:** Anki `cap06.yml` (`sera-5001-minimos-vfr`), edición inglesa `en/03-meteorology/cap06-air-masses-and-fronts.qmd` y mazo inglés.

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-03.md` y validar con `make anki`.

---

#### [PED-01] Cizalladura (*windshear*) y microrráfaga en final (`cap09`) sin procedimiento preventivo ni de actuación para planeador

**Categoría:** pedagógica  
**Dimensiones afectadas:** pedagogía, seguridad, syllabus  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado *(ausencia de pauta en el texto y doctrina en FAA AC 00-6B / GFH; cifras específicas de margen de velocidad, coherentes con Libro 06 `cap04:131` y sujetas al AFM)*  
**Ubicación:** `03-meteorologia/cap09-peligros-para-el-vuelo.qmd:72-80, 88`; `tools/anki/mazos/03-meteorologia/cap09.yml:60-68`

> L76: una pérdida de 10 kt de viento de cara en final puede acabar en un impacto contra el terreno (**crash landing**) en pocos segundos.  
> L77: Entrar en una microrráfaga durante la aproximación es extremadamente peligroso: primero el planeador experimenta una ganancia de sustentación engañosa por el viento de cara, para segundos después sufrir un hundimiento masivo por el aire descendente y el repentino viento de cola, que puede llevar a un aterrizaje forzado o accidente si no se tiene suficiente altitud y velocidad (@fig-03-cap09-cizalladura).

**Problema:** Mientras las secciones previas de `cap09` (Cb, engelamiento, estela turbulenta y rotor) culminan con recuadros claros de *Seguridad* con acciones concretas, la sección de cizalladura y microrráfaga en final describe el fenómeno pero **no dice al piloto de planeador qué hacer** antes ni durante el encuentro:
1. No indica la prevención básica en aproximación con viento fuerte, racheado o sospecha de cizalladura: aumentar la velocidad de aproximación según el AFM y la regla de corrección por viento y rachas (remitiendo explícitamente al **Libro 6 — Procedimientos operativos**, `cap04:131`).
2. No advierte contra iniciar o prolongar una aproximación cuando se observan virga, chubascos o frentes de racha alcanzando el aeródromo.
3. No advierte el error clásico y mortal ante la entrada de una microrráfaga: **no deshacerse de la energía** (no bajar el morro/velocidad ni abusar de los aerofrenos para «corregir» la subida engañosa inicial con viento de cara), pues segundos después llega el desplome con viento de cola.

**Impacto:** El alumno entiende la física de la cizalladura pero no adquiere la conducta defensiva en el tramo de vuelo donde ocurren cerca del 50 % de los accidentes de planeador (final y aterrizaje).

**Evidencia:** Lectura completa de `03-meteorologia/cap09-peligros-para-el-vuelo.qmd:72-89`; FAA `AC 00-6B` (2016, §19.6.3, Fig. 19-8 *Landing in a Microburst*, pp. 19-6 a 19-8); FAA *Glider Flying Handbook* (`FAA-H-8083-13B`, 2024, aproximación con viento y gradiente/cizalladura); coherencia con `06-procedimientos-operativos/cap04-circuitos-y-aterrizaje.qmd:131`. Consultado el 2026-12-11.

**Propuesta:** Añadir un recuadro `{.callout-warning title="Seguridad"}` al final de la sección (antes del post-it) con las tres pautas operativas (aumentar la velocidad de aproximación según el AFM y el margen por viento/racha —remitiendo al Libro 6, cap. 4—; no aproximar bajo virga o un frente de racha activo; y no regalar velocidad ni abrir aerofrenos de más ante la ganancia inicial de viento de cara en un *downburst*), y resumir la acción esencial en `cap09:88` y `cap09.yml:60-68`.

**Derivados afectados:** post-it (`cap09:88`), Anki `cap09.yml` (`cizalladura-y-downburst`), edición inglesa `en/03-meteorology/cap09-flight-hazards.qmd`, `examenes/` (si cambia el post-it).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-03.md` y validar con `make anki`.

---

#### [TEC-05] Interpretación termodinámica errónea del techo térmico respecto al LCL en el sondeo Skew-T (`cap10:130, 133`)

**Categoría:** técnica  
**Dimensiones afectadas:** técnica, pedagogía, coherencia  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `03-meteorologia/cap10-informacion-meteorologica.qmd:130, 133` (dentro de `.mas-alla`)

> L130: 2. **Techo térmico:** Traza la adiabática seca desde la temperatura máxima prevista. Donde esa línea vuelva a cruzar la curva de estado está el techo de las térmicas. La calidad del día está en **cuánto se separa de la base**: si el techo queda muy por encima del LCL, la capa convectiva es profunda y las térmicas serán potentes; si los dos casi coinciden, el vuelo térmico será débil y corto.  
> L133: Un LCL a 3.000 m con el techo a 4.000 da calles de cúmulos y un día magnífico; un LCL a 1.200 m con el techo a 1.100 da azul.

**Problema:** El razonamiento confunde la **profundidad de la capa convectiva aprovechable** (desde la elevación del terreno hasta `mín(LCL, techo seco)`) con la distancia en que la adiabática seca sobresale *por encima* del LCL:
1. Por encima del LCL, la parcela se satura y ya no sigue la adiabática seca (DALR), sino la **adiabática saturada (SALR)**, dentro de la nube (inaccesible en vuelo VFR).
2. Que el cruce seco quede cerca de un LCL alto **no** implica un día «débil y corto»: la propia figura del capítulo (`03-cap10-indices-estabilidad.jpg`, Fuentemilanos: `Elev: 1007 m`, `CU base: 2806 m`, `BL top: 3138 m`) muestra ambos niveles separados por apenas **332 m**, pero la capa convectiva mide **~1.800 m AGL** y SoarCalc predice `Cloud: 20` y `Climb: 8.2` (un día excelente de cúmulos de buen tiempo).
3. Inversamente, si la adiabática seca queda **1.000 m por encima del LCL** (`3.000 m` vs. `4.000 m`), el enfriamiento saturado será aún menor y el espesor nuboso real resultará enorme (riesgo de *cumulus congestus*, sobredesarrollo o taponamiento por estratocúmulos), y **en ningún caso** produce «calles de cúmulos» por sí solo (que requieren viento/cizalladura y una inversión techo que frene el crecimiento vertical).

**Impacto:** Enseña una regla de lectura del Skew-T físicamente falsa y directamente contradicha por el propio ejemplo gráfico situado doce líneas arriba.

**Evidencia:** Termodinámica atmosférica estándar (DALR válida sólo hasta el LCL; SALR por encima); inspección directa de `03-meteorologia/imagenes/03-cap10-indices-estabilidad.jpg` (`Elev 1007 m`, `CU base 2806 m`, `BL top 3138 m`, `Climb 8.2`); FAA *Glider Flying Handbook* (`FAA-H-8083-13B`, 2024, cap. 9, p. 9-11 sobre condiciones de calles de nubes). Consultado el 2026-12-11.

**Propuesta:** Corregir `cap10:130` y `:133`: explicar que la **profundidad de la capa convectiva utilizable** se mide desde el **terreno** hasta el menor de los dos niveles (`LCL` si hay cúmulos, o cruce de la adiabática seca si es térmica azul), y que por encima del `LCL` el aire saturado sigue la adiabática húmeda dentro de la nube: si el cruce seco queda unos cientos de metros por encima de un `LCL` alto (como en `@fig-03-cap10-indices-estabilidad`), se forman cúmulos sanos sin sobredesarrollo; si la inestabilidad continúa muy por encima del `LCL`, la nube engorda con riesgo de taponamiento o sobredesarrollo.

**Derivados afectados:** edición inglesa `en/03-meteorology/cap10-meteorological-information.qmd`. (No afecta a post-it ni Anki por estar dentro de `.mas-alla`.)

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-03.md`.

---

#### [PED-02] Ausencia total de ejemplos decodificados de TAF (y de SPECI, TREND activo, SIGMET, AIRMET y GAMET) en `cap10`

**Categoría:** pedagógica  
**Dimensiones afectadas:** pedagogía, syllabus  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `03-meteorologia/cap10-informacion-meteorologica.qmd:4-6, 14-18, 43-86, 94-100, 141-155`

> L4-5: En este capítulo aprenderás a interpretar METARs, TAFs, mapas SIGWX y sondeos termodinámicos aplicados al vuelo sin motor

**Problema:** Pese a prometer explícitamente en la apertura que el alumno aprenderá a interpretar TAF y al peso central de estos boletines en el examen SPL y en el briefing real, `cap10` **sólo decodifica un único METAR** (`LEMD 241100Z ... NOSIG=`). No muestra **ni un solo ejemplo decodificado de TAF** (el alumno nunca ve en contexto la sintaxis `DDHH/DDHH`, `BECMG DDHH/DDHH`, `TEMPO DDHH/DDHH`, `PROB30 TEMPO`, `FMDDHHMM` o `TX`/`TN`), ni de **SPECI**, ni de **TREND distinto de `NOSIG`**, ni de **SIGMET / AIRMET / GAMET** españoles. Además, la sección `Análisis de datos y toma de decisiones` (`:141-155`) no ordena el briefing prevuelo en una secuencia práctica paso a paso.

**Impacto:** El alumno que estudia el manual memoriza definiciones sueltas de `BECMG`, `TEMPO` y `PROB30` sin haber leído jamás un TAF ni un AIRMET/GAMET reales antes del examen teórico o de su primer briefing en AMA.

**Evidencia:** Lectura y búsqueda íntegra en `03-meteorologia/cap10-informacion-meteorologica.qmd` (2026-12-11); AIP España `GEN 3.5` §3.3.3 y §8.1–8.2 (`recursos/fuentes/aip/aip-espana-GEN_3_5_es.pdf`, pp. 8–9 y 38–39); rúbrica (`Propósito y alineación` y `Ejemplos y práctica`).

**Propuesta:** Añadir en `cap10`: (1) un **ejemplo completo de TAF español de 24 h** (p. ej., `TAF LEMD ... 1206/1306 ... BECMG ... TEMPO ... PROB30 TEMPO ...=`) decodificado bloque a bloque y cerrado con una decisión de vuelo a vela; (2) un ejemplo breve de **AIRMET o GAMET español** hasta `FL150` (p. ej., `LECM AIRMET ...`) conforme a AIP España GEN 3.5; y (3) un esquema de briefing prevuelo en 4–5 pasos ordenados (situación general/SWL/radar-satélite → avisos SIGMET/AIRMET/GAMET → METAR/SPECI/TAF del campo y alternos → sondeo/herramientas de vuelo a vela → comprobación visual en pista).

**Derivados afectados:** edición inglesa `en/03-meteorology/cap10-meteorological-information.qmd`.

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-03.md`.

---

### Media

#### [PED-03] Pérdida del dominio de validez («en capas bajas») de la regla barométrica lineal (`1 hPa / 30 ft`) en `cap01` y Anki

**Categoría:** pedagógica  
**Dimensiones afectadas:** pedagogía, técnica, coherencia  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `03-meteorologia/cap01-la-atmosfera.qmd:33, 36, 57, 67`; `tools/anki/mazos/03-meteorologia/cap01.yml:17-23`

> `cap01:36`: En sistema métrico, si subes 90 metros, la presión cae 10 hPa; en pies, si subes 3.000 pies, cae 100 hPa.  
> `cap01:67`: La presión cae 1 hPa por cada 30 ft **o por cada 9 metros**.

**Problema:** El cuerpo (`cap01:33`) acota la regla a «las capas bajas de la atmósfera», pero no explica que la presión cae de forma **no lineal (exponencial)** con la altitud, y la coletilla de capas bajas desaparece por completo en la Regla de oro (`:36`), el post-it (`:67`) y la tarjeta Anki (`cap01.yml:20-23`). Si el alumno aplica `1 hPa / 30 ft` hasta los `18.000 ft` de `cap01:57`, obtiene `1013 − 600 = 413 hPa`, contradiciendo el `~506 hPa` (la mitad de la presión a nivel del mar) que el propio capítulo enseña veinte líneas después.

**Impacto:** La aproximación sobrevive como regla lineal universal falsa y produce una contradicción numérica dentro del propio capítulo.

**Evidencia:** Fórmula barométrica ISA (OACI Doc 7488) y FAA *Glider Flying Handbook* (`FAA-H-8083-13B`, 2024, p. 9-3: *«Pressure does not decrease linearly with altitude»*). Recálculo ISA: `27,3 ft/hPa` a 0 ft, `29,8 ft/hPa` a 3.000 ft, `37,0 ft/hPa` a 10.000 ft y `47,9 ft/hPa` a 18.000 ft (`506,0 hPa`). Consultado el 2026-12-11.

**Propuesta:** Explicar en una frase en `cap01:33` que la caída no es lineal (a mayor altitud el aire es menos denso y hacen falta más pies para perder 1 hPa: ~27 ft a nivel del mar, ~30 ft hacia 3.000 ft, ~37 ft a 10.000 ft y ~48 ft a 18.000 ft) y conservar la acotación «en capas bajas (hasta ~5.000–6.000 ft)» en `:36`, `:67` y `cap01.yml:20-23`.

**Derivados afectados:** Anki `cap01.yml`, edición inglesa `en/03-meteorology/cap01-the-atmosphere.qmd`, `examenes/` (lección 01).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-03.md` y validar con `make anki`.

---

#### [SYL-01] Lagunas en la cobertura del epígrafe 3.2 (*Viento*) en `cap02`: *veering/backing*, variación diurna, brisa terrestre y definición básica del viento

**Categoría:** syllabus  
**Dimensiones afectadas:** syllabus, pedagogía  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `03-meteorologia/cap02-viento.qmd:8-35, 73-89`

> L33: En los últimos metros, el viento no solo será más flojo que en el circuito, sino que su dirección cruzará más hacia la baja presión.

**Problema:** Como asignatura común SPL/PPL (`AMC1 SFCL.130` epígrafe `3.2 Wind` y `SFCL.135(a)(1)(iii)`), `cap02` omite cuatro conceptos clásicos que tampoco se desarrollan de forma sistemática en ningún otro capítulo del libro:
1. **Sentido explícito de giro vertical en el hemisferio norte (*veering* / *backing*):** al descender hacia superficie, el viento amaina y **rola a la izquierda (sentido antihorario, *backing*)**; al ascender por encima de la capa de fricción, arrecia y **rola a la derecha (sentido horario, *veering*)**.
2. **Variación diurna del viento en superficie:** fortalecimiento y giro horario hacia el viento en altura durante el día por mezcla convectiva, y calma/giro antihorario nocturno al desacoplarse la capa límite.
3. **Brisa terrestre (*land breeze*) nocturna:** la otra mitad del ciclo costero de brisas (ausente en todo el libro 03).
4. **Definición y medida básica del viento:** se nombra siempre por la dirección **de procedencia**, unidades habituales (`kt`, `km/h`, `m/s`) y diferencia entre viento sostenido y racha (hoy sólo insinuado de pasada al leer el METAR en `cap10`).

**Impacto:** Riesgo de fallar preguntas estándar del examen teórico EASA sobre *veering/backing* en capa límite, variación diurna y brisa terrestre.

**Evidencia:** EASA *Easy Access Rules for Sailplanes* (`recursos/fuentes/easa/easa-easy-access-rules-sailplanes-2022-11.pdf`, `AMC1 SFCL.130` p. 65 y `SFCL.135(a)(1)(iii)` p. 76); FAA `AC 00-6B` §§7.2, 7.5, 9.4 y 15.3. Consultado el 2026-12-11.

**Propuesta:** Añadir en `cap02` (1) un párrafo introductorio sobre dirección de procedencia y unidades (`kt`, `km/h`, `m/s`, con remisión a `cap10` para norte verdadero/magnético); (2) la regla explícita de *veering*/*backing* en la sección de fricción (`:30-34`); (3) un párrafo breve de variación diurna del viento; y (4) un párrafo sobre la brisa terrestre nocturna junto a la brisa marina (`:73-89`).

**Derivados afectados:** `cap02` (cuerpo y post-it), Anki `cap02.yml`, edición inglesa `en/03-meteorology/cap02-wind.qmd`.

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-03.md`.

---

#### [COH-02] Figura del efecto Foehn desfasada tras `TEC-07` (`03-cap02-fohn-stau.jpg`) y sesgo geográfico en la Regla de oro (`cap02:70`)

**Categoría:** coherencia  
**Dimensiones afectadas:** coherencia, técnica, pedagogía, seguridad  
**Severidad:** media  
**Confianza:** alta *(desfase figura y sesgo geográfico)* / moderada *(térmicas explosivas bajo Foehn)*  
**Verificación:** parcial *(desfase de figura y «al norte» confirmados; «térmicas explosivas» bajo Foehn, `requiere experto`)*  
**Ubicación:** `03-meteorologia/imagenes/03-cap02-fohn-stau.jpg`, citada en `cap02-viento.qmd:57, 61, 66, 70`

> `cap02:57`: Por ejemplo, si el aire sale del valle de barlovento a 15 °C, condensa a 500 m y cruza una cresta a 2.000 m, vuelve al mismo nivel en sotavento a unos 22 °C.  
> `cap02:70`: ...y ves una masa de nubes estacionaria sobre la sierra al norte: estás bajo un Foehn. Las bases de nube serán muy altas y las térmicas explosivas.

**Problema:**
1. **Figura `03-cap02-fohn-stau.jpg` desincronizada tras `TEC-07`:** (a) muestra `15°C → 25°C` (+10 °C) justo debajo del ejemplo numérico que da `15 °C → 22 °C`; (b) rotula **`VIENTOS CATABÁTICOS CÁLIDOS`** en el descenso de sotavento, contradiciendo la definición de viento catabático como aire **frío** nocturno de la sección anterior (`cap02:41`); (c) dibuja un planeador volando bajo dentro de las flechas rojas descendentes de sotavento justo encima del aviso de *Seguridad* (`:66`) que manda evitar las laderas de sotavento a baja altura; (d) mantiene `FÖHN` con diéresis y `15°C`/`25°C` sin espacio.
2. **Sesgo geográfico y heurística de `cap02:70`:** «sobre la sierra **al norte**» sólo vale al sur de una cordillera con viento norte (en Anki `cap02.yml:81-82` ya se eliminó «al norte», pero quedó en el libro). Además, afirmar como regla general que bajo un Foehn activo «las térmicas [serán] explosivas» resulta discutible (el descenso adiabático cálido estabiliza niveles medios y el viento fuerte suele generar onda y rotores más que térmicas organizadas; requiere validación de FI(S)/meteorólogo).

**Impacto:** Contradicción numérica y terminológica texto–imagen, escena visual poco ejemplar en sotavento y regla de reconocimiento sesgada a una sola orientación geográfica.

**Evidencia:** Inspección visual directa de `03-cap02-fohn-stau.jpg`; contraste con `cap02:41, 57, 66` y `cap02.yml:81-82`; recálculo del ejemplo (`15 − 5×1 − 15×0,5 + 20×1 = 22,5 °C ≈ 22 °C`, o con tasas en pies: `22,3 °C`). Consultado el 2026-12-11.

**Propuesta:** Marcar `03-cap02-fohn-stau.jpg` con `.corregir` y rehacerla alineada con el ejemplo del texto (`15 °C` → `500 m` → `2.000 m` → `~22 °C`), cambiar «vientos catabáticos cálidos» por «viento descendente cálido y seco (Foehn)», unificar `Foehn` y espacios en `°C`, y retirar el planeador de la descendente baja de sotavento. En `cap02:70`, cambiar «al norte» por «a barlovento» y someter «térmicas explosivas» a criterio de FI(S) de montaña / meteorólogo.

**Derivados afectados:** figura `03-cap02-fohn-stau.jpg`, nueva ficha en `prompts/`, Anki `cap02.yml`, edición inglesa `en/03-meteorology/cap02-wind.qmd`.

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-03.md`.

---

#### [PED-04] Saltos de secuencia pedagógica (`cap02`/`cap03`), Ley de Buys Ballot absoluta y curva «Ambiente» a 24 °C en `@fig-03-cap03-base-cumulos-dalr-nca`

**Categoría:** pedagógica  
**Dimensiones afectadas:** pedagogía, coherencia  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** confirmado *(salvo la preferencia didáctica de orden de secciones, `no aplicable`)*  
**Ubicación:** `03-meteorologia/cap02-viento.qmd:23, 57`; `03-meteorologia/cap03-termodinamica.qmd:15-26, 34-40`; `tools/figuras/03_meteorologia.py:407-415`

> `cap02:23`: en el hemisferio norte, si te pones de espaldas al viento, el centro de baja presión siempre estará a tu lado izquierdo.  
> `cap02:57`: asciende enfriándose primero al ritmo DALR (3 °C/1.000 ft)... a solo 1,5 °C/1.000 ft (SALR)... Por ejemplo, si el aire sale del valle de barlovento a 15 °C, condensa a 500 m y cruza una cresta a 2.000 m, vuelve al mismo nivel en sotavento a unos 22 °C.

**Problema:**
1. **Prerrequisitos adelantados sin definir:** `cap02:57` razona con `DALR`, `SALR` y `calor latente` un capítulo antes de explicarlos (`cap03:25-26`) sin remitir al capítulo 3; y da las tasas en **pies** (`3` y `1,5 °C/1.000 ft`) pero plantea el ejemplo inmediato en **metros** (`500 m` y `2.000 m`) sin incluir las tasas métricas (`1` y `0,5 °C/100 m`) ni los pasos intermedios (`15 → 10 → 2,5 → 22,5 °C`). De modo parecido, `cap03:15-19` clasifica la estabilidad con cifras DALR/SALR y muestra `@fig-03-cap03-estabilidad` (`20 → 11 °C` a `3.000 ft`) *antes* de definir el proceso adiabático y el DALR en `:21-26` (y el panel B tiene `ELR = 2,33 °C/1.000 ft`, estable para aire seco / condicionalmente inestable, no absolutamente estable).
2. **Buys Ballot con «siempre» (`cap02:23`):** oculta que en superficie la fricción desplaza la baja a la izquierda y *ligeramente adelantada* (~30°), y que la regla aplica al viento sinóptico, no a brisas locales ni efectos del relieve.
3. **Curva «Ambiente» en `03-cap03-base-cumulos-dalr-nca.png`:** aunque la aritmética de la burbuja (`26 → 14 °C`), el punto de rocío (`16 → 14 °C`) y el SALR (`14 → 9,5 °C`) es exacta, la línea gris `Ambiente` arranca en `24 °C` en 0 ft (2 °C menos que la `T = 26 °C` llamada «temperatura ambiente en tierra» en `cap03:34`) sin que ni el texto ni el pie expliquen que la burbuja térmica despega ~2 °C más cálida que el entorno.

**Impacto:** Eleva la carga cognitiva en el primer contacto con la termodinámica y hace que un alumno atento dude al cotejar la tabla/texto con los gráficos.

**Evidencia:** Lectura secuencial de `cap02` y `cap03`; FAA *Glider Flying Handbook* (2024, p. 9-9: define proceso adiabático y DALR antes de Fig. 9-10); inspección de `tools/figuras/03_meteorologia.py:407-415`. Consultado el 2026-12-11.

**Propuesta:** (1) En `cap02:57`, remitir al Capítulo 3, dar las equivalencias métricas (`1` y `0,5 °C/100 m`) y desglosar en una línea el cálculo de `15 → 10 → 2,5 → ~22 °C`; (2) en `cap02:23` (y `cap02.yml`), matizar «siempre» por viento sinóptico y ligero adelanto en superficie por fricción; (3) en `cap03`, introducir el proceso adiabático/DALR/SALR antes de la clasificación de estabilidad (o explicar brevemente `@fig-03-cap03-estabilidad` indicando que la parcela es seca); (4) aclarar en el pie de `@fig-03-cap03-base-cumulos-dalr-nca` por qué la curva ambiente parte de `24 °C` (burbuja 2 °C más cálida al despegar) o hacerla partir de `26 °C` con un tramo superadiabático inicial, y añadir `AGL` al ejemplo `cap03:38`.

**Derivados afectados:** `cap02`, `cap03`, `cap02.yml`, `tools/figuras/03_meteorologia.py`, `en/03-meteorology/`.

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-03.md`.

---

#### [COH-03] Desalineación sistemática cuerpo ↔ post-it ↔ Anki tras los añadidos recientes y falta de etiqueta «Más allá del examen» en `cap03.yml`

**Categoría:** coherencia  
**Dimensiones afectadas:** coherencia, pedagogía, syllabus  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `cap01:63-70` y `cap01.yml`; `cap03.yml:60-127`; `cap04:68-75` y `cap04.yml`; `cap05:66-73` y `cap05.yml`; `cap06:76-83` y `cap06.yml`; `cap08:46-53, 80` y `cap08.yml:41-47`; `cap10:3-6, 22, 104-110, 146, 159-161` y `cap10.yml:19-25, 87-96`

> `cap04:71`: Los **Cirros** altos suelen anunciar un frente (mal tiempo en 24-48h). *(plazo ausente del cuerpo)*  
> `cap08:80` / `cap08.yml:45-47`: La primavera ofrece inestabilidad y buen vuelo local. El verano trae techos altos y tormentas secas de calor. El otoño suele traer lluvias y DANA. *(falta el invierno; «tormentas secas de calor» ausente del cuerpo)*  
> `cap10:159` / `cap10.yml:22-23`: CAVOK indica visibilidad ≥ 10 km, sin nubes por debajo de 5.000 ft y sin Cb ni TCU **a cualquier nivel** *(falta «sin fenómenos meteorológicos significativos»)*

**Problema:**
1. **Contenidos troncales añadidos en la corrección anterior ausentes de post-it y Anki:**
   - `cap01` (`SYL-01`): composición, capas/tropopausa y altitudes de presión/densidad.
   - `cap02`: nueva sección de calles de nubes y convergencias del relieve.
   - `cap05` (`SYL-02`): formación de precipitación (Bergeron/coalescencia), nube–tipo de precipitación y gránulos de hielo (`cap05.yml` sólo tiene 4 tarjetas).
   - `cap06` (`TEC-20`, `TEC-30`, `TEC-31`): oclusión fría vs. cálida, frente estacionario y clasificación `Tm/Tc/Pm/Pc/A`.
   - `cap10` (`SYL-03`): el nuevo apartado `Radar, satélite y mapas del tiempo` (`:104-110`) falta en la apertura, en el post-it y en `cap10.yml`.
2. **Contenido en post-it/Anki que contradice o desborda el cuerpo:**
   - `cap04:71` y `cap04.yml:15` introducen el plazo «24-48h» para cirros que no existe en el cuerpo de `cap04` (y omiten los pisos OMM y los umbrales `FG`/`BR`/`HZ`).
   - `cap08:46-53, 80` y `cap08.yml:41-47` prometen cubrir «cada estación» (`:5-6`) pero omiten por completo el **invierno** (anticiclón invernal, nieblas de radiación e inversiones frente a días de onda), e introducen «tormentas secas de calor» en post-it/Anki (el cuerpo habla de «tormentas de evolución», que en la Península suelen descargar lluvia intensa y granizo).
   - `cap10:159` y `cap10.yml:22-23` omiten la cuarta condición obligatoria de **`CAVOK`** (**sin fenómenos meteorológicos significativos** —p. ej., `9999 MIFG NSC` no es `CAVOK`—, además de la cláusula de MSA más alta); y `cap10:22` llama a `CAVOK` «condiciones VFR óptimas» olvidando que puede coexistir con viento cruzado de 40 kt y turbulencia severa.
3. **Mezcla de «Más allá del examen» con el núcleo en `cap03.yml` y `cap10`:**
   - En `cap03.yml:60-127`, **6 de las 11 tarjetas** evalúan índices avanzados (TT, K, CAPE, LI) sin ninguna etiqueta diferenciadora que permita al alumno postergarlas, contradiciendo el aviso de `cap03:81`.
   - En `cap10`, los sondeos están en `.mas-alla` (`:115`), pero la apertura (`:4-5`), el núcleo (`:146`), el post-it (`:161`) y `cap10.yml:91` los integran como materia básica sin aclararlo.

**Impacto:** El alumno que repasa con post-it, Anki y cuestionarios web (generados desde los post-it) deja fuera bloques troncales del syllabus (`3.1`, `3.5`, `3.6`, `3.8`, `3.10`), memoriza un `CAVOK` incompleto y dedica la mitad del mazo de `cap03` a materia fuera de examen.

**Evidencia:** Cotejo sistemático de aperturas, cuerpos, post-it y los 10 mazos Anki; Reglamento (UE) 2017/373 art. 2 def. 37 y `MET.TR.200` (pp. 21, 242); AEMET PIB-M 2022 p. 15 (`9999 MIFG NSC`); IGN *Atlas Nacional de España* cap. 4 Clima (2020, p. 12). Consultado el 2026-12-11.

**Propuesta:** (1) Llevar a los post-it y a nuevas tarjetas Anki (sin renombrar ningún `id` existente) los contenidos troncales de `SYL-01`, `SYL-02`, `SYL-03`, `cap04` (pisos OMM y `FG/BR/HZ`), `cap06` (oclusión fría/cálida, frente estacionario, masas de aire) y el **invierno** en `cap08` (sustituyendo «tormentas secas de calor» por «tormentas de evolución»); (2) completar `CAVOK` en `cap10:159` y `cap10.yml:22-23` con «sin tiempo significativo» y matizar `:22` (no informa de viento ni turbulencia); (3) añadir una etiqueta `Mas-alla-del-examen` a las 6 tarjetas de índices en `cap03.yml` y marcar el sondeo como apoyo de vuelo de distancia en `cap10:146, 161` y `cap10.yml:91`.

**Derivados afectados:** post-it de `cap01`, `cap04`, `cap05`, `cap06`, `cap08`, `cap10`; mazos Anki ES y EN; `examenes/`; `en/03-meteorology/`.

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-03.md` y validar con `make anki`.

---

#### [COH-04] Cabos sueltos de sincronía entre capítulos y `glosario.qmd` (y errata gramatical «e engelamiento»)

**Categoría:** coherencia  
**Dimensiones afectadas:** coherencia, técnica, editorial  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `03-meteorologia/cap03-termodinamica.qmd:26, 157, 164, 182`; `tools/anki/mazos/03-meteorologia/cap03.yml:111`; `03-meteorologia/glosario.qmd:30, 60, 83, 87, 108, 123, 132, 150, 180, 186`

> `glosario.qmd:60` (`Cumulonimbus`): La distancia de seguridad recomendada es de al menos 10–20 NM.  
> `glosario.qmd:87` (`Frente cálido`): ...techos nubosos bajos y estabilidad: condiciones operativas pobres para el vuelo a vela. Sus precursores son los cirros descendentes...  
> `glosario.qmd:108` (`Granizo`): Granos de más de 2 cm de diámetro pueden perforar la cúpula...  
> `glosario.qmd:186` (`SIGWX`): zonas de turbulencia e engelamiento

**Problema:** Nueve cabos sueltos tras las correcciones de noviembre–diciembre:
1. **`glosario.qmd:60` (`Cumulonimbus`):** mantiene `10–20 NM` frente a `al menos 20 NM` (orientación FAA para tormentas severas) en `cap04:38` y `cap09:11, 84`.
2. **`glosario.qmd:87` (`Frente cálido`):** conserva «y estabilidad» sin la salvedad de posibles **Cb embebidos** si el aire cálido es inestable (`TEC-19`, `cap06:34`), y dice «cirros descendentes» (desciende la base de la secuencia nubosa, no los cirros).
3. **`glosario.qmd:108` (`Granizo`):** mantiene «más de 2 cm» frente a «algo más de 1 cm» (1/2 in = 1,27 cm, `FAA AC 00-24C` §7) en `cap09:14` (`TEC-23`).
4. **`glosario.qmd:30` (`Brisa anabática`):** restringe el fenómeno a «vertientes orientadas al **sur**», contradiciendo `cap02:40` («orientadas al sol») y `cap08:34` («laderas orientadas al este» por la mañana).
5. **`glosario.qmd:123, 150` (`LCL` y `NCA`):** `LCL` sigue empezando por «**Altitud**» y ninguna de las dos entradas aclara que la fórmula `(T − Td) × 400` da **altura sobre el aeródromo (AGL)** (`TEC-10`).
6. **`glosario.qmd:132` (`Línea de convergencia`):** mantiene «ascendencias continuas y regulares, ideales» sin reflejar la turbulencia y la extinción de térmicas tras la brisa marina (`TEC-08`).
7. **`cap03:26` y `glosario.qmd:180` (`SALR`):** la variabilidad del SALR con el frío y la altura (`PED-05`) llegó al post-it (`cap03:182`) y a Anki, pero falta en el cuerpo `cap03:26` y en el glosario.
8. **`cap03:157` y `cap03.yml:111` vs. `cap03:164` (`TT`):** `TT = 48` sigue solapado entre «día termonuclear: 44–48» y la tabla resumen («buen día: 44–47», «alarma tormenta: 48 o más») (`COH-02` histórico).
9. **`glosario.qmd:83` y `:186`:** la entrada se titula `Estabilidad condicional` cuando el texto (`cap03:17`), Anki (`cap03.yml:17`) y el glosario inglés usan **`Inestabilidad condicional`**; y `:186` contiene el error gramatical `turbulencia e engelamiento` → `turbulencia y engelamiento`.

**Impacto:** El alumno encuentra contradicciones concretas de cifras, seguridad y terminología al saltar entre los capítulos y el glosario.

**Evidencia:** Lectura comparada de `cap02`, `cap03`, `cap04`, `cap06`, `cap08`, `cap09`, `cap03.yml` y `glosario.qmd` (2026-12-11).

**Propuesta:** Sincronizar los nueve puntos en `03-meteorologia/glosario.qmd`, `cap03:26, 157` y `cap03.yml:111`, propagándolos a `en/03-meteorology/glossary.qmd` y capítulos ingleses.

**Derivados afectados:** `03-meteorologia/glosario.qmd`, `cap03`, `cap03.yml`, `en/03-meteorology/`.

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-03.md` y validar con `make anki`.

---

#### [COH-05] Desajustes en pies, rótulos y lectura guiada de figuras (`cap04`, `cap09`, `cap10`) y rotor invisible en `cap04:65`

**Categoría:** coherencia  
**Dimensiones afectadas:** coherencia, pedagogía, técnica  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `cap04:12, 58-65` (`03-cap04-familias-nubes-perfil.png`, `03-cap04-onda-montana.jpg`); `cap09:68-70` (`03-cap09-flujo-crestas.jpg`); `cap10:89-92, 102, 119` (`03-cap10-sigwx.png`, `03-cap10-indices-estabilidad.jpg`)

> `cap04:12`: ![Perfil vertical de las cuatro familias de nubes con altitudes de base aproximadas.](imagenes/03-cap04-familias-nubes-perfil.png)  
> `cap04:65`: Bajo la zona de onda, a baja altura, se esconde el **rotor**: un cilindro de turbulencia giratoria muy violento que se delata visualmente por fractocúmulos deshilachados e inestables.

**Problema:** Cinco desajustes texto–imagen detectados en la inspección visual directa de las 26 figuras:
1. **`cap04:12` (`03-cap04-familias-nubes-perfil.png`):** tras `TEC-16`, el texto (`:14`) y la nueva figura usan **tres pisos** según **altura** (`Altura (km)`) más desarrollo vertical, pero el pie sigue diciendo «**cuatro familias**» y «**altitudes** de base» (la OMM clasifica por altura sobre el suelo, no altitud AMSL). Además, en la figura nueva `Nimboestratos (Ns)` está dibujado con silueta abombada cumuliforme en vez de capa estratiforme difusa.
2. **`cap04:58-65` (`03-cap04-onda-montana.jpg`):** (a) la figura rotula **`CCLS`** en lugar de la sigla aeronáutica estándar **`CCSL`** (*Cirrocumulus Standing Lenticular*, frente al orden inglés mantenido en `ACSL`); (b) el texto no enseña a leer el panel izquierdo (perfil de temperatura, viento creciente y `Capa estable`) ni los rótulos `Nube de casquete` y `Nube rodillo` (frente a «rotor» en el texto); (c) `cap04:65` y `cap04.yml:75` presentan el rotor como si siempre se delatara por fractocúmulos, omitiendo que **en aire seco («onda azul») el rotor es completamente invisible** e igual de violento (como sí advierte `cap09:87` y `FAA AC 00-6B` §17.3).
3. **`cap09:70` (`03-cap09-flujo-crestas.jpg`):** los paneles `A`, `B` y `C` (cresta afilada, meseta y sierra dentada) no se explican ni en el pie ni en el texto (cabo suelto de `COH-09`).
4. **`cap10:102` (`03-cap10-sigwx.png`):** la nueva carta oficial de AEMET (`QGQE70LEMM`) es excelente, pero su leyenda **B** dice `cima/base en hectopiés AMSL (030 = 3.000 ft, 080 = 8.000 ft)` cuando en la etiqueta señalada (`030-080 / 005-040`) tanto `030` como `080` son **cimas** (las bases son `005-040`); la leyenda **C** pone `V5 = 1.000–5.000 m; «=» bruma` frente al cajetín `1000m ≤ V < 5000m` y «neblina» en `cap10:25`; y el texto `:89` habla de frentes aunque la jornada concreta del 11/12/2026 no tiene ninguno dibujado (conviene aclararlo en el pie).
5. **`cap10:119` (`03-cap10-indices-estabilidad.jpg`):** la captura de Windy/SoarCalc/flyXC presenta artefactos notorios de reescalado con IA (`5oarCalc`, `Temperatare`, `Vionus`, `Satallte`, `60 kη/h`, topónimos distorsionados) y rotula `2806 m` sin aclarar que es **AMSL** (con `Elev: 1007 m`, son `~1.800 m AGL`).

**Impacto:** Fricciones concretas al interpretar cinco figuras didácticas clave y falsa sensación de seguridad si no se ven fractocúmulos bajo onda seca.

**Evidencia:** Inspección visual directa de todas las imágenes; WMO *International Cloud Atlas* §2.2.1.2 Table 6 y §2.3.6.1; FAA `AC 00-6B` §17.3 (p. 17-4); `tools/figuras/03_meteorologia.py:702, 831, 836`. Consultado el 2026-12-11.

**Propuesta:** (1) Corregir el pie `cap04:12` («Los diez géneros de nubes de la OMM en sus tres pisos de altura en latitudes medias y desarrollo vertical») y suavizar la silueta de `Ns` al regenerar; (2) añadir en `cap04:60-65` y `cap04.yml:75` el aviso de **rotor invisible en aire seco** y 2–3 líneas de lectura de `@fig-03-cap04-nubes-onda-montana`, y corregir `CCLS` → `CCSL` en la imagen; (3) explicar los paneles A, B y C en el pie de `cap09:70`; (4) afinar las leyendas B y C en `tools/figuras/03_meteorologia.py:831-836` (`030–080` = cimas, `005–040` = bases; `V5 = 1.000 a < 5.000 m; «=» neblina`) y avisar en el pie que es una jornada sin frentes; (5) sustituir `03-cap10-indices-estabilidad.jpg` por una captura nativa limpia sin reescalado IA (aclarando `AMSL`).

**Derivados afectados:** `cap04`, `cap04.yml`, `cap09`, `cap10`, `tools/figuras/03_meteorologia.py`, figuras correspondientes y edición inglesa `en/03-meteorology/`.

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-03.md`.

---

#### [TEC-06] Imprecisiones técnicas localizadas en el Bloque 2 (`cap05:64`, `cap06:66, 70`, `cap07:44`)

**Categoría:** técnica  
**Dimensiones afectadas:** técnica, pedagogía, coherencia  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `03-meteorologia/cap05-precipitacion.qmd:64`; `03-meteorologia/cap06-masas-de-aire-y-frentes.qmd:66, 70`; `03-meteorologia/cap07-sistemas-de-presion.qmd:44`

> `cap05:64`: Estas corrientes descendentes localizadas pueden alcanzar velocidades de descenso que superan la capacidad de ascenso del planeador.  
> `cap06:66`: Pm: húmedo, post-frontal clásico, bases de cúmulos bajas pero térmicas presentes. *(frente a `cap06:70`: «esta masa [Pm] genera... bases altas... como orientación, bases de 5.000-7.000 ft»)*  
> `cap07:44`: En el mapa se reconoce como una curva en 'U' o 'V' de las isobaras apuntando hacia el ecuador.

**Problema:**
1. **`cap05:64` (calco de avión con motor):** un planeador sin motor no tiene «capacidad de ascenso» propia (en aire en calma siempre desciende). En una microrráfaga el peligro es la suma de una descendente intensa y la pérdida brusca de velocidad aerodinámica por cizalladura (viento de cara → viento de cola).
2. **`cap06:66` vs. `:70` (contradicción interna sobre `Pm`):** a cuatro líneas de distancia se describen las bases de la masa polar marítima (`Pm`) como «bajas» en la tabla y como «altas (5.000–7.000 ft)» en el párrafo siguiente, sin explicar la **modificación continental** (bajas al entrar húmeda por la fachada atlántica, más altas al recalentarse y secarse relativamente sobre la Meseta interior).
3. **`cap07:44` (orientación de vaguada):** una vaguada no «apunta hacia el ecuador» por definición; en el mapa sinóptico se reconoce como una lengua o curva en «U»/«V» de las isobaras que **sobresale desde la baja presión hacia presiones más altas** (pudiendo orientarse en cualquier punto cardinal, incluidas vaguadas invertidas hacia el norte).

**Impacto:** Introduce un modelo físico impropio del vuelo sin motor, una contradicción inmediata en el estudio de `Pm` y una regla geométrica falsa para leer cartas sinópticas.

**Evidencia:** FAA `AC 00-6B` §5.2.5.1 Tabla 5-2 y Fig. 5-7 (pp. 5-6 y 5-7), §10.1.2 (p. 10-2) y §19.6.3 (pp. 19-6 a 19-7); FAA *Glider Flying Handbook* (2024, p. 268). Consultado el 2026-12-11.

**Propuesta:** (1) Reformular `cap05:64`: «alcanzan velocidades verticales muy superiores a cualquier ascendencia aprovechable y, combinadas con la cizalladura cerca del suelo, desploman el ángulo de planeo y la velocidad indicada»; (2) en `cap06:66`, precisar «bases bajas cerca de la costa, que suben al recalentarse tierra adentro» enlazándolo con `:70`; (3) en `cap07:44`, cambiar «apuntando hacia el ecuador» por «que sobresale desde la baja hacia presiones más altas (la presión en el eje es menor que a ambos lados)».

**Derivados afectados:** `en/03-meteorology/` (`cap05`, `cap06`, `cap07`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-03.md`.

---

#### [NOR-02] Omisión de las bandas de altitud superiores de clase G en `SERA.5001` (`cap06:49` y Anki)

**Categoría:** normativa  
**Dimensiones afectadas:** normativa, pedagogía, syllabus  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `03-meteorologia/cap06-masas-de-aire-y-frentes.qmd:49`; `tools/anki/mazos/03-meteorologia/cap06.yml:57-66`

> En espacio aéreo de clase G, por debajo de 3.000 ft AMSL o 1.000 ft sobre el terreno —el mayor de los dos valores—, la visibilidad mínima general es de **5 km**, volando libre de nubes y con la superficie a la vista.

**Problema:** El recuadro *Normativa* explica con gran acierto la banda baja de clase G y la regla española de 5 km (`RD 1180/2018, art. 30`), pero omite las dos bandas superiores en las que habitualmente vuela un planeador en térmica y onda (el propio `cap06:70` cita bases de `5.000–7.000 ft`):
- Por encima de `3.000 ft AMSL` / `1.000 ft AGL` y por debajo de `10.000 ft AMSL` (`FL100`): visibilidad mínima **5 km** y separación de nubes de **1.500 m horizontal / 300 m (1.000 ft) vertical**.
- A `10.000 ft AMSL` (`FL100`) o por encima: visibilidad mínima **8 km** y la misma separación de nubes (`1.500 m H / 1.000 ft V`).
Además, el límite literal de `SERA.5001` incluye la frontera («**A** 900 m (3.000 ft) AMSL **o por debajo**, o **a** 300 m (1.000 ft) sobre el terreno»).

**Impacto:** El alumno puede creer erróneamente que en espacio aéreo clase G basta mantenerse «libre de nubes» a cualquier altitud, incumpliendo la separación vertical de 1.000 ft bajo bases de cúmulos a 5.000–7.000 ft.

**Evidencia:** Reglamento de Ejecución (UE) n.º 923/2012 consolidado a `01.05.2025`, `SERA.5001` Tabla S5-1 (p. 36, en `recursos/fuentes/ue/reg-923-2012-sera-consol-2025-05-01.pdf`); EASA *Easy Access Rules for SERA* (ago. 2025, p. 62). Consultado el 2026-12-11.

**Propuesta:** Ajustar «a 3.000 ft AMSL o por debajo, o a 1.000 ft sobre el terreno» y añadir una frase con las bandas superiores de clase G (por encima de ese umbral y bajo FL100: 5 km + 1.500 m H / 1.000 ft V de las nubes; desde FL100: 8 km + igual separación). Reflejarlo en `cap06.yml:57-66`.

**Derivados afectados:** Anki `cap06.yml`, edición inglesa `en/03-meteorology/cap06-air-masses-and-fronts.qmd`.

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-03.md` y validar con `make anki`.

---

#### [TEC-07] Imprecisiones técnicas en `cap08` y `cap09`: «Convergencia Pirenaica» como onda, vertiente de sotavento del rotor y *roll cloud* vs. *shelf cloud*

**Categoría:** técnica  
**Dimensiones afectadas:** técnica, pedagogía, seguridad  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `03-meteorologia/cap08-climatologia.qmd:23, 36`; `03-meteorologia/cap09-peligros-para-el-vuelo.qmd:15`

> `cap08:23`: Es especialmente destacable la **Onda de Montaña** en el Sistema Central (zonas míticas como Fuentemilanos, Santo Tomé, Pedro Bernardo o Arcones) y en la potente "Convergencia Pirenaica".  
> `cap08:36`: con viento de componente norte en el Sistema Central o con Tramontana en el Pirineo, el rotor puede situarse exactamente sobre la vertical del aeródromo a alturas de circuito.  
> `cap09:15`: el profundo oscurecimiento de avance abovedado en la base (**roll cloud**)

**Problema:**
1. **`cap08:23` (onda vs. convergencia):** presenta la «Convergencia Pirenaica» como si fuera una manifestación de **onda de montaña**, mezclando dos mecanismos físicos distintos (oscilación gravitatoria laminar a sotavento vs. convergencia convectiva de flujos).
2. **`cap08:36` (barlovento/sotavento):** en el Sistema Central, los dos aeródromos de vuelo a vela citados en `:23` (Fuentemilanos y Santo Tomé del Puerto) están en la **vertiente norte**; con viento de componente norte quedan a **barlovento** (su rotor peligroso aparece con componente sur), mientras que el viento norte sitúa el rotor en la vertiente **sur**. Decir «sobre la vertical del aeródromo» sin precisar «cuando el campo queda a sotavento de la cordillera» puede hacer anticipar el rotor en el lado erróneo.
3. **`cap09:15` (*shelf cloud* vs. *roll cloud*):** la cuña o bóveda oscura **adosada a la base** del cumulonimbo es la nube estante (**shelf cloud**), no la **roll cloud** (tubo horizontal separado de la base de la tormenta).

**Impacto:** Confunde mecanismos de sustentación, orientación de peligro a sotavento en aeródromos reales y terminología estándar de nubes *arcus*.

**Evidencia:** FAA `AC 00-24C` §6.k y §6.m (p. 4) y `AC 00-6B` §19.6.4 Fig. 19-9 (p. 19-8); FAA *Glider Flying Handbook* (2024, pp. 9-19 a 9-21, Fig. 9-22); coordenadas de Fuentemilanos (`N40°53' W004°14'`, vertiente NW de Guadarrama) y Santo Tomé del Puerto (vertiente N de Somosierra). Consultado el 2026-12-11.

**Propuesta:** (1) En `cap08:23`, citar la onda en el Sistema Central (Fuentemilanos, Santo Tomé) y en los Pirineos (Santa Cilia/Jaca, La Cerdanya, Lumbier), separando las convergencias pirenaicas en el bloque convectivo; (2) en `cap08:36`, precisar «cuando el aeródromo queda a sotavento de la cordillera —vertiente sur del Sistema Central con viento norte, vertiente norte (Fuentemilanos, Santo Tomé) con viento sur, o vertiente sur pirenaica con Tramontana—»; (3) en `cap09:15`, cambiar `(**roll cloud**)` por `(nube estante o **shelf cloud**, y en ocasiones una **roll cloud** desprendida delante del frente de racha)`.

**Derivados afectados:** edición inglesa `en/03-meteorology/` (`cap08`, `cap09`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-03.md`.

---

#### [NOR-03] Omisión de `SAO.OP.140` (escarcha y contaminantes en tierra, ausente en toda la colección) y precisión normativa pendiente en `cap10:143` (`SAO.OP.120 b)`, `SAO.OP.135`, `SERA.2010 b)`)

**Categoría:** normativa  
**Dimensiones afectadas:** normativa, seguridad, syllabus, coherencia  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `03-meteorologia/cap09-peligros-para-el-vuelo.qmd:35-54`; `03-meteorologia/cap10-informacion-meteorologica.qmd:143`

> `cap10:143`: Antes de salir a pista, estudiar los informes y pronósticos disponibles es obligatorio (SERA.2010 b); cruzar varias fuentes es prudente.

**Problema:**
1. **Escarcha en tierra (`SAO.OP.140`) ausente en toda la colección:** `cap09` explica los depósitos de hielo en vuelo, pero omite la situación más frecuente en mañanas frías de invierno en la Meseta: la **escarcha o hielo en tierra antes del despegue** (`SAO.OP.140`, *Ice and other contaminants – ground procedures*: el piloto al mando sólo podrá iniciar el despegue si el planeador está libre de cualquier depósito que pueda afectar adversamente al rendimiento o la controlabilidad, salvo lo permitido en el AFM). El barrido por los nueve libros confirma que `SAO.OP.140` no aparece en ningún otro volumen. También conviene mencionar la escarcha en la cúpula al descender con el planeador muy frío (*cold-soaked*) tras un vuelo de onda.
2. **Ámbito de `SERA.2010(b)` y ausencia de `SAO.OP.120(b)`/`SAO.OP.135` en `cap10:143`:** la obligación estricta de «estudio minucioso de los informes y pronósticos» de `SERA.2010(b)` rige para **vuelos que no se limiten a las inmediaciones de un aeródromo** (tal como ya acota `cap10:100`). Para todo vuelo en planeador (incluido el local), las obligaciones específicas están en **`SAO.OP.120(b)`** y **`SAO.OP.135`** (comprobar antes y durante el vuelo que la meteorología permite completarlo con una opción de aterrizaje seguro), referencias que ya incorporó el banco de examen (`seguimiento-libro-03.md:88`) pero que `cap10` aún no cita.

**Impacto:** El alumno no aprende una prohibición vinculante diaria del *Sailplane Rule Book* (`SAO.OP.140`) ni las referencias Part-SAO exactas del briefing que aparecen en el banco de preguntas.

**Evidencia:** EASA *Easy Access Rules for Sailplanes* (`recursos/fuentes/easa/easa-easy-access-rules-sailplanes-2022-11.pdf`, `SAO.OP.120(b)` y `SAO.OP.135` p. 42, `SAO.OP.140` p. 43); Reglamento (UE) n.º 923/2012 consolidado a `01.05.2025`, `SERA.2010(b)` (p. 23); FAA `AC 00-6B` §18.3.4 (*cold-soaked*) y §18.3.9 (p. 18-6); búsqueda en los 9 libros (`grep` sin coincidencias de `SAO.OP.140`). Consultado el 2026-12-11.

**Propuesta:** (1) Añadir en `cap09` (sección de engelamiento) un párrafo breve sobre escarcha/hielo en tierra citando `SAO.OP.140` y una línea sobre escarcha en cúpula al descender desde aire frío de onda; (2) precisar `cap10:143` citando `SAO.OP.120(b)`, `SAO.OP.135` y el alcance exacto de `SERA.2010(b)` (familiarización general en todo vuelo; estudio minucioso de informes y pronósticos cuando se sale de las inmediaciones del aeródromo).

**Derivados afectados:** `cap09`, `cap10`, `en/03-meteorology/`.

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-03.md`.

---

#### [TEC-08] Regla incompleta de `PROB30`/`PROB40` en TAF (`cap10:18`: omite `TEMPO`)

**Categoría:** técnica  
**Dimensiones afectadas:** técnica, normativa  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `03-meteorologia/cap10-informacion-meteorologica.qmd:18`

> `PROB30` y `PROB40`: probabilidad del 30 % o del 40 % de que ocurra lo que sigue. **Son los dos únicos que existen**: si la probabilidad llega al 50 % el fenómeno se codifica como cambio (`BECMG` o `FM`), y por debajo del 30 % no se codifica en absoluto.

**Problema:** Al llegar al 50 % de probabilidad, una fluctuación temporal se codifica como **`TEMPO`** (sin `PROB`), no únicamente como `BECMG` o `FM` (los cambios permanentes). Omitir `TEMPO` deja incompleta la relación entre `PROB30 TEMPO` / `PROB40 TEMPO` y `TEMPO`.

**Impacto:** El alumno puede creer que un grupo `TEMPO` en un TAF tiene distinta probabilidad umbral o que al llegar al 50 % siempre pasa a `BECMG`/`FM`.

**Evidencia:** Reglamento de Ejecución (UE) 2017/373 consolidado a `04.10.2026`, Anexo V, `MET.TR.220(f)(2)–(5)` y `MET.TR.220(g)` (`recursos/fuentes/ue/reg-2017-373-ats-ais-met-consol-2026-10-04.pdf`, pp. 255–256 y Apéndice 3 p. 272). Consultado el 2026-12-11.

**Propuesta:** Sustituir `(`BECMG` o `FM`)` por `(`BECMG`, `TEMPO` o `FM`, según la naturaleza del cambio)`.

**Derivados afectados:** edición inglesa `en/03-meteorology/cap10-meteorological-information.qmd`.

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-03.md`.

---

#### [PED-05] Heurísticas operativas demasiado rígidas sin dominio de validez (`cap03:173`, `cap07:25`, `cap10:64, 85`)

**Categoría:** pedagógica  
**Dimensiones afectadas:** pedagogía, técnica, seguridad  
**Severidad:** media  
**Confianza:** alta *(`cap07:25`, `cap10:64, 85`)* / moderada *(`cap03:173`)*  
**Verificación:** parcial *(`cap07:25` y `cap10:64, 85` confirmados; hora de aterrizaje `cap03:173` `requiere experto` FI(S))*  
**Ubicación:** `cap03-termodinamica.qmd:173` (`cap03.yml:119-127`); `cap07-sistemas-de-presion.qmd:25` (`cap07.yml:47-55`); `cap10-informacion-meteorologica.qmd:64, 85`

> `cap07:25`: si España está bajo una dorsal o anticiclón (H), planifica vuelo de distancia; si hay una vaguada o borrasca acercándose, no planifiques.  
> `cap03:173`: En estas condiciones, planifica el aterrizaje antes de las 16:00 h...  
> `cap10:64`: Este METAR es un **no-go** para vuelo a vela, y lo dice una sola palabra: `OVC040`... no hay térmicas y no hay vuelo.  
> `cap10:85`: Un TAF de 24 horas emitido hace cinco puede estar muy desfasado y seguir siendo el vigente.

**Problema:** Cuatro reglas de decisión excesivamente absolutas:
1. **`cap07:25` y `cap07.yml:47-55`:** la regla binaria anticiclón = distancia / borrasca = no planifiques contradice el propio `cap07` en tres puntos: en invierno un anticiclón trae niebla e inversión (`:17, 22`), en verano la subsidencia fuerte aplasta el techo térmico (`:16`), y la retaguardia postfrontal de una borrasca da los mejores días de distancia (`:34`, `cap06:18`).
2. **`cap03:173` y `cap03.yml:119-127`:** «antes de las 16:00 h» no precisa si es hora local o UTC ni su carácter orientativo; en sierra el sobredesarrollo puede dispararse antes de las 14:00 locales.
3. **`cap10:64`:** con `18002KT 9999 FEW028 OVC040 16/09 Q1019 NOSIG`, es un **no-go** para vuelo **térmico o de distancia**, pero perfectamente volable en VFR para vuelos locales de escuela, circuitos o adaptación.
4. **`cap10:85`:** afirmar que un TAF de hace 5 h puede seguir vigente muy desfasado omite que la OMAe mantiene vigilancia continua y emite enmiendas (**`TAF AMD`**) sin demora cuando cambian significativamente las condiciones (`AIP GEN 3.5` §3.3.3, `MET.OR.220`).

**Impacto:** Enseña reglas simplistas que fallan en la operación diaria de club o dejan fuera el papel real de las enmiendas `AMD`.

**Evidencia:** Contraste interno (`cap07:16-17, 22, 34`); AIP España `GEN 3.5` §3.3.3 (p. 8); Reglamento (UE) 2017/373 `MET.OR.220`. Consultado el 2026-12-11.

**Propuesta:** Acotar las cuatro frases: (1) en `cap07:25` y `cap07.yml`, precisar primavera/verano (dorsal débil o margen postfrontal tras borrasca) frente a invierno (inversión/niebla) y frente activo aproximándose; (2) someter `cap03:173` a FI(S) para sustituir la hora fija por «antes de la hora prevista de disparo convectivo (orientativamente antes de media tarde, hora local)»; (3) en `cap10:64`, matizar «**no-go** para vuelo térmico o de distancia» (sí permite vuelos de escuela/circuito); (4) en `cap10:85`, añadir «salvo que la OMAe haya emitido una enmienda (`AMD`)».

**Derivados afectados:** Anki `cap03.yml`, `cap07.yml`, edición inglesa `en/03-meteorology/`.

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-03.md` y validar con `make anki`.

---

#### [MAQ-01] Lista numerada colapsada en un párrafo corrido en el PDF compilado de `cap07:51-53` (ES y EN)

**Categoría:** coherencia  
**Dimensiones afectadas:** editorial, pedagogía  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `03-meteorologia/cap07-sistemas-de-presion.qmd:51-53`; `03-meteorologia/index.typ`; `en/03-meteorology/cap07-pressure-systems.qmd:56-57`

> Aunque parece inofensiva por su calma, esta configuración impone condiciones operativas específicas según la estación:  
> 1.  **En verano:** Impide que los frentes fríos...  
> 2.  **En invierno:** La estabilidad absoluta...

**Problema:** Al no haber una línea en blanco entre el párrafo introductorio (`L51`) y el ítem `1.` (`L52`), Pandoc no abre una lista ordenada sino que colapsa ambos elementos en un solo párrafo corrido dentro de `03-meteorologia/index.typ` (`...según la estación: 1. #strong[En verano:] ... 2. #strong[En invierno:] ...`). Ocurre exactamente igual en la edición inglesa (`en/03-meteorology/index.typ`).

**Impacto:** Defecto visible de maquetación en el PDF/EPUB publicado que dificulta leer el contraste verano/invierno del collado.

**Evidencia:** Inspección directa de `03-meteorologia/cap07-sistemas-de-presion.qmd:51-53`, `03-meteorologia/index.typ` y `en/03-meteorology/index.typ` (2026-12-11).

**Propuesta:** Insertar una línea en blanco entre `L51` y `L52` en español (y entre `L56` y `L57` en inglés).

**Derivados afectados:** `en/03-meteorology/cap07-pressure-systems.qmd:56-57`.

**Acción editorial al aplicar:** anotar en *Maqueta y producción* de `CHANGELOG-03.md`.

---

#### [TEC-09] Fuentes obsoletas o rotas en Apéndice B y `bibliografia.qmd`: URL `404` de Wyoming, orden incoherente de AMA y circulares FAA canceladas en 2022

**Categoría:** técnica  
**Dimensiones afectadas:** técnica, editorial, trazabilidad  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `03-meteorologia/apendice-fuentes-meteorologia.qmd:29-32, 42-43`; `03-meteorologia/bibliografia.qmd:80-83`

> `apendice:31`: Es la base del briefing; no tiene capas específicas de onda, y las herramientas siguientes lo complementan.  
> `apendice:43`: `[https://weather.uwyo.edu/upperair/sounding.shtml](https://weather.uwyo.edu/upperair/sounding.shtml)`  
> `bibliografia:80-83`: * **Aviation Weather (AC 00-6B)**, 2016. FAA. ... * **Thunderstorms (AC 00-24C)**, 2013. FAA.

**Problema:**
1. **URL rota (`404`) de Wyoming (`apendice:43`):** la Universidad de Wyoming retiró permanentemente la interfaz heredada `.shtml` / `cgi-bin`; el portal vigente es `https://weather.uwyo.edu/upperair/`.
2. **Referencia posicional rota de AMA (`apendice:29-31`):** el nuevo bloque `**Fuente oficial**` (AMA) se insertó en tercera posición, *después* de todas las herramientas específicas de vuelo a vela con capas de onda (`SkySight`, `Top Meteo`, `RASP`, `EDL-Soaring`), de modo que «las herramientas siguientes lo complementan» apunta únicamente a Windy, Meteoblue y Wyoming (que no modelan onda).
3. **Circulares FAA canceladas en `bibliografia.qmd:80-83`:** la FAA canceló oficialmente el 22 de diciembre de 2022 tanto `AC 00-6B` como `AC 00-24C`, consolidándolas en el manual vigente **`FAA-H-8083-28`** / **`FAA-H-8083-28A`** (*Aviation Weather Handbook*, 2024). Citarlas sin advertir su sustitución deja desactualizada la referencia bibliográfica.

**Impacto:** El enlace a los radiosondeos de Madrid/Barajas (`08221`) falla al pulsarlo, la fuente oficial queda relegada tras servicios comerciales y dos referencias bibliográficas de la FAA remiten a circulares canceladas hace cuatro años.

**Evidencia:** Verificación directa en `weather.uwyo.edu/upperair/` y `faa.gov` (cancelación del 22-12-2022 de `AC 00-6B` y `AC 00-24C` en favor de `FAA-H-8083-28`/`28A`) el 2026-12-11.

**Propuesta:** (1) Mover el bloque `**Fuente oficial**` (AEMET — AMA) al **primer lugar** de `apendice-fuentes-meteorologia.qmd` (reforzando además la jerarquía normativa de `cap10:149`); (2) actualizar el enlace de Wyoming a `https://weather.uwyo.edu/upperair/`; (3) en `bibliografia.qmd:80-83`, citar **`Aviation Weather Handbook (FAA-H-8083-28A)`**, 2024, FAA (anotando entre paréntesis que sustituye desde diciembre de 2022 a las circulares `AC 00-6B` y `AC 00-24C` si se desea conservar la trazabilidad histórica).

**Derivados afectados:** `en/03-meteorology/appendix-soaring-weather-sources.qmd` y `bibliography.qmd`.

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-03.md`.

---

#### [COH-06] Derivados afectados en otros libros de la colección (Libro 04 CAVOK, Libro 06 engelamiento) y localización pendiente de 11 imágenes en `en/03-meteorology/`

**Categoría:** coherencia  
**Dimensiones afectadas:** coherencia  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `04-comunicaciones/cap04-terminos-de-informacion-meteorologica-relevantes-vfr.qmd:86` (`tools/anki/mazos/04-comunicaciones/cap04.yml:43`); `06-procedimientos-operativos/cap06-procedimientos-operativos-especiales-y-peligros.qmd:99, 150` (`06/cap06.yml:81`, `06/glosario.qmd:36`); `en/03-meteorology/imagenes/` (11 archivos)

> `04/cap04:86` (post-it): **CAVOK** significa visibilidad ≥ 10 km, sin nubes bajas ni meteorología adversa.  
> `06/cap06:99`: desciende de inmediato a altitudes con temperatura positiva.

**Problema:**
1. **Libro 04 (CAVOK, fuera de alcance directo del 03 pero compartido):** el resumen (`04/cap04:86`) y la tarjeta Anki (`04/cap04.yml:43`) simplifican `CAVOK` a «sin nubes bajas», omitiendo **«sin Cb ni TCU a cualquier nivel»** (que sí figura correctamente en `04/cap04:40` y en los glosarios del 01, 03 y 04). Además `04/cap04:66` escribe `Airman's` frente a `Airmen's` en el Libro 03.
2. **Libro 06 (engelamiento):** además de `06/glosario.qmd:36` (ya recogido en `COH-01`), `06/cap06:99, 150` y `06/cap06.yml:81` prescriben únicamente «descender a altitudes con temperatura positiva» ante engelamiento, sin anteponer salir de la nube (giro de 180°) ni mencionar la excepción de la lluvia engelante.
3. **Edición inglesa (`en/03-meteorology/imagenes/`):** aunque `10` de las `26` figuras ya están localizadas y `5` son válidas sin texto dependiente del idioma, **11 diagramas siguen rotulados íntegramente en español** (`brisa-marina`, `calles-nubes`, `ciclo-anabatico-catabatico`, `convergencia-topografica`, `fohn-stau`, `vuelo-ladera`, `ciclo-vida-termica`, `onda-montana`, `virga-microburst`, `cizalladura` e `indices-estabilidad`), situación ya asumida provisionalmente en `seguimiento-libro-03.md:187` pero relevante antes de publicar `en/03-meteorology/` como `1.0`.

**Impacto:** Pequeñas discordancias entre libros de la misma colección sobre dos conceptos críticos (`CAVOK` y engelamiento) y deuda de localización gráfica en la edición inglesa.

**Evidencia:** Rastreo sistemático en los 9 libros, todos los mazos Anki y verificación por hash MD5 + inspección visual de `en/03-meteorology/imagenes/` (2026-12-11).

**Propuesta:** Propagar la precisión de `CAVOK` a `04/cap04:86` y `04/cap04.yml:43`, y la de engelamiento/FZRA a `06/cap06:99, 150`, `06/cap06.yml:81` y `06/glosario.qmd:36`. Planificar la localización de las 11 figuras de `en/03-meteorology/imagenes/` (empezando por las que se rehagan por `TEC-01`, `TEC-02` y `COH-02`).

**Derivados afectados:** Libros 04 y 06 (y sus mazos Anki / `en/`), `en/03-meteorology/imagenes/`.

**Acción editorial al aplicar:** registrar en el `[En curso]` del CHANGELOG de cada libro que se toque y validar con `make anki`.

---

### Baja

Defectos menores de edición, tipografía, terminología, siglas y completitud (`ED-01`):

| ID | Ubicación | Problema | Propuesta breve |
| --- | --- | --- | --- |
| `ED-01a` | `cap04:38` | Única fuga al trato de *usted* en los 10 capítulos (`inicie de inmediato el procedimiento de aterrizaje`; `cap04.yml:37` ya tutea). | Cambiar `inicie` por `inicia`. |
| `ED-01b` | `cap05:27, 69`; `cap06:27`; `cap07:22, 67`; `cap08:32, 72`; `cap09:4, 44`; `cap10:4, 68, 129`; `cap08.yml:34`; `cap10.yml:82` | Erratas y léxico: `anábático` (`cap08:32`), `en cuenca del Duero` (`cap07:22`), `Flojas y variables` (`cap07:67`), `preflight` (`cap09:4`), `Lluvia y Performance` (`cap05:69`), `ratio de planeo` (`cap05:27`), `dos rumbos` para el viento (`cap10:68`), plural inglés `METARs, TAFs` (`cap10:4`), `Nimbostratos` (`cap06:27`), `anti-hielo` (`cap09:44`), `nivel de condensación convectivo` (`cap10:129`), `Skysight`/`Topmeteo`/`Meteo Parapente`, `post-frontal`/`pre-frontal` con guion, y `lift` usado para «corrientes térmicas» (`cap02:40`). | Corregir en un lote editorial (`anabático`, `en las cuencas`, `Vientos flojos y variables`, `prevuelo`, `Rendimiento`, `relación de planeo`, `dos direcciones`, `los METAR, los TAF`, `Nimboestratos`, `antihielo`, `condensación convectiva`, grafía oficial `SkySight`/`Top Meteo`/`Meteo-Parapente`, `postfrontal`/`prefrontal` y retirar `lift` en `cap02:40`). |
| `ED-01c` | `cap01:66-67`; `cap03:19, 25, 132-133, 182`; `cap04:71`; `cap05:46`; `cap07:30`; `cap09:35, 40-42`; `cap10:60`; `glosario.qmd:54, 123, 150, 207` | Tipografía de unidades y signos: porcentajes sin espacio (`0%`, `100%`), grados sin espacio (`15°C`, `2°C`, `3°C`, `1,5°C`, `0°C`, `-15°C`), guion `-` en vez de signo menos `−`, `24-48h` sin espacio ni semirraya, `3000 pies (unos 1000m)` en `cap03:19` (y `3,000 ft` con coma inglesa en `03-cap03-estabilidad.jpg`), `1.013 hPa` frente a `1013 hPa`, y `Td`/`T850`/`T500` sin subíndice en `glosario.qmd`. | Homogeneizar espacios antes de `%` y `°C`, signo menos `−`, semirrayas `–`, puntos de millar y subíndices Pandoc `~...~`. |
| `ED-01d` | 27 líneas con `"..."`, `cap07:10, 30, 44` (`'H'`, `'L'`, `'U'`, `'V'`), 13 párrafos con sangría inicial de 2–3 espacios, `cap03:157`, `cap10:121-125, 136` | Comillas rectas y simples mezcladas con angulares `«...»`, indentación inicial espuria, lista asimétrica (`La`/`la`/`la`/`el`/`el` sin puntuación en `cap10:121-125`) y rayas con espacios interiores (`cap03:157`, `cap10:136`). | Unificar a comillas angulares `«...»` (o cursiva), limpiar espacios iniciales espurios, homogeneizar la lista `cap10:121-125` y retirar espacios interiores en rayas. |
| `ED-01e` | `cap03:15-17, 42-50, 154, 167`; `cap04:45, 48`; `cap05:46`; `cap06:63-67`; `cap07:52-53`; `cap08:17`; `cap10:69, 72`; `glosario.qmd:101` | Matices técnicos menores: añadir estabilidad neutra, rol del LFC en inestabilidad condicional, tipos de inversión (radiación/subsidencia), aclaración DALR+SALR y cifras orientativas en `LI` (`cap03`); precisar `HZ` vs. `DU`/`FU` y viento flojo en niebla de radiación (`cap04`); distinguir gotas grandes superenfriadas de lluvia (`SLD`) frente a gotículas de nube (`cap05:46`); añadir notación internacional `cT/mT/cP/mP/cA` (`cap06`); evitar «estabilidad absoluta» coloquial en `cap07:53`; acotar «Península Ibérica y Baleares» en la Celda de Ferrel frente a Canarias en Hadley (`cap08:17`); precisar `VVnnn` en hectopiés y `A2992` = 29,92 inHg (`cap10:69, 72`); matizar la expansión no oficial de `GAMET` (`glosario:101`). | Incorporar estos retoques breves cuando se edite cada capítulo. |
| `ED-01f` | `cap05:56`; `cap06:44`; `cap01`–`cap10` (siglas y tablas); `glosario.qmd`; `prompts/`; `apendice-syllabus:1, 13` | Título `Virga: la cortina descendente e invisibilidad` (`cap05:56`, no trata invisibilidad); ID `#fig-03-cap06-tipos-frentes` en frente ocluido (`cap06:44`); siglas sin desplegar en primera aparición (`OMM`, `FAA`, `AEMET`, `AMA`, `RASP`, `TCU`, `NM`, `FIR`, `FL`, `ATIS`, `AMSL`, `IMC`, y vincular `LCL` con `NCA` en `cap03`/`cap10`); términos ausentes de glosario (`TAS`, `QFE`, `VFR`, `IMC`, `Subsidencia`, `Restitución`, `Coriolis`, `SWL`, `Calima`); 6 de 8 tablas sin `{#tbl-...}`; 10 fichas de `prompts/` aún con secciones en presente «Qué falla en la figura actual» y todas en `estado: borrador`; `apendice-syllabus:1, 13` (guion corto, `Flight Hazards`). | Renombrar `cap05:56` («…y la microrráfaga»), desplegar siglas clave, añadir entradas básicas al glosario, asignar `{#tbl-...}` a las 6 tablas, actualizar fichas `prompts/` tras la revisión humana y alinear `apendice-syllabus`. |

---

## Inspección visual de las 26 figuras

Todas las figuras de `03-meteorologia/imagenes/` están citadas con `@fig-` en el texto (ninguna huérfana ni faltante) y se han inspeccionado visualmente una a una tras la entrega de las 12 figuras renovadas del issue #75:

| Cap. | Figura | Estado | Observación |
| --- | --- | --- | --- |
| 01 | `03-cap01-atmosfera-isa.png` | **Correcta** | Nueva (código, 11-12-2026). Curva exacta (`15 °C` a 0 m, `−6,5 °C/km`, tropopausa `11.000 m / 36.090 ft / −56,5 °C`, estratosfera isotérmica hasta `20.000 m`). |
| 02 | `03-cap02-gradiente-isobaras.png` | **Correcta** | Nueva (código, 11-12-2026). Isobaras monótonas `1000–1024 hPa`, gradiente perpendicular y viento en superficie cruzando ~25° hacia la baja en sentido correcto (horario en A, antihorario en B). |
| 02 | `03-cap02-ciclo-anabatico-catabatico.jpg` | **Rehacer (prioritaria)** | Panel superior físicamente invertido: dibuja una térmica ascendente saliendo del «aire más frío» en el **centro del valle** durante el ciclo anabático diurno (`TEC-01`). |
| 02 | `03-cap02-vuelo-ladera.jpg` | **Correcta** | Limpia y fiel al FAA GFH; detalle opcional: comentar en el texto el `Remolino` al pie de barlovento. |
| 02 | `03-cap02-fohn-stau.jpg` | **Rehacer (prioritaria)** | Desfasada tras `TEC-07`: `15°C → 25°C` frente al ejemplo `15 → 22 °C`, rotula `VIENTOS CATABÁTICOS CÁLIDOS` contradiciendo `cap02:41`, dibuja un planeador bajo en sotavento y mantiene `FÖHN` (`COH-02`). |
| 02 | `03-cap02-brisa-marina.jpg` | **Correcta** | Clara adaptación del FAA GFH (frente de brisa, línea de convergencia y nube de cortina); detalle menor: bases a igual altura frente a `cap02:83`. |
| 02 | `03-cap02-calles-nubes.jpg` | **Rehacer (prioritaria)** | Flechas físicamente rotas: cada arco lleva doble punta enfrentada cabeza con cabeza, destruyendo la circulación de los 4 rodillos contrarrotatorios (`TEC-02`). |
| 02 | `03-cap02-convergencia-topografica.jpg` | **Correcta** | Muy clara (A: cordillera alargada; B: monte aislado); opcional explicar A y B en el pie. |
| 03 | `03-cap03-estabilidad.jpg` | Mejorable (menor) | Física exacta (`20 − 3×3 = 11 °C` a `3.000 ft` frente a `9` y `13 °C`), pero conserva coma inglesa `3,000 ft` (`ED-01c`) y conviene aclarar en texto que la parcela es seca (`PED-04`). |
| 03 | `03-cap03-base-cumulos-dalr-nca.png` | **Correcta** *(con retoque opcional)* | Nueva (código, 11-12-2026). Curvas de burbuja (`26 → 14 °C`), rocío (`16 → 14 °C`), NCA (`4.000 ft`) y SALR (`14 → 9,5 °C` a `7.000 ft`) exactas; aclarar o ajustar el origen en `24 °C` de la curva «Ambiente» (`PED-04`). |
| 03 | `03-cap03-modelo-burbuja.jpg` | **Correcta** | Editada (11-12-2026). Limpia y fiel al FAA GFH Fig. 9-6, sin los rótulos espurios antiguos. |
| 03 | `03-cap03-modelo-columna.jpg` | **Correcta** | Editada (11-12-2026). Limpia y fiel al FAA GFH Fig. 9-7; detalle cosmético mínimo: pequeñas marcas de corte en el marco exterior. |
| 03 | `03-cap03-ciclo-vida-termica.png` | **Correcta** | Muy buena adaptación del FAA GFH Fig. 9-9 (inclinación por viento y disipación con descendencias). |
| 04 | `03-cap04-familias-nubes-perfil.png` | **Correcta** *(corregir pie)* | Nueva (código, 11-12-2026). Tres pisos OMM exactos (0–2, 2–7, 5–13 km con solape 5–7 km) y desarrollo vertical; corregir el pie `cap04:12` («cuatro familias… altitudes») y, opcionalmente, hacer `Ns` menos cumuliforme (`COH-05`). |
| 04 | `03-cap04-onda-montana.jpg` | Mejorable (media) | Adaptación muy informativa del FAA GFH Fig. 9-22, pero rotula **`CCLS`** en lugar de **`CCSL`** y requiere breve lectura guiada en `cap04:60-65` (`COH-05`). |
| 05 | `03-cap05-virga-microburst.jpg` | **Correcta** | Muy clara y didáctica (evaporación bajo virga, columna descendente y expansión radial); detalle cosmético: icono de reactor en lugar de planeador y anglicismo `MICROBURST`. |
| 06 | `03-cap06-frente-frio-estructura.png` | **Correcta** | Nueva (24-11-2026). Cuña fría detrás levantando aire cálido, vientos `S-SW`/`W-NW`, chubascos/Cb y cúmulos postfrontales sobre suelo más cálido. |
| 06 | `03-cap06-frente-calido-nubes.png` | **Correcta** | Nueva (11-12-2026). Aire frío delante bajo toda la secuencia `Ci → Cs → As → Ns`, nieblas frontales y nota sobre posibles Cb embebidos. |
| 06 | `03-cap06-frente-ocluido.png` | **Correcta** | Nueva (11-12-2026). Oclusión fría limpia, aire cálido elevado, `Ns` y `As` en su piso y símbolo morado alterno hacia el avance. |
| 09 | `03-cap09-cb.jpg` | **Correcta** | Fotografía aérea real muy ilustrativa de cortina intensa de precipitación bajo base de Cb, con crédito en el pie. |
| 09 | `03-cap09-ciclo-tormenta.png` | **Correcta** | Nueva (24-11-2026, NOAA JetStream adaptada). Tres fases exactas, isoterma 0 °C y escalas métricas e imperiales concordantes. |
| 09 | `03-cap09-estela-turbulenta.jpg` | **Correcta** | Nueva (11-12-2026). Fotografía original de la NASA (`L90-5919`, Wallops Island, 1990) con su crédito exacto. |
| 09 | `03-cap09-flujo-crestas.jpg` | Mejorable (media) | Esquema legible de los tres perfiles de cresta (A, B, C), pero sin explicación de A/B/C en el pie ni en el texto (`COH-05`) y trazos ligeramente alterados respecto a GFH Fig. 9-18. |
| 09 | `03-cap09-cizalladura.jpg` | **Correcta** *(detalle menor)* | Secuencia de tres fases muy clara (perfil y planta); persiste la errata `Micro ráfaga` separada en el título. |
| 10 | `03-cap10-sigwx.png` | **Correcta** *(ajustar leyenda)* | Nueva (código, 11-12-2026). Carta SWL real oficial de AEMET (`QGQE70LEMM`, con cita `© AEMET`) y símbolos `A`–`F` verificados a 100 % zoom (montañas oscurecidas `^^`, turbulencia MOD/SEV, óvalo de onda de montaña, viento `35 kt`); pulir redacción de leyendas B y C (`COH-05`). |
| 10 | `03-cap10-indices-estabilidad.jpg` | Mejorable (media) | Cifras de SoarCalc coherentes (`1007 + 14,4×125 = 2807 ≈ 2806 m AMSL`), pero la captura sufre artefactos visibles de reescalado IA (`5oarCalc`, `Temperatare`, `60 kη/h`) y no aclara `AMSL` (`COH-05`). |

---

## Comprobaciones cuantitativas

| Ubicación | Datos y fórmula | Resultado recalculado | Valor publicado | Estado |
| --- | --- | --- | --- | --- |
| `cap01:14-16` | ISA MSL (OACI Doc 7488 / FAA AC 00-6B Tabla 1-2) | `15 °C`, `1013,25 hPa`, `29,92 inHg`, `760 mmHg`, `1,225 kg/m³` | ídem | correcto |
| `cap01:26, 32` | Gradiente ISA `−6,5 °C/km × 0,3048` | `−1,981 °C/1.000 ft`; tropopausa `11.000 m = 36.089,2 ft`, `15 − 6,5×11 = −56,5 °C` | `−6,5 °C/1.000 m`, `2 °C/1.000 ft`, `11.000 m (36.090 ft)`, `−56,5 °C` | correcto |
| `cap01:33, 36, 57, 67` | Escala barométrica ISA (`dz/dp`) y presión a `18.000 ft` | `27,3 ft/hPa` (0 ft), `29,8 ft/hPa` (3.000 ft), `37,0 ft/hPa` (10.000 ft), `47,9 ft/hPa` (18.000 ft); `P(18.000 ft) = 506,0 hPa = 49,9 % P₀` | `1 hPa / 30 ft` o `9 m`; `~50 %` a `18.000 ft` | **incompleto en dominio de validez** (`PED-03`: si se aplica lineal a 18.000 ft da `413 hPa`) |
| `cap01:36` | Ejemplo `2.000 → 5.000 ft` (`+3.000 ft`, `20 °C`, `1013 hPa`) | `20 − 3×2 = 14 °C`; `ΔP ISA ≈ −99 hPa` | `14 °C`, `−100 hPa` | correcto |
| `cap02:57` | Ejemplo Foehn: `15 °C` en 0 m → condensa `500 m` → cresta `2.000 m` → baja `0 m` | Métrico (`1` y `0,5 °C/100 m`): `15 − 5 − 7,5 + 20 = 22,5 °C`; en pies (`3` y `1,5 °C/1.000 ft`): `15 + 1,5×(1.500/304,8) = 22,38 °C` | «unos 22 °C» | correcto *(pero figura `03-cap02-fohn-stau.jpg` sigue en `15 → 25 °C`, `COH-02`)* |
| `cap03:19` y figura estabilidad | Parcela seca `20 °C` sube `3.000 ft` (`DALR = 3 °C/1.000 ft`) | `20 − 3×3 = 11 °C` (ambiente `9 °C` inestable; `13 °C` estable para aire seco) | `11 °C`, `9 °C`, `13 °C` | correcto |
| `cap03:29-38` y figura base cúmulos | `1.000 / (3 − 0,5) = 400 ft/°C`; ejemplo `T = 26 °C`, `Td = 16 °C` | Base `(26 − 16) × 400 = 4.000 ft AGL`; parcela en NCA `26 − 12 = 14 °C`; rocío `16 − 2 = 14 °C`; SALR a `7.000 ft`: `14 − 3×1,5 = 9,5 °C` | `4.000 ft`, cruce `14 °C`, `9,5 °C` a `7.000 ft` | correcto *(curva Ambiente parte de `24 °C`, `PED-04`)* |
| `cap03:96, 123` | Fórmulas `TT = (T850 + Td850) − 2·T500` y `K = (T850 − T500) + Td850 − (T700 − Td700)` | Coinciden exactamente con `AWS/TR-79/006` §5.24.9 y §5.24.12 | ídem | correcto |
| `cap04:14-20` | Pisos OMM (latitudes medias, WMO ICA §2.2.1.2 Tabla 6) | Bajo `0–2 km`, Medio `2–7 km`, Alto `5–13 km` | ídem | correcto *(pie `:12` dice «cuatro familias», `COH-05`)* |
| `cap04:45-46` | Umbrales `FG` y `BR` (WMO ICA §3.2.1.1.1 y AEMET PIB-M p. 21) | `FG < 1.000 m`; `BR ≥ 1.000 m` (`1.000–5.000 m` en METAR) | ídem | correcto *(cierra duda `COH-03` de noviembre)* |
| `cap05:60`, `cap09:77` | Diámetro máximo de microrráfaga (FAA GFH p. 273) | `≤ 2,2 NM = 4,07 km` (Fujita: `≤ 4 km`) | `< unos 4 km` | correcto |
| `cap06:49` | Mínimos VFR clase G (`SERA.5001` y `RD 1180/2018 art. 30`) | `≤ 3.000 ft AMSL` (`900 m`) o `≤ 1.000 ft AGL` (`300 m`): `5 km`, libre de nubes; bandas superiores omitidas | `5 km` en banda baja | correcto en banda baja, **incompleto en bandas altas** (`NOR-02`) |
| `cap09:14` y `glosario:108` | Diámetro de granizo dañino (`FAA AC 00-24C` §7) | `> 1/2 in = 1,27 cm` (daño severo `≥ 3/4 in = 1,91 cm`) | `cap09:14` «algo más de 1 cm»; `glosario:108` «> 2 cm» | correcto en `cap09`, **desfasado en glosario** (`COH-04`) |
| `cap09:35, 40-42` | Rangos de temperatura de engelamiento (`AC 00-6B` §18.3) | Claro `0` a `−10 °C`; opaco `< −15 °C`; mixto entre ambos; límite agua superenfriada `−40 °C` | ídem | correcto |
| `cap10:55-64` | Decodificación `LEMD 241100Z 18002KT 9999 FEW028 OVC040 16/09 Q1019 NOSIG=` | Día 24, 11:00 UTC; viento 180° 2 kt (flojo); vis ≥ 10 km; FEW 2.800 ft; OVC 4.000 ft; base `(16 − 9)×400 = 2.800 ft`; capa OVC `+1.200 ft` arriba; QNH 1019 hPa; NOSIG (2 h) | ídem | correcto |
| `cap10:119` (figura SoarCalc) | `(18,9 − 4,5) × 125 m + 1.007 m` | `1.800 m AGL + 1.007 m = 2.807 m AMSL` | `CU base: 2806`, `BL top: 3138` | correcto *(pero contradice `cap10:130`, `TEC-05`)* |
| `cap10:128, 136` | Diferencia térmica suelo–`850 hPa` (`~1.457 m` ISA a `9,8 °C/km`) | `~14,3 °C` desde 0 m; `~4,5 °C` desde 1.000 m | `5–15 °C` según altitud del campo | correcto |
| `apendice-syllabus:16` | Examen SPL *Meteorology* (`AMC1 SFCL.135(c)`) | `20` preguntas, `40` minutos | `20` preguntas, `40` minutos | correcto |

---

## Rastreo de derivados

| Ruta | Proposición y ámbito | Origen canónico | Estado | Motivo |
| --- | --- | --- | --- | --- |
| `03-meteorologia/cap05-precipitacion.qmd:71`, `tools/anki/mazos/03-meteorologia/cap05.yml:43-44` | Escape de lluvia engelante (`FZRA`): «cambiando de altitud» | `cap05:54`, `glosario.qmd:99` (`COH-01`) | **afectado** | Contradice la advertencia crítica de que en `FZRA` el aire cálido suele estar encima y descender puede no sacar de la capa subcero. |
| `03-meteorologia/cap09-peligros-para-el-vuelo.qmd:49-50, 86`, `cap09.yml:41-51` | Escape universal de engelamiento («baja a aire cálido») sin excepción de `FZRA` | `cap05:54`, `cap09:49-50` (`COH-01`) | **afectado** | No distingue engelamiento en nube de lluvia engelante bajo inversión. |
| `03-meteorologia/glosario.qmd:30, 39, 60, 78, 83, 87, 108, 123, 132, 150, 180, 186` | `Engelamiento`, `CAPE`, `Cb`, `Frente cálido`, `Granizo`, `Brisa anabática`, `LCL/NCA`, `Línea de convergencia`, `SALR`, `Estabilidad condicional`, `SIGWX` | `cap02`–`cap10` (`TEC-03`, `COH-01`, `COH-04`) | **afectado** | 12 entradas con desfases sin propagar o errata `e engelamiento`. |
| `tools/anki/mazos/03-meteorologia/cap01.yml`–`cap10.yml` | Regla barométrica lineal (`cap01`), Buys Ballot y Foehn (`cap02`), TT `44–48` y 6/11 tarjetas sin marca `.mas-alla` (`cap03`), rotor invisible (`cap04`), `FZRA` y `SYL-02` (`cap05`), `SFCL.215` y bandas clase G (`cap06`), regla de oro (`cap07`), falta invierno / «tormentas secas» (`cap08`), `FZRA` y cizalladura (`cap09`), `CAVOK` y `SYL-03` (`cap10`) | `cap01`–`cap10` (`COH-01`, `NOR-01`, `NOR-02`, `PED-01`, `PED-03`, `PED-05`, `COH-03`, `COH-04`) | **afectado** | Desfases de propagación y lagunas de tarjetas en los 10 mazos. |
| `en/03-meteorology/` y `tools/anki/mazos/en/03-meteorology/` | Espejo inglés de los hallazgos del libro español + 11 de 26 imágenes aún rotuladas en español | `03-meteorologia/` (`COH-01`, `MAQ-01`, `TEC-09`, `COH-06`) | **afectado** | Hereda `usually by changing altitude` (`cap05:76`, Anki EN), lista colapsada (`cap07:56-57`), `glossary` (`Cb`, `Icing`), `bibliography` (FAA AC canceladas), `appendix` (`tools below` + Wyoming 404) y 11 figuras sin localizar. |
| `06-procedimientos-operativos/glosario.qmd:36`, `cap06:99, 150`, `06/cap06.yml:81` | Acción ante engelamiento (sólo «descender a temperatura positiva») | `03/glosario.qmd:78`, `03/cap05:54`, `cap09:49-50` (`COH-01`, `COH-06`) | **afectado** | Omite giro 180° para salir de nube y la excepción de lluvia engelante (`FZRA`). |
| `04-comunicaciones/cap04:86`, `04/cap04.yml:43`, `04/cap04:66` | Resumen/Anki de `CAVOK` («sin nubes bajas», omite Cb/TCU a cualquier nivel) y grafía `Airman's` | `03/cap10:22`, `04/cap04:40` (`COH-06`) | **afectado** | El cuerpo `04/cap04:40` y el glosario son correctos, pero el resumen y Anki simplifican `CAVOK` perdiendo el criterio Cb/TCU. |
| `01-derecho-aereo-atc/cap06:22-29, 52-64` y `01/glosario.qmd` | Mínimos VFR clase G (5 km planeador), altimetría QNH/QFE/QNE y `CAVOK` | Libros 01 y 03 | comprobado sin cambio | Plenamente alineados con el Libro 03 y normativa vigente. |
| `02-factores-humanos/cap02:147`, `cap04` | Gradiente ISA (`2 °C/1.000 ft`) y presión parcial de oxígeno | Libros 02 y 03 | comprobado sin cambio | Coherencia exacta. |
| `04-comunicaciones/cap04:56-57, 65, 84, 88` y `04/glosario.qmd` | Viento magnético vs. verdadero, SIGMET (4/6 h), VOLMET, METAR y TAF | Libros 03 y 04 | comprobado sin cambio | Las correcciones de fase 4 de noviembre (SIGMET y VOLMET) están aplicadas y alineadas. |
| `06-procedimientos-operativos/cap03:82-92`, `cap04:131`, `cap06:83-92, 103`, `06/glosario.qmd:92-93` | Onda de montaña, velocidad de aproximación con viento/racha, estela turbulenta (entrar alineado), degradación por lluvia | Libros 03 y 06 | comprobado sin cambio | Totalmente alineados (incluida `TEC-28` en estela turbulenta). |
| `07-planificacion-rendimiento/cap03:70`, `08-aeronave-sistemas/cap06`, `09-navegacion/cap01, 03, 06` | Remisión a Libro 03 (`cap02, 04, 08`), altimetría, hora UTC y IAS/TAS/GS | Libros 03, 07, 08 y 09 | comprobado sin cambio | `COH-12` aplicado y coherencia verificada. |
| Preliminares comunes (`licencia`, `dedicatoria`, `colofon`, `reconocimientos`, `contracubierta`) | Coincidencia byte a byte con `01-derecho-aereo-atc/` | Libro 01 | comprobado sin cambio | `cmp -l` sin diferencias. |

---

## Cobertura del syllabus

Contrastado directamente contra `AMC1 SFCL.130` y `AMC1 SFCL.135` en EASA *Easy Access Rules for Sailplanes* (`recursos/fuentes/easa/easa-easy-access-rules-sailplanes-2022-11.pdf`, pp. 65–66 y 77; `ED Decision 2020/004/R`). La asignatura *3. Meteorology* enumera 10 epígrafes de nivel 2 sin subepígrafes desarrollados y su examen oficial consta de 20 preguntas de opción múltiple en 40 minutos:

| Epígrafe oficial (AMC1 SFCL.130) | Estado | Evidencia en el libro | Observación |
| --- | --- | --- | --- |
| 3.1 La atmósfera (*The atmosphere*) | `cubierto` *(con mejoras en derivados)* | `cap01:1-70` | ISA, composición, capas, tropopausa, gradientes, densidad, altitudes de presión/densidad y oxígeno bien cubiertos. Acotar dominio lineal de `1 hPa/30 ft` (`PED-03`) y reflejar `SYL-01` en post-it/Anki (`COH-03`). |
| 3.2 Viento (*Wind*) | `parcial` | `cap02:1-110` | Muy bien cubiertos gradiente bárico, Coriolis, geostrófico, fricción, Buys Ballot, brisas de ladera/valle, Foehn, brisa marina, calles de nubes y convergencias. Faltan *veering/backing* explícito, variación diurna, brisa terrestre y definición básica de dirección/unidades (`SYL-01`), y rehacer 3 figuras (`TEC-01`, `TEC-02`, `COH-02`). |
| 3.3 Termodinámica (*Thermodynamics*) | `cubierto` *(con correcciones en `.mas-alla`)* | `cap03:1-188` | Estabilidad (absoluta, condicional, inestabilidad), DALR/SALR, base de cúmulos, inversiones, burbuja/columna y ciclo de térmica muy bien cubiertos. Corregir CAPE en `:148` (`TEC-03`), secuencia (`PED-04`), añadir estabilidad neutra (`ED-01e`) y etiquetar `.mas-alla` en `cap03.yml` (`COH-03`). |
| 3.4 Nubes y niebla (*Clouds and fog*) | `cubierto` *(con mejoras en figuras/derivados)* | `cap04:1-75` | Los 10 géneros en 3 pisos OMM, desarrollo vertical/Cb, `FG`/`BR`/`HZ`, nieblas de radiación/advección y nubes de onda cubiertos. Añadir rotor invisible en aire seco y corregir pie `:12` y `CCLS → CCSL` (`COH-05`); actualizar post-it/Anki (`COH-03`). |
| 3.5 Precipitación (*Precipitation*) | `cubierto` *(en cuerpo; parcial en derivados)* | `cap05:1-73` | Formación (Bergeron/coalescencia), tipos, lluvia en perfil laminar, granizo, `FZRA` y virga/microrráfaga bien cubiertos en el cuerpo. Corregir contradicción `FZRA` en post-it/Anki (`COH-01`), añadir `SYL-02` a post-it/Anki (`COH-03`) y corregir «capacidad de ascenso» (`TEC-06`). |
| 3.6 Masas de aire y frentes (*Air masses and fronts*) | `cubierto` *(con correcciones)* | `cap06:1-83` | Los 4 frentes (incluida oclusión fría/cálida), temperatura relativa masa–suelo, masas por origen y mínimos VFR/IMC cubiertos. Corregir título `:23` (`TEC-04`), `SFCL.215` (`NOR-01`), bandas altas clase G (`NOR-02`), contradicción `Pm` (`TEC-06`) y post-it/Anki (`COH-03`). |
| 3.7 Sistemas de presión (*Pressure systems*) | `cubierto` *(con mejoras)* | `cap07:1-77` | Anticiclón dinámico/térmico, borrasca como mínimo relativo, vaguada, dorsal, collado y tabla resumen bien cubiertos. Corregir definición geométrica de vaguada (`TEC-06`), acotar regla de oro `:25` (`PED-05`) y reparar lista colapsada `:51-53` (`MAQ-01`). |
| 3.8 Climatología (*Climatology*) | `cubierto` *(con laguna de invierno)* | `cap08:1-82` | Circulación general, chorro, climatología ibérica, DANA, Baja Térmica y microclimas bien tratados. Añadir el **invierno** a estacionalidad/post-it/Anki (`COH-03`), separar Convergencia Pirenaica de onda y precisar sotavento del rotor (`TEC-07`). |
| 3.9 Peligros para el vuelo (*Flight hazards*) | `parcial` | `cap09:1-89` | Cb y ciclo trifásico, granizo bajo yunque, engelamiento, estela turbulenta, rotor y cizalladura/microrráfaga cubiertos. Añadir procedimiento de actuación ante cizalladura/microrráfaga en final (`PED-01`), excepción `FZRA` (`COH-01`) y escarcha en tierra `SAO.OP.140` (`NOR-03`). |
| 3.10 Información meteorológica (*Meteorological information*) | `parcial` | `cap10:1-162` | METAR, SPECI, TAF, TREND, SWL real anotado de AEMET, SIGMET, AIRMET, GAMET, radar/satélite/mapas y sondeos presentes (VOLMET/ATIS en Libro 04). Faltan ejemplos decodificados de TAF y AIRMET/GAMET (`PED-02`), corregir techo térmico/LCL (`TEC-05`), `SAO.OP.120(b)`/`135` (`NOR-03`), `TEMPO` en `PROB` (`TEC-08`) y reflejar radar/satélite y `CAVOK` completo en post-it/Anki (`COH-03`). |

---

## Conciliación con la auditoría de noviembre de 2026 y su seguimiento

Contrastado contra `recursos/auditorias/informe-auditoria-libro-03-meteorologia-2026-11-21.md` y `recursos/auditorias/seguimiento-libro-03.md`:

| Hallazgo histórico (nov. 2026) | Estado conciliado hoy (dic. 2026) | Observación |
| --- | --- | --- |
| `TEC-01` (Figura base cúmulos) | **corregido y verificado** *(con detalle menor)* | Nueva `03-cap03-base-cumulos-dalr-nca.png` aritméticamente exacta; sólo aclarar/ajustar el origen en `24 °C` de la curva «Ambiente» (`PED-04`). |
| `TEC-02` (CAPE «sin riesgo tormenta») | **parcial / requiere experto** | Retirada la afirmación en `cap03`, `cap10` y Anki; banda de buen día sigue abierta a meteorólogo/FI(S). Además quedó sin corregir `cap03:148` (`TEC-03` nuevo). |
| `TEC-03` (Lluvia engelante) | **parcial / requiere experto** | Bien corregido en `cap05:54` y `glosario:99`, pero quedó contradicho en `cap05:71` (post-it), `cap05.yml`, `cap09:49-50, 86`, `cap09.yml` y `glosario:78` + Libro 06 (`COH-01`). Redacción operativa final abierta a FI(S). |
| `TEC-04` (Figura frente frío) | **corregido y verificado** | Nueva `03-cap06-frente-frio-estructura.png` físicamente exacta y limpia. |
| `TEC-05` (Figura SIGWX) | **corregido y verificado** *(con retoque menor)* | Sustituida por carta SWL real de AEMET (`QGQE70LEMM`) con cita `© AEMET` y 6 marcas A–F exactas; afinar redacción de leyendas B y C (`COH-05`). |
| `TEC-06`, `PED-01`, `COH-04`, `COH-05`, `PED-07` (figuras ISA, isobaras, ciclo tormenta, estela NASA, burbuja/columna) | **corregido y verificado** | Todas sustituidas/editadas con excelente calidad gráfica y rigor físico. |
| `TEC-07` (Foehn) | **parcial / requiere experto** | Texto corregido (`5–10 °C`, ejemplo `15 → 22 °C`), pero la figura `03-cap02-fohn-stau.jpg` no se actualizó (`COH-02`). Pregunta del Tiétar sigue abierta a meteorólogo. |
| `TEC-08`, `TEC-10`, `TEC-19`, `TEC-23`, `TEC-26`, `PED-02`, `PED-05`, `COH-02`, `COH-08` | **parcial** *(cabos sueltos de propagación)* | Bien resueltos en el cuerpo principal, pero dejaron cabos sueltos concretos en `cap03:148` (`TEC-03`), `cap03:26, 157` y `glosario.qmd` (`COH-04`). |
| `TEC-16` y `PED-08` (Clasificación nubes OMM y figura) | **parcial** | Tabla OMM y nueva figura `03-cap04-familias-nubes-perfil.png` excelentes, pero el pie `cap04:12` aún dice «cuatro familias… altitudes de base» (`COH-05`). |
| `COH-03` (Neblina `BR`: 1.000–5.000 m) | **corregido y verificado** | Tope de 5.000 m confirmado ahora contra `aemet-pibm-2022-03-metar-speci.pdf` (p. 21) y OACI Anexo 3 / OMM-306: se cierra la pregunta abierta del seguimiento. |
| `COH-01` (Figuras cap02 del GFH) | **corregido en texto; hallazgo nuevo en figura** | Enlaces y apartado nuevo correctos, pero la inspección visual descubrió que `03-cap02-calles-nubes.jpg` tiene las flechas rotas (`TEC-02`). |
| `SYL-01`, `SYL-02`, `SYL-03`, `TEC-20`, `TEC-30` | **parcial** | Incorporados con calidad en los cuerpos (`cap01`, `cap05`, `cap06`, `cap10`), pero ausentes todavía de post-it y mazos Anki (`COH-03`). |
| `TEC-09`, `TEC-11`, `TEC-12`, `TEC-15`, `TEC-18`, `TEC-24`, `TEC-25`, `NOR-01`, `COH-06`, `TEC-27`, `TEC-28`, `PED-04`, `TEC-33`, `TEC-34`, `TEC-35`, `TEC-36`, `PED-09`, `PED-11`, `TEC-40`, `TEC-42`, `PED-12`, `PED-13`, `PED-14`, `PED-15`, `COH-12`, `04/cap04` (SIGMET y VOLMET) | **corregido y verificado** | Todos verificados en los textos actuales y derivados correspondientes. |
| `NOR-02` (Briefing obligatorio / AMA oficial) | **parcial** | Bien distinguido oficial vs. vinculante, pero `cap10:143` aún sobreextiende `SERA.2010(b)` y omite `SAO.OP.120(b)`/`SAO.OP.135` (`NOR-03`). |
| `COH-07` (Bibliografía meteorológica) | **corregido con actualización pendiente** | Sección «Meteorología» añadida y muy útil, pero cita `AC 00-6B` y `AC 00-24C` sin notar su cancelación en 2022 por `FAA-H-8083-28A` (`TEC-09`). |
| `TEC-39` (Apéndice B: AMA y Wyoming) | **parcial** | AMA tiene categoría oficial, pero quedó en 3.ª posición («herramientas siguientes» roto) y la URL de Wyoming da `404` (`TEC-09`). |
| `COH-09`, `COH-10`, `PED-10`, `PED-16` | **parcial / persistente menor** | Gran parte corregida; persisten paneles A/B/C de `flujo-crestas` (`COH-05`), `Micro ráfaga`, `3,000 ft`, espacios en `°C`/`%` y entradas pendientes del glosario (`ED-01`). |
| `TEC-13`, `TEC-14`, `TEC-17`, `TEC-21`, `TEC-22`, `TEC-29`, `TEC-31`, `TEC-32`, `TEC-37`, `TEC-38`, `COH-11`, `TEC-41`, `PED-03` | **requiere experto / abierto** | Siguen correctamente registrados en las «Preguntas abiertas» de `seguimiento-libro-03.md`. |

---

## Lo que funciona

- **Salto cualitativo de la nueva cartografía y gráficos por código:** las cinco figuras generadas con `tools/figuras/03_meteorologia.py` (`atmosfera-isa`, `gradiente-isobaras`, `base-cumulos`, `familias-nubes`, `sigwx` real de AEMET anotado con cita `© AEMET`), junto a los tres esquemas frontales nuevos de `cap06`, el ciclo de tormenta de NOAA JetStream y la foto NASA `L90-5919`, aportan un nivel técnico sobresaliente.
- **Integración rigurosa de la normativa aeronáutica española:** la precisión en `RD 1180/2018 art. 30` (5 km en clase G para planeadores), `AIP España GEN 3.5` (TAF 24/30 h, SPECI, AIRMET/GAMET/SWL hasta `FL150`, estaciones `AUTO` supervisadas, `NSC`/`NCD` frente a `SKC`) y la distinción entre AEMET/AMA (fuente oficial) y herramientas comerciales es modélica.
- **Separación didáctica del bloque avanzado (`.mas-alla`):** mantener los índices de sondeo (`TT`, `K`, `CAPE`, `LI`) y el Skew-T fuera del núcleo examinable, con atribuciones honestas de las escalas regionales (`AWS/TR-79/006`, George, oeste de EE. UU.), respeta el nivel SPL sin renunciar a formar pilotos de distancia.
- **Voz editorial e integridad estructural:** 26/26 figuras citadas con `@fig-` sin huérfanas ni referencias prohibidas, preliminares comunes idénticos byte a byte con el Libro 01, glosario de 75 entradas en estricto orden alfabético sin huérfanas, coma decimal impecable en todo el libro y tuteo prácticamente uniforme (sólo una palabra con *usted* en los diez capítulos).
- **Transferencia práctica al vuelo a vela:** la decodificación del METAR enlazada con la regla `× 400`, el análisis de masa relativa respecto al suelo, la ventana postfrontal, la degradación de perfiles laminares bajo lluvia y los avisos de niebla y granizo bajo el yunque conectan directamente teoría y cabina.

---

## Prioridades

1. **Prioridad 1 (Altas técnicas, de seguridad, normativas y pedagógicas):**
   - Corregir `COH-01` (alinear el procedimiento de escape en `FZRA` y engelamiento en `cap05:71`, `cap05.yml`, `cap09:49-50, 86`, `cap09.yml`, `glosario.qmd:78`, Libro 06 `glosario:36` y `en/`), `TEC-04` (renombrar `cap06:23` retirando «subsidencia pre-frontal»), `NOR-01` (sustituir «habilitación de vuelo instrumental» por `SFCL.215` y `SERA.5005` en `cap06:49` y `cap06.yml`), `TEC-03` (corregir definición LFC–EL y bandas de CAPE en `cap03:148`), `TEC-05` (corregir lectura de techo térmico vs. LCL en `cap10:130, 133`), `PED-01` (añadir recuadro de *Seguridad* con actuación ante cizalladura/microrráfaga en final en `cap09`), `PED-02` (añadir ejemplos decodificados de TAF español y AIRMET/GAMET + esquema de briefing en `cap10`), y marcar `.corregir` y rehacer `03-cap02-ciclo-anabatico-catabatico.jpg` (`TEC-01`) y `03-cap02-calles-nubes.jpg` (`TEC-02`).
2. **Prioridad 2 (Medias de normativa, cobertura, coherencia, figuras y fuentes):**
   - Aplicar `NOR-02` (bandas altas de clase G en `SERA.5001`), `NOR-03` (`SAO.OP.140` escarcha en tierra en `cap09` y `SAO.OP.120(b)`/`SAO.OP.135` en `cap10:143`), `SYL-01` (*veering/backing*, variación diurna, brisa terrestre y definición de viento en `cap02`), `PED-03` (dominio lineal de `1 hPa/30 ft` en `cap01`), `COH-02` (rehacer `03-cap02-fohn-stau.jpg` y retirar «al norte» de `cap02:70`), `PED-04` (secuencia `DALR`/`SALR`, Buys Ballot y curva Ambiente), `COH-03` (sincronizar post-it/Anki con `SYL-01/02/03`, invierno en `cap08`, `CAVOK` completo y etiqueta `.mas-alla` en `cap03.yml`), `COH-04` (sincronizar 9 entradas de glosario y corregir `e engelamiento`), `COH-05` (pie `cap04:12`, `CCLS → CCSL`, rotor invisible `cap04:65`, paneles A/B/C `flujo-crestas`, leyenda `sigwx` y captura limpia de `indices-estabilidad`), `TEC-06`, `TEC-07`, `TEC-08`, `PED-05`, `MAQ-01` (línea en blanco en `cap07:51-53`), `TEC-09` (URL Wyoming, subir AMA al inicio y anotar `FAA-H-8083-28A`) y `COH-06` (Libro 04 CAVOK, Libro 06 engelamiento y localización gráfica EN).
3. **Prioridad 3 (Pulido editorial):**
   - Aplicar el lote `ED-01a`–`ED-01f` (salto a *usted* en `cap04:38`, erratas y léxico, espacios en `%` y `°C`, signo menos `−`, comillas angulares `«...»`, matices técnicos menores, siglas sin desplegar, `{#tbl-...}` y limpieza de fichas `prompts/`).

---

## Pendiente de verificar

Se mantienen las cuestiones abiertas dependientes de especialista registradas en `recursos/auditorias/seguimiento-libro-03.md:239-259` (cerrándose `COH-03` —tope de 5.000 m de `BR` confirmado en AEMET PIB-M p. 21 y OACI Anexo 3 / OMM-306— y los dos puntos de procedimiento/procedencia de figuras ya resueltos):

- **Meteorólogo (AEMET):** combinación de CAPE, TT, K y LI de buen día térmico peninsular sin sobredesarrollo (`TEC-02`/`COH-02` históricos); calibración regional de TT y K (`TEC-13`, `TEC-14`); estacionalidad estival de niebla de advección costera, `Pm` primaveral, Baja Térmica y anticiclón invernal (`TEC-17`, `TEC-21`, `TEC-22`, `TEC-32`); equivalencia entre «collado» y «pantano barométrico» (`COH-11`); masa ártica y engelamiento severo (`TEC-31`); redacción precisa del CCL (`TEC-37`); ganancia Foehn superior al mecanismo adiabático y origen del microclima del Tiétar (`TEC-07`); caracterización exacta de la convergencia atlántica del SW en Fuentemilanos (`cap02:88`, nueva).
- **Instructor FI(S) de montaña / onda / travesía:** redacción operativa final del escape en lluvia engelante (`FZRA`) en planeador (`TEC-03` / `COH-01`); márgenes orientativos (5–10 kt con lluvia —y conveniencia de indicar km/h—, 500 km de borrasca, 300 ft sobre sotavento, bases/térmicas postfrontales, `PED-02`); expectativa real de térmicas bajo Foehn activo («térmicas explosivas», `cap02:70` / `COH-02`); criterio de viento para onda a nivel de cimas (`TEC-38`); restitución, burbuja/columna por franja horaria, hora orientativa de aterrizaje en días de tormenta (`cap03:173` / `PED-05`), zonas de onda del `cap08` (Pedro Bernardo y Arcones) y régimen práctico de `SFCL.215` en España (`NOR-01`, nueva).
- **FI(S) o aerodinamicista:** transición de capa límite y desprendimiento por lluvia (`TEC-29`) e impacto del hielo sobre el bataneo previo a pérdida (`TEC-41`).
- **Revisión humana editorial:** visto bueno final a las 12 fichas de `03-meteorologia/prompts/` (actualmente en `estado: borrador`) y nota de estado del Makefile (`PED-03`).

---

## Fuentes consultadas

| Fuente | Edición o vigencia | Apartados usados | Naturaleza | Fuerza | Consulta |
| --- | --- | --- | --- | --- | --- |
| Reglamento de Ejecución (UE) 2017/373 (Parte MET) | Consolidado `04.10.2026` (`02017R0373`) | Art. 2 def. 37 (`CAVOK`); `MET.OR.200`, `220`, `250`, `255`; `MET.TR.200`, `215`, `220(f)-(g)`; Apéndices 3 y 5 | primaria | vinculante | 2026-12-11 |
| Reglamento de Ejecución (UE) n.º 923/2012 (SERA) | Consolidado `01.05.2025` (`02012R0923`) | `SERA.2010(b)`, `SERA.5001` Tabla S5-1, `SERA.5005(a)`, `SERA.5015` | primaria | vinculante | 2026-12-11 |
| Reglamento de Ejecución (UE) 2018/1976 (Part-SAO / Part-SFCL) | Consolidado `15.11.2021` (`02018R1976`) | `SAO.OP.120(b)`, `SAO.OP.135`, `SAO.OP.140`, `SAO.IDE.105(b)`, `SFCL.215` | primaria | vinculante | 2026-12-11 |
| EASA — *Easy Access Rules for Sailplanes* | Rev. sept. 2020 (PDF nov. 2022) | `AMC1 SFCL.130` (3.1–3.10), `SFCL.135`, `AMC1 SFCL.135`, `AMC1 SFCL.215`, `SAO.OP.120/135/140` | primaria (compilación) | vinculante (IR) / no vinculante (AMC/GM) | 2026-12-11 |
| EASA — *Easy Access Rules for SERA* | Ago. 2025 | `SERA.2010(b)`, `SERA.5001` | primaria (compilación) | vinculante (IR) | 2026-12-11 |
| Real Decreto 1180/2018 y Ley 21/2003 | BOE consolidado vigente | RD 1180/2018 art. 30; Ley 21/2003 art. 44 | primaria | vinculante | 2026-12-11 |
| ENAIRE — AIP España `GEN 3.5` *Servicios meteorológicos* | AIRAC AMDT 10/26 (`WEF 29-OCT-26`) | §1, §3.2, §3.3.2–3.3.3, §3.6.1–3.6.2 (GAMET/SWL), §7 (VOLMET), §8.1–8.2 (SIGMET/AIRMET) | primaria | vinculante | 2026-12-11 |
| AEMET — Curso PIB-M `03 METAR-SPECI` | 2022 | pp. 14–15 (`VV`, `CAVOK`/`MIFG`), p. 21 (`BR`/`FG`/`HZ` 1.000–5.000 m) | formación oficial | no vinculante | 2026-12-11 |
| AEMET — Carta SWL `QGQE70LEMM` (`SIGWX 150/SFC LEVA`) | Válida `12 UTC 11-12-2026` | Símbolos oficiales, leyenda y cláusula de reproducción `© AEMET` | primaria operativa | informativa oficial | 2026-12-11 |
| OMM — *Atlas Internacional de Nubes* (OMM-N.º 407) | Ed. 2017 (en línea, archivado) | §2.2.1.2 Tabla 6 (pisos), §2.3.6.1 (`Ns`), §3.2.1.1.1 (`FG`/`BR`) | primaria | no vinculante | 2026-12-11 |
| IGN — *Atlas Nacional de España*, cap. 4 «Clima» | Ed. 2020 (PDF nov. 2023) | p. 12 (situaciones sinópticas ibéricas, anticiclón invernal, baja térmica estival, nieblas) | primaria oficial | no vinculante | 2026-12-11 |
| Air Weather Service — `AWS/TR-79/006` *The Use of the Skew T, Log P Diagram* | Rev. marzo 1990 | §5.24.2 (`LI`), §5.24.9 (`K`, George), §5.24.12 (`TT`), tablas pp. 5-42–5-43 | primaria técnica | no vinculante | 2026-12-11 |
| NWS Louisville — *Stability Indices* | Vigente en línea (archivado) | Definición y escalas de `CAPE`, `LI`, `K`, `TT` | primaria (servicio oficial) | no vinculante | 2026-12-11 |
| FAA — *Glider Flying Handbook* (`FAA-H-8083-13B`) | 2024 | Cap. 9 (ISA, estabilidad, calles de nubes Fig. 9-12, onda Fig. 9-22, crestas Fig. 9-18, microburst) | secundaria (otra jurisdicción) | formativa no vinculante | 2026-12-11 |
| FAA — `AC 00-6B` (2016) y `AC 00-24C` (2013) + aviso de cancelación `faa.gov` | Canceladas `22-12-2022`, sustituidas por `FAA-H-8083-28`/`28A` (2024) | `AC 00-6B` §§5.2, 7.2–7.5, 9.4–9.8, 10.1–10.2, 11–12, 14.4, 16–19; `AC 00-24C` §§6, 7, 10 | secundaria (otra jurisdicción) | formativa no vinculante | 2026-12-11 |
| Universidad de Wyoming — *Upper Air Soundings* | Vigente `2026-12-11` | Retirada de `sounding.shtml` (404) y migración a `https://weather.uwyo.edu/upperair/` | dinámica | no aplicable | 2026-12-11 |

---

## Alcance y límites

- **Fuentes revisadas:** todos los `.qmd` en español del libro 03 (capítulos 1–10, apéndices A y B, glosario, bibliografía, introducción y preliminares), las 26 figuras de `03-meteorologia/imagenes/`, las 12 fichas de `prompts/`, `tools/figuras/03_meteorologia.py`, los 10 mazos Anki de `tools/anki/mazos/03-meteorologia/`, la salida `03-meteorologia/index.typ` (para comprobar maquetación puntual de listas) y rastreo de derivados en los otros ocho libros, sus mazos Anki y `en/03-meteorology/`.
- **Fuera de alcance:** inspección visual página a página del PDF/EPUB compilado (más allá de comprobaciones puntuales en `index.typ`), auditoría directa del repositorio externo `examenes/`, guiones de audiolibro y auditoría lingüística completa de la edición inglesa `en/03-meteorology/`.
- **Fuentes inaccesibles:** el Anexo 3 de la OACI es de pago (se ha suplido mediante el Reglamento (UE) 2017/373 Parte MET, AIP España GEN 3.5 y el material oficial de AEMET PIB-M 2022).
- **Límite de competencia:** esta auditoría documental, pedagógica y editorial no sustituye la validación de un meteorólogo aeronáutico (AEMET), un instructor FI(S) con experiencia en montaña y onda, un aerodinamicista ni la interpretación oficial de AESA o EASA en las cuestiones abiertas.
