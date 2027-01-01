# Changelog — 03. Meteorology (English edition)

This log exists so that **a reviewer does not have to reread the whole book**. Each entry says what
changed, in which chapter, and whether the change affects the technical content or only the layout.

**How to read it if you are reviewing:** go to the entry for the version you last reviewed and read
only the "What to reread" lines of the later entries. If you have not reviewed any, start with the
oldest.

The English edition is a translation of the Spanish book `03-meteorologia`. Each `.qmd` records in
its front matter the Spanish file it comes from (`origen`) and the commit of that file it was
translated from (`origen-commit`). Terminology follows `en/terminologia.yml`.

## [In progress]

**What to reread:** nothing; the text does not change and the figures keep their data.

### Layout and production

* **cap10, SIGWX chart** — conservative 3× enlargement of the original AEMET chart, with
  mild sharpening and no redrawing of the data. The six A–F markers and the archived
  original are retained. Pending visual review (issue #156).

* **All chapters with figures** — 23 figures have a new style, with a white background and flat
  drawing. They are vector drawings, so they stay sharp at any size and weigh less. Each one carries
  alternative text describing it for screen reader users. The two photographs and the sounding
  screenshot are unchanged.
* **cap02, slope breezes** — the text that ran in a side column now sits above and below each
  drawing, in larger type.
* **cap02, convergence, and cap09, flow over ridges** — the cases now sit side by side.
* **cap03, stability** — the 9 °C and 13 °C temperatures are now labelled “Surroundings”.
* **cap04, mountain wave, and cap09, wind shear** — without the boxes that repeated the caption.
* **cap09, thunderstorm life cycle** — the cells change from a retouched photograph to a drawing,
  with the same scale.
* **cap10, SIGWX chart** — it is the same official AEMET chart; only the look of the A–F markers and
  their key changes.

## [0.9.1] — 22 December 2026

**What to reread:** nothing; only figure labels and links change, not the text.

### Figures

* **cap02, cap03, cap04, cap05, cap09 and cap10** — the meteorology diagrams that still carried
  Spanish labels are now lettered in English: sea breeze, anabatic and katabatic winds,
  topographic convergence, foehn, ridge lift, thermal life cycle, stability, mountain wave,
  microburst (two figures) and the condensation level note on the sounding screenshot. The
  drawings are unchanged.

### Layout and production

* **All chapters and the syllabus appendix** — the citations in all 11 footnotes now link to the
  official source: SERA and Regulation 2018/1976, Real Decreto 1180/2018 (Article 30), AIP España
  GEN 3.5 and the AESA AltMoC. The wording of the notes is unchanged. EU regulations open their
  current text in English on EUR-Lex; Spanish legislation links to the BOE in Spanish, as there is
  no official translation. The accepted sources are listed in `tools/fuentes.yml`.

## [0.9.0] — 20 December 2026

**What to reread:** the whole book. The corrections from the audit of the Spanish edition
(21 November 2026) have been ported: they change figures, thresholds and rules of thumb in every
chapter. Chapters cap03 and cap07 are also brought up to date with the Spanish wording of their
formulas and table labels. The corrections from the second audit (December 2026) are ported as
well: icing, CAPE, VMC minima, wind shear on final, worked TAF and AIRMET examples and new summary
points and cards in every chapter.

### Fixed

* **Figures** — the English edition now shows the same figures as the current Spanish one. Figures
  drawn by code are regenerated with English labels; the others that had been redrawn in Spanish
  carry Spanish labels until an English version is drawn, with their captions and descriptions
  updated.
* **CAVOK and AIRMET, chapter 10** — CAVOK is explained condition by condition; AIRMETs are
  addressed to flights below FL150 in Spain, split the Madrid FIR into two areas and cover only the
  Islands subarea in the Canarias FIR. Summary, glossary and three cards follow.
* **Bibliography** — added AIP España, Regulation (EU) No 748/2012 (Part 21), Implementing
  Regulations (EU) 2023/1770 and 2023/1771, CS-22, CS-ETSO (ETSO-C23, parachutes), Royal Decree
  141/2026, ICAO Doc 9432 and AESA's phraseology guide (A-ASA-FRAS-01). Annexes 4, 5 and 10 join the
  list of the most relevant ICAO annexes. The common part is the same in all the books (#89).
* **EASA syllabus appendix, examination** — the figures (20 questions, 40 minutes) do not change,
  but they were cited from EASA's `AMC1 SFCL.135`; now they are cited from AESA's AltMoC
  FOR-EFT-DT01, applicable from 1 July 2022, which is what applies in Spain.
* **Acknowledgements (front matter)** — Pedro Berlinches’s rating read “FES(A)”, a typo: it is
  “FE(S)”, sailplane flight examiner. Common to all nine books. Finding ED-02h of the book 02
  audit.
* **cap05, freezing rain** — it forms clear ice, not opaque ice; the escape is to leave the area towards air with no precipitation, because the warmer air is usually above and descending may not get you out. Also in the glossary.
* **cap03, CAPE and stability indices** — a CAPE of 1,000–2,500 J/kg no longer rules out thunderstorms; the TT and K formulas are restored; the TT scale is attributed to the western United States (AWS/TR-79/006) with Miller's lower scale as a comparison; the flat-country/mountain rule for TT and K is removed; one band per index in the summary table; the LI sign is corrected; the three stabilities (absolute, conditional) are defined against the dry and saturated lapse rates; the cumulus-base formula gives height above the aerodrome, also in the summary.
* **cap10, METAR and TAF** — SPECI is issued for improvement as well as deterioration and, in Spain, not for wind; SKC is a US code; NSC is what a human observer writes; `VVnnn`/`VV///`, `NSW` and `WS R18` corrected; TAF in Spain is 24 or 30 hours, renewed every 6 hours; AIRMET and GAMET up to FL150 in Spain; the obligation to study the reports is SERA.2010(b), and AEMET is the official source as designated provider, not a “binding” one; the 850 hPa offset depends on the airfield's altitude and the CCL is qualified.
* **cap01** — lower density does not mean less lift but more true airspeed for the same indicated airspeed.
* **cap02** — Foehn warming is of the order of 5–10 °C, with a worked example; the surface wind crosses the isobars by 10–45° depending on the surface; the sea breeze has turbulent thermals and can kill the day's thermals; figure references corrected and a new section on cloud streets and terrain-induced convergence.
* **cap04** — the WMO's three étages with their heights; mist (BR) from 1,000 to 5,000 m, distinct from haze; Cb avoidance is a guide (the FAA's 20 NM for severe thunderstorms), not a rule; advection fog typical of coasts in summer.
* **cap05 to cap09** — downburst and microburst distinguished; the rain margin comes from the AFM; the warm front can hide embedded Cb; occlusions are cold or warm; air masses classified by source region; the winter anticyclone, the pressure-system table, the east-facing slopes, autumn and the Iberian thermal low (almost permanent in summer); rime and clear ice; rotor clouds; hail under the anvil; wind shear on final.
* **Glossary** — new entries: CCL, density altitude, dew point, equilibrium level, pressure altitude, stationary front, TCU, Total Totals and TREND; corrections to AIRMET, buffet, CAPE, cumulus, downburst, Foehn, fog, GAMET, K-Index, NSC, ridge, rotor, SIGMET, SPECI, TAF, virga and wake turbulence; the introduction says it is in alphabetical order.
* **Appendices and epigraph** — AEMET's AMA is listed as the official source with its low-level products; the wave wind criterion refers to summit height; the syllabus appendix gives the exam format (AMC1 SFCL.135); the epigraph names its source.
* **cap01, ISA temperature profile** — new English PNG figure plotted from the exact ISA values (15 °C at sea level, −6.5 °C/1,000 m to −56.5 °C at 11,000 m, vertical to 20,000 m, altitude axis); `.corregir` class and *(FIX: …)* note removed (issue #75).
* **cap02, pressure gradient force and isobars** — new English PNG figure with monotonic 4 hPa isobars (1000–1024), perpendicular gradient arrows and surface wind nearly parallel to the isobars (crossing slightly towards the low); `.corregir` class and *(FIX: …)* note removed (issue #75).
* **cap03, cumulus base and thermal models** — new English PNG cumulus-base graph (T = 26 °C, dew point 16 °C, LCL at 14 °C and 4,000 ft, SALR −1.5 °C/1,000 ft, colder environment, height above aerodrome axis); bubble and column thermal figures cleaned of extraneous labels and lines and relabelled in English; `.corregir` class and *(FIX: …)* notes removed (issue #75).
* **cap04, vertical profile of cloud families** — new English PNG figure with the three WMO étages in middle latitudes (surface–2, 2–7 and 5–13 km with 5–7 km overlap), nimbostratus in the middle étage and a separate vertical-development column (Cu, Cb); `.corregir` class and *(FIX: …)* note removed (issue #75).
* **cap09, wake turbulence** — replaced with the original NASA photograph (L90-5919, Wallops Island, 1990) with photo credit in the caption; `.corregir` class and *(FIX: …)* note removed (issue #75).
* **cap06, cold front, warm front and occluded front** — new English PNG figures matching the Spanish diagrams: cold wedge behind the cold front with post-frontal thermals; cold air ahead under the cloud sequence on the warm front with the embedded-Cb note and comma thousands; cold occlusion with lifted warm air, nimbostratus and altostratus in the middle étage and purple occluded-front symbol; `.corregir` classes and *(FIX: …)* notes removed (issue #75).
* **cap09, thunderstorm life cycle** — new English PNG figure (adaptation of NOAA JetStream public-domain illustrations with feet/kilometre height scales, 0 °C isotherm, three stages and source credit in the caption); `.corregir` class and *(FIX: …)* note removed (issue #75).
* **cap10, low-level SIGWX chart (SWL)** — replaced the previous recreation with an official real AEMET SWL chart (surface to FL150, valid 12 UTC on 11 December 2026, `QGQE70LEMM`), reproducing it under AEMET's printed reuse notice with credit in the caption; `.corregir` class, *(FIX: …)* note and the `figura-corregir.lua` filter in `_quarto.yml` removed now that no flagged figures remain (issue #75).

* **cap02, cloud streets** — the figure's roller arrows were broken: each arc had two opposing heads and none of them turned. Redrawn in code (`03-cap02-calles-nubes.png`) with rollers turning in alternate directions, lift under each cumulus row and sink in the gap; the text explains the convective-layer depth *H*, the capping inversion and the street spacing of about *3H*.
* **cap03 and Glossary, CAPE** — 0 J/kg is not “absolute stability”: there can be good dry thermals. CAPE is now the **positive** area between the level of free convection (LFC) and the equilibrium level (EL), on the five NWS bands with no gaps.
* **cap05, cap09, Glossary and Anki, icing and freezing rain** — the summaries and cards said to leave freezing rain “by changing altitude” or to descend to warm air as a general remedy. All now match the body of cap05: turn through 180° to leave the cloud or the rain; in freezing rain the warm air is usually above, so if you cannot get out, land as soon as possible.
* **cap06, warm front** — the section was titled “Warm fronts and pre-frontal subsidence”, the opposite of what happens; it becomes “Warm fronts and stratiform cloud”.
* **cap06 and Anki, IMC and cloud flying** — an “instrument rating” does not exist for sailplanes. Entering IMC while flying VFR breaks SERA, and flying in cloud requires the Part-SFCL cloud flying rating (SFCL.215), which Spain does not grant; also in the Glossary. The citations move to footnotes.
* **cap06 and Anki, VMC minima in class G above 3,000 ft** — 5 km below FL100 and 8 km at and above FL100, with 1,500 m and 1,000 ft from cloud; the lower threshold is stated inclusively (“at or below 3,000 ft AMSL”). New card.
* **cap10, sounding: thermal top and LCL** — the usable layer runs from the ground to the lower of the two levels; above the LCL the parcel follows the saturated adiabat inside the cloud. The example now relies on the chapter's own figure.
* **cap01, pressure lapse with height** — the 1 hPa per 27–30 ft rule is not linear (27, 30, 37 and 48 ft per hPa at 0, 5,000, 10,000 and 18,000 ft) and holds up to about 5,000–6,000 ft. Also in the summary and Anki.
* **cap02, Buys Ballot and Foehn** — the law holds for the synoptic wind, away from the ground and from breezes, not “always”; the Foehn example moves to metric units (15 → 10 → 2.5 → 22.5 °C) with a reference to chapter 3.
* **cap03, cumulus base** — the environment curve of the code-drawn figure no longer crosses the parcel curve below the base; the 4,000 ft are above the aerodrome (AGL); the SALR varies with temperature; isolated thunderstorms are TT 44–47; the landing time is a guide, in local time and before the convective trigger.
* **cap04, cloud and wave figures** — the nimbostratus of the code-drawn cloud-family figure was a cumulus and is now a thick stratiform layer; the caption gives ten genera in three étages; the Safety box warns of the invisible rotor under blue wave.
* **cap05 to cap08, technical details** — the rain and aerofoil sentence; maritime polar air and its continental modification in the air-mass table; the trough extends from the low towards higher pressure; the anticyclone warning separates summer and winter; Pyrenean wave at Santa Cilia and Jaca, the Cerdanya and Lumbier.
* **cap09, shelf cloud, ridge-flow caption and frost on the ground** — the cloud on the edge of a Cb is the shelf cloud, only sometimes a detached roll cloud; the caption explains panels A, B and C; you do not take off with frost, ice or snow on the glider unless the AFM allows it (SAO.OP.140, in a footnote), with the canopy frost after a wave flight. Summary and new card.
* **cap10, TAF, CAVOK and the briefing obligation** — a 50 % change is coded with `BECMG`, `TEMPO` or `FM`; CAVOK also requires no significant weather and says nothing about wind or turbulence; the example METAR is no-go for thermal and cross-country flying, not for every flight; `TAF AMD` is added; the obligations are cited in footnotes (SERA.2010(b), SAO.OP.120(b), SAO.OP.135). Also in Anki.
* **cap10, SWL and sounding figures** — legends B and C of the code-drawn SWL chart separate tops (030–080) and bases (005–040), give V5 as 1,000 to under 5,000 m and “=” as mist; the caption notes that day had no fronts; the sounding caption says the heights are AMSL.
* **Glossary** — the 20 NM Cb distance is a guide; warm front with possible embedded Cb; hail damaging from just over 1 cm; anabatic breeze on the sunny slopes; LCL as height above the ground; turbulence and the end of thermals on the convergence line; variable SALR; “Conditional stability” becomes “Conditional instability”.
* **Appendices and bibliography** — the official source (AEMET's AMA) heads the sources appendix; the Wyoming soundings link points to its current page; the spellings SkySight, Top Meteo and Meteo-Parapente; the bibliography cites the *Aviation Weather Handbook* (FAA-H-8083-28A, 2024), which replaces AC 00-6B and AC 00-24C; the syllabus appendix title is homogenised.
* **cap03 to cap10, short technical notes** — neutral stability, the LFC in conditional instability, radiation and subsidence inversions and guide values for the LI (cap03); haze versus `DU` and `FU`, and the light wind radiation fog needs (cap04); supercooled large drops (SLD) (cap05); the international notation `cT`, `mT`, `cP`, `mP` and `cA` (cap06); “strong stability, with an inversion near the ground” (cap07); the Peninsula and the Balearics under the Ferrel cell and the Canaries under the Hadley cell (cap08); `VVnnn` in hundreds of feet and `A2992` in inHg (cap10); the GAMET expansion is not official (cap10 and Glossary).
* **Acronyms and tables** — WMO, FAA, AEMET, AMA, RASP, TCU, NM, FIR, FL, ATIS, AMSL and IMC are spelled out at first use and the LCL is spelled out where the bubble reaches its dew point; the six untagged tables get identifiers and are cited in the text; the virga section is titled “…and the microburst”.
* **cap06, occluded front identifier** — the occluded-front figure was labelled `tipos-frentes`; it becomes `#fig-03-cap06-frente-ocluido`.
### Added

* **cap01** — composition and layers of the atmosphere; pressure altitude and density altitude.
* **cap05** — how precipitation forms and what types there are.
* **cap10** — radar, satellite and weather charts.
* **Bibliography** — a “Meteorology” section with Part-MET, AIP España GEN 3.5, the WMO Cloud Atlas, FAA AC 00-6B and AC 00-24C, AWS/TR-79/006 and the National Atlas of Spain. Annex 3 joins the ICAO annexes most relevant to the glider pilot, and the editions of the Glider Flying Handbook (2024), the Easy Access Rules for Sailplanes (September 2020 revision) and Reichmann's Spanish edition (Paraninfo, 1992) are given. Ported from the Spanish edition.
* **Anki** — the cards of cap01 to cap10 follow the changes above; the ids are unchanged.
* **cap09** — a *Safety* box on wind shear on final: approach speed with a margin for wind and gusts, no approach under virga or a gust front, and do not give away the energy of a microburst's initial surge. Summary and new card.
* **cap10** — a 24-hour TAF decoded group by group (`BECMG`, `TEMPO`, `PROB30 TEMPO`) with its go/no-go decision, a decoded AIRMET for the Madrid FIR and a five-step pre-flight briefing.
* **cap01 to cap10, summaries and Anki** — the summaries now cover what the body already explained: composition, tropopause and pressure and density altitudes (cap01); direction and gusts, veering and backing, diurnal variation, land breeze, cloud streets and convergence (cap02); ten genera in three étages, `FG`/`BR`/`HZ` and the invisible rotor (cap04); formation and types of precipitation and ice pellets (cap05); cold and warm occlusions, stationary front and air-mass classification (cap06); winter (cap08); radar, satellite and charts, and soundings as “beyond the exam” (cap10). New cards keep every existing `id`; the sounding-index cards carry the “Beyond-the-exam” tag.
* **cap02** — how wind direction, units and gusts are given, veering and backing, diurnal variation and the land breeze.
* **cap03** — a paragraph on what an adiabatic process is, before stability is classified.
* **Glossary** — nine entries the chapters used without defining: Coriolis force, Haze (HZ), IMC, QFE, Restitution, Subsidence, SWL, TAS and VFR. QFE, TAS and VFR follow books 01 and 09.

### Layout and production

* **Glossary** — entries are set with a hanging indent: the term starts at the margin and the rest
  of the entry is indented.
* **Figures under review** — five figures carry the class `.corregir`, the “IN REVIEW” watermark and a *(FIX: …)* note at the end of the caption until they are redrawn: the anabatic and katabatic cycle and Foehn (cap02), mountain wave (cap04), wind shear (cap09) and the sounding capture (cap10). The filter is enabled again in `_quarto.yml`. The stability figure, marked in Spanish for “3,000 ft”, is correct in English and is not marked.
* **Acknowledgements** — the ✓ legend now says that the review is an instructor's judgement and does not certify every technical or regulatory statement; the sentence on the classic manuals no longer runs into the list of names.

## [0.8.3] — 21 November 2026

**What to reread:** nothing. The content is unchanged since `0.8.2`: only the PDF index, which is
layout.

### Layout and production

* **PDF index** — every entry now uses the glossary headword instead of the longest search key or a stray piece of its definition. Acronyms are listed both under the acronym and under its expansion (“CTR” and “Control Zone”). The change is in the shared filter `glosario-enlaces.lua` and affects every book (#46). The word “visibility” no longer links to the CAVOK glossary entry.

## [0.8.2] — 18 November 2026

**What to reread:** nothing. The content does not change from `0.8.1`: only the acknowledgements.

### Layout and production

* **Acknowledgements** — Luís Ferreira, Encarnación Novillo-Fertrell, Carlos Bravo and Sergi Pujol now carry the ✓ for validating the Spanish edition of this book.

## [0.8.1] — 2 October 2026

**What to reread:** **cap06, VFR minima in class G**, the glossary entry *CAVOK*, the licence and the bibliography. The rest is wording only.

### Fixed

* **cap06 and its Anki deck, VFR minima** — the 1,500 m visibility reduction does not apply to
  sailplanes in Spain (Royal Decree 1180/2018, Article 30); the lower band uses whichever of
  3,000 ft AMSL or 1,000 ft above terrain is higher; and flying into IMC no longer has a fixed
  severity of infringement. Ported from the Spanish edition.
* **Glossary, CAVOK** — the full conditions of Implementing Regulation (EU) 2017/373.
* **Bibliography and licence** — ported from the Spanish edition: SERA applies directly in Spain;
  new entries for Royal Decree 1180/2018 (which repealed Royal Decree 552/2014) and for the other
  regulations cited in the collection, with links to their consolidated versions; Annexes 17 and 18
  among the most relevant; and the syllabus is attributed to Part-SFCL, not “EASA-FCL”.
  The list of other regulations is no longer described as “consolidated versions”: the links go
  to the original act, from which EUR-Lex and the BOE give access to the consolidated one.


### Changed

* **cap01–cap10, including the chapter summaries** — prose revised for natural English: shorter
  sentences, plainer wording, fewer calques from the Spanish. The content is unchanged: same
  facts, figures, rules and terminology, and the same structure as the Spanish chapters.
* **Introduction and cap01–cap10** — a second pass on the prose: about fifty sentences made
  shorter and more direct, with fewer set phrases. Content, figures and terminology unchanged.

### Layout and production

* **Covers** — front and back covers in English.

## [0.8.0] — 27 September 2026

**What to reread:** **the whole book.** First complete translation, from Spanish version 1.0-rc.16.

### Added

* **Front matter, chapters 1–10, both appendices, glossary and bibliography** — translated from
  the Spanish edition, in British English with EASA/ICAO terminology.
* **Chapter titles** — taken verbatim from the subject list of AMC1 SFCL.130 (ED Decision
  2020/004/R), items 3.1 to 3.10. The syllabus appendix quotes that list rather than translating
  the Spanish one back.
* **Epigraph** — Wilbur Wright's words (1900, letter to Octave Chanute) are quoted in their
  original English, not translated back from the Spanish.
* **Regulation** — the cap06 box summarising SERA.5001 is a paraphrase, not a quote. Its figures
  (5 km, 1,500 m at 140 kt or less, 3,000 ft AMSL or 1,000 ft above terrain, whichever is higher)
  were checked against the official English text of Implementing Regulation (EU) No 923/2012.
* **Weather codes** — METAR, TAF, SPECI, SIGMET, AIRMET, GAMET and SIGWX groups are ICAO codes and
  stay as they are; only the explanations are translated. CAVOK keeps its ICAO name, and the
  chapter and glossary still warn that *Ceiling And Visibility OK* is a backronym.
* **Spanish context** — AEMET and its AMA service, ENAIRE, the Iberian thermal low, Fuentemilanos
  and the other Spanish sites are kept, with an English gloss where needed: the book is still for
  pilots who fly in Spain. DANA becomes *cut-off low (DANA)*.
* **Weather sources appendix** — the tool descriptions and group labels are translated; tool
  names and addresses do not change.
* **Glossary** — 65 entries in English alphabetical order. The Spanish glossary has 66: its NCA
  entry is the Spanish name for the LCL, so in English it is folded into *LCL (Lifted
  Condensation Level)*, as `en/terminologia.yml` already says. These headings are still proposals
  pending review in `en/terminologia.yml`: advection fog, air mass, altocumulus lenticularis
  (ACSL), anabatic wind, anticyclone (High, H), atmospheric stability, col (barometric col), cold
  front, conditional instability, convergence line, cumulonimbus (Cb), cumulus (Cu), cumulus
  congestus (Cu con), cut-off low (DANA), depression (Low, L), fog, geostrophic wind, hail (GR),
  hypoxia, International Standard Atmosphere (ISA), katabatic wind, LCL (Lifted Condensation
  Level), occluded front (occlusion), QNH, radiation fog, rotor, Stau (upslope cloud),
  supercooled droplets, temperature inversion, thermal, thermodynamic diagram (Skew-T / Stüve),
  tropopause, troposphere, virga and warm front.
* **Anki decks** — the 73 cards of the ten chapters, with the same ids as the Spanish decks.

### Pending

* **Figures** — all 26 figures still carry Spanish text.
* **Covers** — front and back covers are still the Spanish ones.
* **Carried over from the Spanish edition**, to be fixed there first and then ported:
  * five table captions have no `{#tbl-…}` identifier (three in cap03, one each in cap06 and
    cap07), so the PDF drops them and the tables are missing from the list of tables;
  * cap03 announces the Total Totals formula (“Its formula:”) but the formula itself is missing;
  * cap04 says a table sums up the four cloud families, but what follows is a figure; the English
    text says “figure”.
