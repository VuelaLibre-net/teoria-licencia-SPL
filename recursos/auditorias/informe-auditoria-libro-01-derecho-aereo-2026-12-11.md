# Auditoría del libro 01: *Derecho Aéreo y Procedimientos de Control de Tránsito Aéreo (ATC)*

**Libro:** 01. Derecho Aéreo y Procedimientos de Control de Tránsito Aéreo (ATC)  
**Fuente:** `01-derecho-aereo-atc/`: `cap01…cap14-*.qmd`, `licencia.qmd`, `dedicatoria.qmd`, `epigrafe.qmd`, `reconocimientos.qmd`, `introduccion.qmd`, `apendice-syllabus-oficial-easa---derecho-aereo.qmd`, `glosario.qmd`, `bibliografia.qmd`, `colofon.qmd`, `contracubierta.qmd`  
**Versión:** `1.0-rc.17` (`01-derecho-aereo-atc/_quarto.yml:6`), más los cambios registrados en `[En curso]` de `CHANGELOG-01.md` (nueva manga de viento en `cap10`, nota sobre la marca ✓ en `reconocimientos.qmd` y ediciones/Anexo 3 en `bibliografia.qmd`)  
**Estado editorial:** Candidato de versión (`make estados`)  
**Fecha:** 2026-12-11  
**Modalidad:** completa (pedagógica, editorial y de rigor técnico/normativo sobre todo el libro)  
**Base de comparación:** `main` en `29e6bb3`  
**Diff revisado:** no aplica; la modalidad es completa. Informes y registros previos conciliados: `recursos/auditorias/informe-auditoria-libro-01-derecho-aereo-2026-10-01.md` y `recursos/auditorias/seguimiento-libro-01.md` (última actualización: 21-11-2026)  
**Verificación externa:** completa en fuentes primarias vigentes a 2026-12-11 (EUR-Lex consolidado, BOE consolidado, EASA *Easy Access Rules* y AIP España 2026), con las limitaciones declaradas en «Alcance y límites». Los Anexos de la OACI no accesibles en edición oficial se contrastaron mediante sus transposiciones vinculantes de la UE y el AIP España, haciéndolo constar en cada caso.

**Derivados revisados:**
- mazos Anki `tools/anki/mazos/01-derecho-aereo-atc/cap01…cap14.yml` (tarjetas vivas);
- las 29 figuras de `01-derecho-aereo-atc/imagenes/` (inspección visual directa);
- la edición inglesa `en/01-air-law-atc/`, rastreada como derivado de propagación y no auditada como traducción;
- capítulos de otros libros de la colección (`03`, `04`, `06`, `07`, `08`, `09`) que tratan la misma materia o reciben remisiones desde el libro 01.

---

## Resumen ejecutivo

El libro 01 ofrece una base pedagógica y editorial muy sólida para un futuro piloto de planeador (SPL). Tras las correcciones aplicadas desde octubre de 2026 (`1.0-rc.15`, `1.0-rc.17` y `[En curso]`), el manual mantiene un español de España natural y directo, distingue con rigor los matices propios del vuelo sin motor (la regla de ladera como convención y no SERA, los 5 km de visibilidad mínima para planeadores según el RD 1180/2018 art. 30, la separación real en clases C y D, la regla semicircular Norte–Sur española) y está notablemente actualizado en normativa (RD 1180/2018, RD 1029/2025, Ley 2/2024 y RD 141/2026 con la supresión de la CIAIAC el 15-07-2026, Reglamento 2015/1018 y régimen sancionador de la LSA). Además, 18 de sus 29 figuras —en especial los diagramas vectoriales rehechos en noviembre y la nueva manga de viento— alcanzan ya calidad de publicación definitiva.

Esta auditoría independiente no detecta **ningún hallazgo bloqueante**, pero sí **12 hallazgos de severidad alta** que impiden declarar el libro listo para su versión `1.0` sin una nueva ronda acotada de ajustes:

- **Normativa y rigor técnico (6 altas confirmadas en fuente primaria):**
  1. En `cap06`, su figura y Anki, la frontera de visibilidad VMC de 8 km se sitúa «por encima de FL 100» (y «hasta FL 100» en 5 km), cuando `SERA.5001` Tabla S5-1 exige **8 km a y por encima de 10.000 ft AMSL** (usando FL 100 sólo cuando la altitud de transición sea inferior a 10.000 ft).
  2. En `cap07` y Anki se afirma que «por encima de FL195 todo es clase C» sin advertir que **`SERA.5005 d) 2)` prohíbe el vuelo VFR por encima de FL195** salvo en espacio aéreo reservado o autorización específica hasta FL285.
  3. En `cap02` y `01-cap02-ciclo-arc.png` se omite la segunda condición acumulativa de prórroga del ARC (`ML.A.902 b) 2)`: mantenimiento realizado por organización aprobada Parte 145 o Parte CAO, salvo tareas de piloto-propietario).
  4. En `cap04` se omite que las horas y lanzamientos de recencia (`SFCL.160 a) 1)`) pueden realizarse **solo bajo supervisión de un FI(S)** (contradiciendo la propia figura del capítulo), y el post-it introduce la sigla `FE(S)` sin haberla usado en el cuerpo.
  5. En `cap12`, una obligación vinculante (`SFCL.045`) queda dentro de una lista encabezada como «buenas prácticas, no obligaciones de esas normas», omitiendo además el cuarto requisito documental (datos suficientes del libro de vuelo).
  6. En `cap13`, la exclusión de «el revestimiento» en la definición de accidente recorta el matiz legal del art. 2.1 b) del Reglamento (UE) 996/2010 («pequeñas abolladuras o perforaciones»), un punto crítico en planeadores de composite de estructura monocasco.
- **Cobertura del syllabus y pedagogía (3 altas):** ausencia del **Nivel de Transición (TL)** y la **Capa de Transición** en `cap06` (`SYL-01`); ausencia de los **volúmenes estructurales del espacio aéreo** (FIR/UIR, CTR, TMA, CTA, AWY, ATZ) en `cap07` (`SYL-02`); y simplificación arriesgada en `cap10` y su figura de circuito al describir el tramo final como «con frenos fuera» (`PED-01`).
- **Coherencia y derivados (3 altas):** contradicción directa entre Libro 01 (`cap07`, correcto frente a AIP ENR 1.6) y Libro 09 (`cap07`) sobre obligatoriedad del transpondedor (`COH-01`); mazo Anki `cap10.yml` sin ninguna tarjeta sobre campos externos ni tomas fuera de campo (`COH-02`); y contradicción en el post-it y Anki de `cap12`, que vuelven a meter las mercancías peligrosas dentro de *security* (`COH-03`).

A ello se suman hallazgos medios de cobertura del syllabus (térmica en grupo y `SERA.3210 c)` en `cap05`; requisitos de obtención de la SPL en `cap04`; Anexos/SARPS y EUROCONTROL en `cap01`; Enmiendas AIP y campos D/F/G de NOTAM en `cap09`; TSA/TRA/AUP/FIZ en `cap08`), tres figuras recién incorporadas o rehechas sin ninguna cita `@fig-` en el texto, desajustes en `glosario.qmd` (faltan `PLB`, `ARCC`, `ATO`/`DTO`, `TA`/`TL`, mientras 21 entradas no aparecen en ningún capítulo) y figuras heredadas o rehechas que conviene corregir (especialmente la pirámide de clases `01-cap07-clases-espacio-aereo.jpg` y el planeador con viento en cola en `01-cap05-alturas-minimas.jpg`).

| Dimensión | Veredicto | Motivo breve |
| --- | --- | --- |
| Calidad pedagógica | requiere correcciones | Tono excelente y adaptado al planeador, pero con 1 simplificación operacional arriesgada («frenos fuera» en final), 2 figuras con modelos espaciales/aerodinámicos erróneos (`cap05`, `cap07`) y ausencias clave de andamiaje (TL/Capa de Transición, CTR vs. TMA, micro-casos en `cap06`–`cap07`). |
| Calidad editorial | requiere correcciones | Maqueta, voz y estructura muy consistentes; penalizan 3 figuras huérfanas sin `@fig-`, tablas sin `{#tbl-...}`, desajustes cuerpo/post-it/Anki/glosario y erratas menores (`U+200B`, `º` vs. `°`, `121.5`, `transponder`). |
| Fiabilidad técnica y normativa | requiere correcciones *(incompleta en puntos abiertos de experto)* | 6 hallazgos altos normativos/técnicos confirmados en fuentes primarias. Persisten preguntas abiertas de especialista arrastradas de `seguimiento-libro-01.md`. |
| Cobertura del syllabus | requiere correcciones | Los 14 epígrafes del AMC1 SFCL.130 están presentes, pero hay huecos examinables relevantes en 1.4, 1.5, 1.6 y 1.7 (y menores en 1.1, 1.2, 1.3, 1.8, 1.9 y 1.14). |
| Coherencia y derivados | requiere correcciones | Contradicción frontal Libro 01 vs. Libro 09 (transpondedor), `cap10.yml` sin campos externos, `cap12.yml` mezclando mercancías peligrosas con *security*, y siglas sin definir en cuerpo/glosario (`FE(S)`, `ATO`/`DTO`, `PLB`, `ARCC`). |

**Recomendación editorial:** **`apto con correcciones`.** No hay bloqueantes ni necesidad de reestructurar el libro; con las correcciones de prioridad 1 y 2 quedaría listo para cerrar la versión `1.0`.

### Veredicto por capítulo

| Cap. | Título | Peor hallazgo | Recomendación |
| --- | --- | --- | --- |
| 01 | Derecho internacional: convenios, acuerdos y organizaciones | media (SYL-03, PED-02) | apto con correcciones |
| 02 | Aeronavegabilidad | alta (NOR-01) | apto con correcciones |
| 03 | Marcas de nacionalidad y matrícula de aeronaves | media (SYL-03, PED-02) | apto con correcciones |
| 04 | Licencias de personal | alta (NOR-02) | apto con correcciones |
| 05 | Reglas del aire | media (SYL-03, PED-02, NOR-07) | apto con correcciones |
| 06 | Procedimientos para navegación aérea: operaciones de aeronaves | alta (NOR-03, SYL-01) | apto con correcciones |
| 07 | Reglamentación de tránsito aéreo: estructura del espacio aéreo | alta (SYL-02, NOR-04, COH-01) | apto con correcciones |
| 08 | Servicio de Tránsito Aéreo (ATS) y ATM | media (SYL-03, COH-04) | apto con correcciones |
| 09 | Servicios de Información Aeronáutica (AIS) | media (SYL-03, PED-02) | apto con correcciones |
| 10 | Aeródromos y campos de despegue externos | alta (PED-01, COH-02) | apto con correcciones |
| 11 | Búsqueda y salvamento | media (PED-02, PED-03, COH-04) | apto con correcciones |
| 12 | Seguridad (*security*) | alta (NOR-05, COH-03) | apto con correcciones |
| 13 | Notificación de accidentes | alta (NOR-06) | apto con correcciones |
| 14 | Derecho nacional | media (NOR-07, ED-01) | apto con correcciones |
| — | Glosario | media (COH-04) | apto con correcciones |
| — | Bibliografía y preliminares | baja (ED-02) | apto con correcciones |

---

## Hallazgos

Los hallazgos se ordenan por severidad y, dentro de ella, por capítulo de aparición. Los defectos menores de edición y ortotipografía se agrupan en una tabla compacta al final de la sección.

### Bloqueante

Ninguno.

---

### Alta

#### [NOR-01] Prórroga del ARC (`cap02`): omisión de la condición de mantenimiento en organización aprobada (`ML.A.902 b) 2)`)

**Categoría:** normativa  
**Dimensiones afectadas:** normativa, técnica, coherencia  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `01-derecho-aereo-atc/cap02-aeronavegabilidad.qmd:31`; `01-derecho-aereo-atc/imagenes/01-cap02-ciclo-arc.png`

> Su validez es de **un año**, así que toca renovarlo o prorrogarlo anualmente. Admite dos prórrogas consecutivas sin nueva revisión completa, es decir, 1 año + 1 año + 1 año, pero sólo si la misma organización —una CAMO o, en aviación ligera, una CAO— ha gestionado la aeronavegabilidad del planeador sin interrupción desde que se expidió (ML.A.902).

**Problema:** Aunque la referencia `ML.A.902` es correcta en la consolidación vigente (enmienda M21), `ML.A.902 b)` establece **tres condiciones acumulativas** para prorrogar un CRA/ARC: (1) gestión ininterrumpida por la misma CAMO o CAO desde su expedición; (2) **que el mantenimiento desde la expedición del CRA haya sido realizado por una organización de mantenimiento aprobada Parte 145 o Parte CAO** (admitiendo tareas de piloto-propietario liberadas por este o por personal certificador independiente); y (3) ausencia de pruebas o motivos para creer que la aeronave no es aeronavegable. Tanto el texto como la figura `01-cap02-ciclo-arc.png` presentan únicamente la primera condición, lo que además diverge de `08-aeronave-sistemas/cap09-aeronavegabilidad-y-mantenimiento.qmd:24`.

