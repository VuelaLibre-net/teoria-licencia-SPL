# Seguimiento de la auditoría del libro 07

Estado de cada hallazgo de `informe-auditoria-libro-07-planificacion-rendimiento-2026-12-11.md`.
El informe no se toca: es el registro de lo que se encontró. Aquí se anota qué se ha hecho con cada
hallazgo.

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
| 4 | Derivados en otros libros (05 y 09) y texto común a los nueve (bibliografía) |
| 5 | Bajas |
| 6 | Edición inglesa (skill `traduccion-spl`) |
| 7 | Fichas de figuras en `prompts/`, banco de examen (`examenes/`) y preguntas a expertos |

**Reglas de todas las fases:**

- Cada cambio de contenido lleva su línea en `[En curso]` del `CHANGELOG-07.md` del libro (y en los
  CHANGELOG de otros libros que se toquen en fase 4), sin subir la versión.
- Los `id` de Anki nunca se renombran. Una tarjeta que enseña algo falso se reescribe, no se borra.
- El banco de examen (`examenes/`, repositorio local aparte que nunca va a remoto) sale sólo de los
  post-it. Si cambia un post-it, se revisan sus preguntas y se regenera con `make web-json` (o
  `node scripts/export_lecciones_json.js`). Los guardianes son `make check` y `make lecciones-check`.
- Las figuras que no se generan por código (`tools/figuras/07_planificacion.py`) las rehace Ramón.
  Mientras, llevan la clase `.corregir`, la marca «EN REVISIÓN» y, al final del pie,
  *(CORREGIR: …)* (ver `GUIA_ILUSTRACIONES.md`).
- En lo que «requiere experto» se aplica sólo la parte verificada en el informe, y el resto queda
  abajo como pregunta abierta.
- Los preliminares comunes y la bibliografía común a los nueve libros se editan en el libro 01 y se
  propagan a los otros ocho.
- Cada fase se verifica compilando los libros tocados, con `make anki`, con los guardianes
  `.github/comprobar-*.py` y regenerando el espejo indexable (`make espejo`).

## Altas

