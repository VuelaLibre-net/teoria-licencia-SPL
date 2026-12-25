# Changelog — 07. Flight Performance and Planning (English edition)

This log exists so that **a reviewer does not have to reread the whole book**. Each entry says what
changed, in which chapter, and whether the change affects the technical content or only the layout.

**How to read it if you are reviewing:** go to the entry for the version you last reviewed and read
only the "What to reread" lines of the later entries. If you have not reviewed any, start with the
oldest.

The English edition is a translation of the Spanish book `07-planificacion-rendimiento`. Each `.qmd`
records in its front matter the Spanish file it comes from (`origen`) and the commit of that file it
was translated from (`origen-commit`). Terminology follows `en/terminologia.yml`.

## [In progress]

**What to reread:** three figures: the annotated polar and the headwind polar (cap02) and the glide cone
(cap05). The text of the chapters does not change.

### Figures

* **cap02, annotated polar** — the curve passes through the points the text reads: about 0.8 m/s at
  95 km/h and **2 m/s at 140 km/h**. The figure showed about 1.7 m/s at 140 km/h.
* **cap02, headwind polar** — the still-air tangent is added, so that the two speeds can be compared.
  With a 40 km/h headwind, best glide speed goes from about **99 to about 113 km/h**; the figure showed
  it at about 107. The vertical axis jumped from 5.5 to 6.5 m/s.
* **cap05, glide cone** — a box notes that the height is greatly exaggerated: to scale, the cone would be
  almost flat.

### Layout and production

* **All chapters with figures** — all 10 figures have a new style, with a cream background and flat
  drawing. They are vector drawings, so they stay sharp at any size and weigh less.
* **cap01, two-seater limits** — the labels are inside the graph, which is printed wider.
* **cap01, loading envelope, and cap05, the three points** — labels crossed by a line have moved.
* **cap02, ballast polar** — airspeed runs along the top, as in the other two polars.

## [0.9.1] — 22 December 2026

**What to reread:** nothing; only figure labels and links change, not the text.

### Figures

* **cap01, cap02 and cap05** — the figures with Spanish labels are now lettered in English:
  datum and moments, centre of gravity limits, both polar curves and the glide cone. The drawings
  are unchanged; numbers now use the decimal point.

### Layout and production

* **All chapters and the syllabus appendix** — the citations in all 23 footnotes now link to the
  official source: CS-22 and the EASA Easy Access Rules for Sailplanes, Part-SAO, SERA and
  Regulation 2017/373, AIP España ENR 1.10 and the AESA AltMoC. The wording of the notes is
  unchanged. EU regulations open their current text in English on EUR-Lex; Spanish legislation links
  to the BOE in Spanish, as there is no official translation. The accepted sources are listed in
  `tools/fuentes.yml`.

## [0.9.0] — 20 December 2026

**What to reread:** **the whole of cap01, cap02 and cap04**, which were reworked after the
December 2026 audit of the Spanish book; in cap03, the new section on what the rules require
before take-off; in cap05, the glide cone with wind and the new re-planning points; the syllabus
appendix (exam format); and the Anki cards listed below. Also one cross-reference in cap03 and
another in cap05, the bibliography and the acknowledgements.

### Fixed

* **Figures** — the English edition now shows the same figures as the current Spanish one. Figures
  drawn by code are regenerated with English labels; the others that had been redrawn in Spanish
  carry Spanish labels until an English version is drawn, with their captions and descriptions
  updated.
* **Latest Spanish revision** — AFIL (exceptional in Spain, time limit), fin ballast, best glide
  speed label, and new figures with their descriptions.
* **cap04, flight information** — the text called Madrid and Barcelona Information «Flight
  Information Centres (FIC)». Outside the Canary Islands the flight information service is provided
  by the ACC; only Canarias Information is an FIC (AIP España, GEN 3.3), as Book 1 explains. Same in
  the Anki cards.
* **Glossary, *Best glide speed*** — the symbol V~G~ did not appear in the body. The entry now also
  carries the notation V~best\ glide~ from Book 5.