**Impacto:** Un propietario o club puede creer que mantener el contrato con una CAMO/CAO basta para prorrogar el ARC aunque el mantenimiento anual lo haya realizado un técnico certificador independiente fuera de una organización aprobada, perdiendo el derecho a prórroga.

**Evidencia:** Reglamento (UE) n.º 1321/2014, texto consolidado a `07.08.2026` (`02014R1321`, p. 304–305), Anexo V *ter* (Parte ML), `ML.A.902 b) 1)–3)`: *«El CRA solo podrá ser prorrogado [...] siempre que se cumplan las siguientes condiciones: 1) Esa organización ha gestionado el mantenimiento de la aeronavegabilidad de la aeronave de forma ininterrumpida desde la expedición del CRA; 2) El mantenimiento de la aeronave lo ha realizado, desde la expedición del CRA, una organización de mantenimiento aprobada de conformidad con el anexo II (parte 145) o con el anexo V quinquies (parte CAO). [...] El mantenimiento a que se refiere el párrafo primero, punto 2, podrá incluir tareas de mantenimiento del piloto-propietario realizadas y declaradas aptas para el servicio por este o por personal certificador independiente.»* Consultado el 2026-12-11 en `recursos/fuentes/ue/reg-1321-2014-aeronavegabilidad-part-ml-consol-2026-08-07.pdf`.

**Propuesta:** Precisar en `cap02:31` y en la nota inferior de `01-cap02-ciclo-arc.png`: *«...pero sólo si desde su expedición la misma CAMO o CAO ha gestionado la aeronavegabilidad sin interrupción y el mantenimiento lo ha realizado una organización aprobada (Parte 145 o CAO, salvo las tareas de piloto-propietario permitidas) (ML.A.902 b)).»*

**Derivados afectados:** figura `01-cap02-ciclo-arc.png` (y su generador `tools/figuras/01_derecho_aereo.py`); edición inglesa `en/01-air-law-atc/cap02-airworthiness-of-aircraft.qmd:36`.

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-01.md`.

---

#### [NOR-02] Recencia «5-15-2» (`cap04`): omisión de «solo bajo supervisión de un FI(S)» y aparición de `FE(S)` sólo en el resumen

**Categoría:** normativa  
**Dimensiones afectadas:** normativa, coherencia, pedagogía  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `01-derecho-aereo-atc/cap04-licencias-de-personal.qmd:40, 46, 80`

> L40: 1. **5 horas** de vuelo como piloto al mando (o doble mando).  
> L46: Para despertarlos tienes dos caminos: pasar una **verificación de competencia** (**proficiency check**) con un examinador, o volar con instructor en doble mando hasta completar lo que te falte (@fig-01-cap04-recencia-flow).  
> L80: * **Recencia (5-15-2)**: en los últimos 24 meses, 5 horas de vuelo (como PIC, doble mando o con FI(S)), 15 lanzamientos y 2 vuelos de entrenamiento con un FI(S). Si no llegas, vuela con instructor hasta cumplirlos o supera una verificación de competencia con un FE(S).

**Problema:**
1. `SFCL.160 a) 1)` permite acreditar las 5 horas y los 15 lanzamientos (así como recuperar los que falten) «como piloto al mando o de vuelo en doble mando **o solo bajo la supervisión de un FI(S)**». Las líneas 40 y 46 omiten el vuelo solo supervisado, contradiciendo directamente la propia figura `01-cap04-recencia-requisitos.png` (enlazada en L46) y el apartado de `SFCL.155` (L57).
2. El resumen amarillo (`cap04:80`) introduce la sigla **`FE(S)`** sin haber aparecido en el cuerpo del capítulo (L46 dice sólo «un examinador»), y usa la expresión confusa «doble mando o con FI(S)».

**Impacto:** El alumno que necesite recuperar lanzamientos de recencia en un club con monoplazas puede creer que no puede hacerlo solo bajo supervisión de un FI(S); además, en el repaso final encuentra una sigla no introducida en el texto.

**Evidencia:** Reglamento de Ejecución (UE) 2018/1976, texto consolidado a `15.11.2021` (`02018R1976`, p. 27–28), Anexo III (Part-SFCL), `SFCL.160 a) 1)`: *«han completado en planeadores al menos cinco horas de vuelo como piloto al mando o de vuelo en doble mando o solo bajo la supervisión de un FI(S), que, para los planeadores, excluidos los TMG, incluya al menos: i) quince lanzamientos, y ii) dos vuelos de entrenamiento con un FI(S)»*. Consultado el 2026-12-11 en `recursos/fuentes/ue/reg-2018-1976-part-sao-sfcl-consol-2021-11-15.pdf`.

**Propuesta:** Alinear L40, L46 y L80 con la fórmula exacta «como PIC, en doble mando o solo bajo supervisión de un FI(S)», introducir `FE(S)` (examinador de vuelo de planeadores) en L46, y completar la tarjeta `recencia-por-metodo-de-lanzamiento` en `cap04.yml:57` añadiendo «o solo bajo supervisión de un FI(S)».

**Derivados afectados:** resumen (`cap04:80`), Anki (`tools/anki/mazos/01-derecho-aereo-atc/cap04.yml:57`), edición inglesa `en/01-air-law-atc/cap04-personnel-licensing.qmd`.

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-01.md`.

---

#### [NOR-03] Umbral VMC de 8 km mal acotado en `cap06`, figura y Anki («Hasta FL 100» / «Por encima de FL 100»)

**Categoría:** normativa  
**Dimensiones afectadas:** normativa, técnica, pedagogía, coherencia  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `01-derecho-aereo-atc/cap06-procedimientos-para-navegacion-aerea-operaciones-de-aeronaves.qmd:27, 29, 97`; `01-derecho-aereo-atc/imagenes/01-cap06-minimos-vmc.png`; `tools/anki/mazos/01-derecho-aereo-atc/cap06.yml:19`

> L27: `### Por encima de 3.000 ft AMSL (hasta FL 100)`  
> L29: Visibilidad de 5 km y distancia a nubes de 1.500 m en horizontal y 1.000 ft en vertical, estés en el espacio aéreo que estés. Y un dato para los días grandes de onda: por encima de FL 100, la visibilidad mínima sube a **8 km**.

**Problema:** Doble error en la frontera de la Tabla S5-1 de `SERA.5001`:
1. **Inclusión del borde:** el mínimo de **8 km** rige **«A 3 050 m (10 000 ft) AMSL o por encima»**, y el de 5 km **«Por debajo de 3 050 m (10 000 ft) AMSL»**. Escribir «hasta FL 100» (= 5 km) y «por encima de FL 100» (= 8 km) sitúa exactamente `FL 100` / `10.000 ft AMSL` en la franja de 5 km, cuando legalmente ya exige **8 km**. (De igual modo, la banda inferior de `cap06:18` incluye el borde: «A y por debajo de 3.000 ft AMSL o 1.000 ft AGL».)
2. **Referencia vertical (`10.000 ft AMSL` vs. `FL 100`):** `SERA.5001` fija el límite en `10.000 ft AMSL` y añade en la nota `(*)` que sólo se utiliza `FL 100` *cuando la altitud de transición sea inferior a 10.000 ft AMSL*. En el TMA de Madrid (TA = 13.000 ft, citada en `cap06:54`), entre 10.000 y 12.500 ft se vuela con QNH y ya aplican los 8 km de visibilidad.

**Impacto:** Pregunta clásica del examen teórico EASA/AESA contestada erróneamente por el alumno, e imprecisión operativa en vuelos de onda en torno al TMA de Madrid.

**Evidencia:** Reglamento de Ejecución (UE) n.º 923/2012 (SERA), texto consolidado a `01.05.2025` (`02012R0923`), `SERA.5001`, Tabla S5-1 y nota `(*)`: *«A 3 050 m (10 000 ft) AMSL o por encima → 8 km»; «Por debajo de 3 050 m (10 000 ft) AMSL y por encima de 900 m (3 000 ft) AMSL, o por encima de 300 m (1 000 ft) sobre el terreno, de ambos valores el mayor → 5 km»; «(*) Cuando el nivel de la altitud de transición es inferior a los 3 050 m (10 000 ft) AMSL, debe usarse el nivel de vuelo 100 en lugar de 10 000 ft.»* Consultado el 2026-12-11 en `recursos/fuentes/ue/reg-923-2012-sera-consol-2025-05-01.pdf`.

**Propuesta:** Ajustar texto (`cap06:18, 27, 29, 97`), figura `01-cap06-minimos-vmc.png` (`tools/figuras/01_derecho_aereo.py`) y tarjeta `minimos-vmc-generales` (`cap06.yml:19`) a «Por debajo de 10.000 ft AMSL (o FL 100 si la TA es inferior)» = 5 km y «A y por encima de 10.000 ft AMSL (o FL 100)» = 8 km.

**Derivados afectados:** resumen (`cap06:97`), figura `01-cap06-minimos-vmc.png`, Anki (`tools/anki/mazos/01-derecho-aereo-atc/cap06.yml:19`), edición inglesa (`en/01-air-law-atc/cap06-procedures-for-air-navigation-aircraft-operations.qmd:32, 34, 102`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-01.md` y validar con `make anki`.

---

#### [SYL-01] Omisión del Nivel de Transición (TL) y la Capa de Transición en `cap06`

**Categoría:** syllabus  
**Dimensiones afectadas:** syllabus, técnica, pedagogía  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `01-derecho-aereo-atc/cap06-procedimientos-para-navegacion-aerea-operaciones-de-aeronaves.qmd:54, 64, 99`

> L64: Por debajo de la **Altitud de Transición** (6.000 ft en la mayor parte de España, salvo excepciones como Madrid o Granada), volamos con **QNH** (Altitud). Por encima, calamos **1013,25 hPa** y volamos en **Niveles de Vuelo (FL)**.

**Problema:** El capítulo explica únicamente la **Altitud de Transición (TA)** y presenta el cambio entre QNH y 1013,25 hPa como una línea única bidireccional. Omite por completo el **Nivel de Transición (TL)** (nivel de vuelo más bajo utilizable por encima de la TA, variable según el QNH, al cruzar el cual se cala QNH **en descenso**) y la **Capa de Transición** (espacio mínimo de 1.000 ft entre TA y TL en el que no se mantiene vuelo horizontal de crucero). Además, `cap06:37` y `01-cap06-regla-semicircular.png` yuxtaponen `6.500 ft` y `FL 65` sin advertir que con TA = 6.000 ft no se vuela en 6.500 ft QNH y que con QNH bajo `FL 65` puede caer en la capa de transición y no ser utilizable.

**Impacto:** Riesgo operacional en descensos con bajas presiones (mantener 1013,25 hPa hasta la TA sitúa el planeador por debajo de la altitud indicada respecto al terreno y tráficos en QNH) y laguna troncal del epígrafe 1.6 del syllabus.

**Evidencia:** EASA *Easy Access Rules for Sailplanes* (rev. sept. 2020, PDF nov. 2022), `AMC1 SFCL.130`, epígrafe 1.6; AIP España `ENR 1.7` (Procedimientos de reglaje altimétrico: TA, TL y capa de transición ≥ 1.000 ft). Consultado el 2026-12-11 en `recursos/fuentes/easa/easa-easy-access-rules-sailplanes-2022-11.pdf` y `recursos/fuentes/aip/aip-espana-ENR_1_7_es.pdf`.

**Propuesta:** Añadir en `cap06` (sección de altimetría) un párrafo breve que diferencie ascenso (cruzar TA → calar 1013,25 hPa), descenso (cruzar TL → calar QNH) y Capa de Transición (sin crucero horizontal), actualizar `cap06:99`, `cap06.yml:49-58` e incorporar `TA`, `TL` y `Capa de transición` a `glosario.qmd`.

**Derivados afectados:** resumen (`cap06:99`), glosario, Anki (`cap06.yml`), edición inglesa `en/`.

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-01.md`.

---

#### [SYL-02] Ausencia de los volúmenes estructurales del espacio aéreo (FIR/UIR, CTR, TMA, CTA, AWY, ATZ) en `cap07`

**Categoría:** syllabus  
**Dimensiones afectadas:** syllabus, pedagogía  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `01-derecho-aereo-atc/cap07-reglamentacion-de-transito-aereo-estructura-del-espacio-aereo.qmd:40`

> Por debajo de FL195 y fuera de TMA, CTR y aerovías, el espacio aéreo español es mayoritariamente Clase G; las clases A, C, D y E están en rutas y entornos aeroportuarios.

**Problema:** En el capítulo dedicado a la *estructura del espacio aéreo*, el texto utiliza `TMA`, `CTR` y `aerovías` sin definirlos en ningún punto del libro, y ni siquiera cita `FIR/UIR`, `CTA` o `ATZ` (pese a que `ATZ`, `AWY` y `CTA` figuran sin uso en `glosario.qmd`).

**Impacto:** En vuelo a vela, la decisión táctica básica frente a la carta VFR es distinguir un **CTR** (desde el suelo `SFC`: obliga a rodearlo o pedir autorización) de un **TMA** (suelo escalonado en altura: permite volar por debajo en Clase G respetando el techo). Sin definir estos volúmenes, la tabla de clases A–G queda desconectada de la estructura real del espacio aéreo exigida por el epígrafe 1.7.

**Evidencia:** EASA *Easy Access Rules for Sailplanes*, `AMC1 SFCL.130`, epígrafe 1.7 (*Air traffic regulations: airspace structure*); AIP España `ENR 2.1`. Consultado el 2026-12-11.

**Propuesta:** Añadir una subsección concisa «Los volúmenes del espacio aéreo» (FIR/UIR, CTR, TMA, CTA, aerovías y ATZ) explicando la diferencia operativa CTR vs. TMA para planeadores, e integrar esos volúmenes al rehacer `01-cap07-clases-espacio-aereo.jpg` como corte vertical real (ver `[PED-02]`).

**Derivados afectados:** resumen, Anki (`cap07.yml`), glosario (añadir `UIR`), figura `01-cap07-clases-espacio-aereo.jpg`, edición inglesa `en/`.

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-01.md`.

---

#### [NOR-04] `cap07` afirma «por encima de FL195 todo es clase C» sin advertir la prohibición general de VFR sobre FL195

**Categoría:** normativa  
**Dimensiones afectadas:** normativa, técnica, seguridad  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `01-derecho-aereo-atc/cap07-reglamentacion-de-transito-aereo-estructura-del-espacio-aereo.qmd:40`; `tools/anki/mazos/01-derecho-aereo-atc/cap07.yml:35-36`

> Y por encima de FL195 todo es clase C (SERA.6001 b)).

**Problema:** Aunque `SERA.6001 b)` clasifica el espacio por encima de FL195 como Clase C, **`SERA.5005 d) 2)` prohíbe los vuelos VFR por encima de FL195**, salvo en espacio aéreo reservado específicamente para ello (ventanas/zonas de onda) o hasta FL285 inclusive con autorización ATS según procedimientos publicados en el AIP. Tal como queda redactado tras la tabla de clases, el alumno puede deducir que en un día de onda basta pedir autorización por radio para subir sobre FL195.

**Impacto:** Riesgo de incursión ilegal en espacio aéreo superior durante vuelos de onda a gran altitud y error en una pregunta frecuente del examen teórico (techo general de operación VFR).

**Evidencia:** Reglamento de Ejecución (UE) n.º 923/2012 (consolidado `01.05.2025`, `02012R0923`, p. 37–38), `SERA.5005 d) 2)`: *«Los vuelos VFR no se realizarán: [...] 2) por encima del nivel de vuelo 195. Las excepciones a este requisito son las siguientes: i) se haya establecido por los Estados miembros un espacio aéreo reservado [...]; o ii) el espacio aéreo hasta el nivel de vuelo 285, inclusive, cuando la dependencia de ATS responsable haya autorizado el tránsito VFR...»*. Consultado el 2026-12-11 en `recursos/fuentes/ue/reg-923-2012-sera-consol-2025-05-01.pdf`.

**Propuesta:** Completar la frase en `cap07:40` y `cap07.yml:35-36`: *«...pero el vuelo VFR por encima de FL195 está prohibido por norma general, salvo en espacio aéreo reservado al efecto (como ventanas de onda) o hasta FL285 con autorización ATS según los procedimientos del AIP (SERA.5005 d) 2)).»*

**Derivados afectados:** Anki (`cap07.yml:35-36`), edición inglesa (`en/01-air-law-atc/cap07-air-traffic-regulations-airspace-structure.qmd:45`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-01.md` y validar con `make anki`.