| ID | Hallazgo | Fase | Estado | Commit | Nota |
| --- | --- | --- | --- | --- | --- |
| TEC-01 | Física invertida de la deriva con la altitud y afirmación falsa sobre el alcance en aire en calma | 2 | aplicado | `3407b1f` / `3bbe63d` | `cap02:59,64,67,69,72` (corregir deriva con mayor TAS, constancia de L/D y alcance con altitud, aproximación `2 % / 300 m` vs. ISA y ejemplo de $V_{NE}$ a `6.000 m`); regenerar `07-cap02-ias-tas-altitud.png` en `tools/figuras/07_planificacion.py:164-171`; `en/` fase 6 |
| TEC-02 | Tres figuras clave de `cap01` y `cap02` no corresponden al concepto anunciado por el texto y el pie | 2 | figura | `3407b1f` / `3bbe63d` | **Hecho:** `polar-peso` dibujada por código (ES/EN); `limites-cg` llevada al apartado nuevo «Centrado en biplaza» con pie propio. **Falta:** rehacer `datum-momento` y editar `limites-cg`, las dos con `.corregir`. Marcar `.corregir` y sustituir `07-cap01-datum-momento.png` (esquema lateral métrico), `07-cap01-limites-cg.jpg` (CG adelantado vs. atrasado o reubicación biplaza) y `07-cap02-polar-peso.png` (dos curvas polares en `tools/figuras/07_planificacion.py`); ajustar citas y pies en `cap01:34,44-48,95` y `cap02:31-37`; `en/` fase 6 |
| TEC-03 | Formulario de plan de vuelo ICAO (`07-cap04-fpl-casillas.png`) y ejemplos de casillas con errores graves de formato OACI / `AIP ENR 1.10` | 2 | figura | `3407b1f` / `3bbe63d` | **Hecho:** texto y Anki. **Falta:** rehacer `07-cap04-fpl-casillas.png`, con `.corregir`. `cap04:32-41,75`: añadir WTC `L` (casilla 9), nivel `VFR` y ruta válida sin guiones (casilla 15), `DEST/` con coordenadas (casilla 18) y regla de tachar lo que no se lleva (casilla 19 `R/ U V E`); marcar `.corregir` y rehacer `07-cap04-fpl-casillas.png` sobre plantilla oficial limpia; `en/` fase 6 |
| NOR-01 | Atribución errónea de la placa de $V_{NE}$ por altitud a `CS 22.1505` y confusión de $V_A$ con $V_{RA}$ | 2 | aplicado | `3407b1f` / `3bbe63d` | `cap02:72`: distinguir $V_{NE}$ (`CS 22.1505`), $V_A$ (`CS 22.1507`) y $V_{RA}$ (`CS 22.1517`), y citar `CS 22.1545(a)` + `AMC 22.1545(a)` (placa o marcas en esfera); alinear Anki `cap02.yml:55-65`; `en/` fase 6 |
| NOR-02 | Plazos del FPL («30 min no H24»), supuesto de `12 NM` y omisión del plazo de `10 min` en AFIL frente a `AIP España ENR 1.10` | 2 | aplicado | `3407b1f` / `3bbe63d` | `cap04:23,27,50,74,76`: sustituir `12 NM` no vigente en `ENR 1.10` por las FPMZ españolas, eliminar la excepción de `30 min` en aeródromos no H24, incluir vuelos transfronterizos en `60 min` (`SERA.4001(d)(3)`) y añadir el plazo de `10 min` en AFIL (`SERA.4001(d)(4)`); actualizar Anki `cap04.yml:25-37`; `en/` fase 6 |
| NOR-03 | Redacción engañosa sobre el cierre del FPL («tienes 30 minutos») frente al aviso inmediato de `SERA.4020` | 2 | aplicado | `3407b1f` / `3bbe63d` | `cap04:64-65`: sustituir por aviso «lo antes posible después de aterrizar» (`SERA.4020(a),(c),(d)`), listar los 5 datos de `SERA.4020(e)` y aclarar que `30 min` es el umbral ATS de `INCERFA` (`ATS.TR.405`); `en/` fase 6 |
| PED-01 | Ejercicio 2 («Planeo final con viento») desplazado en `cap01` y conclusión numérica falsa sobre el margen | 2 | aplicado | `3407b1f` / `3bbe63d` | Mover Ejercicio 2 (`cap01:166-218`) al final de `cap02`, actualizar `cap01:118` y corregir `cap01:209` (`200 m` = `100 m` por debajo de `300 m` de seguridad, no «dos tercios del margen», explicitando `L/D = 30` constante a `100 km/h`); `en/` fase 6 |

## Medias

