# Changelog — 05. Principles of Flight (English edition)

This log exists so that **a reviewer does not have to reread the whole book**. Each entry says what
changed, in which chapter, and whether the change affects the technical content or only the layout.

**How to read it if you are reviewing:** go to the entry for the version you last reviewed and read
only the "What to reread" lines of the later entries. If you have not reviewed any, start with the
oldest.

The English edition is a translation of the Spanish book `05-principios-vuelo`. Each `.qmd` records
in its front matter the Spanish file it comes from (`origen`) and the commit of that file it was
translated from (`origen-commit`). Terminology follows `en/terminologia.yml`.

## [In progress]

**What to reread:** four figures: the wingtip vortices (cap01), the polar with a headwind (cap02), the
yaw string (cap04) and the spiral dive with its caption (cap07). The text of the chapters does not
change.

### Figures

* **cap01, wingtip vortices** — on the lower surface, the high-pressure air flows towards the wingtips;
  it was flowing towards the fuselage. Total lift is perpendicular to the mean relative airflow.
* **cap02, polar with a headwind** — the speed axis is regular; the stretch from 0 to 40 km/h had a
  different spacing. The still air tangent is drawn next to the headwind one, for comparison. The
  point of contact is calculated.
* **cap04, yaw string** — there is a single ball and it moves to the opposite side from the string.
  The figure also had another one that was always centred.
* **cap07, spiral dive** — the panels showing the error have a red frame instead of a cross, and the
  caption says so.

### Layout and production

* **Bibliography** — added the BGA *Instructor Manual*, 5th edition, with its chapter on spins and
  spiral dives, and the BGA note on full spin recovery. The Spanish edition already listed them.
* **All chapters** — the 16 figures have a new style, with a white background and flat drawing. They
  are vector drawings, so they stay sharp at any size and weigh less.
* **cap01, ground effect** — the registration, the sailplane model and “air cushioning”, a term the book
  does not use, are gone.
* **cap02, polar curve** — same points, the ones exercise 2.1 reads. The labels are horizontal.
* **cap03, dynamic stability** — one colour per case, and the axes are labelled.
* **cap03, dihedral** — the angle is marked with an arc from the horizontal.
* **cap04, adverse yaw** — the alternative text described a roll to the left; the drawing shows a roll to
  the right.

## [0.9.2] — 22 December 2026

### Figures

* **cap01 to cap04 and cap07** — the remaining figures with Spanish labels are now lettered in
  English: boundary layer, ground effect, wingtip vortices, both polar curves, weathercock effect,
  dynamic stability, dihedral, turn coordination, adverse yaw, yaw string and spiral dive. The
  drawings are unchanged; polar axes now use the decimal point.

**What to reread:** in **cap06**, steps 1 and 2 of the spin recovery and the summary. Also the glossary
entry “Spin” and the card `salida-de-barrena`.

### Fixed

* **Chapter 6, glossary and Anki** — ported from the Spanish: spin recovery still starts with full
  opposite rudder, but it now says that the ailerons must be neutral from the start. “Without
  touching the ailerons” could be read as leaving them wherever they were. Step 2 adds that you should
  not try to lift the wing with them. Technical change.
* **Chapter 6, spin recovery figure** — goes from five panels to four. The first two are merged into
  one, ailerons neutral and full left rudder, as in step 1 of the text. The figure is no longer
  marked for correction. Its labels are now in English.

### Layout and production

* **All chapters and the syllabus appendix** — the citations in all 28 footnotes now link to the
  official source: CS-22, Part-SAO, the EASA Easy Access Rules for Sailplanes, the BGA *Instructor
  Manual* and spin-recovery note and the AESA AltMoC. The wording of the notes is unchanged. EU
  regulations open their current text in English on EUR-Lex; Spanish legislation links to the BOE in
  Spanish, as there is no official translation. The accepted sources are listed in
  `tools/fuentes.yml`.