---

#### [COH-01] Contradicción frontal entre Libro 01 (`cap07`) y Libro 09 (`cap07`) sobre el transpondedor

**Categoría:** coherencia  
**Dimensiones afectadas:** coherencia, normativa  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `01-derecho-aereo-atc/cap07-reglamentacion-de-transito-aereo-estructura-del-espacio-aereo.qmd:37` frente a `09-navegacion/cap07-uso-de-ats.qmd:44, 95`

> Libro 01 (`cap07:37`): El **transpondedor** no depende de la clase de espacio. En España es obligatorio, salvo las excepciones que conceda la Dirección General de Aviación Civil, en tres casos: a **FL145 o superior** (cuenta en los días de onda), dentro de los TMA de Madrid, Zaragoza, Sevilla, Barcelona, Palma, Valencia y Canarias a cualquier nivel, y en las **TMZ** (AIP España, ENR 1.6).  
> Libro 09 (`cap07:44`): Su uso es **obligatorio en las zonas de uso de transpondedor (TMZ) y allí donde lo exijan la clase de espacio aéreo o el AIP-España (ENR 1.6)** —las clases A y C lo requieren, y la D generalmente; véase la tabla del **Libro 1 — Derecho Aéreo y Procedimientos de Control de Tránsito Aéreo (ATC)**, capítulo 7—

**Problema:** Verificado en el AIP España `ENR 1.6` vigente, **el Libro 01 es el que refleja fielmente la norma española**, pero el Libro 09 no se actualizó tras la reforma de octubre y afirma lo contrario, remitiendo además a una columna de transpondedor inexistente en la tabla del Libro 01.

**Impacto:** El alumno que estudia ambos libros de la colección recibe reglas incompatibles sobre cuándo es ilegal operar sin transpondedor en espacio aéreo controlado.

**Evidencia:** AIP España `ENR 1.6`, apartado 2.1 (`AIRAC AMDT 02/26`, WEF `19-MAR-26`, p. `ENR 1.6-6`): *«Con las excepciones que la Dirección General de Aviación Civil pueda conceder, el empleo del transpondedor SSR es obligatorio para todas las aeronaves en vuelo: a. Dentro de las FIR/UIR Madrid, Barcelona y Canarias a FL145 o superior; b. Dentro de las Áreas de Control Terminal de Madrid, Zaragoza, Sevilla, Barcelona, Palma de Mallorca, Valencia junto con sus espacios aéreos delegados (ver ENR 2.2) y Canarias a cualquier nivel; y c. Dentro de las zonas obligatorias de transpondedor (TMZ).»* Consultado el 2026-12-11 en `recursos/fuentes/aip/aip-espana-ENR_1_6_es.pdf`.

**Propuesta:** Corregir `09-navegacion/cap07-uso-de-ats.qmd:44, 95` para alinearlo con el Libro 01 y `ENR 1.6`, añadir una tarjeta en `tools/anki/mazos/01-derecho-aereo-atc/cap07.yml` sobre los tres supuestos de obligatoriedad del transpondedor en España, y precisar opcionalmente «junto con sus espacios aéreos delegados» en `01-derecho-aereo-atc/cap07:37`.

**Derivados afectados:** otro capítulo (`09-navegacion/cap07-uso-de-ats.qmd`, y su edición inglesa), Anki (`cap07.yml`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-09.md` (y `CHANGELOG-01.md` si se añade el matiz de espacios delegados).

---

#### [PED-01] `cap10` y `01-cap10-circuito-transito.jpg` simplifican el tramo final a «con frenos fuera»

**Categoría:** pedagógica  
**Dimensiones afectadas:** pedagogía, técnica, seguridad  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** no aplicable *(criterio técnico-operativo consolidado de instrucción en vuelo a vela)*  
**Ubicación:** `01-derecho-aereo-atc/cap10-aerodromos-y-campos-de-despegue-externos.qmd:25`; `01-derecho-aereo-atc/imagenes/01-cap10-circuito-transito.jpg`

> 3. **Final**: enfilado a pista, con frenos fuera.

**Problema:** En un planeador, la senda de aproximación final se regula **modulando** los frenos aerodinámicos (habitualmente en torno a una apertura intermedia que conserve margen tanto para corregir por alto como por bajo), nunca con una posición fija «con frenos fuera». Tanto el texto como la etiqueta de la figura (`Final: frenos fuera`) instalan una simplificación rígida.

**Impacto:** Consolida un modelo mental inseguro en la fase más crítica del vuelo (quedarse corto en final al mantener frenos desplegados sin modular).

**Evidencia:** Principio estándar de técnica de aproximación en vuelo a vela (FAA-H-8083-13B *Glider Flying Handbook*, 2024, cap. 8; DAeC *Methodik der Segelflugausbildung*, 2022; coherencia con Libro 06 cap. 4).

**Propuesta:** Sustituir `cap10:25` por *«3. **Final**: enfilado a pista, controlando la senda con los frenos aerodinámicos (en una apertura intermedia de referencia que deje margen para abrir o cerrar según haga falta).»* y actualizar la etiqueta de `01-cap10-circuito-transito.jpg` a *«Final: senda controlada con frenos»*.

**Derivados afectados:** figura `01-cap10-circuito-transito.jpg`, edición inglesa `en/`.

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-01.md`.

---

#### [COH-02] El mazo Anki `cap10.yml` omite por completo los campos externos y las tomas fuera de campo

**Categoría:** coherencia  
**Dimensiones afectadas:** coherencia, syllabus, pedagogía  
**Severidad:** alta *(en el derivado Anki)*  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `tools/anki/mazos/01-derecho-aereo-atc/cap10.yml:11-38` frente a `01-derecho-aereo-atc/cap10-aerodromos-y-campos-de-despegue-externos.qmd:56-72`

**Problema:** `cap10.yml` sólo conserva tres tarjetas (`sentido-del-circuito`, `area-de-senales`, `buscar-el-area-de-senales`) basadas en un resumen previo a la reforma `1.0-rc.15`, omitiendo íntegramente la segunda mitad del capítulo y del epígrafe 1.10 (`SAO.OP.100`, aeródromo eventual RD 1189/2011 con límites 40/año y 15/mes, permiso del propietario, aviso de llegada `SERA.4020`, seguro Reg. 785/2004). Además, `area-de-senales` agrupa ocho señales en una única tarjeta básica (carga cognitiva excesiva) y repite la denominación impropia «Cruz roja con diagonales amarillas».

**Impacto:** El alumno que repasa el libro con los mazos Anki oficiales deja sin estudiar toda la normativa de campos de despegue externos y tomas fuera de campo.

**Propuesta:** Añadir 2–3 tarjetas nuevas en `cap10.yml` (sin renombrar los `id` existentes) cubriendo campos externos/aeródromo eventual y actuaciones tras toma fuera de campo, y depurar la denominación de las señales en `area-de-senales`.

**Derivados afectados:** Anki (`tools/anki/mazos/01-derecho-aereo-atc/cap10.yml` y paquete `.apkg`), edición inglesa `en/`.

**Acción editorial al aplicar:** validar con `make anki` y registrar en `[En curso]` de `CHANGELOG-01.md`.

---

#### [NOR-05] `cap12` encuadra una obligación legal vinculante (`SFCL.045`) como «buena práctica» y omite los datos del libro de vuelo

**Categoría:** normativa  
**Dimensiones afectadas:** normativa, coherencia, pedagogía  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `01-derecho-aereo-atc/cap12-seguridad.qmd:28, 32` frente a `01-derecho-aereo-atc/cap02-aeronavegabilidad.qmd:57`

> L28: Aunque vueles un planeador en un campo pequeño, la **security** también va contigo. Lo que sigue son buenas prácticas, no obligaciones de esas normas:  
> L32: * **Documentación**: cuando ejerzas las atribuciones de tu licencia, lleva encima la licencia, el certificado médico y un documento de identidad con foto; en vuelos a la vista del aeródromo pueden quedarse en él. Preséntalos sin demora si te los pide un representante autorizado de la autoridad competente (SFCL.045).

**Problema:**
1. Situar `SFCL.045` dentro de una lista encabezada como «buenas prácticas, no obligaciones de esas normas» induce a creer que portar y presentar la documentación del piloto no es obligatorio; aunque no deriva del Reglamento (CE) 300/2008, sí es una **obligación jurídica vinculante** de Part-SFCL.
2. Omite el cuarto documento exigido por `SFCL.045 a) 4)` («datos suficientes en el libro de vuelo que demuestren el cumplimiento de los requisitos de este anexo»), contradiciendo a `cap02:57`, Libro 06 (`cap01:170`) y Libro 08 (`cap08:35`).

**Impacto:** El alumno puede considerar opcional llevar la documentación y la acreditación de recencia en vuelos de distancia.

**Evidencia:** Reglamento de Ejecución (UE) 2018/1976 (consolidado `15.11.2021`, `02018R1976`, p. 20), `SFCL.045 a) 1)–4)`: *«Cuando ejerzan las atribuciones derivadas de una SPL, los titulares de la misma deberán llevar consigo lo siguiente: 1) una SPL válida; 2) un certificado médico válido; 3) un documento de identificación personal con su fotografía; 4) datos suficientes en el libro de vuelo que demuestren el cumplimiento de los requisitos del presente anexo.»* Consultado el 2026-12-11 en `recursos/fuentes/ue/reg-2018-1976-part-sao-sfcl-consol-2021-11-15.pdf`.

