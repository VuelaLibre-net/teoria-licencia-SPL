# Figuras pendientes — Auditoría diciembre 2026

Consolidación de las **90 figuras** listadas en los nueve ficheros `seguimiento-libro-0N.md`, separadas por vía de ejecución para no bloquear las ramas de texto:

| Bloque | Figuras | Cuándo y quién |
| --- | :---: | --- |
| **A. Generadas por código (`tools/figuras/*.py`)** | 20 | En Fases 2/3 de cada libro (agente, sin bloqueo gráfico) |
| **B. Manuales / IA / capturas prioritarias (`.corregir` / Altas)** | 32 | Marcar `.corregir` en Fase 2; rehacer en **Lote 1** de ilustraciones |
| **C. Manuales / IA secundarias y retoques menores** | 38 | **Lote 2** de ilustraciones (no bloquean el cierre del libro) |

## Bloque A — Figuras por código (`tools/figuras/*.py`)

| Libro | Cap. | Figura | Hallazgo | Prioridad | Acción prevista |
| :---: | :---: | --- | --- | --- | --- |
| 01 | cap02 | `01-cap02-ciclo-arc.png` | `NOR-01` | **Resuelta (`7ee3ea1` ES / `2419590` EN)** | Regenerada por código (`tools/figuras/01_derecho_aereo.py`, ES y EN) añadiendo la 2.ª condición `ML.A.902(b)(2)`. |
| 01 | cap06 | `01-cap06-minimos-vmc.png` | `NOR-03` | **Resuelta (`7ee3ea1` ES / `2419590` EN)** | Regenerada por código (`tools/figuras/01_derecho_aereo.py`, ES y EN) con frontera «A y por encima de / Por debajo de 10.000 ft AMSL (o FL 100 si TA < 10.000 ft)». |
| 01 | cap01 | `01-cap01-estructura-normativa-easa.png` | `PED-02` | **Resuelta (`7ee3ea1` ES / `2419590` EN)** | Regenerada por código (`tools/figuras/01_derecho_aereo.py`, ES y EN) con flecha «Fuerza legal» hacia arriba («Mayor / Menor») y rótulo «certificación de diseño». |
| 01 | cap14 | `01-cap14-escala-infracciones.png` | `ED-02h` | **Resuelta (`7ee3ea1` ES / `2419590` EN)** | Regenerada por código (`tools/figuras/01_derecho_aereo.py`, ES y EN) con cabecera desambiguada. |
| 02 | cap04 | `02-cap04-hipoxia-tiempo-conciencia.png` | `TEC-01` | **Resuelta (`4bd4f87` ES)** | Regenerada por código (`tools/figuras/02_factores_humanos.py`): altitud a escala, tiempo en escala logarítmica con los valores de la FAA y descenso de 7.000 a 3.000 m en 13,3 min; ficha actualizada. Falta la versión inglesa (fase 6). |
| 03 | cap02 | `03-cap02-calles-nubes.png` | `TEC-02` | **Resuelta (`272f06b` ES / `3183026` EN)** | Regenerada por código (`calles_nubes` en `tools/figuras/03_meteorologia.py`, ES y EN): 4 rodillos en sentidos alternos, ascendencia bajo los cúmulos y descendencia en los claros; retirado el `.jpg` y nueva ficha en `prompts/`. |
| 03 | cap10 | `03-cap10-sigwx.png` | `COH-05` | **Resuelta (`272f06b` ES / `3183026` EN)** | Regenerada por código (ES y EN): leyenda B con cimas `030–080` y bases `005–040`, leyenda C con `V5` de 1.000 a menos de 5.000 m y «=» neblina; el pie avisa de que la jornada no tenía frentes. |
| 03 | cap03 | `03-cap03-base-cumulos-dalr-nca.png` | `PED-04` | **Resuelta (`272f06b` ES / `3183026` EN)** | Regenerada por código (ES y EN): la curva «Ambiente» ya no corta la de la parcela antes de la base, y el pie explica qué representa. |
| 03 | cap04 | `03-cap04-familias-nubes-perfil.png` | `COH-05` | **Resuelta (`272f06b` ES / `3183026` EN)** | Regenerada por código (ES y EN): el nimboestrato pasa a capa gruesa estratiforme; el pie dice diez géneros en tres pisos. |
| 04 | cap04 | `04-cap04-viento-mag-geo.png` | TEC-02 | **Resuelta (`6495632` / `6b7f718`)** | Diagrama programático en `tools/figuras/04_comunicaciones.py` (ES y EN), retirado `.jpg`. |
| 05 | cap02 | `05-cap02-factor-de-carga-alabeo.png` | TEC-02 | Alta / .corregir | Rehacer por código (`tools/figuras/`, matplotlib): curva exacta $n = 1/\cos\phi$ en `0°–85°` (asíntota en `90°`), marcando `(30°, 1,15 g)`, `(45°, 1,41 g)`, `(60°, 2,00 g)` y `(75°, 3,86 g)` y el incremento $\sqrt{n}$ de $V_S$. |
| 07 | cap01 | `07-cap01-envolvente-centrado.png` | PED-02 | Media / menor | Regenerar en `tools/figuras/07_planificacion.py` (ES/EN): separar rótulos solapados (`con 5 L en la cola`, `piloto 85 kg`), rotular techo MTOW y retirar subtítulo redundante |
| 07 | cap02 | `07-cap02-polar-peso.png` | TEC-02 | Alta / .corregir | Sustituir tabla numérica FAA por gráfica en `tools/figuras/07_planificacion.py` (ES/EN) con dos curvas polares reales (seco vs. con lastre) compartiendo tangente desde el origen |
| 07 | cap02 | `07-cap02-ias-tas-altitud.png` | TEC-01 | Alta / .corregir | Regenerar en `tools/figuras/07_planificacion.py` (ES/EN): corregir o retirar la nota incrustada falsa sobre el alcance en aire en calma |
| 07 | cap05 | `07-cap05-metodo-tres-puntos.png` | PED-02 | Media / menor | Regenerar en `tools/figuras/07_planificacion.py` (ES/EN): eliminar solapamiento en eje X (`1.`, `2.`, `3.` sobre `0`, `20`, `35`), cuadrar tramo con `0,5 m/s` y retirar subtítulo redundante |
| 09 | cap02 | `09-cap02-tres-nortes.png` | TEC-02, COH-02 | Alta / .corregir | Regenerar en `tools/figuras/09_navegacion.py:372-373`: actualizar rango de declinación peninsular 2025–2026 (`~1º W` a `~2º E`) y despejar el texto `variación 3º W` que pisa la flecha roja |
| 09 | cap04 | `09-cap04-computador-cara-viento.png` | TEC-04 | Alta / .corregir | Rehacer en `tools/figuras/09_navegacion.py:200-263` (marcar `.corregir` en fase 2): regleta deslizante rectangular con arcos de velocidad casi paralelos y líneas radiales de deriva (`5º, 10º, 15º`), coherente con `cap04:171-175` y `@fig-09-cap04-triangulo-velocidades` |
| 09 | cap04 | `09-cap04-regla-1-en-60.png` | COH-02 | Media / menor | Regenerar en `tools/figuras/09_navegacion.py`: voltear desvío hacia la derecha para casar con Ejercicio 4.5 y separar `desvío 2 NM` de la línea verde |
| 09 | cap05 | `09-cap05-cono-de-alcance.png` | TEC-05 | Alta / .corregir | Rehacer en `tools/figuras/09_navegacion.py:400-407` (marcar `.corregir` en fase 2): círculo exacto de radio `30 km` centrado en `(+10, 0)` (corte en `−20` / `+40 km` y `28,3 km` a `90º`) en lugar de la limaçon |
| 09 | cap05 | `09-cap05-triangulacion.png` | COH-02 | Media / menor | Regenerar en `tools/figuras/09_navegacion.py`: desplazar los textos `corte casi perpendicular` y `posición fiable` para que no los atraviese la línea del río |

