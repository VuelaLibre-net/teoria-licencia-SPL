# Auditoría del libro 08: *Conocimientos Generales de la Aeronave, Estructura, Sistemas y Equipo de Emergencia*

**Libro:** 08. Conocimientos Generales de la Aeronave, Estructura, Sistemas y Equipo de Emergencia  
**Fuente:** `08-aeronave-sistemas/`: `cap01`…`cap14-*.qmd`, `index.qmd`, `licencia.qmd`, `dedicatoria.qmd`, `epigrafe.qmd`, `reconocimientos.qmd`, `introduccion.qmd`, `apendice-syllabus-oficial-easa---conocimientos-generales-de-la-aeronave.qmd`, `glosario.qmd`, `bibliografia.qmd`, `colofon.qmd`, `contracubierta.qmd`  
**Versión:** `1.0-rc.2` (`08-aeronave-sistemas/_quarto.yml:6`), más los cambios comunes registrados en `[En curso]` de `CHANGELOG-08.md` (nota de la marca `✓` en reconocimientos, ediciones y anexos OACI en bibliografía)  
**Estado editorial:** Candidato de versión (`make estados`)  
**Fecha:** 2026-12-11  
**Modalidad:** completa (pedagógica, editorial y de rigor técnico/normativo sobre todo el libro)  
**Base de comparación:** `main` en `67a95dd` (no existe informe de auditoría previo del libro 08 en `recursos/auditorias/`)  
**Verificación externa:** completa en las fuentes primarias europeas y manuales técnicos de referencia vigentes a 2026-12-11, comprobados en copia íntegra local en `recursos/fuentes/` y consultas web complementarias: Reglamento de Ejecución (UE) 2018/1976 (Part-SAO y Part-SFCL, consolidado a 2021-11-15), EASA *Easy Access Rules for Sailplanes* (ed. nov. 2022, con `AMC1 SFCL.130`, `AMC1 SFCL.135`, Part-SAO/SFCL y **CS-22** Amendment 3 / `ED Decision 2021/013/R`), Reglamento (UE) n.º 1321/2014 (Anexo V ter **Part-ML**, **Part-CAO** y **Part-66**, consolidado a 2026-08-07), Reglamento (UE) n.º 748/2012 (Anexo I **Part-21**, consolidado a 2026-08-07), Reglamento (CE) n.º 785/2004 (seguros, consolidado a 2020-07-30), Reglamento de Ejecución (UE) 2023/1770 (equipos 8,33 kHz y vigilancia Modo S), Reglamento de Ejecución (UE) n.º 923/2012 (SERA, consolidado a 2025-05-01), EASA `CS-ETSO` (`ETSO-C23`), EASA `SIB 2012-04`, EASA `EAD 2017-0167-E`, FAA *Glider Flying Handbook* (`FAA-H-8083-13B`, 2024) y FAA *Pilot's Handbook of Aeronautical Knowledge* (`FAA-H-8083-25C`, 2023). Quedan tres cuestiones operacionales/técnicas prácticas (procedimiento ante tren retráctil atascado en `cap03`, altura mínima de decisión de salto en paracaídas alineada con Libro 06 en `cap13` y detalle de dispositivos de ayuda a la evacuación en `cap14`) señaladas para validación de `FI(S)` / `FE(S)` o técnico de mantenimiento `Part-66 L1/L2`.

**Derivados revisados:**
- mazos Anki `tools/anki/mazos/08-aeronave-sistemas/cap01.yml`…`cap14.yml` (**81 tarjetas vivas**);
- inspección visual directa de las **24 imágenes** de `08-aeronave-sistemas/imagenes/` (22 insertadas en `.qmd` y 2 huérfanas en disco);
- `08-aeronave-sistemas/index.typ` (verificación de maqueta Typst/PDF, bloques `arco-*`, referencias cruzadas, tablas y figuras);
- edición inglesa `en/08-aircraft-general-knowledge/` (rastreada como derivado de propagación, no auditada como traducción);
- banco de examen local (`examenes/lecciones/08-aeronave-leccion-01.md`…`14.md` y `examenes/oficial/08-aeronave-examen-50.md`) y remisiones cruzadas en los 9 libros de la colección (`01`…`09`).

---

## Resumen ejecutivo

El libro 08 (*Conocimientos Generales de la Aeronave, Estructura, Sistemas y Equipo de Emergencia*) destaca por su claridad expositiva y su fuerte orientación a la inspección prevuelo y la seguridad real en cabina. Sobresale el **capítulo 1** (reformado en la `0.9.6`), cuyo rigor en composites, gelcoat frente a poliuretano, larguero, cúpula y ganchos Tost —con `fig-alt` y total coherencia con glosario y Anki— constituye el estándar de referencia para el resto del volumen. También son aciertos claros la incorporación del código de colores normativo (`CS 22.780`, `cap05`), los requisitos de retención de la batería (`CS 22.561(b)(1)/(d)`, `cap12`), la distinción entre documentación a bordo y en el aeródromo (`SAO.GEN.155`, `cap08`), la corrección del suelo del MIP (`ML.A.302`, `cap09`), la exactitud de todas las remisiones salientes a otros libros de la colección y una maqueta Typst limpia (`index.typ` sin referencias sin resolver y con los cuatro preliminares comunes idénticos byte a byte al libro 01).

Sin embargo, el libro muestra una marcada asimetría de madurez entre capítulos: frente a un `cap01` muy pulido, los capítulos 2–14 acumulan **15 hallazgos de severidad alta** confirmados en fuentes primarias y por inspección visual directa (sin ningún bloqueante por orden ilegal o imposibilidad mortal directa, aunque `cap14` queda **`no apto todavía`** por omisión íntegra de su propio epígrafe del syllabus):

- **Cobertura del syllabus (2 altas confirmadas):**
  1. **Ausencia total del epígrafe `8.14 Emergency bail-out aid` (`SYL-01`, `cap14`):** el capítulo lleva el título del epígrafe oficial, pero trata exclusivamente ELT/PLB, oxígeno y kit de supervivencia (`SAO.IDE.115/120/125`, `SAO.OP.150`), sin mencionar ni una sola ayuda a la evacuación de emergencia (`CS 22.807` y `AMC 22.807(a)`: sistemas de eyección de cúpula, gancho Röger, sistema neumático **NOAH**, asideros de `200 daN`, escape en posición invertida / hacha de cabina o paracaídas total BRS).
  2. **Lagunas sustantivas en `8.2`, `8.3`, `8.6` y `8.10` (`SYL-02`):** faltan los 5 esfuerzos estructurales básicos, cargas de ráfaga y límites con aerofrenos (`CS 22.345`) en `cap02`; ruedas, neumáticos, marca de deslizamiento y aviso/bloqueo del tren (`CS 22.729`) en `cap03`; principio físico del trío pitot-estática, radio `8,33 kHz` (`Reg. 2023/1770`), transpondedor Modo S/TMZ (`SAO.IDE.135`), limitaciones críticas de FLARM y brújula (`CS 22.1327/1547`) en `cap06`; y atribuciones de licencia (`SFCL.150/155`), puesta en bandera en TMG, interfaz célula-motor, refrigeración, lubricación y mezcla en `cap10`.
- **Rigor técnico y figuras graves (9 altas confirmadas):**
  3. **Carga última (`CS 22.305`) y contradicción de *flutter* en glosario (`TEC-01`, `cap02`, `glosario`):** define *ultimate load* como «la que parte la estructura», cuando `CS 22.305(b)` exige soportarla **sin fallar al menos 3 segundos**; y `glosario.qmd:72` (también en Libros 05 y 06) restringe el *flutter* a «al superar la V~NE~», contradiciendo `cap02:64`.
  4. **Cinco figuras de `cap02`–`cap06` con errores graves (`TEC-02`):** `08-cap02-diagrama-vn.jpg` en inglés/imperial (`mph`/`fps`), contradictorio con `CS 22.337` y con etiquetas desplazadas (`V_G = 154 MPH` en `~167`, `3.55` en `+5,6 g`); `08-cap03-mecanismo-tren.jpg` no muestra ningún mecanismo retráctil, rotula un patín metálico como `Rueda de cola` y usa `Rueda de cola desprendible`; `08-cap04-calculo-cg.jpg` presenta momentos aritméticamente incompatibles con sus entradas métricas (`303,5 × 238,0 = 72.233,0 ≠ 72.220,9`); `08-cap05-8-5-3-2-flaps.png` apunta una flecha de `ALERÓN` al flap; y `08-cap06-un-sistema-de-variometro-de-energia-tota.png` tiene la esfera numérica corrupta (`2` en lugar de `0`, `-4, 4, 6, 8, 10`).
  5. **Masa máxima de partes no sustentadoras y «lastre fijo» (`TEC-03`, `cap04`):** equipara «masa máxima sin agua» con *Maximum mass of non-lifting parts* (que excluye **las alas**, no sólo el agua) y llama «lastre fijo» a las placas desmontables de cabina (`CS 22.29(a)(1)(i)` vs. `CS 22.31(c)`).
  6. **Bloqueos pitot-estática (`TEC-04`, `cap06`):** simplifica a «anemómetro a cero / te quedas ciego», sin explicar el comportamiento real en vuelo (Pitot sin drenaje como altímetro; estática bloqueada con altímetro congelado, vario a cero y anemómetro leyendo **de más** al descender).
  7. **Cuatro figuras de `cap08`–`cap14` con fallos técnicos o de seguridad (`TEC-05`):** `08-cap08-documentos-bordo.jpg` rotula `ARC — CERTIFICADO DE AERONAVEGABILIDAD` y mezcla a bordo/aeródromo; `08-cap12-sistema-electrico.jpg` dibuja un **cortocircuito directo** del bus positivo a masa en los tres instrumentos, radio en `170.00/152.00` y flechas invertidas; `08-cap13-secuencia-salto.jpg` omite soltar cinturones y dibuja **dos campanas abiertas a la vez**; y `cap14` ilustra ELT/PLB `406 MHz` con un mensajero comercial **SPOT X** y el EDS con una imagen IA de rótulos corruptos y manguera mal conectada.
  8. **Planta motriz en `cap10` (`TEC-06`):** *shock cooling* mal definido y con consejo invertido («o planeando con el motor fuera unos minutos»), `300 m` sin **AGL**, reserva de `30–45 min` mal generalizada a sustentadores/FES (imposible frente a su autonomía total), omisión de `SAO.OP.125/145`, AVGAS `UL91`, caída de **MAP** en hélice de velocidad constante y tarjeta Anki «Drenarlo».
  9. **Lastre con agua en `cap11` (`TEC-07`):** error aerodinámico («vuela más rápido perdiendo menos altura») y afirmación falsa contra `CS 22.473(a)` («no está diseñado para encajar las cargas de impacto de una toma con los tanques llenos»).
  10. **Baterías en `cap12` (`TEC-08`):** atribución errónea de `SAO.OP.145` (propulsión) a aviónica en vuelo en nubes, riesgo de incendio mal atribuido al `LiFePO4` (frente a `Li-ion/LiPo` de propulsión FES) y omisión de voltajes, trampa de la curva plana + corte súbito del BMS, prohibición de carga `< 0 °C` y sulfatación.
  11. **Paracaídas en `cap13` (`TEC-09`):** aritmética incoherente en `150 m` (`100 m` abandono + `50–90 m` apertura = `150–190 m`, margen `0` a `−40 m`), secuencia discordante con `cap01` y `06-cap08`, y omisión del marco normativo (Part-SAO no impone obligación general, `ETSO-C23`), línea estática (`CS 22.595`/`1561`) e inspección prevuelo.
- **Rigor normativo y coherencia interna (4 altas confirmadas):**
  12. **`SAO.POL.100` omitido en pesaje (`NOR-01`, `cap04`):** presenta el repesaje como práctica de algunos programas en lugar de obligación vinculante de `SAO.POL.100` (con CRS según `GM1 POL.100(b)`).
  13. **`CS 22.1545` y `SAO.IDE.105`/`110` en `cap06` (`NOR-02`):** omite «mínima» (*lowest*) en el triángulo amarillo, omite el arco blanco en Anki, omite el primer supuesto de `SAO.IDE.105(b)`, atribuye luces nocturnas a `SAO.IDE.105` en vez de `SAO.IDE.110` y omite la luz portátil (`SAO.IDE.110(e)`).
  14. **CofA (`21.A.181`) y mantenimiento del piloto-propietario (`ML.A.803` y Apéndice II) en `cap09` (`NOR-03`):** confunde CofA con Certificado de Tipo («certifica que el modelo es apto»), dice «suele ser vitalicio», confunde Apéndice II (9 exclusiones) con `AMC1` (ejemplos), excluye falsamente a socios designados de aeroclubes sin ánimo de lucro (`ML.A.803(a)(2)(ii)`) y omite exclusión `DEC`, requisitos del CRS y plazo de 30 días.
  15. **Fugas de contenido nuevo a post-it/Anki y tarjeta Anki desactualizada (`COH-01`, `cap07`–`cap10`):** `cap08.yml:37-40` sigue diciendo `"**No cubre nada.**"` (ya corregido en `cap08:74` en v0.9.7), y los resúmenes/Anki de `cap07`, `cap09` y `cap10` introducen bloques enteros de seguridad ausentes del cuerpo (carga suelta, inspección diaria, reporte de defectos, `300 m`, *shock cooling*, espejo).

A ello se suman **7 hallazgos medios** (precisiones normativas en `CS 22.780`, PCC/`SIB 2012-04`, `SAO.GEN.155`/`160` y `Part-ML`; imprecisiones técnicas en Schempp-Hirth, cintado, `cap11` y `CS 22.1365`; procedimiento ante tren atascado pendiente de `FI(S)`; otras fugas cuerpo–post-it en `cap03`–`cap06`; defectos visuales en 6 figuras secundarias; 21 de 22 figuras huérfanas sin `@fig-` más 2 imágenes sobrantes en disco y subíndices planos en Anki; y formato de examen ausente del apéndice más propagación a exámenes/inglés) y **1 hallazgo bajo** (`ED-01`).

| Dimensión | Veredicto | Motivo breve |
| --- | --- | --- |
| Calidad pedagógica | **requiere correcciones** *(incompleta en `PED-01`)* | Muy buena voz práctica y excelente `cap01`, pero fugas graves de contenido nuevo a post-it/Anki (`COH-01`, `PED-02`), 9 figuras con errores graves (`TEC-02`, `TEC-05`), 21/22 figuras sin citar (`COH-02`) y modelos físicos imprecisos en `cap06`, `cap10`, `cap11` y `cap12`. |
| Calidad editorial | **requiere correcciones** | Maqueta Typst (`index.typ`) sin errores técnicos ni referencias rotas y preliminares comunes idénticos al libro 01; sin embargo, 21/22 figuras son huérfanas, sólo 3/22 tienen `fig-alt`, hay 2 imágenes abandonadas en disco y múltiples figuras IA con texto corrupto o en inglés. |
| Fiabilidad técnica y normativa | **requiere correcciones** *(verificación normativa completa; 3 puntos para `FI(S)` / técnico `L1/L2`)* | Errores confirmados en `CS 22.305`, `CS 22.29`/`31`, `CS 22.473`, `CS 22.1545`, `SAO.POL.100`, `SAO.IDE.105`/`110`, `SAO.OP.120`/`125`/`145`, `21.A.181`, `ML.A.803`/Apéndice II, bloqueos pitot-estática, *shock cooling*, química `LiFePO4`, aritmética de `150 m` y 9 figuras defectuosas. |
| Cobertura del syllabus | **requiere correcciones** | Los 14 capítulos reflejan 1 a 1 los 14 epígrafes de `AMC1 SFCL.130`, pero `8.14` (*Emergency bail-out aid*) está **ausente** en `cap14` (`SYL-01`) y `8.2`, `8.3`, `8.6`, `8.10` y `8.13` presentan lagunas sustantivas (`SYL-02`, `TEC-09`). |
| Coherencia y derivados | **requiere correcciones** | Tarjeta Anki viva de `cap08` desactualizada («No cubre nada»), arco blanco ausente en `cap06.yml`, contradicción de *flutter* en glosario (propagada a Libros 05 y 06), discordancia `cap13` vs. Libro 06 `cap08`, fugas cuerpo→post-it en 6 capítulos y propagación confirmada a `examenes/` y `en/08-aircraft-general-knowledge/`. |

**Recomendación editorial:** **`apto con correcciones`** *(con `cap14` en estado **`no apto todavía`** hasta incorporar el contenido de `8.14 Emergency bail-out aid`)*. La estructura de 14 capítulos y el enfoque práctico del libro son una base muy sólida —como demuestra `cap01` tras su reforma—, pero las 15 incidencias altas (en particular la redacción de `8.14`, la sustitución/retirada provisional de las figuras con errores graves y las correcciones normativas y técnicas confirmadas) deben resolverse antes de publicar la versión `1.0`.

### Veredicto por capítulo

| Cap. | Título | Peor hallazgo | Recomendación |
| --- | --- | --- | --- |
| 01 | Estructura (*airframe*) | media (`PED-03`, `COH-02`); baja (`ED-01`) | apto con mejoras |
| 02 | Diseño de sistemas, cargas y tensiones | alta (`TEC-01`, `TEC-02`, `SYL-02`); media (`COH-02`); baja (`ED-01`) | apto con correcciones |
| 03 | Tren de aterrizaje, ruedas, neumáticos y frenos | alta (`TEC-02`, `SYL-02`); media (`PED-01`, `PED-02`, `COH-02`); baja (`ED-01`) | apto con correcciones |
| 04 | Masa y centro de gravedad | alta (`TEC-02`, `TEC-03`, `NOR-01`); media (`PED-02`, `COH-02`); baja (`ED-01`) | apto con correcciones |
| 05 | Mandos de vuelo | alta (`TEC-02`); media (`NOR-04`, `TEC-10`, `PED-02`, `COH-02`); baja (`ED-01`) | apto con correcciones |
| 06 | Instrumentos | alta (`TEC-02`, `TEC-04`, `NOR-02`, `SYL-02`); media (`PED-02`, `PED-03`, `COH-02`); baja (`ED-01`) | apto con correcciones |
| 07 | Montaje de la aeronave, conexión de superficies de control | alta (`COH-01`); media (`NOR-04`, `TEC-10`, `PED-02`); baja (`ED-01`) | apto con correcciones |
| 08 | Manuales y documentos | alta (`TEC-05`, `COH-01`); media (`NOR-04`, `COH-02`); baja (`ED-01`) | apto con correcciones |
| 09 | Aeronavegabilidad y mantenimiento | alta (`NOR-03`, `COH-01`); media (`NOR-04`, `PED-03`, `COH-02`); baja (`ED-01`) | apto con correcciones |
| 10 | Estructura, motores y hélices | alta (`COH-01`, `TEC-06`, `SYL-02`); media (`COH-02`); baja (`ED-01`) | apto con correcciones |
| 11 | Sistemas de lastre con agua (*water ballast systems*) | alta (`TEC-07`); media (`TEC-10`, `PED-03`, `COH-02`); baja (`ED-01`) | apto con correcciones |
| 12 | Baterías (rendimiento y limitaciones operativas) | alta (`TEC-05`, `TEC-08`); media (`TEC-10`, `COH-02`); baja (`ED-01`) | apto con correcciones |
| 13 | Paracaídas de emergencia | alta (`TEC-05`, `TEC-09`); media (`COH-02`); baja (`ED-01`) | apto con correcciones |
| 14 | Equipo de evacuación de emergencia (*emergency bail-out aid*) | alta (`SYL-01`, `TEC-05`); media (`PED-03`, `COH-02`); baja (`ED-01`) | **no apto todavía** |
| — | Introducción | media (`COH-02`: contradice `introduccion:44` sobre citas de figuras) | apto |
| — | Apéndice (Syllabus oficial EASA) | media (`SYL-03`: falta formato de examen `10 preg., 20 min`); baja (`ED-01`) | apto con mejoras |
| — | Glosario | alta (`TEC-01`: *carga última* y *flutter*; `TEC-03`: *lastre fijo*; `TEC-04`: *pitot-estática*; `TEC-08`: `LiFePO4`); media (`NOR-04`: *PCC*; `TEC-10`: *aerofrenos*) | apto con correcciones |
| — | Bibliografía | baja (`ED-01`: añadir Reg. 748/2012, Reg. 2023/1770 y CS-ETSO) | apto con mejoras |
| — | Preliminares comunes y epígrafe | — | apto |

