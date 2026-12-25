# Changelog — 06. Operational Procedures (English edition)

This log exists so that **a reviewer does not have to reread the whole book**. Each entry says what
changed, in which chapter, and whether the change affects the technical content or only the layout.

**How to read it if you are reviewing:** go to the entry for the version you last reviewed and read
only the "What to reread" lines of the later entries. If you have not reviewed any, start with the
oldest.

The English edition is a translation of the Spanish book `06-procedimientos-operativos`. Each
`.qmd` records in its front matter the Spanish file it comes from (`origen`) and the commit of that
file it was translated from (`origen-commit`). Terminology follows `en/terminologia.yml`.

## [In progress]

**What to reread:** six figures: boxing the wake (cap02), thermal centring and the mountain wave
(cap03), the airbrakes (cap04), the 7 S (cap05) and the crosswind landing (cap06). The text of the
chapters does not change.

### Figures

* **cap02, boxing the wake** — the low tow position (B) is below the wake; the figure drew the sailplane
  inside it. The route has arrows showing the direction given in the text.
* **cap03, thermal centring** — the new circle is centred on the core.
* **cap03, mountain wave** — a green relief that looked like terrain below the rotors is gone.
* **cap04, airbrakes** — the three paths end at the same touchdown point. A note says that the angles
  are exaggerated.
* **cap05, the 7 S** — the surroundings icon shows the 1:10 rule: from the top of a 10 m tree, 100 m of
  field are used up.
* **cap06, crosswind landing** — at 110 km/h airspeed with 19 km/h of wind, the ground speed is
  **93 km/h** with the wind at 30° (it said 94). At 90°, the correction is about **10°** and the speed
  **108 km/h** (it said 9.5° and 109).

### Layout and production

* **All chapters** — 16 figures have a new style, with a white background and flat drawing. They are
  vector drawings, so they stay sharp at any size and weigh less. The photo of the weak links, the
  ASK 21 inspection checklist and the MacCready ring do not change.
* **cap01, pre-flight inspection** — the route has arrows. The alternative text mixed up the wings:
  stop 2 is the left wing and stop 7 the right.
* **cap02, winch launch phases** — each angle is marked with an arc from the horizontal.
* **cap06, visual scanning** — shorter labels.
* **cap07, asymmetric ballast** — labelled “View from behind”.
* **Bibliography** — added the five sources the Spanish edition already listed: the BGA guide on
  parachuting after a mid-air collision, the SZD-51-1 *Junior* flight manual and the emergency
  parachute manuals (SPEKON RE-5L, RE-5L series 5+ and Softie).

## [0.9.1] — 22 December 2026

**What to reread:** nothing; only figure labels and links change, not the text.

### Figures

* **cap01 to cap08** — the figures with Spanish labels are now lettered in English: pre-flight
  route, tow positions, winch phases, thermal centring, wave, airbrakes, circuit, pilot-induced
  oscillation, outlanding, scan cycle, crosswind, asymmetric ballast, bail-out and parachute
  landing. The drawings are unchanged. The ASK 21 flight manual checklist page is reproduced as
  printed, in Spanish.

### Layout and production

* **All chapters and the syllabus appendix** — the citations in 26 of the 36 footnotes now link to
  the official source: Part-SAO, Part-SFCL and SERA, CS-22 and the EASA Easy Access Rules for
  Sailplanes, FAA AC 90-48E and AC 90-23G, the BGA guide on parachuting after a mid-air collision
  and the AESA AltMoC. The wording of the notes is unchanged. EU regulations open their current text
  in English on EUR-Lex; Spanish legislation links to the BOE in Spanish, as there is no official
  translation. The accepted sources are listed in `tools/fuentes.yml`. Notes citing Reichmann's
  book, the *Junior* flight manual and the parachute manuals (SPEKON, Softie) stay unlinked.

## [0.9.0] — 20 December 2026

