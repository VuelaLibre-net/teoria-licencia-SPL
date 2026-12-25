# Changelog — 04. Communications (English edition)

This log exists so that **a reviewer does not have to reread the whole book**. Each entry says what
changed, in which chapter, and whether the change affects the technical content or only the layout.

**How to read it if you are reviewing:** go to the entry for the version you last reviewed and read
only the "What to reread" lines of the later entries. If you have not reviewed any, start with the
oldest.

The English edition is a translation of the Spanish book `04-comunicaciones`. Each `.qmd` records
in its front matter the Spanish file it comes from (`origen`) and the commit of that file it was
translated from (`origen-commit`). Terminology follows `en/terminologia.yml`.

## [In progress]

**What to reread:** two figures: the TX light (cap03) and the ATIS (cap04). The text of the chapters
does not change.

### Figures

* **cap03, TX light** — the arrow now runs from the radio that is transmitting to the same radio with
  the PTT released; it was the wrong way round.
* **cap04, ATIS** — the radio shows “ATIS” instead of 118.905, a frequency the chapter does not give for
  Jerez. Four labels that were still in Spanish are now in English.

### Layout and production

* **All chapters** — 11 figures have a new style, with a white background and flat drawing. They are
  vector drawings, so they stay sharp at any size and weigh less. Each one carries alternative text
  describing it for screen reader users. The ENAIRE reporting points chart is unchanged.
* **cap01, microphone and PTT, and cap02, correct frequency** — a thin grey frame surrounds the scene.
* **cap01, microphone and PTT** — the dials have no figures and the radio has lost its garbled labels.
  TX lit is orange, as in cap03.
* **cap06, emergency call** — same order, with step 3, “What”, highlighted.
* **cap07, terrain blocking** — shorter key.

## [0.9.1] — 22 December 2026

**What to reread:** nothing; only figure labels and links change, not the text.

### Figures

* **cap06** — the interception figure is now lettered in English. The approach chart in cap02 is a
  real AIP chart and keeps its original text.

### Layout and production

* **All chapters and the syllabus appendix** — the citations in 51 of the 52 footnotes now link to
  the official source: SERA and its AMC and GM, Regulations 2023/1770, 2023/1771, 2017/373 and
  2018/1976, Real Decreto 1180/2018, the Reglamento de Circulación Aérea and the Código Penal
  (Article 561), the AIP España sections, the ENAIRE VFR Guide sheets and the AESA AltMoC. The
  wording of the notes is unchanged. EU regulations open their current text in English on EUR-Lex;
  Spanish legislation links to the BOE in Spanish, as there is no official translation. The accepted
  sources are listed in `tools/fuentes.yml`. The ICAO citations and the AESA phraseology guide stay
  unlinked: they have no stable official URL at present.

## [0.9.0] — 20 December 2026

**What to reread:** **cap02** (flight plan and radio mandatory zones), the transponder codes,
frequencies and CAVOK in **cap02**, **cap04** and **cap07**, the FPL glossary entry and the syllabus
appendix.

### Fixed

* **Figures** — the English edition now shows the same figures as the current Spanish one. Figures
  drawn by code are regenerated with English labels; the others that had been redrawn in Spanish
  carry Spanish labels until an English version is drawn, with their captions and descriptions
  updated.
* **Transponder codes, frequencies and CAVOK, chapters 2, 4 and 7** — in Spain 7000 (uncontrolled)
  or 2000 (controlled) absent instructions; local assignment of gliding frequencies; CAVOK as four
  conditions; where to find SIGMET and AIRMET. Glossary and cards follow.