**Propuesta:** Sacar la viñeta de documentación fuera de la lista de «buenas prácticas» a un párrafo breve propio («Al margen del reglamento de *security*, la Part-SFCL sí te obliga a llevar encima...») e incorporar los «datos suficientes de tu libro de vuelo».

**Derivados afectados:** edición inglesa (`en/01-air-law-atc/cap12-security.qmd:37`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-01.md`.

---

#### [COH-03] `cap12` (post-it y Anki) vuelve a meter las mercancías peligrosas dentro de *security*, contradiciendo el propio capítulo

**Categoría:** coherencia  
**Dimensiones afectadas:** coherencia, pedagogía, normativa  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `01-derecho-aereo-atc/cap12-seguridad.qmd:36, 53`; `tools/anki/mazos/01-derecho-aereo-atc/cap12.yml:20-28`

> `cap12:36`: Ojo con no confundir dos cosas. Los **artículos prohibidos** son asunto de *security* [...] Las **mercancías peligrosas** son asunto de *safety* (Anexo 18 de la OACI)  
> `cap12:53`: * **Tu deber**: no dejar el avión abierto o accesible a desconocidos, no permitir mercancías peligrosas a bordo (SAO.GEN.150, salvo cantidades razonables para la seguridad del vuelo) y respetar las zonas restringidas de los aeropuertos.  
> `cap12.yml:22-27`: `¿Qué te toca a ti en materia de **security**?` → `**No dejar el avión abierto o accesible a desconocidos, no permitir mercancías peligrosas a bordo** [...]`

**Problema:** El capítulo establece con gran claridad en `cap12:36` que las mercancías peligrosas pertenecen a *safety* (Anexo 18 / `SAO.GEN.150`) y no a *security* (Anexo 17 / Reg. 300/2008), pero el resumen amarillo y sobre todo la tarjeta Anki `deberes-de-security` vuelven a encuadrarlas dentro de *security*.

**Impacto:** Deshace en el repaso la distinción conceptual principal del capítulo, muy habitual en el examen teórico.

**Propuesta:** Separar en el post-it de `cap12` una viñeta de *security* (protección del planeador y respeto a zonas restringidas) y otra específica de mercancías peligrosas (*safety*, `SAO.GEN.150`), y corregir el reverso de `deberes-de-security` en `cap12.yml` (añadiendo una tarjeta propia sobre *artículos prohibidos vs. mercancías peligrosas*).

**Derivados afectados:** resumen (`cap12:53`), Anki (`cap12.yml:20-28`), edición inglesa `en/`.

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-01.md` y validar con `make anki`.

---

#### [NOR-06] `cap13` excluye «el revestimiento» de la definición de accidente sin el matiz de daños menores (crítico en planeadores de composite)

**Categoría:** normativa  
**Dimensiones afectadas:** normativa, técnica, seguridad  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `01-derecho-aereo-atc/cap13-notificacion-de-accidentes.qmd:17`

> Ojo: los daños limitados a piezas como los extremos de las alas, las ruedas, los frenos o el revestimiento no bastan, por sí solos, para que sea un accidente (Reglamento (UE) 996/2010, art. 2).

**Problema:** El art. 2.1 b) del Reglamento (UE) n.º 996/2010 sólo excluye daños menores en el revestimiento —literalmente **«revestimiento de la aeronave (como pequeñas abolladuras o perforaciones en el revestimiento)»**—, no cualquier daño al revestimiento. En planeadores modernos de fibra de vidrio o carbono, el revestimiento (*skin*) es elemento resistente en estructura monocasco o panel sándwich (como explica el propio `08-aeronave-sistemas/cap01-estructura.qmd:54, 60`): una rotura o deslaminación importante del revestimiento sí compromete la resistencia estructural y sí constituye accidente.

**Impacto:** Riesgo de infranotificar un accidente real con daño estructural en un planeador de composite tras una toma dura o golpe en tierra, y fallo en preguntas de examen sobre las excepciones de la definición de accidente.

**Evidencia:** Reglamento (UE) n.º 996/2010, texto consolidado a `19.05.2024` (`02010R0996`), art. 2, punto 1, letra b): *«revestimiento de la aeronave (como pequeñas abolladuras o perforaciones en el revestimiento)»*. Consultado el 2026-12-11 en `recursos/fuentes/ue/reg-996-2010-investigacion-accidentes-consol-2024-05-19.pdf`.

**Propuesta:** Sustituir «o el revestimiento» por *«o daños menores en el revestimiento (como pequeñas abolladuras o perforaciones; en un planeador de materiales compuestos, una rotura o deslaminación del revestimiento sí puede afectar a la resistencia estructural)»*.

**Derivados afectados:** edición inglesa `en/01-air-law-atc/cap13-accident-reporting.qmd`.

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-01.md`.

---

### Media

#### [SYL-03] Huecos de cobertura examinable del syllabus en los capítulos 1, 2, 3, 4, 5, 6, 8, 9 y 14

**Categoría:** syllabus  
**Dimensiones afectadas:** syllabus, pedagogía  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `cap01`, `cap02`, `cap03`, `cap04`, `cap05`, `cap06`, `cap08`, `cap09`, `cap14`

**Problema:** Sin desvirtuar el tono ágil del manual, faltan contenidos clásicos del syllabus oficial `AMC1 SFCL.130` cuya ausencia puede penalizar en el examen teórico o dejar sin andamiaje conceptos usados más adelante:
1. **`cap01` (1.1):** no presenta los **19 Anexos al Convenio de Chicago** ni los **SARPS** (normas vs. métodos recomendados) antes de citar el Anexo 7 en `cap03`, ni menciona **EUROCONTROL** ni los vuelos internacionales no regulares de planeador (art. 5 Chicago).
2. **`cap02` (1.2):** usa `CAMO` y `CAO` (`cap02:31`) y «certificado de tipo» (`cap02:23`) sin definirlos en el texto; faltan nociones jurídicas de 1 línea para **Certificado de Tipo (TC)**, **Directiva de Aeronavegabilidad (AD)**, **Certificado de Aptitud para el Servicio (CRS)**, **Anexo 8 OACI** y **aeronaves no-EASA (Anexo I del Reg. 2018/1139)**.
3. **`cap03` (1.3):** faltan **combinaciones prohibidas** (`SOS`, `XXX`, `PAN`, `TTT`, códigos Q), **orientación/proporciones** de las marcas en intradós (parte superior hacia el borde de ataque) y **prohibición de doble matrícula** (art. 18 Chicago).
4. **`cap04` (1.4):** faltan los **requisitos mínimos para obtener la SPL** (`SFCL.130`/`SFCL.145`: formación en ATO/DTO, 15 h de vuelo, 45 lanzamientos, navegación solo 50 km o doble mando 100 km, examen teórico y prueba de pericia), el **libro de vuelo (`SFCL.050`)**, el **vuelo solo del alumno (`SFCL.125`)**, mención breve a **atribuciones adicionales (`SFCL.200–215`)** y referencia al **Anexo 1 OACI**.
5. **`cap05` (1.5):** falta la **convención de vuelo en térmica en grupo** (el primer planeador marca el sentido de giro; los que entran después giran igual — escenario de mayor riesgo de colisión en vuelo a vela), la regla de `SERA.3210 c)` de **mantener rumbo y velocidad** y no cruzar por delante/encima/debajo (que sí aparece en la leyenda de `01-cap05-prioridades-paso.jpg` pero no en el texto), el **sector de < 70°** en alcance, las **luces de navegación/anticolisión (`SERA.3215`)** y reglas básicas de SERA Sección 2–3 (lanzamiento de objetos/lastre de agua `SERA.3115`, acrobacia `SERA.3130`, formación `SERA.3135`, sustancias psicoactivas `SERA.2020`).
6. **`cap06` (1.6):** faltan los **mínimos VMC para operar en un CTR** (`SERA.5005 a)`: techo ≥ 1.500 ft / 450 m y visibilidad en tierra ≥ 5 km), el **VFR especial (`SVFR`, `SERA.5010`)**, explicar **por qué `+ 500 ft`** (separación vertical con IFR), aclarar que la regla semicircular aplica a **vuelo horizontal de crucero** y avisar de que fuera de España rige el estándar OACI/SERA **Este–Oeste** (000°–179° impares / 180°–359° pares).
7. **`cap08` (1.8):** `cap08:82` cita `TSA`, `TRA` y `CDR` sin desplegar ni distinguir **TSA** (segregada: sin tránsito) de **TRA** (reservada: tránsito autorizable por ATC); omite **AUP/UUP** (`cap08:85`); no advierte de la obligatoriedad de **contacto radio al entrar en una FIZ** (`cap08:32`) ni de que ante MAYDAY o accidente confirmado se declara **DETRESFA directamente** sin recorrer INCERFA → ALERFA.
8. **`cap09` (1.9):** omite las **Enmiendas al AIP (AIP AMDT)** (cambios permanentes, recogidas en AIP España `GEN 3.1`), los campos **D, F y G** del NOTAM (horario y límites verticales, esenciales en vuelo de distancia), y confunde portales ENAIRE (el AIP, SUP, AIC y la **Guía VFR** se publican en el portal **AIS de ENAIRE**, mientras ICARO es PIB/plan de vuelo e Insignia es el visor cartográfico). *(Verificado en AIP España `GEN 3.1`, `AMDT 408/26`, que España sí mantiene la denominación «Documentación Integrada de Información Aeronáutica» y los colores amarillo/rosa para SUP regular/AIRAC.)*
9. **`cap14` (1.14):** añadir una referencia breve a **AIP España `GEN 1.7`** como lugar donde se publican las diferencias nacionales respecto a las normas OACI.

**Propuesta:** Incorporar estos puntos en píldoras concisas (1 párrafo o viñetas breves por capítulo) sin hinchar la extensión del manual.

**Derivados afectados:** capítulos citados, `glosario.qmd`, mazos Anki correspondientes y edición inglesa `en/`.

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-01.md`.

---

#### [PED-02] Figuras con defectos conceptuales, gráficos o terminológicos (`cap01`, `cap03`, `cap05`, `cap07`, `cap09`, `cap11`)

**Categoría:** pedagógica  
**Dimensiones afectadas:** pedagogía, técnica, edición  
**Severidad:** media *(media-alta en `01-cap07-clases-espacio-aereo.jpg`)*  
**Confianza:** alta  
**Verificación:** confirmado *(inspección visual directa de los 29 archivos gráficos)*  
**Ubicación:** ver relación de 7 figuras debajo

**Problema:**
1. **`01-cap07-clases-espacio-aereo.jpg` (`cap07:43`) — prioritaria para rehacer:** la metáfora de pirámide apila `BASE VERDE (Clase G)` → `MEDIO AMARILLO (Clase E)` → `ALTO NARANJA (Clase D/C)` → `CIMA ROJA (Clase A)`. Induce un modelo espacial erróneo (los CTR Clase D/C llegan a `SFC` y sobre FL195 todo es Clase C, no A), agrupa C y D borrando su diferencia fundamental de separación, no dibuja planeadores y conserva etiquetas literales artificiales (`CIMA ROJA`, `ALTO NARANJA`, `MEDIO AMARILLO`, `BASE VERDE`).
2. **`01-cap05-alturas-minimas.jpg` (`cap05:76`):** en la mitad inferior, el planeador en barlovento apunta cuesta arriba hacia la cima **con el viento por la cola**, lo contrario a la técnica de vuelo de ladera (paralelo a la cresta). Además, en el panel derecho la cota `150 m (500 ft)` mide desde el suelo y no desde la copa del árbol.
3. **`01-cap01-estructura-normativa-easa.png` (`cap01:57`):** la flecha vertical `Fuerza legal` apunta hacia abajo sin etiquetas «Mayor / Menor», lo que visualmente sugiere mayor fuerza en la parte inferior (estándares no vinculantes); el rótulo `otra cosa: certificación` es excesivamente coloquial.
4. **`01-cap01-libertades-chicago.jpg` (`cap01:24`):** en la viñeta 1 (*Sobrevolar sin aterrizar*), la flecha discontinua termina *en* el país extranjero en vez de cruzarlo hacia un tercer destino; en la viñeta 2 (*Escala técnica*) no aparecen fronteras ni país extranjero.
5. **`01-cap03-ubicacion-matricula.jpg` (`cap03:34`):** la matrícula `EC-ABC` **sí está correctamente situada en el intradós del ala izquierda** (vista desde abajo-izquierda, orientada hacia el borde de ataque), pero dos rótulos son imprecisos: `NACIONALIDAD` apunta a la bandera de España en vez de al prefijo `EC`, y `CÓDIGO DE COMPETENCIA — Letras identificativas del club u operador` usa terminología impropia en España (*indicativo de competición*), lo define mal (identifica al planeador en competición, no al club u operador) y no se explica en el texto. Detalle estético menor: sólo el ala derecha tiene *winglet*.
6. **`01-cap09-estructura-aip.jpg` (`cap09:27`):** repite `GEN - General` tres veces en el primer libro (texto y glosario usan `Generalidades`), incluye una flecha bidireccional sin sentido `FLUJO DE INFORMACIÓN` y cabecera heredada.
7. **`01-cap11-actuacion-accidente.jpg` (`cap11:35`) y `01-cap11-senales-socorro.jpg` (`cap11:58`):** la primera dibuja un avión comercial con una sirena gigante sobre el fuselaje y etiqueta una PLB portátil como «ELT»; la segunda omite la 5.ª señal oficial de la tabla (`→` Procedemos en esta dirección) y su subtítulo *«Vistas desde el planeador»* invierte la perspectiva del texto (`cap11:45`).