---

## Hallazgos

Los hallazgos se ordenan por severidad y, dentro de ella, por orden de aparición en el libro. Los ajustes menores de accesibilidad, ortotipografía y bibliografía se agrupan en `ED-01`.

### Bloqueante

Ninguno. *(La ausencia íntegra del contenido de `8.14 Emergency bail-out aid` en `cap14` se clasifica en `SYL-01` como **alta** conforme a la rúbrica, pero impide dar por apto ese capítulo mientras no se redacte.)*

---

### Alta

#### [TEC-01] Definición errónea de carga última (*ultimate load*, `CS 22.305`) y contradicción sobre el *flutter* en el glosario

**Categoría:** técnica  
**Dimensiones afectadas:** técnica, normativa, coherencia  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `08-aeronave-sistemas/cap02-diseno-de-sistemas-cargas-y-tensiones.qmd:48,73`; `08-aeronave-sistemas/glosario.qmd:23-24,71-72`; `tools/anki/mazos/08-aeronave-sistemas/cap02.yml:24-29`

> `cap02:48`: 2. **Carga de rotura (ultimate load)**: el valor al que la estructura falla de forma catastrófica. Por norma general se aplica un factor de seguridad de 1,5, así que un planeador con carga límite de 5,3g tendría una carga de rotura teórica de unos 8,0g.  
> `cap02:73`: la de rotura es la que parte la estructura (1,5 veces la límite, CS 22.303).  
> `glosario.qmd:72`: Fenómeno físico de oscilaciones aeroelásticas autoexcitadas e inestables que afectan a las superficies sustentadoras o de control del planeador al superar la V~NE~, pudiendo destruir la estructura en segundos...

**Problema:**
1. **Carga última (`CS 22.305(b)`):** El capítulo, el glosario y Anki definen la carga última (*ultimate load*) como el esfuerzo al que la estructura falla o se parte. En certificación EASA CS-22, la carga última ($1{,}5 \times$ carga límite, `CS 22.303`) es la carga que la estructura **debe soportar sin fallar durante al menos 3 segundos** (permitiendo deformación permanente por encima de la carga límite). El fallo ocurre al **superarla**, no al alcanzarla. Además, alterna «carga de rotura» y «carga última» y redondea $5{,}3 \times 1{,}5 = 7{,}95\text{ g}$ directamente a `8,0g` sin mostrar el valor exacto.
2. **Contradicción sobre el *flutter*:** `cap02:64` y `cap02.yml:46-52` enseñan acertadamente que el *flutter* puede aparecer **incluso por debajo de la $V_{NE}$** si existen holguras en los mandos, masas de equilibrado alteradas tras una reparación o agua en las superficies; sin embargo, `glosario.qmd:72` (y sus copias idénticas en Libros 05 y 06) restringe su aparición a «al superar la V~NE~».

**Impacto:** El alumno aprende un modelo erróneo del ensayo de certificación `CS 22.305` (preguntado habitualmente en examen) y recibe en el glosario una falsa sensación de seguridad por debajo de la $V_{NE}$.

**Evidencia:** EASA *Easy Access Rules for Sailplanes* (nov. 2022, `recursos/fuentes/easa/easa-easy-access-rules-sailplanes-2022-11.pdf`), `CS 22.303` y `CS 22.305(a)–(b)` (p. 189: *«The structure must be able to support ultimate loads without failure for at least three seconds»*) y `CS 22.629` (*Flutter*). Contraste interno con `05-principios-vuelo/glosario.qmd:69` y `06-procedimientos-operativos/glosario.qmd:51`. Consulta: `2026-12-11`.

**Propuesta:**
- En `cap02:48,73`, `glosario.qmd:23-24` y `cap02.yml:24-29`, unificar el término en **carga última (*ultimate load*)** y redactar: *«la carga límite multiplicada por el factor de seguridad de 1,5 (CS 22.303): la estructura debe soportarla sin fallar al menos 3 segundos, aunque puede sufrir deformación permanente (CS 22.305). Superarla conlleva riesgo de fallo catastrófico. Con límite de +5,3 g, la carga última es +7,95 g (≈ +8,0 g).»*
- En `glosario.qmd:72` (y en los glosarios de Libros 05 y 06), sustituir *«al superar la V~NE~»* por *«a velocidades aerodinámicas verdaderas (TAS) elevadas —habitualmente por encima de la V~NE~, pero también por debajo si existen holguras en los mandos, desequilibrios de masa tras una reparación o agua en las superficies—»*.

