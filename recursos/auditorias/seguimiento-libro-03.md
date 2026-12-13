# Seguimiento de la auditoría del libro 03

Estado de cada hallazgo de `informe-auditoria-libro-03-meteorologia-2026-12-11.md`. El informe no
se toca: es el registro de lo que se encontró. Aquí se anota qué se ha hecho con cada hallazgo. El seguimiento de la ronda anterior (noviembre de 2026) queda archivado en `seguimiento-libro-03-2026-11-21.md`.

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
| 3 | Medias, capítulo a capítulo, con el glosario, los apéndices y la bibliografía |
| 4 | Derivados en otros libros (04 y 06) y texto común a los nueve (sin cambios en texto común en esta ronda). **Se lleva a la issue #89**, como en el libro 01 |
| 5 | Bajas |
| 6 | Edición inglesa (skill `traduccion-spl`) |
| 7 | Fichas de figuras en `prompts/`, banco de examen (`examenes/`) y preguntas a expertos |

**Reglas de todas las fases:**

- Cada cambio de contenido lleva su línea en `[En curso]` de `CHANGELOG-03.md` (y del libro afectado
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
| TEC-01 | Circulación anabática invertida en `03-cap02-ciclo-anabatico-catabatico.jpg` (`cap02`): térmica ascendente saliendo del aire frío del centro del valle | 2 | figura | `272f06b` | Marcar `.corregir`, rehacer panel superior (ascenso por laderas soleadas, subsidencia compensatoria en el centro del valle; retirar `(LIFT)`), crear ficha en `prompts/`, `en/` en fase 6. **Hecho:** Marcada `.corregir` en ES y EN (sin `(LIFT)` ni «lift» en el texto); ficha `prompts/03-cap02-ciclo-anabatico-catabatico.prompt.md`; issue #90. Falta redibujarla |
| TEC-02 | Flechas físicamente rotas en `03-cap02-calles-nubes.jpg` (`cap02`): arcos con doble punta enfrentada | 2 | aplicado | `272f06b` | Marcar `.corregir`, regenerar (preferiblemente por código en `tools/figuras/03_meteorologia.py`) con 4 rodillos contrarrotatorios; explicar `H`, `3H` e inversión techo en `cap02:93`; ficha en `prompts/`, `en/` en fase 6. **Hecho:** Rehecha por código (`calles_nubes` en `tools/figuras/03_meteorologia.py`, ES y EN), retirado el `.jpg`; `H`, inversión y `3H` en `cap02`; ficha nueva |
| TEC-03 | Definición incompleta de CAPE y afirmación falsa «0 J/kg = estabilidad absoluta» en `cap03:148` | 2 | aplicado | `272f06b` | Corregir `cap03:148` (área positiva entre `LFC` y `EL`, y las 5 bandas NWS completas sin huecos) y armonizar bandas en `glosario.qmd:39`; `en/` en fase 6 |
| COH-01 | Contradicción de seguridad en el procedimiento ante lluvia engelante (`FZRA`) y engelamiento entre cuerpo, post-it, Anki, `cap09`, glosario y Libro 06 | 2 / 4 | parcial | `272f06b` | Fase 2: alinear `cap05:71`, `cap05.yml:43-44`, `cap09:49-50, 86`, `cap09.yml:41-51` y `glosario.qmd:78` con `cap05:54` (giro 180°, excepción `FZRA`); fase 4: propagar a `06-procedimientos-operativos/glosario.qmd:36` (y `06/cap06` con `COH-06`); revisar `examenes/` (lecciones 05 y 09) y `en/` en fase 6; redacción operativa final abierta a FI(S). **Hecho:** Libro 03 alineado (cuerpo, post-it, Anki y glosario en `cap05` y `cap09`, ES y EN). Libro 06 pasa a la issue #89; redacción operativa final abierta a FI(S) |
| TEC-04 | Título físicamente invertido en `cap06:23`: «Frentes cálidos y subsidencia pre-frontal» | 2 | aplicado | `272f06b` | Renombrar `cap06:23` a «Frentes cálidos y nubosidad estratiforme» (o «…y ascenso frontal progresivo»); comprobar y alinear `en/03-meteorology/cap06-air-masses-and-fronts.qmd` en fase 6 |
| NOR-01 | Atribución de «habilitación de vuelo instrumental» a planeadores SPL en `cap06:49` en lugar de `SFCL.215` (vuelo entre nubes) | 2 | aplicado | `272f06b` | Reformular `cap06:49` y `cap06.yml:63-66` (`SERA.5005`, `SFCL.215`, `SAO.IDE.105(b)`); `en/` en fase 6; régimen práctico de `SFCL.215` en España, pregunta a FI(S). **Hecho:** «Habilitación de vuelo en nube» (SFCL.215), como el libro 02, y en España no se concede (decisión de Ramón, 13 dic 2026); citas en nota al pie |
| PED-01 | Cizalladura (*windshear*) y microrráfaga en final (`cap09`) sin procedimiento preventivo ni de actuación para planeador | 2 | aplicado | `272f06b` | Añadir recuadro *Seguridad* en `cap09:72-80` (velocidad de aproximación según AFM y Libro 06 `cap04:131`, no aproximar bajo virga/frente de racha, no ceder energía ante repunte inicial), resumir en post-it `cap09:88` y `cap09.yml:60-68`, revisar `examenes/`, `en/` en fase 6 |
| TEC-05 | Interpretación termodinámica errónea del techo térmico respecto al LCL en el sondeo Skew-T (`cap10:130, 133`) | 2 | aplicado | `272f06b` | Corregir `cap10:130, 133` (capa convectiva utilizable desde el terreno hasta `mín(LCL, techo seco)`; sobre LCL rige SALR dentro de la nube; alinear con `@fig-03-cap10-indices-estabilidad`); `en/` en fase 6 |
| PED-02 | Ausencia total de ejemplos decodificados de TAF (y de SPECI, TREND activo, SIGMET, AIRMET y GAMET) en `cap10` | 2 | aplicado | `272f06b` | Añadir en `cap10` ejemplo completo decodificado de TAF español de 24 h (`BECMG`/`TEMPO`/`PROB30 TEMPO`), ejemplo breve de AIRMET o GAMET español hasta `FL150` y secuencia de briefing prevuelo en 4–5 pasos; `en/` en fase 6. **Hecho:** TAF de LEVD y AIRMET de LECM ilustrativos, y briefing prevuelo en cinco pasos |

## Medias

| ID | Hallazgo | Fase | Estado | Commit | Nota |
| --- | --- | --- | --- | --- | --- |
| PED-03 | Pérdida del dominio de validez («en capas bajas») de la regla barométrica lineal (`1 hPa / 30 ft`) en `cap01` y Anki | 3 | aplicado | `272f06b` | Explicar caída no lineal en `cap01:33` y mantener «en capas bajas (hasta ~5.000–6.000 ft)» en `:36`, `:67` y `cap01.yml:20-23`, revisar `examenes/` (lección 01), `en/` |
| SYL-01 | Lagunas en la cobertura del epígrafe 3.2 (*Viento*) en `cap02`: *veering/backing*, variación diurna, brisa terrestre y definición básica | 3 | aplicado | `272f06b` | Añadir en `cap02` dirección de procedencia y unidades (`kt`, `km/h`, `m/s`), *veering/backing* por fricción, variación diurna y brisa terrestre nocturna; actualizar post-it, `cap02.yml` y `en/` |
| COH-02 | Figura del efecto Foehn desfasada tras `TEC-07` (`03-cap02-fohn-stau.jpg`) y sesgo geográfico en la Regla de oro (`cap02:70`) | 3 | parcial | `272f06b` | Marcar `.corregir` y rehacer `03-cap02-fohn-stau.jpg` (`15 °C → ~22 °C`, sin «vientos catabáticos cálidos», `FÖHN` ni planeador en sotavento; ficha en `prompts/`); cambiar «al norte» por «a barlovento» en `cap02:70`; «térmicas explosivas» bajo Foehn, pregunta a FI(S)/meteorólogo; `en/`. **Hecho:** Texto aplicado (ejemplo métrico, «a barlovento»); figura marcada `.corregir` con ficha nueva; «térmicas explosivas» sigue como pregunta abierta |
| PED-04 | Saltos de secuencia pedagógica (`cap02`/`cap03`), Ley de Buys Ballot absoluta y curva «Ambiente» a 24 °C en `@fig-03-cap03-base-cumulos-dalr-nca` | 3 | aplicado | `272f06b` | Remisión al cap. 3 y tasas métricas en `cap02:57`; matizar «siempre» en Buys Ballot (`cap02:23`, `cap02.yml`); introducir/aclarar DALR y SALR antes de estabilidad (`cap03:15-26`) y añadir `AGL` en `:38`; aclarar en pie o ajustar origen `24 °C` en `tools/figuras/03_meteorologia.py:407-415`; `en/`. **Hecho:** Curva «Ambiente» redibujada por código y explicada en el pie |
| COH-03 | Desalineación sistemática cuerpo ↔ post-it ↔ Anki tras los añadidos recientes y falta de etiqueta «Más allá del examen» en `cap03.yml` | 3 | aplicado | `272f06b` | Sincronizar post-it y nuevas tarjetas Anki (sin renombrar `id`) en `cap01` (`SYL-01`), `cap02` (calles/convergencias), `cap04` (pisos OMM, `FG/BR/HZ`, revisar «24-48h»), `cap05` (`SYL-02`), `cap06` (oclusión/estacionario/masas), `cap08` (añadir invierno y cambiar «tormentas secas de calor» por «tormentas de evolución»), `cap10` (`SYL-03`, 4.ª condición de `CAVOK` y aclarar sondeos `.mas-alla`); etiquetar 6 tarjetas en `cap03.yml`; `examenes/` y `en/` |
| COH-04 | Cabos sueltos de sincronía entre capítulos y `glosario.qmd` (y errata gramatical «e engelamiento») | 3 | aplicado | `272f06b` | Sincronizar 9 puntos en `glosario.qmd` (`Cumulonimbus`, `Frente cálido`, `Granizo`, `Brisa anabática`, `LCL`/`NCA`, `Línea de convergencia`, `SALR`, `Inestabilidad condicional`, `SIGWX`: `y engelamiento`), `cap03:26, 157` y `cap03.yml:111` (solape `TT = 48`); `en/` |
| COH-05 | Desajustes en pies, rótulos y lectura guiada de figuras (`cap04`, `cap09`, `cap10`) y rotor invisible en `cap04:65` | 3 | parcial | `272f06b` | Corregir pie `cap04:12` (tres pisos de altura) y silueta `Ns` opcional; corregir `CCLS → CCSL` en `03-cap04-onda-montana.jpg`, lectura guiada y aviso de rotor invisible en aire seco (`cap04:60-65`, `cap04.yml:75`); explicar paneles A/B/C en `cap09:70`; ajustar leyendas B y C en `tools/figuras/03_meteorologia.py:831-836` y pie sin frentes en `cap10:102`; sustituir `03-cap10-indices-estabilidad.jpg` por captura nativa limpia aclarando `AMSL`; `en/`. **Hecho:** Pies, lectura guiada, rotor invisible y leyendas del SWL aplicados; `Ns` redibujado por código. `onda-montana` e `indices-estabilidad` marcadas `.corregir` con ficha: falta la figura |
| TEC-06 | Imprecisiones técnicas localizadas en el Bloque 2 (`cap05:64`, `cap06:66, 70`, `cap07:44`) | 3 | aplicado | `272f06b` | Retirar «capacidad de ascenso» en `cap05:64`; explicar modificación continental de bases `Pm` en `cap06:66, 70`; corregir orientación de vaguada en `cap07:44` (sobresale desde la baja hacia presiones más altas); `en/` |
| NOR-02 | Omisión de las bandas de altitud superiores de clase G en `SERA.5001` (`cap06:49` y Anki) | 3 | aplicado | `272f06b` | Precisar frontera inclusiva («a 3.000 ft AMSL o por debajo…») y añadir las dos bandas superiores (5 km bajo FL100 y 8 km a/sobre FL100 con 1.500 m H / 1.000 ft V) en `cap06:49` y `cap06.yml:57-66`; `en/` |
| TEC-07 | Imprecisiones técnicas en `cap08` y `cap09`: «Convergencia Pirenaica» como onda, vertiente de sotavento del rotor y *roll cloud* vs. *shelf cloud* | 3 | aplicado | `272f06b` | Separar convergencias pirenaicas de la onda en `cap08:23`; precisar lado a sotavento (vertiente N/S del Sistema Central y Pirineos) en `cap08:36`; sustituir `roll cloud` por `shelf cloud` (nube estante) en `cap09:15`; `en/` |
| NOR-03 | Omisión de `SAO.OP.140` (escarcha y contaminantes en tierra) y precisión normativa en `cap10:143` (`SAO.OP.120 b)`, `SAO.OP.135`, `SERA.2010 b)`) | 3 | aplicado | `272f06b` | Añadir párrafo sobre escarcha/hielo en tierra (`SAO.OP.140`) y escarcha *cold-soaked* en cúpula en `cap09:35-54`; precisar `cap10:143` con `SAO.OP.120(b)`, `SAO.OP.135` y el ámbito exacto de `SERA.2010(b)`; `en/` |
| TEC-08 | Regla incompleta de `PROB30`/`PROB40` en TAF (`cap10:18`: omite `TEMPO`) | 3 | aplicado | `272f06b` | Incluir `TEMPO` junto a `BECMG` y `FM` al llegar al 50 % de probabilidad en `cap10:18`; `en/` |
| PED-05 | Heurísticas operativas demasiado rígidas sin dominio de validez (`cap03:173`, `cap07:25`, `cap10:64, 85`) | 3 | parcial | `272f06b` | Acotar anticiclón/borrasca en `cap07:25` y `cap07.yml:47-55`; precisar «no-go para vuelo térmico o de distancia» en `cap10:64`; añadir `TAF AMD` en `cap10:85`; hora orientativa de aterrizaje en `cap03:173` y `cap03.yml:119-127`, pregunta a FI(S); `en/`. **Hecho:** Texto y Anki acotados; la hora orientativa de aterrizaje sigue como pregunta a FI(S) |
| MAQ-01 | Lista numerada colapsada en un párrafo corrido en el PDF compilado de `cap07:51-53` (ES y EN) | 3 | aplicado | `272f06b` | Insertar línea en blanco entre `L51` y `L52` en `03/cap07` y entre `L56` y `L57` en `en/03/cap07` (fase 6) |
| TEC-09 | Fuentes obsoletas o rotas en Apéndice B y `bibliografia.qmd`: URL `404` de Wyoming, orden incoherente de AMA y circulares FAA canceladas en 2022 | 3 | aplicado | `272f06b` | Mover bloque oficial AMA al primer lugar y actualizar Wyoming a `https://weather.uwyo.edu/upperair/` en `apendice-fuentes-meteorologia.qmd`; citar `FAA-H-8083-28A` (2024) en `bibliografia.qmd:80-83` (anotando sustitución de `AC 00-6B` y `AC 00-24C`); `en/`. **Hecho:** No se afirma fecha de anulación de las AC: las fuentes discrepan |
| COH-06 | Derivados afectados en otros libros (Libro 04 CAVOK, Libro 06 engelamiento) y localización pendiente de 11 imágenes en `en/03-meteorology/` | 3 / 4 | parcial | `272f06b` | Fase 4: completar `CAVOK` en `04/cap04:86`, `04/cap04.yml:43` (`Airmen's` en `:66`) y engelamiento/FZRA en `06/cap06:99, 150`, `06/cap06.yml:81`, `06/glosario.qmd:36`; fase 6/7: planificar localización al inglés de las 11 figuras pendientes. **Hecho:** `CAVOK` del libro 04 ya resuelto en #95; `Airmen’s` y engelamiento del libro 06 van a la issue #89. Localización inglesa: 4 figuras por código hechas; quedan 10 manuales |

## Bajas

| ID | Hallazgo | Fase | Estado | Commit | Nota |
| --- | --- | --- | --- | --- | --- |
| ED-01a | Única fuga al trato de *usted* en `cap04:38` | 5 | aplicado | `272f06b` | Cambiar `inicie` por `inicia` en `cap04:38` |
| ED-01b | Erratas y léxico repartidos en `cap02`, `cap05`–`cap10` y Anki | 5 | aplicado | `272f06b` | Corregir `anábático`, `en cuenca del Duero`, `Flojas y variables`, `preflight`, `Performance`, `ratio de planeo`, `dos rumbos`, `METARs/TAFs`, `Nimbostratos`, `anti-hielo`, `condensación convectivo`, grafías oficiales de apps, `post-frontal`/`pre-frontal` y retirar `lift` en `cap02:40`. **Hecho:** También en Anki y EN; `id` sin tocar |
| ED-01c | Tipografía de unidades y signos (`%`, `°C`, signo menos, semirrayas, millares, subíndices) | 5 | parcial | `272f06b` | Homogeneizar espacios antes de `%` y `°C`, signo menos `−`, semirrayas `–`, puntos de millar, subíndices Pandoc en `glosario.qmd` y coma inglesa `3,000 ft` en `03-cap03-estabilidad.jpg`. **Hecho:** Texto aplicado; `03-cap03-estabilidad.jpg` marcada `.corregir` sólo en ES («3,000 ft» es correcto en EN) |
| ED-01d | Comillas rectas/simples, sangrías iniciales espurias, lista asimétrica y rayas | 5 | aplicado | `272f06b` | Unificar a comillas angulares `«...»`, limpiar 13 párrafos con sangría inicial, homogeneizar lista `cap10:121-125` y quitar espacios interiores en rayas (`cap03:157`, `cap10:136`). **Hecho:** 12 párrafos con sangría espuria (no 13) |
| ED-01e | Matices técnicos menores en `cap03`–`cap08`, `cap10` y `glosario:101` | 5 | aplicado | `272f06b` | Estabilidad neutra, LFC, tipos de inversión, `LI` (`cap03`); `HZ`/`DU`/`FU` y viento flojo (`cap04`); `SLD` (`cap05:46`); notación `cT/mT/cP/mP/cA` (`cap06`); «estabilidad absoluta» coloquial (`cap07:53`); Península/Baleares en Ferrel vs. Canarias en Hadley (`cap08:17`); `VVnnn`/`A2992` (`cap10:69, 72`); expansión no oficial de `GAMET` (`glosario:101`) |
| ED-01f | Título `cap05:56`, ID de figura en `cap06:44`, siglas sin desplegar, glosario, `{#tbl-...}`, fichas `prompts/` y apéndice syllabus | 5 | aplicado | `272f06b` | Renombrar `cap05:56`, desplegar siglas clave en primera aparición, añadir entradas básicas al glosario (`TAS`, `QFE`, `VFR`, `IMC`, `Subsidencia`, `Restitución`, `Coriolis`, `SWL`, `Calima`), asignar `{#tbl-...}` a 6 tablas, actualizar 10 fichas de `prompts/` y pulir `apendice-syllabus:1, 13`. **Hecho:** 9 entradas nuevas en el glosario (QFE, TAS y VFR copiadas de 01/09); 6 tablas con `{#tbl-…}`; 10 fichas en presente; `03-cap09-cizalladura.jpg` marcada `.corregir` con ficha |

## Derivados en otros libros y texto común

| Ubicación | Hallazgo | Asunto | Fase | Estado | Commit |
| --- | --- | --- | --- | --- | --- |
| `06-procedimientos-operativos/glosario.qmd:36` | `COH-01`, `COH-06` | Actualizar `Engelamiento`: anteponer giro de 180° para salir de nube y añadir la excepción de la lluvia engelante (`FZRA`) bajo inversión | 4 | pendiente | issue #89 |
| `06-procedimientos-operativos/cap06-procedimientos-operativos-especiales-y-peligros.qmd:99, 150` y `tools/anki/mazos/06-procedimientos-operativos/cap06.yml:81` | `COH-06` | Anteponer salir de la nube (giro de 180°) y advertir la excepción de `FZRA` en cuerpo, post-it y Anki | 4 | pendiente | issue #89 |
| `04-comunicaciones/cap04-terminos-de-informacion-meteorologica-relevantes-vfr.qmd:66, 86` y `tools/anki/mazos/04-comunicaciones/cap04.yml:43` | `COH-06` | Completar `CAVOK` en post-it y Anki con «sin Cb ni TCU a cualquier nivel» y corregir `Airman's` → `Airmen's` en `:66` | 4 | parcial | `CAVOK` en #95; `Airmen’s` (`04/cap04:81`) en la issue #89 |

## Banco de examen

Las correcciones de `examenes/` van en su propia rama local y **nunca se suben a remoto**. El
informe no audita directamente `examenes/`, pero los hallazgos de las fases 2, 3 y 4 modifican
varios post-it del libro 03 (y de los libros 04 y 06); al aplicarlos conviene revisar preguntas,
citas y regenerar el JSON web (`make check` y `make lecciones-check`, o `node
scripts/export_lecciones_json.js` si persiste el desfase de versión de las lecciones).

Hecho en fase 7: las 25 citas de post-it desfasadas de las lecciones 01, 03–10 y del examen-50 se
reescriben con el texto vigente (15 por contenido y 10 sólo tipográficas); cambian las respuestas de
la lluvia engelante (lección 05), el engelamiento en nube (lección 09), los cirros sin «24-48 h»
(lección 04), las tormentas de evolución (lección 08), `CAVOK` completo (lección 10) y la regla
barométrica en capas bajas (lección 01); el examen-50 cita los títulos nuevos del frente cálido y de
la virga, y se alinean «postfrontal», «nimboestratos» y SkySight. Línea de trazabilidad a
`1.0-rc.19`; guardián correcto en los 11 ficheros y `json/meteorologia.json` regenerado (87
preguntas). `make check` y `make lecciones-check` siguen fallando por la versión desfasada de los
libros 05–09, ajena a esta rama.

| Fase | Commit en `examenes/` | Revisión prevista |
| --- | --- | --- |
| 2 | `d428f23` (local) | Revisar lecciones 05 y 09 y examen-50 tras alinear `FZRA` y engelamiento (`COH-01`) y añadir la actuación ante cizalladura/microrráfaga en el post-it de `cap09` (`PED-01`) |
| 3 | `d428f23` (local) | Revisar citas y preguntas afectadas por los cambios de post-it en `cap01` (`PED-03`, `COH-03`), `cap02` (`SYL-01`, `COH-03`), `cap04`, `cap05`, `cap06`, `cap08` (invierno y tormentas de evolución) y `cap10` (`CAVOK` completo y radar/satélite, `COH-03`) |
| 4 | issue #89 | Revisar preguntas afectadas por los post-it de `04/cap04:86` (`CAVOK`) y `06/cap06:150` (engelamiento/`FZRA`) (`COH-06`) |

## Edición inglesa

Estado: `aplicado` en `3183026` (español en `272f06b`). Capítulos, glosario (nueve entradas nuevas), apéndices,
bibliografía, terminología y mazos ingleses (96 tarjetas, mismos `id` y en el mismo orden que el
español) portados; `CHANGELOG-03-en.md` al día. Las figuras por código (`calles-nubes`,
`base-cumulos`, `familias-nubes`, `sigwx`) se generan en inglés con `--lang en`; las marcadas llevan
«IN REVIEW» y *(FIX: …)*, salvo la de estabilidad, correcta en inglés. `origen-commit` apunta a
`272f06b`. Los derivados de los libros 04 y 06 ingleses van con la issue
#89. Quedan 10 diagramas rotulados en español por localizar (los 11 de la lista menos
`calles-nubes`).

