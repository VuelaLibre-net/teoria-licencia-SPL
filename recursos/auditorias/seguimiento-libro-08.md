# Seguimiento de la auditoría del libro 08

Estado de cada hallazgo de `informe-auditoria-libro-08-aeronave-sistemas-2026-12-11.md`. El informe
no se toca: es el registro de lo que se encontró. Aquí se anota qué se ha hecho con cada hallazgo.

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
| 1 | Bloqueantes y normas derogadas. **Sin contenido:** el informe no tiene bloqueantes ni normas derogadas (la omisión íntegra de `8.14` en `cap14`, `SYL-01`, se aborda como alta prioritaria en fase 2). |
| 2 | Altas (incluyendo la redacción de `8.14` en `cap14`); marca `.corregir` en las figuras graves |
| 3 | Medias, capítulo a capítulo, con el glosario, el apéndice y la bibliografía |
| 4 | Derivados en otros libros (05 y 06) y texto común a los nueve (bibliografía) |
| 5 | Bajas |
| 6 | Edición inglesa (skill `traduccion-spl`) |
| 7 | Fichas de figuras en `prompts/`, banco de examen (`examenes/`) y preguntas a expertos |

**Reglas de todas las fases:**

- Cada cambio de contenido lleva su línea en `[En curso]` del `CHANGELOG-08.md` del libro (y en los
  CHANGELOG de otros libros que se toquen en fase 4), sin subir la versión.
- Los `id` de Anki nunca se renombran. Una tarjeta que enseña algo falso se reescribe, no se borra.
- El banco de examen (`examenes/`, repositorio local aparte que nunca va a remoto) sale sólo de los
  post-it. Si cambia un post-it, se revisan sus preguntas y se regenera con `make web-json` (o
  `node scripts/export_lecciones_json.js`). Los guardianes son `make check` y `make lecciones-check`.
- Las figuras que no se generan por código (`tools/figuras/`) las rehace Ramón. Mientras, llevan la
  clase `.corregir`, la marca «EN REVISIÓN» y, al final del pie, *(CORREGIR: …)* (ver
  `GUIA_ILUSTRACIONES.md`).
- En lo que «requiere experto» se aplica sólo la parte verificada en el informe, y el resto queda
  abajo como pregunta abierta.
- Los preliminares comunes y la bibliografía común a los nueve libros se editan en el libro 01 y se
  propagan a los otros ocho.
- Cada fase se verifica compilando los libros tocados, con `make anki`, con los guardianes
  `.github/comprobar-*.py` y regenerando el espejo indexable (`make espejo`).

## Altas

