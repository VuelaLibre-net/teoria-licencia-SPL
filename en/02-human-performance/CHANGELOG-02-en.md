# Changelog — 02. Human Performance (English edition)

This log exists so that **a reviewer does not have to reread the whole book**. Each entry says what
changed, in which chapter, and whether the change affects the technical content or only the layout.

**How to read it if you are reviewing:** go to the entry for the version you last reviewed and read
only the "What to reread" lines of the later entries. If you have not reviewed any, start with the
oldest.

The English edition is a translation of the Spanish book `02-factores-humanos`. Each `.qmd`
records in its front matter the Spanish file it comes from (`origen`) and the commit of that file it
was translated from (`origen-commit`). Terminology follows `en/terminologia.yml`.

## [In progress]

**What to reread:** the text does not change. Look at the figures in cap01 (Swiss cheese), cap02
(vestibular illusion), cap03 (tunnel vision) and cap04 (cyanosis).

### Fixed

* **cap01, Swiss cheese** — “Barrier that works” points to the barrier, not to the arrow, and
  “Hazard” covers both arrows.
* **cap02, vestibular illusion** — the glider no longer has a propeller hub on the nose, and the
  attitude indicator shows the same bank as the drawing.
* **cap03, tunnel vision** — the variometer has an even scale and reads −4 m/s.
* **cap04, cyanosis** — the text in the figure says “lips and nails”, not “extremities”.

### Layout and production

* **All chapters, figures** — the book's 15 figures have a new style, with a cream background and
  flat drawing. They are vector drawings, so they stay sharp at any size and weigh less. Each one
  carries alternative text describing it for screen reader users.

## [0.9.2] — 22 December 2026

**What to reread:** nothing; only figure labels and links change, not the text.

### Figures

* **cap01 and cap04** — the error chain and cyanosis figures are now lettered in English. The
  drawings are unchanged.

### Layout and production

* **All chapters and the syllabus appendix** — the citations in all 24 footnotes now link to the
  official source: Part-MED, Part-SAO, Part-SFCL, SERA and Regulation 376/2014, the EASA Easy Access
  Rules (Aircrew and Sailplanes), CS-22, Ley 209/1964 (Article 31), ANZCOR guideline 9.2.8, the FAA
  *Glider Flying Handbook* and the AESA AltMoC. The wording of the notes is unchanged. EU
  regulations open their current text in English on EUR-Lex; Spanish legislation links to the BOE in
  Spanish, as there is no official translation. The accepted sources are listed in
  `tools/fuentes.yml`.

## [0.9.1] — 21 December 2026

**What to reread:** in **cap02**, spatial disorientation: the safety box, the summary and the card
`ilusiones-sensoriales`.

### Fixed

* **Chapter 2, disorientation, and Anki** — ported from the Spanish: “trust your instruments
  blindly” is restored for when the visual reference is lost, with the instruments the glider
  carries and the cloud flying rating (SFCL.215) as context; without it, get back into visual
  conditions at once. Safety box, summary and card `ilusiones-sensoriales`. Technical change.

## [0.9.0] — 20 December 2026

**What to reread:** hyperventilation in **cap02** and **cap04**, the examination figures in the
syllabus appendix and the redrawn figures.

### Fixed

* **Figures** — the English edition now shows the same figures as the current Spanish one. Figures
  drawn by code are regenerated with English labels; the others that had been redrawn in Spanish
  carry Spanish labels until an English version is drawn, with their captions and descriptions
  updated.
* **Hyperventilation, chapters 2 and 4** — ported from the Spanish: breathing into a bag is now
  advised against (it can worsen hypoxia); treatment is longer breaths out and talking aloud.
  Summaries, glossary entry, one Anki card and three bibliography sources updated. Technical
  change; reread those sections.