- **Capítulos y anexos de `en/03-meteorology/`:** portar los cambios de las fases 2, 3 y 5 en
  `cap01`–`cap10` (destacando `cap02` `TEC-02`/`SYL-01`/`COH-02`/`PED-04`, `cap03` `TEC-03`/`COH-04`,
  `cap05:76` `COH-01`, `cap06` `TEC-04`/`NOR-01`/`NOR-02`/`TEC-06`, `cap07:56-57` `MAQ-01`/`TEC-06`/
  `PED-05`, `cap08` `COH-03`/`TEC-07`, `cap09` `COH-01`/`PED-01`/`NOR-03`/`TEC-07`, `cap10`
  `TEC-05`/`PED-02`/`NOR-03`/`TEC-08`/`COH-03`), `glossary.qmd` (en particular `:116` `Icing`,
  `CAPE`, `Cb` y demás entradas de `COH-04`), `appendix-soaring-weather-sources.qmd` (`TEC-09`),
  `appendix-official-easa-syllabus-meteorology.qmd` y `bibliography.qmd` (`TEC-09`).
- **Mazos Anki ingleses (`tools/anki/mazos/en/03-meteorology/`):** propagar las correcciones y
  tarjetas nuevas de `cap01.yml`–`cap10.yml` (en particular `cap05` y `cap09` por `COH-01`, `cap06`
  por `NOR-01`/`NOR-02`, y `COH-03`) conservando todos los `id`.
