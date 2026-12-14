# Seguimiento de la auditoría del libro 05

Estado de cada hallazgo de `informe-auditoria-libro-05-principios-vuelo-2026-12-11.md`. El informe no se
toca: es el registro de lo que se encontró. Aquí se anota qué se ha hecho con cada hallazgo.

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
| 2 | Altas (`TEC-04`, `NOR-01`, `NOR-02`, `PED-01`) y marca `.corregir` en las seis figuras graves (`TEC-01`–`TEC-03`, `TEC-05`–`TEC-07`). |
| 3 | Medias, capítulo a capítulo, con el glosario, el apéndice y la bibliografía (`COH-01`, `COH-02`, `TEC-08`–`TEC-11`, `PED-02`, `SYL-01`, `ED-01`). |
| 4 | Derivados en otros libros y texto común a los nueve: libro 07 (`07-planificacion-rendimiento/cap02:72`, alineación de `V_A`/`V_RA` y cita `CS 22.1545(a)`). |
| 5 | Bajas (`PED-03`, `ED-02`). |
| 6 | Edición inglesa (skill `traduccion-spl`) en `en/05-principles-of-flight/`, mazos `tools/anki/mazos/en/05-principles-of-flight/` y derivado en `en/07-flight-performance-planning/`. |
| 7 | Fichas de las figuras en `05-principios-vuelo/prompts/`, revisión del banco de examen local (`examenes/`) y preguntas abiertas a expertos `FI(S)` / `FE(S)`. |

**Reglas de todas las fases:**

- Cada cambio de contenido lleva su línea en `[En curso]` de `CHANGELOG-05.md`, sin subir la versión.
- Los `id` de Anki nunca se renombran. Una tarjeta que enseña algo falso se reescribe, no se borra.
- El banco de examen (`examenes/`, repositorio local aparte y nunca a remoto) sale sólo de los post-it. Si cambia un post-it, se revisan sus preguntas en una rama local de `examenes/` y se regenera con `make web-json` (guardianes: `make check` y `make lecciones-check`).
- Las figuras las rehace Ramón (o por código con scripts en `tools/figuras/`). Mientras, llevan la clase `.corregir`, la marca «EN REVISIÓN» y, al final del pie, *(CORREGIR: …)* (ver `GUIA_ILUSTRACIONES.md`).
- En lo que «requiere experto» se aplica sólo la parte verificada en el informe, y el resto queda abajo como pregunta abierta.
- Los preliminares y la bibliografía comunes a los nueve libros se editan en `01-derecho-aereo-atc/` y se propagan a los otros ocho.
- Cada fase se verifica compilando los libros tocados, pasando `make anki` y los guardianes `.github/comprobar-*.py`, y regenerando el espejo indexable con `make espejo`.

## Altas