## Bloque B — Manuales / IA / capturas prioritarias (Lote 1 — `.corregir`)

| Libro | Cap. | Figura | Hallazgo | Acción prevista |
| :---: | :---: | --- | --- | --- |
| 01 | cap10 | `01-cap10-circuito-transito.jpg` | `PED-01`, `ED-02e` | Rehacer o editar (prioritaria): cambiar `Final: frenos fuera` por «Final: senda controlada con frenos», soldar `preaterrizaje` y retirar flecha `N` innecesaria |
| 01 | cap07 | `01-cap07-clases-espacio-aereo.jpg` | `PED-02`, `SYL-02` | Rehacer (prioritaria): sustituir la pirámide por corte vertical real SFC–FL195+ con CTR, TMA, AWY, Clase G, separación C vs. D y planeadores |
| 01 | cap05 | `01-cap05-alturas-minimas.jpg` | `PED-02` | Rehacer (prioritaria): dibujar el planeador en barlovento paralelo a la cresta (no cuesta arriba con viento en cola) y acotar `150 m (500 ft)` desde la copa del árbol |
| 02 | cap01 | `02-cap01-cadena-error.jpg` | `COH-01` | Corregir (prioritaria): sustituir el `✓` verde en «Pernos de las alas asegurados» por marca de fallo (`✗` rojo o casilla vacía «¡Sin asegurar!»); actualizar ficha `prompts/02-cap01-cadena-error.prompt.md`. **Marcada `.corregir` y ficha actualizada (`076acce`, `4bd4f87`).** |
| 02 | cap04 | `02-cap04-cianosis.jpg` | `PED-04` | Rehacer (prioritaria): dibujo vectorial plano sobre fondo blanco (busto neutro + mano ampliada, sin cabina abierta ni sombreado fotorrealista); actualizar ficha `prompts/02-cap04-cianosis.prompt.md` y alinear pie tras médico aeronáutico. **Marcada `.corregir` y ficha actualizada (`076acce`, `4bd4f87`).** |
| 03 | cap02 | `03-cap02-ciclo-anabatico-catabatico.jpg` | `TEC-01` | Rehacer (prioritaria): panel superior con térmicas ascendiendo desde laderas soleadas, subsidencia compensatoria en el centro del valle y sin `(LIFT)`; nueva ficha en `prompts/`. **Marcada `.corregir` (ES y EN) en `272f06b` / `3183026`, con ficha en `prompts/`.** |
| 03 | cap02 | `03-cap02-fohn-stau.jpg` | `COH-02` | Rehacer (prioritaria): ejemplo `15 °C → 500 m → 2.000 m → ~22 °C`, cambiar «vientos catabáticos cálidos» por viento descendente cálido y seco (Foehn), retirar planeador de sotavento y corregir `FÖHN` / espacios `°C`; nueva ficha en `prompts/`. **Marcada `.corregir` (ES y EN) en `272f06b` / `3183026`, con ficha en `prompts/`.** |
| 04 | cap02 | `04-cap02-puntos-notificacion.png` | TEC-01 | **Resuelta (`efe6a77` / `898f499`):** sustituida en ES y EN por recorte oficial anotado en PNG de `AD 2-LESA VAC 1.1` (ENAIRE, WEF 04-SEP-25, AIRAC AMDT 08/25) y retirada `.corregir`. |
| 04 | cap02 | `04-cap02-frecuencia-correcta.jpg` | TEC-03 | **Resuelta (`3644bb0` / `fa917c8`):** sustituida en ES y EN (vista desde cabina de planeador, `123.500`, pista 27 a izquierdas, remolque alineado y matrículas `EC-…`), retirada `.corregir`. |
| 04 | cap07 | `04-cap07-bloqueo-montana.jpg` | TEC-04 | **Resuelta (`3644bb0` / `fa917c8`):** sustituida en ES y EN (propagación VHF rectilínea con enlace directo cortado y relé aéreo), retirada `.corregir`. |
| 05 | cap01 | `05-cap01-efecto-suelo.jpg` | TEC-01 | Rehacer con todas las líneas de corriente fluyendo de delante hacia atrás y misma variable geométrica `b` (`h > b` fuera; `h < b` / intenso `h < b/2` en efecto suelo) + `fig-alt`. |
| 05 | cap03 | `05-cap03-efecto-veleta.png` | TEC-03 | Sustituir por diagrama en planta de un planeador en vuelo libre con guiñada inicial, viento relativo oblicuo, CG, fuerza lateral sobre la deriva y momento restaurador. |
| 05 | cap05 | `05-cap05-diagrama-vn.png` | TEC-05 | Sustituir por diagrama V-n limpio (código/vectorial) en español y `km/h`, fiel a CS-22 Cat. U (`V_S1`, `V_A` `+5,3/−2,65 g`, estrechamiento a `V_D` `+4,0/−1,5 g`, `V_RA`, `V_NE` y líneas de ráfaga `±15 / ±7,5 m/s`). |
| 05 | cap06 | `05-cap06-recuperacion-barrena.png` | TEC-06 | Rehacer mostrando alerones neutros → pedal contrario a fondo → palanca adelante hasta cesar el giro → neutralizar pedales y nivelar alas → recogida suave con alas niveladas (`50–100 m` sin punto tras `m`), y citar `@fig-` en `cap06:55`. |
| 05 | cap07 | `05-cap07-espiral-vs-barrena.png` | TEC-07 | Sustituir por figura comparativa real en dos columnas (Barrena vs. Picado en espiral: estado del ala, anemómetro, factor de carga, trayectoria y salida); corregir «altímetro» → «anemómetro» en el pie (y valorar reaprovechar la secuencia de espiral corregida en su epígrafe). |
| 06 | cap04 | `06-cap04-resbale-lateral.png` | TEC-10, ED-01 | Retirar y sustituir por esquema de resbale lateral intencionado en aproximación (trayectoria sobre eje de pista, morro a sotavento, ala baja al viento, palanca al viento y pedal contrario) y citar `@fig-` en `cap04:90-91`. |
| 06 | cap07 | `06-cap07-emergencia-altura.jpg` | TEC-09 | Rehacer en metros AGL coherente con `cap07:36-43` (incluyendo torno y remolque aéreo), corregir el Panel 4 a circuito recortado/normal de cara al viento y eliminar la tilde errónea «Aterríce». |
| 06 | cap07 | `06-cap07-lastre-asimetrico.png` | TEC-08 | Rehacer con el ala izquierda (cargada) claramente caída, alerón izquierdo deflectado hacia abajo y alerón derecho (ala ligera) deflectado hacia arriba (palanca y pedal hacia ala ligera). |
| 07 | cap01 | `07-cap01-datum-momento.png` | TEC-02 | Sustituir tabla imperial FAA por esquema lateral métrico con *datum* en borde de ataque, brazos negativos hacia morro y positivos hacia cola |
| 07 | cap01 | `07-cap01-limites-cg.jpg` | TEC-02 | Sustituir por diagrama comparativo CG adelantado vs. atrasado (estabilidad, *trim drag*, barrena) o reubicar el gráfico de biplaza con rótulos completos y pie correcto |
| 07 | cap04 | `07-cap04-fpl-casillas.png` | TEC-03 | Sustituir por plantilla oficial OACI Doc 4444 / ENAIRE limpia con todas las casillas obligatorias rellenas (`7`, `8`, `9 GLID/L`, `10`, `13`, `15 K0120 VFR ...`, `16 EET`, `18` con `DOF/` y coordenadas, `19` con `R/ U V E` y tachados correctos, `A/` y `C/`) |
| 08 | cap02 | `08-cap02-diagrama-vn.jpg` | TEC-02 | Sustituir (marcar `.corregir` en fase 2): diagrama V-n en español conforme a `CS 22.337` (`+5,3/−2,65` a `+4,0/−1,5`, `km/h`, ráfagas `±15 / ±7,5 m/s`) y mover a «Categorías de diseño» |
| 08 | cap03 | `08-cap03-mecanismo-tren.jpg` | TEC-02 | Sustituir o reubicar (marcar `.corregir` en fase 2): mover lámina de configuraciones a «Configuraciones del tren» corrigiendo `Patín de cola`, `Patín`, `Rueda de cola fusible` y tildes, o crear esquema de bloqueo sobrecentro |
| 08 | cap04 | `08-cap04-calculo-cg.jpg` | TEC-02 | Sustituir (marcar `.corregir` en fase 2): esquema de ubicación física de lastres y puntos de pesaje o tabla aritméticamente exacta en kg y cm con *datum*, MTOW y rango de CG |
| 08 | cap05 | `08-cap05-8-5-3-2-flaps.png` | TEC-02 | Editar/sustituir (marcar `.corregir` en fase 2): dirigir las flechas de `ALERÓN` sólo a los alerones exteriores, rotular aerofrenos y ampliar pie |
| 08 | cap06 | `08-cap06-un-sistema-de-variometro-de-energia-tota.png` | TEC-02 | Sustituir (marcar `.corregir` en fase 2): redibujar vectorialmente con esfera simétrica limpia (`0, ±2, ±4, ±6, ±8, ±10 m/s` o `±5 m/s`), circuitos separados y rótulo de sonda TE ($p_s - q$) |
| 08 | cap08 | `08-cap08-documentos-bordo.jpg` | TEC-05 | Sustituir (marcar `.corregir` en fase 2): esquema limpio en dos columnas «A bordo (`SAO.GEN.155(a)` + `SFCL.045`)» vs. «En el aeródromo (`SAO.GEN.155(c)`)», separando `CofA` de `ARC` |
| 08 | cap12 | `08-cap12-sistema-electrico.jpg` | TEC-05 | Sustituir (marcar `.corregir` en fase 2): diagrama eléctrico vectorial sin cortocircuito (batería → fusible principal → maestro → bus → fusible individual → carga → masa), radio en banda aérea y flechas coherentes |
| 08 | cap13 | `08-cap13-secuencia-salto.jpg` | TEC-05 | Sustituir (marcar `.corregir` en fase 2): secuencia de 5 pasos alineada con Libro 06 `cap08` (cúpula, cinturones, salida limpia, separación, apertura con una sola campana) |
| 08 | cap14 | `08-cap14-1-11-2-equipos-de-emergencia-a-bordo.png` | TEC-05 | Sustituir (marcar `.corregir` en fase 2): reemplazar SPOT X por una baliza PLB `406 MHz` / ELT real (o añadir subapartado diferenciando Cospas-Sarsat `406 MHz` de rastreadores comerciales) |
| 08 | cap14 | `08-cap14-sistema-de-demanda-de-pulso-electronico.png` | TEC-05 | Sustituir (marcar `.corregir` en fase 2): reemplazar imagen IA corrupta por diagrama o fotografía limpia del EDS correctamente conectado |
| 09 | cap03 | `09-cap03-carta-enaire-ama.png` | TEC-03 | Sustituir (marcar `.corregir` en fase 2): recorte oficial real de carta VFR `1:500.000` de ENAIRE (hoja `LE2` o `LE4`, citando edición/AIRAC) con AMA en superíndice; valorar segundo recorte de barra de escala o ajustar `cap03:32` |