| ID | Hallazgo | Fase | Estado | Commit | Nota |
| --- | --- | --- | --- | --- | --- |
| TEC-04 | Imprecisiones aerodinámicas sobre MTOW/turbulencia, omisión de masa máxima de partes no sustentadoras y simplificación de centro de presiones | 3 | aplicado | `3407b1f` / `3bbe63d` | `cap01:16,93,226`: distinguir factor de carga por ráfaga ($\Delta n$) frente a carga estructural total ($n \cdot W$), añadir masa máxima de partes no sustentadoras (`CS 22.1519(b)`, `CS 22.1583(b)(1)`) y matizar centro aerodinámico / punto neutro; revisar Anki `cap01.yml:37-42` y banco (`leccion-01`, `examen-50`); `en/` fase 6 |
| TEC-05 | Geometría del cono de alcance («cono invertido» / «elipse desplazada»), velocidad con viento de cola y distinción MacCready vs. viento | 3 | aplicado | `3407b1f` / `3bbe63d` | `cap02:45,51-53,81,93` y `cap05:17,19`: corregir «cono invertido» y «elipse desplazada» (círculo desplazado a TAS constante / óvalo asimétrico al adaptar velocidad), distinguir MacCready entre térmicas (independiente del viento) frente a máximo alcance y restaurar «menos velocidad con viento de cola» en post-it y Anki `cap02.yml:40-47`; `en/` fase 6 |
| NOR-04 | Matices normativos y deportivos en `cap03` y `cap04` (Part-SAO, FAI SC3 vs. OLC, Clase E, Sevilla Información y TMG en Doc 8643) | 3 | aplicado | `3407b1f` / `32bef79` / `61220e2` / `3bbe63d` | `cap03:37,39,45,78,100`, `cap04:20,47,58,74`, `glosario.qmd:24`: añadir «de Ejecución» a `2018/1976`, separar `SAO.IDE.125` de `AMC1`, actualizar `sc3_2025.pdf` y distinguir `500 km` (OLC) vs. `750 km` / `45 %` (FAI SC3), añadir excepciones de Clase E (RMZ/TMZ/FPMZ) y ausencia de Clase B en España, añadir `Sevilla Información` (`AIP GEN 3.3-3`) y designadores Doc 8643 en TMG; alinear Anki `cap04.yml:22,66` y banco (`leccion-03`, `examen-50`); `en/` fase 6 |
| SYL-01 | Lagunas parciales de cobertura del syllabus `AMC1 SFCL.130` (`7.1`–`7.5`) y ausencia del formato de examen en el apéndice | 3 | aplicado | `3407b1f` / `3bbe63d` | Completar bloques breves en `cap01` (`SAO.POL.100`, `CS 22.31`, biplazas, CG lateral), `cap02` (lectura numérica de polar, construcción MacCready, insectos/lluvia/flaps), `cap03` (`SAO.OP.120`, `SAO.POL.105`, NOTAM/EAUP, TMG), `cap04` (casillas `7/9/10/13/15/16`, `DLA/CHG/CNL`, 5 datos `ARR`), `cap05` (`SAO.OP.135`, combustible TMG/activación espacio aéreo) y `apendice-syllabus` (`AMC1 SFCL.135(c)`: `10 preguntas, 20 min, 75 %`); `en/` fase 6 |
| COH-01 | Incoherencias cuerpo–post-it–Anki (`300 m` vs. `200 m`, regresión «avioneta», `V_NE` plano) y remisiones desajustadas entre libros | 3 / 4 | parcial | `3407b1f` / `3bbe63d` | **Hecho** todo lo del libro 07. El derivado de 05 ya remitía al capítulo 1; el de 09 (`cap05:44`) queda en #89. Unificar `300 m` vs. `200 m` en `cap02:80,95`, Anki `cap02.yml:90` y banco (`leccion-02`, `examen-50`) —ver pregunta al `FI(S)`—; cambiar «avioneta» en `cap04.yml:72`; usar `V<sub>NE</sub>`/`V<sub>A</sub>` en `cap02.yml:57,62,69`; precisar `cap05:88` (Libro 2 `caps. 2 y 4`); fase 4: corregir remisiones entrantes en Libro 05 `cap02:47` y Libro 09 `cap05:44`; `en/` fase 6 |
| PED-02 | Defectos visuales y desajuste cuantitativo en las figuras técnicas restantes (`07-cap05-metodo-tres-puntos.png`, `07-cap02-polar-anotada.png`, `07-cap01-envolvente-centrado.png`) | 3 | figura | `3407b1f` / `3bbe63d` | **Hecho:** las tres figuras por código regeneradas (ES/EN). **Falta:** limpiar `polar-anotada`, con `.corregir`. Ajustar `tools/figuras/07_planificacion.py` (espaciado de etiquetas en eje X y cuadre físico de `40 km` vs. `0,5 m/s` en `07-cap05-metodo-tres-puntos.png`; solapamientos y techo MTOW en `07-cap01-envolvente-centrado.png`; retirar subtítulos redundantes) y despejar etiquetas solapadas en `07-cap02-polar-anotada.png`; `en/` fase 6 |

## Bajas

| ID | Hallazgo | Fase | Estado | Commit | Nota |
| --- | --- | --- | --- | --- | --- |
| ED-01 | Accesibilidad (`fig-alt`), fichas de procedencia, ortotipografía y homogeneidad menor | 5 / 4 | parcial | `3407b1f` / `3bbe63d` | **Hecho:** `fig-alt` en las 10 (ES/EN), fórmula, ortotipografía, OACI y «seguimiento»; las 7 fichas nuevas y las fechas de las 3 existentes en fase 7. **Queda en #89:** AIP España y CS-22 en la bibliografía común. Añadir `fig-alt` a las 10 figuras (`cap01`–`cap05`); completar las 7 fichas `.prompt.md` ausentes y fechas de las 3 existentes en `prompts/` (fase 7); centrar fórmula en `cap01:46`; corregir «Gs» → «G»/«g» (`cap01:226` y banco), doble espacio/punto final (`cap02:23`), `1000m` → `1.000 m` (`cap05:22`) y raya/mayúscula en el título del apéndice; unificar `OACI`/«seguimiento» en prosa (`cap04`–`cap05`); añadir `AIP España (ENAIRE)` y mención de `CS-22` en `bibliografia.qmd` (fase 4 si se propaga a los 9 libros) |