**Derivados afectados:** resumen (`cap02:73`), glosario (`glosario.qmd:23-24,72`), Anki (`cap02.yml:24-29`), otros libros (`05-principios-vuelo/glosario.qmd:69`, `06-procedimientos-operativos/glosario.qmd:51`), banco de examen local (`examenes/lecciones/08-aeronave-leccion-02.md:245-251`, `examenes/oficial/08-aeronave-examen-50.md:245-251`), edición inglesa (`en/08-aircraft-general-knowledge/cap02` y `glossary.qmd`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-08.md` (y `CHANGELOG-05.md` / `CHANGELOG-06.md` por el glosario).

---

#### [TEC-02] Cinco figuras de `cap02`–`cap06` con errores técnicos graves, idioma extranjero o contradicción con el texto

**Categoría:** técnica  
**Dimensiones afectadas:** técnica, pedagogía, coherencia  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `cap02:66`, `cap03:55`, `cap04:43`, `cap05:46`, `cap06:77` (`08-cap02-diagrama-vn.jpg`, `08-cap03-mecanismo-tren.jpg`, `08-cap04-calculo-cg.jpg`, `08-cap05-8-5-3-2-flaps.png`, `08-cap06-un-sistema-de-variometro-de-energia-tota.png`)

> `cap02:66`: `![El diagrama V-n o envolvente de vuelo](imagenes/08-cap02-diagrama-vn.jpg){#fig-08-cap02-diagrama-vn}`  
> `cap03:55`: `![Mecanismo típico de un tren de aterrizaje retráctil manual](imagenes/08-cap03-mecanismo-tren.jpg){#fig-08-cap03-mecanismo-tren}`  
> `cap04:43`: `![Ejemplo de cálculo de peso y centrado](imagenes/08-cap04-calculo-cg.jpg){#fig-08-cap04-calculo-cg}`  
> `cap05:46`: `![Flaps](imagenes/08-cap05-8-5-3-2-flaps.png){#fig-08-cap05-8-5-3-2-flaps}`  
> `cap06:77`: `![Un sistema de variómetro de energía total](imagenes/08-cap06-un-sistema-de-variometro-de-energia-tota.png){#fig-08-cap06-un-sistema-de-variometro-de-energia-tota}`

**Problema:** La inspección visual directa confirma errores graves en cinco ilustraciones centrales de la primera mitad del libro:
1. **`08-cap02-diagrama-vn.jpg` (`cap02:66`):** Reproducción literal en **inglés y unidades imperiales** (`mph`, `fps`, `L.F.`) de `FAA-H-8083-13B` Fig. 5-17 (`SGS 1-35 High Performance Class`). Contradice directamente `cap02:34` y `CS 22.337` (muestra `+5,33/−2,67` sin estrecharse hacia `+4,0/−1,5` en $V_D$, y ráfagas de `24 fps ≈ 7,3 m/s` en vez de `±15 / ±7,5 m/s` de `CS 22.333/341`), y arrastra dos errores gráficos internos: `V_G = 154 MPH` está dibujada en `~167 mph`, y `Cond 3 Pos. Gust L.F. = 3.55` está trazado a **`+5,6 g`**.
2. **`08-cap03-mecanismo-tren.jpg` (`cap03:55`):** No muestra ningún «mecanismo de tren retráctil», sino la lámina de configuraciones externas de tres planeadores (`FAA-H-8083-13B` Fig. 2-12), insertada además bajo «Mantenimiento y emergencias». En la foto superior rotula un **patín metálico** como `Rueda de cola`, en la inferior traduce *breakaway tailwheel* como **`Rueda de cola desprendible`** (confundible con el carro de cola *tail dolly*), y omite tildes (`Patin`, `Patin de punta de ala`).
3. **`08-cap04-calculo-cg.jpg` (`cap04:43`):** Tabla traducida de `FAA-H-8083-13B` Fig. 5-19 convirtiendo cada columna por separado desde `lb` e `in`, lo que rompe la aritmética visible: $303{,}5 \times 238{,}0 = \mathbf{72.233{,}0}$ (publica `+72.220,9`, error de `−12,1 kg·cm`); $81{,}6 \times 111{,}3 = \mathbf{9.082{,}08}$ (publica `+9.083,4`); suma real **+97.667,22** frente a `+97.656,4`. Además omite *datum*, MTOW y rango de CG (el alumno no puede verificar si `+207,2 cm` es legal), y «Piloto asiento delantero» pisa el borde vertical.
4. **`08-cap05-8-5-3-2-flaps.png` (`cap05:46`):** La etiqueta `ALERÓN` despliega dos flechas: una señala el alerón exterior, pero la segunda apunta directamente al extremo exterior de la superficie azul oscura rotulada `FLAPS` (confundiendo la frontera física entre alerones y flaps). Además los aerofrenos dibujados no llevan rótulo y el pie sólo dice «Flaps».
5. **`08-cap06-un-sistema-de-variometro-de-energia-tota.png` (`cap06:77`):** La esfera ampliada del variómetro está gravemente corrupta por artefactos de IA/vectorización: marca `2` en vez de `0` a las 9 en punto, la escala superior verde lee `2 m/s, 4, 6, 8, 0` (falta el `1` de `10`), la inferior roja salta de `2` a `-4, 4, 6, 8, 10`, y el subdial derecho tiene números ilegibles. Además, el rótulo dice *«Sonda de energía total que regula la presión en la toma estática del variómetro»*, cuando la sonda TE (tubo Braunschweig) **sustituye** la toma estática suministrando presión compensada $p_{\text{TE}} = p_s - q$.

**Impacto:** El alumno recibe información visual falsa, contradictoria con el texto o aritméticamente irreproducible en cinco conceptos básicos del temario (`V-n`, tren retráctil, centrado, flaps/alerones y variómetro TE).

**Evidencia:** Inspección visual directa de los cinco ficheros de imagen; `FAA-H-8083-13B` (2024, Figs. 2-12, 4-18 a 4-23, 5-17 y 5-19, `recursos/fuentes/faa/faa-h-8083-13b-glider-flying-handbook-2024.pdf`); `CS 22.333`, `CS 22.337` y `CS 22.341` (`recursos/fuentes/easa/easa-easy-access-rules-sailplanes-2022-11.pdf`, pp. 193–194). Consulta: `2026-12-11`.

**Propuesta:** Rehacer las cinco figuras (y retirarlas provisionalmente comentadas o advertir en el pie mientras se sustituyen):
- `08-cap02-diagrama-vn.jpg`: diagrama V-n en español conforme a **CS 22.337** (Cat. U `+5,3/−2,65` en $V_A$ estrechándose a `+4,0/−1,5` en $V_D$, velocidades en `km/h`, ráfagas `±15 / ±7,5 m/s`), movido a «Categorías de diseño».
- `08-cap03-mecanismo-tren.jpg`: mover a «Configuraciones del tren», corregir rótulos (`Patín de cola`, `Patín`, `Rueda de cola fusible`) y pie, o crear esquema propio del mecanismo de bloqueo sobrecentro.
- `08-cap04-calculo-cg.jpg`: sustituir por un esquema de ubicación física de lastres y puntos de pesaje (coherente con `cap04:46`) o por una tabla exacta en kg y cm con *datum* y límites del AFM.
- `08-cap05-8-5-3-2-flaps.png`: redirigir las flechas de `ALERÓN` exclusivamente a los alerones exteriores, rotular los aerofrenos y ampliar el pie.
- `08-cap06-un-sistema-de-variometro-de-energia-tota.png`: redibujar vectorialmente con escala simétrica `0, ±2, ±4, ±6, ±8, ±10 m/s` (o `±5 m/s`), circuitos Pitot/Estática/TE separados y rótulo corregido ($p_s - q$).

**Derivados afectados:** las cinco imágenes, edición inglesa (`en/08-aircraft-general-knowledge/imagenes/` y `cap02`–`cap06`), y `05-principios-vuelo/imagenes/05-cap05-diagrama-vn.png` si comparte fuente.

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-08.md`.

---

#### [TEC-03] Equiparación errónea entre «masa máxima sin agua» y «masa máxima de las partes que no sustentan», y uso impropio de «lastre fijo»

**Categoría:** técnica  
**Dimensiones afectadas:** técnica, normativa, coherencia  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `08-aeronave-sistemas/cap04-masa-y-centro-de-gravedad.qmd:20,52,54`; `08-aeronave-sistemas/glosario.qmd:87`; `tools/anki/mazos/08-aeronave-sistemas/cap04.yml:12-17,38-43`

> `cap04:20`: Conviene distinguir la masa máxima total de la masa máxima sin agua: el agua va en las alas y no castiga la unión de la raíz del ala con el fuselaje igual que lo hace el peso en la cabina. En la documentación de certificación CS-22, este concepto aparece como **masa máxima de las partes que no sustentan** (*Maximum weight of non-lifting parts*).  
> `cap04:54`: * **Lastre fijo**: placas de plomo en el morro para corregir un CG atrasado (piloto ligero). Si no llegas al peso mínimo de la placa de limitaciones, lastre obligatorio.

**Problema:**
1. **Partes no sustentadoras vs. masa sin agua (`cap04:20`):** La *masa máxima sin agua* incluye las **alas** (masa total seca del planeador). La **masa máxima de las partes que no sustentan** (*Maximum mass of non-lifting parts*) excluye **las alas** (comprende únicamente fuselaje, cola, ocupantes, paracaídas, equipaje y lastre de cabina/cola; p. ej., en un LS8-s: `MTOW = 525 kg`, masa seca total `~370 kg`, pero masa máxima de partes no sustentadoras `255–263 kg`). Confundirlas conduce a errores graves al leer un TCDS o AFM.
2. **«Lastre fijo» vs. lastre desmontable (`cap04:54`, `glosario.qmd:87`, `cap04.yml:38-43`):** En **`CS 22.29(a)(1)(i)`** y **`CS 22.31(a)`**, el **lastre fijo** (*fixed ballast*) es el instalado de forma permanente para corregir un desequilibrio de fábrica y forma parte de la **masa en vacío** del planeador. Las placas de plomo que se ponen o quitan según el peso del piloto son **lastre desmontable de centrado** (*removable ballast*, `CS 22.31(c)` y `CS 22.1557(g)`), parte de la carga útil de cabina y **no** de la masa en vacío. Además, `cap04:35` omite que todo lastre de morro/cabina debe ir fijado mecánicamente en anclajes aprobados.

**Impacto:** El alumno malinterpreta dos límites clave de la hoja de centrado y del AFM (masa de partes no sustentadoras y si las pesas de piloto se suman aparte de la masa en vacío).

**Evidencia:** EASA *Easy Access Rules for Sailplanes* (`recursos/fuentes/easa/easa-easy-access-rules-sailplanes-2022-11.pdf`), `CS 22.29(a)(1)(i)` (p. 169: *«The empty weight and corresponding c.g. must be determined by weighing the sailplane: (1) with: (i) fixed ballast»*), `CS 22.31(a)` y `(c)` (p. 169) y `CS 22.1557(g)` (p. 272: *«Removable ballast»*); `FAA-H-8083-13B` (2024, cap. 5, p. 5-17, *Removable trim ballast weights*); TCDS/AFM de veleros CS-22 (LS8-s, AS 33 Me, Arcus M). Consulta: `2026-12-11`.

**Propuesta:**
- En `cap04:20`, separar ambos conceptos: explicar que la **masa máxima de las partes que no sustentan** abarca todo excepto las alas (fuselaje, cola, ocupantes y carga de cabina/cola), ya que el peso de las alas y de su agua alivia la flexión en el encastre, y que por esa razón el AFM distingue entre MTOW, masa máxima sin agua y masa máxima de partes no sustentadoras.
- En `cap04:35,54`, `glosario.qmd:87` y `cap04.yml:38-43`, sustituir «lastre fijo» referido a las pesas de piloto por **lastre desmontable de centrado** (fijado mecánicamente en anclajes aprobados), aclarando que el *lastre fijo* permanente forma parte de la masa en vacío (`CS 22.29`).

**Derivados afectados:** resumen (`cap04:52,54`), glosario (`glosario.qmd:87`), Anki (`cap04.yml:12-17,38-43`), banco de examen local (`examenes/lecciones/08-aeronave-leccion-04.md:186-221`, `examenes/oficial/08-aeronave-examen-50.md:455-472`), edición inglesa (`en/08-aircraft-general-knowledge/cap04` y `glossary.qmd`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-08.md`.

---

#### [NOR-01] Omisión del régimen vinculante de pesaje y repesaje (`SAO.POL.100`) y de la verificación del PIC (`SAO.GEN.130(d)(4)`)

**Categoría:** normativa  
**Dimensiones afectadas:** normativa, técnica, syllabus  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `08-aeronave-sistemas/cap04-masa-y-centro-de-gravedad.qmd:30,41,56`; `tools/anki/mazos/08-aeronave-sistemas/cap04.yml:28-36,51-58`

> `cap04:41`: Determinar ese peso en vacío y su CG mediante pesaje es un requisito de certificación (CS 22.29). El procedimiento y la periodicidad del repesaje los fija el manual de mantenimiento del fabricante y el programa de mantenimiento de la aeronave: no hay un plazo universal, aunque muchos programas lo exigen tras reparaciones estructurales, repintados o cambios de equipo.

**Problema:** Presenta el repesaje tras modificaciones o reparaciones como una costumbre de «muchos programas», omitiendo el mandato legal vinculante en toda la Unión Europea:
1. **`SAO.POL.100(a)–(b)`** (Reglamento de Ejecución (UE) 2018/1976): exige un **pesaje real antes de la entrada inicial en servicio**, reflejar y documentar los efectos acumulados de modificaciones y reparaciones, poner esos datos a disposición del piloto al mando y **volver a pesar obligatoriamente siempre que no se conozcan con precisión los efectos de modificaciones o reparaciones sobre la masa**.
2. **`GM1 POL.100(b)`** y **`ML.A.302(d)(2)(c)` / `ML.A.305(d)(5)`**: el pesaje es una **acción de mantenimiento que requiere Certificado de Aptitud para el Servicio (CRS)** por personal certificador (no es tarea de piloto-propietario) y el resultado integra los registros como *informe actual de masa y centrado* (en `cap04:41` «Certificado de Pesaje», en Libro 07 `cap01:89` «ficha de pesaje»).
3. En `cap04:30`, conviene citar el apartado exacto de la placa de cabina (**`CS 22.1557(h)`**) y la obligación operativa del piloto al mando de no despegar sin comprobar que masa y CG están dentro de los límites del AFM (**`SAO.GEN.130(d)(4)`**).

**Impacto:** El alumno desconoce la base reglamentaria vinculante de Part-SAO sobre pesaje/repesaje y puede creer erróneamente que basta el criterio del programa local o que puede certificar un pesaje como piloto-propietario.

**Evidencia:** Reglamento de Ejecución (UE) 2018/1976 (consol. `2021-11-15`, `recursos/fuentes/ue/reg-2018-1976-part-sao-sfcl-consol-2021-11-15.pdf`), `SAO.GEN.130(d)(4)` (p. 11) y `SAO.POL.100(a)–(b)` (p. 15: *«El planeador volverá a pesarse si no se conocen con precisión los efectos de las modificaciones o reparaciones en la masa»*); EASA *Easy Access Rules for Sailplanes* (`easa-easy-access-rules-sailplanes-2022-11.pdf`), `GM1 POL.100(b)` (p. 47) y `CS 22.1557(h)` (p. 272); Reglamento (UE) n.º 1321/2014 (`reg-1321-2014-aeronavegabilidad-part-ml-consol-2026-08-07.pdf`), `ML.A.302(d)(2)(c)` y `ML.A.305(d)(5)` (pp. 291, 293). Consulta: `2026-12-11`.

**Propuesta:** Incorporar en `cap04:41` la exigencia vinculante de **`SAO.POL.100`** (pesaje inicial real, registro acumulado, repesaje obligatorio cuando los efectos de modificaciones/reparaciones no se conozcan con precisión y certificación mediante CRS conforme a `Part-ML` / `GM1 POL.100`), añadir **`CS 22.1557(h)`** y **`SAO.GEN.130(d)(4)`** en `cap04:30`, y mencionar la equivalencia entre *informe de masa y centrado* y *certificado/ficha de pesaje*. Alinear post-it y `cap04.yml`.

**Derivados afectados:** resumen (`cap04:56`), Anki (`cap04.yml:28-36,51-58`), edición inglesa (`en/08-aircraft-general-knowledge/cap04`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-08.md`.

---

#### [TEC-04] Bloqueos del sistema pitot-estática: omisión de los modos de fallo en vuelo y modelo mental engañoso

**Categoría:** técnica  
**Dimensiones afectadas:** técnica, pedagogía, syllabus, seguridad  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `08-aeronave-sistemas/cap06-instrumentos.qmd:26,93`; `08-aeronave-sistemas/glosario.qmd:123`; `tools/anki/mazos/08-aeronave-sistemas/cap06.yml:19,28-29`

> `cap06:26`: Un nido de araña en el pitot hará que tu anemómetro marque cero en pleno despegue.  
> `cap06:93`: Si se bloquean (insectos, agua), te quedas ciego de velocidad y altura.  
> `glosario.qmd:123`: Su bloqueo (insectos, agua, hielo) deja al piloto sin indicación de velocidad y altura.

**Problema:** El cuerpo de `cap06` no explica qué ocurre en vuelo al obstruirse la toma Pitot o las tomas estáticas, y el aviso, el resumen, el glosario y Anki mezclan ambos fallos con consecuencias erróneas:
1. **Bloqueo del Pitot:** sólo afecta al **anemómetro** (no a la altura). Si se bloquea únicamente la entrada Pitot pero el **drenaje queda libre**, la presión dinámica escapa y el anemómetro **cae a cero**. En cambio, si se bloquean **Pitot y drenaje** (o en planeadores cuyo tubo Pitot **no tiene drenaje**), la presión queda atrapada y el anemómetro **se comporta como un altímetro**: al **ascender** marca **más velocidad** de la real y al **descender** marca **menos** (en particular, un nido en tierra dejará la aguja a cero en la carrera de despegue, pero empezará a marcar velocidad falsa creciente al ascender en el remolque).
2. **Bloqueo de las tomas estáticas (Pitot libre):** afecta a los **tres** instrumentos: el **altímetro** se congela en la altitud del bloqueo, el **variómetro** (conectado a esa estática) marca **cero**, y el **anemómetro** indica con error inverso: **menos** velocidad al ascender y **más** velocidad al descender por debajo de la altitud del bloqueo (riesgo grave de pérdida en aproximación si el piloto cree ir rápido y encabrita el planeador).

**Impacto:** Consolida el falso modelo mental de que un bloqueo deja las agujas a cero o «a ciegas», ocultando el peligro principal en vuelo —una indicación viva pero errónea en exceso— y dejando sin cubrir una de las preguntas más frecuentes del examen teórico SPL.

**Evidencia:** Física diferencial del anemómetro ($q = p_t - p_s$); FAA *Pilot's Handbook of Aeronautical Knowledge* (`FAA-H-8083-25C`, 2023, `recursos/fuentes/faa/faa-h-8083-25c-phak-2023.pdf`, cap. 8, pp. 8-10 a 8-11, Figs. 8-9 a 8-11) y `FAA-H-8083-13B` (2024, cap. 4, pp. 4-1 a 4-3). Consulta: `2026-12-11`.

**Propuesta:** Añadir en `cap06` una subsección o tabla breve de 3 filas (*Pitot bloqueado con drenaje libre*, *Pitot bloqueado sin drenaje / drenaje tapado*, *Tomas estáticas bloqueadas*) detallando la indicación de anemómetro, altímetro y variómetro en ascenso y descenso, y matizar `cap06:26,93`, `glosario.qmd:123` y `cap06.yml`.

**Derivados afectados:** resumen (`cap06:93`), glosario (`glosario.qmd:123`), Anki (`cap06.yml:12-30`), edición inglesa (`en/08-aircraft-general-knowledge/cap06` y `glossary.qmd`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-08.md`.

---

#### [NOR-02] `CS 22.1545` y `SAO.IDE.105`/`110` en `cap06`: triángulo amarillo sin «mínima», arco blanco ausente en Anki y luces nocturnas atribuidas a `SAO.IDE.105`

**Categoría:** normativa  
**Dimensiones afectadas:** normativa, técnica, seguridad, coherencia  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `08-aeronave-sistemas/cap06-instrumentos.qmd:40,44,55,65-69,94-95`; `tools/anki/mazos/08-aeronave-sistemas/cap06.yml:32-40,56-68`

> `cap06:55`: El **triángulo amarillo** que llevan muchos veleros no es un arco, sino una marca suelta: la velocidad de aproximación recomendada con masa máxima sin lastre.  
> `cap06:66-68`: **SAO.IDE.105** exige a todo planeador medios para medir y mostrar la hora (en horas y minutos), la altitud de presión y la velocidad aerodinámica indicada. Los planeadores motorizados llevan además rumbo magnético. Para volar en condiciones de nebulosidad (nubes) o de noche se añaden tres: la velocidad vertical, la actitud o el viraje y resbale, y el rumbo magnético. El vuelo nocturno exige, además, luces de navegación, anticolisión, de aterrizaje y de cabina.

**Problema:**
1. **Triángulo amarillo (`CS 22.1545(e)`):** La norma lo define como *«the **lowest** approach speed (at maximum weight without water ballast) recommended by the manufacturer»* (**velocidad mínima** de aproximación recomendada). Omitir «mínima» invita a tomarlo como velocidad fija única, cuando con viento, rachas, gradiente o lastre de agua se debe volar por encima. Además faltan las condiciones exactas de los límites inferiores (`CS 22.1545(c)-(d)`: a **masa máxima**, y en el arco verde con **flaps neutros y tren recogido**), la **línea radial azul** ($V_Y$ en planeadores motorizados, `CS 22.1545(f)`), y la tarjeta Anki `arcos-del-anemometro-08` (`cap06.yml:32-40`) **omite por completo el arco blanco** (desincronizada tras la v0.9.5).
2. **`SAO.IDE.105(b)` y `SAO.IDE.110`:**
   - `SAO.IDE.105(b)` tiene **tres** supuestos, no dos: omite operar *«en condiciones en las que el planeador no se pueda mantener en la trayectoria de vuelo deseada sin referirse a uno o más instrumentos adicionales»* (p. ej. VMC sin horizonte natural visible, `GM1 SAO.IDE.105(b)`).
   - Las luces de vuelo nocturno pertenecen a **`SAO.IDE.110`**, no a `SAO.IDE.105` (en `cap06.yml:67` se atribuyen expresamente a `SAO.IDE.105 a) y b)`).
   - Falta el quinto requisito obligatorio de **`SAO.IDE.110(e)`**: **una luz portátil independiente** para el piloto al mando y para el puesto de cualquier otro miembro de la tripulación (y `(d)` especifica iluminación alimentada por el sistema eléctrico del planeador para todos los instrumentos y equipos esenciales).

**Impacto:** Riesgo operacional en aproximación al interpretar el triángulo amarillo como velocidad fija, tarjeta Anki incompleta sin el arco blanco y errores directos en preguntas de examen sobre `SAO.IDE.105` y `SAO.IDE.110`.

**Evidencia:** EASA *Easy Access Rules for Sailplanes* (`recursos/fuentes/easa/easa-easy-access-rules-sailplanes-2022-11.pdf`), `CS 22.1545(a)–(f)` (p. 265) y `GM1 SAO.IDE.105(b)` (pp. 48–50); Reglamento de Ejecución (UE) 2018/1976 (`recursos/fuentes/ue/reg-2018-1976-part-sao-sfcl-consol-2021-11-15.pdf`, p. 16), `SAO.IDE.105(a)–(b)` y `SAO.IDE.110(a)–(e)`. Consulta: `2026-12-11`.

**Propuesta:** Añadir **mínima** al triángulo amarillo en cuerpo, post-it y Anki (con aviso de incrementarla con viento, rachas o lastre), precisar «a masa máxima» y «flaps neutros y tren recogido» en los arcos blanco/verde, mencionar la línea azul $V_Y$ en motorizados, incorporar el arco blanco en `cap06.yml:32-40`, añadir el primer supuesto de `SAO.IDE.105(b)` y citar expresamente **`SAO.IDE.110`** con la **luz portátil independiente** (`SAO.IDE.110(e)`).

**Derivados afectados:** resumen (`cap06:94-95`), Anki (`cap06.yml:32-40,56-68`), edición inglesa (`en/08-aircraft-general-knowledge/cap06`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-08.md`.

---

#### [TEC-05] Cuatro figuras de `cap08`–`cap14` con errores graves de rigor técnico, normativo o de seguridad

**Categoría:** técnica  
**Dimensiones afectadas:** técnica, normativa, seguridad, pedagogía  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `cap08:68`, `cap12:52`, `cap13:52`, `cap14:23,46` (`08-cap08-documentos-bordo.jpg`, `08-cap12-sistema-electrico.jpg`, `08-cap13-secuencia-salto.jpg`, `08-cap14-1-11-2-equipos-de-emergencia-a-bordo.png`, `08-cap14-sistema-de-demanda-de-pulso-electronico.png`)

> `cap08:68`: `![Documentación obligatoria del planeador y carpeta de a bordo](imagenes/08-cap08-documentos-bordo.jpg){#fig-08-cap08-documentos-bordo}`  
> `cap12:52`: `![Diagrama del sistema eléctrico básico y ubicación de la batería](imagenes/08-cap12-sistema-electrico.jpg){#fig-08-cap12-sistema-electrico}`  
> `cap13:52`: `![Secuencia de abandono de emergencia y apertura del paracaídas](imagenes/08-cap13-secuencia-salto.jpg){#fig-08-cap13-secuencia-salto}`  
> `cap14:23`: `![Comunicador bidireccional vía satélite](imagenes/08-cap14-1-11-2-equipos-de-emergencia-a-bordo.png){#fig-08-cap14-1-11-2-equipos-de-emergencia-a-bordo width="45%"}`  
> `cap14:46`: `![Sistema de Demanda de Pulso Electrónico (EDS)](imagenes/08-cap14-sistema-de-demanda-de-pulso-electronico.png){#fig-08-cap14-sistema-de-demanda-de-pulso-electronico width="45%"}`

**Problema:** La inspección visual directa descubre errores graves en las ilustraciones de cuatro capítulos críticos:
1. **`08-cap08-documentos-bordo.jpg` (`cap08:68`):** Rotula la tarjeta superior como **`ARC — CERTIFICADO DE AERONAVEGABILIDAD`** (confundiendo ARC con CofA, que desaparece), mete ARC, Matrícula y Seguro en la misma «carpeta de a bordo» junto al AFM —exactamente contra la distinción de `SAO.GEN.155(a)` vs. `(c)` enseñada en el capítulo—, incluye `Frenos de aire`, `Emergencia briefing`, casillas duplicadas a izquierda y derecha y el pie apócrifo `EDICIÓN TÉCNICA 2024`.
2. **`08-cap12-sistema-electrico.jpg` (`cap12:52`):** El esquema eléctrico conecta el bus positivo `DISTRIBUCIÓN` **directamente a masa (`GND`)** a la izquierda de cada uno de los tres equipos (**cortocircuito directo**); la radio muestra frecuencias fuera de la banda aeronáutica VHF (`170.00 · 152.00`) y antena telescópica; en el fuselaje, la flecha `UBICACIÓN DE LA BATERÍA DETRÁS DEL ASIENTO` apunta **delante del respaldo** y las flechas del `MAZO DE CABLES HACIA EL TABLERO` señalan **hacia atrás**; y duplica etiquetas (`VARIÓMETRO` dos veces).
3. **`08-cap13-secuencia-salto.jpg` (`cap13:52`):** Omite el paso crítico de **soltar los cinturones** (salta de `1. Lanzamiento de cabina` a `2. Salida del piloto`), muestra en el paso 2 al piloto de pie saltando hacia delante sobre el morro y, en el paso 3, dibuja **dos paracaídas abiertos simultáneamente** (una campana pequeña a la espalda y otra grande saliendo de la cabeza) con una anilla `8` flotante.
4. **`08-cap14-1-11-2-equipos-de-emergencia-a-bordo.png` (`cap14:23`) y `08-cap14-sistema-de-demanda-de-pulso-electronico.png` (`cap14:46`):** La primera muestra un comunicador comercial **SPOT X** (red Globalstar por suscripción, **no** baliza Cospas-Sarsat `406 MHz`) insertado dentro del apartado «Balizas de localización: ELT y PLB» justo encima del recuadro «Asegúrate de que tu baliza emite en 406 MHz», sin que el texto hable en ningún lugar de mensajeros satelitales comerciales; induce confusión directa entre SPOT y PLB/ELT. La segunda es una imagen degradada por IA con rótulos corruptos (`AVIATΘPS OXYGEN`, `ELECTR ONIC`, `MI DEL`), la mascarilla izquierda conectada fuera de la unidad EDS y el tubo de la cánula derecha desconectado.

**Impacto:** El alumno fija visualmente la confusión ARC/CofA, un esquema eléctrico en cortocircuito, una secuencia de salto sin soltar cinturones y un comunicador comercial SPOT como si fuera una baliza `406 MHz`.

**Evidencia:** Inspección visual directa de los cinco ficheros; `SAO.GEN.155(a),(c)` (`reg-2018-1976-part-sao-sfcl-consol-2021-11-15.pdf`, pp. 13–14); `AUR.COM.3001` (`reg-2023-1770-equipos-espacio-aereo-833khz.pdf`, banda VHF `117,975–137 MHz`); manual `mountain-high-eds-2g-manual.pdf` (`recursos/fuentes/otras/`). Consulta: `2026-12-11`.

**Propuesta:** Sustituir las cinco imágenes (retirándolas comentadas mientras se rehacen):
- `cap08`: esquema limpio en dos columnas «A bordo (`SAO.GEN.155(a)` + `SFCL.045`)» vs. «En el aeródromo (`SAO.GEN.155(c)`)», separando `CofA` de `ARC`.
- `cap12`: diagrama eléctrico vectorial correcto (batería → fusible principal → maestro → bus positivo → fusible individual → carga → masa), radio en banda aérea (p. ej. `123.500 MHz`) y flechas coherentes en el fuselaje.
- `cap13`: secuencia de 5 pasos alineada con Libro 06 `cap08` (cúpula, cinturones, salida limpia, separación, apertura con una sola campana).
- `cap14`: sustituir SPOT X por una **PLB `406 MHz` / ELT** real (o añadir un subapartado explícito diferenciando balizas Cospas-Sarsat `406 MHz` de rastreadores comerciales SPOT/inReach) y sustituir la imagen IA del EDS por un diagrama/foto limpia.

**Derivados afectados:** las cinco imágenes, edición inglesa (`en/08-aircraft-general-knowledge/imagenes/` y `cap08`, `cap12`, `cap13`, `cap14`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-08.md`.

---

#### [NOR-03] Definición incorrecta del CofA (`21.A.181`) y cuatro errores/omisiones en mantenimiento del piloto-propietario (`ML.A.803` y Apéndice II)

**Categoría:** normativa  
**Dimensiones afectadas:** normativa, técnica, coherencia  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `08-aeronave-sistemas/cap09-aeronavegabilidad-y-mantenimiento.qmd:20,40-44,59,61`; `tools/anki/mazos/08-aeronave-sistemas/cap09.yml:21-28,53-64`

> `cap09:20`: 1. **Certificado de aeronavegabilidad (CofA)**: es el "DNI" técnico de la aeronave. Describe sus características y certifica que el modelo es apto para el vuelo. Suele ser vitalicio, siempre que el avión se mantenga como debe.  
> `cap09:40,43`: EASA te deja, como piloto y propietario, hacer ciertas tareas de mantenimiento sencillas sin pasar por un taller certificado: cambiar neumáticos, limpiar filtros, sustituir bujías (en motoveleros) o lubricar, entre otras. Las recoge el Apéndice II de Part-ML [...] Solo puedes firmar tareas de piloto-propietario si eres el propietario (o copropietario) legal de la aeronave y tienes una licencia de piloto válida (ML.A.803).

**Problema:**
1. **CofA vs. Certificado de Tipo (`21.A.181`):** Lo que certifica que **el modelo** (diseño) es apto es el **Certificado de Tipo (TC)**. El **CofA** certifica que **esa aeronave individual concreta** se ajusta al diseño aprobado y está en condiciones de operación segura (tal como ya dicen correctamente `glosario.qmd:33` y Libro 01 `cap02:21`). Además, bajo `21.A.181(a)`, el CofA EASA no «suele ser vitalicio»: se expide siempre por **un período ilimitado**, supeditado a cuatro condiciones (mantenimiento de la aeronavegabilidad/ARC, misma matrícula, TC no anulado y CofA no revocado/renunciado).
2. **Cuatro errores/omisiones en `ML.A.803` y Apéndice II:**
   - **Apéndice II vs. `AMC1`:** el texto vinculante del **Apéndice II** no enumera una lista positiva de tareas (neumáticos, bujías, filtros), sino los principios generales y **9 criterios de exclusión** obligatorios; los ejemplos orientativos pertenecen al **`AMC1 Appendix II` (Parte C)**, que es material aceptable no vinculante.
   - **Exclusión falsa de aeroclubes (`ML.A.803(a)(2)(ii)`):** escribir *«Solo puedes firmar [...] si eres el propietario (o copropietario) legal»* contradice `ML.A.803(a)(2)(ii)`, que reconoce expresamente al **miembro de una entidad jurídica recreativa sin ánimo de lucro** (un aeroclub) que figure como propietario u operador, cuando participe en su toma de decisiones y sea designado por ella.
   - **Exclusión de operación comercial (`ML.A.803(b)`) y alcance de la licencia (`ML.A.803(a)(1)`):** el piloto-propietario **no** puede emitir CRS en planeadores operados bajo **Subparte DEC** (operaciones comerciales declaradas), y su licencia debe ser válida **para la clase o tipo de aeronave**.
   - **Requisitos del CRS y plazo de 30 días (`ML.A.803(c)`, `Apéndice II(c)`):** lo que se firma es un **Certificado de Aptitud para el Servicio (CRS)** en los libros de vuelo de la aeronave (`ML.A.305(b)`), que debe incluir **los datos de mantenimiento empleados**, fecha, identidad, firma y n.º de licencia; y si existe CAMO/CAO contratada, debe informarse en **≤ 30 días**.

**Impacto:** Induce fallos directos en examen sobre CofA vs. TC, sobre quién puede ejercer como piloto-propietario en aeroclubes españoles y sobre la diferencia entre las 9 exclusiones vinculantes del Apéndice II y los ejemplos del `AMC1`.

**Evidencia:** Reglamento (UE) n.º 748/2012 (consol. `2026-08-07`, `recursos/fuentes/ue/reg-748-2012-part-21-consol-2026-08-07.pdf`, p. 64), `21.A.181(a)`; Reglamento (UE) n.º 1321/2014 (consol. `2026-08-07`, `recursos/fuentes/ue/reg-1321-2014-aeronavegabilidad-part-ml-consol-2026-08-07.pdf`), `ML.A.803(a)–(c)` (p. 302) y `Apéndice II` (pp. 318–319). Consulta: `2026-12-11`.

**Propuesta:** Corregir `cap09:20,59` y `cap09.yml:25` para alinearlos con `21.A.181(a)` y Libro 01 `cap02:21` (*aeronave individual concreta*, *validez ilimitada*). Reescribir `cap09:40-44,61` y `cap09.yml:53-64` incorporando las 9 exclusiones del Apéndice II frente a los ejemplos del `AMC1`, la inclusión de miembros designados de aeroclubes sin ánimo de lucro (`ML.A.803(a)(2)(ii)`), la exclusión de Subparte DEC (`ML.A.803(b)`), el CRS con datos de mantenimiento empleados y la notificación en ≤ 30 días a la CAMO/CAO.

**Derivados afectados:** resumen (`cap09:59,61`), Anki (`cap09.yml:21-28,53-64`), banco de examen local (`examenes/lecciones/08-aeronave-leccion-09.md:104-128`, `examenes/oficial/08-aeronave-examen-50.md:1373-1400`), edición inglesa (`en/08-aircraft-general-knowledge/cap09`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-08.md`.

---

#### [COH-01] Tarjeta Anki desactualizada en `cap08` («No cubre nada») y fugas sistemáticas de contenidos críticos nuevos a post-it y Anki en `cap07`, `cap09` y `cap10`

**Categoría:** coherencia  
**Dimensiones afectadas:** coherencia, pedagogía, normativa, seguridad  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `tools/anki/mazos/08-aeronave-sistemas/cap08.yml:37-40`; `cap07:66` (`cap07.yml:57-64`); `cap09:58,62` (`cap09.yml:12-20,66-72`); `cap10:80-83` (`cap10.yml:12-45`)

> `cap08.yml:39-40`: `anverso: ¿Qué pasa con el seguro si el **ARC** está caducado?` / `reverso: "**No cubre nada.**"`  
> `cap07:66`: * **Carga suelta**: un clásico error mortal es dejar herramientas o pesos sueltos en el fuselaje tras el montaje.  
> `cap09:58,62`: * **Inspección diaria (DI)**: es cosa del piloto [...] * **Reporte de defectos**: si rompes algo o ves algo raro, anótalo.  
> `cap10:80-83`: ...la cota mínima para intentarlo son 300 m [...] el planeo se reduce a la mitad [...] **Shock cooling** [...] El espejo es tu amigo.

**Problema:**
1. **Regresión viva en `cap08.yml:37-40`:** El cuerpo y el post-it de `cap08:3,74` ya fueron corregidos en v0.9.7 (tras el hallazgo `NOR-14` del Libro 01) para eliminar la falsedad jurídica de que «el seguro no cubre nada» (en seguros obligatorios de responsabilidad civil frente a terceros bajo el Reglamento (CE) n.º 785/2004, la aseguradora puede quedar obligada a indemnizar al tercero y ejercer acción de repetición, o denegar coberturas propias según la póliza). Sin embargo, la tarjeta Anki viva quedó sin actualizar.
2. **Fuga sistemática de contenidos nuevos al resumen y a Anki:** En tres capítulos seguidos, temas críticos de seguridad aparecen **por primera vez en el post-it** (y se convierten en tarjetas Anki) sin haber sido enseñados en el cuerpo:
   - `cap07`: *carga suelta / herramientas en el fuselaje* (`CS 22.685`, `SAO.GEN.130(d)(5)`).
   - `cap09`: *inspección diaria / prevuelo* (`ML.A.201(d)`, `ML.A.301(a)`, exenta de CRS por Apéndice II(b)) y *reporte y aplazamiento de defectos* (`ML.A.403`).
   - `cap10`: *cota mínima de 300 m* (además sin **AGL**), *pérdida del 50 % del planeo*, *shock cooling* y *comprobación de hélice por espejo*.

**Impacto:** El alumno memoriza por repetición espaciada una regla jurídica falsa en `cap08` y se examina sobre conceptos críticos de seguridad que nunca recibieron explicación causal ni contexto normativo en el desarrollo de `cap07`, `cap09` y `cap10`.

**Evidencia:** Reglamento (CE) n.º 785/2004 (`recursos/fuentes/ue/reg-785-2004-seguros-consol-2020-07-30.pdf`, arts. 4 y 7); `ML.A.201(d)`, `ML.A.301(a)`, `ML.A.403(a)–(b)` y `Apéndice II(b)` (`reg-1321-2014-aeronavegabilidad-part-ml-consol-2026-08-07.pdf`, pp. 288–297, 319); `SAO.GEN.130(d)(5)` (`reg-2018-1976-part-sao-sfcl-consol-2021-11-15.pdf`, p. 11); lectura íntegra de `cap07`–`cap10` y `cap07.yml`–`cap10.yml`. Consulta: `2026-12-11`.

**Propuesta:**
- Actualizar `cap08.yml:40` a: `"**No se puede volar legalmente**, y la aseguradora puede negarse a cubrirte o repetir contra ti, según la póliza."`
- Incorporar al cuerpo de `cap07` un párrafo de inspección FOD / carga suelta antes de cerrar tapas y cabina; al cuerpo de `cap09` una subsección «Inspección prevuelo/diaria (`ML.A.201(d)`) y tratamiento de defectos (`ML.A.403`)»; y al cuerpo de `cap10` el desarrollo correcto de altura de decisión **AGL**, pérdida de planeo con mástil desplegado, *shock cooling* y verificación visual/espejo de la hélice.

**Derivados afectados:** `cap07`, `cap09`, `cap10`, `tools/anki/mazos/08-aeronave-sistemas/cap08.yml:37-40`, `cap09.yml`, `cap10.yml`, edición inglesa (`en/08-aircraft-general-knowledge/`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-08.md`.

---

#### [TEC-06] Errores técnicos y normativos en `cap10`: *shock cooling* invertido, reserva de `30–45 min` generalizada a sustentadores/FES y engelamiento de carburador incompleto

**Categoría:** técnica  
**Dimensiones afectadas:** técnica, normativa, seguridad, coherencia  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `08-aeronave-sistemas/cap10-estructura-motores-y-helices.qmd:45-51,80-82`; `tools/anki/mazos/08-aeronave-sistemas/cap10.yml:12-67`

> `cap10:45`: El riesgo es mayor entre −7 °C y +21 °C con humedad alta, y su primer síntoma es una caída de RPM.  
> `cap10:51`: Los motoveleros usan AVGAS (gasolina de aviación, con plomo) o MOGAS [...] la norma (SAO.OP.120) exige combustible suficiente para completar el vuelo con seguridad; la práctica prudente es no despegar nunca con menos de 30-45 minutos de reserva.  
> `cap10:80,82`: ...la cota mínima para intentarlo son 300 m [...] **Shock cooling**: no pares el motor de golpe tras una subida a plena potencia. Déjalo enfriar al ralentí, o planeando con el motor fuera unos minutos, para evitar grietas en la culata.

**Problema:**
1. ***Shock cooling* y cota de `300 m` sin AGL (`cap10:80,82`, `cap10.yml:12-38`):** `cap10.yml:35` define *shock cooling* como «el agrietamiento de la culata» (confunde el fenómeno térmico —enfriamiento rápido con contracción diferencial— con una de sus posibles consecuencias). Más grave aún: `cap10:82` y `cap10.yml:38` proponen *«o planeando con el motor fuera unos minutos»* como **alternativa equivalente** a dejar enfriar el motor al ralentí antes de pararlo, cuando cortar potencia/parar en caliente y exponer los cilindros al aire frío del planeo es precisamente lo que induce *shock cooling* (`FAA-H-8083-13B` párr. 33101); esperar unos instantes con el mástil fuera *tras* parar sirve para disipar calor antes de guardarlo en el fuselaje de composite (párr. 33103). Además, «300 m» omite **AGL** (sí presente en Libro 06 `cap02:130`) y lo fija como cifra única sin matizar por AFM/tipo de motor (300–500 m AGL en 2T retráctiles; menor en FES).
2. **Reserva de `30–45 min`, `SAO.OP.120/125/145`, AVGAS y tarjeta Anki (`cap10:51`, `cap10.yml:64-67`):** Exigir *«no despegar nunca con menos de 30-45 minutos de reserva»* es físicamente inaplicable a sustentadores (*turbo*) y eléctricos (FES), cuya autonomía **total** es de 25–60 min; esa reserva prudente corresponde a **vuelos de crucero a motor en TMG**. Además, `SAO.OP.120(c)` exige la comprobación **«cuando esté previsto utilizar el motor»** y cubre **«combustibles u otro tipo de energía»** (baterías); faltan **`SAO.OP.145`** (control periódico en vuelo) y **`SAO.OP.125`** (prohibición de repostar o recargar/sustituir baterías de propulsión con pasajeros a bordo). Tampoco toda AVGAS lleva plomo (`AVGAS UL91` sin plomo es habitual en Rotax 912). Y `cap10.yml:67` responde «**Drenarlo**» (sugiriendo vaciar el depósito en lugar de **drenar una muestra**).
3. **Engelamiento de carburador (`cap10:45-47`, `cap10.yml:57-62`):** Aunque `cap10:60` cubre las hélices de velocidad constante, `cap10:45` sólo menciona la caída de **RPM** como primer síntoma y omite la **caída de presión de admisión (MAP)** en hélices de velocidad constante (donde el gobernador mantiene las RPM constantes inicialmente), así como el descenso inicial de RPM/vibración al activar la calefacción. Y `cap10.yml:59-61` convierte «el riesgo es mayor» en un rango excluyente (`¿En qué rango aparece? Entre −7 y +21 ºC`, cuando con humedad muy alta puede aparecer incluso por encima de `21 °C`).

**Impacto:** Instrucciones operacionales contradictorias sobre cómo evitar el *shock cooling*, omisión de AGL en una cota crítica de decisión, regla de combustible imposible en sustentadores/FES y desconocimiento del síntoma de engelamiento en TMG de paso variable.

**Evidencia:** `FAA-H-8083-13B` (2024, `recursos/fuentes/faa/faa-h-8083-13b-glider-flying-handbook-2024.pdf`, cap. 7, pp. 7-30 a 7-31, párrs. 33101 y 33103); `FAA-H-8083-25C` (2023, cap. 7, engelamiento de carburador y MAP); Reglamento de Ejecución (UE) 2018/1976 (`reg-2018-1976-part-sao-sfcl-consol-2021-11-15.pdf`), `SAO.OP.120(c)`, `SAO.OP.125`, `SAO.OP.145` (pp. 14–15). Consulta: `2026-12-11`.

**Propuesta:** Incorporar al cuerpo de `cap10` y corregir en post-it/Anki: (1) cota de arranque en **AGL** según AFM (típicamente 300–500 m AGL en retráctiles de combustión); (2) *shock cooling* como enfriamiento brusco por contracción diferencial, prevenido reduciendo potencia gradualmente y enfriando al ralentí antes de parar (y esperando tras parar antes de retraer según AFM); (3) acotar la reserva de 30–45 min a navegación a motor en TMG, citar `SAO.OP.120(c)`, `SAO.OP.125` y `SAO.OP.145`, mencionar `UL91` y corregir Anki a «**Drenar una muestra**»; (4) añadir caída de **MAP** en hélice de velocidad constante y matizar el rango de engelamiento en `cap10.yml:59-61`.

**Derivados afectados:** resumen (`cap10:80-84`), Anki (`cap10.yml:12-67`), banco de examen local (`examenes/lecciones/08-aeronave-leccion-10.md:73-79`, `examenes/oficial/08-aeronave-examen-50.md:1543`), edición inglesa (`en/08-aircraft-general-knowledge/cap10`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-08.md`.

---

#### [TEC-07] Lastre con agua (`cap11`): error aerodinámico («perdiendo menos altura») y afirmación falsa sobre certificación de aterrizaje con agua (`CS 22.473`)

**Categoría:** técnica  
**Dimensiones afectadas:** técnica, normativa, pedagogía, seguridad  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `08-aeronave-sistemas/cap11-sistemas-de-lastre-con-agua.qmd:15,19,38,55,58`; `tools/anki/mazos/08-aeronave-sistemas/cap11.yml:12-19,37-46`

> `cap11:15`: Con más peso, el velero vuela más rápido perdiendo menos altura, algo decisivo para hacer grandes distancias cuando las térmicas son potentes.  
> `cap11:38`: Vacía el lastre de agua antes de aterrizar; es una limitación operativa del Manual de Vuelo. El planeador no está diseñado para encajar las cargas de impacto de una toma con los tanques llenos.

**Problema:**
1. **Error aerodinámico (`cap11:15,19`):** Afirmar que con lastre *«el velero vuela más rápido perdiendo menos altura»* induce el error clásico de creer que el peso mejora la relación de planeo máxima ($L/D$) o reduce la tasa de descenso. En realidad, en aire en calma $L/D_{\max}$ **permanece constante**, tanto la velocidad como la tasa de descenso escalan como $\sqrt{W_2/W_1}$ (el mínimo descenso **empeora**), y la polar se desplaza hacia la derecha **y hacia abajo** a lo largo de la tangente por el origen (como explica correctamente Libro 07 `cap02:31-35`). Sólo a velocidades altas de crucero el velero lastrado hunde menos que el descargado volando a esa misma velocidad alta.
2. **Certificación de aterrizaje con agua (`cap11:38`, `cap11.yml:37-46`):** **`CS 22.473(a)`** exige expresamente cumplir los requisitos de cargas en tierra a la **masa máxima de diseño** (incluido el lastre de agua), y `CS 22.49(b)` certifica la velocidad de pérdida con agua (`≤ 90/95 km/h`). Además, muchos AFM **prohíben** aterrizar con agua en **fuera de campo** pero simplemente lo **desaconsejan** en pista lisa (mientras otros modelos concretos sí fijan limitación). La razón real del vaciado preventivo es que la energía cinética al aterrizar crece como el cuadrado de la masa ($E_k \propto m^2$: `+83 %` al pasar de `370` a `500 kg`), alargando la carrera y agravando enormemente cualquier toma dura o impacto con obstáculos.

**Impacto:** El alumno interioriza una idea aerodinámica falsa (e incoherente con Libro 07) y un concepto estructural erróneo frente a `CS 22.473`.

**Evidencia:** Física del planeo equilibrado ($V_2/V_1 = w_2/w_1 = \sqrt{W_2/W_1}$, $E_k = \frac{1}{2}mV^2 \propto m^2$); EASA *Easy Access Rules for Sailplanes* (`recursos/fuentes/easa/easa-easy-access-rules-sailplanes-2022-11.pdf`), `CS 22.473(a)` (p. 208: *«The ground load requirements of this Subpart, must be complied with at the design maximum weight»*) y `CS 22.49(b)(2)–(3)` (p. 171); `FAA-H-8083-13B` (2024, cap. 5). Consulta: `2026-12-11`.

**Propuesta:**
- En `cap11:15`, corregir a: *«Con más peso, el velero vuela más rápido manteniendo el mismo ángulo de planeo máximo (y hunde menos que sin agua cuando corre a alta velocidad)...»*, y añadir **«y hacia abajo»** tras «hacia la derecha» en `cap11:19,55` y `cap11.yml:16`.
- En `cap11:38,58` y `cap11.yml:37-46`, precisar que el lastre **debe vaciarse siempre antes de un aterrizaje fuera de campo** y por norma general antes de aterrizar en pista conforme al AFM, porque aunque la aeronave esté certificada a masa máxima (`CS 22.473`), la mayor velocidad de toma y la energía cinética ($\propto m^2$) alargan la carrera, castigan el tren y agravan cualquier irregularidad u obstáculo.

**Derivados afectados:** resumen (`cap11:55,58`), Anki (`cap11.yml:12-19,37-46`), edición inglesa (`en/08-aircraft-general-knowledge/cap11`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-08.md`.

---

#### [TEC-08] Baterías (`cap12`): cita errónea de `SAO.OP.145` para vuelo en nubes y rigor químico/operacional insuficiente en Pb-ácido vs. `LiFePO4`

**Categoría:** técnica  
**Dimensiones afectadas:** técnica, normativa, pedagogía, seguridad  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `08-aeronave-sistemas/cap12-baterias.qmd:20-21,39,57`; `08-aeronave-sistemas/glosario.qmd:98-99`; `tools/anki/mazos/08-aeronave-sistemas/cap12.yml:12-17`

> `cap12:21`: * **Litio (LiFePO4)**: mucho más ligeras y con una descarga más plana (mantienen el voltaje casi hasta el final). A cambio, piden cargadores específicos y un manejo cuidadoso para evitar incendios por cortocircuito.  
> `cap12:39`: ...y quedarte sin energía dentro de una nube es una emergencia mayor. La norma no fija un porcentaje concreto; la gestión de la energía disponible es responsabilidad tuya (SAO.OP.145 en los motorizados).

**Problema:**
1. **Atribución normativa errónea (`cap12:39`):** **`SAO.OP.145`** y su **`GM1 SAO.OP.145`** se refieren exclusivamente al combustible o la **energía utilizada para la propulsión** de un planeador motorizado, **no** a las baterías de aviónica ni al vuelo en nubes. Citarlo ahí confunde ambos ámbitos y, a la vez, el capítulo omite las normas reales sobre baterías de propulsión (FES/eléctricos): `SAO.OP.120(c)` y la prohibición vinculante de **`SAO.OP.125(b)`** (no recargar ni sustituir baterías de propulsión con pasajeros a bordo).
2. **Rigor químico y operacional en Pb-ácido/AGM vs. `LiFePO4` (`cap12:20-21`, `glosario.qmd:99`):**
   - El fosfato de hierro y litio (**`LiFePO4`**) es precisamente la química de litio **más segura y estable térmicamente** (resistente al embalamiento térmico), a diferencia de las celdas **`Li-ion` (NMC) / `LiPo`** usadas en propulsión eléctrica (**FES**, objeto de `EASA EAD 2017-0167-E`). Un cortocircuito externo sin fusible puede incendiar cables con **cualquier** batería de baja resistencia interna, incluida una AGM.
   - Falta la consecuencia operacional más peligrosa de la curva plana en `LiFePO4` (`4 × 3,2 V = 12,8 V` nominal; meseta `13,0–13,2 V` del 90 % al 15 %): **el voltímetro de cabina no indica la carga restante** y, al agotarse, el **BMS corta bruscamente** la alimentación apagando toda la aviónica de golpe.
   - Faltan la prohibición de **cargar `LiFePO4` por debajo de 0 °C** (*lithium plating* / daño permanente y riesgo de cortocircuito interno; nunca usar cargadores de plomo con modo desulfatación), los voltajes de referencia de Pb-ácido/AGM (`12,6–12,8 V` llena, `~11,8–12,0 V` descargada) y el riesgo de **sulfatación irreversible** por descargas profundas o almacenamiento descargado (`CS 22.1353` sobre gases/fluidos).

**Impacto:** Atribuye mal una norma vinculante de Part-SAO, distorsiona el perfil real de seguridad del `LiFePO4` y deja al piloto sin conocer la trampa operacional del corte súbito por BMS ni la prohibición de carga bajo `0 °C`.

**Evidencia:** Reglamento de Ejecución (UE) 2018/1976 (`reg-2018-1976-part-sao-sfcl-consol-2021-11-15.pdf`), `SAO.OP.125(b)` (p. 14) y `SAO.OP.145` (p. 15); EASA *Easy Access Rules for Sailplanes* (`easa-easy-access-rules-sailplanes-2022-11.pdf`), `GM1 SAO.OP.145` (p. 43: *«fuel or other energy-used-for-propulsion state»*) y `CS 22.1353` (p. 259); EASA `EAD 2017-0167-E` (baterías Li-ion de propulsión FES). Consulta: `2026-12-11`.

**Propuesta:** Retirar `(SAO.OP.145 en los motorizados)` de `cap12:39` (remitiendo en su caso a `SAO.IDE.105(b)` y responsabilidad general `SAO.GEN.130`), añadir una breve subsección de baterías de propulsión (`SAO.OP.120(c)`, `SAO.OP.125(b)`, `SAO.OP.145`, distinguiendo `Li-ion/LiPo` de `LiFePO4`), e incluir una tabla comparativa concisa Pb-ácido/AGM vs. `LiFePO4` (voltajes, curva plana y corte BMS, prohibición de carga `< 0 °C`, sulfatación). Alinear `glosario.qmd:98-99` y `cap12.yml:12-17`.

**Derivados afectados:** resumen (`cap12:57`), glosario (`glosario.qmd:98-99`), Anki (`cap12.yml:12-17`), edición inglesa (`en/08-aircraft-general-knowledge/cap12` y `glossary.qmd`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-08.md`.

---

#### [TEC-09] Paracaídas (`cap13`): contradicción aritmética en `150 m` (`100 + 50–90 m`), secuencia discordante y omisión de normativa y línea estática (`CS 22.595`/`1561`)

**Categoría:** técnica  
**Dimensiones afectadas:** técnica, normativa, syllabus, coherencia, seguridad  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado *(cota operacional y secuencia final sujetas además a alineación con `FI(S)` y Libro 06 `cap08`)*  
**Ubicación:** `08-aeronave-sistemas/cap13-paracaidas-de-emergencia.qmd:18-49,60`; `tools/anki/mazos/08-aeronave-sistemas/cap13.yml:39-47`

> `cap13:41-44`: 1. **Lanzar la cabina**: tira del mando rojo de emergencia. / 2. **Soltar cinturones** [...] / 3. **Saltar** [...] / 4. **Tirar de la anilla**...  
> `cap13:49`: La altura mínima recomendada para un salto con garantías es de 150 metros sobre el terreno: la campana necesita entre 50 y 90 metros para desplegarse del todo, y el abandono se come los primeros 100.

**Problema:**
1. **Aritmética rota (`cap13:49`, `cap13.yml:39-47`):** Si el abandono consume `100 m` y la apertura completa exige `50–90 m`, la altura total consumida es **`150–190 m`**. Llamar a `150 m` altura «para un salto con garantías» es aritméticamente falso (deja entre `0 m` y `−40 m` de margen, repitiendo el defecto detectado en Libro 06 `cap08:28-34`): `~150 m` (`~500 ft`) AGL es en la literatura de paracaídas de emergencia el **umbral mínimo crítico inferior**, no una altura holgada.
2. **Discordancia de secuencia:** Dice «Lanzar la cabina» (en vez de **desprender la cúpula**), reduce el paso 1 a «tira del mando rojo» contradiciendo `cap01:68` (puede haber dos mandos y manda el AFM) y omite la fase de **separación libre de la estructura/cola** antes de abrir (Libro 06 `cap08:42-51` usa 5 pasos).
3. **Omisión del marco normativo y de la línea estática:** El capítulo no aclara que **Part-SAO no impone obligación general** de llevar paracaídas (es obligatorio cuando lo exige el AFM, acrobacia/competición o el club; si se lleva con pasajero entra en el briefing de `AMC1 SAO.OP.110(b)`), omite la certificación **`ETSO-C23`** (límites de peso y velocidad de apertura), omite por completo los **paracaídas de línea estática (*static line*)** —muy frecuentes en escuela, cuyo punto de anclaje en cabina debe resistir **`300 daN`** en cualquier dirección (`CS 22.595`) y ir **marcado en rojo** (`CS 22.1561`)— y omite la **inspección prevuelo** (tarjeta de plegado vigente, precinto, pines, cable/anilla y arnés).

**Impacto:** Transmite un margen de supervivencia aritméticamente falso, contradice otros capítulos del mismo manual y deja sin cubrir la línea estática (punto expreso de la formación práctica `AMC1 SFCL.330`) y el estatus normativo del paracaídas.

**Evidencia:** Comprobación aritmética ($100 + [50, 90] = [150, 190]\text{ m}$); Reglamento de Ejecución (UE) 2018/1976 (`reg-2018-1976-part-sao-sfcl-consol-2021-11-15.pdf`, Subparte IDE pp. 16–17, comprobación negativa); EASA *Easy Access Rules for Sailplanes* (`easa-easy-access-rules-sailplanes-2022-11.pdf`), `AMC1 SAO.OP.110(b)` (p. 41), `AMC1 SFCL.330` (p. 116), `CS 22.595` (p. 218) y `CS 22.1561` (p. 272); EASA `CS-ETSO` (`ETSO-C23`); contraste con `08-cap01:68` y `06-cap08:28-51`. Consulta: `2026-12-11`.

**Propuesta:** Corregir la redacción de `cap13:49` y `cap13.yml:39-47` para presentar `~150 m` (`500 ft`) AGL como **umbral mínimo crítico** (no «con garantías») con cifras coherentes y validadas con un `FI(S)` en coordinación con Libro 06 `cap08`; sustituir «Lanzar la cabina» por «Desprender la cúpula según el AFM» y alinear los 5 pasos con `06-cap08`; añadir un recuadro `Normativa` (Part-SAO vs. AFM/club, `AMC1 SAO.OP.110(b)`, `ETSO-C23`) y dos párrafos sobre **línea estática** (`CS 22.595`/`1561`) e **inspección prevuelo**.

**Derivados afectados:** resumen (`cap13:60`), Anki (`cap13.yml:39-47`), Libro 06 (`06-procedimientos-operativos/cap08:28-34,44`), banco de examen local (`examenes/lecciones/08-aeronave-leccion-13.md:251`, `examenes/oficial/08-aeronave-examen-50.md:1918-1968`), edición inglesa (`en/08-aircraft-general-knowledge/cap13`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-08.md`.

---

#### [SYL-01] Ausencia total de la materia propia del epígrafe `8.14 Emergency bail-out aid` en `cap14`

**Categoría:** syllabus  
**Dimensiones afectadas:** syllabus, técnica, normativa, pedagogía  
**Severidad:** alta *(deja `cap14` como `no apto todavía`)*  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `08-aeronave-sistemas/cap14-equipo-de-evacuacion-de-emergencia.qmd:1-66`

> `# Equipo de evacuación de emergencia (*emergency bail-out aid*)` *(el desarrollo trata únicamente ELT/PLB, sistemas de oxígeno y kit de supervivencia)*

**Problema:** El epígrafe oficial **8.14. Emergency bail-out aid** de `AMC1 SFCL.130` corresponde a los **dispositivos y diseños que ayudan al piloto a evacuar la aeronave en emergencia** (en vuelo bajo cargas G o en tierra tras capotaje). Sin embargo, `cap14` no menciona **ninguno** de ellos:
- sistemas de eyección/expulsión de cúpula y **gancho Röger** (*Röger-Haken*, bisagra trasera que evita que la cúpula desprendida golpee al piloto o al estabilizador, `CS 22.807(b)-(d)`);
- **asideros y puntos de apoyo de cabina** diseñados para soportar al menos `200 daN` que permiten al piloto impulsarse fuera bajo fuerzas G (`CS 22.807(e)`);
- sistema neumático de ayuda a la eyección **NOAH** (*Notausstiegshilfe*, cojín inflable por botella de gas comprimido que eleva al piloto hacia fuera del puesto);
- provisiones de **escape en posición invertida** tras capotaje (`AMC 22.807(a)`: puntos debilitados o herramienta homologada de rotura de cúpula/hacha de cabina);
- sistemas de **paracaídas balístico total de aeronave** (BRS / *Sailplane Parachute Rescue System*, mencionado en `AMC 22.561`).

Los tres temas que hoy ocupa `cap14` (ELT/PLB, oxígeno suplementario y kit de supervivencia —`SAO.IDE.115`, `SAO.IDE.120`, `SAO.IDE.125`, `SAO.OP.150`—) son valiosos y pertinentes dentro del título global del libro (*Equipo de Emergencia*), pero no sustituyen al contenido nuclear de `8.14`.

**Impacto:** El alumno llega al examen oficial SPL sin haber visto ningún dispositivo de ayuda al abandono (`NOAH`, gancho Röger, `CS 22.807`), pese a que el apéndice promete cobertura fiel de todos los epígrafes del syllabus.

**Evidencia:** EASA *Easy Access Rules for Sailplanes* (`recursos/fuentes/easa/easa-easy-access-rules-sailplanes-2022-11.pdf`): `AMC1 SFCL.130` epígrafe `8.14 Emergency bail-out aid` (p. 67), `CS 22.807(a)–(e)` y `AMC 22.807(a)` (pp. 238–239), `AMC 22.561` (p. 213, nota sobre *Sailplane Parachute Rescue System*); Reglamento de Ejecución (UE) 2018/1976, `SAO.IDE.115/120/125` y `AMC1 SAO.IDE.125` (p. 52). Consulta: `2026-12-11`.

**Propuesta:** Incorporar en la primera mitad de `cap14` una sección sustantiva «Ayudas a la evacuación de emergencia» que cubra los requisitos de `CS 22.807` (expulsión limpia de cúpula, gancho Röger, asideros de `200 daN`, escape invertido `AMC 22.807(a)`), el sistema neumático **NOAH** y una mención al paracaídas total de célula (BRS), conservando a continuación (como segunda parte del capítulo de equipo de emergencia) las balizas ELT/PLB (`SAO.IDE.125`/`AMC1`), el oxígeno (`SAO.IDE.115`/`SAO.OP.150`) y el kit de supervivencia. Actualizar la apertura, el post-it y `cap14.yml`.

**Derivados afectados:** `cap14` completo (apertura, cuerpo, post-it), Anki (`cap14.yml`), `glosario.qmd` (añadir `NOAH` y `Gancho Röger`), edición inglesa (`en/08-aircraft-general-knowledge/cap14`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-08.md`.

---

#### [SYL-02] Lagunas sustantivas de cobertura del syllabus en los epígrafes `8.2`, `8.3`, `8.6` y `8.10`

**Categoría:** syllabus  
**Dimensiones afectadas:** syllabus, técnica, normativa, pedagogía  
**Severidad:** alta  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `cap02:1-76`, `cap03:1-66`, `cap06:18-88`, `cap10:1-86`

> `apendice-syllabus:6,7,10,14`: `* 8.2. Diseño de sistemas, cargas y tensiones.` / `* 8.3. Tren de aterrizaje, ruedas, neumáticos y frenos.` / `* 8.6. Instrumentos.` / `* 8.10. Estructura, motores y hélices.`

**Problema:** Cuatro capítulos clave presentan omisiones importantes respecto a la materia esperable en su epígrafe de `AMC1 SFCL.130`:
1. **`8.2` (`cap02`):** No explica los **cinco esfuerzos estructurales básicos** (tracción, compresión, flexión, torsión y cortadura) aplicados a larguero y revestimiento, ni las **cargas de ráfaga** (`CS 22.333`/`22.341`: `±15 m/s` en $V_B$ y `±7,5 m/s` en $V_D$), ni la reducción del factor de carga límite con **aerofrenos extendidos** (**`CS 22.345`**: `+3,5 g` a `−1,5 g`).
2. **`8.3` (`cap03`):** Dedica una única frase a neumáticos y omite la **marca de deslizamiento** (*creep/slippage mark* cubierta-llanta y riesgo de cizalladura de válvula), la placa obligatoria de **presión de inflado** (`CS 22.1557(e)`) y riesgos de baja/alta presión, la inspección de cubierta/llanta, el **bloqueo sobrecentro** (*over-centre lock*) y el **avisador acústico** de tren recogido (`CS 22.729`).
3. **`8.6` (`cap06`):** Omite (a) el principio físico diferencial de los tres instrumentos de presión ($p_t - p_s$, aneroide sellada vs. $p_s$, botella de capacidad + sonda TE); (b) en radio VHF, la separación de canales **`8,33 kHz`** (`Reglamento de Ejecución (UE) 2023/1770`, que derogó el Reg. 1079/2012) y la frecuencia de emergencia **`121,5 MHz`** (`SAO.IDE.130`, `AMC1 SAO.IDE.130`); (c) en transpondedor, las frecuencias **`1.030 / 1.090 MHz`** (sí presentes en `glosario:132`), **Modo S elemental** (`AUR.SUR.2005`) y obligatoriedad en **TMZ** (`SAO.IDE.135`); (d) en FLARM, sus **limitaciones críticas de seguridad** (banda `868 MHz`, sólo detecta aeronaves equipadas, apantallamiento por carbono, invisible para ATC y **nunca sustituye a «ver y evitar»**); y (e) en brújula magnética, los límites de desvío y tablilla obligatoria (`CS 22.1327` y `CS 22.1547`: tablilla cada `≤ 30°` si el desvío es `≥ 5°`).
4. **`8.10` (`cap10`):** Omite las **atribuciones de licencia** (`SFCL.150` para TMG y `SFCL.155` para autolanzamiento), la **puesta en bandera** (*feathering*) de hélices en TMG para reducir resistencia al planear, la **interfaz célula-motor** (bancada, mamparo cortafuegos, desplazamiento de CG y par de picado/encabritado del mástil), y los sistemas de **refrigeración**, **lubricación** y **control de mezcla**.

**Impacto:** El alumno que prepare el examen SPL con este manual queda expuesto a preguntas habituales de 8.2, 8.3, 8.6 y 8.10 y carece de advertencias operacionales esenciales (factor de carga con aerofrenos, marca de deslizamiento, limitaciones de FLARM y puesta en bandera).

**Evidencia:** EASA *Easy Access Rules for Sailplanes* (`easa-easy-access-rules-sailplanes-2022-11.pdf`): `AMC1 SFCL.130` (pp. 66–67), `CS 22.333`, `22.341`, `22.345` (p. 194), `22.729` (p. 231), `22.1327` (p. 258), `22.1547` (p. 266), `22.1557(e)` (p. 272), `SAO.IDE.130/135` (pp. 53–54); Reglamento de Ejecución (UE) 2018/1976 (`SFCL.150`, `SFCL.155`); Reglamento de Ejecución (UE) 2023/1770 (`recursos/fuentes/ue/reg-2023-1770-equipos-espacio-aereo-833khz.pdf`, `AUR.SUR.2005` y 8,33 kHz). Consulta: `2026-12-11`.

**Propuesta:** Incorporar en cada uno de los cuatro capítulos un bloque conciso (1–3 párrafos o tabla resumen) con los conceptos faltantes, manteniendo la brevedad pedagógica propia de la colección y enlazando donde proceda con Libro 04 `cap07` (equipos de radio), Libro 05 `cap05` y Libro 09 `cap02`.

**Derivados afectados:** `cap02`, `cap03`, `cap06`, `cap10`, sus post-it y mazos Anki, edición inglesa.

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-08.md`.

---

### Media

#### [NOR-04] Precisiones normativas en `cap05`, `cap07`, `cap08` y `cap09` (`CS 22.780`, PCC / `SIB 2012-04`, `SAO.GEN.155`/`160`, `SFCL.045`, `Part-ML` y `Part-66 L`)

**Categoría:** normativa  
**Dimensiones afectadas:** normativa, técnica, coherencia  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `cap05:58`, `cap07:48,62` (`glosario:108`, `cap07.yml:19`), `cap08:29-48,64-66,76` (`cap08.yml:21-35,52-58`), `cap09:21-51` (`cap09.yml:29-51`)

> `cap07:62`: tras montar, el test de "mando positivo" (PCC) es obligatorio.  
> `cap08:41,47`: Certificado de niveles de ruido (si es un motovelero) [...] toda la documentación (incluido el AFM) puede quedarse en tierra.  
> `cap09:21,24`: Lo emite una organización autorizada (CAMO o CAO) o personal de certificación independiente [...] que el mantenimiento lo hayan hecho organizaciones aprobadas.

**Problema:** Se agrupan cuatro bloques de matices normativos verificados en los reglamentos vigentes:
1. **`CS 22.780` y `AMC 22.780` (`cap05:58`):** Cuando se requieren **dos mandos** para lanzar la cúpula y uno de ellos se usa también para abrirla normalmente (configuración muy frecuente), su color debe ser **blanco con anillo o banda roja** (`AMC 22.780`). Además `CS 22.780` prescribe la ubicación a **mano izquierda** para suelta de remolque y aerofrenos (y preferiblemente compensador), y `AMC 22.1555(a)` / Apéndice G los símbolos de los demás mandos.
2. **Estatus jurídico del PCC (`cap07:62`, `glosario:108`, `cap07.yml:19`):** Ni Part-SAO ni CS-22 imponen el nombre «PCC» como obligación reglamentaria universal; es obligatorio cuando lo recoge el AFM/manual de club (`SAO.GEN.130(c),(e)`) y está **recomendado encarecidamente por EASA en el `SIB 2012-04`**.
3. **Omisiones y terminología de `SAO.GEN.155`, `SAO.GEN.160` y `SFCL.045` (`cap08:29-48,64-66,76`):**
   - Faltan `SAO.GEN.155(a)(4)` (otra documentación exigida por Estados afectados) y `(b)` (copia de la declaración `SAO.DEC.100` en operaciones comerciales), `(e)` (poner **originales** a disposición en plazo `≥ 24 h`) y `AMC1 SAO.GEN.155(b)` (**formato electrónico** admisible).
   - `SAO.GEN.155(c)(4)` exige el certificado acústico **«si se ha expedido para un planeador motorizado»** (los sustentadores están exentos por art. 9(2) del Reg. (UE) 2018/1139).
   - `SAO.GEN.155(d)` y `SFCL.045(d)` permiten conservar los documentos **«en el aeródromo o lugar de operación»** (no vagamente «en tierra»), y falta el régimen del **piloto en formación** en travesía solo (`SFCL.045(b)`: certificado médico, ID con foto y autorización de `SFCL.125(a)`).
   - Mezcla *Libro de a bordo* (`cap08:44`), *Diario de la Aeronave* (`cap08:66`, `cap09:43`) y *Diario técnico* (`cap08:76`, `cap08.yml:54`), sin diferenciar el **diario de a bordo** operativo (`SAO.GEN.160`) de los **libros de mantenimiento** (`ML.A.305`).
4. **Precisiones de `Part-ML` (`cap09:21-51`):**
   - `ML.A.901(c)` incluye también a la **autoridad competente (AESA)** y a organizaciones **Parte 145** (con la inspección anual/100 h) como emisores de ARC; el certificador independiente sólo puede emitirlo durante la anual/100 h en operación **no DEC**.
   - `ML.A.902(b)` párr. 2 aclara que realizar **tareas de piloto-propietario no impide prorrogar el ARC** con la CAMO/CAO; y faltan las ventanas de anticipación de **90 días** (`ML.A.901(f)`, revisión completa) y **30 días** (`ML.A.902(a)(1)`, prórroga).
   - `ML.A.302`: el propietario sólo declara el AMP cuando **no** tiene CAMO/CAO contratada; el MIP admite tolerancia de **1 mes** (y **10 h** en TMG, `ML.A.302(d)(1)`).
   - Faltan las denominaciones oficiales **Certificado de Aptitud para el Servicio (CRS)** (`ML.A.801`) y licencia **Parte 66 categoría L** (`L1`/`L1C` planeadores, `L2`/`L2C` motoveleros, `66.A.3`), así como precisar cuándo un SB pasa a ser obligatorio (si una AD lo impone o si se incorpora al AMP).

**Impacto:** Evita respuestas incompletas en examen y aclara puntos de alta relevancia práctica (mando blanco con aro rojo, aeroclubes, piloto-propietario sin romper prórroga del ARC, formato electrónico y alumno en travesía solo).

**Evidencia:** `CS 22.780`, `AMC 22.780`, `AMC 22.1555(a)` (`easa-easy-access-rules-sailplanes-2022-11.pdf`, pp. 234, 268); EASA `SIB 2012-04`; `SAO.GEN.130(c),(e)`, `SAO.GEN.155(a)–(e)`, `SAO.GEN.160`, `SFCL.045(a)–(d)` (`reg-2018-1976-part-sao-sfcl-consol-2021-11-15.pdf`, pp. 11–14, 21–22); `AMC1 SAO.GEN.155(b)` y `AMC1 SAO.GEN.160` (`easa-easy-access-rules-sailplanes-2022-11.pdf`, pp. 38, 40); `ML.A.302(b),(d)`, `ML.A.305`, `ML.A.801`, `ML.A.901(c),(f)`, `ML.A.902(a),(b)` y `66.A.3` (`reg-1321-2014-aeronavegabilidad-part-ml-consol-2026-08-07.pdf`, pp. 148, 290–294, 300–305). Consulta: `2026-12-11`.

**Propuesta:** Incorporar estas precisiones de forma sintética en `cap05:58`, `cap07:48,62`, `cap08:29-76` y `cap09:21-51`, unificando el uso de *diario de a bordo* vs. *libros de mantenimiento* y alineando `glosario.qmd` y los mazos Anki correspondientes.

**Derivados afectados:** `glosario.qmd:108`, Anki (`cap05.yml`, `cap07.yml`, `cap08.yml`, `cap09.yml`), edición inglesa.

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-08.md`.

---

#### [TEC-10] Imprecisiones técnicas secundarias en `cap05`/`glosario`, `cap07`, `cap11` y `cap12` (Schempp-Hirth, cintado, lastre de agua y protección eléctrica `CS 22.1365`)

**Categoría:** técnica  
**Dimensiones afectadas:** técnica, normativa, seguridad, coherencia  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `glosario.qmd:9`, `cap07:44,65` (`cap07.yml:54`), `cap11:27-49`, `cap12:35-49,59` (`cap12.yml:19-43`)

> `glosario.qmd:9`: los aerofrenos de planeador, del tipo Schempp-Hirth, salen por arriba y por abajo y añaden además resistencia.  
> `cap07:44`: el cintado elimina fugas de aire que generan resistencia y ruido, y mejora bastante el rendimiento a baja velocidad.  
> `cap12:46`: * **Disyuntores (breakers)**: en planeadores con motor, por el alto consumo del arranque, se usan disyuntores que pueden rearmarse en vuelo.

**Problema:**
1. **Aerofrenos Schempp-Hirth (`glosario.qmd:9`):** En la gran mayoría de los planeadores modernos de fibra (ASK 21, Discus, LS4/8, ASW 24/28), los Schempp-Hirth salen **sólo por el extradós**, exactamente como enseña la propia foto `08-cap05-8-5-3-1-el-aerofreno.png` en `cap05:33`.
2. **Cintado de juntas (`cap07:44,65`, `cap07.yml:54`):** Sellar juntas reduce fugas de presión y resistencia parásita/de interferencia en **todo** el rango de velocidades, con especial impacto a **alta velocidad** (resistencia parásita $\propto V^2$), no sólo «a baja velocidad».
3. **Omisiones operacionales en lastre con agua (`cap11:27-49`):** Faltan (a) el límite de presión de prueba de `0,20 bar` (`CS 22.892`: riesgo de reventar tanques/delaminar alas al llenar con manguera de red a 2–4 bar); (b) la obligatoriedad de termómetro de aire exterior **OAT** (`CS 22.1303(d)`) y que sólo se admiten **aditivos anticongelantes aprobados en el AFM** (`CS 22.897`); (c) la **primera acción inmediata ante vaciado asimétrico** —**cerrar de inmediato las válvulas** para frenar la asimetría— y mantener el ala pesada alta en la toma; (d) el accionamiento simultáneo (`AMC 22.895(a)(1)`); y (e) la **advertencia crítica de CG atrasado** si queda agua en el tanque de cola tras vaciar las alas (`AMC 22.895(a)(2)`, presente en `cap04:55` pero ausente en `cap11:47-49`).
4. **Protección eléctrica y balance en `cap12` (`cap12:35-49,59`):** (a) No distingue fusible principal (tramo sin proteger `≤ 0,5 m` desde el borne, `AMC 22.1365(c)`) de protecciones individuales por circuito esencial (`CS 22.1365(b)`: un mismo fusible no puede proteger más de un circuito esencial); (b) los disyuntores de panel no existen «por el alto consumo del arranque» (el motor de arranque se conmuta vía relé/solenoide de alta corriente), sino para proteger circuitos individuales rearmables; (c) en `cap12:49` falta advertir **apagar el interruptor/equipo antes de cambiar el fusible y usar exactamente el mismo amperaje**; y (d) `−20 ºC` en `cap12:59` y `cap12.yml:43` no aparece en el cuerpo (`cap12:37`), donde vendría muy bien un breve cálculo realista de consumo acumulado de cabina (`~1,5 A`).

**Impacto:** Imprecisiones físicas localizadas y ausencia de criterios técnicos preventivos de alto valor en pista (llenado a baja presión, cerrar válvulas ante asimetría, no retener agua en cola, mismo amperaje en fusibles).

**Evidencia:** `FAA-H-8083-13B` (2024, cap. 2, p. 2-2); EASA *Easy Access Rules for Sailplanes* (`easa-easy-access-rules-sailplanes-2022-11.pdf`): `CS 22.892`, `22.895`, `AMC 22.895(a)`, `22.897` (pp. 240–241), `CS 22.1303(d)` (p. 255), `CS 22.1365(a)–(c)` y `AMC 22.1365(c)` (p. 259). Consulta: `2026-12-11`.

**Propuesta:** Aplicar estos cuatro ajustes focalizados en `glosario.qmd:9`, `cap07:44,65`, `cap11:27-49` y `cap12:35-49`, y actualizar las tarjetas correspondientes en `cap07.yml`, `cap11.yml` y `cap12.yml`.

**Derivados afectados:** `glosario.qmd:9`, `cap07.yml:54`, `cap11.yml`, `cap12.yml`, edición inglesa.

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-08.md`.

---

#### [PED-01] Procedimiento incompleto ante tren retráctil que no sale (`cap03`) — requiere criterio `FI(S)`

**Categoría:** pedagógica  
**Dimensiones afectadas:** pedagogía, técnica, seguridad  
**Severidad:** media  
**Confianza:** moderada  
**Verificación:** requiere experto  
**Ubicación:** `08-aeronave-sistemas/cap03-tren-de-aterrizaje-ruedas-neumaticos-y-frenos.qmd:25,53,64`; `tools/anki/mazos/08-aeronave-sistemas/cap03.yml:48-54`

> `cap03:53`: ¿Y si el tren no sale? Si el mando está agarrotado, a veces un tirón suave (un picado y una recogida) ayuda a que la gravedad fuerce la extensión. Y si al final tienes que aterrizar con el tren dentro, hazlo sobre hierba: los daños suelen quedarse en raspones del gelcoat del fuselaje, sin comprometer la seguridad del piloto.

**Problema:** Presenta la maniobra de carga g («un picado y una recogida») sin los pasos previos obligatorios (consultar el AFM, verificar pestillo y ausencia de objetos obstruyendo la palanca, respetar la velocidad máxima de operación del tren $V_{LO}$ de `CS 22.729`), omite el escenario más peligroso —un tren **a medio salir sin blocar**, que puede colapsar y perforar el fuselaje (si no bloca abajo, muchos AFM prescriben recogerlo completamente)— y no advierte de la **ausencia de freno de rueda** en la carrera sobre hierba.

**Impacto:** El piloto alumno puede intentar aplicar g sin comprobar primero el bloqueo o la $V_{LO}$, o aterrizar con un tren parcialmente salido y sin blocar.

**Evidencia:** `CS 22.729` (*Retracting mechanism*, `easa-easy-access-rules-sailplanes-2022-11.pdf`, p. 231). La secuencia concreta de desbloqueo en vuelo depende de la geometría del mecanismo y del AFM, por lo que requiere validación de un `FI(S)`. Consulta: `2026-12-11`.

**Propuesta:** Solicitar a un `FI(S)` la redacción validada de la secuencia: (1) verificar pestillo, obstrucciones y procedimiento del AFM; (2) sólo si el AFM no lo contraindica y por debajo de $V_{LO}$, intentar ayuda con carga g suave; (3) si el tren no bloca abajo, retraerlo por completo antes de tomar; (4) aterrizar sobre hierba a mínima velocidad, arneses ceñidos y previendo mayor distancia de rodaje sin freno.

**Derivados afectados:** resumen (`cap03:64`), Anki (`cap03.yml:48-54`), edición inglesa.

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-08.md` tras validación de `FI(S)`.

---

#### [PED-02] Otras desalineaciones cuerpo–post-it–Anki en `cap03`, `cap04`, `cap05` y `cap06`, y lectura guiada pendiente en `cap07`

**Categoría:** pedagógica  
**Dimensiones afectadas:** pedagogía, coherencia, técnica  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `cap03:61-62` (`cap03.yml:29,37-38`), `cap04:35,55` (`cap04.yml:45-49`), `cap05:68` (`cap05.yml:19`), `cap06:32,96`, `cap07:30-32,48-52`

> `cap03:61-62`: la única suspensión es el neumático y tu cojín [...] de disco (eficaces, pero pueden calentarse) [...] Comprueba que frenan bien antes de despegar.  
> `cap04:55`: Cuidado: olvidar vaciarlo con un piloto ligero delante es una emergencia grave (CG peligrosamente atrasado).  
> `cap06:32`: Indica la altura sobre una referencia (QNH o QFE).

**Problema:**
1. **`cap03:61-62` y `cap03.yml:29,37-38`:** Introducen tres ideas ausentes del cuerpo: «y tu cojín» (la espuma absorbente de energía del asiento protege la columna ante impactos, no es suspensión del tren), «comprueba que frenan bien antes de despegar» (falta en el cuerpo) y «de disco (eficaces, pero pueden calentarse)» —que invierte la física frente al freno de tambor, pues el disco disipa mejor el calor y sufre menos *fade* térmico—.
2. **`cap04:55` y `cap04.yml:45-49`:** Introducen «pesas en la deriva» y el aviso de seguridad por olvidar vaciar el lastre de cola sin haberlos tratado en `cap04:35` (y restringiendo el peligro a pilotos ligeros, cuando puede sacar de límites el CG con cualquier piloto; falta además mencionar el olvido del carro de cola / *tail dolly*).
3. **`cap05:68` y `cap05.yml:19`:** «Revisa holguras, tensión y deshilachados en la inspección» aparece en el resumen y Anki pero no se enseña en el desarrollo de `cap05`.
4. **`cap06:32,96`:** El cuerpo llama «altura» tanto a QNH como a QFE sin explicarlos (QNH mide **altitud** sobre el nivel del mar; QFE, **altura** sobre el campo; 1013 hPa, altitud de presión), y la explicación aparece por primera vez en el post-it y Anki.
5. **`cap07:30-32,48-52`:** `@fig-08-cap07-conectores-mandos` es una figura excelente del conector L'Hotellier (orificio de inspección despejado vs. mal cerrado), pero el texto no enseña a leerla ni menciona que existen manguitos de bloqueo alternativos aprobados (Wedekind, Uerlings, LS). Y en el PCC conviene dejar explícito que cubre **todas** las superficies (alerones, profundidad, aerofrenos, flaps, dirección) y se realiza **también con conexiones automáticas**.

**Impacto:** El resumen deja de funcionar como síntesis fiel del capítulo y desaprovecha oportunidades claras de consolidación en inspección prevuelo y montaje.

**Evidencia:** Contraste interno línea a línea entre desarrollo, post-it y `cap03.yml`–`cap07.yml`; `SERA` art. 2 (altitud vs. altura); inspección visual de `08-cap07-conectores-mandos.jpg`. Consulta: `2026-12-11`.

**Propuesta:** Eliminar «pero pueden calentarse» y «y tu cojín» en `cap03` y `cap03.yml`; pasar al cuerpo la comprobación prevuelo del freno (`cap03`), el riesgo del lastre de cola y del *tail dolly* (`cap04`), los puntos de inspección de varillas/cables (`cap05`) y la distinción QNH/QFE/1013 (`cap06`); y añadir dos frases en `cap07` guiando la lectura de `@fig-08-cap07-conectores-mandos` y precisando el alcance total del PCC.

**Derivados afectados:** `cap03.yml`, `cap04.yml`, `glosario.qmd:93`, edición inglesa.

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-08.md`.

---

#### [PED-03] Defectos visuales, idioma extranjero o desalineación en seis figuras secundarias (`cap01`, `cap06`, `cap09`, `cap11`, `cap14`)

**Categoría:** pedagógica  
**Dimensiones afectadas:** pedagogía, coherencia, técnica  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `cap01:73`, `cap06:57,85`, `cap09:53`, `cap11:29`, `cap14:57`

> `08-cap01-8-1-2-1-cabina-de-un-planeador.png`, `08-cap06-8-6-4-2-anemometro.png`, `08-cap06-4-2-ver-y-evitar.png`, `08-cap09-ciclo-mantenimiento.jpg`, `08-cap11-lastre-agua.jpg`, `08-cap14-equipo-supervivencia.jpg`

**Problema:** La inspección visual de las demás figuras detecta seis defectos de acabado o coherencia:
1. **`08-cap01-8-1-2-1-cabina-de-un-planeador.png` (`cap01:73`):** La leyenda 1–17 omite el **anemómetro** (no aparece nombrado), dibuja el compensador (`1`) en azul oscuro en vez de verde y pone en rojo ambos mandos de cúpula (`3` y `16`).
2. **`08-cap06-8-6-4-2-anemometro.png` (`cap06:57`):** Captura de pantalla de un indicador digital multifunción (LXNAV ADI2) con un rótulo de depuración **`60 fps`** abajo y múltiples indicaciones no explicadas en el texto (`W-1`, `W-2`, raya azul, `1960` sin unidad, `OAT 27 °C`, `-5.95 m/s`), generando sobrecarga cognitiva justo al enseñar los 4 arcos básicos.
3. **`08-cap06-4-2-ver-y-evitar.png` (`cap06:85`):** Aunque el esquema del display FLARM a la derecha está bien resuelto (corregido en v0.9.5), la foto de cabina a la izquierda muestra **diales corruptos por IA** (`200 / 100 / 200 / 270`, `-00`, `13`, `16`) justo en el capítulo de Instrumentos.
4. **`08-cap09-ciclo-mantenimiento.jpg` (`cap09:53`):** Usa la sigla antigua **`CoA en Vigor`** (cambiada a `CofA` en v0.9.5), dice «Emisión del ARC Anual» sin reflejar las prórrogas de `ML.A.902`, tiene flechas en sentidos enfrentados en el tramo inferior izquierdo y un logotipo IA borroso.
5. **`08-cap11-lastre-agua.jpg` (`cap11:29`):** Cartelas en inglés (`Drain valve closed` / `Drain valve open`), pie con «Manijas» y doble espacio (`del  sistema`), y muestra dos palancas independientes sin explicarlas en el cuerpo.
6. **`08-cap14-equipo-supervivencia.jpg` (`cap14:57`):** Incluye `Primeros auxilios` (ausente del texto `cap14:52-55`), dibuja la PLB con aspecto de emisora VHF portátil y omite el silbato y el móvil/powerbank citados en el cuerpo.

**Impacto:** Restan nitidez pedagógica y credibilidad visual en capítulos muy descriptivos.

**Evidencia:** Inspección visual directa de los seis archivos de imagen el `2026-12-11`.

**Propuesta:** Limpiar o sustituir progresivamente estas figuras (priorizando `08-cap09-ciclo-mantenimiento.jpg` por `CoA`, `08-cap06-8-6-4-2-anemometro.png` por un anemómetro analógico limpio tipo Winter con los arcos de `AMC 22.1545 Fig. 1` o borrando `60 fps`, traduciendo las cartelas de `08-cap11-lastre-agua.jpg` y alineando `08-cap14-equipo-supervivencia.jpg` con el texto).

**Derivados afectados:** las seis imágenes, edición inglesa (`en/08-aircraft-general-knowledge/imagenes/`).

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-08.md`.

---

#### [COH-02] 21 de 22 figuras huérfanas (sin `@fig-`), 2 imágenes sobrantes en disco y subíndices planos en Anki

**Categoría:** coherencia  
**Dimensiones afectadas:** coherencia, pedagogía  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `08-aeronave-sistemas/cap01`–`cap06`, `cap08`–`cap14`; `08-aeronave-sistemas/imagenes/`; `tools/anki/mazos/08-aeronave-sistemas/cap02.yml`, `cap06.yml`, `cap08.yml`, `cap10.yml`, `cap12.yml`

> `introduccion.qmd:44`: los dibujos y esquemas van numerados y se citan desde el texto, de modo que puedes ir directo a la figura y volver.

**Problema:**
1. **Figuras huérfanas:** De las **22 figuras** insertadas en `cap01`–`cap14`, **21 no se citan desde el texto con `@fig-...`** (únicamente `cap07:30` cita `@fig-08-cap07-conectores-mandos`), contradiciendo directamente `introduccion.qmd:44` e impidiendo que el lector sepa en qué punto del argumento consultarlas.
2. **Imágenes sin usar en disco:** Permanecen en `08-aeronave-sistemas/imagenes/` dos archivos no referenciados (`08-cap05-sistema-mandos.jpg` y `08-cap06-panel-pitot.jpg`, este último un corte de la cápsula del anemómetro útil para `cap06` si se corrigen sus 6 tildes faltantes: `Transmision Mecanica`, `Capsula Elastica`, `P.estatica`, `P. dinamica`) y el subdirectorio oculto `.ilustra-backup/`.
3. **Formato en Anki:** Se usa notación plana `V_NE` (`cap02.yml:48,50`, `cap06.yml:37,38`, `cap08.yml:16`) y `V_RA` (`cap06.yml:36,37`) en vez de `V<sub>NE</sub>` / `V<sub>RA</sub>`, y el ordinal `ºC` en `cap10.yml:61` y `cap12.yml:43` (también en `cap12.qmd:59`) en vez de `°C`.

**Impacto:** Rompe la navegación texto–figura prometida en la introducción, deja basura gráfica en el repositorio y empobrece la presentación tipográfica de las tarjetas Anki.

**Evidencia:** Verificación automática sobre los 14 `.qmd`, `08-aeronave-sistemas/imagenes/` y los 14 ficheros YAML de `tools/anki/mazos/08-aeronave-sistemas/`. Consulta: `2026-12-11`.

**Propuesta:** Añadir citas `@fig-...` en el cuerpo de todos los capítulos para las figuras que se conserven; decidir si `08-cap06-panel-pitot.jpg` se corrige y se integra en `cap06` y retirar las imágenes no usadas (y `.ilustra-backup/`); y normalizar `<sub>` y `°C` en los mazos Anki.

**Derivados afectados:** `cap01`–`cap06`, `cap08`–`cap14`, `tools/anki/mazos/08-aeronave-sistemas/`, edición inglesa.

**Acción editorial al aplicar:** registrar en `[En curso]` de `CHANGELOG-08.md`.

---

#### [SYL-03] Apéndice del syllabus sin formato de examen (`AMC1 SFCL.135`) y propagación confirmada al banco de examen y edición inglesa

**Categoría:** syllabus  
**Dimensiones afectadas:** syllabus, coherencia  
**Severidad:** media  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** `08-aeronave-sistemas/apendice-syllabus-oficial-easa---conocimientos-generales-de-la-aeronave.qmd:1-28`; `examenes/lecciones/08-*`; `examenes/oficial/08-aeronave-examen-50.md`; `en/08-aircraft-general-knowledge/`

> `apendice-syllabus:3`: El siguiente programa de estudios (Syllabus) corresponde a la asignatura de **Conocimientos Generales de la Aeronave, Estructura, Sistemas y Equipo de Emergencia** para la obtención de la licencia de piloto de planeador (SPL), conforme al AMC1 SFCL.130.

**Problema:**
1. El apéndice reproduce con fidelidad los 14 epígrafes de `AMC1 SFCL.130`, pero omite el formato oficial del examen teórico establecido en **`AMC1 SFCL.135(c)`**: **10 preguntas** de opción múltiple, **20 minutos**, mínimo **75 %** para aprobar (`SFCL.135(c)(1)`), con posibilidad de examen combinado de las 4 asignaturas específicas (`40 preguntas`, `80 min`, exigiendo `≥ 75 %` en cada una).
2. Varios hallazgos confirmados del libro se encuentran propagados tanto a la edición inglesa (`en/08-aircraft-general-knowledge/`) como al banco de examen local (`examenes/lecciones/08-aeronave-leccion-02/04/09/10/13.md` y `examenes/oficial/08-aeronave-examen-50.md`: «carga de rotura que parte la estructura», «lastre fijo», «CofA vitalicio», «300 m» sin AGL, «shock cooling» y «150 m AGL»).

**Impacto:** El alumno no dispone en el apéndice del formato oficial del examen de esta asignatura, y si no se sincronizan los derivados al corregir el libro quedarán respuestas discordantes en los tests y en la edición inglesa.

**Evidencia:** EASA *Easy Access Rules for Sailplanes* (`easa-easy-access-rules-sailplanes-2022-11.pdf`), `AMC1 SFCL.135(c)` (p. 77); rastreo con `grep` en `examenes/` y `en/08-aircraft-general-knowledge/`. Consulta: `2026-12-11`.

**Propuesta:** Añadir al apéndice un párrafo breve con el formato oficial del examen (`AMC1 SFCL.135(c)`: 10 preguntas, 20 minutos, 75 % de aciertos) y planificar la sincronización del banco de examen local y de la edición inglesa al aplicar las correcciones del libro.

**Derivados afectados:** `apendice-syllabus`, `examenes/lecciones/08-*`, `examenes/oficial/08-aeronave-examen-50.md`, `en/08-aircraft-general-knowledge/`.

**Acción editorial al aplicar:** añadir descripción en `[En curso]` de `CHANGELOG-08.md`.

---

### Baja

#### [ED-01] Accesibilidad (`fig-alt`), ortotipografía menor, terminología y bibliografía

**Categoría:** coherencia  
**Dimensiones afectadas:** coherencia, pedagogía  
**Severidad:** baja  
**Confianza:** alta  
**Verificación:** confirmado  
**Ubicación:** varios ficheros de `08-aeronave-sistemas/`

| Ubicación | Texto / situación actual | Corrección propuesta |
| --- | --- | --- |
| `cap02`–`cap14` (19 de 22 figuras) | Sólo las 3 figuras de `cap01` llevan `fig-alt="..."` | Añadir `fig-alt` descriptivo a las 19 figuras restantes para accesibilidad y EPUB. |
| `cap02:19`, `cap05:50,72`, `cap06:93`, `cap08:74`, `cap09:20,33,51,59`, `cap11:57` | Uso frecuente de «el avión» al referirse al planeador | Unificar a «el planeador» o «el velero» (salvo cuando se contraste con aviones a motor). |
| `cap02:72`, `cap02:25,34-35,48,71`, `cap12:30,61` | `3000h, 6000h`, `1g`, `+5,3g`, `15g`, `9g`, `7,5g`, `6g` sin espacio antes de unidad | Escribir con punto de millar y espacio: `3.000 h`, `6.000 h`, `1 g`, `+5,3 g`, `15 g`, `9 g`, `7,5 g`, `6 g` (como ya hace `cap02.yml` y `cap12.yml`). |
| `cap11:29` | `![Manijas del  sistema de lastre de agua compartimentado]` | Corregir doble espacio y sustituir «Manijas» por «Palancas» o «Mandos». |
| `cap12:59` y `cap14:26,62` | `-20 ºC` (ordinal) y `121.5 MHz` (punto decimal anglosajón) | Corregir a `−20 °C` y `121,5 MHz` (como ya usa `cap14.yml:19`). |
| `cap01:73`, `cap07:32`, `cap10:70` y `cap14:46` | 3 pies de figura terminan en punto y 19 no; `cap14:46` usa mayúsculas anglosajonas (`Sistema de Demanda de Pulso Electrónico`) | Homogeneizar sin punto final en todos los pies y en minúsculas españolas (`Sistema de demanda de pulso electrónico (EDS)`). |
| `cap05:36,41,71` y `glosario.qmd:66` | Flaps «solo en veleros de rendimiento / alta competición»; omite leve subida de velocidad de pérdida al abrir aerofrenos | Matizar que algunos veleros escuela (p. ej. L-13 Blaník) y TMG también llevan flaps de aterrizaje, y anotar el ligero incremento de $V_S$ al desplegar aerofrenos. |
| `apendice-syllabus-oficial-easa---conocimientos-generales-de-la-aeronave.qmd:1` | `# Syllabus oficial EASA - conocimientos generales de la aeronave` | Usar raya y mayúscula: `# Syllabus oficial EASA — Conocimientos generales de la aeronave`. |
| `bibliografia.qmd:24-39` | No incluye **Reglamento (UE) n.º 748/2012 (Part-21)**, **Reglamento de Ejecución (UE) 2023/1770** (8,33 kHz / Modo S) ni **CS-ETSO (`ETSO-C23`)** | Añadir esas tres referencias a la bibliografía común de la colección (fundamentan `cap06`, `cap08`, `cap09` y `cap13`). |

**Derivados afectados:** edición inglesa (`en/08-aircraft-general-knowledge/`), `bibliografia.qmd` (si se propaga a los 9 libros).

**Acción editorial al aplicar:** registrar en `[En curso]` de `CHANGELOG-08.md` si se aplica.

---

## Comprobaciones cuantitativas

| Ubicación | Datos y fórmula | Resultado recalculado | Valor publicado | Estado |
| --- | --- | --- | --- | --- |
| `cap02:23-25` | Factor de carga en viraje nivelado $n = 1/\cos\phi$ para `0°`, `30°`, `45°`, `60°`. | `1,000`; `1,1547 ≈ 1,15`; `1,4142 ≈ 1,41`; `2,000`. | `1g`, `1,15g`, `1,41g`, `2g` | **correcto** |
| `cap02:28` | Masa `500 kg` a `60°` ($n = 2$). | `500 × 2 = 1.000 kg`. | `1.000 kg` | **correcto** |
| `cap02:34-38` | Factores límite de maniobra `CS 22.337`. | Cat. U: `+5,3 / −2,65` en $V_A$, `+4,0 / −1,5` en $V_D$; Cat. A: `+7,0 / −5,0`. | `+5,3g / -2,65g`, `+4,0g / -1,5g`, `+7g / -5g` | **correcto** |
| `cap02:48` | Carga última con factor `1,5` (`CS 22.303`) sobre `+5,3 g`. | `5,3 × 1,5 = 7,95 g` (redondeado a 1 decimal: `8,0 g`). | `unos 8,0g` | **parcial** *(aritmética aproximada correcta; definición de carga última incorrecta: `TEC-01`)* |
| `cap02:66` (`08-cap02-diagrama-vn.jpg`) | Posición de `V_G = 154 MPH` y `Cond 3 Pos. Gust L.F. = 3.55` sobre los ejes del gráfico. | `V_G` trazada en `~167 mph`; `Cond 3` trazado en `~+5,6 g`; ráfaga `24 fps = 7,32 m/s` (≠ `15 m/s` de CS-22). | `V_G = 154 MPH`, `L.F. = 3.55` | **incorrecto** *(`TEC-02`)* |
| `cap04:43` (`08-cap04-calculo-cg.jpg`) | `303,5 × 238,0`; `81,6 × 111,3`; `86,2 × 189,7`; suma `/ 471,3`. | `+72.233,0`; `+9.082,08`; `+16.352,14`; suma `+97.667,22`; CG `+207,23 cm`. | `+72.220,9`; `+9.083,4`; `+16.352,1`; suma `+97.656,4`; CG `+207,2` | **incorrecto** *(conversión independiente desde `lb`/`in` rompe el producto: `TEC-02`)* |
| `cap06:40,44` | Límites inferiores de arcos blanco y verde (`CS 22.1545(c)-(d)`). | Blanco: `1,1 V_S0`; Verde: `1,1 V_S1` (a masa máxima). | `1,1 veces la velocidad de pérdida` | **correcto** *(faltan condiciones de masa/configuración: `NOR-02`)* |
| `cap11` (referencia física) | Paso de `370 kg` a `500 kg` (+130 L): $V \propto \sqrt{m}$, $E_k = \frac{1}{2}mV^2 \propto m^2$; `CS 22.892` presión `0,20 bar`. | Velocidades y mínimo descenso: `+16,2 %`; energía cinética al aterrizar: `+82,6 %`; `0,20 bar ≈ 2,04 m H₂O`; expansión hielo: `+9,1 %`. | — | **referencia de auditoría** *(fundamenta `TEC-07` y `TEC-10`)* |
| `cap12:30` | Fuerzas de inercia últimas `CS 22.561(b)(1)` y `(d)`. | Adelante `15,0 g`, abajo `9,0 g`, arriba `7,5 g`, lateral `6,0 g`. | `15g`, `9g`, `7,5g`, `6g` | **correcto** |
| `cap12:35,37` | Autonomía ideal `12 Ah / 1 A`; pérdida térmica a `0 °C`. | `12 h` ideales (sin Peukert); a `0 °C`, `~80 %` de capacidad (`9,6 Ah` nominales). | `12 horas`, `en torno al 80 %` | **correcto** |
| `cap13:49` | Altura mínima de salto `150 m` vs. abandono `100 m` + apertura `50–90 m`. | `100 + 50 = 150 m` (margen `0 m`); `100 + 90 = 190 m` (**`−40 m`**, impacto antes de inflado completo). | `150 metros para un salto con garantías` | **incorrecto** *(`TEC-09`)* |
| `apendice-syllabus` | Formato oficial `AMC1 SFCL.135(c)` y aprobado `SFCL.135(c)(1)`. | `10 preguntas`, `20 min`, mínimo `75 %` (`≥ 8/10` aciertos). | *(omitido)* | **ausente** *(`SYL-03`)* |

---

## Rastreo de derivados

| Ruta | Proposición y ámbito | Origen canónico | Estado | Motivo |
| --- | --- | --- | --- | --- |
| `tools/anki/mazos/08-aeronave-sistemas/cap01.yml` | 10 tarjetas vivas (materiales, gelcoat/PU, larguero, sándwich, ganchos, cúpula) | `cap01` | **comprobado sin cambio** | Completamente alineado con la reforma `0.9.6` de `cap01`. |
| `tools/anki/mazos/08-aeronave-sistemas/cap02.yml:24-29,48-50` | Carga última «parte la estructura»; `V_NE` en texto plano | `cap02` | **afectado** | Arrastra `TEC-01` y `COH-02`. |
| `tools/anki/mazos/08-aeronave-sistemas/cap03.yml:29,37-38,48-54` | «Cojín», discos «se calientan», freno en prevuelo, tren que no sale | `cap03` | **afectado** | Arrastra `PED-01` y `PED-02`. |
| `tools/anki/mazos/08-aeronave-sistemas/cap04.yml:12-17,38-58` | Masa sin agua, «lastre fijo», lastre de cola sólo piloto ligero, `SAO.POL.100` | `cap04` | **afectado** | Arrastra `TEC-03`, `NOR-01` y `PED-02`. |
| `tools/anki/mazos/08-aeronave-sistemas/cap05.yml:19,21-32,52` | Inspección ausente del cuerpo, `AMC 22.780`, flaps «sólo rendimiento» | `cap05` | **afectado** | Arrastra `NOR-04`, `PED-02` y `ED-01`. |
| `tools/anki/mazos/08-aeronave-sistemas/cap06.yml:12-40,56-68` | Bloqueos pitot-estática, arco blanco ausente, triángulo amarillo sin «mínima», `V_RA`/`V_NE` planos, luces atribuidas a `SAO.IDE.105` | `cap06` | **afectado** | Arrastra `TEC-04`, `NOR-02` y `COH-02`. |
| `tools/anki/mazos/08-aeronave-sistemas/cap07.yml:19,54,57-64` | PCC «obligatorio», cintado «a baja velocidad», carga suelta ausente del cuerpo | `cap07` | **afectado** | Arrastra `COH-01`, `NOR-04` y `TEC-10`. |
| `tools/anki/mazos/08-aeronave-sistemas/cap08.yml:16,21-40,54` | **`sin-arc-no-hay-seguro`: «No cubre nada.»**; `V_NE` plano; `SAO.GEN.155` «en tierra»; «diario técnico» | `cap08` | **afectado** | Arrastra `COH-01`, `NOR-04` y `COH-02`. |
| `tools/anki/mazos/08-aeronave-sistemas/cap09.yml:12-72` | DI y reporte de defectos ausentes del cuerpo; CofA «vitalicio»; `ML.A.803` sólo propietario/lista en Apéndice II; prórroga ARC sin excepción piloto-propietario | `cap09` | **afectado** | Arrastra `NOR-03`, `COH-01` y `NOR-04`. |
| `tools/anki/mazos/08-aeronave-sistemas/cap10.yml:12-67` | `300 m` sin AGL, *shock cooling* invertido, «Drenarlo», engelamiento rango excluyente y `ºC` | `cap10` | **afectado** | Arrastra `COH-01`, `TEC-06` y `COH-02`. |
| `tools/anki/mazos/08-aeronave-sistemas/cap11.yml:12-46` | Polar sólo «a la derecha», «no diseñado para aterrizar con agua», falta acción cerrar válvulas | `cap11` | **afectado** | Arrastra `TEC-07` y `TEC-10`. |
| `tools/anki/mazos/08-aeronave-sistemas/cap12.yml:12-43` | Comparativa Pb/`LiFePO4`, fusible único/mismo amperaje, `−20 ºC` ausente del cuerpo | `cap12` | **afectado** | Arrastra `TEC-08`, `TEC-10` y `COH-02`. |
| `tools/anki/mazos/08-aeronave-sistemas/cap13.yml:39-47` | Aritmética rota de `150 m` (`100 + 50–90 m`); falta `ETSO-C23` y línea estática | `cap13` | **afectado** | Arrastra `TEC-09`. |
| `tools/anki/mazos/08-aeronave-sistemas/cap14.yml` | 4 tarjetas vivas (ELT/PLB, `SAO.OP.150`, EDS, supervivencia) | `cap14` | **afectado** *(incompleto por `SYL-01`)* | Las 4 tarjetas existentes son correctas, pero faltan tarjetas de `8.14` (*NOAH*, gancho Röger, `CS 22.807`). |
| `05-principios-vuelo/glosario.qmd:69` y `06-procedimientos-operativos/glosario.qmd:51` | Definición de *Flutter* («al superar la V~NE~») | glosario común | **afectado** | Replica `TEC-01`. |
| `06-procedimientos-operativos/cap08-uso-y-aterrizaje-con-paracaidas-de-emergencia.qmd:28-34,44` | Aritmética de `150 m` y palanca de cúpula «roja o amarilla» | Libro 06 `cap08` | **afectado** *(ya auditado en Libro 06)* | Coordinar corrección con `TEC-09` de `cap13`. |
| `en/08-aircraft-general-knowledge/cap02..14`, `glossary.qmd` e `imagenes/` | Traducción inglesa y figuras | `08-aeronave-sistemas/` | **afectado** | Replica `TEC-01`–`TEC-09`, `NOR-01`–`NOR-04`, `SYL-01`–`SYL-03`, `COH-01`–`COH-02`. |
| `examenes/lecciones/08-aeronave-leccion-01..14.md` y `examenes/oficial/08-aeronave-examen-50.md` | Preguntas derivadas de post-it (`leccion-02:245-251`, `leccion-04:186-221`, `leccion-09:104-128`, `leccion-10:73-79`, `leccion-13:251`, `examen-50:245-251,455-472,1373-1400,1543,1918-1968`) | post-it de `08-aeronave-sistemas/` | **afectado** *(local, no va a remoto)* | Revisar tras actualizar post-it y regenerar `make web-json` / `make lecciones-check`. |
| Remisiones entrantes (`01/cap02:10,31,41,74`, `05/cap02:56`, `07/cap01:89`) y salientes de Libro 08 (`cap02`, `cap04`, `cap06`, `cap08`–`cap11`, `cap13`, `cap14`) | Enlaces cruzados entre Libros 01, 02, 05, 06, 07, 08 y 09 | colección | **comprobado sin cambio** | Todas las remisiones salientes y entrantes apuntan al libro y capítulo exactos. |

---

## Cobertura del syllabus (`AMC1 SFCL.130`, ED Decision 2020/004/R)

| Epígrafe oficial | Estado | Evidencia en el libro | Observación |
| --- | --- | --- | --- |
| **8.1.** Airframe | **cubierto** | `cap01:1-107` | Muy buena cobertura (composites, madera/tela, metal, gelcoat/PU, larguero, sándwich, cúpula, ganchos Tost y `CS 22.711/713`). Sólo citar sus 3 figuras (`COH-02`) y retocar leyenda de cabina (`PED-03`). |
| **8.2.** System design, loads and stresses | **parcial** | `cap02:1-76` | Cubre factor de carga en viraje, categorías U/A (`CS 22.337`), factor 1,5 (`CS 22.303`), fatiga y *flutter*. Corregir carga última (`TEC-01`), sustituir diagrama V-n (`TEC-02`) y añadir 5 esfuerzos, ráfagas y `CS 22.345` (`SYL-02`). |
| **8.3.** Landing gear, wheels, tyres and brakes | **parcial** | `cap03:1-66` | Cubre fijo/retráctil, elemento fusible, patín/rueda de cola y frenos. Corregir figura (`TEC-02`), validar emergencia de tren atascado (`PED-01`), limpiar post-it (`PED-02`) y añadir neumáticos, marca de deslizamiento, `CS 22.1557(e)` y `CS 22.729` (`SYL-02`). |
| **8.4.** Mass and balance | **parcial** | `cap04:1-57` | Cubre MTOW, límites CG, placa de cabina y lastre. Corregir *non-lifting parts* y «lastre fijo» (`TEC-03`), añadir `SAO.POL.100` y `SAO.GEN.130(d)(4)` (`NOR-01`), corregir figura (`TEC-02`) y pasar lastre de cola/*tail dolly* al cuerpo (`PED-02`). |
| **8.5.** Flight controls | **cubierto** | `cap05:1-75` | Cubre mandos primarios, transmisión, aerofrenos, flaps, compensador, código de colores `CS 22.780` y comprobación de libertad/sentido. Corregir flecha de `08-cap05-8-5-3-2-flaps.png` (`TEC-02`), añadir `AMC 22.780` (`NOR-04`), corregir Schempp-Hirth en glosario (`TEC-10`) y pasar inspección al cuerpo (`PED-02`). |
| **8.6.** Instruments | **parcial** | `cap06:1-100` | Cubre tomas pitot-estática, trío básico, arcos, `SAO.IDE.105`, vario TE y noción de aviónica. Corregir bloqueos (`TEC-04`), triángulo amarillo/`SAO.IDE.110` (`NOR-02`), figura de vario TE (`TEC-02`), figuras ADI2/FLARM (`PED-03`) y añadir principio físico, `8,33 kHz`, Modo S/TMZ, limitaciones de FLARM y brújula (`SYL-02`). |
| **8.7.** Rigging of aircraft, connection of control surfaces | **cubierto** | `cap07:1-68` | Cubre secuencia de montaje, conexiones automáticas y L'Hotellier, bulones, cintado y PCC. Pasar carga suelta al cuerpo (`COH-01`), matizar estatus legal del PCC (`NOR-04`), corregir efecto del cintado (`TEC-10`) y explicar `@fig-08-cap07-conectores-mandos` + alcance total del PCC (`PED-02`). |
| **8.8.** Manuals and documents | **cubierto** | `cap08:1-77` | Cubre AFM, división a bordo/aeródromo (`SAO.GEN.155`), listas de chequeo y diario. Rehacer `08-cap08-documentos-bordo.jpg` (`TEC-05`), corregir Anki «No cubre nada» (`COH-01`) y completar detalles de `SAO.GEN.155`/`160` y `SFCL.045` (`NOR-04`). |
| **8.9.** Airworthiness and maintenance | **parcial** | `cap09:1-64` | Cubre CofA/ARC, Part-ML/Part-CAO, MIP (`ML.A.302`), piloto-propietario y AD/SB. Corregir CofA y `ML.A.803`/Apéndice II (`NOR-03`), incorporar DI y defectos (`ML.A.403`) al cuerpo (`COH-01`), completar `Part-ML`/`Part-66 L` (`NOR-04`) y actualizar `CoA` en figura (`PED-03`). |
| **8.10.** Airframe, engines and propellers | **parcial** | `cap10:1-86` | Cubre turbo/autolanzable/TMG, 2T/4T/FES, magnetos, carburación, combustible, mástil y paso fijo/variable. Corregir *shock cooling*, `300 m AGL`, reserva `30–45 min`, `SAO.OP.125/145` y MAP (`COH-01`, `TEC-06`), y añadir `SFCL.150/155`, puesta en bandera, interfaz célula-motor, refrigeración, lubricación y mezcla (`SYL-02`). |
| **8.11.** Water ballast systems | **parcial** | `cap11:1-60` | Cubre función, componentes, llenado/vaciado, hielo, asimetría y lastre de cola. Corregir error aerodinámico y `CS 22.473` (`TEC-07`), añadir `0,20 bar`, OAT, aditivos AFM, cierre inmediato de válvulas y riesgo de CG atrasado en cola (`TEC-10`), y limpiar figura/pie (`PED-03`). |
| **8.12.** Batteries (performance and operational limitations) | **parcial** | `cap12:1-63` | Acerta en `CS 22.561(b)(1)/(d)`, Ah y frío básico. Rehacer figura en cortocircuito (`TEC-05`), corregir `SAO.OP.145` y química Pb/`LiFePO4`/BMS/carga `< 0 °C`/FES (`TEC-08`), y precisar `CS 22.1365`, disyuntores y balance eléctrico (`TEC-10`). |
| **8.13.** Emergency parachutes | **parcial** | `cap13:1-62` | Cubre cuidados UV/humedad, plegado, vida útil y ajuste del arnés. Rehacer figura de salto (`TEC-05`), corregir aritmética de `150 m` y secuencia, y añadir marco normativo (`ETSO-C23`/Part-SAO), línea estática (`CS 22.595`/`1561`) e inspección prevuelo (`TEC-09`). |
| **8.14.** Emergency bail-out aid | **ausente** | `cap14:1-66` | **Laguna crítica (`SYL-01`):** no trata ningún dispositivo de ayuda a la evacuación (`CS 22.807`, gancho Röger, sistema **NOAH**, asideros `200 daN`, escape invertido `AMC 22.807(a)`, BRS). Además sustituir SPOT X y figura IA de EDS (`TEC-05`) y alinear kit de supervivencia (`PED-03`). |

---

## Lo que funciona

- **Capítulo 1 como estándar editorial del volumen:** la reforma de v0.9.6 convirtió `cap01` en un capítulo modelo —preciso con el AFM y `CS 22.711/713`, realista con los indicios de inspección en madera/tela/aluminio/sándwich, honesto sobre la figura de cabina (`16` y `3` como configuración concreta), con `fig-alt` en sus 3 figuras y 10 tarjetas Anki completamente sincronizadas.
- **Excelente precisión en citas normativas clave ya consolidadas:** `CS 22.337` (factores `+5,3/−2,65`, `+4,0/−1,5` y `+7/−5`), `CS 22.780` (código de colores y reserva de amarillo y rojo), `CS 22.561(b)(1)/(d)` (fuerzas de retención `15/9/7,5/6 g` de la batería), `ML.A.302` (suelo anual en planeadores y `100 h`/anual sólo en TMG), `SAO.OP.150` + `AMC1` (cita literal española y límite de `18.000 ft` para cánula) y `SAO.GEN.155` (división a bordo vs. aeródromo).
- **Fotografías técnicas reales de alta utilidad didáctica:** el aerofreno extendido (`08-cap05-8-5-3-1-el-aerofreno.png`), el compensador de pestaña de un Grob (`08-cap05-8-5-3-2-el-compensador-trim-tab-en-ingle.png`), el conector L'Hotellier cerrado vs. incorrecto (`08-cap07-conectores-mandos.jpg`), la comparativa TMG vs. motor retráctil (`08-cap10-motor-retractil.jpg`) y el gancho de CG bajo el fuselaje (`08-cap01-planeador.png`) aportan gran realismo.
- **Limpieza técnica de la maqueta Typst y de las remisiones cruzadas:** `index.typ` compila sin referencias rotas (`@fig-`/`@tbl-`), renderiza los cuatro bloques `arco-*` de color en `cap06`, los cuatro preliminares comunes son idénticos byte a byte al libro 01 y todas las remisiones salientes y entrantes con los demás libros apuntan al capítulo exacto.

---

## Prioridades

1. **Prioridad 1 — Correcciones obligatorias antes de cerrar `1.0` (15 hallazgos altos):**
   - **Cobertura bloqueante de `cap14`:** redactar la sección de `8.14 Emergency bail-out aid` (`SYL-01`: `CS 22.807`, gancho Röger, sistema **NOAH**, asideros `200 daN`, escape invertido `AMC 22.807(a)`, BRS).
   - **Figuras graves (retirada provisional o sustitución):** `TEC-02` (5 figuras de `cap02`–`cap06`: V-n, tren, tabla CG, flecha de flaps y variómetro TE corrupto) y `TEC-05` (5 figuras de `cap08`–`cap14`: `ARC=CofA`, circuito en cortocircuito, salto sin cinturones/doble campana, SPOT X y EDS IA).
   - **Errores técnicos y normativos confirmados:** `COH-01` (corregir urgentemente `cap08.yml:40` «No cubre nada» y llevar al cuerpo las fugas de `cap07`, `cap09` y `cap10`), `TEC-01` (`CS 22.305` y *flutter* en glosarios 05/06/08), `TEC-03` (*non-lifting parts* y lastre desmontable), `NOR-01` (`SAO.POL.100`), `TEC-04` (bloqueos pitot-estática), `NOR-02` (triángulo amarillo «mínima», arco blanco en Anki y `SAO.IDE.105`/`110`), `NOR-03` (CofA `21.A.181` y `ML.A.803`/Apéndice II), `TEC-06` (*shock cooling*, `300 m AGL`, reserva `30–45 min`, `SAO.OP.125/145`, MAP), `TEC-07` (polar del lastre y `CS 22.473`), `TEC-08` (`SAO.OP.145` y química `LiFePO4`/BMS/carga `< 0 °C`), `TEC-09` (aritmética de `150 m`, `ETSO-C23` y línea estática) y `SYL-02` (lagunas de `8.2`, `8.3`, `8.6` y `8.10`).
2. **Prioridad 2 — Mejoras medias de alto retorno (7 hallazgos medios):**
   - `NOR-04` (`AMC 22.780`, PCC/`SIB 2012-04`, `SAO.GEN.155`/`160`, `SFCL.045(b)`, `Part-ML`/`Part-66 L`), `TEC-10` (Schempp-Hirth, cintado, `0,20 bar`/OAT/cierre de válvulas/cola en `cap11` y `CS 22.1365`/balance eléctrico en `cap12`), `PED-01` (secuencia ante tren atascado validada con `FI(S)`), `PED-02` (alinear cuerpo–post-it–Anki de `cap03`–`cap07`), `PED-03` (6 figuras secundarias), `COH-02` (citar las 21 figuras huérfanas con `@fig-`, limpiar imágenes no usadas y corregir `<sub>`/`°C` en Anki) y `SYL-03` (añadir `10 preg., 20 min` al apéndice y sincronizar `examenes/` y `en/`).
3. **Prioridad 3 — Ajustes menores (`ED-01`):** `fig-alt` en las 19 figuras restantes, unificación de «planeador» frente a «avión», espacios antes de unidades (`g`, `h`), comas decimales (`121,5 MHz`), pies de figura y ampliación de `bibliografia.qmd` con `Part-21`, `Reg. (UE) 2023/1770` y `CS-ETSO`.

---

## Pendiente de verificar (criterio de experto `FI(S)` / `FE(S)` / técnico `Part-66 L1/L2`)

- **Procedimiento ante tren retráctil que no sale (`cap03:53,64`, `PED-01`):** validar con un **`FI(S)`** la redacción segura que priorice AFM, pestillo y $V_{LO}$, advierta contra aterrizar con tren semibloqueado (recogerlo por completo si no bloca abajo) y contemple la pérdida de freno de rueda sobre hierba.
- **Altura mínima y secuencia de abandono en paracaídas (`cap13:41-49`, `TEC-09`):** acordar con un **`FI(S)` / `FE(S)`** una formulación aritméticamente coherente y unificada entre Libro 06 `cap08` y Libro 08 `cap13` (secuencia de 5 pasos con separación libre de la estructura y distinción entre pérdida de despliegue `~50–90 m` y umbral mínimo crítico `~150 m AGL`).
- **Contenidos prácticos de `8.14 Emergency bail-out aid` (`cap14`, `SYL-01`):** revisar con un **`FI(S)`** o técnico **`Part-66 L1/L2`** la exposición práctica de las ayudas a la evacuación en la flota europea actual (gancho Röger, sistema neumático **NOAH**, mantenimiento/inspección de su botella y manejo del escape invertido en cabina).

---

## Fuentes consultadas

| Fuente | Edición o vigencia | Apartados usados | Naturaleza | Fuerza | Consulta |
| --- | --- | --- | --- | --- | --- |
| Reglamento de Ejecución (UE) 2018/1976 (`recursos/fuentes/ue/reg-2018-1976-part-sao-sfcl-consol-2021-11-15.pdf`) | Consolidado 2021-11-15 (vigente a 2026) | `SAO.GEN.130`, `SAO.GEN.155`, `SAO.GEN.160`, `SAO.OP.120`, `SAO.OP.125`, `SAO.OP.145`, `SAO.OP.150`, `SAO.POL.100`, `SAO.IDE.105`–`135`; `SFCL.045`, `SFCL.135`, `SFCL.150`, `SFCL.155` | primaria | vinculante | 2026-12-11 |
| EASA *Easy Access Rules for Sailplanes* (`recursos/fuentes/easa/easa-easy-access-rules-sailplanes-2022-11.pdf`) | Publicado nov. 2022 (incluye `ED Decision 2020/004/R` y **CS-22** Amdt 3) | `AMC1 SFCL.130` (`8.1`–`8.14`, pp. 66–67), `AMC1 SFCL.135(c)` (p. 77), `AMC1 SFCL.330` (p. 116), `AMC1 SAO.GEN.155/160`, `AMC1 SAO.OP.110`, `GM1 SAO.OP.145`, `GM1 POL.100`, `AMC1/GM1 SAO.IDE.105/125/130/135`; `CS 22.29`, `22.31`, `22.49`, `22.303`, `22.305`, `22.333`, `22.337`, `22.341`, `22.345`, `22.473`, `22.561`, `22.595`, `22.629`, `22.685`, `22.697`, `22.711`, `22.713`, `22.729`, `22.780`/`AMC`, `22.807`/`AMC`, `22.892`–`897`, `22.1303(d)`, `22.1327`, `22.1353`, `22.1365`/`AMC`, `22.1545`/`AMC`, `22.1547`, `22.1555`/`AMC`, `22.1557`, `22.1561` | primaria (compilación oficial EASA) | Reglamento/CS vinculante; AMC/GM no vinculante | 2026-12-11 |
| Reglamento (UE) n.º 1321/2014 (`recursos/fuentes/ue/reg-1321-2014-aeronavegabilidad-part-ml-consol-2026-08-07.pdf`) | Consolidado 2026-08-07 | Anexo V ter **Part-ML**: `ML.A.201`, `ML.A.301`, `ML.A.302`, `ML.A.305`, `ML.A.403`, `ML.A.801`, `ML.A.803`, `ML.A.901`, `ML.A.902`, `Apéndice II`; Anexo III **Part-66**: `66.A.3` (cat. L) | primaria | vinculante | 2026-12-11 |
| Reglamento (UE) n.º 748/2012 (`recursos/fuentes/ue/reg-748-2012-part-21-consol-2026-08-07.pdf`) | Consolidado 2026-08-07 | Anexo I **Part-21**: `21.A.181` (duración y validez del CofA) | primaria | vinculante | 2026-12-11 |
| Reglamento (CE) n.º 785/2004 (`recursos/fuentes/ue/reg-785-2004-seguros-consol-2020-07-30.pdf`) | Consolidado 2020-07-30 | Arts. 4 y 7 (seguro obligatorio de responsabilidad civil) | primaria | vinculante | 2026-12-11 |
| Reglamento de Ejecución (UE) 2023/1770 (`recursos/fuentes/ue/reg-2023-1770-equipos-espacio-aereo-833khz.pdf`) | Vigente 2026 | `AUR.COM.3001` (banda VHF `8,33 kHz`) y `AUR.SUR.2005` (transpondedor Modo S) | primaria | vinculante | 2026-12-11 |
| Reglamento de Ejecución (UE) n.º 923/2012 — SERA (`recursos/fuentes/ue/reg-923-2012-sera-consol-2025-05-01.pdf`) | Consolidado 2025-05-01 | Art. 2 (altitud/altura), `SERA.6005(b)`, Apéndice 4 | primaria | vinculante | 2026-12-11 |
| EASA `CS-ETSO`, `SIB 2012-04` y `EAD 2017-0167-E` | Consulta web oficial EASA (`easa-cs-etso-amdt18-2025.pdf` local) | `ETSO-C23` (paracaídas de emergencia), `SIB 2012-04` (conectores L'Hotellier / PCC), `EAD 2017-0167-E` (baterías Li-ion FES) | primaria (EASA) | AD vinculante; ETSO especificación; SIB no vinculante | 2026-12-11 |
| FAA *Glider Flying Handbook* (`FAA-H-8083-13B`, `recursos/fuentes/faa/faa-h-8083-13b-glider-flying-handbook-2024.pdf`) | 2024 | Caps. 2, 4, 5, 6 y 7 (Figs. 2-3, 2-12, 4-18 a 4-23, 5-17, 5-19; *removable trim ballast*; *shock cooling* párrs. 33101/33103) | secundaria (autoridad EE. UU.) | no vinculante | 2026-12-11 |
| FAA *Pilot's Handbook of Aeronautical Knowledge* (`FAA-H-8083-25C`, `recursos/fuentes/faa/faa-h-8083-25c-phak-2023.pdf`) | 2023 | Cap. 7 (carburación y MAP) y Cap. 8 (pp. 8-10 a 8-11, bloqueos pitot-estática Figs. 8-9 a 8-11) | secundaria (autoridad EE. UU.) | no vinculante | 2026-12-11 |
| Mountain High `EDS-2G` Manual (`recursos/fuentes/otras/mountain-high-eds-2g-manual.pdf`) | Vigente | Arquitectura y conexionado del sistema de oxígeno a demanda pulsada | secundaria (fabricante) | no vinculante | 2026-12-11 |

---

## Alcance y límites

- **Cobertura documental:** toda la normativa europea central (Reglamentos `2018/1976`, `1321/2014`, `748/2012`, `785/2004`, `2023/1770`, `923/2012`), la compilación oficial `Easy Access Rules for Sailplanes` (incluyendo **CS-22** íntegro), `CS-ETSO`, `FAA-H-8083-13B`, `FAA-H-8083-25C` y el manual Mountain High EDS se han verificado en texto íntegro local en `recursos/fuentes/`. Las referencias complementarias (`SIB 2012-04`, `EAD 2017-0167-E`, `AMC1 Appendix II` a Part-ML y datos de AFM/TCDS de modelos concretos) se contrastaron mediante consulta web el `2026-12-11`.
- **Alcance excluido:** no se ha auditado la calidad lingüística de la edición inglesa `en/08-aircraft-general-knowledge/` (sólo se ha rastreado como derivado de propagación), ni se ha modificado ningún fichero fuente del libro, mazo Anki, figura ni `CHANGELOG-08.md`.
- **Límite de competencia:** esta auditoría asistida no sustituye la validación de un instructor `FI(S)`, un examinador `FE(S)` ni un técnico certificador `Part-66 L1/L2`, ni prevalece nunca sobre el Manual de Vuelo aprobado (AFM), el Manual de Mantenimiento ni las Directivas de Aeronavegabilidad aplicables a cada aeronave concreta.