- **Figuras en `en/03-meteorology/imagenes/`:** actualizar las copias inglesas de las figuras
  rehechas o ajustadas en esta ronda (`TEC-01`, `TEC-02`, `COH-02`, `COH-05`, `PED-04`) y planificar
  la localización al inglés de los **11 diagramas aún rotulados en español** (`brisa-marina`,
  `calles-nubes`, `ciclo-anabatico-catabatico`, `convergencia-topografica`, `fohn-stau`,
  `vuelo-ladera`, `ciclo-vida-termica`, `onda-montana`, `virga-microburst`, `cizalladura` e
  `indices-estabilidad`, `COH-06`).
- **Derivados en otros libros ingleses:** `en/04-communications/cap04-…` (y mazo inglés `CAVOK`) y
  `en/06-operational-procedures/cap06-…`, `glossary.qmd` y mazo inglés (`COH-01`, `COH-06`).
- **Terminología:** incorporar a `en/terminologia.yml` los términos nuevos (*veering*, *backing*,
  *land breeze*, *shelf cloud*, *cold-soaked*, etc.) como `propuesta` para revisión humana.

## Figuras a corregir o revisar

Cada figura con defecto grave lleva la clase `.corregir`, la marca «EN REVISIÓN» y, al final del
pie, *(CORREGIR: …)* (ver `GUIA_ILUSTRACIONES.md`); las generadas por código se actualizan en
`tools/figuras/03_meteorologia.py` y las nuevas fichas se crean en `03-meteorologia/prompts/` en
fase 7. Las seis figuras manuales marcadas tienen ficha en
`prompts/` y esperan a que Ramón las rehaga.