**Propuesta:** Sustituir prioritariamente `01-cap07-clases-espacio-aereo.jpg` (corte vertical real SFC–FL195+ con CTR, TMA, AWY y Clase G) y corregir `01-cap05-alturas-minimas.jpg` y `01-cap01-estructura-normativa-easa.png`; planificar en segunda ola la limpieza de rótulos de `01-cap03-ubicacion-matricula.jpg` y la renovación de las figuras heredadas de `cap01`, `cap09` y `cap11`.

**Derivados afectados:** las figuras listadas, sus fichas `.prompt.md` o `tools/figuras/01_derecho_aereo.py`, y su espejo en `en/01-air-law-atc/imagenes/`.

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-01.md`.

---

#### [NOR-07] Matices normativos verificados en `cap02`, `cap04`, `cap05`, `cap07`, `cap10` y `cap14`

**Categoría:** normativa  
**Dimensiones afectadas:** normativa, coherencia, técnica  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `cap02:55-57`; `cap04:18, 57, 65`; `cap05:59`; `cap07:26-33`; `cap10:33-48, 60-63`; `cap14:36`

**Problema y evidencia primaria (todos verificados el 2026-12-11):**
1. **`cap02:55-57` (`SAO.GEN.155` y `SFCL.045`):** al mencionar la dispensa de vuelos a la vista del aeródromo sólo en `SFCL.045` (L57) y no en `SAO.GEN.155 a)` (L55), induce a creer que AFM y cartas siempre deben ir a bordo en vuelos locales, cuando **`SAO.GEN.155 d)`** da la misma dispensa. Faltan el **certificado de niveles de ruido** si se expidió (`SAO.GEN.155 c) 4)`) y la **autorización de vuelo solo** para alumnos (`SFCL.045 b)`). *(Fuente: Reg. 2018/1976 consolidado `15.11.2021`, p. 13 y 20.)*
2. **`cap04:18, 57, 65` (`SFCL.150`, `SFCL.155`, `SFCL.160 e)`):** el párrafo `cap04:18` condensa demasiados requisitos y no explica que un **TMG** se distingue de un planeador motorizado por tener motor y hélice **no retráctiles**; `cap04:57` omite el **lanzamiento con vehículo/coche** (*car launch*, agrupado con torno en `SFCL.155`); `cap04:65` no acota que los 3 lanzamientos en 90 días son en planeadores (en TMG son 3 despegues y aterrizajes, con 1 nocturno para pasajeros de noche, `SFCL.160 e) 2)`). *(Verificado además que la cita `MED.A.030 c) 4)` de `cap04:28` sí es exacta en Reg. 1178/2011 consolidado `30.04.2026`.)*
3. **`cap05:59` (`SERA.3210 c) 4)`):** «los planeadores en final y aterrizaje **siempre** tienen preferencia sobre las aeronaves de motor» debe matizar la excepción de una aeronave de motor en **emergencia / obligada a aterrizar** (`SERA.3210 c) 4) iii)`).
4. **`cap07:26-33` (Tabla de clases vs. SERA Apéndice 4):** en **Clase C** figura `(y asesoramiento anticolisión si lo pides)`, pero en **Clase D** se omite, cuando **SERA Apéndice 4** (consolidado `01.05.2025`, p. 115) atribuye a los vuelos VFR en Clase D *«información de tránsito IFR/VFR y VFR/VFR (y asesoramiento anticolisión, si se solicita)»*.
5. **`cap10:33-48, 60-63` (`SERA Apéndice 1, 3.2` y `SERA.3225`):** la tabla llama «Cruz Roja con Diagonales» al **panel cuadrado rojo con diagonales amarillas** (`3.2.1`), incluye la **manga de viento** (que es Anexo 14, no SERA 3.2) y señales ubicadas fuera del área de señales (cruces sobre pista/rodaje, dos cifras en la torre y letra C en ARO) bajo «En el área de señales», y usa una flecha recta `→` en L39 en vez de describir la **flecha acodada a la derecha**. Conviene además citar **`SERA.3225`** y aclarar la diferencia operativa y legal entre una **toma fuera de campo** por necesidad y un **despegue posterior** desde ese terreno (`SAO.OP.100`).
6. **`cap14:36` (`RD 184/2008 art. 9`):** afirmar que AESA *«regula el transporte aéreo, la navegación aérea y la seguridad aeroportuaria»* contradice `cap14:28-31` (DGAC = normativa; AESA = supervisión y sanción) y el art. 9 del RD 184/2008 (AESA ordena, supervisa, inspecciona, gestiona riesgos y sanciona, sin asumir la potestad reglamentaria general).

**Propuesta:** Aplicar los seis ajustes puntuales sin ampliar más de 1–2 frases por capítulo.

**Derivados afectados:** capítulos citados, `cap10.yml` (`area-de-senales`), edición inglesa `en/`.

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-01.md`.

---

#### [ED-01] Tres figuras nuevas sin ninguna cita `@fig-` en el texto y tablas sin `{#tbl-...}`

**Categoría:** coherencia  
**Dimensiones afectadas:** edición, pedagogía, coherencia  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `cap10:31` (`#fig-01-cap10-manga-viento`), `cap13:41` (`#fig-01-cap13-flujo-notificacion`), `cap14:52` (`#fig-01-cap14-infracciones`); tablas en `cap07:26`, `cap10:48`, `cap11:54`

**Problema:**
1. Ninguna de esas tres figuras —precisamente tres de las mejores del libro— está referenciada desde la prosa mediante `@fig-...`. En `cap10:31`, la manga de viento aparece además inmediatamente bajo el subtítulo `## El área de señales`, sin párrafo introductorio y sin enlazar con la fila correspondiente de la tabla (`cap10:37`, donde conviene armonizar «de dónde viene» con «la manga apunta hacia donde va»).
2. Las tres tablas del libro carecen de `{#tbl-...}` y de referencia cruzada `@tbl-` (`cap07:20` dice «la tabla de abajo», frente a la convención de `CONTRIBUTING.md:57-59`).

**Propuesta:** Citar las tres figuras con `@fig-...` guiando su lectura (en `cap10`, reubicar la manga tras el texto que la introduce) y asignar identificadores `{#tbl-...}` con sus `@tbl-` a las tres tablas.

**Derivados afectados:** `cap07`, `cap10`, `cap11`, `cap13`, `cap14`, edición inglesa `en/`.

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-01.md`.

---

#### [COH-04] Desajustes internos en glosario, aperturas, resúmenes, Anki y remisión al Libro 07

**Categoría:** coherencia  
**Dimensiones afectadas:** coherencia, pedagogía, edición  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `glosario.qmd`; `cap05:11, 12, 90`; `cap06:9-12`; `cap07:70-79`; `cap11:11, 78`; `cap13:17, 55-56`; `cap04.yml`, `cap05.yml`, `cap06.yml`, `cap11.yml`; `07-planificacion-rendimiento/cap04-plan-de-vuelo-icao.qmd:47`

**Problema:**
1. **`glosario.qmd`:**
   - **Faltan términos usados en el libro o su Anki:** **`PLB`** (usado 4 veces en `cap11`; `seguimiento-libro-01.md:65` lo daba por añadido pero no está), **`ARCC`** (usado 4 veces en `cap11` y citado sin definir dentro de la entrada `RSC`), **`ATO`/`DTO`** (usados en `cap04.yml:34` sin aparecer en el Libro 01), **`AltMoC`** (`cap01:53`), **`Transpondedor`**, **`TA`**, **`TL`**, **`UIR`**, **`AUP`**.
   - **`LAPL`** (`glosario.qmd:197-198`) sólo define la licencia, sin mencionar el **certificado médico LAPL** válido para SPL (su único uso en el Libro 01).
   - **21 entradas no aparecen en ningún capítulo del Libro 01** (`ATZ`, `AWY`, `CAA`, `CAVOK`, `CPL`, `CTA`, `DME`, `EET`, `EOBT`, `ETA`, `ETD`, `FCL`, `HJ`, `IR`, `PPL`, `RSC`, `SPIC`, `VOR`, etc.). Al aplicar `[SYL-02]` se integrarán `ATZ`, `AWY` y `CTA`; conviene decidir si las demás se mantienen como glosario general de consulta o se depuran.
2. **Desajustes entre apertura, cuerpo, post-it y Anki:**
   - `cap05:11, 90` y `cap05.yml:26` omiten **dirigibles** en la cadena `globos > planeadores > motor` (sí presentes en `cap05:38, 79`).
   - `cap05:12` promete «tomas fuera de campo», que se explican en `cap10` y no en `cap05`.
   - `cap06:9-12` no anuncia instrumentos mínimos (`SAO.IDE.105`) ni comprobaciones prevuelo (`SAO.GEN.130`), y `cap06.yml` no tiene ninguna tarjeta sobre `SAO.IDE.105`; además `cap06.yml:47` incluye `QFE = Field Elevation` sin la advertencia clave de `cap06:60` («con QFE marca 0 en el campo; es con QNH cuando marca la elevación»).
   - `cap07:70-79` (post-it) omite completamente las **zonas P, R y D**.
   - `cap11:11, 78` y `cap11.yml:31-35` omiten la 5.ª señal tierra-aire (`→`), presente en la tabla `cap11:53`.
   - `cap13:55-56` (post-it) puede leerse ambiguamente como si los sucesos del Reg. 2015/1018 se notificaran también a la autoridad de investigación (cuando sólo se le comunican accidentes e incidentes graves, como aclara `01-cap13-flujo-notificacion.png`) y omite la **Cultura Justa** (prometida en `cap13:11`). Conviene añadir también en `cap13` el **RD 1088/2020** (citado en `cap14:21`), el canal real de notificación (SNS/ECCAIRS 2) y el criterio práctico de **lesión grave** (hospitalización > 48 h en los 7 días siguientes, Reg. 996/2010 art. 2.17).
3. **Discrepancia con Libro 07:** `07-planificacion-rendimiento/cap04-plan-de-vuelo-icao.qmd:47` llama `FIC` a «Madrid Información» y «Barcelona Información», contradiciendo la precisión verificada en `cap08:32` (en la Península el FIS en ruta lo presta el ACC; sólo Canarias tiene FIC según AIP `GEN 3.3`).

**Propuesta:** Sincronizar glosario, aperturas, post-it y mazos Anki en el mismo PR de correcciones de contenido, y anotar el ajuste derivado en `07-planificacion-rendimiento/cap04-plan-de-vuelo-icao.qmd:47`.

**Derivados afectados:** `glosario.qmd`, `cap05`–`cap13`, `cap04.yml`, `cap05.yml`, `cap06.yml`, `cap11.yml`, `07-planificacion-rendimiento/cap04-plan-de-vuelo-icao.qmd`, edición inglesa `en/`.

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-01.md` (y `CHANGELOG-07.md`).

---

#### [PED-03] Oportunidades pedagógicas específicas para pilotos de planeador (`cap06`, `cap07`, `cap11`, `cap12`)

**Categoría:** pedagógica  
**Dimensiones afectadas:** pedagogía, transferencia  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** no aplicable  
**Ubicación:** `cap06`; `cap07:64`; `cap11`; `cap12:17, 31, 38`

**Problema:**
1. **`cap12:17, 31, 38` (ejemplos heredados de aviación de motor y ausencia de mercancías peligrosas reales en planeador):** «Que no se pare el motor» (`cap12:17`) y «además de mirar si hay aceite» (`cap12:31`) desentonan en un manual de vuelo sin motor (mientras su figura `01-cap12-safety-security.jpg` ya está perfectamente adaptada al planeador). Al mismo tiempo, `cap12:38` no menciona los ejemplos cotidianos de mercancías peligrosas en cabina de planeador: **baterías de litio** (Clase 9, enlazando directamente con `01-cap12-mercancias-peligrosas.jpg`), **botellas de oxígeno**, bengalas o combustible en motoveleros.
2. **`cap11` (activación real del SAR en vuelos sin plan de vuelo):** falta explicar en 2–3 líneas que, al volar habitualmente sin plan de vuelo, el ATS no iniciará automáticamente las fases INCERFA/ALERFA/DETRESFA (el aviso recae en el club/contactos) y que, cuando sí hay plan de vuelo, olvidar cerrarlo tras una toma fuera de campo activa innecesariamente la alarma SAR; conviene también diferenciar los rastreadores comerciales (FLARM/OGN, inReach) de una baliza 406 MHz registrada (`SAO.IDE.125`).
3. **`cap07:64` (lectura de la carta VFR `01-cap07-zonas-prd.png`):** el texto no enseña a leer la fracción vertical `TECHO / SUELO` (`FL090 / SFC`, `6000 ft ALT / SFC`, `FL240 / 2000 ft AGL`), y el pie dice `LEP141 (Prohibida, rojo, ...)` cuando las cuatro anotaciones llevan círculo rojo y en la carta ENAIRE todas las P/R/D son magenta.
4. **`cap06` y `cap07` (micro-casos prácticos resueltos):** añadir 2–3 casos breves de decisión (VMC + semicircular + QNH/QNE + entrada a espacio aéreo) multiplicaría la transferencia práctica en los dos capítulos con mayor densidad operativa del libro.