## Bloque C — Manuales / IA secundarias y retoques menores (Lote 2)

| Libro | Cap. | Figura | Hallazgo | Acción prevista |
| :---: | :---: | --- | --- | --- |
| 01 | cap01 | `01-cap01-libertades-chicago.jpg` | `PED-02` | Rehacer (secundaria): viñeta 1 cruzando el país extranjero hacia un tercero; viñeta 2 con fronteras y país extranjero visibles |
| 01 | cap03 | `01-cap03-ubicacion-matricula.jpg` | `PED-02` | Ajuste secundario de rótulos: `NACIONALIDAD` al prefijo `EC` (no a la bandera) y sustituir `CÓDIGO DE COMPETENCIA` por «indicativo de competición» bien definido (y *winglet* simétrico opcional) |
| 01 | cap09 | `01-cap09-estructura-aip.jpg` | `PED-02` | Rehacer (secundaria): eliminar triple `GEN - General` (usar `Generalidades`) y retirar flecha bidireccional `FLUJO DE INFORMACIÓN` |
| 01 | cap11 | `01-cap11-actuacion-accidente.jpg` | `PED-02` | Rehacer (secundaria): sustituir el avión comercial con sirena por un planeador y rotular correctamente PLB frente a ELT |
| 01 | cap11 | `01-cap11-senales-socorro.jpg` | `PED-02` | Rehacer (secundaria): añadir la 5.ª señal (`→`) y corregir el subtítulo «Vistas desde el planeador» |
| 01 | cap08 | `01-cap08-dependencias-atc.jpg` | `ED-02h` | Retoque menor (al editar): eliminar doble dos puntos en el panel inferior TWR |
| 02 | cap02 | `02-cap02-ilusiones-opticas.png` | `PED-04` | Mejorable (opcional): adaptar al estilo plano de la colección y añadir contraste azul/marrón al horizonte artificial |
| 02 | cap01 | `02-cap01-piramide-maslow.png` | `ED-02h` | Retoque cosmético (opcional): sustituir el icono superior de reactor por un planeador y despegar la línea del nivel 1 de la coma tras «alimentación» |
| 02 | cap02 | `02-cap02-imsafe.jpg` | `ED-01`, `ED-02h` | Retoque menor (opcional): cambiar «no vuele» por «no vueles» y sustituir la silueta de avión comercial por un planeador |
| 03 | cap04 | `03-cap04-onda-montana.jpg` | `COH-05` | Editar (media): corregir sigla interna `CCLS` → `CCSL`. **Marcada `.corregir` (ES y EN) en `272f06b` / `3183026`, con ficha en `prompts/`.** |
| 03 | cap10 | `03-cap10-indices-estabilidad.jpg` | `COH-05` | Sustituir (media): captura nativa limpia de Windy/SoarCalc/flyXC sin artefactos de reescalado IA (`5oarCalc`, `Temperatare`, `60 kη/h`) aclarando `AMSL`. **Marcada `.corregir` (ES y EN) en `272f06b` / `3183026`, con ficha en `prompts/`.** |
| 03 | cap03 | `03-cap03-estabilidad.jpg` | `ED-01c` | Ajuste menor: corregir coma inglesa `3,000 ft` → `3.000 ft`. **Marcada `.corregir` (sólo ES: «3,000 ft» es correcto en EN) en `272f06b`, con ficha en `prompts/`.** |
| 03 | cap09 | `03-cap09-cizalladura.jpg` | `COH-09 (nov. 2026)` | Ajuste menor: juntar la errata «Micro ráfaga» → «Microrráfaga» en el título interno. **Marcada `.corregir` (ES y EN) en `272f06b` / `3183026`, con ficha en `prompts/`.** |
| 04 | cap01 | `04-cap01-disciplina-radio.jpg` | TEC-05 | **Resuelta (`3644bb0` / `fa917c8`):** revisada y aceptada en ES; sustituida en EN (rótulos `STBY`/`SQL` y diales limpios), retirada `.corregir`. |
| 04 | cap02 | `04-cap02-cambio-frecuencia.jpg` | TEC-05 | **Resuelta (`3644bb0` / `fa917c8`):** revisada y aceptada en ES; sustituida en EN (`123.500` sin corchetes), retirada `.corregir`. |
| 04 | cap03 | `04-cap03-luz-tx.jpg` | TEC-05 | **Resuelta (`3644bb0` / `fa917c8`):** revisada y aceptada en ES; sustituida en EN (diales limpios y `123.500 MHz`), retirada `.corregir`. |
| 04 | cap04 | `04-cap04-atis-escucha.jpg` | TEC-05 | **Resuelta (`3644bb0` / `fa917c8`):** sustituida en ES y EN (cabina de planeador, radio única `118.905`, llamada única `EC-DPE`), retirada `.corregir`. |
| 04 | cap04 | `04-cap04-qnh-qfe.png` | TEC-05 | **Resuelta (`3644bb0` / `fa917c8`):** sustituida en ES y EN (planeador en tierra a `2.000 ft` sobre el mar, QNH/QFE con ventanilla Kollsman), retirada `.corregir`. |
| 04 | cap06 | `04-cap06-estructura-emergencia.jpg` | TEC-05, NOR-11 | **Resuelta (`3644bb0` / `fa917c8`):** sustituida en ES y EN (6 bloques `SERA.14095(b)(1)(ii)` con POB), retirada `.corregir`. |
| 05 | cap01 | `05-cap01-capa-limite.jpg` | TEC-10 | Editar/rehacer: corregir punteros de lupas duplicados al mismo mosquito y dibujar ángulo de ataque claramente elevado en el panel de pérdida. |
| 05 | cap01 | `05-cap01-vortices-punta-ala.png` | TEC-10 | Editar/rehacer: eliminar la etiqueta errónea «Presión atmosférica» del *downwash* y limpiar la duplicación del panel 2 rotulando el viento relativo. |
| 05 | cap02 | `05-cap02-curva-polar.jpg` | TEC-10 | Editar/rehacer: resolver el solape de las etiquetas `Vi` con las marcas `80` y `100` del eje X. |
| 05 | cap02 | `05-cap02-curva-polar-viento-de-cara.png` | TEC-10 | Editar: sustituir el calco «Cambio de viento de cara» por «Viento de cara (40 km/h)». |
| 05 | cap03 | `05-cap03-efecto-diedro.jpg` | TEC-10 | Añadir segundo panel alabeado que muestre el resbale lateral y la mayor sustentación del ala baja (o ajustar el pie si se conserva sólo la geometría estática). |
| 06 | cap02 | `06-cap02-fusibles-tost.png` | PED-01, ED-01 | Recortar al abanico fotográfico de colores (eliminando la tabla duplicada en inglés) o traducir la tabla, y citar con `@fig-06-cap02-fusibles-tost`. |
| 06 | cap04 | `06-cap04-circuito-estandar.jpg` | PED-01 | Rehacer con planeador y circuito de 4 tramos + referencia de `45°` en giro cola-base (o alinear `cap04:19-26` con la figura). |
| 06 | cap04 | `06-cap04-pio-cabeceo.png` | PED-01 | Rehacer para ilustrar PIO en recogida/aterrizaje (o reubicar y explicar en el texto que el PIO aparece tanto en despegue prematuro como en aterrizaje). |
| 06 | cap06 | `06-cap06-viento-cruzado.png` | PED-01 | Editar/rehacer: añadir la fase de alineación antes de la toma (o ajustar el pie), corregir ángulos de corrección (`4°` → `5°`, `6°` → `7°`) y unificar unidades a `km/h` si se redibuja. |
| 06 | cap08 | `06-cap08-secuencia-salto.jpg` | PED-01 | Editar/rehacer: corregir la errata «liberació de arnés» en panel 2, corregir dirección de salto y flechas de paneles 3–4 y mostrar visualmente el tirón de la anilla D en panel 5. |
| 06 | cap08 | `06-cap08-paracaidas.jpeg` | PED-01, ED-01 | Sustituir la imagen sin paracaídas por un diagrama rotulado de los 5 puntos de contacto del PLF, reubicar en `cap08:76` y citar con `@fig-`. |
| 07 | cap02 | `07-cap02-polar-anotada.png` | PED-02 | Editar/limpiar: despejar las líneas discontinuas verticales y el `80` que pisan las etiquetas giradas `Vi: pérdida`, `Vi: mín. desc.` y `Vi: máx. planeo` |
| 08 | cap01 | `08-cap01-8-1-2-1-cabina-de-un-planeador.png` | PED-03 | Editar/limpiar: incorporar el anemómetro en la leyenda 1–17, corregir color verde del compensador (`1`) y código de colores de los mandos de cúpula (`3` y `16`) |
| 08 | cap06 | `08-cap06-8-6-4-2-anemometro.png` | PED-03 | Sustituir o limpiar: preferiblemente por un anemómetro analógico limpio tipo Winter con los arcos de `AMC 22.1545 Fig. 1` (o eliminar rótulo `60 fps` y sobrecarga digital) |
| 08 | cap06 | `08-cap06-4-2-ver-y-evitar.png` | PED-03 | Editar: sustituir la foto izquierda de cabina con diales IA corruptos conservando el esquema FLARM de la derecha |
| 08 | cap09 | `08-cap09-ciclo-mantenimiento.jpg` | PED-03 | Editar/sustituir: actualizar `CoA` → `CofA`, reflejar prórrogas `ML.A.902`, corregir flechas enfrentadas y quitar logotipo IA borroso |
| 08 | cap11 | `08-cap11-lastre-agua.jpg` | PED-03 | Editar/traducir: traducir cartelas (`Drain valve closed/open`) al español, explicar las dos palancas en el cuerpo y corregir el pie («Palancas/Mandos», sin doble espacio) |
| 08 | cap14 | `08-cap14-equipo-supervivencia.jpg` | PED-03 | Editar/sustituir: alinear elementos dibujados con `cap14:52-55` (añadir silbato y móvil/powerbank, corregir aspecto de PLB y armonizar botiquín) |
| 09 | cap02 | `09-cap02-tablilla-desvios.jpg` | COH-02 | Sustituir o editar: la imagen actual está en alemán (`für`, `steuer`, `Datum 13.5.2013`), discrepa de `@tbl-09-cap02-tablilla-desvios` y tiene un salto de `+9º` |