| Capítulo | Figura | Hallazgo | Acción prevista | Marcada en | Sustituida en |
| --- | --- | --- | --- | --- | --- |
| cap02 | `03-cap02-ciclo-anabatico-catabatico.jpg` | `TEC-01` | Rehacer (prioritaria): panel superior con térmicas ascendiendo desde laderas soleadas, subsidencia compensatoria en el centro del valle y sin `(LIFT)`; nueva ficha en `prompts/` | `272f06b` / `3183026` |  |
| cap02 | `03-cap02-calles-nubes.jpg` | `TEC-02` | Rehacer (prioritaria, preferiblemente en `tools/figuras/03_meteorologia.py`): 4 rodillos contrarrotatorios limpios (ascenso bajo cúmulos, descenso en claros); nueva ficha en `prompts/` | — | `272f06b` / `3183026`: `03-cap02-calles-nubes.png` por código (ES y EN) |
| cap02 | `03-cap02-fohn-stau.jpg` | `COH-02` | Rehacer (prioritaria): ejemplo `15 °C → 500 m → 2.000 m → ~22 °C`, cambiar «vientos catabáticos cálidos» por viento descendente cálido y seco (Foehn), retirar planeador de sotavento y corregir `FÖHN` / espacios `°C`; nueva ficha en `prompts/` | `272f06b` / `3183026` |  |
| cap04 | `03-cap04-onda-montana.jpg` | `COH-05` | Editar (media): corregir sigla interna `CCLS` → `CCSL` | `272f06b` / `3183026` |  |
| cap10 | `03-cap10-sigwx.png` | `COH-05` | Ajuste puntual por código (`tools/figuras/03_meteorologia.py:831-836`): precisar leyendas B (`030–080` = cimas, `005–040` = bases) y C (`V5 = 1.000 a < 5.000 m; «=» neblina`) | — | `272f06b` / `3183026`: leyendas B y C por código (ES y EN) |
| cap10 | `03-cap10-indices-estabilidad.jpg` | `COH-05` | Sustituir (media): captura nativa limpia de Windy/SoarCalc/flyXC sin artefactos de reescalado IA (`5oarCalc`, `Temperatare`, `60 kη/h`) aclarando `AMSL` | `272f06b` / `3183026` |  |
| cap03 | `03-cap03-estabilidad.jpg` | `ED-01c` | Ajuste menor: corregir coma inglesa `3,000 ft` → `3.000 ft` | `272f06b` (sólo ES) |  |
| cap03 | `03-cap03-base-cumulos-dalr-nca.png` | `PED-04` | Retoque opcional por código (`tools/figuras/03_meteorologia.py:407-415`): ajustar el origen en `24 °C` de la curva «Ambiente» (o aclararlo sólo en el pie) | — | `272f06b` / `3183026`: curva «Ambiente» por código (ES y EN) |
| cap04 | `03-cap04-familias-nubes-perfil.png` | `COH-05` | Retoque opcional por código (`tools/figuras/03_meteorologia.py`): suavizar silueta de `Ns` para hacerla menos cumuliforme (el pie «cuatro familias… altitudes» se corrige en el `.qmd`) | — | `272f06b` / `3183026`: `Ns` estratiforme por código (ES y EN) |
| cap09 | `03-cap09-cizalladura.jpg` | `COH-09 (nov. 2026)` | Ajuste menor: juntar la errata «Micro ráfaga» → «Microrráfaga» en el título interno | `272f06b` / `3183026` |  |