**Propuesta:** Incorporar estos cuatro refuerzos didácticos de manera sobria y directa.

**Derivados afectados:** `cap06`, `cap07`, `cap11`, `cap12`, edición inglesa `en/`.

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-01.md`.

---

### Baja

| ID | Ubicación | Problema | Propuesta breve |
| --- | --- | --- | --- |
| ED-02a | `cap02:75`, `cap09:39` | Carácter invisible `U+200B` tras puntos suspensivos (`seguro…​)`, `sábado…​ Para`) | Eliminar ambos `U+200B` (evita ruido en RAG/EPUB/audiolibro). |
| ED-02b | `cap07:10, 11, 50, 78` vs. `:37` | Alternancia `transponder` (sin cursiva) / `transpondedor` | Unificar en `transpondedor`. |
| ED-02c | `cap10:19, 24`; `cap06.yml:36-37` | Símbolo ordinal `º` (`45º`, `90º`, `270º-089º`) en vez de grado `°` (U+00B0) | Sustituir por `°`. |
| ED-02d | `cap11:61` vs. `:39, 77` | Punto decimal anglosajón `121.5 MHz` frente a `121,5 MHz` | Unificar a `121,5 MHz`. |
| ED-02e | `cap02:11, 47, 61, 75`; `cap10:23`; `cap12:31` | Prefijos con guion (`pre-vuelo`, `pre-aterrizaje`) frente a `prevuelo` en `cap02.yml` y figura `cap12` | Soldar según Ortografía RAE (`prevuelo`, `preaterrizaje`). |
| ED-02f | `cap01:43, 55, 82, 85`; `cap03:56`; `cap14:59` | Plural `IRs` (usar `IR`); `CS-22` de «planeadores y planeadores propulsados»; citar número `923/2012` al presentar SERA (`cap01:82`); `Nemotecnia` → `Mnemotécnico`; `(ej: ...)` → `(p. ej., ...)`; alternancia `solo`/`sólo` dentro de `cap13` | Unificar estilo y citas menores. |
| ED-02g | `cap03:49`, `cap05:57`, `cap07:43`, `cap09:27`, `cap11:35, 58`; `cap07:43` | Pies de figura sin punto final; falta de espacio en `(A,C,D,E,G)`; `cap05:66-67` omite `(1.000 ft)` y `(500 ft)` que sí lleva su figura | Homogeneizar pies de figura y añadir equivalencia en pies en `cap05`. |
| ED-02h | `01-cap08-dependencias-atc.jpg`; `01-cap14-escala-infracciones.png`; `cap14:30` | Doble dos puntos en panel inferior de `cap08`; cabecera algo ambigua en `cap14` («Incumples una obligación de seguridad: volar con un título válido…»); recuadro `Airmanship` en `cap14:30` usado para una metáfora institucional DGAC/AESA | Pulir ambos textos gráficos cuando se regeneren y cambiar el recuadro de `cap14:30` a nota aclaratoria o prosa. |
| ED-02i | `apendice-syllabus-oficial-easa---derecho-aereo.qmd:1`; `bibliografia.qmd`; `reconocimientos.qmd:22` | Título con guion corto y minúscula (`# Syllabus oficial EASA - derecho aéreo`); faltan en `bibliografia.qmd` el **Reglamento (UE) n.º 748/2012 (Parte 21)** (citado en `cap02` y `cap03`) y el **RD 141/2026**; verificar si `FES(A)` en `reconocimientos.qmd:22` es intencionado o errata de `FE(S)`/`FE(A)` | Añadir Parte 21 y RD 141/2026 a la bibliografía común; comprobar título de apéndice y sigla de `reconocimientos.qmd:22`. |
| ED-02j | `cap01.yml`, `cap02.yml`, `cap03.yml`, `cap04.yml`, `cap08.yml`, `cap09.yml`, `cap13.yml` | Afinaciones menores en Anki: `cap01.yml` («mayor rango del sistema europeo» → sistema EASA); `cap02.yml` frase antigua de gelcoat; `cap03.yml` sin tarjeta de 50/30 cm; `cap04.yml` sin tarjeta de plazos 60/24/12 meses y cortes 42/51; `cap08.yml` sin tarjeta de AFIS/FIZ ni plazos 30/5 min; `cap09.yml` sin tarjeta de PIB/NOTAM; `cap13.yml` («avión» → «aeronave» y añadir «o incidente grave» en plazos) | Refinar en la próxima actualización de mazos, conservando todos los `id`. |

---

## Revisión visual de figuras (29 figuras)

| Cap. | Figura | Estado | Evaluación sintética |
| --- | --- | --- | --- |
| 01 | `01-cap01-libertades-chicago.jpg` | Rehacer (secundaria) | Viñeta 1 termina en el país extranjero en vez de sobrevolarlo; viñeta 2 sin frontera ni país extranjero (`PED-02`). |
| 01 | `01-cap01-estructura-normativa-easa.png` | Ajuste puntual | Muy limpia, pero la flecha `Fuerza legal` apunta hacia abajo sin «Mayor/Menor» y el rótulo `otra cosa: certificación` es coloquial (`PED-02`). |
| 02 | `01-cap02-certificado-aeronavegabilidad.png` | **Correcta** | Recreación ejemplar del Formulario EASA 25 ed. 3; pie resuelve bien la excepción `SAO.GEN.155 c)`. |
| 02 | `01-cap02-ciclo-arc.png` | Ajuste puntual | Gráficamente impecable; añadir la 2.ª condición de `ML.A.902 b) 2)` (mantenimiento en organización aprobada) (`NOR-01`). |
| 03 | `01-cap03-ubicacion-matricula.jpg` | Ajuste secundario | Matrícula **correcta en el intradós del ala izquierda**; revisar rótulos `NACIONALIDAD` (apunta a bandera en vez de `EC`) y `CÓDIGO DE COMPETENCIA` (`PED-02`). |
| 03 | `01-cap03-placa-ignifuga.jpg` | **Correcta** | Foto real nítida de ASK 21; enriquecer mínimamente el pie y añadir punto final (`ED-02g`). |
| 04 | `01-cap04-validez-medical.png` | **Correcta** | Sobresaliente: eje proporcional y cortes 42/51 años con ejemplo exacto. |
| 04 | `01-cap04-recencia-requisitos.png` | **Correcta** | Excelente (incluso más precisa que `cap04:46` en vuelo solo supervisado). Opcional: recordar en nota al pie el requisito de pasajeros (90 días). |
| 05 | `01-cap05-prioridades-paso.jpg` | **Correcta** | Geometría, colores y leyenda impecables (añadir «mantener rumbo y velocidad» al texto). |
| 05 | `01-cap05-preferencias-paso-ladera.jpeg` | **Correcta** | Maniobra y geometría correctas; estética heredada aceptable; añadir punto final al pie. |
| 05 | `01-cap05-alturas-minimas.jpg` | Rehacer (prioritaria) | Planeador en barlovento vuela cuesta arriba hacia la cima con el viento por la cola; cota de 150 m desde el suelo y no desde el árbol (`PED-02`). |
| 06 | `01-cap06-minimos-vmc.png` | Ajuste puntual | Diseño excelente; corregir frontera `Hasta FL 100 / Por encima de FL 100` a `Por debajo de / A y por encima de 10.000 ft AMSL (FL 100)` (`NOR-03`). |
| 06 | `01-cap06-regla-semicircular.png` | **Correcta** | Orientación Norte–Sur española, ángulos y ejemplos impecables. |
| 07 | `01-cap07-clases-espacio-aereo.jpg` | Rehacer (prioritaria) | Pirámide espacialmente engañosa, agrupa C y D, sin planeadores y con etiquetas artificiales que repiten el color (`CIMA ROJA`, etc.) (`PED-02`). |
| 07 | `01-cap07-zonas-prd.png` | **Correcta** | Excelente recorte de carta real ENAIRE (fechada `1 oct 2026`); afinar pie sobre colores rojo/magenta y enseñar a leer `techo / suelo` (`PED-03`). |
| 08 | `01-cap08-dependencias-atc.jpg` | **Correcta** | Muy clara; errata mínima de doble dos puntos en panel TWR (`ED-02h`). |
| 08 | `01-cap08-fases-emergencia.png` | **Correcta** | Impecable en contenido (`ATS.TR.405`), legibilidad y tipografía. |
| 09 | `01-cap09-estructura-aip.jpg` | Rehacer (secundaria) | Repite `GEN - General` 3 veces y añade flecha bidireccional sin sentido `FLUJO DE INFORMACIÓN` (`PED-02`). |
| 09 | `01-cap09-ejemplo-notam.png` | **Correcta** | Muy limpia y coherente con `LEZG` (`12R/30L`). |
| 10 | `01-cap10-circuito-transito.jpg` | Rehacer / editar (prioritaria) | Geometría correcta, pero etiqueta `Final: frenos fuera` (`PED-01`), `pre-aterrizaje` con guion y flecha `N` innecesaria. |
| 10 | `01-cap10-manga-viento.png` | **Correcta** | Nueva en `[En curso]`: conversiones exactas y aviso expreso de valor orientativo. Falta citarla con `@fig-` y reubicarla bajo el texto (`ED-01`). |
| 10 | `01-cap10-senales-aerodromo.png` | **Correcta** | Fiel a SERA Apéndice 1, 3.2; afinar pie (incluye señales que van en pista/ARO, no en el área de señales). |
| 11 | `01-cap11-actuacion-accidente.jpg` | Rehacer (secundaria) | Muestra un avión comercial con sirena gigante y rotula una PLB portátil como «ELT» (`PED-02`). |
| 11 | `01-cap11-senales-socorro.jpg` | Rehacer (secundaria) | Falta la 5.ª señal (`→`) y el subtítulo «Vistas desde el planeador» invierte la perspectiva (`PED-02`). |
| 12 | `01-cap12-safety-security.jpg` | **Correcta** | Muy clara y 100 % adaptada a planeadores. |
| 12 | `01-cap12-mercancias-peligrosas.jpg` | **Correcta** | Legible; pequeños ajustes estéticos opcionales (subrayado de 6/9 y texto próximo al borde en Clase 3 y 9). |
| 13 | `01-cap13-piramide-sucesos.png` | **Correcta** | Sobresaliente al separar categorías del Reg. 996/2010 y contextualizar a Heinrich en nota. |
| 13 | `01-cap13-flujo-notificacion.png` | **Correcta** | Árbol de decisión sobresaliente. Falta citarla con `@fig-` en `cap13` (`ED-01`). |
| 14 | `01-cap14-escala-infracciones.png` | **Correcta** | Muy bien alineada con la LSA. Falta citarla con `@fig-` (`ED-01`); redacción de cabecera ligeramente ambigua (`ED-02h`). |

---

## Comprobaciones cuantitativas

| Ubicación | Datos y fórmula | Resultado recalculado | Valor publicado | Estado |
| --- | --- | --- | --- | --- |
| `cap02:31` y `01-cap02-ciclo-arc.png` | Validez ARC: 1 año + 2 prórrogas consecutivas de 1 año (`ML.A.902 a)`) | 3 años máximos (1 + 1 + 1) | 3 años (1 + 1 + 1) | correcto *(falta 2.ª condición `b) 2)`)* |
| `cap04:26-28` y `01-cap04-validez-medical.png` | Médico LAPL/Clase 2 expedido a los 39 años (`MED.A.045`): 60 meses → 44, tope legal 42 | Caduca a los 42 años (no a los 44) | Caduca a los 42, no a los 44 | correcto |
| `cap05:66-67` y `01-cap05-alturas-minimas.jpg` | `300 m × 3,28084`; `150 m × 3,28084` (`SERA.5005 f)`) | `984,3 ft` (conv. SERA: `1.000 ft`); `492,1 ft` (conv. SERA: `500 ft`) | `300 m (1.000 ft)`, `150 m (500 ft)` | correcto (equivalencia oficial SERA) |
| `cap05:73` | Aterrizaje forzoso (`RD 1180/2018 art. 33.1 b)`): `50 m` | `164,04 ft` (texto BOE literal: `50 m (150 ft)`) | `50 m (150 ft)` | correcto (literal BOE) |
| `cap06:29` y `01-cap06-minimos-vmc.png` | Frontera VMC 8 km (`SERA.5001 Tabla S5-1`) | `≥ 3.050 m (10.000 ft) AMSL` (o `≥ FL 100` si TA < 10.000 ft) | `> FL 100` (5 km hasta FL 100) | **incorrecto** (`NOR-03`) |
| `cap10:37` y `01-cap10-manga-viento.png` | `3 / 6 / 9 / 12 / 15 kt` × `1,852 km/h` y × `0,514444 m/s` | `5,56 / 11,11 / 16,67 / 22,22 / 27,78 km/h`; `1,54 / 3,09 / 4,63 / 6,17 / 7,72 m/s` | `5,6 / 11 / 17 / 22 / 28 km/h`; `1,5 / 3,1 / 4,6 / 6,2 / 7,7 m/s` | correcto |
| `cap10:24` | Altura orientativa de base `150 m` | `492,1 ft` (aprox. `500 ft`) | `150 m (500 ft)` | correcto *(criterio de instrucción; pendiente FI(S))* |
| `cap14:44-48` y `01-cap14-escala-infracciones.png` | Multas art. 55.1 LSA y sanciones art. 56 LSA | Leve 60–45.000 €; Grave 45.001–90.000 € (susp. ≤ 5 a); Muy grave 90.001–225.000 € (revocación; 2 en 1 año = 3 a inhabilitación) | Idénticos en texto y figura | correcto |