**What to reread:** all eight chapters, the glossary, the bibliography and the syllabus appendix. The changes are ported from the Spanish edition (December 2026 audit, issue #85).

### Fixed

* **Latest Spanish revision** — emergency parachute chapter rewritten, thermal centring
  (Reichmann method 3), positive control check, airbrakes, and new figures with their descriptions.
* **cap06, icing** — the text only said «descend at once». As in Book 3, the first step is now to
  leave the cloud or the precipitation with a 180° turn, with a warning that in freezing rain (FZRA)
  the warm air is usually above and descending may not be enough: if you cannot get out of it, land
  as soon as possible. Same in the summary box and the Anki card.
* **Glossary, *Icing*** — takes the Book 3 definition, with the 180° turn and the freezing rain
  exception.
* **Glossary, *Flutter*** — it said flutter occurs «above V~NE~». It now takes the Book 8
  definition, which explains it can occur below V~NE~.
* **Bibliography** — added AIP España, Regulation (EU) No 748/2012 (Part 21), Implementing
  Regulations (EU) 2023/1770 and 2023/1771, CS-ETSO (ETSO-C23, parachutes), Royal Decree 141/2026,
  ICAO Doc 9432 and AESA's phraseology guide (A-ASA-FRAS-01). Annexes 4, 5 and 10 join the list of
  the most relevant ICAO annexes. The common part is the same in all the books (#89).
* **EASA syllabus appendix, examination** — gave 10 questions and 20 minutes, the figures of EASA's
  `AMC1 SFCL.135(c)`. In Spain the rule is AESA's AltMoC FOR-EFT-DT01, applicable from 1 July 2022:
  12 questions and 24 minutes, and the combined paper of the four subjects goes from 40 questions in
  80 minutes to 48 in 96.
* **Acknowledgements (front matter)** — Pedro Berlinches’s rating read “FES(A)”, a typo: it is
  “FE(S)”, sailplane flight examiner. Common to all nine books. Finding ED-02h of the book 02
  audit.
* **Summary of cap01, IMSAFE** — it said that a single “yes” is enough to keep you on the ground,
  but the questions on the list have mixed polarity (for F and E, “yes” means fit). It now says “a
  single unfavourable item”, as in the body of the chapter. Finding COH-03 of the book 02 audit.
* **Glossary, wake turbulence** — the dangerous roll comes from entering the vortex aligned with the generating aircraft's track; crossing it gives jolts and sudden loads. Same wording as in Book 3.
* **Bibliography** — Annex 3 joins the ICAO annexes most relevant to the glider pilot; the editions of the Glider Flying Handbook (2024), the Easy Access Rules for Sailplanes (September 2020 revision) and Reichmann's Spanish edition (Paraninfo, 1992) are given. Ported from the Spanish edition.
* **Acknowledgements** — the ✓ legend now says that the review is an instructor's judgement and does not certify every technical or regulatory statement; the sentence on the classic manuals no longer runs into the list of names.
* **cap01, documents on board, and Anki** — Part-SFCL and Part-SAO are Annexes III and II of
  Regulation 2018/1976, not separate regulations. The list adds the filed flight plan, the operator
  declaration and the motorglider's noise certificate; it says what may be carried as a copy or in
  electronic form (not the licence) and what a student carries on a solo flight. Finding NOR-01 of
  the December 2026 audit.
* **cap02, slack line** — it was put down to the sailplane dropping back; it appears when the
  sailplane closes on the tug or gains speed on it. Finding TEC-03 of the December 2026 audit.
* **cap02 and cap07, the “cannot release” signal, and Anki** — the sailplane moves low and to the
  left of the tug and rocks its wings; the tug releases from its end. If it cannot either, it yaws
  repeatedly and both land in formation. Finding COH-01 of the December 2026 audit.
* **cap03, centring the thermal, and Anki** — the rule was reversed: you widen (flatten) the turn
  when the climb improves and tighten it when it gets worse. The text now explains how to read the
  lake figure. Finding TEC-01 of the December 2026 audit.
* **cap03, the MacCready ring, and Anki** — it is for completing the task in the shortest time, not
  for getting as far as possible; with the ring at zero you fly best glide. It needs a total energy
  variometer. Finding TEC-14 of the December 2026 audit.
* **cap03, water ballast, and Anki** — it is dumped before landing; if a type may land with
  ballast, its flight manual says so. Finding TEC-14 of the December 2026 audit.
* **cap04, sideslip figure** — it shows coordination errors in a turn, not the deliberate sideslip
  on the approach. It is marked “IN REVIEW”, with what needs fixing in the caption, until it is
  redrawn; the text now cites it. Finding TEC-10 of the December 2026 audit.
* **cap04, gust factor and sideslip recovery, and Anki** — the gust increment is half the difference
  between gust and mean wind, unless the AFM or the club says otherwise; a worked exercise shows the
  error of adding it twice. The sideslip recovery is corrected. Finding TEC-12 of the December 2026
  audit.
* **cap05, fallow and how to leave the sailplane** — fallow land is a good choice only if it has not
  been ploughed. On the ground, in a strong wind, the sailplane is left across the wind with the
  into-wind wing on the ground. Finding TEC-14 of the December 2026 audit.
* **cap06, see and avoid, and Anki** — the “3 seconds” of reaction were 12.5 according to the FAA
  (AC 90-48E): about 1,000 metres at a 300 km/h closing speed. New section with the breakdown, a
  worked exercise and a reference to Book 2, chapter 2. Finding TEC-02 of the December 2026 audit.
* **cap06, FLARM** — distinguishes classic FLARM from PowerFLARM, which also receives ADS-B and
  transponders, and mentions FANET+. Finding TEC-11 of the December 2026 audit.
* **cap06, wake turbulence and crosswind, and Anki** — every aircraft produces a wake from rotation
  (AC 90-23G); for helicopters, keep three rotor diameters away. In a crosswind the aileron is held
  into wind, and the wing-low technique is explained. Findings TEC-14 and COH-01 of the December
  2026 audit.
* **cap07, cable break figure** — it covered aerotow only, in feet, and told you to land downwind
  at 800 ft. New figure drawn by code, in metres above the ground, for winch and aerotow, with the
  figures from the text. Finding TEC-09 of the December 2026 audit.
* **cap07, heights in feet** — 70 m ≈ 230 ft and 150 m ≈ 490 ft, the same throughout the book.
  Finding TEC-13 of the December 2026 audit.
* **cap07, *flutter*, and Anki** — adds the +3.5 g limit with airbrakes extended (CS 22.345(a)) and
  that the airbrakes are used within the flight manual limits. Finding TEC-05 of the December 2026
  audit.
* **cap07, pitot and static, and Anki** — a pitot blocked with the drain open (the airspeed
  indicator falls to zero) is now told apart from one with the drain blocked too; with the static
  blocked, the airspeed indicator over-reads as you descend and you risk a stall on final. Finding
  TEC-04 of the December 2026 audit.
* **cap07, asymmetric ballast figure** — it has the heavy wing up and the light wing's aileron down.
  It is marked “IN REVIEW”, with what needs fixing in the caption, until it is redrawn. Finding
  TEC-08 of the December 2026 audit.
* **cap07, engine fire, and Anki** — the AFM procedure applies, fuel first, and an engine on fire
  is never retracted. Finding TEC-14 of the December 2026 audit.
* **cap08, bail-out heights, and Anki** — the minimum opening height (about 100–150 m) and the
  decision height for starting to bail out (250–300 m above the ground) were confused; the sum now
  adds up. At low height you do not count: you pull the handle as soon as you are clear. Finding
  TEC-06 of the December 2026 audit.
* **cap08, the canopy and the side to jump, and Anki** — the canopy is jettisoned as the flight
  manual says; which side to jump from is something to discuss with your instructor. Finding TEC-07
  of the December 2026 audit.
* **cap08, bail-out sequence figure** — it had a typo, the pilot jumped towards the tail and the
  pull on the ripcord was missing. New five-panel plate: canopy, harness, free fall with the count
  only if there is height to spare, D-ring and open parachute (labels still in Spanish). Finding
  PED-01 of the December 2026 audit.
* **cap02, Tost weak links figure** — the image repeated the table in the text, in English. It is
  now only the photo of the fanned-out weak links, with no text, the same in both editions; the
  table in the chapter stays. Finding PED-01 of the December 2026 audit.
* **Glossary, emergency parachute** — opened manually or automatically by a static line. Finding
  ED-02 of the December 2026 audit.
* **Glossary, IMSAFE** — the last letter is Emotion / Eating, as in Book 2.

### Added

* **cap01, Part-SAO pre-flight checks** — meteorology, icing and fuel (SAO.OP.135, 140 and 145).
  Finding SYL-01 of the December 2026 audit.
* **cap02, winch launch and aerotow** — the five winch phases with the figure, the low tow position
  and the recent experience for each method (SFCL.155), with a reference to Book 1, chapter 4.
  Findings SYL-01 and PED-01 of the December 2026 audit.
* **cap03, traffic in the thermal** — everyone turns the same way as the first sailplane in it,
  with an Anki card; overtaking between sailplanes moves to cap06 (SERA.3210(c)(3)(i)). Finding
  SYL-01 of the December 2026 audit.
* **cap05, survival equipment** — ELT or PLB, signals and equipment for areas where search and
  rescue would be difficult (SAO.IDE.125). Finding SYL-01 of the December 2026 audit.
* **cap06, aerodromes with mixed traffic and cloud flying** — two new sections; the second covers
  the cloud flying rating (SFCL.215) and the equipment it requires (SAO.IDE.105(b)), with an Anki
  card. Finding SYL-01 of the December 2026 audit.
* **cap07, undercarriage failure** — promised by the introduction: fly first, try again and, if it
  will not come down, land with the undercarriage retracted. With an Anki card. Finding SYL-01 of
  the December 2026 audit.
* **Worked exercises** — approach speed with gusts (cap04), usable field length past an obstacle
  (cap05) and distance covered in 12.5 seconds (cap06). Finding PED-02 of the December 2026 audit.
* **Bibliography** — the *Pilot's Handbook of Aeronautical Knowledge* (FAA-H-8083-25C), FAA
  circulars AC 90-48E and AC 90-23G, and DG Flugzeugbau. Finding ED-01 of the December 2026 audit.
* **Syllabus appendix, examination format** — 10 questions in 20 minutes, or 40 in 80 minutes
  together with the other three subjects that can be combined (AMC1 SFCL.135(c)). Finding ED-02 of
  the December 2026 audit.

### Changed

* **cap01, CB-SIFT-CBE** — says that the mnemonic is the English one used in Europe. Finding
  PED-02 of the December 2026 audit.
* **Anki cards** — the lists on several cards display as lists. Finding ED-01 of the December 2026
  audit.

### Layout and production

* **Glossary** — entries are set with a hanging indent: the term starts at the margin and the rest
  of the entry is indented.
* **Regulatory references** — article codes move to footnotes (cap01 to cap08), as in the Spanish
  edition.
* **Figures in review** — the plates of the traffic circuit, the Tost weak links, PIO, crosswind
  and the parachute landing are marked “IN REVIEW” until they are redrawn,
  like the sideslip and asymmetric ballast plates. Finding PED-01 of the December 2026 audit.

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

**What to reread:** the glossary entry *Release failure (towhook jam)*, the winch calls in cap02, **cap01** (IMSAFE), **cap03** (oxygen in wave flying), the licence and the bibliography. The rest is wording only.

### Fixed

* **cap01, IMSAFE, and cap03, oxygen in wave flying** — ported from the Spanish edition (audit of
  book 02): a cold stops the middle ear equalising especially in the descent; alcohol, 8 hours
  under EASA's AMC (12 to 24 hours is the FAA's recommendation); and oxygen in wave flying under
  SAO.OP.150 and its AMC1, not “from 3,000–4,000 metres”.
* **cap01** — the cross-reference to interception in Book 4 is chapter 6 (only the source is
  updated: the English already said so).
* **Bibliography and licence** — ported from the Spanish edition: SERA applies directly in Spain;
  new entries for Royal Decree 1180/2018 (which repealed Royal Decree 552/2014) and for the other
  regulations cited in the collection, with links to their consolidated versions; Annexes 17 and 18
  among the most relevant; and the syllabus is attributed to Part-SFCL, not “EASA-FCL”.
  The list of other regulations is no longer described as “consolidated versions”: the links go
  to the original act, from which EUR-Lex and the BOE give access to the consolidated one.
* **Glossary, Release failure (towhook jam)** — the signal to the tug was described from “a raised
  position to the side”, the opposite of cap07. It now says what the chapter says: low and to the
  left of the tug, rocking the wings, and never above it, because climbing above the tug lifts its
  tail (kiting) and can drive it into the ground. Corrected in the Spanish edition at the same time.

### Changed

* **cap02, winch calls** — given first in English and then in Spanish, in italics, as in
  Book 4. The full-power call is now the standard “All out, all out, all out” instead of a literal
  “Launch, launch, launch”, and “Glider free” becomes “Glider released”.
* **cap01–cap08** — a pass on the prose: over twenty long sentences split into shorter ones.
  Content, figures and terminology unchanged.
* **Introduction and cap01–cap08** — a second pass on the prose: the chapter openings rewritten
  more directly and about twenty set phrases made plainer. Content, figures and terminology
  unchanged.

### Layout and production

* **Covers** — front and back covers in English.

## [0.8.0] — 28 September 2026

**What to reread:** **the whole book.** First complete translation, from Spanish version 1.0-rc.3
plus the corrected epigraph.

### Added

* **Front matter, chapters 1–8, the appendix, glossary and bibliography** — translated from the
  Spanish edition, in British English with EASA/ICAO terminology.
* **Chapter titles** — taken verbatim from the subject list of AMC1 SFCL.130 (ED Decision
  2020/004/R), items 6.1 to 6.8. The syllabus appendix quotes that list rather than translating
  the Spanish one back.
* **Epigraph** — Wilbur Wright's words, from a letter to his father of 23 September 1900, quoted
  in their original English. The Spanish edition attributed an unsourced sentence to Neil
  Armstrong; it has been corrected in the same change.
* **Regulation** — the requirements in cap01 (SFCL.045, SFCL.115(a)(2), SFCL.125, SFCL.160(e),
  SAO.GEN.130(d)(4) and SAO.GEN.155) were checked against the official English text in the Easy
  Access Rules for Sailplanes, and the weak link reference in cap02 against CS 22.581(b)(2) of
  CS-22 Amendment 3. They are paraphrases, not quotes.
* **Mnemonics** — CB-SIFT-CBE, FUSTALL, WULF, the 7 S and IMSAFE are built on English words and are
  used as they are. CRISE and the “3 P” of the cable-break drill come from Spanish words: they keep
  their letters, and each letter carries its English gloss.
* **Winch radio calls** — as in book 04, the calls between pilot and winch driver are given in
  Spanish, as they are heard at Spanish airfields, in italics between «angle quotes», followed by
  their English translation.
* **Bibliography** — the common bibliography plus the two entries specific to this book: CS-22
  Amendment 3 and the Tost catalogue.
* **Glossary** — 34 entries in English alphabetical order; 7 of them reuse the English definition
  already published in books 01, 02, 03, 05 and 07, where the Spanish text is identical. These
  headings are still proposals pending review in `en/terminologia.yml`: CB-SIFT-CBE, CRISE,
  Decision height, Emergency parachute, FLARM, FUSTALL, IMSAFE, Launch failure, The 7 S, Thermal,
  Traffic circuit (aerodrome circuit) and WULF.
* **Anki decks** — the 74 cards of the eight chapters, with the same ids as the Spanish decks.

### Pending

* **Figures** — all 20 figures still carry Spanish text.
* **Covers** — front and back covers are still the Spanish ones.
* **Carried over from the Spanish edition**, to be fixed there first and then ported:
  * cap01 sends the reader to chapter 8 of book 04 for the interception signals; book 04 has seven
    chapters and they are in chapter 6, which is what the English text says;
  * cap01 says that a single unfavourable IMSAFE answer is enough not to fly, while its summary
    and the Anki card speak of a single “yes”; both wordings are kept;
  * three table captions have no `{#tbl-…}` identifier (Tost weak links in cap02, surfaces in
    cap05, the symptom → action table in cap07), so the PDF drops them and the tables are missing
    from the list of tables;
  * cap07 uses straight quotes in one place ("salvar") instead of «…».