* **Bibliography** — added AIP España, Regulation (EU) No 748/2012 (Part 21), Implementing
  Regulations (EU) 2023/1770 and 2023/1771, CS-22, CS-ETSO (ETSO-C23, parachutes), Royal Decree
  141/2026, ICAO Doc 9432 and AESA's phraseology guide (A-ASA-FRAS-01). Annexes 4, 5 and 10 join the
  list of the most relevant ICAO annexes. The common part is the same in all the books (#89).
* **cap04, flight plan figure** — redrawn by code from the Spanish book, with an example taken
  from the text: a triangle that starts and ends at a site with no indicator (`ZZZZ` in Items 13
  and 16, `DEP/` and `DEST/` with coordinates in Item 18), turn points as coordinates in Item 15 and
  Item 19 complete, with what is not carried struck out in R/, S/, J/ and D/, the PLB in N/ and, in
  E/, the hours of daylight to sunset. New caption and alt text.
* **EASA syllabus appendix, examination** — gave 10 questions and 20 minutes, the figures of EASA's
  `AMC1 SFCL.135(c)`. In Spain the rule is AESA's AltMoC FOR-EFT-DT01, applicable from 1 July 2022:
  12 questions and 24 minutes, and the combined paper of the four subjects goes from 40 questions in
  80 minutes to 48 in 96.
* **Acknowledgements (front matter)** — Pedro Berlinches’s rating read “FES(A)”, a typo: it is
  “FE(S)”, sailplane flight examiner. Common to all nine books. Finding ED-02h of the book 02
  audit.
* **cap05, cross-reference to Book 2** — “time of useful consciousness”, in lower case, as in
  Book 2. Finding COH-03 of the book 02 audit.
* **cap03** — the cross-reference to Book 3 covers chapters 2, 4 and 8.
* **Bibliography** — Annex 3 joins the ICAO annexes most relevant to the glider pilot; the editions of the Glider Flying Handbook (2024), the Easy Access Rules for Sailplanes (September 2020 revision) and Reichmann's Spanish edition (Paraninfo, 1992) are given. Ported from the Spanish edition.
* **Acknowledgements** — the ✓ legend now says that the review is an instructor's judgement and does not certify every technical or regulatory statement; the sentence on the classic manuals no longer runs into the list of names.
* **Glossary, FPL** — air traffic control service for VFR is given in classes C and D, since
  class B is not used in Spain; class E on its own requires no flight plan, radio or clearance,
  but an FPMZ requires a flight plan, an RMZ a radio and a TMZ a transponder. Common to Books 04,
  07 and 09. Finding NOR-04 of the December 2026 book 07 audit.
* **cap02, IAS and TAS at altitude, and Anki** — it said that drift with wind grows at altitude,
  and the figure added that range changes. It is the other way round: with the same crosswind,
  more TAS gives less drift, and in still air range does not change with altitude, because you
  also lose more height per minute. The text warns that the 2 % per 300 m rule overstates the
  standard atmosphere (22 %, not 27 %, at 4,000 m) and the figure shows it; the V~NE~ example at
  6,000 m becomes 185-200 km/h depending on the AFM. Finding TEC-01 of the December 2026 book 07
  audit.
* **cap01 and cap02, figures that did not show what they claimed** — the polar and weight figure
  was a table with no curves: it now draws both polars, dry and ballasted, on the same tangent.
  The *datum* figure is a table in pounds and inches: an honest caption and an IN REVIEW mark
  until it is replaced. The “effect of CG on stability” figure is a two-seater loading diagram:
  it moves, with its caption, to a new section on balance in a two-seater. Finding TEC-02.
* **cap04, flight plan items, and Anki** — Item 9 with the wake turbulence category (`GLID/L`),
  Item 15 with the `VFR` level and a route in coordinates (no dashes or invented names), `DEST/`
  with coordinates, and Item 19 is completed by **crossing out what you do not carry**. The form
  figure carries an IN REVIEW mark until it is redrawn. Finding TEC-03.
* **cap02, speed limitations, and Anki** — the variation of V~NE~ with altitude is governed not by
  CS 22.1505 but by CS 22.1545(a), which allows a placard or markings on the airspeed indicator.
  V~A~ (manoeuvring) is told apart from V~RA~ (rough air). Finding NOR-01.
* **cap04, flight plan deadlines, and Anki** — the “30 minutes” from a non-H24 controlled
  aerodrome and the “12 miles from the coast”, which the AIP España does not contain, are gone.
  The 60 minutes also apply to crossing a border; an AFIL must reach ATS at least 10 minutes
  before entering controlled airspace. Flight plan mandatory zones (FPMZ) are added. Finding
  NOR-02.
* **cap04, closing the plan, and Anki** — there are no “30 minutes” of grace: the arrival report
  is made as soon as possible, and 30 minutes without news ATS declares the uncertainty phase.
  The five items of the arrival report are added. Finding NOR-03.
* **cap01 and cap02, exercises** — the final glide exercise moves to the end of chapter 2, where
  glide ratio and wind are explained, and its conclusion is corrected: with a 40 km/h headwind
  you arrive 100 m **below** the safety height, not with “two thirds of the margin” used up.
  Chapter 1 gains a cockpit ballast exercise for a 60 kg pilot. Finding PED-01.
* **cap01, overloading, and Anki** — the structural load is the weight times the load factor:
  with more weight, the limit comes at a lower g. The maximum mass of the non-lifting parts is
  added, with why the water in the wings barely loads the root; the centre of pressure is
  qualified with the neutral point. Finding TEC-04.
* **cap02 and cap05, wind and the glide cone, and Anki** — the cone runs down from the glider,
  and with wind its base is a shifted circle (or an oval, if you adapt your speed). The MacCready
  setting between thermals does not depend on the wind; the wind correction is for maximum
  range, and with a tailwind you fly **slower** than best glide speed, never below minimum sink
  speed. Finding TEC-05.
* **cap03 and cap04, regulatory and sporting details, and Anki** — correct link to the FAI
  Sporting Code (SC3, 2025); the 25–45 % rule of the FAI triangle applies from 750 km, not from
  the OLC's 500; a triangle may have two or three turn points. Class E on its own does not
  require a flight plan: an FPMZ, an RMZ (radio) or a TMZ (transponder) do; and air traffic
  control service for VFR is given in classes C and D, since class B is not used in Spain. South
  of 39° N flight information is provided by Sevilla Information. A TMG is filed with its Doc 8643
  designator (`SF25/L`). Finding NOR-04.
* **Consistency** — the arrival margin is 300 m throughout the book (body, summary and Anki); the
  TMG follows the rules of a “general aviation light aeroplane”; speeds in the deck carry
  subscripts, and the human factor points to Book 2: chapter 2 for dehydration and fatigue,
  chapter 4 for hypoxia. Finding COH-01.
* **Figures drawn in code** — the loading envelope separates the labels that overlapped and no
  longer draws an MTOM ceiling the chapter does not give; the three-point method matches the leg
  (20 km) with the 0.5 m/s sink of the text and frees the X axis. None repeats the caption text
  inside any more. The annotated polar, which is not drawn in code, carries an IN REVIEW mark.
  Finding PED-02.

### Added

* **cap01, syllabus content, and Anki** — the three kinds of ballast and the minimum pilot mass
  without ballast, the Part-SAO weighing record, the seat from which a two-seater is flown solo,
  and the cross-reference to lateral balance in Book 6. Finding SYL-01.
* **cap02, syllabus content, and Anki** — how to read the glide ratio off the polar, the graphical
  MacCready construction, and the effect of insects, rain and flaps. Finding SYL-01.
* **cap03, what the rules require before take-off, and Anki** — Part-SAO flight preparation
  (weather and aerodrome information, NOTAMs, airspace activation, fuel in powered sailplanes),
  and survival equipment as one way of complying, not the only one. Finding SYL-01.
* **cap04, flight plan items and messages, and Anki** — Items 7, 10, 13 and 16, and the delay,
  modification and cancellation messages (DLA, CHG, CNL). Finding SYL-01.
* **cap05, re-planning, and Anki** — continue only with a landing option, airspace that becomes
  active, and endurance in powered sailplanes. Finding SYL-01.
* **Syllabus appendix** — format of the theoretical exam: 10 questions in 20 minutes, alone or
  together with three other subjects. Finding SYL-01.
* **Terminology** — fixed, expendable and removable ballast; maximum mass of the non-lifting
  parts; DLA, CHG and CNL messages; flight plan mandatory zone (FPMZ).

### Layout and production

* **Glossary** — entries are set with a hanging indent: the term starts at the margin and the rest
  of the entry is indented.
* **Alternative text for figures** — all ten carry `fig-alt` for the EPUB and the web; on those
  with an IN REVIEW mark it describes what the image shows today, including its Spanish labels.
  Finding ED-01.
* **Typography** — the centre of gravity formula becomes a display equation, and the cap05 deck
  uses the degree sign. Finding ED-01.
* **IN REVIEW marks** — the book loads the shared `figura-corregir.lua` filter, so figures under
  review show the mark and their *(FIX: …)* note.
* **Wording** — the prose pass of the Spanish book is ported chapter by chapter, with no change
  of content: more direct sentences and “glider” where the Spanish said “aeroplane”. Chapter 1
  defines the CG as the mean of the arms weighted by the weights; the wind figure caption in
  chapter 2 explains where the tangent comes from; chapter 4 moves SERA.4001 out of the prose into
  a single footnote. The introduction drops the “farmer's field” and outlines the five chapters.
* **Glossary, entries of this book** — arm, *datum*, moment and MacCready theory are rewritten in
  plainer sentences. Entries shared with other books do not change.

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

**What to reread:** **introduction, box descriptions**, the licence and the bibliography. The rest is wording only.

### Fixed

* **Bibliography and licence** — ported from the Spanish edition: SERA applies directly in Spain;
  new entries for Royal Decree 1180/2018 (which repealed Royal Decree 552/2014) and for the other
  regulations cited in the collection, with links to their consolidated versions; Annexes 17 and 18
  among the most relevant; and the syllabus is attributed to Part-SFCL, not “EASA-FCL”.
  The list of other regulations is no longer described as “consolidated versions”: the links go
  to the original act, from which EUR-Lex and the BOE give access to the consolidated one.


### Changed

* **Introduction and cap01–cap05** — prose reworded to read less like a translation: Spanish-style
  dashed asides become commas, brackets or colons, and some literal phrasings are rewritten. No
  figures, formulas, regulatory quotes or glossary terms change.
* **cap01, reference to Book 8** — the title of Book 8 now reads as on its cover and title
  page: *Aircraft General Knowledge, Airframe, Systems and Emergency Equipment*.

### Layout and production

* **Covers** — front and back covers in English, kept in the book's own `cover/` folder like
  the rest of the English edition.

## [0.8.0] — 24 September 2026

**What to reread:** **the whole book.** First complete translation, from Spanish version 1.0-rc.3.

### Added

* **Front matter, chapters 1–5, syllabus appendix, glossary and bibliography** — translated from the
  Spanish edition, in British English with EASA/ICAO terminology.
* **Chapter titles** — taken verbatim from the subject list of AMC1 SFCL.130 (ED Decision
  2020/004/R). Chapter 1 is therefore *Mass and balance*, where the Spanish reads *Masa y centro
  de gravedad*.
* **Syllabus appendix** — the item list is quoted from the original English AMC1 SFCL.130, not
  translated back from the Spanish.
* **cap01, cap02, glossary** — *MTOW* becomes **MTOM** (maximum take-off mass), the EASA term.
* **Licence page, validation by AESA** — adds that AESA's validation covers the original Spanish
  edition and that this translation has not been submitted to AESA.
* **Acknowledgements** — generated from the same reviewer list as the Spanish book; a ✓ marks the
  reviewers who validated the Spanish edition.
* **Anki decks** — the 42 cards of the five chapters, with the same ids as the Spanish decks.

### Pending

* **Figures** — the four charts drawn in code (cap01 loading envelope, cap02 IAS/TAS and polar
  with weight, cap05 three-point method) are in English. The other six still carry Spanish text:
  cap01 datum and moment table and CG limits chart; cap02 annotated polar and polar with wind;
  cap04 flight plan form; cap05 glide cone illustration.
* **Covers** — front and back covers are still the Spanish ones.