* **Bibliography** — added AIP España, Regulation (EU) No 748/2012 (Part 21), Implementing
  Regulations (EU) 2023/1770 and 2023/1771, CS-22, CS-ETSO (ETSO-C23, parachutes), Royal Decree
  141/2026, ICAO Doc 9432 and AESA's phraseology guide (A-ASA-FRAS-01). Annexes 4, 5 and 10 join the
  list of the most relevant ICAO annexes. The common part is the same in all the books (#89).
* **EASA syllabus appendix, examination** — gave 10 questions and 20 minutes, the figures of EASA's
  `AMC1 SFCL.135(c)`. In Spain the rule is AESA's AltMoC FOR-EFT-DT01, applicable from 1 July 2022:
  12 questions and 24 minutes.
* **cap02, the flight plan (FPL)** — air traffic control service for VFR is given in classes C and
  D, since class B is not used in Spain. Two cases were missing: night VFR beyond the vicinity of
  the aerodrome and the flight plan mandatory zones (FPMZ). Class E on its own requires no flight
  plan, radio or clearance, but an FPMZ, an RMZ or a TMZ does. Ported from the Spanish edition.
* **cap02, radio mandatory zones (RMZ)** — RMZs were placed in class E, F or G sectors; class F
  is not used in Spain, so they are E or G. And since class E is controlled, the RMZ radio
  requirement is explained as one the airspace class does not impose, not as radio in uncontrolled
  airspace. Ported from the Spanish edition.
* **Acknowledgements (front matter)** — Pedro Berlinches’s rating read “FES(A)”, a typo: it is
  “FE(S)”, sailplane flight examiner. Common to all nine books. Finding ED-02h of the book 02
  audit.
* **Glossary, FPL** — air traffic control service for VFR is given in classes C and D, since
  class B is not used in Spain; class E on its own requires no flight plan, radio or clearance,
  but an FPMZ requires a flight plan, an RMZ a radio and a TMZ a transponder. Common to Books 04,
  07 and 09. Finding NOR-04 of the December 2026 book 07 audit.

### Layout and production

* **Glossary** — entries are set with a hanging indent: the term starts at the margin and the rest
  of the entry is indented.

## [0.8.4] — 13 December 2026

**What to reread:** full December 2026 audit of Book 04 (`cap01`–`cap07`, glossary and appendices): Reg. (EU) 2023/1770 and `ETSO-2C169a/b`, `SERA.14035` number/channel rules, `SERA.14050` callsigns, `SERA.14083`/`14085` comms failure, `SERA.13001`/`ENR 6.11` transponder, `SERA.14095` emergencies with POB, regulatory footnotes, and the replaced illustrations (`TEC-01`–`TEC-05`).

### Fixed

* **cap01–cap07, glossary, appendices and Anki (December 2026 audit, phases 1–5)** — ported all Spanish audit fixes: Regulation (EU) 2023/1770 (`AUR.COM.3001`–`3005`) and `ETSO-2C169a`/`b` (`NOR-01`); `SERA.14035` number and 4/6-digit VHF channel rules (`NOR-02`); `SERA.14050` callsign abbreviation and readback (`NOR-03`); light-signal acknowledgement excluding base and final (`NOR-04`); `SERA.14083` contact attempts, deferred landing-clearance note and `SERA.14085` next-transmission time (`NOR-05`); `SERA.13001(a)`/`(c)` and `AIP ENR 1.6` / `ENR 6.11` transponder rules (`NOR-06`); `117.975–137 MHz` band, `SERA.8015(e)`, `ATS.OR.455`, `SERA.12005`, `AIP ENR 1.10` FPL/AFIL deadlines and `AD 1.3-1` exclusion (`NOR-07`–`NOR-10`); `SERA.14095` distress/urgency order with POB, cancellation and `DISTRESS TRAFFIC ENDED` (`NOR-11`); 8 practical exercises, metres/feet guidance, ATIS/AIREP examples, cloud/visibility terms, two-station VHF formula and carbon-fibre note (`PED-01`–`PED-03`, `SYL-01`, `COH-01`–`COH-03`); exact QFU definition and `AMC1 SFCL.135` exam format (`ED-02`); new programmatic wind diagram `04-cap04-viento-mag-geo.png` (`TEC-02`) and `.corregir` markers on the nine figures awaiting redesign (`TEC-01`, `TEC-03`–`TEC-05`).
* **cap04, glossary and Anki, VOLMET** — in Spain it broadcasts each airport's METAR with its QNH and TREND; TAFs and SIGMETs only in other countries. Ported from the Spanish edition.
* **cap04, SIGMET** — the 6-hour validity applies to volcanic ash and tropical cyclones, not to oceanic areas (Part-MET, MET.OR.250(c)).
* **Glossary, TAF** — 9, 24 or 30 hours; in Spain, 24 or 30, renewed every 6 hours.
* **Bibliography** — Annex 3 joins the ICAO annexes most relevant to the glider pilot; the editions of the Glider Flying Handbook (2024), the Easy Access Rules for Sailplanes (September 2020 revision) and Reichmann's Spanish edition (Paraninfo, 1992) are given. Ported from the Spanish edition.
* **cap02, visual reporting points figure (`TEC-01`)** — replaced `04-cap02-puntos-notificacion.jpg` with an annotated official PNG excerpt of *AIP Spain AD 2-LESA VAC 1.1* (`ENAIRE, WEF 04-SEP-25, AIRAC AMDT 08/25`, for training only) highlighting the five visual reporting points (`N`, `N-1`, `S`, `E`, `E-1`), and removed the `.corregir` marker.
* **cap01–cap04, cap06 and cap07, remaining illustrations (`TEC-03`, `TEC-04`, `TEC-05`)** — replaced all eight remaining `.corregir` figures in English (`04-cap02-frecuencia-correcta.jpg`, `04-cap07-bloqueo-montana.jpg`, `04-cap04-atis-escucha.jpg`, `04-cap04-qnh-qfe.png`, `04-cap06-estructura-emergencia.jpg`, `04-cap01-disciplina-radio.jpg`, `04-cap02-cambio-frecuencia.jpg` and `04-cap03-luz-tx.jpg`), removed all `.corregir` markers and removed `figura-corregir.lua` from `_quarto.yml`.
* **cap02** — fixed residual emergency-code cross-reference (`chapter 7` → `chapters 5 and 6`).
* **Acknowledgements** — the ✓ legend now says that the review is an instructor's judgement and does not certify every technical or regulatory statement; the sentence on the classic manuals no longer runs into the list of names.

### Changed

* **cap01–cap07** — moved detailed regulatory citations (articles, paragraphs, regulations and AIP sections) into consistent footnotes without repeating them in exercises or chapter summaries, broke up dense legal paragraphs (number exceptions in `cap01`, flight plan rules in `cap02`, 8.33 kHz exemption and transponder rules in `cap07`), and aligned typography across all seven chapters without altering obligations, figures or exceptions.

### Layout and production

* **Chapter summary block (`.postit`)** — `_extensions/orange-book-es/postit.lua` wraps `.postit` titles and bold subheadings in `block(sticky: true)` to prevent widowed titles at the bottom of a page (shared across all books).
* **cap02, cap03, cap04 and cap06** — fixed numbered list indentation for winch launch (`cap02`) and added paragraph breaks in radio dialogue examples.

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

**What to reread:** **cap03 and cap06** (false emergencies), **cap04** (CAVOK), the glossary entry *CAVOK*, the licence and the bibliography, and the radio examples in the introduction and cap01–cap07, now in English first. The rest is wording only.

### Fixed

* **cap03, cap06 and Anki, false emergencies** — no longer described as a “very serious
  infringement” or a “serious criminal offence throughout EASA”; in Spain, faking a danger that
  calls out the rescue services is an offence under the Código Penal (Spanish Criminal Code),
  Article 561. Ported from the Spanish edition.
* **cap04, glossary and Anki, CAVOK** — *Ceiling and Visibility OK* is a common backronym, not
  ICAO's name; the glossary gives the full conditions.
* **Bibliography and licence** — ported from the Spanish edition: SERA applies directly in Spain;
  new entries for Royal Decree 1180/2018 (which repealed Royal Decree 552/2014) and for the other
  regulations cited in the collection, with links to their consolidated versions; Annexes 17 and 18
  among the most relevant; and the syllabus is attributed to Part-SFCL, not “EASA-FCL”.
  The list of other regulations is no longer described as “consolidated versions”: the links go
  to the original act, from which EUR-Lex and the BOE give access to the consolidated one.


### Changed

* **Introduction, cap01–cap07, appendix and glossary, radio examples** — every message is
  now given first in English, in inverted commas, followed by the Spanish equivalent in italics
  and brackets. Each version follows the phraseology of its own language: for example, the
  English clearance no longer opens with “roger”, and the Spanish uses *doscientos*,
  *Jerez Torre* and *contacte con*. The introduction explains the convention.
* **cap01, cap02, cap03, cap04 and cap07** — a few sentences reworded to read more naturally.
  The Spanish radio phrases, figures, rules and terminology do not change.
* **Introduction and cap01–cap07** — a fuller pass on the English prose: about thirty sentences
  made shorter and more direct. The Spanish radio phrases, figures, rules and terminology do not
  change.

### Layout and production

* **Covers** — front and back covers in English.

## [0.8.0] — 27 September 2026

**What to reread:** **the whole book.** First complete translation, from Spanish version 1.0-rc.15
plus the corrected epigraph.

### Added

* **Front matter, chapters 1–7, both appendices, glossary and bibliography** — translated from
  the Spanish edition, in British English with EASA/ICAO terminology.
* **Chapter titles** — taken verbatim from the subject list of AMC1 SFCL.130 (ED Decision
  2020/004/R), items 4.1 to 4.7. The syllabus appendix quotes that list, including items 4.2.1
  to 4.2.3, rather than translating the Spanish one back.
* **Radio phraseology stays in Spanish** — every radio example (ATC calls, readbacks, blind
  broadcasts, winch and aerotow calls, emergency messages and the exercise solutions) is given in
  Spanish, as it is heard and used at Spanish airfields, in italics between «angle quotes»,
  followed by its English translation in “inverted commas”. Single words such as *Afirma*,
  *Recibido* or *Solicito* carry their ICAO English equivalent (Affirm, Roger, Request). The
  introduction explains the convention to the reader. The ICAO phonetic alphabet table uses the
  ICAO spelling (Echo) and notes that Spanish phraseology writes *Eco*; the digits table shows the
  ICAO word next to the Spanish one.
* **Epigraph** — William H. Whyte's words (*Fortune*, 1950) are quoted in their original
  English. The Spanish edition attributed them to George Bernard Shaw; it has been corrected in the
  same change.
* **Regulatory quotes** — cap06 quotes SERA.11015(c) in the official English text of Implementing
  Regulation (EU) No 923/2012. The interception signals and phrases (Tables S11-1, S11-2 and
  S11-3) and the tower light signals use the official English wording; for series of white flashes
  in flight that adds “and proceed to apron”, which the Spanish chapter leaves out.
* **Frequencies and codes** — frequencies use the decimal point (122.600); Q codes, transponder
  codes, MAYDAY and PAN PAN are unchanged. Inside Spanish radio phrases the Spanish decimal comma
  is kept, because that is how the phrase is written in Spanish.
* **Glossary** — 39 entries in English alphabetical order; 20 of them reuse the English definition
  already published in books 01, 03 and 07, where the Spanish text is identical. These headings
  are still proposals pending review in `en/terminologia.yml`: MAYDAY, PAN PAN, QDM, QFE, QNH,
  Squawk and VOLMET.
* **Anki decks** — the 72 cards of the seven chapters, with the same ids as the Spanish decks.
  Phraseology cards keep the Spanish phrase with its translation.

### Pending

* **Figures** — all 12 figures still carry Spanish text.
* **Covers** — front and back covers are still the Spanish ones.
* **Carried over from the Spanish edition**, to be fixed there first and then ported:
  * cap01, cap02 and cap03 send the reader to “chapter 9” for VHF spacing and transponder codes,
    a leftover from when the book had nine chapters; the English text points to chapter 7;
  * cap01 has lost the arrow between each number and its spoken form (“«34»  «tres cuatro»”);
    the English text uses a colon;
  * cap02 expands CTR as «zona de tránsito de aeródromo»; the English text says control zone;
  * cap04 gives *Ceiling and Visibility OK* as the meaning of CAVOK, while the glossary warns
    that it is only a backronym; the English text says “read informally as”;
  * three table captions have no `{#tbl-…}` identifier (digits in cap01, wing-runner signals in
    cap02, frequencies in cap07), so the PDF drops them and the tables are missing from the list
    of tables.
