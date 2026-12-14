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

**What to reread:** nothing of substance; one cross-reference in cap03 and another in cap05, the bibliography and the acknowledgements.

### Fixed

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

* **Figures** — the three charts drawn in code (cap01 loading envelope, cap02 IAS/TAS, cap05
  three-point method) are in English. The other seven still carry Spanish text: cap01 datum and
  moment table and CG limits chart; cap02 annotated polar, polar with weight and polar with wind;
  cap04 flight plan form; cap05 glide cone illustration.
* **Covers** — front and back covers are still the Spanish ones.