## Derivados en otros libros y texto común

| Ubicación | Hallazgo | Asunto | Fase | Estado | Commit |
| --- | --- | --- | --- | --- | --- |
| `05-principios-vuelo/cap02-mecanica-de-vuelo.qmd:47` | COH-01 | Remite al Libro 7 «capítulo 2» para el cálculo de masa y centrado; debe apuntar al **capítulo 1** | 4 | descartado | Ya remite al capítulo 1 (`cap02:49`). |
| `09-navegacion/cap05-navegacion-en-vuelo.qmd:44` | COH-01 | Remite sólo al Libro 7 «capítulo 5» incluyendo la lectura de la polar; debe apuntar a los **capítulos 2 y 5** | 4 | pendiente | En #89 (fase 4 vacía por decisión de Ramón). |
| `01`…`09/bibliografia.qmd` (editado en Libro 01 y propagado si se unifica) | ED-01 | Añadir entrada de **AIP España (ENAIRE)** (`ENR 1.10`, `GEN 3.3`) y mencionar **CS-22** dentro de *Easy Access Rules for Sailplanes* | 4 | pendiente | En #89, texto común a los nueve. |

## Banco de examen

Las correcciones de `examenes/` van en una rama local (p. ej. `auditoria-07`), que sale de `main` y
**nunca se sube a remoto**. Se aplican tras actualizar los post-it del libro y se regenera el JSON
web con `make web-json` (o `node scripts/export_lecciones_json.js`).

Hecho en la rama local `correccion-07-dic26` de `examenes/`: revalidadas las 99 citas contra los post-it
nuevos (31 estaban desfasadas); respuestas cambiadas sin mover la letra: «menos g» en lugar de «fatiga con menos
Gs», viento de cola algo más despacio que el máximo planeo y sólo para el máximo alcance, alcance constante con
la altitud, 300 m, SAO.IDE.125 y su AMC1, clase E sin exigencias propias, AFIL 10 minutos antes y fase de
incertidumbre a los 30 minutos. Pasan los guardianes sin el cotejo de versión (`CONTRA_FUENTE=`) y
`make web-json`. La línea de trazabilidad sigue en `1.0-rc.3` hasta que se publique la corrección.

| Fase | Commit en `examenes/` | Revisión prevista |
| --- | --- | --- |
| 7 | rama `correccion-07-dic26` | `examenes/lecciones/07-planificacion-leccion-01.md` (`:232,249`) y `examenes/oficial/07-planificacion-examen-50.md` (`:336`): alinear explicación de MTOW / «menos Gs» tras `TEC-04` y `ED-01` |
| 7 | rama `correccion-07-dic26` | `examenes/lecciones/07-planificacion-leccion-02.md` (`:378`) y `examenes/oficial/07-planificacion-examen-50.md` (`:969,986`): unificar altura de planeo final (`200 m` → `300 m`) tras `COH-01` y revisar preguntas afectadas por `NOR-01` (`CS 22.1545(a)`, $V_A/V_{RA}$) y `TEC-05` (viento de cola) |
| 7 | rama `correccion-07-dic26` | `examenes/lecciones/07-planificacion-leccion-03.md` (`:331`) y `examenes/oficial/07-planificacion-examen-50.md` (`:1241`): corregir «Reglamento (UE) 2018/1976» → «Reglamento de Ejecución (UE) 2018/1976» y distinguir `SAO.IDE.125`/`AMC1` (`NOR-04`) |
| 7 | rama `correccion-07-dic26` | `examenes/lecciones/07-planificacion-leccion-04.md` y `examenes/oficial/07-planificacion-examen-50.md`: revisar citas de post-it tras los cambios de plazos FPL (`NOR-02`), cierre `SERA.4020` (`NOR-03`), casillas (`TEC-03`) y excepciones de Clase E (`NOR-04`) |
| 7 | rama `correccion-07-dic26` | `examenes/lecciones/07-planificacion-leccion-05.md`: comprobar alineación tras `TEC-05` y `COH-01` (`cap05:88`) |