## [0.9.1] — 21 December 2026

**What to reread:** in **cap06**, spin recovery; in **cap07**, the box “And the airbrakes?”. Also the two
summaries, the glossary entry “Spin” and the cards `salida-de-barrena` and `aerofrenos-en-espiral`.

### Fixed

* **Chapter 6, glossary and Anki** — ported from the Spanish: spin recovery starts with full
  opposite rudder, and the ailerons are not touched during the recovery. Steps, summary,
  glossary entry “Spin” and card `salida-de-barrena`. The spin recovery figure is marked for
  redrawing, because its first panel is “Ailerons neutral” (#124, item 05-2). Technical change.
* **Chapter 7 and Anki** — ported from the Spanish: the airbrakes are restored in spiral dive
  recovery. Many sailplanes allow them fully open up to V~NE~; open them gradually and only as
  far as you need, within the type's limit, and with them out the design load drops. Box
  “And the airbrakes?”, summary and card `aerofrenos-en-espiral` (#124, item 05-3). Technical
  change.

## [0.9.0] — 20 December 2026

**What to reread:** all seven chapters, the glossary and the syllabus appendix. The changes are ported from the Spanish edition (December 2026 audit, issue #84).

### Fixed

* **Figures** — the English edition now shows the same figures as the current Spanish one. Figures
  drawn by code are regenerated with English labels; the others that had been redrawn in Spanish
  carry Spanish labels until an English version is drawn, with their captions and descriptions
  updated.
* **Stall, spin and spiral dive, chapters 6 and 7** — rewritten: the flight manual takes
  precedence, rudder centralised when autorotation stops, spin turning into a spiral dive,
  airbrakes in the recovery. Glossary and cards follow.
* **Limit load and manoeuvring speed, chapter 5** — limit and ultimate load, design V~A~ against
  the flight manual V~A~, what V~A~ does not protect.
* **Figure of turn coordination, chapter 4** — added.
* **Glossary, *Flutter*** — it said flutter occurs «above V~NE~». It now takes the Book 8
  definition: V~NE~ is set with a margin against it, but play in the controls, altered mass balances
  or water in the control surfaces can trigger it below V~NE~.
* **Glossary, *Best glide speed*** — the symbol V~G~ did not appear in the body. The entry now also
  carries the cap02 notation, V~best\ glide~.
* **Bibliography** — added AIP España, Regulation (EU) No 748/2012 (Part 21), Implementing
  Regulations (EU) 2023/1770 and 2023/1771, CS-ETSO (ETSO-C23, parachutes), Royal Decree 141/2026,
  ICAO Doc 9432 and AESA's phraseology guide (A-ASA-FRAS-01). Annexes 4, 5 and 10 join the list of
  the most relevant ICAO annexes. The common part is the same in all the books (#89).
* **EASA syllabus appendix, examination** — gave 10 questions and 20 minutes, the figures of EASA's
  `AMC1 SFCL.135(c)`. In Spain the rule is AESA's AltMoC FOR-EFT-DT01, applicable from 1 July 2022:
  12 questions and 24 minutes, and the combined paper of the four subjects goes from 40 questions in
  80 minutes to 48 in 96.
* **cap01, aspect ratio and winglets** — the paragraph announced “two reasons” why a sailplane
  glides so differently from a light aeroplane, then credited part of the gap to laminar aerofoils.
  It now presents aspect ratio and winglets as the two design measures against induced drag.
* **Acknowledgements (front matter)** — Pedro Berlinches’s rating read “FES(A)”, a typo: it is
  “FE(S)”, sailplane flight examiner. Common to all nine books. Finding ED-02h of the book 02
  audit.
* **Glossary** — the introduction says the entries are in alphabetical order, not organised by the syllabus.
* **Bibliography** — Annex 3 joins the ICAO annexes most relevant to the glider pilot; the editions of the Glider Flying Handbook (2024), the Easy Access Rules for Sailplanes (September 2020 revision) and Reichmann's Spanish edition (Paraninfo, 1992) are given. Ported from the Spanish edition.
* **Acknowledgements** — the ✓ legend now says that the review is an instructor's judgement and does not certify every technical or regulatory statement; the sentence on the classic manuals no longer runs into the list of names.
* **cap04, hand and foot coordination, and Anki** — said that the rudder counters adverse yaw
  “without skidding”. Adverse yaw without enough rudder produces a slip, not a skid: it now says
  “without slipping: in coordinated flight”. Finding TEC-04 of the December 2026 audit.
* **cap05 and Glossary, one third of control travel near V~NE~, and Anki** — cited CS 22.1585(o)(2),
  which does not contain that requirement. The box is now a Regulation box: flight manual
  limitations must be observed (SAO.GEN.130(d)(6)); the structure is designed for one third of the
  deflection at V~D~ (AMC 22.423, CS 22.441(b) and 22.455(b)), and EASA's model AFM states it next to
  V~NE~ (CS 22.1583(a)(1) and AMC 22.1581). Finding NOR-01 of the December 2026 audit.
* **cap05 and Glossary, V-n diagram and load factors, and Anki** — the CS 22.337 load factors were
  given as the sailplane's limits; they are certification minimums with the airbrakes closed. Added:
  the limit with airbrakes extended (+3.5 g, CS 22.345(a)) and with landing flap (+4.0 g), the
  ultimate load (1.5 times the limit load, CS 22.303 and 22.305) and the design gusts (15 m/s at
  V~B~, 7.5 m/s at V~D~). V~A~ is calculated at maximum mass and is lower when flying light; in
  turbulence the reference is V~RA~. Finding NOR-02 of the December 2026 audit.
* **cap02, load factor figure** — the curve was not n = 1/cos φ: it gave 2 g at about 54° and 4 g at
  70°. New figure drawn by code, in English, with the points at 30°, 45°, 60° and 75° and the rise in
  stall speed. The text gives the formula and its condition: a steady coordinated turn. Finding
  TEC-02 of the December 2026 audit.
* **cap05, V-n diagram figure** — it was the Glider Flying Handbook figure, in mph, with errors from
  the original and a “V~G~” that clashed with the glossary. New figure drawn by code: an example
  utility category sailplane under CS-22, in km/h, with V~S1~, V~A~, V~B~ = V~RA~, V~NE~ and V~D~
  and the gust lines. New caption. Finding TEC-05 of the December 2026 audit.
* **cap06, spin recovery, and Glossary and Anki** — the sequence started with the rudder. It now
  follows AMC 22.221: ailerons neutral, full opposite rudder, stick forward until the rotation stops,
  rudder central and pull-out; before that, throttle closed if there is an engine, airbrakes closed
  and flap retracted. The text now refers to the figure. Findings TEC-06 and TEC-09 of the December 2026 audit.
* **cap06, spin recovery phase** — adds the CS 22.221 requirement: recovery within one additional
  turn (one and a half if the sailplane is not approved for spinning). Finding TEC-09 of the December 2026 audit.
* **cap07, caption of the spiral and spin figure** — credited the diagnosis to the altimeter, which
  unwinds just the same in both; it is the airspeed indicator. Finding TEC-07 of the December 2026 audit.
* **cap07, spiral dive recovery** — the warning against opening the airbrakes abruptly now rests on
  their limit: +3.5 g with airbrakes extended (CS 22.345(a)). Finding TEC-09 of the December 2026 audit.
* **cap07, summary and Anki** — said the spiral is lost “at night”; sailplanes do not fly at night.
  Cloud and thick haze remain. Finding COH-02 of the December 2026 audit.
* **cap02, reference to Book 7** — pointed to its chapter 2; mass and balance is in chapter 1.
  Finding COH-02 of the December 2026 audit.
* **cap02, water ballast, and Anki** — the summary did not say that ballast leaves the maximum L/D
  unchanged; it moves it to a higher speed (the polar shifts to the right and downwards). Dumping
  before landing follows the AFM. Findings COH-02 and TEC-11 of the December 2026 audit.
* **cap02, ASK 21 glide ratio** — now 34:1, the manufacturer's figure. Finding TEC-11 of the December 2026 audit.
* **cap03, phugoid and spiral instability, and Glossary and Anki** — the glossary said “well
  damped” and the chapter “weak”: the phugoid is lightly damped, less so the higher the glide ratio,
  but so slow that it is corrected without effort. Spiral instability develops “in less than a
  minute, often in a few tens of seconds”. Findings COH-01 and TEC-11 of the December 2026 audit.
* **Glossary, Bernoulli and Lift** — added Bernoulli and Newton together as two forces. They are
  two descriptions of the same phenomenon, as chapter 1 says. Finding COH-01 of the December 2026 audit.
* **cap01, cap03 and Glossary, centre of pressure and longitudinal stability** — implied that a CG
  ahead of the CP is enough for stability. The wing on its own is unstable in pitch; the horizontal
  stabiliser provides stability, and the CG must be ahead of the neutral point (the aft limit in the
  AFM). Finding TEC-08 of the December 2026 audit.

### Added

* **cap01, the aerofoil and the angle of attack** — new section with a figure drawn by code: leading
  and trailing edges, chord, mean camber line, upper and lower surfaces, relative airflow and angle
  of attack; the lift formula (L = ½ ρ V² S C~L~) and the C~L~–α curve up to the critical angle,
  with Anki cards. Findings PED-01 and SYL-01 of the December 2026 audit.
* **cap04, the three axes and the three controls** — new section with a table of the primary and
  secondary effects of each control and a reference to Book 8, chapter 5, with Anki cards. Finding
  PED-01 of the December 2026 audit.
* **cap02, forces in the glide, turn radius and stall speed in a turn** — the split of the weight in
  the glide (tan γ = D/L), the turn radius (r = V²/(g tan φ)) and V~S,n~ = V~S~ √n, with Anki cards.
  Findings PED-02 and SYL-01 of the December 2026 audit.
* **Worked exercises** — reading the polar (cap02), stalling in a turn (cap02), reading the V-n
  diagram (cap05) and telling spin from spiral by the airspeed indicator (cap07). Finding PED-02 of
  the December 2026 audit.
* **cap03, short period, high or mid wing and neutral point** — the three dynamic modes, the effect
  of wing position on lateral stability and the neutral point. Findings SYL-01 and TEC-08 of the
  December 2026 audit.
* **cap05, airspeed indicator markings and turbulence** — reference to Book 8, chapter 6, for the
  markings; V~NE~ no more than 90% of V~DF~; the V~NE~ placard with altitude (CS 22.1545); and a
  golden rule: in strong turbulence, stay at or below V~RA~. Findings NOR-02 and SYL-01 of the December 2026 audit.
* **cap06, what moves the stall speed** — mass, load factor, flaps, airbrakes and dirt or ice on the
  leading edge, with an Anki card. Finding SYL-01 of the December 2026 audit.
* **Glossary, new entries** — Aspect ratio, Lift coefficient and Neutral point. Findings PED-01 and
  TEC-08 of the December 2026 audit.
* **Bibliography, CS-22** — the CS-22 Amendment 3 entry, which the book cites often. Finding ED-01 of
  the December 2026 audit.
* **Syllabus appendix, examination format** — 10 questions in 20 minutes, or 40 in 80 minutes
  together with the other three subjects that may be combined (AMC1 SFCL.135(c)). Finding ED-02 of
  the December 2026 audit.

### Changed

* **Figures to be redrawn: “IN REVIEW” mark and note in the caption** — eight figures with errors
  carry the mark and their caption ends with *(FIX: …)*: ground effect (cap01), boundary layer
  (cap01), wingtip vortices (cap01), the two polars (cap02), weathercock stability (cap03), spin
  recovery (cap06) and the spiral and spin comparison (cap07). The `figura-corregir.lua` filter is
  enabled. The dihedral caption (cap03) no longer promises what the figure does not show. Findings
  TEC-01, TEC-03, TEC-06, TEC-07 and TEC-10 of the December 2026 audit; issue #90.
* **cap05, reorganised** — limit and ultimate load, CS-22 minimums in a list, airbrakes and flaps,
  gusts, V~A~ and mass, and the load factor trap with a reference to chapter 2 instead of repeating
  the 60° and 2 g block. Finding PED-02 of the December 2026 audit.
* **cap06, accelerated stall** — shortened, with a reference to chapter 2. Finding PED-02 of the December 2026 audit.
* **Chapter summaries** — they include the new formulas, limits and sequences.
* **Wording** — “g-forces” becomes “load factor”; “minimum flying speed” becomes “stall speed”;
  syllabus appendix title “Official EASA syllabus — Principles of Flight”. Finding ED-02 of the December 2026 audit.

### Layout and production

* **Glossary** — entries are set with a hanging indent: the term starts at the margin and the rest
  of the entry is indented.
* **Wording in cap01 and cap02** — the introduction to drag and the accident-pattern warning
  follow the clearer Spanish wording; no data change.
* **Alternative text for figures** — every figure has `fig-alt` for the EPUB and the web. Finding
  ED-02 of the December 2026 audit.
* **Figures drawn by code** — `tools/figuras/05_principios_vuelo.py --lang en` draws the aerofoil,
  load factor and V-n figures in English.
* **Formulas in the RAG Markdown** — the new formulas (½, ρ, γ, φ, tan) come out as readable text,
  not TeX, and the CI watches those macros.

## [0.8.3] — 21 November 2026

**What to reread:** nothing. The content is unchanged since `0.8.2`: only the PDF index, which is
layout.

### Layout and production

* **PDF index** — every entry now uses the glossary headword instead of the longest search key or a stray piece of its definition. Acronyms are listed both under the acronym and under its expansion (“CTR” and “Control Zone”). The change is in the shared filter `glosario-enlaces.lua` and affects every book (#46).

## [0.8.2] — 18 November 2026

**What to reread:** nothing. The content does not change from `0.8.1`: only the acknowledgements.

### Layout and production

* **Acknowledgements** — Luís Ferreira, Encarnación Novillo-Fertrell, Carlos Bravo and Sergi Pujol now carry the ✓ for validating the Spanish edition of this book.

## [0.8.1] — 2 October 2026

**What to reread:** **cap03, phugoid mode**, the glossary entries *Phugoid* and *Spiral dive*, the licence and the bibliography. The rest is wording only.

### Fixed

Ported from the Spanish edition, where these errors have been corrected at the same time:

* **cap03 and Glossary, phugoid mode** — the period did not match (30–60 seconds in the chapter,
  30–50 in the glossary), and neither figure suits a sailplane. The period is proportional to
  speed (Lanchester's approximation, T ≈ 0.45·V with V in m/s), so at normal sailplane speeds it
  is about 10 to 15 seconds. Both texts now say so.
* **Glossary, Spiral dive** — the recovery started with “open the airbrakes”, the opposite of
  cap07. It now follows cap07: level the wings, ease out of the dive and, only if the speed is
  approaching V~NE~, extend the airbrakes smoothly.
* **All chapters and the glossary** — `origen-commit` updated to the corrected Spanish text.
* **Bibliography and licence** — ported from the Spanish edition: SERA applies directly in Spain;
  new entries for Royal Decree 1180/2018 (which repealed Royal Decree 552/2014) and for the other
  regulations cited in the collection, with links to their consolidated versions; Annexes 17 and 18
  among the most relevant; and the syllabus is attributed to Part-SFCL, not “EASA-FCL”.
  The list of other regulations is no longer described as “consolidated versions”: the links go
  to the original act, from which EUR-Lex and the BOE give access to the consolidated one.

### Changed

* **cap01–cap04, cap06 and cap07** — a dozen sentences made shorter and more direct. Content,
  figures and terminology unchanged.
* **Introduction and cap01–cap07** — a second pass on the prose: about forty sentences made
  shorter and more direct, with fewer passives and set phrases. Content, figures and terminology
  unchanged.
* **cap02, reference to Book 8** — the title of Book 8 now reads as on its cover and title
  page: *Aircraft General Knowledge, Airframe, Systems and Emergency Equipment*.

### Layout and production

* **Covers** — front and back covers in English.

## [0.8.0] — 28 September 2026

**What to reread:** **the whole book.** First complete translation, from Spanish version 1.0-rc.8.

### Added

* **Front matter, chapters 1–7, the appendix, glossary and bibliography** — translated from the
  Spanish edition, in British English with EASA/ICAO terminology.
* **Chapter titles** — taken verbatim from the subject list of AMC1 SFCL.130 (ED Decision
  2020/004/R), items 5.1 to 5.7. The syllabus appendix quotes that list rather than translating
  the Spanish one back.
* **Epigraph** — George Cayley's words are quoted in full from the original English of *On Aerial
  Navigation* (1809). The Spanish edition gives only the first half, ending in an ellipsis.
* **Regulatory quote** — cap03 quotes SAO.GEN.130(d)(4) in the official English text of
  Regulation (EU) 2018/1976, taken from the Easy Access Rules for Sailplanes.
* **CS-22 figures** — the load factors in cap05 and in the glossary (+5.3g/−2.65g at V~A~,
  +4.0g/−1.5g at V~D~ for category U; +7.0g/−5.0g for category A) and the references to
  CS 22.1505, CS 22.1545 and CS 22.1585(o)(2) were checked against CS-22 Amendment 3. They are
  paraphrases, not quotes.
* **Speed symbols** — the Spanish subscripts V~z min~ and V~max planeo~ become V~min sink~ and
  V~best glide~. V~A~, V~D~, V~G~, V~NE~ and V~RA~ do not change.
* **Deriva** — in cap03 the Spanish word means the fin (vertical stabiliser), and the English text
  says so. The glossary keeps the heading *Drift*, which `en/terminologia.yml` shares with book 09,
  and its definition now separates drift from the fin.
* **Glossary** — 39 entries in English alphabetical order; 6 of them reuse the English definition
  already published in books 03 and 07, where the Spanish text is identical. Eleven headings were
  missing from `en/terminologia.yml` and have been added (angle of attack, autorotation, spin,
  ground effect, graveyard spiral, adverse yaw, stall, spiral dive, lift, wingtip vortices and
  relative airflow). These headings are still proposals pending review: Autorotation, Bernoulli's
  theorem, Best glide speed (V~G~), Boundary layer, Centre of pressure (CP), Control
  effectiveness, Critical angle of attack, Differential aileron, Dihedral (dihedral angle), Drift,
  Dynamic stability, Glide ratio (L/D), Induced drag, Load factor (n), Parasite drag, Phugoid
  (phugoid mode), Polar curve (speed polar), Relative airflow (relative wind), Spin
  (autorotation), Spiral instability, Static stability, V-n diagram (flight envelope) and
  Weathercock stability.
* **Anki decks** — the 56 cards of the seven chapters, with the same ids as the Spanish decks.

### Pending

* **Figures** — all 14 figures still carry Spanish text.
* **Covers** — front and back covers are still the Spanish ones.
* **Carried over from the Spanish edition**, to be fixed there first and then ported:
  * the glossary entry *Deriva* mixes drift and the fin in a single definition.