* **Bibliography** — added AIP España, Regulation (EU) No 748/2012 (Part 21), Implementing
  Regulations (EU) 2023/1770 and 2023/1771, CS-22, CS-ETSO (ETSO-C23, parachutes), Royal Decree
  141/2026, ICAO Doc 9432 and AESA's phraseology guide (A-ASA-FRAS-01). Annexes 4, 5 and 10 join the
  list of the most relevant ICAO annexes. The common part is the same in all the books (#89).
* **EASA syllabus appendix, examination** — gave 10 questions and 20 minutes, the figures of EASA's
  `AMC1 SFCL.135(c)`. In Spain the rule is AESA's AltMoC FOR-EFT-DT01, applicable from 1 July 2022:
  12 questions and 24 minutes.

### Layout and production

* **Glossary** — entries are set with a hanging indent: the term starts at the margin and the rest
  of the entry is indented.

## [0.8.5] — 13 December 2026

**What to reread:** the whole of **cap02** and **cap04**; in **cap01**, the accident figures, the
error chain figure and the summary; in **cap03**, the stress section, Exercise 3.1, the SRM box and
the summary; the new glossary entries and the new Anki cards. Ported from the Spanish edition, which
applies the December 2026 audit of book 02.

### Fixed

* **Acknowledgements (front matter)** — Pedro Berlinches’s rating read “FES(A)”, a typo: it is
  “FE(S)”, sailplane flight examiner. Common to all nine books. Finding ED-02h of the book 02
  audit.
* **cap02, Glossary and Anki deck (`NOR-02`)** — after an illness, an operation or a new
  medication you consult an AME or an Aero-Medical Centre (AeMC). The general medical practitioner
  (GMP) who signed an LAPL certificate only counts where national law allows it
  (`MED.A.040(b)(3)`), and Spain does not. New glossary entries `AeMC` and `GMP`.
* **cap02, Glossary and Anki deck (`PED-01`)** — spatial disorientation is put in a glider
  context: the defence is not to lose the visual reference, because the SPL does not allow flight
  in cloud (`SFCL.215`) and most gliders have no artificial horizon (`SAO.IDE.105`). If it is
  lost, you control speed and bank with the instruments you have and get back into visual
  conditions. “Trust the instruments completely” is withdrawn.
* **cap04 (`NOR-01`)** — the `SAO.IDE.115` box tells permanently installed oxygen equipment, which
  needs approval (`SAO.IDE.100(a)(3)`, `CS 22.1441` and `CS 22.1449`), from portable equipment,
  which does not but must be properly secured.
* **cap04, time of useful consciousness figure (`TEC-01`)** — redrawn from code
  (`tools/figuras/02_factores_humanos.py --lang en`) with both axes to scale: altitude, linear, and
  time, logarithmic, with the descent from 7,000 to 3,000 m (13.3 min) drawn in. The text adds the
  values for 20,000 and 28,000 ft.
* **cap01, error chain figure (`COH-01`)** — marked *in review*: the checklist shows a green tick
  on the very pin that is not secured.
* **Glossary (`COH-02`)** — histotoxic hypoxia is caused by alcohol, narcotics and some poisons,
  not by medicines in general, as cap04 already said.
* **cap02, Glossary and Anki deck (`NOR-03`)** — the LAPL medical certificate is enough for
  non-commercial operations; commercial ones require class 2 (`MED.A.030`). With an LAPL, colour
  vision is assessed for the night rating, which in the SPL exists only for TMG
  (`AMC14 MED.B.095`, `SFCL.210`). Unfitness for substances refers to disorders due to the use of
  alcohol or other psychoactive substances (`MED.B.055`, `AMC11 MED.B.095`). In the summary and in
  Anki, the blood alcohol level is one of “no more than” 0.2 g/l, as the AMC says.
* **cap02, cap04, Glossary and Anki decks (`TEC-02`)** — hyperventilation is explained the same
  way throughout the book: the fall in CO₂ constricts the blood vessels in the brain and also makes
  the haemoglobin release its oxygen less readily (the Bohr effect). *Black out* is withdrawn from
  heatstroke: in aviation medicine it means loss of vision under G.
* **cap04 (`SYL-01`)** — the pulse oximeter is kept to hand and used to check saturation at
  intervals and whenever in doubt, instead of being worn on the index finger for the whole flight.
* **cap04, cyanosis figure (`PED-04`)** — marked *in review*: it is not the flat drawing its brief
  asks for, and it shows an impossible scene (the canopy open in flight).
* **Bibliography** — Annex 3 joins the ICAO annexes most relevant to the glider pilot; the editions of the Glider Flying Handbook (2024), the Easy Access Rules for Sailplanes (September 2020 revision) and Reichmann's Spanish edition (Paraninfo, 1992) are given. Ported from the Spanish edition.
* **Acknowledgements** — the ✓ legend now says that the review is an instructor's judgement and does not certify every technical or regulatory statement; the sentence on the classic manuals no longer runs into the list of names.

### Added

* **cap02, Glossary and Anki deck (`PED-02`)** — the scanning technique explains that you work
  through the sky with pauses of at least 1 s in sectors of about 10°, not in one continuous
  sweep, and covers empty-field myopia and its remedy (FAA, AIM 8-1-6 and AC 90-48E).
* **Summaries of cap01, cap02 and cap04 (`COH-02`)** — cap01's covers the Swiss cheese model,
  error versus violation and latent versus active errors; cap02's, the 24 hours after diving or
  giving blood; cap04's, Henry's law and decompression sickness.
* **Anki decks (`COH-02`)** — new cards: error and violation, latent and active errors and the
  Swiss cheese model (cap01); diving and blood donation, cones and rods, scanning by fixations,
  empty-field myopia, night illusions and the Yerkes-Dodson curve (cap02); the six steps of
  DECIDE, the 3 P model and the antidotes to the hazardous attitudes (cap03); and Henry's law
  (cap04).
* **cap02 (`SYL-01`)** — new section “Accelerations and G-forces”: +Gz (tunnel vision, *grey-out*,
  *blackout* and G-LOC) and −Gz (*red-out*), what reduces tolerance and why the semi-reclined
  position improves it. Also in the summary.
* **cap03 (`PED-03`)** — worked Exercise 3.1: a thermal dying far from the field, solved with
  DECIDE and by recognising the hazardous attitude and its antidote.
* **Glossary (`COH-03`)** — new entries `AMC`, `CELAD`, `Empty-field myopia`, `FAA`, `FAI`, `GM`,
  `LAPL medical certificate` and `SERA`. `FAA` (cap01), `SERA`, `FAI` and `CELAD` (cap02) and
  `CS-22` (cap04) are spelt out where they first appear.

### Changed

* **cap02, cap03 and cap04 (`PED-03`)** — each repeated topic now has a single chapter, the one of
  its syllabus item. Dysbarism and why you do not fly with a cold stay in cap02 (physiology) and
  are no longer duplicated in cap04; hyperventilation in full stays in cap04 (use of oxygen), and
  cap02 summarises it and refers to it; physiological stress (Yerkes-Dodson, Selye) stays in
  cap02, and cap03 no longer reintroduces it from scratch but deals with its effect on attention
  and decisions. The overconfidence paragraph moves from cap02 to cap03, and the box on not
  stacking “firsts” stays only in cap03. The cap03 summary covers the six steps of DECIDE, the 3 P
  model and the antidotes to the hazardous attitudes.
* **cap01, cap02 and cap04** — the articles and paragraphs of the regulations (Part-MED, Part-SAO,
  Part-SFCL, SERA, Ley 209/1964, Regulation (EU) No 376/2014) move to consistent footnotes, not
  repeated in the summaries, which stop quoting codes. The boxes on colour vision (cap02) and on
  the oxygen rules (cap04) are split into shorter paragraphs. No obligation, figure or exception
  changes.
* **cap01 and Anki deck (`ED-02a`)** — the critical phases come from the *Annual Safety Review
  2025* (landing, half of all accidents, and take-off, 21 %, in 2014–2023), with the most frequent
  accident categories of 2020–2024. The breakdown of fatal accidents in 2014–2018 is kept, dated
  to the 2019 review.
* **cap02 and cap04 (`ED-02b`)** — opening list “In this chapter you will learn”, as in cap01 and
  cap03.
* **cap02 (`ED-02i`)** — the three questions about a new medicine cite their source,
  `GM1 MED.A.020`.
* **Summary of cap01 (`ED-02f`)** — the bullet on influences on behaviour is split in two: peer
  pressure and Maslow, and just culture.

### Layout and production

* **cap02, cap04 and Glossary (`ED-02c`, `ED-02d`)** — subscripts with a single convention
  (`CO~2~`, `SpO~2~`) and a space between the number and the percent sign (`78 %`).

## [0.8.4] — 21 November 2026

**What to reread:** nothing. The content is unchanged since `0.8.3`: only the PDF index, which is
layout.

### Layout and production

* **PDF index** — every entry now uses the glossary headword instead of the longest search key or a stray piece of its definition. Acronyms are listed both under the acronym and under its expansion (“CTR” and “Control Zone”). The change is in the shared filter `glosario-enlaces.lua` and affects every book (#46).

## [0.8.3] — 20 November 2026

**What to reread:** **cap02**, the Yerkes-Dodson curve and the motion sickness figure.

### Fixed

* **cap02, figures** — the Yerkes-Dodson curve and the motion sickness figure are translated in
  full: “Máximo rendimiento” becomes “Peak performance”, and “Correcto” and “Evitar” become
  “Correct” and “Avoid”. Both lose the “IN REVIEW” mark and the *(FIX: …)* note, so no figure of
  the book is marked any more. Issue #60.

## [0.8.2] — 18 November 2026

**What to reread:** the **figures of cap01 to cap04** and their captions.

### Fixed

* **cap01–cap04, figures** — the fifteen figures of the book are replaced with the new Spanish
  ones, with their text translated into English (terminology from `en/terminologia.yml`). The
  figures marked “IN REVIEW” lose the mark and the *(FIX: …)* note: Maslow's pyramid, the Swiss
  cheese model, the error chain, IMSAFE, DECIDE, tunnel vision, the Time of Useful Consciousness
  and the pulse oximeter. The Yerkes-Dodson curve and the motion sickness figure keep a label in
  Spanish and carry the mark until it is translated. Ported from the Spanish edition; issue #60.

### Layout and production

* **Acknowledgements** — Luís Ferreira, Encarnación Novillo-Fertrell, Carlos Bravo and Sergi Pujol now carry the ✓ for validating the Spanish edition of this book.

## [0.8.1] — 2 October 2026

**What to reread:** **the whole book.** The corrections of the audit of book 02 (1 October 2026) are ported from the Spanish edition and touch the four chapters, the glossary, the bibliography, the syllabus appendix, the introduction and the epigraph. Also **cap04, the oxygen AMC**, and the licence.

### Fixed

* **cap04, gas laws** — the chapter announced “two basic principles of physics” and then explained
  three: Dalton's, Boyle's and Henry's laws. Ported from the Spanish edition.
* **Audit of book 02, ported from the Spanish edition** — the same corrections as in the Spanish
  book, chapter by chapter:
  * cap01: Maslow's hierarchy has physiological needs at its base, not safety; the accident
    statistics are attributed and dated (Ceipek 2019, FAA, EASA Annual Safety Review 2019); the
    definition of human factors is ICAO's (Doc 9683), not the UK HSE's; just culture does not cover
    gross negligence (Regulation (EU) No 376/2014); Reason's “planned” sequence; SHELL without
    crediting Hawkins with the second L.
  * cap02: IMSAFE as an FAA checklist, whose E is *Emotion*; alcohol under SAO.GEN.130(f) and
    SERA.2020, with the AMC as an acceptable means of compliance, not a legal limit; colour
    perception only for a night rating with an LAPL certificate; clear the sector you are turning
    into first; MED.A.020 in full; See and Avoid with FAA figures; Selye without a timescale of
    minutes; acute and chronic fatigue; dehydration, medication and doping; dysbarism in the
    descent; diving and blood donation; night vision from about 5,000 ft; black-hole approach;
    carbon monoxide symptoms; the illusions figure moved and cited.
  * cap03: DECIDE in the right order; work overload, not “qualitative”; loss of situational
    awareness “often appears” in accident chains; communicate is third, not last; 3P next to PAVE;
    sensory and short-term memory.
  * cap04: time of useful consciousness with the FAA values; if in doubt, oxygen first, including
    for hyperventilation; cannula only up to about 18,000 ft; Dalton and partial pressure; gradual
    hypoxia; euphoria as one of the first symptoms; “oxygen and descend”; cylinder pressure enough
    with a reserve; order of action for hypoxia or hyperventilation; pulse oximeter limits; Henry's
    law; histotoxic hypoxia; continuous-flow setting, EDS, batteries and wiring; aviation oxygen
    without the moisture argument; SAO.IDE.115 and CS 22.1441/1449.
  * Glossary (just culture, dysbarism, pulse oximeter, WADA, IMSAFE, SAO and SFCL), syllabus
    appendix (examination format, AMC1 SFCL.135), introduction (no 90 % figure) and epigraph (no
    year for the Borman quote).
  * Bibliography: a human performance and aviation medicine section of its own.

  Anki cards updated to match, with no `id` changed; the front of `sao-op-150-oxigeno` asks what
  the rule says, not its number.
* **cap04, AMC1 SAO.OP.150** — the 10,000 ft threshold is an acceptable means of compliance
  (“should”), not binding like the regulation. Ported from the Spanish edition.
* **Bibliography and licence** — ported from the Spanish edition: SERA applies directly in Spain;
  new entries for Royal Decree 1180/2018 (which repealed Royal Decree 552/2014) and for the other
  regulations cited in the collection, with links to their consolidated versions; Annexes 17 and 18
  among the most relevant; and the syllabus is attributed to Part-SFCL, not “EASA-FCL”.
  The list of other regulations is no longer described as “consolidated versions”: the links go
  to the original act, from which EUR-Lex and the BOE give access to the consolidated one.


### Changed

* **Figures to be redrawn: “IN REVIEW” mark and note in the caption** — nine figures with errors
  found in the audit carry the diagonal “IN REVIEW” mark and a caption ending in *(FIX: …)*:
  IMSAFE, Maslow's pyramid, the Swiss cheese model, the error chain, the stress curve, DECIDE,
  tunnel vision, time of useful consciousness and the pulse oximeter, which shows a
  manufacturer's brand name. The mark and the note are removed when each
  figure is replaced. The cyanosis image is renamed `02-cap04-cianosis.jpg`, as only cap04 uses it.
* **cap01, cap02, cap03** — a few sentences reworded to read more naturally. No figures,
  regulatory quotes or glossary terms change.
* **Introduction and cap01–cap04, including the chapter summaries** — prose revised throughout
  for natural English: shorter sentences, plainer wording, no calques from the Spanish. The
  content is unchanged: same facts, figures, rules and terminology, and the same structure as the
  Spanish chapters.

### Layout and production

* **Covers** — front and back covers in English.

## [0.8.0] — 25 September 2026

**What to reread:** **the whole book.** First complete translation, from Spanish version 1.0-rc.13.

### Added

* **Front matter, chapters 1–4, syllabus appendix, glossary and bibliography** — translated from
  the Spanish edition, in British English with EASA/ICAO terminology.
* **Chapter titles** — taken verbatim from the subject list of AMC1 SFCL.130 (ED Decision
  2020/004/R), items 2.1 to 2.4. The syllabus appendix quotes that list rather than translating
  the Spanish one back.
* **Epigraph** — Frank Borman's words are quoted in their original English, not translated back
  from the Spanish.
* **Regulatory quotes** — cap04 quotes SAO.OP.150 in the official English text of Regulation (EU)
  2018/1976, as published in the EASA Easy Access Rules for Sailplanes. The AMC1 SAO.OP.150 oxygen
  threshold (cap04) and the AMC1 SAO.GEN.130(f) & SAO.GEN.135(b) alcohol limits (cap02) were
  checked against the same source.
* **Spanish context** — the AESA alcohol-test form quoted in cap02 is marked as an unofficial
  translation; the travel-sickness brand Biodramina is kept, glossed as dimenhydrinate.
* **Mnemonics** — IMSAFE, PAVE, SHELL and the “3 P” model are English originals and are used
  as such. DECIDE follows the original English steps (Detect, Estimate, Choose, Identify, Do,
  Evaluate), as the Spanish glossary already did; the Spanish chapter used its own adaptation.
  The antidotes to the five hazardous attitudes use the standard English phrases.
* **EDS** — cap04 calls it *Electronic Delivery System*, as the glossary and
  `en/terminologia.yml` do; the Spanish chapter says *Electronic Demand System*.
* **Glossary** — 34 entries in English alphabetical order. These headings are still proposals
  pending review in `en/terminologia.yml`: AESA, carbon monoxide (CO), complacency, cyanosis,
  DECIDE, dysbarism (barotrauma), error chain, fatigue, hyperventilation, hypoxia, IMSAFE, motion
  sickness, Part-MED, PAVE, pulse oximeter, SHELL, situational awareness and spatial
  disorientation.
* **Anki decks** — the 53 cards of the four chapters, with the same ids as the Spanish decks.

### Pending

* **Figures** — all 15 figures still carry Spanish text.
* **Covers** — front and back covers are still the Spanish ones.