## Edición inglesa

**Estado:** `aplicado` en la **fase 6** (`3bbe63d`, con `origen-commit` al día; `61220e2` para el glosario FPL).
Las seis láminas que no son por código siguen con los rótulos en español. Los derivados ingleses de 05 y 09 y la
bibliografía común van con #89. Lo que había que hacer:

- **Libro 07 (`en/07-flight-performance-planning/`):**
  - portar las fases 2 a 5 a `cap01-mass-and-balance.qmd`,
    `cap02-speed-polar-of-sailplanes-or-cruising-speed.qmd`,
    `cap03-flight-planning-and-task-setting.qmd`,
    `cap04-icao-flight-plan.qmd`,
    `cap05-flight-monitoring-and-in-flight-re-planning.qmd`,
    el apéndice del syllabus (`10 questions, 20 min, 75 %`), `glossary.qmd` (Clase E en `FPL`) y
    `bibliography.qmd`, actualizando el `origen-commit` de cada fichero;
  - añadir `fig-alt` en inglés a las 10 figuras y marcar con `.corregir` (*IN REVIEW* / *FIX: …*)
    las figuras pendientes de sustitución;
  - regenerar las 4 figuras de `tools/figuras/07_planificacion.py` en versión inglesa
    (`en/07-flight-performance-planning/imagenes/`) y actualizar las imágenes sustituidas cuando se
    entreguen.
- **Mazos Anki ingleses (`tools/anki/mazos/en/07-flight-performance-planning/`):**
  - sincronizar `cap01.yml`–`cap05.yml` manteniendo intactos todos los `id` (en especial MTOW,
    `CS 22.1545(a)`/$V_{RA}$, viento de cola, `300 m`, plazos FPL/AFIL/FPMZ, Clase E y «avioneta»).
- **Derivados ingleses de otros libros y común:**
  - `en/05-principles-of-flight/`: remisión de `cap02` hacia Libro 7 cap. 1 (`COH-01`);
  - `en/09-navigation/`: cuando exista traducción de `cap05`, asegurar remisión a Libro 7 caps. 2 y 5;
  - `bibliography.qmd` común de los ocho libros ingleses (AIP España y mención a CS-22).

## Figuras a corregir o revisar

Las figuras con errores graves que no se regeneran automáticamente por código llevan la clase
`.corregir`, la marca «EN REVISIÓN» encima y *(CORREGIR: …)* al final del pie (en inglés, «IN REVIEW»
y *(FIX: …)*) hasta su sustitución.