---

## Rastreo de derivados

| Ruta | Proposición y ámbito | Origen canónico | Estado | Motivo |
| --- | --- | --- | --- | --- |
| `en/01-air-law-atc/cap02-airworthiness-of-aircraft.qmd:36` | Prórroga ARC (`ML.A.902`) sin 2.ª condición | `cap02:31` (`NOR-01`) | **afectado** | Traduce la redacción incompleta. |
| `08-aeronave-sistemas/cap09-aeronavegabilidad-y-mantenimiento.qmd:24, 59` | Prórroga ARC (`ML.A.902`) | `cap02:31` (`NOR-01`) | comprobado sin cambio | `cap09:24` ya incluye el requisito de mantenimiento aprobado. |
| `tools/anki/mazos/01-derecho-aereo-atc/cap04.yml:34, 57` | `ATO/DTO` ausentes del libro; `SFCL.155` sin vuelo solo supervisado | `cap04` (`NOR-02`, `COH-04`) | **afectado** | Desfase con el texto del capítulo y del glosario. |
| `tools/anki/mazos/01-derecho-aereo-atc/cap05.yml:26` | `globos > planeadores > motor` sin dirigibles | `cap05:90` (`COH-04`) | **afectado** | Hereda la omisión del post-it. |
| `tools/anki/mazos/01-derecho-aereo-atc/cap06.yml:19, 36-37, 47` | Frontera `FL 100`, ordinal `º`, `QFE` sin aviso, sin tarjeta `SAO.IDE.105` | `cap06` (`NOR-03`, `COH-04`) | **afectado** | Hereda `NOR-03` y desajustes pedagógicos. |
| `en/01-air-law-atc/cap06-procedures-for-air-navigation-aircraft-operations.qmd:32, 34, 102` | `up to FL 100` / `above FL 100` | `cap06:27, 29, 97` (`NOR-03`) | **afectado** | Hereda el error de frontera VMC. |
| `03-meteorologia/cap10-informacion-meteorologica.qmd:97` | Uso de `FL 100` para AIRMET | Libro 03 | comprobado sin cambio | Ámbito distinto (AIRMET, no VMC). |
| `09-navegacion/cap07-uso-de-ats.qmd:44, 95` | Transpondedor por clase de espacio (A, C y D) y remisión a tabla del Libro 01 | `cap07:37` (`COH-01`) | **afectado** | Contradice frontalmente al Libro 01 y al AIP `ENR 1.6`. |
| `tools/anki/mazos/01-derecho-aereo-atc/cap07.yml:35-36` | `FL195` Clase C sin prohibición general VFR | `cap07:40` (`NOR-04`) | **afectado** | Hereda `NOR-04`. |
| `en/01-air-law-atc/cap07-air-traffic-regulations-airspace-structure.qmd:45` | `FL195` Clase C sin prohibición general VFR | `cap07:40` (`NOR-04`) | **afectado** | Hereda `NOR-04`. |
| `07-planificacion-rendimiento/cap04-plan-de-vuelo-icao.qmd:47` | Llama FIC a Madrid y Barcelona Información | `cap08:32` (`COH-04`) | **afectado** | Contradice la precisión del AIP `GEN 3.3` recogida en `cap08`. |
| `tools/anki/mazos/01-derecho-aereo-atc/cap10.yml:11-38` | Falta bloque completo de campos externos y tomas fuera de campo | `cap10:56-72` (`COH-02`) | **afectado** | Mazo desactualizado respecto al capítulo. |
| `tools/anki/mazos/01-derecho-aereo-atc/cap11.yml:31-35` | Señales tierra-aire sin `→` | `cap11:53` (`COH-04`) | **afectado** | Omite la 5.ª señal oficial. |
| `tools/anki/mazos/01-derecho-aereo-atc/cap12.yml:20-28` | Mercancías peligrosas dentro de *security* | `cap12:53` (`COH-03`) | **afectado** | Contradice `cap12:36`. |
| `en/01-air-law-atc/cap12-security.qmd:37` | `SFCL.045` bajo buenas prácticas y sin libro de vuelo | `cap12:28, 32` (`NOR-05`) | **afectado** | Hereda `NOR-05`. |
| `06-procedimientos-operativos/cap01-requisitos-generales.qmd:170` y `08-aeronave-sistemas/cap08-manuales-y-documentos.qmd:35` | Lista de los 4 documentos de `SFCL.045` | `cap02:57` | comprobado sin cambio | Ambos incluyen correctamente el libro de vuelo. |
| `08-aeronave-sistemas/cap01-estructura.qmd:54, 60, 101` | Revestimiento portante en composite | `cap13:17` (`NOR-06`) | comprobado sin cambio | Refuerza la necesidad de matizar `cap13:17`. |

---

## Cobertura del syllabus

Contrastado directamente contra `AMC1 SFCL.130` en *Easy Access Rules for Sailplanes* (`recursos/fuentes/easa/easa-easy-access-rules-sailplanes-2022-11.pdf`, p. 65).

| Epígrafe oficial (AMC1 SFCL.130) | Estado | Evidencia en el libro | Observación |
| --- | --- | --- | --- |
| 1.1 Derecho internacional: convenios, acuerdos y organizaciones | `parcial` | `cap01:1-98` | Bien Chicago/OACI/EASA/AESA/IR-AMC-GM-CS. Faltan Anexos/SARPS, EUROCONTROL y vínculo con vuelos internacionales de planeador (`SYL-03`). |
| 1.2 Aeronavegabilidad (*Airworthiness*) de aeronaves | `parcial` | `cap02:1-76` (y Libro 08 `cap09`) | Detalle de mantenimiento bien delegado a Libro 08. Faltan 2.ª condición `ML.A.902 b) 2)` (`NOR-01`), `SAO.GEN.155 d)` (`NOR-07`) y nociones mínimas de TC/AD/CRS/Anexo 8/Anexo I (`SYL-03`). |
| 1.3 Marcas de nacionalidad y matrícula de aeronaves | `parcial` | `cap03:1-67` | Bien `EC-` (RD 1029/2025), 50/30 cm, placa ignífuga y bandera. Faltan combinaciones prohibidas, orientación/tipografía y art. 18 Chicago (`SYL-03`). |
| 1.4 Licencias de personal | `parcial` | `cap04:1-83` | Muy bien privilegios, médico y recencias. Corregir `SFCL.160 a)` (`NOR-02`) y añadir requisitos de obtención SPL (`SFCL.130/145`), `SFCL.050` y atribuciones adicionales (`SYL-03`). |
| 1.5 Reglas del aire | `parcial` | `cap05:1-92` (señales luminosas e interceptación en Libro 04 `cap05`–`06`) | Bien SERA/RD 1180/2018, convergencia, ladera y alturas mínimas. Faltan térmica en grupo, `SERA.3210 c)` completo, sector 70°, luces `SERA.3215` y SERA Sec. 2–3 (`SYL-03`). |
| 1.6 Procedimientos para navegación aérea: operaciones de aeronaves | `parcial` | `cap06:1-103` (plan de vuelo en Libros 04/07/09) | Corregir frontera VMC 10.000 ft/FL 100 (`NOR-03`) y añadir TL/Capa de Transición (`SYL-01`), VMC CTR y SVFR (`SYL-03`). |
| 1.7 Reglamentación de tránsito aéreo: estructura del espacio aéreo | `parcial` | `cap07:1-79` | Bien clases A/C/D/E/G, separación real, RMZ/TMZ, transpondedor y P/R/D. Faltan volúmenes FIR/UIR/CTR/TMA/CTA/AWY/ATZ (`SYL-02`), prohibición VFR > FL195 (`NOR-04`) y asesoramiento anticolisión en Clase D (`NOR-07`). |
| 1.8 Servicio de Tránsito Aéreo (ATS) y ATM | `cubierto` *(con matices)* | `cap08:1-112` | Muy sólido (`SERA.7001`, ATC/FIS/AFIS-FIZ/ALRS, `ATS.TR.405`, ATM/FUA). Desplegar/distinguir TSA vs. TRA, citar AUP/UUP, radio en FIZ y DETRESFA directa (`SYL-03`). |
| 1.9 Servicios de Información Aeronáutica (AIS) | `parcial` | `cap09:1-64` | Bien SERA.2010, AIP, AIRAC, SUP, NOTAM, PIB, AIC. Añadir Enmiendas AIP (AMDT), campos D/F/G de NOTAM y portal AIS/Guía VFR (`SYL-03`). |
| 1.10 Aeródromos y campos de despegue externos | `cubierto` *(con matices)* | `cap10:1-73` (técnica en Libro 06 `cap04`–`05`) | Corregir «frenos fuera» (`PED-01`), panel rojo/SERA 3.2 y `SERA.3225` (`NOR-07`), y completar `cap10.yml` (`COH-02`). |
| 1.11 Búsqueda y salvamento (*Search and Rescue*) | `cubierto` *(con matices)* | `cap11:1-79` | Bien ARCC Madrid/Palma/Canarias, ELT/PLB y señales. Alinear 5.ª señal `→`, añadir `ARCC`/`PLB` al glosario (`COH-04`) y conectar SAR con plan de vuelo (`PED-03`). |
| 1.12 Seguridad (*Security*) | `cubierto` *(con matices)* | `cap12:1-54` | Sacar `SFCL.045` de «buenas prácticas» (`NOR-05`), separar mercancías peligrosas en post-it/Anki (`COH-03`) y añadir ejemplos de litio/oxígeno (`PED-03`). |
| 1.13 Notificación de accidentes | `cubierto` *(con matices)* | `cap13:1-58` | Muy bien Reg. 996/2010, 376/2014, 2015/1018 y Ley 2/2024. Precisar revestimiento en composite (`NOR-06`), definir lesión grave, citar RD 1088/2020 y desambiguar post-it (`COH-04`). |
| 1.14 Derecho nacional | `cubierto` *(con matices)* | `cap14:1-71` | Muy riguroso en LSA y Ley 209/1964. Corregir «AESA regula...» (`NOR-07`) y citar AIP `GEN 1.7` (`SYL-03`). |

---

## Conciliación con la auditoría de octubre de 2026 y su seguimiento

Contrastado contra `recursos/auditorias/informe-auditoria-libro-01-derecho-aereo-2026-10-01.md` y `recursos/auditorias/seguimiento-libro-01.md`:

