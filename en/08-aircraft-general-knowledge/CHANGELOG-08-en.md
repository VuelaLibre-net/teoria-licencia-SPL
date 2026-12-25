# Changelog — 08. Aircraft General Knowledge, Airframe, Systems and Emergency Equipment (English edition)

This log exists so that **a reviewer does not have to reread the whole book**. Each entry says what
changed, in which chapter, and whether the change affects the technical content or only the layout.

**How to read it if you are reviewing:** go to the entry for the version you last reviewed and read
only the "What to reread" lines of the later entries. If you have not reviewed any, start with the
oldest.

The English edition is a translation of the Spanish book `08-aeronave-sistemas`. Each `.qmd`
records in its front matter the Spanish file it comes from (`origen`) and the commit of that file it
was translated from (`origen-commit`). Terminology follows `en/terminologia.yml`.

## [In progress]

**What to reread:** how to recognise an L'Hotellier connector that is not properly closed (cap07, the
paragraph and its figure), the undercarriage sheet (cap03) and the electrical system (cap12).

### Content

* **cap07, L'Hotellier connectors** — the text says what to look for: when the ball has gone fully in, **the
  piston shows beside it**. In a connector that is not properly closed the ball looks in place, but the
  piston does not show and the sleeve has stayed up.

### Figures

* **cap03, undercarriage** — the tailwheel of the bottom sailplane is a **breakaway tailwheel**; the figure
  called it “frangible”. The front skid of the classic sailplane is labelled “Nose skid”.
* **cap12, electrical system** — the negative terminal of the battery is drawn to earth, and the screens
  show no frequencies or altitudes.
* **cap06, total energy variometer** — the instruments are labelled with their full names and the dial has
  a scale of 0, ±5 and ±10 m/s.
* **cap06, FLARM** — the dials on the panel have no figures; those in the photo made no sense.

### Layout and production

* **All chapters with figures** — all 21 figures have a new style, with a white background and flat
  drawing, including those that were photos. They are vector drawings, so they stay sharp at any size, and
  together they weigh much less.
* **cap01, tow hook; cap05, airbrake and trim tab; cap06, total energy, and cap10, retractable engine** —
  a thin grey frame surrounds the scene.
* **cap01, cap05, cap09 and cap14** — seven small figures are printed wider.
* **cap08, documents, and cap09, maintenance cycle** — recomposed, without a title and with larger lettering.
* **Bibliography** — added the three emergency parachute manuals the Spanish edition already listed:
  SPEKON RE-5L, SPEKON RE-5L series 5+ and Softie.

## [0.9.1] — 22 December 2026

**What to reread:** nothing; only figure labels and links change, not the text.

### Figures

* **cap01 to cap14** — the figures with Spanish labels are now lettered in English: cockpit,
  sandwich structure, undercarriage, control surfaces, FLARM, total energy system, control
  connectors, legal documents, maintenance cycle, water ballast valves, electrical system,
  bail-out, satellite messenger, survival kit and oxygen system. The drawings are unchanged.

### Layout and production

* **All chapters and the syllabus appendix** — the citations in 80 of the 86 footnotes now link to
  the official source: CS-22 Amendment 3, the EASA Easy Access Rules for Sailplanes, Regulations
  2018/1976, 1321/2014, 748/2012 and 2023/1770, EASA SIB 2019-07R1 and the AESA AltMoC. The wording
  of the notes is unchanged. EU regulations open their current text in English on EUR-Lex; Spanish
  legislation links to the BOE in Spanish, as there is no official translation. The accepted sources
  are listed in `tools/fuentes.yml`. The calculation note in cap02 and the cap13 notes citing
  parachute manufacturers' manuals (SPEKON, Softie) and ETSO-C23 stay unlinked.

## [0.9.0] — 20 December 2026

**What to reread:** **the whole book**, which was corrected after the December 2026 audit of the
Spanish book: above all cap02, cap04, cap06, cap09, cap10, cap13 and cap14 (new section on emergency
exit aids), the tables in cap04, cap06 and cap12, the glossary entries listed below, the syllabus
appendix (exam format) and the Anki cards of every chapter. Also the bibliography and the
acknowledgements.

### Fixed