| ID | Hallazgo | Fase | Estado | Commit | Nota |
| --- | --- | --- | --- | --- | --- |
| TEC-01 | Definición errónea de carga última (*ultimate load*, `CS 22.305`) y contradicción sobre *flutter* en el glosario | 2 / 4 | aplicado | `d9d36df` / `b28783b` | **Hecho.** El *flutter* se corrige sólo en el glosario del 08; 05 y 06 quedan en #89. `cap02:48,73`, `glosario.qmd:23-24,71-72`, Anki `cap02.yml:24-29`, banco (`leccion-02`, `examen-50`): unificar en «carga última» (`1,5 ×` límite, soportar sin fallar ≥ 3 s, `5,3 × 1,5 = 7,95 g ≈ 8,0 g`) y matizar *flutter* por debajo de $V_{NE}$; fase 4: propagar *flutter* a glosarios de Libros 05 y 06; `en/` fase 6 |
| TEC-02 | Cinco figuras de `cap02`–`cap06` con errores técnicos graves, idioma extranjero o contradicción con el texto | 2 / 4 | figura | `d9d36df` / `b28783b` | **Hecho:** el V-n pasa a ser el del libro 05 (por código, CS-22) en «Categorías de diseño», y el cálculo de centrado, una tabla del texto. **Falta:** tren, flaps y variómetro TE, con `.corregir` y ficha. Marcar `.corregir` y sustituir `08-cap02-diagrama-vn.jpg`, `08-cap03-mecanismo-tren.jpg`, `08-cap04-calculo-cg.jpg`, `08-cap05-8-5-3-2-flaps.png` y `08-cap06-un-sistema-de-variometro-de-energia-tota.png`; fase 4: comprobar `05-principios-vuelo/imagenes/05-cap05-diagrama-vn.png`; `en/` fase 6 |
| TEC-03 | Equiparación errónea entre «masa máxima sin agua» y «masa máxima de las partes que no sustentan», y uso impropio de «lastre fijo» | 2 | aplicado | `d9d36df` / `b28783b` | `cap04:20,35,52,54`, `glosario.qmd:87`, Anki `cap04.yml:12-17,38-43`, banco (`leccion-04`, `examen-50`): separar MTOW / masa sin agua / partes no sustentadoras (excluye alas), sustituir «lastre fijo» por **lastre desmontable de centrado** (`CS 22.31(c)`, `CS 22.1557(g)`) fijado en anclajes aprobados y explicar *lastre fijo* (`CS 22.29(a)(1)(i)`); `en/` fase 6 |
| NOR-01 | Omisión del régimen vinculante de pesaje y repesaje (`SAO.POL.100`) y de la verificación del PIC (`SAO.GEN.130(d)(4)`) | 2 | aplicado | `d9d36df` / `b28783b` | `cap04:30,41,56`: incorporar `SAO.POL.100(a)–(b)`, `GM1 POL.100(b)`, certificación CRS (`Part-ML`), `CS 22.1557(h)` y `SAO.GEN.130(d)(4)`; alinear equivalencia *informe de masa y centrado* / *certificado de pesaje* y Anki `cap04.yml:28-36,51-58`; `en/` fase 6 |
| TEC-04 | Bloqueos del sistema pitot-estática: omisión de los modos de fallo en vuelo y modelo mental engañoso | 2 | aplicado | `d9d36df` / `b28783b` | `cap06:26,93`, `glosario.qmd:123`, Anki `cap06.yml:12-30`: añadir tabla de 3 fallos (Pitot con drenaje libre, Pitot sin drenaje / drenaje tapado como altímetro, tomas estáticas bloqueadas con lectura alta en descenso) y retirar «te quedas ciego»; `en/` fase 6 |
| NOR-02 | `CS 22.1545` y `SAO.IDE.105`/`110` en `cap06`: triángulo amarillo sin «mínima», arco blanco ausente en Anki y luces nocturnas atribuidas a `SAO.IDE.105` | 2 | aplicado | `d9d36df` / `b28783b` | `cap06:40,44,55,65-69,94-95`, Anki `cap06.yml:32-40,56-68`: añadir «mínima» al triángulo amarillo, precisar masa máxima y flaps neutros/tren recogido en arcos, añadir línea azul $V_Y$, incorporar arco blanco en `cap06.yml`, añadir el primer supuesto de `SAO.IDE.105(b)` y citar `SAO.IDE.110` con la luz portátil independiente `(e)`; `en/` fase 6 |
| TEC-05 | Cinco figuras de `cap08`–`cap14` con errores graves de rigor técnico, normativo o de seguridad | 2 | figura | `d9d36df` / `b28783b` | **Hecho:** `cap13` usa la secuencia del libro 06; el texto de `cap14` separa las balizas de 406 MHz de los mensajeros. **Falta:** documentos, sistema eléctrico, mensajero y EDS, con `.corregir` y ficha. Marcar `.corregir` y sustituir `08-cap08-documentos-bordo.jpg` (`ARC=CofA`), `08-cap12-sistema-electrico.jpg` (cortocircuito directo a masa), `08-cap13-secuencia-salto.jpg` (sin soltar cinturones y doble campana), `08-cap14-1-11-2-equipos-de-emergencia-a-bordo.png` (SPOT X por PLB `406 MHz`) y `08-cap14-sistema-de-demanda-de-pulso-electronico.png` (EDS IA corrupto); `en/` fase 6 |
| NOR-03 | Definición incorrecta del CofA (`21.A.181`) y cuatro errores/omisiones en mantenimiento del piloto-propietario (`ML.A.803` y Apéndice II) | 2 | aplicado | `d9d36df` / `b28783b` | `cap09:20,40-44,59,61`, Anki `cap09.yml:21-28,53-64`, banco (`leccion-09`, `examen-50`): CofA certifica aeronave individual y es de validez ilimitada (`21.A.181(a)`); separar 9 exclusiones vinculantes del Apéndice II frente a ejemplos `AMC1`; incluir socios designados de aeroclubes sin ánimo de lucro (`ML.A.803(a)(2)(ii)`); excluir `DEC`, detallar CRS con datos de mantenimiento y aviso en ≤ 30 días a CAMO/CAO; `en/` fase 6 |
| COH-01 | Tarjeta Anki desactualizada en `cap08` («No cubre nada») y fugas sistemáticas de contenidos críticos nuevos a post-it y Anki en `cap07`, `cap09` y `cap10` | 2 | aplicado | `d9d36df` / `b28783b` | Actualizar urgentemente `cap08.yml:37-40` (`sin-arc-no-hay-seguro`); pasar al cuerpo carga suelta/FOD (`cap07`), inspección diaria `ML.A.201(d)` y reporte/aplazamiento de defectos `ML.A.403` (`cap09`), y altura AGL, pérdida de planeo, *shock cooling* y espejo (`cap10`); alinear `cap09.yml` y `cap10.yml`; `en/` fase 6 |
| TEC-06 | Errores técnicos y normativos en `cap10`: *shock cooling* invertido, reserva `30–45 min` generalizada a sustentadores/FES y engelamiento incompleto | 2 | aplicado | `d9d36df` / `b28783b` | `cap10:45-51,80-82`, Anki `cap10.yml:12-67`, banco (`leccion-10`, `examen-50`): cota de arranque en **AGL** según AFM, corregir definición y prevención de *shock cooling* (no «planeando con motor fuera»), acotar reserva `30–45 min` a crucero a motor en TMG, citar `SAO.OP.120(c)/125/145` y `UL91`, cambiar «Drenarlo» por «Drenar una muestra», añadir caída de **MAP** en hélice de velocidad constante y matizar rango de engelamiento; `en/` fase 6 |
| TEC-07 | Lastre con agua (`cap11`): error aerodinámico («perdiendo menos altura») y afirmación falsa contra `CS 22.473` | 2 | aplicado | `d9d36df` / `b28783b` | `cap11:15,19,38,55,58`, Anki `cap11.yml:12-19,37-46`: corregir a mismo $L/D_{\max}$ y desplazamiento «hacia la derecha y hacia abajo», sustituir la afirmación contra `CS 22.473` explicando certificación a masa máxima frente a energía cinética ($\propto m^2$) y obligación de vaciar en fuera de campo / según AFM; `en/` fase 6 |
| TEC-08 | Baterías (`cap12`): cita errónea de `SAO.OP.145` para vuelo en nubes y rigor químico/operacional insuficiente en Pb-ácido vs. `LiFePO4` | 2 | aplicado | `d9d36df` / `b28783b` | `cap12:20-21,39,57`, `glosario.qmd:98-99`, Anki `cap12.yml:12-17`: retirar `SAO.OP.145` de aviónica, añadir subsección de propulsión FES (`SAO.OP.120(c)/125(b)/145`, `Li-ion/LiPo` vs. `LiFePO4`) y tabla Pb-ácido/AGM vs. `LiFePO4` (voltajes, curva plana + corte súbito BMS, prohibición carga `< 0 °C`, sulfatación); `en/` fase 6 |
| TEC-09 | Paracaídas (`cap13`): contradicción aritmética en `150 m`, secuencia discordante y omisión de normativa y línea estática (`CS 22.595`/`1561`) | 2 / 4 | parcial | `d9d36df` / `b28783b` | **Hecho** como el libro 06 (250–300 m AGL, 150 m umbral crítico, 5 pasos), con recuadro de normativa y línea estática. **Falta:** la validación de `FI(S)` (#91, L08). `cap13:18-49,60`, Anki `cap13.yml:39-47`, banco (`leccion-13`, `examen-50`): corregir `150 m` a umbral mínimo crítico, sustituir «Lanzar la cabina» por 5 pasos alineados con Libro 06 `cap08`, añadir Part-SAO/`AMC1 SAO.OP.110(b)`/`ETSO-C23`, línea estática (`CS 22.595`/`1561`) e inspección prevuelo; fase 4: coordinar con `06-procedimientos-operativos/cap08:28-34,44`; redacción operativa con `FI(S)` / `FE(S)`; `en/` fase 6 |
| SYL-01 | Ausencia total de la materia propia del epígrafe `8.14 Emergency bail-out aid` en `cap14` *(deja `cap14` no apto todavía)* | 2 | parcial | `d9d36df` / `b28783b` | **Hecho:** sección «Ayudas a la evacuación de emergencia», glosario y Anki. **Falta:** la revisión práctica (#91, L08). Redactar sección nuclear en la primera mitad de `cap14` (`CS 22.807`, gancho Röger, sistema neumático **NOAH**, asideros `200 daN`, escape invertido `AMC 22.807(a)`, BRS), actualizar apertura/post-it, añadir `NOAH` y `Gancho Röger` a `glosario.qmd` y crear tarjetas en `cap14.yml`; validar enfoque práctico con `FI(S)` / técnico `Part-66 L1/L2`; `en/` fase 6 |
| SYL-02 | Lagunas sustantivas de cobertura del syllabus en los epígrafes `8.2`, `8.3`, `8.6` y `8.10` | 2 | aplicado | `d9d36df` / `b28783b` | Incorporar bloques concisos en `cap02` (5 esfuerzos, ráfagas `CS 22.333/341`, aerofrenos `CS 22.345`), `cap03` (neumáticos, marca de deslizamiento, `CS 22.1557(e)`, bloqueo sobrecentro y avisador `CS 22.729`), `cap06` (principio diferencial pitot-estática, VHF `8,33 kHz` Reg. `2023/1770` + `121,5 MHz`, Modo S/`1030-1090`/TMZ, limitaciones FLARM, brújula `CS 22.1327/1547`) y `cap10` (`SFCL.150/155`, puesta en bandera, interfaz célula-motor, refrigeración/lubricación/mezcla), con post-it y Anki; `en/` fase 6 |

## Medias

| ID | Hallazgo | Fase | Estado | Commit | Nota |
| --- | --- | --- | --- | --- | --- |
| NOR-04 | Precisiones normativas en `cap05`, `cap07`, `cap08` y `cap09` (`CS 22.780`, PCC / `SIB 2012-04`, `SAO.GEN.155`/`160`, `SFCL.045`, `Part-ML` y `Part-66 L`) | 3 | aplicado | `d9d36df` / `b28783b` | `cap05:58` (`AMC 22.780` blanco con banda roja, mano izquierda, `AMC 22.1555(a)`), `cap07:48,62` y `glosario:108` (PCC por AFM/club + `SIB 2012-04`), `cap08:29-76` (`SAO.GEN.155(a)(4),(b),(c)(4),(d),(e)`, formato electrónico, alumno en travesía solo `SFCL.045(b)`, diario de a bordo vs. libros de mantenimiento) y `cap09:21-51` (`ML.A.901`/`902` ventanas `90`/`30` días y piloto-propietario sin romper prórroga, `ML.A.302` tolerancia `1 mes`/`10 h`, CRS `ML.A.801`, `Part-66 L1/L2`, SB obligatorio); alinear Anki `cap05.yml`, `cap07.yml`, `cap08.yml`, `cap09.yml`; `en/` fase 6 |
| TEC-10 | Imprecisiones técnicas secundarias en `cap05`/`glosario`, `cap07`, `cap11` y `cap12` (Schempp-Hirth, cintado, lastre de agua y `CS 22.1365`) | 3 | aplicado | `d9d36df` / `b28783b` | `glosario.qmd:9` (Schempp-Hirth suele salir sólo por extradós), `cap07:44,65` y `cap07.yml:54` (cintado reduce resistencia en todo rango, más a alta velocidad), `cap11:27-49` (`0,20 bar` `CS 22.892`, OAT `CS 22.1303(d)`, aditivos AFM `CS 22.897`, cerrar válvulas ante asimetría, CG atrasado con agua en cola `AMC 22.895`), `cap12:35-49,59` (`CS 22.1365` fusible principal `≤ 0,5 m` e individuales por circuito esencial, disyuntores, apagar y usar mismo amperaje, llevar `−20 °C` y balance `~1,5 A` al cuerpo); alinear `cap11.yml`, `cap12.yml`; `en/` fase 6 |
| PED-01 | Procedimiento incompleto ante tren retráctil que no sale (`cap03`) — requiere criterio `FI(S)` | 3 | parcial | `d9d36df` / `b28783b` | **Hecho:** la parte verificada. **Falta:** la validación de `FI(S)` (#91, L08). `cap03:25,53,64` y `cap03.yml:48-54`: **requiere experto `FI(S)`**; validar secuencia (AFM, pestillo/obstrucciones, $V_{LO}$, no aterrizar semibloqueado —recoger por completo si no bloca abajo—, hierba sin freno de rueda); `en/` fase 6 |
| PED-02 | Otras desalineaciones cuerpo–post-it–Anki en `cap03`–`cap06` y lectura guiada pendiente en `cap07` | 3 | aplicado | `d9d36df` / `b28783b` | `cap03:61-62` y `cap03.yml` (quitar «y tu cojín» y «se calientan» en discos; prueba de freno al cuerpo), `cap04:35,55` y `cap04.yml` (lastre de cola y *tail dolly* al cuerpo), `cap05:68` (inspección de varillas/cables al cuerpo), `cap06:32,96` (QNH/QFE/1013 al cuerpo), `cap07:30-32,48-52` (guiar lectura de L'Hotellier, manguitos Wedekind/Uerlings/LS, alcance total del PCC también con conexiones automáticas) y `glosario.qmd:93`; `en/` fase 6 |
| PED-03 | Defectos visuales, idioma extranjero o desalineación en seis figuras secundarias (`cap01`, `cap06`, `cap09`, `cap11`, `cap14`) | 3 | figura | `d9d36df` / `b28783b` | **Hecho:** `.corregir` y ficha en las seis; pie de `cap11` corregido y las dos palancas explicadas en el cuerpo. En inglés, `cap11` no lleva marca porque sus cartelas ya están en inglés. Revisar/limpiar o sustituir `08-cap01-8-1-2-1-cabina-de-un-planeador.png`, `08-cap06-8-6-4-2-anemometro.png`, `08-cap06-4-2-ver-y-evitar.png`, `08-cap09-ciclo-mantenimiento.jpg`, `08-cap11-lastre-agua.jpg` y `08-cap14-equipo-supervivencia.jpg` (ver tabla de figuras); `en/` fase 6 |
| COH-02 | 21 de 22 figuras huérfanas (sin `@fig-`), 2 imágenes sobrantes en disco y subíndices planos en Anki | 3 | aplicado | `d9d36df` / `b28783b` | **Hecho:** citas `@fig-` en todas; `08-cap05-sistema-mandos.jpg` y `08-cap06-panel-pitot.jpg` retiradas (la idea de la segunda, en `prompts/08-cap06-panel-pitot.prompt.md`); `.ilustra-backup/` está en `.gitignore` y no se toca. Añadir citas `@fig-` a las 21 figuras en `cap01`–`cap06` y `cap08`–`cap14`; decidir integración tras corregir 6 tildes de `08-cap06-panel-pitot.jpg` y retirar `08-cap05-sistema-mandos.jpg` y `.ilustra-backup/`; normalizar `V<sub>NE</sub>`, `V<sub>RA</sub>` y `°C` en `cap02.yml`, `cap06.yml`, `cap08.yml`, `cap10.yml` y `cap12.yml`; `en/` fase 6 |
| SYL-03 | Apéndice del syllabus sin formato de examen (`AMC1 SFCL.135`) y propagación confirmada al banco y edición inglesa | 3 | aplicado | `d9d36df` / `b28783b` | Añadir a `apendice-syllabus` el formato oficial `AMC1 SFCL.135(c)` (`10 preguntas, 20 min, 75 %` o combinado `40 preg. / 80 min`); sincronizar banco de examen local (fase 7) y edición inglesa (fase 6) |

## Bajas

| ID | Hallazgo | Fase | Estado | Commit | Nota |
| --- | --- | --- | --- | --- | --- |
| ED-01 | Accesibilidad (`fig-alt`), ortotipografía menor, terminología y bibliografía | 5 / 4 | aplicado | `d9d36df` / `b28783b` | **Hecho**, salvo la bibliografía común, que va a #89. Añadir `fig-alt` a las 19 figuras restantes (`cap02`–`cap14`); unificar «el avión» → «el planeador/velero»; poner punto de millar y espacio antes de `h`/`g` (`cap02`, `cap12`); corregir pie `cap11:29` («Palancas/Mandos», sin doble espacio), `−20 °C` y `121,5 MHz` (`cap12:59`, `cap14:26,62`), uniformar pies sin punto final y minúsculas en `cap14:46`; matizar flaps en escuela/TMG y ligera subida de $V_S$ con aerofrenos (`cap05:36,41,71`, `glosario.qmd:66`, `cap05.yml:52`); raya/mayúscula en título del apéndice; añadir `Reg. (UE) 748/2012 (Part-21)`, `Reg. (UE) 2023/1770` y `CS-ETSO (ETSO-C23)` en `bibliografia.qmd` (fase 4 en los 9 libros) |

## Derivados en otros libros y texto común

| Ubicación | Hallazgo | Asunto | Fase | Estado | Commit |
| --- | --- | --- | --- | --- | --- |
| `05-principios-vuelo/glosario.qmd:69` | TEC-01 | Definición de *Flutter* («al superar la V~NE~»); corregir en paralelo con `08-aeronave-sistemas/glosario.qmd:72` | 4 | pendiente | En #89 (fase 4 vacía por decisión de Ramón). |
| `06-procedimientos-operativos/glosario.qmd:51` | TEC-01 | Definición de *Flutter* («al superar la V~NE~»); corregir en paralelo con `08-aeronave-sistemas/glosario.qmd:72` | 4 | pendiente | En #89. |
| `05-principios-vuelo/imagenes/05-cap05-diagrama-vn.png` | TEC-02 | Comprobar si comparte fuente defectuosa FAA imperial con `08-cap02-diagrama-vn.jpg` y sustituir/alinear con `CS 22.337` si procede | 4 | descartado | Ya se dibuja por código según CS-22 (`tools/figuras/05_principios_vuelo.py`), en km/h; el 08 lo reutiliza. |
| `06-procedimientos-operativos/cap08-uso-y-aterrizaje-con-paracaidas-de-emergencia.qmd:28-34,44` | TEC-09 | Coordinar la aritmética de `150 m` y la secuencia de 5 pasos / mando de cúpula con `08-aeronave-sistemas/cap13` tras validación de `FI(S)` | 4 | descartado | El 06 ya usa 250–300 m y los 5 pasos; es el 08 el que se alinea con él. #89 L06 no se marca. |
| `01`…`09/bibliografia.qmd` (editado en Libro 01 y propagado a los 9) | ED-01 | Añadir Reglamento (UE) n.º 748/2012 (Part-21), Reglamento de Ejecución (UE) 2023/1770 (8,33 kHz / Modo S) y `CS-ETSO` (`ETSO-C23`) | 4 | pendiente | En #89, texto común a los nueve. |

## Banco de examen

Las correcciones de `examenes/` van en una rama local (`correccion-08-dic26`), que sale de `main` y
**nunca se sube a remoto**. Se aplican tras actualizar los post-it del libro y se regenera el JSON
web con `make web-json` (o `node scripts/export_lecciones_json.js`).

Hecho en la rama local `correccion-08-dic26` de `examenes/`: revalidadas las citas contra los post-it
nuevos (92 de las 163 estaban desfasadas; con las preguntas nuevas son 176); respuestas cambiadas
sin mover la letra: carga última, partes no sustentadoras, lastre desmontable de centrado, pesaje según
SAO.POL.100, tren que no bloca, estáticas y pitot tapados, triángulo amarillo como velocidad mínima, PCC
recomendado por la SIB 2012-04, cintado en todo el rango, CofA de validez ilimitada, piloto-propietario y socio
designado, enfriamiento brusco, secuencia de abandono de 5 pasos y decisión a 250–300 m AGL, y «Reglamento de
Ejecución (UE) 2018/1976». Preguntas nuevas en las lecciones para los puntos nuevos del post-it: 02 (esfuerzos y
aerofrenos), 03 (marca de deslizamiento), 04 (comprobación antes de cada vuelo), 10 (par de cabeceo de la
hélice), 11 (presión de llenado), 12 (baterías de propulsión), 13 (línea estática y obligación) y 14 (gancho
Röger, asideros, NOAH y mensajeros satelitales); el banco web pasa a 126 preguntas. En el examen de 50, la
pregunta 50 (vestimenta) se sustituye por una sobre el NOAH, con la misma letra, y la distribución lo recoge en
su racional. La línea de trazabilidad queda en `1.0-rc.2`, la versión actual del libro: al publicar la corrección
habrá que subirla. Pasan los guardianes del libro 08 y `make web-json`; los fallos de `make check` en 05, 06, 07
y 09 son de versión y vienen de antes.

| Fase | Commit en `examenes/` | Revisión prevista |
| --- | --- | --- |
| 7 | rama `correccion-08-dic26` | `examenes/lecciones/08-aeronave-leccion-02.md` (`:245-251`) y `examenes/oficial/08-aeronave-examen-50.md` (`:245-251`): corregir definición de carga última («que parte la estructura» → soportar ≥ 3 s, `CS 22.305`, `TEC-01`) |
| 7 | rama `correccion-08-dic26` | `examenes/lecciones/08-aeronave-leccion-04.md` (`:186-221`) y `examenes/oficial/08-aeronave-examen-50.md` (`:455-472`): corregir «lastre fijo» → lastre desmontable de centrado y masa máxima de partes no sustentadoras (`TEC-03`), y revisar `SAO.POL.100` (`NOR-01`) |
| 7 | rama `correccion-08-dic26` | `examenes/lecciones/08-aeronave-leccion-03.md`, `05.md`, `06.md`, `07.md`, `08.md`, `11.md`, `12.md`: revisar preguntas derivadas de post-it tras `PED-01`, `PED-02`, `TEC-04`, `NOR-02`, `NOR-04`, `COH-01`, `TEC-07`, `TEC-08` y `TEC-10` |
| 7 | rama `correccion-08-dic26` | `examenes/lecciones/08-aeronave-leccion-09.md` (`:104-128`) y `examenes/oficial/08-aeronave-examen-50.md` (`:1373-1400`): corregir CofA «vitalicio» (`21.A.181`) y requisitos de piloto-propietario (`ML.A.803`/Apéndice II, `NOR-03`) |
| 7 | rama `correccion-08-dic26` | `examenes/lecciones/08-aeronave-leccion-10.md` (`:73-79`) y `examenes/oficial/08-aeronave-examen-50.md` (`:1543`): corregir `300 m` sin AGL, *shock cooling* y reserva `30–45 min` (`COH-01`, `TEC-06`) |
| 7 | rama `correccion-08-dic26` | `examenes/lecciones/08-aeronave-leccion-13.md` (`:251`) y `examenes/oficial/08-aeronave-examen-50.md` (`:1918-1968`): corregir aritmética de `150 m` y secuencia de salto (`TEC-09`), y revisar `08-aeronave-leccion-14.md` tras añadir `8.14` (`SYL-01`) |

## Edición inglesa

**Estado:** `aplicado` en la **fase 6** (`b28783b`, con `origen-commit` al día). El V-n y la secuencia de
salto son las versiones inglesas de los libros 05 y 06; las láminas con `.corregir` llevan «IN REVIEW» y
*(FIX: …)*. Términos nuevos en `en/terminologia.yml` como `propuesta`; el lastre se nombra como en el 07
(*fixed*, *removable trim*, *expendable*). Los derivados ingleses de 05 y 06 y la bibliografía común van con
#89. Lo que había que hacer:

- **Libro 08 (`en/08-aircraft-general-knowledge/`):**
  - portar las fases 2 a 5 a `cap01`–`cap14` (incluyendo la nueva sección de `8.14 Emergency bail-out aid` en `cap14`), el apéndice del syllabus (`10 questions, 20 min, 75 %`), `glossary.qmd` (*ultimate load*, *flutter*, *removable ballast*, *pitot-static*, `LiFePO4`, *PCC*, *airbrakes*, `NOAH`, *Röger hook*) y `bibliography.qmd`, actualizando el `origen-commit` de cada fichero;
  - añadir las 21 citas `@fig-` y los 19 atributos `fig-alt` en inglés, marcar con `.corregir` (*IN REVIEW* / *FIX: …*) las figuras pendientes de sustitución y sincronizar `en/08-aircraft-general-knowledge/imagenes/`.
- **Mazos Anki ingleses (`tools/anki/mazos/en/08-aircraft-general-knowledge/`):**
  - sincronizar `cap02.yml`–`cap14.yml` manteniendo intactos todos los `id` (en particular `sin-arc-no-hay-seguro`, `arcos-del-anemometro-08`, *shock cooling*, CofA/`ML.A.803`, `150 m`, nuevas tarjetas de `8.14` y normalización `<sub>`/`°C`).
- **Derivados ingleses de otros libros y común:**
  - `en/05-principles-of-flight/`: *flutter* en `glossary.qmd` y comprobación de `05-cap05-diagrama-vn.png`;
  - `en/06-operational-procedures/`: *flutter* en `glossary.qmd` y coordinación de `cap08` (`150 m` / secuencia de salto);
  - `bibliography.qmd` común de los ocho libros ingleses (`Part-21`, `Reg. (UE) 2023/1770`, `CS-ETSO`).

## Figuras a corregir o revisar

Las figuras con errores graves se marcan en fase 2 con `.corregir`, «EN REVISIÓN» encima y
*(CORREGIR: …)* al final del pie (en inglés, «IN REVIEW» y *(FIX: …)*) hasta su sustitución; las
secundarias de `PED-03` se revisan y limpian en fase 3/7.

| Capítulo | Figura | Hallazgo | Acción prevista | Marcada en | Sustituida en |
| --- | --- | --- | --- | --- | --- |
| cap02 | `08-cap02-diagrama-vn.jpg` | TEC-02 | Sustituir (marcar `.corregir` en fase 2): diagrama V-n en español conforme a `CS 22.337` (`+5,3/−2,65` a `+4,0/−1,5`, `km/h`, ráfagas `±15 / ±7,5 m/s`) y mover a «Categorías de diseño» | — | `d9d36df` / `b28783b` (la del libro 05, por código) |
| cap03 | `08-cap03-mecanismo-tren.jpg` | TEC-02 | Sustituir o reubicar (marcar `.corregir` en fase 2): mover lámina de configuraciones a «Configuraciones del tren» corrigiendo `Patín de cola`, `Patín`, `Rueda de cola fusible` y tildes, o crear esquema de bloqueo sobrecentro | `d9d36df` / `b28783b` | |
| cap04 | `08-cap04-calculo-cg.jpg` | TEC-02 | Sustituir (marcar `.corregir` en fase 2): esquema de ubicación física de lastres y puntos de pesaje o tabla aritméticamente exacta en kg y cm con *datum*, MTOW y rango de CG | — | `d9d36df` / `b28783b` (tabla del texto) |
| cap05 | `08-cap05-8-5-3-2-flaps.png` | TEC-02 | Editar/sustituir (marcar `.corregir` en fase 2): dirigir las flechas de `ALERÓN` sólo a los alerones exteriores, rotular aerofrenos y ampliar pie | `d9d36df` / `b28783b` | |
| cap06 | `08-cap06-un-sistema-de-variometro-de-energia-tota.png` | TEC-02 | Sustituir (marcar `.corregir` en fase 2): redibujar vectorialmente con esfera simétrica limpia (`0, ±2, ±4, ±6, ±8, ±10 m/s` o `±5 m/s`), circuitos separados y rótulo de sonda TE ($p_s - q$) | `d9d36df` / `b28783b` | |
| cap08 | `08-cap08-documentos-bordo.jpg` | TEC-05 | Sustituir (marcar `.corregir` en fase 2): esquema limpio en dos columnas «A bordo (`SAO.GEN.155(a)` + `SFCL.045`)» vs. «En el aeródromo (`SAO.GEN.155(c)`)», separando `CofA` de `ARC` | `d9d36df` / `b28783b` | |
| cap12 | `08-cap12-sistema-electrico.jpg` | TEC-05 | Sustituir (marcar `.corregir` en fase 2): diagrama eléctrico vectorial sin cortocircuito (batería → fusible principal → maestro → bus → fusible individual → carga → masa), radio en banda aérea y flechas coherentes | `d9d36df` / `b28783b` | |
| cap13 | `08-cap13-secuencia-salto.jpg` | TEC-05 | Sustituir (marcar `.corregir` en fase 2): secuencia de 5 pasos alineada con Libro 06 `cap08` (cúpula, cinturones, salida limpia, separación, apertura con una sola campana) | — | `d9d36df` / `b28783b` (la lámina del libro 06) |
| cap14 | `08-cap14-1-11-2-equipos-de-emergencia-a-bordo.png` | TEC-05 | Sustituir (marcar `.corregir` en fase 2): reemplazar SPOT X por una baliza PLB `406 MHz` / ELT real (o añadir subapartado diferenciando Cospas-Sarsat `406 MHz` de rastreadores comerciales) | `d9d36df` / `b28783b` | |
| cap14 | `08-cap14-sistema-de-demanda-de-pulso-electronico.png` | TEC-05 | Sustituir (marcar `.corregir` en fase 2): reemplazar imagen IA corrupta por diagrama o fotografía limpia del EDS correctamente conectado | `d9d36df` / `b28783b` | |
| cap01 | `08-cap01-8-1-2-1-cabina-de-un-planeador.png` | PED-03 | Editar/limpiar: incorporar el anemómetro en la leyenda 1–17, corregir color verde del compensador (`1`) y código de colores de los mandos de cúpula (`3` y `16`) | `d9d36df` / `b28783b` | |
| cap06 | `08-cap06-8-6-4-2-anemometro.png` | PED-03 | Sustituir o limpiar: preferiblemente por un anemómetro analógico limpio tipo Winter con los arcos de `AMC 22.1545 Fig. 1` (o eliminar rótulo `60 fps` y sobrecarga digital) | `d9d36df` / `b28783b` | |
| cap06 | `08-cap06-4-2-ver-y-evitar.png` | PED-03 | Editar: sustituir la foto izquierda de cabina con diales IA corruptos conservando el esquema FLARM de la derecha | `d9d36df` / `b28783b` | |
| cap09 | `08-cap09-ciclo-mantenimiento.jpg` | PED-03 | Editar/sustituir: actualizar `CoA` → `CofA`, reflejar prórrogas `ML.A.902`, corregir flechas enfrentadas y quitar logotipo IA borroso | `d9d36df` / `b28783b` | |
| cap11 | `08-cap11-lastre-agua.jpg` | PED-03 | Editar/traducir: traducir cartelas (`Drain valve closed/open`) al español, explicar las dos palancas en el cuerpo y corregir el pie («Palancas/Mandos», sin doble espacio) | `d9d36df` (sólo ES) | |
| cap14 | `08-cap14-equipo-supervivencia.jpg` | PED-03 | Editar/sustituir: alinear elementos dibujados con `cap14:52-55` (añadir silbato y móvil/powerbank, corregir aspecto de PLB y armonizar botiquín) | `d9d36df` / `b28783b` | |

**Resto de figuras:** todas llevan cita `@fig-` y `fig-alt` en ES y EN, y los pies van sin punto final.
Las dos imágenes sin usar se retiraron (`d9d36df`). Las trece que siguen con `.corregir`, y la idea de
`08-cap06-panel-pitot.jpg`, tienen ficha en `08-aeronave-sistemas/prompts/` (fase 7). Las láminas que se
rehagan con texto necesitarán además su versión inglesa.

## Pasada de prosa del libro entero (diciembre de 2026)

Fase 5b, en la misma rama: una pasada por la redacción de cap01–14, el glosario y el apéndice, sin cambiar
datos, cifras ni criterios, con un commit por capítulo (`5439489`, `7a1b84c`, `e05d8d2`, `87ba6c8`, `a81ac93`,
`b457901`, `c8f15c3`, `d33f857`, `be0d361`, `0e73407`, `6379116`, `d46a05a`, `4d106da`, `31fab51`), otro para
glosario y apéndice (`76fe36e`) y un retoque final (`0f374aa`). La introducción no cambia.

- Las citas de artículo que quedaban en la prosa pasan a notas al pie; los párrafos que encadenaban
  condiciones legales se convierten en listas (pesaje de Part-SAO, instrumentos adicionales, prórroga del
  ARC, exclusiones del piloto-propietario y defectos aplazados).
- Comillas españolas, extranjerismos en cursiva, siglas en redonda, «planeador» donde decía «avión» y
  remisiones a los otros libros con el título de su portada.
- Tarjetas alineadas con el texto en `cap10` (mástil, espejo) y `cap11` («una sola ala»).

## Preguntas abiertas

Las tres están en #91 (L08), con las de los otros libros.

| Pregunta | A quién | Hallazgo | Respuesta |
| --- | --- | --- | --- |
| Procedimiento ante tren retráctil que no sale (`cap03:53,64`): redacción segura validada que priorice AFM, pestillo y $V_{LO}$, advierta contra aterrizar con tren semibloqueado (recogerlo por completo si no bloca abajo) y contemple la pérdida de freno de rueda sobre hierba | `FI(S)` | PED-01 | |
| Altura mínima y secuencia de abandono en paracaídas (`cap13:41-49`): formulación aritméticamente coherente y unificada entre Libro 06 `cap08` y Libro 08 `cap13` (5 pasos con separación libre de la estructura y distinción entre pérdida de despliegue `~50–90 m` y umbral mínimo crítico `~150 m AGL`) | `FI(S)` / `FE(S)` | TEC-09 | |
| Contenidos prácticos de `8.14 Emergency bail-out aid` (`cap14`): exposición práctica de las ayudas a la evacuación en la flota europea actual (gancho Röger, sistema neumático **NOAH**, mantenimiento/inspección de su botella y manejo del escape invertido en cabina) | `FI(S)` o técnico `Part-66 L1/L2` | SYL-01 | |