> **Figuras sin cambios en la imagen (sólo ajuste de pie o texto en el `.qmd`):**
> `03-cap09-flujo-crestas.jpg` (explicar los paneles A, B y C en `cap09:70`, `COH-05`),
> `03-cap04-familias-nubes-perfil.png` (pie `cap04:12`, `COH-05`) y `03-cap10-sigwx.png` (avisar en
> pie que la jornada del 11-12-2026 no presenta frentes, `COH-05`). Ver también en «Edición inglesa»
> las 11 figuras de `en/03-meteorology/imagenes/` pendientes de localización (`COH-06`).

## Preguntas abiertas

*(Se cierra `COH-03 (nov. 2026)` sobre el tope de 5.000 m de `BR`, confirmado en AEMET PIB-M 2022
p. 21 y OACI Anexo 3 / OMM-306.)*

| Pregunta | A quién | Hallazgo | Respuesta |
| --- | --- | --- | --- |
| ¿Qué combinación de CAPE, TT, K y LI es buen día de vuelo a vela en la Península sin riesgo de sobredesarrollo? | meteorólogo, FI(S) de travesía | `TEC-02, COH-02 (nov. 2026)` | |
| ¿Hay calibración regional de los umbrales del TT y del K para la Península? | meteorólogo | `TEC-13, TEC-14 (nov. 2026)` | |
| Estación de la niebla de advección costera; situación típica de primavera (`Pm`) y verano; Baja Térmica; anticiclón invernal | meteorólogo de AEMET | `TEC-17, TEC-21, TEC-22, TEC-32 (nov. 2026)` | |
| ¿«Pantano barométrico» es sinónimo de «collado»? | meteorólogo de AEMET | `COH-11 (nov. 2026)` | |
| Masa ártica y engelamiento severo | meteorólogo | `TEC-31 (nov. 2026)` | |
| Redacción correcta del CCL | meteorólogo | `TEC-37 (nov. 2026)` | |
| Ganancia Foehn mayor que el mecanismo adiabático descrito; origen del microclima del Tiétar | meteorólogo | `TEC-07 (nov. 2026)` | |
| Caracterización meteorológica exacta de la convergencia atlántica del SW en Fuentemilanos (`cap02:88`) | meteorólogo (AEMET) | `informe dic. 2026` | |
| Expectativa real de térmicas bajo un Foehn activo («térmicas explosivas» en `cap02:70`) | FI(S) de montaña / meteorólogo | `COH-02` | |
| Redacción operativa final de la salida de una lluvia engelante (`FZRA`) en planeador (y unificación entre `cap05`, `cap09`, glosario y Anki) | FI(S) | `TEC-03 (nov. 2026)`, `COH-01` | |
| Márgenes orientativos: 5–10 kt con lluvia (y conveniencia de indicar km/h), separación de un Cb, 500 km de borrasca, 300 ft sobre sotavento, bases y térmicas postfrontales | FI(S) | `PED-02 (nov. 2026)` | |
| Regla del TT en llano y el K en montaña | FI(S), meteorólogo | `TEC-14 (nov. 2026)` | |
| Criterio de viento para la onda a nivel de las cimas | FI(S) de onda | `TEC-38 (nov. 2026)` | |
| Restitución, burbuja y columna por franja horaria, hora orientativa de aterrizaje en días de tormenta (`cap03:173`), zonas de onda del `cap08` (Pedro Bernardo y Arcones) y térmica del centro del valle | FI(S) de montaña | `nov. 2026`, `PED-05` | |
| Régimen práctico en España de las atribuciones de vuelo entre nubes con planeadores (`SFCL.215`) | FI(S) | `NOR-01` | **Respondida por Ramón (13 dic 2026):** se llama «habilitación de vuelo en nube», como en el libro 02, y en España no se concede. Ya lo dicen `cap06`, el glosario y Anki |
| Transición de la capa límite y desprendimiento por lluvia; impacto del hielo sobre el bataneo previo a pérdida | FI(S) o aerodinamicista | `TEC-29, TEC-41 (nov. 2026)` | |
| Visto bueno editorial final a las 19 fichas de `03-meteorologia/prompts/` (12 anteriores y 7 nuevas de esta ronda) (en `estado: borrador`) y nota de estado del Makefile («revisión técnica completada») | editor / revisión humana | `ED-01f`, `PED-03 (nov. 2026)` | |