| ID | Hallazgo | Fase | Estado | Commit | Nota |
| --- | --- | --- | --- | --- | --- |
| TEC-01 | Figura del efecto suelo (`05-cap01-efecto-suelo.jpg`) con flujo de aire invertido hacia delante y cotas geométricas incoherentes (`h > b/2` vs. `h < c`) | 2 | figura | `eed7a1f` / `780b244` | `cap01:60,67` y figura `05-cap01-efecto-suelo.jpg`: marcar con `.corregir` en fase 2; rehacer con flujo coherente de delante hacia atrás y misma escala `b` (`h > b` fuera; `h < b` / intenso `h < b/2` en efecto suelo). **Hecho:** Marcada `.corregir` en ES y EN, con `fig-alt`; ficha `prompts/05-cap01-efecto-suelo.prompt.md`. Falta redibujarla. |
| TEC-02 | Gráfica del factor de carga en viraje (`05-cap02-factor-de-carga-alabeo.png`) con curva matemáticamente falsa (`2 g` en `54°`, eje hasta `100°`) | 2 | aplicado | `eed7a1f` / `780b244` | `cap02:62-64`, `cap05:52` y figura `05-cap02-factor-de-carga-alabeo.png`: marcar con `.corregir` en fase 2; rehacer por código (`tools/figuras/`, matplotlib) de $n = 1/\cos\phi$ en `0°–85°` (asíntota `90°`) y añadir en el texto la fórmula y la condición de viraje coordinado nivelado. **Hecho:** Rehecha por código (`factor_de_carga` en `tools/figuras/05_principios_vuelo.py`, ES y EN) con $n = 1/\cos\phi$ de 0° a 85°, los cuatro puntos y $V_{S,n}$; en `cap02`, la fórmula, la condición de viraje coordinado y estabilizado y el radio de viraje; ficha nueva. |
| TEC-03 | Figura del efecto veleta (`05-cap03-efecto-veleta.png`) muestra un despegue con viento cruzado cuyo panel 3 contradice su propio texto | 2 | figura | `eed7a1f` / `780b244` | `cap03:67-69` y figura `05-cap03-efecto-veleta.png`: marcar con `.corregir` en fase 2; sustituir por diagrama en planta en vuelo libre (guiñada, viento relativo oblicuo, CG, fuerza sobre la deriva y momento restaurador). **Hecho:** Marcada `.corregir` en ES y EN; ficha `prompts/05-cap03-efecto-veleta.prompt.md`. Falta redibujarla. |
| TEC-04 | Contradicción técnica en la guiñada adversa: confunde resbale (*slip*) con derrape (*skid*) | 2 | aplicado | `eed7a1f` / `780b244` | `cap04:18` y Anki `cap04.yml:29`: cambiar «sin derrapar» por «sin resbalar (vuelo coordinado)» (alineado con `cap04:31`); portar a `en/05-principles-of-flight/cap04-control.qmd:23` y su mazo (fase 6). **Hecho:** «sin resbalar: vuelo coordinado» en `cap04` y en la tarjeta `coordinacion-pie-mano` (ES y EN). |
| NOR-01 | Cita de un apartado inexistente de CS-22 (`CS 22.1585(o)(2)`) y calificación de mero «Airmanship» para la limitación de 1/3 de mando a `V_NE` | 2 | aplicado | `eed7a1f` / `780b244` | `glosario.qmd:117`, `cap05:46-48` y Anki `cap05.yml:90-99`: sustituir por `AMC 22.423` / `CS 22.441(b)` / `CS 22.455(b)` y `CS 22.1583(a)(1)` / `AMC 22.1581` §2.2; cambiar recuadro a `Seguridad`/`Normativa` sin «aproximadamente»; revisar `examenes/oficial/05-principios-examen-50.md:1212`. **Hecho:** Retirada `CS 22.1585(o)(2)`. «Nunca más de un tercio», como limitación del AFM, con notas a `AMC 22.423`, `CS 22.441(b)`, `CS 22.455(b)` y `CS 22.1583(a)(1)` y cita literal de `AMC 22.1581` §2.2; recuadro `Normativa`; glosario V~NE~ y tarjeta `deflexiones-cerca-de-vne` (etiqueta `Normativa`). Queda el banco de examen (fase 7). |
| NOR-02 | Omisiones y confusiones normativas sobre la envolvente CS-22 en `cap05` (límites mínimos, `+3,5 g` con aerofrenos, `V_A` con peso, `V_A` vs. `V_RA`, carga última y ráfagas) | 2 / 4 | aplicado | `eed7a1f` / `780b244` | `cap05:13-30,61-63`, `glosario.qmd:42,105` y Anki `cap05.yml:20-27,101-106`: indicar mínimos de `CS 22.337` en limpio, `+3,5 g / −1,5 g` con aerofrenos (`CS 22.345(a)`), ráfagas (`CS 22.333(c)`), carga límite vs. última (`1,5`, `CS 22.303`), `V_A` dependiente de la masa y `V_RA` en turbulencia; derivado en libro 07 `cap02:72` (fase 4) y `examenes/` (`leccion-05:71`). **Hecho:** `cap05` reorganizado: mínimos de `CS 22.337` con aerofrenos cerrados, `+3,5/−1,5 g` con aerofrenos (`CS 22.345(a)`), carga límite y última ×1,5 (`CS 22.303`), ráfagas (`CS 22.333(c)`), V~A~ según la masa y V~RA~ en turbulencia; glosario y tarjetas nuevas (`aerofrenos-y-factor-de-carga`, `carga-limite-y-ultima`, `rafagas-de-calculo`, `va-y-masa`). El derivado del libro 07 va con #89. |
| TEC-05 | Figura del diagrama V-n (`05-cap05-diagrama-vn.png`) en inglés/imperial, incompatible con la envolvente CS-22 del texto y con errores gráficos internos | 2 | aplicado | `eed7a1f` / `780b244` | `cap05:15-17` y figura `05-cap05-diagrama-vn.png`: marcar con `.corregir` en fase 2; sustituir por diagrama V-n CS-22 Cat. U en español y `km/h` (`V_S1`, `V_A`, `V_RA`, `V_NE`, `V_D`, estrechamiento hacia `V_D` y ráfagas `±15 / ±7,5 m/s`) y ajustar el pie. **Hecho:** Rehecho por código (`diagrama_vn`, ES y EN) en km/h y Cat. U, con V~S1~, V~A~, V~RA~, V~NE~, V~D~, estrechamiento hacia V~D~ y ráfagas ±15/±7,5 m/s; pie ajustado y ejercicio 5.1 de lectura; ficha nueva. La función sirve también para `08-cap02-diagrama-vn.jpg` (#87/#90). |
| TEC-06 | Figura de recuperación de barrena (`05-cap06-recuperacion-barrena.png`) omite pasos críticos de seguridad, muestra recoger con ~45° de alabeo y queda sin citar | 2 | figura | `eed7a1f` / `780b244` | `cap06:55-61` y figura `05-cap06-recuperacion-barrena.png`: marcar con `.corregir` en fase 2 y citar `@fig-05-cap06-recuperacion-barrena` en `cap06:55`; rehacer con alerones neutros → pedal contrario → palanca adelante → neutralizar pedal y nivelar alas → recogida con alas niveladas (`50–100 m` sin punto tras `m`). **Hecho:** Citada `@fig-05-cap06-recuperacion-barrena` y marcada `.corregir` en ES y EN; ficha nueva. Falta redibujarla. |
| TEC-07 | Figura de `cap07` (`05-cap07-espiral-vs-barrena.png`) no compara espiral y barrena y su pie atribuye el diagnóstico al «altímetro» en lugar del «anemómetro» | 2 | figura | `eed7a1f` / `780b244` | `cap07:13-18` y figura `05-cap07-espiral-vs-barrena.png`: corregir «altímetro» → «anemómetro» en el pie y marcar con `.corregir` en fase 2; sustituir por comparativa real Barrena vs. Picado en espiral en dos columnas. **Hecho:** Pie con «anemómetro» y `.corregir` en ES y EN; ficha nueva. Falta redibujarla. |
| PED-01 | Ausencia de definiciones aerodinámicas fundacionales en `cap01` y de ejes y mandos primarios en `cap04` | 2 | aplicado | `eed7a1f` / `780b244` | `cap01:5-39` (apartado breve inicial con cuerda, curvatura, viento relativo, ángulo de ataque $\alpha$ y ecuación de sustentación + esquema de perfil) y `cap04:1-65` (tres ejes de giro por el CG, tres mandos primarios con remisión al Libro 8 `cap05` y tabla de efectos primarios/secundarios); valorar tarjetas nuevas en `cap01.yml` y `cap04.yml`. **Hecho:** `cap01`: apartado de perfil, ángulo de ataque, $L = \tfrac{1}{2}\rho V^2 S C_L$ y curva $C_L$–α, con figura nueva por código (`perfil_alar`). `cap04`: tres ejes y tres mandos, remisión al Libro 8 cap. 5 y tabla de efectos primarios y secundarios. Tarjetas nuevas en `cap01.yml` y `cap04.yml`. |

## Medias

| ID | Hallazgo | Fase | Estado | Commit | Nota |
| --- | --- | --- | --- | --- | --- |
| COH-01 | Contradicciones técnicas entre capítulos y glosario: amortiguamiento del modo fugoide y naturaleza de Bernoulli/Newton | 3 | aplicado | `eed7a1f` / `780b244` | `glosario.qmd:72` (corregir «bien amortiguado» → amortiguamiento débil, menor a mayor fineza) y `glosario.qmd:18,96` (alinear Bernoulli/Newton con `cap01:12`, dos descripciones del mismo fenómeno). **Hecho:** Glosario: fugoide de amortiguamiento débil; Bernoulli y Sustentación, dos descripciones del mismo fenómeno. |
| COH-02 | Remisión interna errónea al Libro 7 (capítulo 2 en lugar del 1) y desalineaciones cuerpo–post-it–Anki (`cap02`, `cap06`, `cap07`) | 3 | aplicado | `eed7a1f` / `780b244` | `cap02:47` (Libro 7 `capítulo 1`), `cap02:78` y `cap02.yml:56-65` (desplazamiento derecha y abajo sin cambiar `L/D` máximo), `cap06:15` (caída de morro al ceder el ala en el cuerpo), `cap07:50` y `cap07.yml:47` (retirar «noche» y sustituir por nube/bruma/distracción). **Hecho:** Libro 7 «capítulo 1» (cierra también la L07 de #89); polar a la derecha y abajo con el L/D máximo igual en cuerpo, post-it y Anki; caída de morro en `cap06`; «noche» retirada de `cap07` y de su tarjeta. |
| TEC-08 | Salto causal en la explicación de la estabilidad longitudinal (CG delante del CP vs. estabilizador horizontal y punto neutro) | 3 | aplicado | `eed7a1f` / `780b244` | `cap01:32-39`, `cap03:42-46` y `glosario.qmd:24`: precisar CP del ala, papel restaurador del estabilizador horizontal ante racha/pérdida de velocidad y definición del punto neutro como límite trasero real del CG. **Hecho:** CP del ala, papel del estabilizador y punto neutro en `cap01`, `cap03` y el glosario (entrada nueva «Punto neutro» y tarjeta `punto-neutro`). |
| TEC-09 | Precisiones técnicas y procedimentales en pérdida, barrena y picado en espiral (`cap06` y `cap07`), con dos puntos para `FI(S)` | 3 | parcial | `eed7a1f` / `780b244` | Aplicar la parte verificada en `cap06:43,51,55-59` («velocidad de pérdida», límite `1`/`1,5` vueltas de `CS 22.221`, aerofrenos cerrados y motor al ralentí según `AMC 22.221`) y mención a `+3,5 g` (`CS 22.345(a)`) en `cap07:42`; someter a `FI(S)`/`FE(S)` la redacción de `cap06:23` (palanca adelante) y `cap07:42` (momento de aerofrenos en espiral). **Hecho:** Aplicada la parte verificada: velocidad de pérdida, 1 o 1,5 vueltas (`CS 22.221`), salida en cuatro pasos con aerofrenos cerrados y motor al ralentí (`AMC 22.221`) y `+3,5 g` en `cap07`. Las redacciones de `cap06:23` y de los aerofrenos en la espiral esperan a FI(S). |
| TEC-10 | Defectos secundarios en otras cinco figuras (`capa-limite`, `vortices-punta-ala`, `curva-polar`, `curva-polar-viento-de-cara`, `efecto-diedro`) | 3 | figura | `eed7a1f` / `780b244` | Marcar con `.corregir` en fase 3 las 5 figuras de `cap01`, `cap02` y `cap03` (o ajustar pie en `efecto-diedro` si se mantiene estática). **Hecho:** Marcadas `.corregir` en ES y EN `capa-limite`, `vortices-punta-ala`, `curva-polar` y `curva-polar-viento-de-cara` (a esta le falta además el 6,0 del eje); `efecto-diedro`, sin marca y con el pie ajustado. Fichas nuevas para las cinco. `curva-polar` queda manual: sus cifras son de un modelo concreto. |
| TEC-11 | Precisiones técnicas en `cap02` y `cap03`: descarga de lastre, fineza oficial del ASK 21 y acoplamiento/plazo de la tendencia espiral | 3 | parcial | `eed7a1f` / `780b244` | `cap02:26` (`34:1` en ASK 21), `cap02:43-45` (polar derecha y abajo; matiz sobre aterrizaje con lastre a validar con `FI(S)`), `cap03:34,37` y Anki `cap02.yml:34,64`, `cap03.yml:40-41` (corto periodo `CS 22.181`, balanceo holandés y espiral en menos de un minuto / decenas de segundos). **Hecho:** 34:1 del ASK 21, polar con lastre, corto periodo y balanceo holandés, espiral en menos de un minuto; tarjetas `que-es-la-fineza`, `lastre-de-agua-en-la-polar` y `espiral-sin-referencias`. El aterrizaje con lastre dice «salvo que el AFM permita otra cosa»; la redacción final espera a FI(S). |
| PED-02 | Repetición casi literal del bloque «viraje a 60° = 2 g = +41 % / base-final» en tres capítulos y ausencia de ejemplos o ejercicios | 3 | aplicado | `eed7a1f` / `780b244` | Reestructurar `cap02:58-70`, `cap05:50-56` y `cap06:29-37` para eliminar la triple copia y añadir 3–4 microejemplos resueltos (polar, cálculo de $n$ y $V_{S,n}$, lectura de V-n CS-22 y diagnóstico barrena vs. espiral). **Hecho:** El bloque «60° = 2 g = +41 %» queda en `cap02`, con $V_{S,n} = V_S\sqrt{n}$, y `cap05` y `cap06` remiten a él; ejercicios 2.1, 2.2, 5.1, 6.1 y 7.1. |
| SYL-01 | Lagunas parciales respecto al alcance habitual del syllabus `AMC1 SFCL.130` (asignatura 5) | 3 | aplicado | `eed7a1f` / `780b244` | Completar en `cap01`–`cap06`: curva $C_L$–$\alpha$, descomposición vectorial del planeo y radio de viraje, efecto de ala alta/media, remisión al Libro 8 `cap06` para arco blanco/triángulo amarillo (`CS 22.1545`) y factores sobre $V_S$ (peso, flaps, aerofrenos, contaminación); valorar tarjetas nuevas en `cap01.yml`–`cap06.yml`. **Hecho:** Curva $C_L$–α, descomposición del planeo, radio de viraje, ala alta y media, remisión al Libro 8 cap. 6 (`CS 22.1545`) y factores sobre V~S~ en `cap06`; tarjetas `curva-cl-alfa`, `fuerzas-en-el-planeo`, `radio-de-viraje` y `que-mueve-la-velocidad-de-perdida`. |
| ED-01 | Omisión de `CS-22` en `bibliografia.qmd` y denominación incompleta del Reglamento de Ejecución (UE) 2018/1976 en `cap03:50` | 3 | aplicado | `eed7a1f` / `780b244` | Añadir `CS-22 Amendment 3 — Sailplanes and Powered Sailplanes` en `05-principios-vuelo/bibliografia.qmd` (alineado con libros 06 y 08, indicando su compilación en el Cap. 3 de *Easy Access Rules*) y corregir `cap03:50` a «Reglamento de Ejecución (UE) 2018/1976». **Hecho:** CS-22 en `bibliografia.qmd` y «Reglamento de Ejecución (UE) 2018/1976» en `cap03`. El PDF local de *Easy Access Rules* (nov 2022) trae la Amendment 2, así que las notas citan «CS-22» sin enmienda hasta cotejar la 3. |

## Bajas

| ID | Hallazgo | Fase | Estado | Commit | Nota |
| --- | --- | --- | --- | --- | --- |
| PED-03 | Sigla `V_G` en el glosario ausente del cuerpo y en colisión con el diagrama V-n | 5 | pendiente |  | `glosario.qmd:107`: rotular `Velocidad de mejor planeo (V~max planeo~ / V~G~)` o unificar notación con `cap02` y Libro 7 `cap02`. **Hecho:** Sin cambios: la entrada «Velocidad de mejor planeo (V~G~)» se comparte con el libro 07 y va con #89. |
| ED-02 | Defectos menores de ortotipografía, unidades, estilo y accesibilidad | 5 | aplicado | `eed7a1f` / `780b244` | Retirar restos de «avión de turismo» (`cap01:54`), «aeroplano remolcado» (`cap01:65`) y «avión» (`cap03:74,77`); usar «alargamiento» (`30`, no `30:1`); unificar `°` frente a `º` (`cap05`, `cap06`, `cap07` y Anki `cap02.yml`, `cap06.yml`), `g` y espacio antes de `%`; extranjerismos en cursiva y minúsculas RAE; añadir `fig-alt` a 13 figuras; formato de examen (`10 preguntas, 20 min`, `AMC1 SFCL.135(c)`) y raya/mayúscula en `apendice-syllabus`. **Hecho:** «avión ligero de aviación general», alargamiento 30, `°`, espacio antes de `%`, cursivas, `fig-alt` en todas las figuras, formato de examen (10 preguntas, 20 min, `AMC1 SFCL.135(c)`) y título del apéndice. |

## Derivados en otros libros y texto común

| Ubicación | Hallazgo | Asunto | Fase | Estado | Commit |
| --- | --- | --- | --- | --- | --- |
| `07-planificacion-rendimiento/cap02:72` | NOR-02 | Alinear la mención a `V_A en aire turbulento` (`V_RA` vs. `V_A`) y corregir la atribución de la placa de `V_NE` por altitud de `CS 22.1505` a `CS 22.1545(a)` / `AMC 22.1545(a)`. | 4 | pendiente | Va con #89, por decisión de Ramón: no se toca en esta rama. |

*(Las remisiones y entradas compartidas en `08-aeronave-sistemas/cap02:34`, `cap06:44,59,87` y los glosarios de `01`–`04`, `06`, `09` se comprobaron coherentes y sin cambios necesarios.)*

## Banco de examen

Las correcciones del banco de examen van en una rama local de `examenes/` (repositorio aparte, nunca a
remoto). Cuando cambie un post-it del libro 05, se revisan las preguntas afectadas y se regenera el JSON
web con `make web-json` (verificando con `make check` y `make lecciones-check`).

| Fase | Commit en `examenes/` | Revisión prevista |
| --- | --- | --- |
| 2 / 7 | rama local `correccion-05-dic26`, sin commit | `examenes/oficial/05-principios-examen-50.md:1212` (eliminar cita inexistente `CS 22.1585(o)(2)`, `NOR-01`) y `examenes/lecciones/05-principios-leccion-05.md:71` (corregir afirmación errónea de que la categoría A estrecha límites hacia `V_D`, y alinear `V_A`/`V_RA` y `+3,5 g` con aerofrenos, `NOR-02`). |
| 2 / 3 / 7 | rama local `correccion-05-dic26`, sin commit | `examenes/lecciones/05-principios-leccion-04.md:157` (corregir explicación invertida del flujo del hilo de lana y verificar `TEC-04`), y revisar `leccion-02.md` (`L/D` constante con lastre, `COH-02`) y `leccion-07.md` (retirar «noche», `COH-02`, y aerofrenos en espiral, `TEC-09`). |

**Hecho (fase 7):** revalidadas contra los post-it nuevos las citas de 27 preguntas del examen
oficial y de 26 de las lecciones; la fineza pasa a 34:1, la salida de barrena a los cuatro pasos y la
causa de la espiral a «entrada inadvertida en nube, bruma densa». Las citas inexistentes de
`CS 22.1585(o)` se sustituyen por `CS 22.1583(a)(1)` con `AMC 22.1581` §2.2 (el tercio de mando) y
por `CS 22.345(a)(1)` (aerofrenos), también en `lecciones/06-procedimientos-leccion-07.md`. Pasan el
guardián sin el cotejo de versión (`CONTRA_FUENTE=`) y `make web-json`. Falta poner en la línea de
trazabilidad la versión con la que se publique el libro (hoy anotan la `1.0-rc.8`).

## Edición inglesa

Hecho en la **fase 6** (`780b244`, `origen-commit` en `eed7a1f`) salvo el derivado del libro 07, que va con #89. Lo pendiente era (aplicar siguiendo la skill `traduccion-spl`, actualizando `origen-commit` en cada fichero):

- **Libro 05 (`en/05-principles-of-flight/`):** portar todos los cambios de las fases 2 a 5 a `cap01-aerodynamics-airflow.qmd`, `cap02-flight-mechanics.qmd` (incl. `Book 7 chapter 2` → `chapter 1` en `:52`), `cap03-stability.qmd`, `cap04-control.qmd` (incl. `without skidding` en `:23`), `cap05-limitations-load-factor-and-manoeuvres.qmd`, `cap06-stalling-and-spinning.qmd`, `cap07-spiral-dive.qmd` (incl. `altimeter` en `:23` y `night` en `:55`), `glossary.qmd` (incl. `well damped` en `:83` y `CS 22.1585(o)(2)` en `:116`), `appendix-easa-syllabus-principles-of-flight.qmd`, `bibliography.qmd` (añadir `CS-22`) y `CHANGELOG-05-en.md`.
- **Mazos Anki ingleses (`tools/anki/mazos/en/05-principles-of-flight/`):** sincronizar `cap01.yml`…`cap07.yml` conservando todos los `id`.
- **Figuras (`en/05-principles-of-flight/imagenes/`):** replicar las marcas `.corregir` (`IN REVIEW` / *(FIX: …)*) y, al entregarlas Ramón, las 11 figuras rehechas o editadas (y el eventual esquema de perfil de `PED-01`).
- **Derivados en otros libros ingleses:** portar el ajuste de fase 4 a `en/07-flight-performance-planning/cap02-*.qmd`.

## Figuras a corregir o revisar

Cada figura con error técnico o de contenido lleva mientras se rehace la clase `.corregir`, la marca
«EN REVISIÓN» encima y, al final del pie, *(CORREGIR: …)* (en inglés, «IN REVIEW» y *(FIX: …)*). Sus
fichas de rediseño se crearán en `05-principios-vuelo/prompts/` en la fase 7.

| Capítulo | Figura | Hallazgo | Acción prevista | Marcada en | Sustituida en |
| --- | --- | --- | --- | --- | --- |
| cap01 | `05-cap01-efecto-suelo.jpg` | TEC-01 | Rehacer con todas las líneas de corriente fluyendo de delante hacia atrás y misma variable geométrica `b` (`h > b` fuera; `h < b` / intenso `h < b/2` en efecto suelo) + `fig-alt`. | `eed7a1f` |  |
| cap02 | `05-cap02-factor-de-carga-alabeo.png` | TEC-02 | Rehacer por código (`tools/figuras/`, matplotlib): curva exacta $n = 1/\cos\phi$ en `0°–85°` (asíntota en `90°`), marcando `(30°, 1,15 g)`, `(45°, 1,41 g)`, `(60°, 2,00 g)` y `(75°, 3,86 g)` y el incremento $\sqrt{n}$ de $V_S$. |  | `eed7a1f` (por código) |
| cap03 | `05-cap03-efecto-veleta.png` | TEC-03 | Sustituir por diagrama en planta de un planeador en vuelo libre con guiñada inicial, viento relativo oblicuo, CG, fuerza lateral sobre la deriva y momento restaurador. | `eed7a1f` |  |
| cap05 | `05-cap05-diagrama-vn.png` | TEC-05 | Sustituir por diagrama V-n limpio (código/vectorial) en español y `km/h`, fiel a CS-22 Cat. U (`V_S1`, `V_A` `+5,3/−2,65 g`, estrechamiento a `V_D` `+4,0/−1,5 g`, `V_RA`, `V_NE` y líneas de ráfaga `±15 / ±7,5 m/s`). |  | `eed7a1f` (por código) |
| cap06 | `05-cap06-recuperacion-barrena.png` | TEC-06 | Rehacer mostrando alerones neutros → pedal contrario a fondo → palanca adelante hasta cesar el giro → neutralizar pedales y nivelar alas → recogida suave con alas niveladas (`50–100 m` sin punto tras `m`), y citar `@fig-` en `cap06:55`. | `eed7a1f` |  |
| cap07 | `05-cap07-espiral-vs-barrena.png` | TEC-07 | Sustituir por figura comparativa real en dos columnas (Barrena vs. Picado en espiral: estado del ala, anemómetro, factor de carga, trayectoria y salida); corregir «altímetro» → «anemómetro» en el pie (y valorar reaprovechar la secuencia de espiral corregida en su epígrafe). | `eed7a1f` |  |
| cap01 | `05-cap01-capa-limite.jpg` | TEC-10 | Editar/rehacer: corregir punteros de lupas duplicados al mismo mosquito y dibujar ángulo de ataque claramente elevado en el panel de pérdida. | `eed7a1f` |  |
| cap01 | `05-cap01-vortices-punta-ala.png` | TEC-10 | Editar/rehacer: eliminar la etiqueta errónea «Presión atmosférica» del *downwash* y limpiar la duplicación del panel 2 rotulando el viento relativo. | `eed7a1f` |  |
| cap02 | `05-cap02-curva-polar.jpg` | TEC-10 | Editar/rehacer: resolver el solape de las etiquetas `Vi` con las marcas `80` y `100` del eje X. | `eed7a1f` |  |
| cap02 | `05-cap02-curva-polar-viento-de-cara.png` | TEC-10 | Editar: sustituir el calco «Cambio de viento de cara» por «Viento de cara (40 km/h)». | `eed7a1f` |  |
| cap03 | `05-cap03-efecto-diedro.jpg` | TEC-10 | Añadir segundo panel alabeado que muestre el resbale lateral y la mayor sustentación del ala baja (o ajustar el pie si se conserva sólo la geometría estática). | pie ajustado en `eed7a1f`, sin marca |  |

*Nota sobre figuras nuevas y accesibilidad:* `PED-01` propone incorporar un esquema limpio nuevo de
anatomía del perfil alar (cuerda, curvatura, viento relativo y ángulo de ataque $\alpha$) en `cap01`;
además, `ED-02` pide añadir atributo `fig-alt` descriptivo a las 13 figuras del libro que hoy carecen de
él (sin modificar las imágenes ya válidas como `05-cap03-estabilidad-dinamica.png`,
`05-cap04-guinada-adversa.png` y `05-cap04-hilo-lana-estados.png`).

## Pasada de prosa del libro entero (diciembre de 2026)

Tras la fusión del PR #102, una segunda pasada por la redacción de cap01–07, la introducción y el
glosario, sin cambiar datos, cifras ni criterios. Las citas normativas ya estaban en notas al pie
desde la fase 5b; en el glosario siguen en la entrada, porque el glosario unificado las parsea.

- **TEC-04 incompleto:** `cap04:39` seguía diciendo «sin derrapar», aunque el mazo, el inglés y el
  CHANGELOG ya decían «sin resbalar». Corregido en esta pasada.
- **cap01, alargamiento:** el párrafo de las «dos razones» se contradecía (anotado en *Corregido*).
- «Frenos aerodinámicos» pasa a «aerofrenos» en `cap01` y en la tarjeta `efecto-suelo-en-la-toma`.
- No se tocan: los aforismos de apertura y cierre de la introducción (patrón de las nueve), ni las
  entradas *Compensador* (unificada con el 08) y *Flutter* (#89) del glosario.
- **Pendiente de criterio:** `cap07:34` llama «referencias visuales exteriores (VMC)» a lo que son
  referencias visuales; VMC son condiciones meteorológicas.

## Preguntas abiertas

| Pregunta | A quién | Hallazgo | Respuesta |
| --- | --- | --- | --- |
| En la recuperación de pérdida (`cap06:23`), ¿conviene sustituir «Empuja la palanca hacia adelante hasta centrarla» por una formulación basada en el resultado aerodinámico («cede o empuja la palanca hacia adelante lo necesario hasta romper la pérdida y bajar el morro») para cubrir pérdidas profundas o CG atrasado? | FI(S) / FE(S) | TEC-09 | |
| En el picado en espiral (`cap07:42`), ¿cuál es el momento y la redacción adecuados del paso de aerofrenos cuando la velocidad se acerca a $V_{NE}$ durante el alabeo/picado, conciliando frenar la aceleración con la caída del factor límite a `+3,5 g` (`CS 22.345(a)`) y el AFM de cada modelo? | FI(S) / FE(S) | TEC-09 | |
| En la salida de barrena, el texto pide cerrar los aerofrenos antes de los cuatro pasos (`AMC 22.221`). ¿Lo enseña así la formación SPL, o se cierran después de parar el giro cuando el AFM no dice nada? | FI(S) / FE(S) | TEC-09 | |
| Sobre el aterrizaje con lastre de agua (`cap02:45`), ¿qué redacción recomienda la formación SPL (vaciado rutinario antes de aterrizar y obligatorio fuera de campo o cuando lo prescriba el AFM, frente a los modelos certificados para aterrizar con lastre en pista larga y lisa)? | FI(S) | TEC-11 | |