* **cap02**: limit and ultimate load explained again, with glossary and card.
* **cap13, emergency parachutes**: chapter and cards rewritten.
* **cap14**: first-aid kit added to the survival kit.
* Corrected figures, with their captions and descriptions.
* **Bibliography** — added AIP España, Regulation (EU) No 748/2012 (Part 21), Implementing
  Regulations (EU) 2023/1770 and 2023/1771, CS-ETSO (ETSO-C23, parachutes), Royal Decree 141/2026,
  ICAO Doc 9432 and AESA's phraseology guide (A-ASA-FRAS-01). Annexes 4, 5 and 10 join the list of
  the most relevant ICAO annexes. The common part is the same in all the books (#89).
* **cap06, ADI2 airspeed indicator figure** — no longer marked for revision. The “60 fps” label is
  shown by the instrument's own display, which reports the frame rate it is drawing, so the
  figure stays as it is.
* **EASA syllabus appendix, examination** — gave 10 questions and 20 minutes, the figures of EASA's
  `AMC1 SFCL.135(c)`. In Spain the rule is AESA's AltMoC FOR-EFT-DT01, applicable from 1 July 2022:
  12 questions and 24 minutes, and the combined paper of the four subjects goes from 40 questions in
  80 minutes to 48 in 96.
* **Acknowledgements (front matter)** — Pedro Berlinches’s rating read “FES(A)”, a typo: it is
  “FE(S)”, sailplane flight examiner. Common to all nine books. Finding ED-02h of the book 02
  audit.
* **Bibliography** — Annex 3 joins the ICAO annexes most relevant to the glider pilot; the editions of the Glider Flying Handbook (2024), the Easy Access Rules for Sailplanes (September 2020 revision) and Reichmann's Spanish edition (Paraninfo, 1992) are given. Ported from the Spanish edition.
* **Acknowledgements** — the ✓ legend now says that the review is an instructor's judgement and does not certify every technical or regulatory statement; the sentence on the classic manuals no longer runs into the list of names.
* **Glossary, “Trim”** — takes the definition from book 05: a secondary control surface that relieves the pressure on the stick and is reset at every change of flight regime. The previous one described the mechanism (spring or tab, green lever), which chapter 5 still explains. Ported from the Spanish edition.
* **cap02, ultimate load, Glossary and Anki** — it said that the ultimate load is the one that
  breaks the structure. The ultimate load is 1.5 times the limit load, and the structure must
  withstand it for at least three seconds without failing, even if it is left deformed: failure
  comes when it is exceeded. With +5.3 g limit, +7.95 g. In the glossary, flutter no longer
  appears only “above V~NE~”: play, altered mass balances or water in the surfaces can trigger it
  below. Finding TEC-01 of the December 2026 book 08 audit.
* **cap02 to cap06, figures** — the V-n diagram was an FAA chart in miles per hour, with limits
  that are not those of CS-22: it is replaced by the one from Book 5, drawn to CS-22 in km/h, and
  moved to “Design categories”. The CG calculation figure in cap04 had moments that did not come
  from multiplying mass by arm: it becomes a table in the text with the exact arithmetic, the
  *datum* and the limits. The undercarriage, flaps and total energy variometer figures carry an
  IN REVIEW mark until they are redrawn. Finding TEC-02.
* **cap04, mass and ballast, Glossary and Anki** — the maximum mass of the non-lifting parts is not
  the mass without water: it excludes the wings and is the limit of the wing-fuselage joint. The
  lead weights fitted according to the pilot are **removable trim ballast**, secured in their
  mountings and counted as load; **fixed ballast** is permanent and part of the empty mass. A
  forgotten fin ballast moves the CG aft with any pilot, and the tail dolly is added. Findings
  TEC-03 and PED-02.
* **cap04, weighing, and Anki** — Part-SAO requires weighing before first entry into service and
  again when the effect of a modification or repair is not accurately known. The weighing is
  signed by certifying staff, and the pilot-in-command checks before every flight that mass and
  CG are within limits. Finding NOR-01.
* **cap06, blocked sources, Glossary and Anki** — no more “you are left blind”: a table says what
  each instrument shows with the pitot or the static vents blocked. The danger is the false
  reading. Finding TEC-04.
* **cap06, airspeed indicator and equipment, and Anki** — the yellow triangle is the **minimum**
  recommended approach speed; the arcs are defined at maximum mass, the green one with flaps
  neutral and undercarriage retracted, and powered sailplanes carry the blue V~Y~ line. The arcs
  card gains the white arc. Additional instruments are also required without a natural horizon,
  and night lights, with the independent torch, come from SAO.IDE.110. Finding NOR-02.
* **cap07 to cap10, body, summaries and Anki** — what the summary and the cards taught without the
  chapter explaining it moves into the body: loose articles in the cockpit (cap07), the daily
  inspection and the defect record (cap09), and the start height, shock cooling and the mirror
  (cap10). The card on an expired ARC no longer says the insurance “covers nothing”. Finding
  COH-01.
* **cap08, documents on board** — the figure labels the ARC as a certificate of airworthiness and
  mixes what goes on board with what stays at the aerodrome: it carries an IN REVIEW mark. Finding
  TEC-05.
* **cap09, CofA and pilot-owner maintenance, and Anki** — the CofA belongs to each aircraft, not to
  the type, and does not expire while airworthiness is maintained. Appendix II to Part-ML lists
  exclusions, not example tasks. Designated members of a non-profit club may also do that
  maintenance, and the aircraft may not be used in declared commercial
  operations (subpart DEC of Part-SAO). Finding NOR-03.
* **cap10, engine, and Anki** — the start height is above the ground (AGL) and set by the AFM.
  Shock cooling is explained properly. The 30-45 minute reserve belongs to a TMG cruising under
  power, not to a sustainer. Part-SAO rules on fuel and batteries, AVGAS UL91 and the drop in
  manifold pressure with a constant-speed propeller are added. Finding TEC-06.
* **cap11, water ballast, and Anki** — the polar moves right and down, the best glide ratio does
  not change and is reached at a higher speed, and the minimum sink gets worse. Water is always
  dumped before an outlanding, and on a runway according to the AFM. Finding TEC-07.
* **cap12, batteries, Glossary and Anki** — LiFePO4 is the most stable lithium chemistry; the ones
  that catch fire easily are the lithium-ion and polymer propulsion batteries. A table compares
  lead-acid and LiFePO4. The Part-SAO rule on energy in flight concerns propulsion, not avionics: a
  section on propulsion batteries is added. Finding TEC-08.
* **cap13, parachutes, and Anki** — the decision to bail out is taken at 250-300 m AGL and 150 m is
  the critical threshold, as in Book 6. The sequence has the same five steps as Book 6, and the
  figure becomes its own. A Regulation box, the static line and its red anchorage and the
  pre-flight inspection are added. Finding TEC-09.
* **cap12 and cap14, figures** — the electrical diagram, the satellite messenger shown as a beacon
  and the EDS figure carry an IN REVIEW mark. The text tells 406 MHz beacons apart from commercial
  satellite messengers. Finding TEC-05.
* **cap05, cap07, cap08 and cap09, regulations, Glossary and Anki** — canopy handle colours and
  which hand operates each control; the PCC is mandatory when the AFM or the club requires it and
  always recommended by EASA; the documents on board, electronic format and journey log separated
  from maintenance records; in Part-ML, who issues the ARC, the 90 and 30 days, the tolerance of
  the minimum inspection programme, who signs the CRS and when an SB is mandatory. Finding NOR-04.
* **Glossary, cap07, cap11 and cap12, technical details, and Anki** — Schempp-Hirth airbrakes
  nearly always come out of the upper surface only; sealing tape helps across the whole speed
  range; water ballast is filled at low pressure, with an outside air thermometer and only the
  additives in the AFM; main fuse and one per item of equipment. Finding TEC-10.
* **cap03, undercarriage that will not lower, and Anki** — before the g load, the AFM, the latch,
  obstructions and V~LO~; the g load only if the AFM does not forbid it; if it does not lock down,
  retract it fully; and land on grass with harnesses tight and no wheel brake. Pending validation
  by an instructor (#91). Finding PED-01.
* **cap03, cap05, cap07 and Glossary, summary and body** — the brake test, the inspection of rods
  and cables and the reading of the L'Hotellier figure move into the body; the PCC covers every
  surface, also with automatic connections. Finding PED-02.
* **cap01, cap06, cap09 and cap14, secondary figures** — the numbered cockpit, the digital airspeed
  indicator, the FLARM photo, the maintenance cycle and the survival kit carry an IN REVIEW mark.
  Finding PED-03.
* **All figures, references** — each figure is cited in the paragraph that explains it. Finding
  COH-02.

### Added

* **cap02, syllabus content, and Anki** — the five stresses on the structure, the CS-22 design
  gusts and the reduced load factor with airbrakes out (+3.5 g / −1.5 g). Finding SYL-02 of the
  December 2026 book 08 audit.
* **cap03, syllabus content, and Anki** — wheels and tyres (pressure placard, creep mark), the
  over-centre lock of the retractable undercarriage, the warning and V~LO~. Finding SYL-02.
* **cap06, syllabus content, and Anki** — how each pressure instrument works, the 8.33 kHz radio
  with 121.5 MHz, the transponder (1,030/1,090 MHz, Mode S, TMZ), the limits of FLARM and the
  permitted compass deviation. Finding SYL-02.
* **cap10, syllabus content, and Anki** — which licence a TMG or self-launching requires,
  feathering, the engine mount, the firewall, the CG and the pitching moment of the pylon, and
  cooling, lubrication and the mixture control. Finding SYL-02.
* **cap14, emergency exit aids, Glossary and Anki** — the chapter did not cover syllabus item 8.14.
  New opening section: a canopy that jettisons cleanly and the Röger hook, 200 daN handholds,
  NOAH, getting out of an upturned sailplane and the whole-aircraft parachute. The glossary gains
  “NOAH” and “Röger hook”. Finding SYL-01.
* **Appendix, examination** — format of the official examination: 10 questions in 20 minutes, or a
  combined paper of 40 questions in 80 minutes. Finding SYL-03.
* **cap05, flaps and airbrakes, Glossary and Anki** — some training sailplanes and many motor
  gliders have landing flaps; with airbrakes out the stall speed rises slightly. Finding ED-01.

### Layout and production

* **Glossary** — entries are set with a hanging indent: the term starts at the margin and the rest
  of the entry is indented.
* **All figures** — every figure has a screen-reader description (`fig-alt`); unused and replaced
  images are removed. Findings ED-01 and COH-02.
* **Whole book** — regulatory references move into footnotes, placed after the punctuation, and
  dense regulatory paragraphs become short lists (cap04 weighing, cap06 additional instruments,
  cap09 ARC extension, pilot-owner exclusions and deferred defects). Ported from the prose review
  of the Spanish edition.

## [0.8.3] — 21 November 2026

**What to reread:** nothing. The content is unchanged since `0.8.2`: only the PDF index, which is
layout.

### Layout and production

* **PDF index** — every entry now uses the glossary headword instead of the longest search key or a stray piece of its definition. Acronyms are listed both under the acronym and under its expansion (“CTR” and “Control Zone”). The change is in the shared filter `glosario-enlaces.lua` and affects every book (#46).

## [0.8.2] — 18 November 2026

**What to reread:** nothing. The content does not change from `0.8.1`: only the acknowledgements.

### Layout and production

* **Acknowledgements** — Pedro Berlinches, Luís Ferreira, Encarnación Novillo-Fertrell, Carlos Bravo and Sergi Pujol now carry the ✓ for validating the Spanish edition of this book.

## [0.8.1] — 2 October 2026

**What to reread:** **cap09, Minimum Inspection Programme and ARC extension**, **cap08** (ARC and insurance), **cap14** (oxygen AMC, “oxygen and descend” and the cannula limit), the licence and the bibliography. The rest is wording only.

### Fixed

* **cap14, oxygen** — ported from the Spanish edition (audit of book 02): the rule becomes
  “oxygen and descend”, because 100 % is a setting of mask regulators, not of a cannula or an EDS;
  and a cannula is only good up to about 18,000 ft, above which you need a mask.
* **cap08, insurance** — “without a valid ARC the insurance covers nothing” becomes “the insurer
  may refuse to cover you or seek recovery from you, depending on the policy”, also in the
  chapter opening. Ported from the Spanish edition.
* **cap09 and its Anki deck, ARC extension** — under ML.A.902, not ML.A.901, and on condition that
  the same CAMO or CAO has managed the continuing airworthiness without interruption.
* **cap14, AMC1 SAO.OP.150** — an acceptable means of compliance (“should”).
* **Bibliography and licence** — ported from the Spanish edition: SERA applies directly in Spain;
  new entries for Royal Decree 1180/2018 (which repealed Royal Decree 552/2014) and for the other
  regulations cited in the collection, with links to their consolidated versions; Annexes 17 and 18
  among the most relevant; and the syllabus is attributed to Part-SFCL, not “EASA-FCL”.
  The list of other regulations is no longer described as “consolidated versions”: the links go
  to the original act, from which EUR-Lex and the BOE give access to the consolidated one.
* **cap09 and its Anki deck, Minimum Inspection Programme (ML.A.302)** — the floor of “every year
  or every 100 h, whichever comes first” was applied to every sailplane. The Part-ML MIP requires
  an annual inspection for sailplanes and powered sailplanes, with no hours limit; the 100 h limit
  applies only to touring motor gliders (TMG). Corrected in the Spanish edition at the same time.

### Changed

* **cap01, cap02, cap04, cap06, cap09, cap10, cap12 and cap13** — a pass on the prose: about fifteen
  long sentences split or made more direct. Content, figures and terminology unchanged.
* **Introduction and cap01–cap03, cap05–cap08, cap10, cap11, cap13 and cap14** — a second pass on
  the prose: about thirty set phrases made plainer and more direct. Content, figures and
  terminology unchanged.
* **cap04 and its Anki deck** — the Spanish *Certificado de Pesaje* is called the weighing record,
  as in book 07.

## [0.8.0] — 30 September 2026

**What to reread:** **the whole book.** First complete translation, from Spanish version 0.9.6 plus
the ballast glossary entry and the corrected epigraph.

### Added

* **Front matter, chapters 1–14, the appendix, glossary and bibliography** — translated from the
  Spanish edition, in British English with EASA/ICAO terminology.
* **Title** — *Aircraft General Knowledge, Airframe, Systems and Emergency Equipment*, as on the
  cover. AMC1 SFCL.130 names the subject “Aircraft general knowledge, airframe and systems and
  emergency equipment”; the references to Book 8 in the other English books now use the cover
  title too.
* **Chapter titles** — taken verbatim from the subject list of AMC1 SFCL.130 (ED Decision
  2020/004/R), items 8.1 to 8.14. The syllabus appendix quotes that list rather than translating
  the Spanish one back.
* **Epigraph** — Antoine de Saint-Exupéry's words from *Wind, Sand and Stars* (1939), quoted in
  their English edition. The Spanish edition attributed to him a sentence whose second half does
  not appear in *Terre des hommes*; it has been corrected in the same change.
* **Regulatory quote** — cap14 quotes SAO.OP.150 in the official English text of Regulation (EU)
  2018/1976, the same wording as book 02.
* **Regulation** — the requirements the chapters cite (SAO.IDE.105, SAO.GEN.155, SAO.OP.120,
  SAO.OP.145, SFCL.045, and CS 22.29, 22.303, 22.337, 22.561, 22.711, 22.713, 22.780, 22.1545 and
  22.1555) were checked against the Easy Access Rules for Sailplanes and CS-22 Amendment 3. They
  are paraphrases, not quotes.
* **Mass** — the Spanish MTOW (*Maximum Take-Off Weight*) becomes MTOM (*maximum take-off mass*),
  as EASA writes it and as `en/terminologia.yml` decides.
* **Spanish context** — the Spanish ITV (periodic roadworthiness test) is kept with a gloss, and
  CRISE is presented as a mnemonic built on Spanish words, as in book 06.
* **Glossary** — 46 entries in English alphabetical order; 24 of them reuse the English definition
  already published in books 01 to 07, where the Spanish text is identical. The new heading
  *Ballast* has been added to `en/terminologia.yml`. These headings are still proposals pending
  review: FLARM, Flaps, Gelcoat, Hypoxia, L'Hotellier connector, LiFePO4 (lithium iron phosphate
  battery), Load factor (n), Part-ML (Maintenance of light aircraft), Pitot-static system,
  Polyurethane (PU), Retractable undercarriage, Sandwich construction and Variometer.
* **Anki decks** — the 81 cards of the fourteen chapters, with the same ids as the Spanish decks.

### Pending

* **Figures** — all 22 figures still carry Spanish text.
* **Carried over from the Spanish edition**, to be fixed there first and then ported:
  * the load factor table in cap02 has no `{#tbl-…}` identifier, so the PDF drops its caption and
    the table is missing from the list of tables;
  * the chapters use straight quotes ("…") in 27 places instead of «…».