| Hallazgo histórico (oct. 2026) | Estado conciliado hoy (dic. 2026) | Observación |
| --- | --- | --- |
| `NOR-01` (1.500 m no valen para planeadores) | **corregido y verificado** | Confirmado en RD 1180/2018 art. 30 y en `cap06`, figura y Anki. |
| `NOR-02` (RD 552/2014 → RD 1180/2018) | **corregido y verificado** | Aplicado en texto, bibliografía y mazos. |
| `NOR-03` (Documentación a bordo) | **parcial / regresión parcial** | Bien en `cap02` (falta `SAO.GEN.155 d)`), pero en `cap12` `SFCL.045` quedó bajo «buenas prácticas» y sin libro de vuelo (`NOR-05`). |
| `NOR-04` y `TEC-12` (Supresión CIAIAC) | **corregido y verificado** | Confirmado: constitución del Consejo de la Autoridad el 15-07-2026 (Ley 2/2024 y RD 141/2026, sin sigla oficial en el art. 1). |
| `NOR-05` (Reg. 2015/1018 y flujo) | **corregido y verificado** | Texto y nueva figura `01-cap13-flujo-notificacion.png` impecables; sólo falta citar `@fig-` y desambiguar el post-it. |
| `NOR-06` y `NOR-17` (Infracciones LSA e inhabilitación) | **corregido y verificado** | Verificado literalmente frente a arts. 44, 48.3, 50, 55.1 y 56 LSA. |
| `NOR-07` (Transpondedor ENR 1.6) | **parcial** | Libro 01 exacto frente a AIP `ENR 1.6` (`AMDT 02/26`); quedó sin propagar al Libro 09 (`COH-01`), y siguen pendientes las exenciones DGAC para planeadores. |
| `TEC-01` y `TEC-02` (Prioridad y separación ATC) | **corregido y verificado** | Resueltos con gran claridad pedagógica. |
| `TEC-03` (Figura alturas mínimas) | **parcial** | Se pasó el planeador a barlovento, pero quedó dibujado cuesta arriba con viento en cola (`PED-02`). |
| `TEC-04` (Franja VMC inferior) | **parcial** | Franja inferior bien corregida, pero la frontera superior mantiene `Hasta FL 100 / Por encima de FL 100` (`NOR-03`). |
| `COH-01` (Regla semicircular N–S) | **corregido y verificado** | Nueva figura `01-cap06-regla-semicircular.png` impecable. |
| `COH-04` (Figura del ARC) | **parcial** | Ciclo 1+1+1 bien corregido, pero falta la 2.ª condición de `ML.A.902 b) 2)` (`NOR-01`). |
| `COH-06` (Ubicación matrícula) | **corregido y verificado** *(en ubicación)* | La matrícula está correctamente en el intradós del ala izquierda; sólo persisten dos rótulos terminológicos imprecisos (`PED-02`). |
| `SYL-01`, `NOR-13`, `COH-03`, `NOR-14`, `NOR-16`, `NOR-19`, `COH-09`, `PED-13` | **requiere experto / aplazado** | Siguen correctamente abiertos en las «Preguntas abiertas» de `seguimiento-libro-01.md`. |
| `SYL-05` (`PLB` en glosario) | **persistente** | Añadido a `cap11`, pero `PLB` sigue ausente de `glosario.qmd` (`COH-04`). |
| `PED-03` (Artículos prohibidos vs. mercancías peligrosas) | **parcial** | Bien en el cuerpo de `cap12:36`, pero sigue mezclado en post-it y `cap12.yml` (`COH-03`). |
| `TEC-14` (Manga de viento) | **corregido y verificado** | Nueva imagen en `[En curso]` con conversiones exactas; falta citarla con `@fig-` (`ED-01`). |

---

## Lo que funciona

- **Voz y claridad excepcionales para un público no jurista:** español de España natural, frases breves y explicaciones que fijan modelos mentales útiles («QUÉ vs. CÓMO» en `cap01`, «QNE no es una presión que te dictan» en `cap06`, contraste real de separación en Clase C vs. D en `cap07`–`cap08`).
- **Rigor en los matices específicos del planeador en España:** distinción clara entre convención de ladera y SERA (`cap05:55`), precisión española sobre visibilidad mínima de 5 km para planeadores (`cap06:25`), diferenciación entre norma vinculante (`SAO.OP.150`) y AMC (`cap06:74-80`), actualización a RD 1029/2025, Ley 2/2024 y LSA vigente, y nota honesta sobre el alcance de la revisión ✓ de instructores en `reconocimientos.qmd`.
- **Calidad gráfica de la nueva generación de diagramas:** 18 de las 29 figuras están listas para la versión definitiva (destacan especialmente `01-cap02-certificado-aeronavegabilidad.png`, `01-cap04-validez-medical.png`, `01-cap04-recencia-requisitos.png`, `01-cap06-regla-semicircular.png`, `01-cap08-fases-emergencia.png`, `01-cap09-ejemplo-notam.png`, `01-cap10-manga-viento.png`, `01-cap12-safety-security.jpg`, `01-cap13-piramide-sucesos.png`, `01-cap13-flujo-notificacion.png` y `01-cap14-escala-infracciones.png`).
- **Arquitectura de colección bien cohesionada:** remisiones verificadas a los libros 04, 06, 07, 08 y 09 que evitan duplicaciones innecesarias.

---

## Prioridades

1. **Prioridad 1 (Altas normativas, técnicas, pedagógicas y de coherencia):**
   - Corregir `NOR-03` (frontera 10.000 ft AMSL / FL 100 en `cap06`, `01-cap06-minimos-vmc.png` y `cap06.yml`), `NOR-04` (prohibición VFR > FL195 en `cap07` y `cap07.yml`), `NOR-01` (`ML.A.902 b) 2)` en `cap02` y `01-cap02-ciclo-arc.png`), `NOR-02` (`SFCL.160 a)` y `FE(S)` en `cap04` y `cap04.yml`), `NOR-05` y `COH-03` (`SFCL.045` y mercancías peligrosas en `cap12` y `cap12.yml`), `NOR-06` (revestimiento en composite en `cap13`), `PED-01` («frenos fuera» en `cap10` y `01-cap10-circuito-transito.jpg`), `COH-01` (alinear `09-navegacion/cap07-uso-de-ats.qmd` con el Libro 01) y `COH-02` (añadir tarjetas de campos externos en `cap10.yml`).
2. **Prioridad 2 (Cobertura troncal del syllabus, figuras prioritarias y referencias cruzadas):**
   - Incorporar `SYL-01` (TL y Capa de Transición en `cap06`), `SYL-02` (volúmenes FIR/UIR/CTR/TMA/CTA/AWY/ATZ en `cap07` + sustituir `01-cap07-clases-espacio-aereo.jpg` por un corte vertical real), `SYL-03` (térmica en grupo y `SERA.3210 c)`/`SERA.3215` en `cap05`; obtención SPL en `cap04`; Anexos/SARPS en `cap01`; AMDT y campos D/F/G en `cap09`; TSA/TRA/AUP/FIZ en `cap08`), `NOR-07` (`SAO.GEN.155 d)`, Clase D anticolisión, SERA 3.2, `cap14:36` AESA), `ED-01` (citar con `@fig-` las tres figuras huérfanas y numerar tablas `{#tbl-...}`), y rehacer `01-cap05-alturas-minimas.jpg` y ajustar `01-cap01-estructura-normativa-easa.png`.
3. **Prioridad 3 (Pulido editorial, glosario y figuras secundarias):**
   - Aplicar `COH-04` (`PLB`, `ARCC`, `ATO`/`DTO`, `TA`/`TL`, `UIR`, `AUP` en `glosario.qmd`; limpieza de post-it/Anki y `07-planificacion-rendimiento/cap04`), `PED-03` (ejemplos de planeador en `cap12`, SAR sin plan de vuelo en `cap11`, lectura de carta en `cap07`, micro-casos en `cap06`–`cap07`), `ED-02` (erratas tipográficas, bibliografía Parte 21 y RD 141/2026) y renovación opcional de rótulos/figuras secundarias (`cap01` libertades, `cap03` rótulos, `cap09` estructura AIP, `cap11` accidente y señales).

---

## Pendiente de verificar

Se mantienen las cuestiones abiertas dependientes de criterio de especialista registradas en `recursos/auditorias/seguimiento-libro-01.md:165-184`, más dos puntos nuevos detectados en esta revisión:

- **AESA / DGAC:** posibles exenciones de la DGAC al uso de transpondedor a FL145 para planeadores (`NOR-07` histórico); listado concreto de artículos incluidos en la excepción `SAO.GEN.150 b)`.
- **Jurista aeronáutico / RFAE:** régimen del despegue ocasional tras una toma fuera de campo y base legal exacta del consentimiento del propietario; alcance de la Ley 2/2024 art. 9.1 c) sobre incidentes no graves; encaje del titular SPL con remuneración en art. 55.2 LSA; potestad de la Guardia Civil para exigir la licencia aeronáutica; precepto penal sobre falsificación de licencias; redacción exacta sobre cobertura de seguro y ARC caducado.
- **Instructor FI(S):** validación de la redacción de `SFCL.155`, de la referencia orientativa de 150 m en tramo base, y de las fuentes secundarias para la convención de ladera y la frase sobre colisiones en días claros.
- **Médico aeronáutico:** armonización de los umbrales fisiológicos de hipoxia/oxígeno entre los libros 01 y 02 (`COH-09` histórico).
- **Editor / consulta normativa:** respaldo documental del rótulo «Validación por AESA» (`licencia.qmd`); confirmación en texto original del Anexo 12 OACI de la dimensión mínima de `2,5 m` para señales tierra-aire; comprobación de la sigla `FES(A)` en `reconocimientos.qmd:22`; y seguimiento de la sustitución reglamentaria del Reglamento (CE) n.º 2150/2005 (FUA) tras el despliegue del Reglamento (UE) 2024/2803 (SES2+).

---

## Fuentes consultadas

| Fuente | Edición o vigencia | Apartados usados | Naturaleza | Fuerza | Consulta |
| --- | --- | --- | --- | --- | --- |
| EASA — *Easy Access Rules for Sailplanes* | Rev. sept. 2020 (PDF nov. 2022) | `AMC1 SFCL.130` (Syllabus 1.1–1.14) | primaria | no vinculante (AMC) | 2026-12-11 |
| Reglamento de Ejecución (UE) 2018/1976 | Consolidado `15.11.2021` (`02018R1976`) | `SAO.GEN.150`, `SAO.GEN.155`, `SAO.IDE.125`, `SFCL.045`, `SFCL.160` | primaria | vinculante | 2026-12-11 |
| Reglamento (UE) n.º 1321/2014 (Parte ML) | Consolidado `07.08.2026` (`02014R1321`) | `ML.A.901`, `ML.A.902 a)–d)` | primaria | vinculante | 2026-12-11 |
| Reglamento (UE) n.º 1178/2011 (Parte MED) | Consolidado `30.04.2026` (`02011R1178`) | `MED.A.030 c) 4)` | primaria | vinculante | 2026-12-11 |
| Reglamento de Ejecución (UE) n.º 923/2012 (SERA) | Consolidado `01.05.2025` (`02012R0923`) | `SERA.5001` Tabla S5-1, `SERA.5005 d) 2)`, `SERA.6001 b)`, Apéndice 4 | primaria | vinculante | 2026-12-11 |
| Reglamento (UE) n.º 996/2010 | Consolidado `19.05.2024` (`02010R0996`) | Art. 2.1 b) | primaria | vinculante | 2026-12-11 |
| Ley 21/2003, de 7 de julio, de Seguridad Aérea | BOE consolidado (`BOE-A-2003-13616`) | Arts. 33, 44, 48.3, 50, 55.1, 56 | primaria | vinculante | 2026-12-11 |
| Ley 2/2024, de 1 de agosto, y Real Decreto 141/2026, de 25 de febrero | `BOE-A-2024-15937` / `BOE-A-2026-4518` (constitución efectiva `15.07.2026`) | Art. 1 Estatuto y supresión CIAIAC | primaria | vinculante | 2026-12-11 |
| Real Decreto 1180/2018, de 21 de septiembre | BOE consolidado (`BOE-A-2018-15406`) | Arts. 30 y 33 | primaria | vinculante | 2026-12-11 |
| Real Decreto 1189/2011, de 19 de agosto | BOE consolidado (`BOE-A-2011-14118`) | Art. 2 b) y art. 3 | primaria | vinculante | 2026-12-11 |
| Real Decreto 184/2008, de 8 de febrero (Estatuto AESA) | BOE consolidado (`BOE-A-2008-2595`) | Art. 9 | primaria | vinculante | 2026-12-11 |
| Real Decreto 1029/2025, de 12 de noviembre | `BOE-A-2025-22950` (`13.11.2025`) | Matriculación de aeronaves civiles | primaria | vinculante | 2026-12-11 |
| Orden FOM/1687/2015, de 30 de julio | BOE consolidado (`BOE-A-2015-8940`) | Anexo II (marcas y distintivo nacional) | primaria | vinculante | 2026-12-11 |
| AIP España (ENAIRE) | `AIRAC AMDT 02/26` (`19-MAR-26`) y `AMDT 408/26` (`09-JUL-26`) | `ENR 1.6`, `ENR 1.7`, `GEN 3.1` | primaria | operacional oficial | 2026-12-11 |
| FAA-H-8083-13B *Glider Flying Handbook* / DAeC *Methodik* | 2024 / 2022 | Técnica de aproximación final con frenos | secundaria | formativa no vinculante | 2026-12-11 |

---

## Alcance y límites

- **Fuentes revisadas:** todos los `.qmd` en español del libro 01, las 29 figuras de `01-derecho-aereo-atc/imagenes/`, los 14 mazos Anki de `tools/anki/mazos/01-derecho-aereo-atc/` y rastreo de derivados en los otros ocho libros y en `en/01-air-law-atc/`.
- **Fuera de alcance:** inspección visual página a página del PDF/EPUB compilado (requiere compilación con Quarto/Typst), revisión del banco de examen y lecciones en `examenes/`, guiones de audiolibro y auditoría de traducción de la edición inglesa `en/01-air-law-atc/`.
- **Fuentes inaccesibles:** el texto oficial de pago del Anexo 12 de la OACI no se pudo consultar directamente para confirmar la medida de `2,5 m` de las señales tierra-aire; el resto de Anexos OACI se verificaron mediante la normativa europea vinculante y el AIP España.
- **Límite de competencia:** esta auditoría documental y pedagógica no sustituye la validación de un instructor FI(S), un examinador FE(S), un médico aeronáutico, un jurista aeronáutico ni la interpretación oficial de AESA o EASA en las cuestiones abiertas.