| Capítulo | Figura | Hallazgo | Acción prevista | Marcada en | Sustituida en |
| --- | --- | --- | --- | --- | --- |
| cap01 | `07-cap01-datum-momento.png` | TEC-02 | Sustituir tabla imperial FAA por esquema lateral métrico con *datum* en borde de ataque, brazos negativos hacia morro y positivos hacia cola | `3407b1f` / `3bbe63d` |  |
| cap01 | `07-cap01-limites-cg.jpg` | TEC-02 | Sustituir por diagrama comparativo CG adelantado vs. atrasado (estabilidad, *trim drag*, barrena) o reubicar el gráfico de biplaza con rótulos completos y pie correcto | `3407b1f` / `3bbe63d` |  |
| cap01 | `07-cap01-envolvente-centrado.png` | PED-02 | Regenerar en `tools/figuras/07_planificacion.py` (ES/EN): separar rótulos solapados (`con 5 L en la cola`, `piloto 85 kg`), rotular techo MTOW y retirar subtítulo redundante | — | `3407b1f` / `3bbe63d` (por código) |
| cap02 | `07-cap02-polar-anotada.png` | PED-02 | Editar/limpiar: despejar las líneas discontinuas verticales y el `80` que pisan las etiquetas giradas `Vi: pérdida`, `Vi: mín. desc.` y `Vi: máx. planeo` | `3407b1f` / `3bbe63d` |  |
| cap02 | `07-cap02-polar-peso.png` | TEC-02 | Sustituir tabla numérica FAA por gráfica en `tools/figuras/07_planificacion.py` (ES/EN) con dos curvas polares reales (seco vs. con lastre) compartiendo tangente desde el origen | — | `3407b1f` / `3bbe63d` (por código) |
| cap02 | `07-cap02-ias-tas-altitud.png` | TEC-01 | Regenerar en `tools/figuras/07_planificacion.py` (ES/EN): corregir o retirar la nota incrustada falsa sobre el alcance en aire en calma | — | `3407b1f` / `3bbe63d` (por código) |
| cap04 | `07-cap04-fpl-casillas.png` | TEC-03 | Sustituir por plantilla oficial OACI Doc 4444 / ENAIRE limpia con todas las casillas obligatorias rellenas (`7`, `8`, `9 GLID/L`, `10`, `13`, `15 K0120 VFR ...`, `16 EET`, `18` con `DOF/` y coordenadas, `19` con `R/ U V E` y tachados correctos, `A/` y `C/`) | `3407b1f` / `3bbe63d` |  |
| cap05 | `07-cap05-metodo-tres-puntos.png` | PED-02 | Regenerar en `tools/figuras/07_planificacion.py` (ES/EN): eliminar solapamiento en eje X (`1.`, `2.`, `3.` sobre `0`, `20`, `35`), cuadrar tramo con `0,5 m/s` y retirar subtítulo redundante | — | `3407b1f` / `3bbe63d` (por código) |

**Resto de figuras:** las 10 llevan `fig-alt` en ES y EN (fase 5) y ficha `.prompt.md` en
`07-planificacion-rendimiento/prompts/` (fase 7): siete nuevas, y las tres de código con fecha y de vuelta a
`borrador` por haberse regenerado. `07-cap02-polar-viento.png` y `07-cap05-cono-alcance.png` no tienen defectos;
del cono sólo se ajustó el pie (`1.000 m`), y su ficha anota que, si se rehace, dibuje la base desplazada por el
viento que ahora explica el texto.

## Pasada de prosa del libro entero (diciembre de 2026)

Fase 5b, en la misma rama: una pasada por la redacción de cap01–05, la introducción y el glosario, sin
cambiar datos, cifras ni criterios, con un commit por capítulo (`664c80c`, `73f6cda`, `d05e4c8`, `57d7287`,
`5a6d1a8`) y otro para introducción y glosario (`1cea012`). «Planeador» donde decía «avión»; fuera las
fórmulas «no es solo X, es Y» y las frases hechas; SERA.4001 sale de la prosa de cap04 a una sola nota al pie.

- Del glosario sólo se reescriben las entradas propias del 07 (brazo de palanca, *datum*, momento y teoría
  MacCready). Las que comparte letra a letra con otros libros no se tocan.
- Hallado en el camino: la clase B no se usa en España (Ramón, 14 dic.). Se corrige en cap04, Anki y el
  glosario FPL de 04, 07 y 09 (`32bef79`, `61220e2`). Quedan «clases B, C y D» en `04/cap02:155` y en un
  comentario de `tools/anki/mazos/09-navegacion/cap07.yml:178`.

## Preguntas abiertas

| Pregunta | A quién | Hallazgo | Respuesta |
| --- | --- | --- | --- |
| Convenio práctico de la casilla `E/` (autonomía) para planeadores puros en ICARO/ENAIRE (`cap04:39,75`): ¿sigue siendo práctica aceptada en España anotar las horas de luz restantes hasta el ocaso (`E/0430`) o recomienda ARO Centralizada algún criterio específico en `RMK/` para evitar falsas alertas SAR? | `FI(S)` / `FE(S)` | informe, «Pendiente de verificar» (`cap04`) | |
| Cota pedagógica unificada de llegada en planeo final (`300 m` vs. `200 m`, `cap02:80,95`): ¿conviene fijar `300 m AGL` como única cifra didáctica en todo el libro (alineada con `cap01`, `cap05` y la escalera de decisión del Libro 6) dejando `200 m` fuera del post-it? | `FI(S)` | COH-01 | |
