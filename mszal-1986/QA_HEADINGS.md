# QA Report: Heading Hierarchy

Generated: 2026-07-14

## Summary

- Files scanned: **82**
- Headings reviewed: **3681**
- Files with heading fixes applied (this session): **15**
- Surgical fix operations (this session): **~280**
- Remaining automated flags: **0**
- `validate.py`: **13/13** spot checks pass

### Conventions applied

| File type | H1 | H2 | H3 | H4 |
|-----------|----|----|----|----|
| OWMR (numbered chapters) | `ROZDZIAŁ N` + theme (full PDF title) | Roman `I.`, `II.`, thematic sections | Subsections under Roman (e.g. Czytania) | Lettered `A)`, `B)` |
| OWMR (wstęp) | Nav title (`OWMR — …`) | Thematic sections (`WSTĘP`, `ŚWIADECTWO…`) | — | — |
| Normy / Kalendarz | File title | `TYTUŁ`, themes (not `ROZDZIAŁ`) | Roman `I.`, `II.` | Lettered `A)`, `B)` |
| Numbered KL norms (`16.`, `313.`) | — | **plain paragraphs** | — | — |
| Collection (Roman divisions) | File title | I./II./III. divisions | Individual masses | Mass parts |
| Collection (flat, wotywne/zmarli) | File title | Individual masses | Mass parts | — |
| Proprium de tempore / sanctorum | File title | Feast/day | Mass parts | — |
| Ordo Missae | File title | Major parts / Roman divisions | Sub-parts / blessings | Rites / Łacina |
| Dodatek / Index | File title | Sections | Subsections | — |

### Session fix summary by area

| Area | Files | Representative fixes |
|------|------:|----------------------|
| Ordo Missae (`05-ordo-missae/`) | 5 | `01`: ##→###→#### hierarchy; `04`: canon sections; `07`: Roman ## / blessing ###; preface title merges |
| Msze okolicznościowe (`08/`) | 4 | Roman `### I.` → `##`; masses `##` → `###`; parts → `####` |
| Msze wotywne (`09/`) | 2 | Flat masses `###` → `##` |
| Msze za zmarłych (`10/`) | 1 | Roman division promotion |
| Proprium (`04/08-uroczystosci`) | 1 | Extracted 4 movable-feast `##` headings from merged text |
| Scripts | 2 | `post_patch.py`: `fix_owmr_merged_chapter_headings()`; `validate.py` spot-check levels |

## OWMR re-audit (2026-07-14)

Prior pass kept nav-style `# OWMR — Rozdział N` H1s and pushed Roman sections to `###`, leaving merged `## ROZDZIAŁ … I. …` blobs (e.g. `06-rozdzial-v.md` line 17). This pass checked every OWMR heading against PDF pages 23–67.

### Corrected convention (OWMR numbered chapters)

| Level | Use | Example |
|------:|-----|---------|
| `#` | Full chapter title from PDF (`ROZDZIAŁ N` + theme) | `# ROZDZIAŁ V URZĄDZENIE I WYSTRÓJ KOŚCIOŁA…` |
| `##` | Top-level Roman or thematic sections | `## I. ZASADY OGÓLNE` |
| `###` | Subsections within a Roman section | `### Składanie czci ołtarzowi…` under `## IV.` |
| `####` | Lettered sub-items (`A)`, `B)`) | `#### A) Obrzędy wstępne` |

Numbered rubric paragraphs (`253.`, `313.`) remain plain text, never headings.

### Fixes by file

#### `01-wstep.md`

| Was | Now | Justification |
|-----|-----|---------------|
| `## OGÓLNE WPROWADZENIE DO MSZAŁU RZYMSKIEGO` before `## WSTĘP` | removed | PDF running header (pp. 18–22), not a distinct section. |

#### `02-rozdzial-i.md`

| Was | Now | Justification |
|-----|-----|---------------|
| `# OWMR — Rozdział I` + `## ROZDZIAŁ I` + `## ZNACZENIE…` | `# ROZDZIAŁ I ZNACZENIE I GODNOŚĆ SPRAWOWANIA EUCHARYSTII` | PDF p. 23: single chapter title; no Roman subsections. |

#### `03-rozdzial-ii.md`

| Was | Now | Justification |
|-----|-----|---------------|
| `# OWMR — Rozdział II` + redundant `## ROZDZIAŁ II` + `## STRUKTURA…` | `# ROZDZIAŁ II STRUKTURA, ELEMENTY I CZĘŚCI MSZY ŚWIĘTEJ` | PDF p. 24: chapter number and theme on consecutive lines → one H1. |
| `### I./II./III.` | `## I./II./III.` | PDF top-level Roman divisions; letter sub-items stay `####`. |

#### `04-rozdzial-iii.md`

| Was | Now | Justification |
|-----|-----|---------------|
| `# OWMR — Rozdział III` + bare `## ROZDZIAŁ III` | `# ROZDZIAŁ III ZADANIA I FUNKCJE W CZASIE MSZY ŚW.` | PDF p. 35 running title; theme was missing from H1. |
| `### I./II./III.` | `## I./II./III.` | PDF Roman sections at chapter level. |

#### `05-rozdzial-iv.md`

| Was | Now | Justification |
|-----|-----|---------------|
| `# OWMR — Rozdział IV` + `## ROZDZIAŁ IV RÓŻNE FORMY…` | `# ROZDZIAŁ IV RÓŻNE FORMY SPRAWOWANIA MSZY ŚWIĘTEJ` | PDF p. 37. |
| `### I./II./III./IV.` | `## I./II./III./IV.` | PDF pp. 37, 44, 49, 51. |
| `### II. … Uwagi wstępne` / `### III. … Uwagi wstępne` | `## II./III.` + plain `Uwagi wstępne` | PDF separates Roman title from introductory rubric label. |
| `### IV. … Składanie czci…` (one line) | `## IV. …` + `### Składanie czci ołtarzowi…` | PDF p. 51: subsection under IV. |

#### `06-rozdzial-v.md` (reported defect)

| Was | Now | Justification |
|-----|-----|---------------|
| `## ROZDZIAŁ V … I. ZASADY OGÓLNE` (merged) | `# ROZDZIAŁ V URZĄDZENIE…` + `## I. ZASADY OGÓLNE` | PDF p. 56: chapter title and `I.` are separate blocks. |
| `### II. PRZYGOTOWANIE…` | `## II. PRZYGOTOWANIE…` | Top-level Roman section II in PDF. |

#### `07-rozdzial-vi.md`

| Was | Now | Justification |
|-----|-----|---------------|
| `## ROZDZIAŁ VI … I. CHLEB…` (merged) | `# ROZDZIAŁ VI RZECZY…` + `## I. CHLEB…` | PDF p. 60. |
| `### II.–V.` | `## II.–V.` | Chapter-level Roman sections. |

#### `08-rozdzial-vii.md`

| Was | Now | Justification |
|-----|-----|---------------|
| `# OWMR — Rozdział VII` + bare `## ROZDZIAŁ VII` | `# ROZDZIAŁ VII WYBÓR MSZY I JEJ CZĘŚCI` | PDF p. 63. |
| `### I./II.` | `## I./II.` | PDF Roman divisions. |
| `Czytania` / `Modlitwy` / `Śpiewy` / `Specjalne uprawnienia` inline in paragraphs | `###` headings under `## II.` | PDF sub-headings within II (not Roman numerals). |

#### `09-rozdzial-viii.md`

| Was | Now | Justification |
|-----|-----|---------------|
| `## ROZDZIAŁ VIII … I. MSZE…` (merged) | `# ROZDZIAŁ VIII MSZE…` + `## I. MSZE…` | PDF p. 66. |
| `### II. MSZE ZA ZMARŁYCH` | `## II. MSZE ZA ZMARŁYCH` | Top-level Roman section. |

### Regression guard

`scripts/post_patch.py` → `fix_owmr_merged_chapter_headings()` splits merged `ROZDZIAŁ + I.` lines, sets canonical `# ROZDZIAŁ N …` H1s, promotes chapter-level `### I.` to `##`, and splits `Uwagi wstępne` / `Składanie czci…` merges.

### Summary table

| File | Headings | Fixes | Status |
|------|--------:|------:|--------|
| `content/00-wstep/01-wstep.md` | 3 | 0 | OK |
| `content/01-owmr/00-index.md` | 1 | 0 | OK |
| `content/01-owmr/01-wstep.md` | 6 | 1 | OK |
| `content/01-owmr/02-rozdzial-i.md` | 2 | 2 | OK |
| `content/01-owmr/03-rozdzial-ii.md` | 17 | 3 | OK |
| `content/01-owmr/04-rozdzial-iii.md` | 5 | 3 | OK |
| `content/01-owmr/05-rozdzial-iv.md` | 14 | 6 | OK |
| `content/01-owmr/06-rozdzial-v.md` | 3 | 3 | OK |
| `content/01-owmr/07-rozdzial-vi.md` | 7 | 3 | OK |
| `content/01-owmr/08-rozdzial-vii.md` | 8 | 8 | OK |
| `content/01-owmr/09-rozdzial-viii.md` | 4 | 3 | OK |
| `content/02-normy-roku-liturgicznego/01-normy-roku-liturgicznego.md` | 17 | 0 | OK |
| `content/03-kalendarz-diecezji-polskich/01-kalendarz-diecezji-polskich.md` | 19 | 0 | OK |
| `content/04-msze-czasu/00-index.md` | 1 | 0 | OK |
| `content/04-msze-czasu/01-adwent.md` | 175 | 0 | OK |
| `content/04-msze-czasu/02-narodzenie-i-oktawa.md` | 142 | 0 | OK |
| `content/04-msze-czasu/03-okres-zwykly-przed-postem.md` | 1 | 0 | OK |
| `content/04-msze-czasu/04-wielki-post.md` | 235 | 0 | OK |
| `content/04-msze-czasu/05-wielki-tydzien-i-triduum.md` | 43 | 0 | OK |
| `content/04-msze-czasu/06-okres-wielkanocny.md` | 316 | 0 | OK |
| `content/04-msze-czasu/07-okres-zwykly-po-zeslane.md` | 205 | 0 | OK |
| `content/04-msze-czasu/08-uroczystosci-ruchome.md` | 25 | 0 | OK |
| `content/05-ordo-missae/00-index.md` | 1 | 0 | OK |
| `content/05-ordo-missae/01-obrzedy-wstepne-i-slowo.md` | 8 | 0 | OK |
| `content/05-ordo-missae/02-prefacje-czytane.md` | 63 | 0 | OK |
| `content/05-ordo-missae/03-prefacje-spiewane.md` | 239 | 0 | OK |
| `content/05-ordo-missae/04-modlitwy-eucharystyczne.md` | 68 | 0 | OK |
| `content/05-ordo-missae/05-obrzedy-komunii-i-zakonczenia.md` | 15 | 0 | OK |
| `content/05-ordo-missae/06-msza-bez-ludu.md` | 5 | 0 | OK |
| `content/05-ordo-missae/07-uroczyste-blogoslawienstwa.md` | 12 | 0 | OK |
| `content/06-sanctorum/00-index.md` | 1 | 0 | OK |
| `content/06-sanctorum/01-styczen.md` | 41 | 0 | OK |
| `content/06-sanctorum/02-luty.md` | 40 | 0 | OK |
| `content/06-sanctorum/03-marzec.md` | 41 | 0 | OK |
| `content/06-sanctorum/04-kwiecien.md` | 39 | 0 | OK |
| `content/06-sanctorum/05-maj.md` | 82 | 0 | OK |
| `content/06-sanctorum/06-czerwiec.md` | 99 | 0 | OK |
| `content/06-sanctorum/07-lipiec.md` | 102 | 0 | OK |
| `content/06-sanctorum/08-sierpien.md` | 128 | 0 | OK |
| `content/06-sanctorum/09-wrzesien.md` | 95 | 0 | OK |
| `content/06-sanctorum/10-pazdziernik.md` | 81 | 0 | OK |
| `content/06-sanctorum/11-listopad.md` | 97 | 0 | OK |
| `content/06-sanctorum/12-grudzien.md` | 61 | 0 | OK |
| `content/07-msze-wspolne/00-index.md` | 1 | 0 | OK |
| `content/07-msze-wspolne/01-poswiecenie-kosciola.md` | 14 | 0 | OK |
| `content/07-msze-wspolne/02-maryja-panna.md` | 38 | 0 | OK |
| `content/07-msze-wspolne/03-meczennicy.md` | 74 | 0 | OK |
| `content/07-msze-wspolne/04-pasterze.md` | 72 | 0 | OK |
| `content/07-msze-wspolne/05-doktorzy.md` | 14 | 0 | OK |
| `content/07-msze-wspolne/06-dziewice.md` | 26 | 0 | OK |
| `content/07-msze-wspolne/07-swieci-i-antyfony.md` | 73 | 0 | OK |
| `content/08-msze-obrzedowe/01-sakramenty-wtajemniczenia.md` | 25 | 0 | OK |
| `content/08-msze-obrzedowe/02-swiecenia.md` | 8 | 0 | OK |
| `content/08-msze-obrzedowe/03-wiatyk.md` | 9 | 0 | OK |
| `content/08-msze-obrzedowe/04-malzonkowie.md` | 38 | 0 | OK |
| `content/08-msze-obrzedowe/05-blogoslawienstwo-opata.md` | 8 | 0 | OK |
| `content/08-msze-obrzedowe/06-konsekracja-dziewic.md` | 9 | 0 | OK |
| `content/08-msze-obrzedowe/07-sluby-zakonne.md` | 34 | 0 | OK |
| `content/08-msze-obrzedowe/08-poswiecenie-kosciola-oltarza.md` | 14 | 0 | OK |
| `content/09-msze-okolicznosciowe/00-index.md` | 1 | 0 | OK |
| `content/09-msze-okolicznosciowe/01-zycie-kosciola.md` | 128 | 0 | OK |
| `content/09-msze-okolicznosciowe/02-zycie-spolecznosci-swieckiej.md` | 26 | 0 | OK |
| `content/09-msze-okolicznosciowe/03-zycie-publiczne.md` | 72 | 0 | OK |
| `content/09-msze-okolicznosciowe/04-potrzeby-szczegolne.md` | 38 | 0 | OK |
| `content/10-msze-wotywne/00-index.md` | 1 | 0 | OK |
| `content/10-msze-wotywne/01-chrystus-i-tajemnice.md` | 45 | 0 | OK |
| `content/10-msze-wotywne/02-maryja-panna.md` | 6 | 0 | OK |
| `content/10-msze-wotywne/03-anioly-i-jozef.md` | 13 | 0 | OK |
| `content/10-msze-wotywne/04-apostolowie.md` | 21 | 0 | OK |
| `content/10-msze-wotywne/05-swieci-i-milosierdzie.md` | 11 | 0 | OK |
| `content/11-msze-za-zmarlych/00-index.md` | 1 | 0 | OK |
| `content/11-msze-za-zmarlych/01-msze-pogrzebowe.md` | 21 | 0 | OK |
| `content/11-msze-za-zmarlych/02-rocznica-smierci.md` | 23 | 0 | OK |
| `content/11-msze-za-zmarlych/03-wspomnienia-zmarlych.md` | 28 | 0 | OK |
| `content/11-msze-za-zmarlych/04-modlitwy-za-zmarlych.md` | 62 | 0 | OK |
| `content/11-msze-za-zmarlych/05-pogrzeby-dzieci.md` | 12 | 0 | OK |
| `content/11-msze-za-zmarlych/06-dla-niektorych-kosciolow.md` | 33 | 0 | OK |
| `content/12-dodatek/01-dodatek.md` | 6 | 0 | OK |
| `content/13-lacina/00-index.md` | 1 | 0 | OK |
| `content/13-lacina/01-ordo-cum-populo.md` | 12 | 0 | OK |
| `content/13-lacina/02-ordo-sine-populo.md` | 38 | 0 | OK |
| `content/99-spis-tresci/01-spis-tresci.md` | 39 | 0 | OK |

## Remaining flagged headings

_None — all automated checks pass._

## Per-file heading inventory

### `00-wstep/`

#### `content/00-wstep/01-wstep.md` (3 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Dokumenty wstępne † Ά Ω | keep # | File title — sole H1 per convention. |
| 97 | H2 | Przypisy | keep ### | Footnote block. |
| 114 | H3 | Przypisy | keep ### | Footnote block. |

### `01-owmr/`

#### `content/01-owmr/00-index.md` (1 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Ogólne wprowadzenie do Mszału rzymskiego | keep # | File title — sole H1 per convention. |

#### `content/01-owmr/01-wstep.md` through `09-rozdzial-viii.md`

Per-file heading tables superseded by **OWMR re-audit (2026-07-14)** above. All nine OWMR chapter files manually re-checked against PDF pp. 23–67; current headings match the corrected convention.

### `02-normy-roku-liturgicznego/`

#### `content/02-normy-roku-liturgicznego/01-normy-roku-liturgicznego.md` (17 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Ogólne normy roku liturgicznego PISMO APOSTOLSKIE ZATWIERDZAJĄCE OGÓLN… | keep # | File title — sole H1 per convention. |
| 9 | H2 | Przypisy — Pismo apostolskie | keep ## | Major thematic section. |
| 21 | H2 | ROZDZIAŁ I | keep ## | Major thematic section. |
| 27 | H2 | TYTUŁ I DNI LITURGICZNE | keep ## | TYTUŁ division in normy/kalendarz. |
| 29 | H3 | I. Dzień liturgiczny w ogólności | keep ### | Roman or letter subsection. |
| 33 | H3 | II. Niedziela | keep ### | Roman or letter subsection. |
| 43 | H3 | III. Uroczystości, święta, wspomnienia | keep ### | Roman or letter subsection. |
| 63 | H3 | IV. Dni powszednie | keep ### | Roman or letter subsection. |
| 71 | H2 | TYTUŁ I UKŁAD ROKU LITURGICZNEGO | keep ## | TYTUŁ division in normy/kalendarz. |
| 75 | H3 | I. Triduum Paschalne | keep ### | Roman or letter subsection. |
| 85 | H3 | II. Okres Wielkanocny | keep ### | Roman or letter subsection. |
| 97 | H3 | III. Okres Wielkiego Postu | keep ### | Roman or letter subsection. |
| 109 | H3 | IV. Okres Narodzenia Pańskiego | keep ### | Roman or letter subsection. |
| 125 | H3 | V. Okres Adwentu | keep ### | Roman or letter subsection. |
| 135 | H3 | VI. Okres Zwykły | keep ### | Roman or letter subsection. |
| 141 | H3 | VII. Dni modlitw błagalnych i dni kwartalne | keep ### | Roman or letter subsection. |
| 149 | H2 | Przypisy | keep ## | Footnote section in normy/kalendarz. |

### `03-kalendarz-diecezji-polskich/`

#### `content/03-kalendarz-diecezji-polskich/01-kalendarz-diecezji-polskich.md` (19 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Kalendarz diecezji polskich | keep # | File title — sole H1 per convention. |
| 5 | H2 | ROZDZIAŁ II | keep ## | Major thematic section. |
| 9 | H2 | TYTUŁ I KALENDARZ I OBCHODY, KTÓRE NALEŻY DO NIEGO WPISAĆ [^48] | keep ## | TYTUŁ division in normy/kalendarz. |
| 31 | H2 | TYTUŁ II WŁAŚCIWY DZIEŃ OBCHODÓW [^56] | keep ## | TYTUŁ division in normy/kalendarz. |
| 65 | H2 | STYCZEŃ | keep ## | Major thematic section. |
| 69 | H2 | UROCZYSTOŚĆ ŚWIĘTEJ BOŻEJ RODZICIELKI MARYI | keep ## | Major thematic section. |
| 73 | H2 | LUTY | keep ## | Major thematic section. |
| 77 | H2 | MARZEC | keep ## | Major thematic section. |
| 81 | H2 | KWIECIEŃ | keep ## | Major thematic section. |
| 85 | H2 | MAJ | keep ## | Major thematic section. |
| 89 | H2 | CZERWIEC | keep ## | Major thematic section. |
| 93 | H2 | LIPIEC | keep ## | Major thematic section. |
| 97 | H2 | SIERPIEŃ | keep ## | Major thematic section. |
| 101 | H2 | WRZESIEŃ | keep ## | Major thematic section. |
| 105 | H2 | PAŹDZIERNIK | keep ## | Major thematic section. |
| 109 | H2 | LISTOPAD 1 WSZYSTKICH ŚWIĘTYCH | keep ## | Major thematic section. |
| 113 | H2 | GRUDZIEŃ | keep ## | Major thematic section. |
| 126 | H2 | TABELA ŚWIĄT RUCHOMYCH | keep ## | Major thematic section. |
| 132 | H2 | Przypisy | keep ## | Footnote section in normy/kalendarz. |

### `04-msze-czasu/`

#### `content/04-msze-czasu/00-index.md` (1 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Msze roku liturgicznego | keep # | File title — sole H1 per convention. |

#### `content/04-msze-czasu/01-adwent.md` (175 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Msze okresu Adwentu | keep # | File title — sole H1 per convention. |
| 3 | H2 | 1 NIEDZIELA ADWENTU | keep ## | Feast or liturgical day. |
| 5 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 11 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 17 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 23 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 27 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 31 | H2 | PONIEDZIAŁEK PIERWSZEGO TYGODNIA ADWENTU | keep ## | Feast or liturgical day. |
| 33 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 37 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 41 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 47 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 51 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 55 | H2 | WTOREK PIERWSZEGO TYGODNIA ADWENTU | keep ## | Feast or liturgical day. |
| 57 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 61 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 65 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 71 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 75 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 79 | H2 | ŚRODA PIERWSZEGO TYGODNIA ADWENTU | keep ## | Feast or liturgical day. |
| 81 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 85 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 89 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 95 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 99 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 103 | H2 | CZWARTEK PIERWSZEGO TYGODNIA ADWENTU | keep ## | Feast or liturgical day. |
| 105 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 109 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 113 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 119 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 123 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 127 | H2 | PIĄTEK PIERWSZEGO TYGODNIA ADWENTU | keep ## | Feast or liturgical day. |
| 129 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 133 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 137 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 143 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 147 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 151 | H2 | SOBOTA PIERWSZEGO TYGODNIA ADWENTU | keep ## | Feast or liturgical day. |
| 153 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 157 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 161 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 167 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 171 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 175 | H2 | 2 NIEDZIELA ADWENTU | keep ## | Feast or liturgical day. |
| 177 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 181 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 185 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 189 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 193 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 197 | H2 | PONIEDZIAŁEK DRUGIEGO TYGODNIA ADWENTU | keep ## | Feast or liturgical day. |
| 199 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 203 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 207 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 213 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 217 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 221 | H2 | WTOREK DRUGIEGO TYGODNIA ADWENTU | keep ## | Feast or liturgical day. |
| 223 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 227 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 231 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 237 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 241 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 245 | H2 | ŚRODA DRUGIEGO TYGODNIA ADWENTU | keep ## | Feast or liturgical day. |
| 247 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 251 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 255 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 261 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 265 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 269 | H2 | CZWARTEK DRUGIEGO TYGODNIA ADWENTU | keep ## | Feast or liturgical day. |
| 271 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 275 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 279 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 285 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 289 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 293 | H2 | PIĄTEK DRUGIEGO TYGODNIA ADWENTU | keep ## | Feast or liturgical day. |
| 295 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 299 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 303 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 309 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 313 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 317 | H2 | SOBOTA DRUGIEGO TYGODNIA ADWENTU | keep ## | Feast or liturgical day. |
| 319 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 323 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 327 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 333 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 337 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 341 | H2 | 3 NIEDZIELA ADWENTU | keep ## | Feast or liturgical day. |
| 343 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 349 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 355 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 359 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 363 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 367 | H2 | PONIEDZIAŁEK TRZECIEGO TYGODNIA ADWENTU | keep ## | Feast or liturgical day. |
| 369 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 373 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 377 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 383 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 387 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 391 | H2 | WTOREK TRZECIEGO TYGODNIA ADWENTU | keep ## | Feast or liturgical day. |
| 393 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 397 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 401 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 407 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 411 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 415 | H2 | ŚRODA TRZECIEGO TYGODNIA ADWENTU | keep ## | Feast or liturgical day. |
| 417 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 421 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 425 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 431 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 435 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 439 | H2 | CZWARTEK TRZECIEGO TYGODNIA ADWENTU | keep ## | Feast or liturgical day. |
| 441 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 445 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 449 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 455 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 459 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 463 | H2 | PIĄTEK TRZECIEGO TYGODNIA ADWENTU | keep ## | Feast or liturgical day. |
| 465 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 469 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 473 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 479 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 483 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 487 | H2 | 4 NIEDZIELA ADWENTU | keep ## | Feast or liturgical day. |
| 489 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 495 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 501 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 507 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 511 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 515 | H2 | 17 GRUDNIA | keep ## | Feast or liturgical day. |
| 517 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 521 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 525 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 531 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 535 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 539 | H2 | 18 GRUDNIA | keep ## | Feast or liturgical day. |
| 541 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 545 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 549 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 555 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 559 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 563 | H2 | 19 GRUDNIA | keep ## | Feast or liturgical day. |
| 565 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 569 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 573 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 579 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 583 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 587 | H2 | 20 GRUDNIA | keep ## | Feast or liturgical day. |
| 589 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 593 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 597 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 603 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 607 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 611 | H2 | 21 GRUDNIA | keep ## | Feast or liturgical day. |
| 613 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 617 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 621 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 627 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 631 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 635 | H2 | 22 GRUDNIA | keep ## | Feast or liturgical day. |
| 637 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 641 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 645 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 651 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 655 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 659 | H2 | 23 GRUDNIA | keep ## | Feast or liturgical day. |
| 661 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 665 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 669 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 675 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 679 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 683 | H2 | 24 GRUDNIA | keep ## | Feast or liturgical day. |
| 687 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 691 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 695 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 701 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 705 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |

#### `content/04-msze-czasu/02-narodzenie-i-oktawa.md` (142 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Msze okresu Narodzenia Pańskiego i oktawy | keep # | File title — sole H1 per convention. |
| 3 | H2 | 25 grudnia | keep ## | Feast or liturgical day. |
| 5 | H2 | NARODZENIE PAŃSKIE | keep ## | Feast or liturgical day. |
| 9 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 13 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 17 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 21 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 25 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 29 | H2 | MSZA W NOCY | keep ## | Feast or liturgical day. |
| 31 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 41 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 47 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 51 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 55 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 59 | H2 | MSZA O ŚWICIE | keep ## | Feast or liturgical day. |
| 61 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 67 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 75 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 79 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 83 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 87 | H2 | MSZA W DZIEŃ | keep ## | Feast or liturgical day. |
| 89 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 93 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 97 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 101 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 105 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 109 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 113 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 119 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 123 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 127 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 131 | H2 | 29 grudnia PIĄTY DZIEŃ W OKTAWIE NARODZENIA PAŃSKIEGO | keep ## | Feast or liturgical day. |
| 133 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 137 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 141 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 145 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 149 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 153 | H2 | 30 grudnia SZÓSTY DZIEŃ W OKTAWIE NARODZENIA PAŃSKIEGO | keep ## | Feast or liturgical day. |
| 157 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 161 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 169 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 173 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 177 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 181 | H2 | 31 grudnia SIÓDMY DZIEŃ W OKTAWIE NARODZENIA PAŃSKIEGO | keep ## | Feast or liturgical day. |
| 183 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 187 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 191 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 195 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 199 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 203 | H2 | 1 stycznia Oktawa Narodzenia Pańskiego | keep ## | Feast or liturgical day. |
| 205 | H2 | UROCZYSTOŚĆ ŚWIĘTEJ BOŻEJ RODZICIELKI MARYI | keep ## | Feast or liturgical day. |
| 207 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 211 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 219 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 227 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 231 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 235 | H2 | 2 NIEDZIELA PO NARODZENIU PAŃSKIM | keep ## | Feast or liturgical day. |
| 237 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 241 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 249 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 253 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 257 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 261 | H2 | 2 STYCZNIA PRZED OBJAWIENIEM PAŃSKIM | keep ## | Feast or liturgical day. |
| 263 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 267 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 271 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 275 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 279 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 283 | H2 | 3 STYCZNIA PRZED OBJAWIENIEM PAŃSKIM | keep ## | Feast or liturgical day. |
| 285 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 289 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 293 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 297 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 301 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 305 | H2 | 4 STYCZNIA PRZED OBJAWIENIEM PAŃSKIM | keep ## | Feast or liturgical day. |
| 307 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 311 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 315 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 319 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 323 | H2 | 5 STYCZNIA PRZED OBJAWIENIEM PAŃSKIM | keep ## | Feast or liturgical day. |
| 325 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 329 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 333 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 337 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 341 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 345 | H2 | 6 STYCZNIA PRZED OBJAWIENIEM PAŃSKIM | keep ## | Feast or liturgical day. |
| 347 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 351 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 355 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 359 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 365 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 369 | H2 | 7 STYCZNIA PRZED OBJAWIENIEM PAŃSKIM | keep ## | Feast or liturgical day. |
| 371 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 375 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 379 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 383 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 387 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 391 | H2 | 6 stycznia albo w niedzielę między 2 a 8 stycznia Uroczystość | keep ## | Feast or liturgical day. |
| 393 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 399 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 407 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 411 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 415 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 419 | H2 | 7 STYCZNIA | keep ## | Feast or liturgical day. |
| 423 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 427 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 431 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 435 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 439 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 443 | H2 | 8 STYCZNIA | keep ## | Feast or liturgical day. |
| 447 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 451 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 455 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 459 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 463 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 467 | H2 | 9 STYCZNIA | keep ## | Feast or liturgical day. |
| 471 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 475 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 479 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 483 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 487 | H2 | 10 STYCZNIA | keep ## | Feast or liturgical day. |
| 491 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 495 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 499 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 503 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 507 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 511 | H2 | 11 STYCZNIA | keep ## | Feast or liturgical day. |
| 515 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 519 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 523 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 527 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 533 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 537 | H2 | 12 STYCZNIA | keep ## | Feast or liturgical day. |
| 541 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 545 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 549 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 553 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 557 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 561 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 565 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 569 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 573 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |

#### `content/04-msze-czasu/03-okres-zwykly-przed-postem.md` (1 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Okres zwykły przed Wielkim Postem (rubryki przejściowe) | keep # | File title — sole H1 per convention. |

#### `content/04-msze-czasu/04-wielki-post.md` (235 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Msze okresu Wielkiego Postu | keep # | File title — sole H1 per convention. |
| 5 | H2 | OBRZĘDY WSTĘPNE I LITURGIA SŁOWA | keep ## | Feast or liturgical day. |
| 7 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 11 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 30 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 34 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 38 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 42 | H2 | CZWARTEK PO POPIELCU | keep ## | Feast or liturgical day. |
| 44 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 48 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 52 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 56 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 60 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 64 | H2 | PIĄTEK PO POPIELCU | keep ## | Feast or liturgical day. |
| 66 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 70 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 74 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 78 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 82 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 86 | H2 | SOBOTA PO POPIELCU | keep ## | Feast or liturgical day. |
| 88 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 92 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 96 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 100 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 104 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 108 | H2 | 1 NIEDZIELA WIELKIEGO POSTU | keep ## | Feast or liturgical day. |
| 110 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 116 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 122 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 128 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 136 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 140 | H2 | PONIEDZIAŁEK PIERWSZEGO TYGODNIA WIELKIEGO POSTU | keep ## | Feast or liturgical day. |
| 142 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 146 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 150 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 154 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 158 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 162 | H2 | WTOREK PIERWSZEGO TYGODNIA WIELKIEGO POSTU | keep ## | Feast or liturgical day. |
| 164 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 168 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 172 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 176 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 180 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 184 | H2 | ŚRODA PIERWSZEGO TYGODNIA WIELKIEGO POSTU | keep ## | Feast or liturgical day. |
| 186 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 190 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 194 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 198 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 202 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 206 | H2 | CZWARTEK PIERWSZEGO TYGODNIA WIELKIEGO POSTU | keep ## | Feast or liturgical day. |
| 208 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 212 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 216 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 220 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 224 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 228 | H2 | PIĄTEK PIERWSZEGO TYGODNIA WIELKIEGO POSTU | keep ## | Feast or liturgical day. |
| 230 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 234 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 238 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 242 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 246 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 250 | H2 | SOBOTA PIERWSZEGO TYGODNIA WIELKIEGO POSTU | keep ## | Feast or liturgical day. |
| 252 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 256 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 260 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 264 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 268 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 272 | H2 | 2 NIEDZIELA WIELKIEGO POSTU | keep ## | Feast or liturgical day. |
| 274 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 280 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 288 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 294 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 298 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 302 | H2 | PONIEDZIAŁEK DRUGIEGO TYGODNIA WIELKIEGO POSTU | keep ## | Feast or liturgical day. |
| 304 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 308 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 312 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 316 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 320 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 324 | H2 | WTOREK DRUGIEGO TYGODNIA WIELKIEGO POSTU | keep ## | Feast or liturgical day. |
| 326 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 330 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 334 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 338 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 342 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 346 | H2 | ŚRODA DRUGIEGO TYGODNIA WIELKIEGO POSTU | keep ## | Feast or liturgical day. |
| 348 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 352 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 356 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 360 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 364 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 368 | H2 | CZWARTEK DRUGIEGO TYGODNIA WIELKIEGO POSTU | keep ## | Feast or liturgical day. |
| 370 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 374 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 378 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 382 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 386 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 390 | H2 | PIĄTEK DRUGIEGO TYGODNIA WIELKIEGO POSTU | keep ## | Feast or liturgical day. |
| 392 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 396 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 400 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 404 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 408 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 412 | H2 | SOBOTA DRUGIEGO TYGODNIA WIELKIEGO POSTU | keep ## | Feast or liturgical day. |
| 414 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 418 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 422 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 426 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 430 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 434 | H2 | 3 NIEDZIELA WIELKIEGO POSTU | keep ## | Feast or liturgical day. |
| 438 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 444 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 452 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 460 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 464 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 468 | H2 | PONIEDZIAŁEK TRZECIEGO TYGODNIA WIELKIEGO POSTU | keep ## | Feast or liturgical day. |
| 470 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 474 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 478 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 482 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 486 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 490 | H2 | WTOREK TRZECIEGO TYGODNIA WIELKIEGO POSTU | keep ## | Feast or liturgical day. |
| 492 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 496 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 500 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 504 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 508 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 512 | H2 | ŚRODA TRZECIEGO TYGODNIA WIELKIEGO POSTU | keep ## | Feast or liturgical day. |
| 514 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 518 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 522 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 526 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 530 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 534 | H2 | CZWARTEK TRZECIEGO TYGODNIA WIELKIEGO POSTU | keep ## | Feast or liturgical day. |
| 536 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 540 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 544 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 548 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 552 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 556 | H2 | PIĄTEK TRZECIEGO TYGODNIA WIELKIEGO POSTU | keep ## | Feast or liturgical day. |
| 558 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 562 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 566 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 570 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 574 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 578 | H2 | SOBOTA TRZECIEGO TYGODNIA WIELKIEGO POSTU | keep ## | Feast or liturgical day. |
| 580 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 584 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 588 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 592 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 596 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 600 | H2 | 4 NIEDZIELA WIELKIEGO POSTU | keep ## | Feast or liturgical day. |
| 604 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 610 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 618 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 628 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 632 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 636 | H2 | PONIEDZIAŁEK CZWARTEGO TYGODNIA WIELKIEGO POSTU | keep ## | Feast or liturgical day. |
| 638 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 642 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 646 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 650 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 654 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 658 | H2 | WTOREK CZWARTEGO TYGODNIA WIELKIEGO POSTU | keep ## | Feast or liturgical day. |
| 660 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 664 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 668 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 672 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 676 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 680 | H2 | ŚRODA CZWARTEGO TYGODNIA WIELKIEGO POSTU | keep ## | Feast or liturgical day. |
| 682 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 686 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 690 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 694 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 698 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 702 | H2 | CZWARTEK CZWARTEGO TYGODNIA WIELKIEGO POSTU | keep ## | Feast or liturgical day. |
| 704 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 708 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 712 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 716 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 720 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 724 | H2 | PIĄTEK CZWARTEGO TYGODNIA WIELKIEGO POSTU | keep ## | Feast or liturgical day. |
| 726 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 730 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 734 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 738 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 742 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 746 | H2 | SOBOTA CZWARTEGO TYGODNIA WIELKIEGO POSTU | keep ## | Feast or liturgical day. |
| 748 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 752 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 756 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 760 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 764 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 768 | H2 | 5 NIEDZIELA WIELKIEGO POSTU | keep ## | Feast or liturgical day. |
| 772 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 778 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 784 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 791 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 801 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 805 | H2 | PONIEDZIAŁEK PIĄTEGO TYGODNIA WIELKIEGO POSTU | keep ## | Feast or liturgical day. |
| 807 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 811 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 815 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 821 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 831 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 835 | H2 | WTOREK PIĄTEGO TYGODNIA WIELKIEGO POSTU | keep ## | Feast or liturgical day. |
| 837 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 841 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 845 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 851 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 857 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 861 | H2 | ŚRODA PIĄTEGO TYGODNIA WIELKIEGO POSTU | keep ## | Feast or liturgical day. |
| 863 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 867 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 871 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 877 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 881 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 885 | H2 | CZWARTEK PIĄTEGO TYGODNIA WIELKIEGO POSTU | keep ## | Feast or liturgical day. |
| 887 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 891 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 895 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 901 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 905 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 909 | H2 | PIĄTEK PIĄTEGO TYGODNIA WIELKIEGO POSTU | keep ## | Feast or liturgical day. |
| 911 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 915 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 919 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 925 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 929 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 933 | H2 | SOBOTA PIĄTEGO TYGODNIA WIELKIEGO POSTU | keep ## | Feast or liturgical day. |
| 935 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 939 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 943 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 949 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 953 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |

#### `content/04-msze-czasu/05-wielki-tydzien-i-triduum.md` (43 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Wielki Tydzień i Triduum Paschalne | keep # | File title — sole H1 per convention. |
| 3 | H2 | WIELKI TYDZIEŃ | keep ## | Feast or liturgical day. |
| 5 | H2 | NIEDZIELA PALMOWA CZYLI MĘKI PAŃSKIEJ [^1]. | keep ## | Feast or liturgical day. |
| 59 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 63 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 71 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 75 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 79 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 83 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 87 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 93 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 97 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 101 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 105 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 109 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 115 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 119 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 123 | H2 | WIELKA ŚRODA | keep ## | Feast or liturgical day. |
| 125 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 129 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 133 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 139 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 143 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 147 | H2 | WIELKI CZWARTEK | keep ## | Feast or liturgical day. |
| 149 | H2 | MSZA KRZYŻMA | keep ## | Feast or liturgical day. |
| 153 | H2 | OBRZĘDY WSTĘPNE I LITURGIA SŁOWA | keep ## | Feast or liturgical day. |
| 155 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 163 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 194 | H2 | LITURGIA EUCHARYSTYCZNA | keep ## | Feast or liturgical day. |
| 196 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 206 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 210 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 237 | H2 | WIELKI CZWARTEK | keep ## | Feast or liturgical day. |
| 239 | H2 | MSZA WIECZERZY PAŃSKIEJ | keep ## | Feast or liturgical day. |
| 243 | H2 | OBRZĘDY WSTĘPNE I LITURGIA SŁOWA | keep ## | Feast or liturgical day. |
| 247 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 255 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 303 | H2 | WIELKI PIĄTEK MĘKI PAŃSKIEJ | keep ## | Feast or liturgical day. |
| 305 | H2 | LITURGIA NA CZEŚĆ MĘKI PAŃSKIEJ | keep ## | Feast or liturgical day. |
| 336 | H2 | MODLITWA POWSZECHNA | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 407 | H3 | Komunia święta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 433 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 454 | H2 | WIELKA SOBOTA | keep ## | Feast or liturgical day. |

#### `content/04-msze-czasu/06-okres-wielkanocny.md` (316 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Msze okresu Wielkanocnego | keep # | File title — sole H1 per convention. |
| 3 | H2 | NIEDZIELA WIELKANOCNA | keep ## | Feast or liturgical day. |
| 36 | H3 | Procesja | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 56 | H3 | Orędzie wielkanocne | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 170 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 299 | H2 | MSZA W DZIEŃ | keep ## | Feast or liturgical day. |
| 301 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 305 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 313 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 321 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 325 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 329 | H2 | PONIEDZIAŁEK OKTAWY WIELKANOCNEJ | keep ## | Feast or liturgical day. |
| 331 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 341 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 349 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 357 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 361 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 365 | H2 | WTOREK OKTAWY WIELKANOCNEJ | keep ## | Feast or liturgical day. |
| 367 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 373 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 381 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 389 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 393 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 397 | H2 | ŚRODA OKTAWY WIELKANOCNEJ | keep ## | Feast or liturgical day. |
| 399 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 405 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 411 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 419 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 423 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 427 | H2 | CZWARTEK OKTAWY WIELKANOCNEJ | keep ## | Feast or liturgical day. |
| 429 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 435 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 441 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 449 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 453 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 457 | H2 | PIĄTEK OKTAWY WIELKANOCNEJ | keep ## | Feast or liturgical day. |
| 459 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 465 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 473 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 481 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 485 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 489 | H2 | SOBOTA OKTAWY WIELKANOCNEJ | keep ## | Feast or liturgical day. |
| 491 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 497 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 503 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 511 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 515 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 519 | H2 | 2 NIEDZIELA WIELKANOCNA | keep ## | Feast or liturgical day. |
| 521 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 529 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 535 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 543 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 547 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 551 | H2 | PONIEDZIAŁEK DRUGIEGO TYGODNIA WIELKANOCNEGO | keep ## | Feast or liturgical day. |
| 553 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 557 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 561 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 565 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 569 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 573 | H2 | WTOREK DRUGIEGO TYGODNIA WIELKANOCNEGO | keep ## | Feast or liturgical day. |
| 575 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 579 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 583 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 587 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 591 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 595 | H2 | ŚRODA DRUGIEGO TYGODNIA WIELKANOCNEGO | keep ## | Feast or liturgical day. |
| 597 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 601 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 605 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 609 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 613 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 617 | H2 | CZWARTEK DRUGIEGO TYGODNIA WIELKANOCNEGO | keep ## | Feast or liturgical day. |
| 619 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 623 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 627 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 631 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 635 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 639 | H2 | PIĄTEK DRUGIEGO TYGODNIA WIELKANOCNEGO | keep ## | Feast or liturgical day. |
| 641 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 645 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 649 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 653 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 657 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 661 | H2 | SOBOTA DRUGIEGO TYGODNIA WIELKANOCNEGO | keep ## | Feast or liturgical day. |
| 663 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 667 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 671 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 675 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 679 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 683 | H2 | 3 NIEDZIELA WIELKANOCNA | keep ## | Feast or liturgical day. |
| 685 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 691 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 697 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 701 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 705 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 709 | H2 | PONIEDZIAŁEK TRZECIEGO TYGODNIA WIELKANOCNEGO | keep ## | Feast or liturgical day. |
| 711 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 715 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 719 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 723 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 727 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 731 | H2 | WTOREK TRZECIEGO TYGODNIA WIELKANOCNEGO | keep ## | Feast or liturgical day. |
| 733 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 737 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 741 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 745 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 751 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 755 | H2 | ŚRODA TRZECIEGO TYGODNIA WIELKANOCNEGO | keep ## | Feast or liturgical day. |
| 757 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 761 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 765 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 769 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 773 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 777 | H2 | CZWARTEK TRZECIEGO TYGODNIA WIELKANOCNEGO | keep ## | Feast or liturgical day. |
| 779 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 783 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 787 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 791 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 795 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 799 | H2 | PIĄTEK TRZECIEGO TYGODNIA WIELKANOCNEGO | keep ## | Feast or liturgical day. |
| 801 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 805 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 809 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 813 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 817 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 821 | H2 | SOBOTA TRZECIEGO TYGODNIA WIELKANOCNEGO | keep ## | Feast or liturgical day. |
| 823 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 827 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 831 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 835 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 839 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 843 | H2 | 4 NIEDZIELA WIELKANOCNA | keep ## | Feast or liturgical day. |
| 845 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 851 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 857 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 861 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 865 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 869 | H2 | PONIEDZIAŁEK CZWARTEGO TYGODNIA WIELKANOCNEGO | keep ## | Feast or liturgical day. |
| 871 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 875 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 879 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 883 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 887 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 891 | H2 | WTOREK CZWARTEGO TYGODNIA WIELKANOCNEGO | keep ## | Feast or liturgical day. |
| 893 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 897 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 901 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 905 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 909 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 913 | H2 | ŚRODA CZWARTEGO TYGODNIA WIELKANOCNEGO | keep ## | Feast or liturgical day. |
| 915 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 919 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 923 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 927 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 931 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 935 | H2 | CZWARTEK CZWARTEGO TYGODNIA WIELKANOCNEGO | keep ## | Feast or liturgical day. |
| 937 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 941 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 945 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 949 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 953 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 957 | H2 | PIĄTEK CZWARTEGO TYGODNIA WIELKANOCNEGO | keep ## | Feast or liturgical day. |
| 959 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 963 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 967 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 971 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 975 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 979 | H2 | SOBOTA CZWARTEGO TYGODNIA WIELKANOCNEGO | keep ## | Feast or liturgical day. |
| 981 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 985 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 989 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 993 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 997 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1001 | H2 | 5 NIEDZIELA WIELKANOCNA | keep ## | Feast or liturgical day. |
| 1003 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1007 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1013 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1017 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1021 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1025 | H2 | PONIEDZIAŁEK PIĄTEGO TYGODNIA WIELKANOCNEGO | keep ## | Feast or liturgical day. |
| 1027 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1031 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1035 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1039 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1043 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1047 | H2 | WTOREK PIĄTEGO TYGODNIA WIELKANOCNEGO | keep ## | Feast or liturgical day. |
| 1049 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1053 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1057 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1061 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1067 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1071 | H2 | ŚRODA PIĄTEGO TYGODNIA WIELKANOCNEGO | keep ## | Feast or liturgical day. |
| 1073 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1077 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1081 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1085 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1089 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1093 | H2 | CZWARTEK PIĄTEGO TYGODNIA WIELKANOCNEGO | keep ## | Feast or liturgical day. |
| 1095 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1099 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1103 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1107 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1111 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1115 | H2 | PIĄTEK PIĄTEGO TYGODNIA WIELKANOCNEGO | keep ## | Feast or liturgical day. |
| 1117 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1121 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1125 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1129 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1133 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1137 | H2 | SOBOTA PIĄTEGO TYGODNIA WIELKANOCNEGO | keep ## | Feast or liturgical day. |
| 1139 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1143 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1147 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1151 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1155 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1159 | H2 | 6 NIEDZIELA WIELKANOCNA | keep ## | Feast or liturgical day. |
| 1161 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1167 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1175 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1179 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1187 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1191 | H2 | PONIEDZIAŁEK SZÓSTEGO TYGODNIA WIELKANOCNEGO | keep ## | Feast or liturgical day. |
| 1193 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1197 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1201 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1205 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1209 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1213 | H2 | WTOREK SZÓSTEGO TYGODNIA WIELKANOCNEGO | keep ## | Feast or liturgical day. |
| 1215 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1219 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1223 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1227 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1231 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1235 | H2 | ŚRODA SZÓSTEGO TYGODNIA WIELKANOCNEGO | keep ## | Feast or liturgical day. |
| 1237 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1241 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1245 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1249 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1253 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1257 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1261 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1269 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1273 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1277 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1281 | H2 | CZWARTEK SZÓSTEGO TYGODNIA WIELKANOCNEGO | keep ## | Feast or liturgical day. |
| 1283 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1287 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1291 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1295 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1299 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1303 | H2 | PIĄTEK SZÓSTEGO TYGODNIA WIELKANOCNEGO | keep ## | Feast or liturgical day. |
| 1305 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1309 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1313 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1317 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1321 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1325 | H2 | SOBOTA SZÓSTEGO TYGODNIA WIELKANOCNEGO | keep ## | Feast or liturgical day. |
| 1327 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1331 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1335 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1339 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1343 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1347 | H2 | 7 NIEDZIELA WIELKANOCNA | keep ## | Feast or liturgical day. |
| 1349 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1353 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1359 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1363 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1367 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1371 | H2 | PONIEDZIAŁEK SIÓDMEGO TYGODNIA WIELKANOCNEGO | keep ## | Feast or liturgical day. |
| 1373 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1377 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1381 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1385 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1389 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1393 | H2 | WTOREK SIÓDMEGO TYGODNIA WIELKANOCNEGO | keep ## | Feast or liturgical day. |
| 1395 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1399 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1403 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1407 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1411 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1415 | H2 | ŚRODA SIÓDMEGO TYGODNIA WIELKANOCNEGO | keep ## | Feast or liturgical day. |
| 1417 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1421 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1425 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1429 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1437 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1441 | H2 | CZWARTEK SIÓDMEGO TYGODNIA WIELKANOCNEGO | keep ## | Feast or liturgical day. |
| 1443 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1447 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1451 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1455 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1459 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1463 | H2 | PIĄTEK SIÓDMEGO TYGODNIA WIELKANOCNEGO | keep ## | Feast or liturgical day. |
| 1465 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1469 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1473 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1477 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1483 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1487 | H2 | SOBOTA SIÓDMEGO TYGODNIA WIELKANOCNEGO | keep ## | Feast or liturgical day. |
| 1491 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1495 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1499 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1503 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1507 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1511 | H2 | NIEDZIELA ZESŁANIA DUCHA ŚWIĘTEGO WIECZORNA MSZA WIGILIJNA | keep ## | Feast or liturgical day. |
| 1515 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1521 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1533 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1537 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1543 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1547 | H2 | MSZA W DZIEŃ | keep ## | Feast or liturgical day. |
| 1549 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1559 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1567 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1571 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 1575 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |

#### `content/04-msze-czasu/07-okres-zwykly-po-zeslane.md` (205 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Msze okresu zwykłego po Zesłaniu Ducha Świętego | keep # | File title — sole H1 per convention. |
| 5 | H2 | 1 TYDZIEŃ ZWYKŁY | keep ## | Feast or liturgical day. |
| 9 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 13 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 17 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 21 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 29 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 33 | H2 | 2 NIEDZIELA ZWYKŁA | keep ## | Feast or liturgical day. |
| 35 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 39 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 43 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 47 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 55 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 59 | H2 | 3 NIEDZIELA ZWYKŁA | keep ## | Feast or liturgical day. |
| 61 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 65 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 69 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 73 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 81 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 85 | H2 | 4 NIEDZIELA ZWYKŁA | keep ## | Feast or liturgical day. |
| 87 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 91 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 95 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 99 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 105 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 109 | H2 | 5 NIEDZIELA ZWYKŁA | keep ## | Feast or liturgical day. |
| 111 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 115 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 119 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 123 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 129 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 133 | H2 | 6 NIEDZIELA ZWYKŁA | keep ## | Feast or liturgical day. |
| 135 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 139 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 143 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 147 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 155 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 159 | H2 | 7 NIEDZIELA ZWYKŁA | keep ## | Feast or liturgical day. |
| 161 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 165 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 169 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 173 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 181 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 185 | H2 | 8 NIEDZIELA ZWYKŁA | keep ## | Feast or liturgical day. |
| 187 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 191 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 195 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 199 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 207 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 211 | H2 | 9 NIEDZIELA ZWYKŁA | keep ## | Feast or liturgical day. |
| 213 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 217 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 221 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 225 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 231 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 235 | H2 | 10 NIEDZIELA ZWYKŁA | keep ## | Feast or liturgical day. |
| 237 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 241 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 245 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 249 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 257 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 261 | H2 | 11 NIEDZIELA ZWYKŁA | keep ## | Feast or liturgical day. |
| 263 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 267 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 271 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 275 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 283 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 287 | H2 | 12 NIEDZIELA ZWYKŁA | keep ## | Feast or liturgical day. |
| 289 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 293 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 297 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 301 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 309 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 313 | H2 | 13 NIEDZIELA ZWYKLA | keep ## | Feast or liturgical day. |
| 315 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 319 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 323 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 327 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 335 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 339 | H2 | 14 NIEDZIELA ZWYKŁA | keep ## | Feast or liturgical day. |
| 341 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 345 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 349 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 353 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 361 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 365 | H2 | 15 NIEDZIELA ZWYKŁA | keep ## | Feast or liturgical day. |
| 367 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 371 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 375 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 379 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 387 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 391 | H2 | 16 NIEDZIELA ZWYKŁA | keep ## | Feast or liturgical day. |
| 393 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 397 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 401 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 405 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 409 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 413 | H2 | 17 NIEDZIELA ZWYKŁA | keep ## | Feast or liturgical day. |
| 415 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 419 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 423 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 427 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 433 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 437 | H2 | 18 NIEDZIELA ZWYKŁA | keep ## | Feast or liturgical day. |
| 439 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 443 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 447 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 451 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 459 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 463 | H2 | 19 NIEDZIELA ZWYKŁA | keep ## | Feast or liturgical day. |
| 465 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 469 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 473 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 477 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 485 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 489 | H2 | 20 NIEDZIELA ZWYKŁA | keep ## | Feast or liturgical day. |
| 491 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 495 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 499 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 503 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 511 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 515 | H2 | 21 NIEDZIELA ZWYKŁA | keep ## | Feast or liturgical day. |
| 517 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 521 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 525 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 529 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 537 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 541 | H2 | 22 NIEDZIELA ZWYKŁA | keep ## | Feast or liturgical day. |
| 543 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 547 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 551 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 555 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 561 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 565 | H2 | 23 NIEDZIELA ZWYKŁA | keep ## | Feast or liturgical day. |
| 567 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 571 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 575 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 579 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 587 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 591 | H2 | 24 NIEDZIELA ZWYKŁA | keep ## | Feast or liturgical day. |
| 593 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 597 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 601 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 605 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 613 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 617 | H2 | 25 NIEDZIELA ZWYKŁA | keep ## | Feast or liturgical day. |
| 619 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 623 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 627 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 631 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 639 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 643 | H2 | 26 NIEDZIELA ZWYKŁA | keep ## | Feast or liturgical day. |
| 645 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 649 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 653 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 657 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 665 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 669 | H2 | 27 NIEDZIELA ZWYKŁA | keep ## | Feast or liturgical day. |
| 671 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 675 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 679 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 683 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 691 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 695 | H2 | 28 NIEDZIELA ZWYKŁA | keep ## | Feast or liturgical day. |
| 697 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 703 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 707 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 711 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 721 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 725 | H2 | 29 NIEDZIELA ZWYKŁA | keep ## | Feast or liturgical day. |
| 727 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 731 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 735 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 739 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 747 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 751 | H2 | 30 NIEDZIELA ZWYKŁA | keep ## | Feast or liturgical day. |
| 753 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 757 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 761 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 765 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 773 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 777 | H2 | 31 NIEDZIELA ZWYKŁA | keep ## | Feast or liturgical day. |
| 779 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 783 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 787 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 791 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 799 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 803 | H2 | 32 NIEDZIELA ZWYKŁA | keep ## | Feast or liturgical day. |
| 805 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 809 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 813 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 817 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 823 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 827 | H2 | 33 NIEDZIELA ZWYKŁA | keep ## | Feast or liturgical day. |
| 829 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 833 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 837 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 841 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 845 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 849 | H2 | 34 TYDZIEŃ ZWYKŁY | keep ## | Feast or liturgical day. |
| 853 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 857 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 861 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 865 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 873 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |

#### `content/04-msze-czasu/08-uroczystosci-ruchome.md` (25 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Uroczystości ruchome w okresie zwykłym | keep # | File title — sole H1 per convention. |
| 3 | H2 | NAJŚWIĘTSZEJ TRÓJCY | keep ## | Feast or liturgical day. |
| 7 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 11 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 17 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 21 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 25 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 29 | H2 | NAJŚWIĘTSZEGO CIAŁA I KRWI CHRYSTUSA | keep ## | Feast or liturgical day. |
| 33 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 37 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 45 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 49 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 53 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 57 | H2 | NAJŚWIĘTSZEGO SERCA PANA JEZUSA | keep ## | Feast or liturgical day. |
| 61 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 65 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 71 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 75 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 79 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 83 | H2 | JEZUSA CHRYSTUSA, KRÓLA WSZECHŚWIATA | keep ## | Feast or liturgical day. |
| 87 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 91 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 99 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 103 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 107 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |

### `05-ordo-missae/`

#### `content/05-ordo-missae/00-index.md` (1 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Obrzędy Mszy świętej | keep # | File title — sole H1 per convention. |

#### `content/05-ordo-missae/01-obrzedy-wstepne-i-slowo.md` (8 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Ordo Missae — obrzędy wstępne i Liturgia słowa | keep # | File title — sole H1 per convention. |
| 3 | H2 | OBRZĘDY MSZY ŚWIĘTEJ | keep ## | Top-level liturgical division in Ordo. |
| 5 | H3 | OBRZĘDY WSTĘPNE | change to ### | Sub-part under OBRZĘDY MSZY ŚWIĘTEJ. |
| 7 | H4 | WEJŚCIE | change to #### | Individual rite under OBRZĘDY WSTĘPNE. |
| 61 | H4 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 164 | H4 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 187 | H4 | Kolekta | change to #### | Individual rite under OBRZĘDY WSTĘPNE. |
| 191 | H3 | LITURGIA SŁOWA | change to ### | Major part parallel to OBRZĘDY WSTĘPNE. |

#### `content/05-ordo-missae/02-prefacje-czytane.md` (63 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Prefacje czytane | keep # | File title — sole H1 per convention. |
| 61 | H2 | PREFACJA O OBJAWIENIU PAŃSKIM | keep ## | Individual preface title. |
| 75 | H2 | PREFACJA O CHRZCIE PAŃSKIM | keep ## | Individual preface title. |
| 77 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 93 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 151 | H2 | PREFACJA NA 1. NIEDZIELĘ WIELKIEGO POSTU | keep ## | Individual preface title. |
| 165 | H2 | PREFACJA NA 2. NIEDZIELĘ WIELKIEGO POSTU | keep ## | Individual preface title. |
| 179 | H2 | PREFACJA NA 3. NIEDZIELĘ WIELKIEGO POSTU | keep ## | Individual preface title. |
| 193 | H2 | PREFACJA NA 4. NIEDZIELĘ WIELKIEGO POSTU | keep ## | Individual preface title. |
| 207 | H2 | PREFACJA NA 5. NIEDZIELĘ WIELKIEGO POSTU | keep ## | Individual preface title. |
| 248 | H2 | PREFACJA NA NIEDZIELĘ PALMOWĄ | keep ## | Individual preface title. |
| 363 | H2 | PREFACJA O ZESŁANIU DUCHA ŚWIĘTEGO | keep ## | Individual preface title. |
| 446 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 509 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 539 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 555 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 571 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 587 | H2 | PREFACJA O NAJŚWIĘTSZEJ TRÓJCY | keep ## | Individual preface title. |
| 601 | H2 | PREFACJA O OFIAROWANIU PAŃSKIM | keep ## | Individual preface title. |
| 615 | H2 | PREFACJA O ZWIASTOWANIU PAŃSKIM | keep ## | Individual preface title. |
| 629 | H2 | PREFACJA O PRZEMIENIENIU PAŃSKIM | keep ## | Individual preface title. |
| 645 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 675 | H2 | PREFACJA O NAJŚWIĘTSZYM SERCU PANA JEZUSA | keep ## | Individual preface title. |
| 689 | H2 | PREFACJA O JEZUSIE CHRYSTUSIE, KRÓLU WSZECHŚWIATA | keep ## | Individual preface title. |
| 703 | H2 | PREFACJA O KRZYŻU ŚWIĘTYM | keep ## | Individual preface title. |
| 820 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 836 | H2 | PREFACJA O NIEPOKALANYM POCZĘCIU NAJŚWIĘTSZEJ MARYI PANNY | keep ## | Individual preface title. |
| 850 | H2 | PREFACJA O NAJŚWIĘTSZEJ MARYI PANNIE, BOLESNEJ | keep ## | Individual preface title. |
| 864 | H2 | PREFACJA O WNIEBOWZIĘCIU NAJŚWIĘTSZEJ MARYI PANNY | keep ## | Individual preface title. |
| 878 | H2 | PREFACJA O NAJŚWIĘTSZEJ MARYI PANNIE, KRÓLOWEJ POLSKI | keep ## | Individual preface title. |
| 892 | H2 | PREFACJA O ANIOŁACH | keep ## | Individual preface title. |
| 906 | H2 | PREFACJA O ŚW. JANIE CHRZCICIELU | keep ## | Individual preface title. |
| 920 | H2 | PREFACJA O ŚW. JÓZEFIE | keep ## | Individual preface title. |
| 936 | H2 | PREFACJA O ŚWIĘTYCH APOSTOŁACH | keep ## | Individual preface title. |
| 938 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 981 | H2 | PREFACJA O WSZYSTKICH ŚWIĘTYCH | keep ## | Individual preface title. |
| 1022 | H2 | PREFACJA O ŚWIĘTYCH MĘCZENNIKACH | keep ## | Individual preface title. |
| 1038 | H2 | PREFACJA O ŚWIĘTYCH PASTERZACH | keep ## | Individual preface title. |
| 1054 | H2 | PREFACJA O ŚWIĘTYCH DZIEWICACH I ZAKONNIKACH | keep ## | Individual preface title. |
| 1068 | H2 | PREFACJA O ŚW. WOJCIECHU, BISKUPIE I MĘCZENNIKU | keep ## | Individual preface title. |
| 1082 | H2 | PREFACJA O ŚW. STANISŁAWIE, BISKUPIE I MĘCZENNIKU | keep ## | Individual preface title. |
| 1096 | H2 | PREFACJA O ŚW. JADWIDZE ŚLĄŚKIEJ | keep ## | Individual preface title. |
| 1110 | H2 | PREFACJA NA MSZĘ KRZYŻMA | keep ## | Individual preface title. |
| 1165 | H2 | PREFACJA NA ŚLUBY ZAKONNE | keep ## | Individual preface title. |
| 1179 | H2 | PREFACJA NA POŚWIĘCENIE KOŚCIOŁA | keep ## | Individual preface title. |
| 1193 | H2 | PREFACJA NA POŚWIĘCENIE OŁTARZA | keep ## | Individual preface title. |
| 1207 | H2 | PREFACJA O JEDNOŚCI KOŚCIOŁA | keep ## | Individual preface title. |
| 1223 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1281 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1303 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1309 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1316 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1330 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1336 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1343 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1356 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1362 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1377 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1383 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1390 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1403 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1409 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1416 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |

#### `content/05-ordo-missae/03-prefacje-spiewane.md` (239 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Prefacje śpiewane | keep # | File title — sole H1 per convention. |
| 9 | H2 | PREFACJA O OBJAWIENIU PAŃSKIM | keep ## | Individual preface title. |
| 17 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 23 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 30 | H2 | PREFACJA O CHRZCIE PAŃSKIM | keep ## | Individual preface title. |
| 32 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 40 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 46 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 54 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 63 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 69 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 76 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 89 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 95 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 109 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 115 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 129 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 135 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 144 | H2 | PREFACJA NA 1. NIEDZIELĘ WIELKIEGO POSTU | keep ## | Individual preface title. |
| 151 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 157 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 164 | H2 | PREFACJA NA 2. NIEDZIELĘ WIELKIEGO POSTU | keep ## | Individual preface title. |
| 171 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 177 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 186 | H2 | PREFACJA NA 3. NIEDZIELĘ WIELKIEGO POSTU | keep ## | Individual preface title. |
| 194 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 200 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 207 | H2 | PREFACJA NA 4. NIEDZIELĘ WIELKIEGO POSTU | keep ## | Individual preface title. |
| 215 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 221 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 229 | H2 | PREFACJA NA 5. NIEDZIELĘ WIELKIEGO POSTU | keep ## | Individual preface title. |
| 237 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 243 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 259 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 265 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 278 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 284 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 291 | H2 | PREFACJA NA NIEDZIELĘ PALMOWĄ | keep ## | Individual preface title. |
| 298 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 304 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 318 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 324 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 337 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 343 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 358 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 364 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 377 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 383 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 396 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 402 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 416 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 422 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 436 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 442 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 452 | H2 | PREFACJA O ZESŁANIU DUCHA ŚWIĘTEGO | keep ## | Individual preface title. |
| 459 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 465 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 478 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 484 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 497 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 503 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 516 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 522 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 535 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 541 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 556 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 562 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 570 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 578 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 584 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 600 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 606 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 619 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 625 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 639 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 645 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 656 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 665 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 671 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 686 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 692 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 700 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 709 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 715 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 725 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 734 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 740 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 750 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 759 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 765 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 772 | H2 | PREFACJA O NAJŚWIĘTSZEJ TRÓJCY | keep ## | Individual preface title. |
| 780 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 786 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 793 | H2 | PREFACJA O OFIAROWANIU PAŃSKIM | keep ## | Individual preface title. |
| 800 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 806 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 813 | H2 | PREFACJA O ZWIASTOWANIU PAŃSKIM | keep ## | Individual preface title. |
| 820 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 826 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 833 | H2 | PREFACJA O PRZEMIENIENIU PAŃSKIM | keep ## | Individual preface title. |
| 840 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 846 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 854 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 863 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 869 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 886 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 892 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 907 | H2 | PREFACJA O NAJŚWIETSZYM SERCU PANA JEZUSA | keep ## | Individual preface title. |
| 915 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 921 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 930 | H2 | PREFACJA O JEZUSIE CHRYSTUSIE, KRÓLU WSZECHŚWIATA | keep ## | Individual preface title. |
| 938 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 944 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 955 | H2 | PREFACJA O KRZYŻU ŚWIĘTYM | keep ## | Individual preface title. |
| 963 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 969 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 983 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 989 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1004 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1010 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1022 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1028 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1044 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1050 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1065 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1071 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1084 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1090 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1106 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1112 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1124 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1130 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1136 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1142 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1151 | H2 | PREFACJA O NIEPOKALANYM POCZĘCIU NAJŚWIĘTSZEJ MARYI PANNY | keep ## | Individual preface title. |
| 1159 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1165 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1172 | H2 | PREFACJA O NAJŚWIĘTSZEJ MARYI PANNIE, BOLESNEJ | keep ## | Individual preface title. |
| 1177 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1183 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1189 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1197 | H2 | PREFACJA O WNIEBOWZIĘCIU NAJŚWIĘTSZEJ MARYI PANNY | keep ## | Individual preface title. |
| 1205 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1211 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1218 | H2 | PREFACJA O NAJŚWIĘTSZEJ ARYI PANNIE KRÓLOWEJ POLSKI | keep ## | Individual preface title. |
| 1226 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1232 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1239 | H2 | PREFACJA O ANIOŁACH | keep ## | Individual preface title. |
| 1246 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1252 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1259 | H2 | PREFACJA O ŚW. JANIE CHRZCICIELU | keep ## | Individual preface title. |
| 1266 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1272 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1279 | H2 | PREFACJA O ŚW. JÓZEFIE | keep ## | Individual preface title. |
| 1287 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1293 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1302 | H2 | PREFACJA O ŚWIĘTYCH APOSTOŁACH | keep ## | Individual preface title. |
| 1304 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1314 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1320 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1335 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1341 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1354 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1360 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1367 | H2 | PREFACJA O WSZYSTKICH ŚWIĘTYCH | keep ## | Individual preface title. |
| 1374 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1380 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1394 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1400 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1415 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1421 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1430 | H2 | PREFACJA O ŚWIĘTYCH MĘCZENNIKACH | keep ## | Individual preface title. |
| 1437 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1443 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1450 | H2 | PREFACJA O ŚWIĘTYCH PASTERZACH | keep ## | Individual preface title. |
| 1457 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1463 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1474 | H2 | PREFACJA O ŚWIĘTYCH DZIEWICACH I ZAKONNIKACH | keep ## | Individual preface title. |
| 1482 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1488 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1496 | H2 | PREFACJA O ŚW. WOJCIECHU, BISKUPIE I MĘCZENNIKU | keep ## | Individual preface title. |
| 1504 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1510 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1517 | H2 | PREFACJA O ŚW. STANISŁAWIE, BISKUPIE I MĘCZENNIKU | keep ## | Individual preface title. |
| 1525 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1531 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1538 | H2 | PREFACJA O ŚW. JADWIDZE ŚLĄŚKIEJ | keep ## | Individual preface title. |
| 1543 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1549 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1555 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1564 | H2 | PREFACJA NA MSZĘ KRZYŻMA | keep ## | Individual preface title. |
| 1572 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1578 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1591 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1597 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1612 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1618 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1634 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1640 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1649 | H2 | PREFACJA NA ŚLUBY ZAKONNE | keep ## | Individual preface title. |
| 1657 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1663 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1672 | H2 | PREFACJA NA POŚWIĘCENIE KOŚCIOŁA | keep ## | Individual preface title. |
| 1679 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1685 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1693 | H2 | PREFACJA NA POŚWIĘCENIE OŁTARZA | keep ## | Individual preface title. |
| 1700 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1706 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1717 | H2 | PREFACJA O JEDNOŚCI KOŚCIOŁA | keep ## | Individual preface title. |
| 1724 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1730 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1740 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1748 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1754 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1767 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1773 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1786 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1792 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1805 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1811 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1820 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1828 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1834 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1842 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1848 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1857 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1863 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1873 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1879 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1886 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1895 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1901 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1913 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1919 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1930 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1936 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1947 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1953 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 1976 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |

#### `content/05-ordo-missae/04-modlitwy-eucharystyczne.md` (68 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Modlitwy eucharystyczne (I–V, pojednanie, dzieci) | keep # | File title — sole H1 per convention. |
| 12 | H3 | WSPOMNIENIE ŻYJĄCYCH | change to ### | Canon subsection under prayer H1. |
| 20 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 30 | H3 | WSPOMNIENIE ŚWIĘTYCH | change to ### | Canon subsection under prayer H1. |
| 37 | H3 | WSPOMNIENIE TAJEMNICY DNIA W NIEDZIELE | change to ### | Canon subsection under prayer H1. |
| 43 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 49 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 60 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 72 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 82 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 110 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 117 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 127 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 137 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 141 | H3 | WSPOMNIENIE ZMARŁYCH | change to ### | Canon subsection under prayer H1. |
| 152 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 168 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 184 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 190 | H3 | WSPOMNIENIE TAJEMNICY DNIA W NIEDZIELE | change to ### | Canon subsection under prayer H1. |
| 199 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 227 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 234 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 244 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 254 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 260 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 266 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 280 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 286 | H3 | WSPOMNIENIE TAJEMNICY DNIA W NIEDZIELE | change to ### | Canon subsection under prayer H1. |
| 295 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 319 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 326 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 336 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 347 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 353 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 359 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 371 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 386 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 412 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 419 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 429 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 438 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 446 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 466 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 482 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 498 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 514 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 533 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 540 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 550 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 556 | H3 | MODLITWA WSTAWIENNICZA ZA KOŚCIÓŁ | change to ### | Canon subsection under prayer H1. |
| 573 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 581 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 597 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 614 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 631 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 641 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 652 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 664 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 678 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 702 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 709 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 717 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 736 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 752 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 839 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 861 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 873 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 894 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |

#### `content/05-ordo-missae/05-obrzedy-komunii-i-zakonczenia.md` (15 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Obrzędy Komunii świętej i zakończenia Mszy | keep # | File title — sole H1 per convention. |
| 3 | H2 | OBRZĘDY KOMUNII | keep ## | Major Ordo liturgical part. |
| 9 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 20 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 29 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 36 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 49 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 57 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 66 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 73 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 80 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 88 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 117 | H2 | OBRZĘDY ZAKOŃCZENIA | keep ## | Major Ordo liturgical part. |
| 122 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 128 | H3 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |

#### `content/05-ordo-missae/06-msza-bez-ludu.md` (5 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Msza święta bez udziału ludu | keep # | File title — sole H1 per convention. |
| 3 | H2 | OBRZĘDY WSTĘPNE | keep ## | Major Ordo liturgical part. |
| 22 | H2 | LITURGIA SŁOWA | keep ## | Major Ordo liturgical part. |
| 30 | H2 | LITURGIA EUCHARYSTYCZNA | keep ## | Major Ordo liturgical part. |
| 42 | H2 | OBRZĘDY ZAKOŃCZENIA | keep ## | Major Ordo liturgical part. |

#### `content/05-ordo-missae/07-uroczyste-blogoslawienstwa.md` (12 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Uroczyste błogosławieństwa i modlitwy nad ludem | keep # | File title — sole H1 per convention. |
| 5 | H2 | I. NA OKRESY ROKU KOŚCIELNEGO | change to ## | Roman division (I., II., III.). |
| 7 | H3 | 1. W ADWENCIE | change to ### | Numbered blessing under Roman ## division. |
| 71 | H4 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 73 | H3 | 7. W OKRESIE WIELKANOCNYM | change to ### | Numbered blessing under Roman ## division. |
| 150 | H2 | II. W LITURGINCZYCH DNIACH ŚWIĘTYCH | change to ## | Roman division (I., II., III.). |
| 152 | H3 | 15. O NAJŚWIĘTSZEJ MARYI PANNIE | change to ### | Numbered blessing under Roman ## division. |
| 255 | H2 | III. INNE BŁOGOSŁAWIEŃSTWA | change to ## | Roman division (I., II., III.). |
| 257 | H3 | 25. NA POŚWIĘCENIE KOŚCIOŁA | change to ### | Numbered blessing under Roman ## division. |
| 303 | H4 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 313 | H4 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |
| 320 | H4 | Łacina | keep ###/#### | Latin parallel text block within Ordo rite. |

### `06-sanctorum/`

#### `content/06-sanctorum/00-index.md` (1 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Msze własne o świętych | keep # | File title — sole H1 per convention. |

#### `content/06-sanctorum/01-styczen.md` (41 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Proprium sanctorum — styczeń | keep # | File title — sole H1 per convention. |
| 3 | H2 | STYCZEŃ | keep ## | Feast or liturgical day. |
| 5 | H2 | 2 stycznia ŚWIĘTYCH BAZYLEGO WIELKIEGO I GRZEGORZA Z NAZJANU, BISKUPÓW… | keep ## | Feast or liturgical day. |
| 9 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 13 | H2 | 7 stycznia ŚW. RAJMUNDA Z PENYAFORT, KAPŁANA | keep ## | Feast or liturgical day. |
| 17 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 21 | H2 | 13 stycznia ŚW. HILAREGO, BISKUPA I DOKTORA KOŚCIOŁA | keep ## | Feast or liturgical day. |
| 25 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 29 | H2 | 17 stycznia ŚW. ANTONIEGO, OPATA | keep ## | Feast or liturgical day. |
| 33 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 37 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 41 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 45 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 49 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 53 | H2 | 20 stycznia ŚW. FABIANA, PAPIEŻA I MĘCZENNIKA | keep ## | Feast or liturgical day. |
| 57 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 63 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 67 | H2 | 21 stycznia ŚW. AGNIESZKI, DZIEWICY I MĘCZENNICY | keep ## | Feast or liturgical day. |
| 71 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 75 | H2 | 22 stycznia ŚW. WINCENTEGO, DIAKONA I MĘCZENNIKA | keep ## | Feast or liturgical day. |
| 79 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 83 | H2 | 24 stycznia ŚW. FRANCISZKA SALEZEGO, BISKUPA I DOKTORA KOŚCIOŁA | keep ## | Feast or liturgical day. |
| 87 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 91 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 95 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 99 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 103 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 107 | H2 | 25 stycznia NAWRÓCENIE ŚW. PAWŁA APOSTOŁA | keep ## | Feast or liturgical day. |
| 111 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 115 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 119 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 127 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 131 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 135 | H2 | 26 stycznia ŚWIĘTYCH BISKUPÓW TYMOTEUSZA I TYTUSA | keep ## | Feast or liturgical day. |
| 139 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 143 | H2 | 27 stycznia ŚW. ANIELI MERICI, DZIEWICY | keep ## | Feast or liturgical day. |
| 147 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 151 | H2 | 28 stycznia ŚW. TOMASZA Z AKWINU, KAPŁANA I DOKTORA KOŚCIOŁA | keep ## | Feast or liturgical day. |
| 155 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 159 | H2 | 31 stycznia ŚW. JANA BOSKO, KAPŁANA | keep ## | Feast or liturgical day. |
| 163 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |

#### `content/06-sanctorum/02-luty.md` (40 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Proprium sanctorum — luty | keep # | File title — sole H1 per convention. |
| 3 | H2 | LUTY | keep ## | Feast or liturgical day. |
| 5 | H2 | 2 lutego OFIAROWANIE PAŃSKIE | keep ## | Feast or liturgical day. |
| 52 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 56 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 60 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 64 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 68 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 72 | H2 | 3 lutego ŚW. BŁAŻEJA, BISKUPA I MĘCZENNIKA | keep ## | Feast or liturgical day. |
| 76 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 82 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 86 | H2 | 5 lutego ŚW. AGATY, DZIEWICY I MĘCZENNICY | keep ## | Feast or liturgical day. |
| 90 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 94 | H2 | 6 lutego ŚWIĘTYCH MĘCZENNIKÓW PAWŁA MIKI I TOWARZYSZY | keep ## | Feast or liturgical day. |
| 98 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 102 | H2 | 8 lutego ŚW. HIERONIMA EMILIANIEGO, ZAKONNIKA | keep ## | Feast or liturgical day. |
| 106 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 110 | H2 | 10 lutego ŚW. SCHOLASTYKI, DZIEWICY | keep ## | Feast or liturgical day. |
| 114 | H2 | 10 lutego 547 roku i została pochowana na Monte Cassino. Benedyktynki … | keep ## | Feast or liturgical day. |
| 118 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 122 | H2 | 11 lutego NAJŚWIĘTSZEJ MARYI PANNY Z LOURDES | keep ## | Feast or liturgical day. |
| 130 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 134 | H2 | 14 lutego ŚWIĘTYCH CYRYLA, MNICHA, I METODEGO BISKUPA, PATRONÓW EUROPY | keep ## | Feast or liturgical day. |
| 138 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 146 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 150 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 154 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 158 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 162 | H2 | 17 lutego ŚWIĘTYCH SIEDMIU ZAŁOŻYCIELI ZAKONU SERWITÓW | keep ## | Feast or liturgical day. |
| 166 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 170 | H2 | 21 lutego ŚW. PIOTRA DAMIANA, BISKUPA I DOKTORA KOŚCIOŁA | keep ## | Feast or liturgical day. |
| 174 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 178 | H2 | 22 lutego KATEDRY ŚW. PIOTRA APOSTOŁA | keep ## | Feast or liturgical day. |
| 182 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 188 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 192 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 198 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 202 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 206 | H2 | 23 lutego ŚW. POLIKARPA, BISKUPA I MĘCZENNIKA | keep ## | Feast or liturgical day. |
| 210 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |

#### `content/06-sanctorum/03-marzec.md` (41 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Proprium sanctorum — marzec | keep # | File title — sole H1 per convention. |
| 3 | H2 | MARZEC | keep ## | Feast or liturgical day. |
| 5 | H2 | 4 marca ŚW. KAZIMIERZA, KRÓLEWICZA | keep ## | Feast or liturgical day. |
| 9 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 15 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 19 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 23 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 27 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 31 | H2 | 7 marca ŚWIĘTYCH MĘCZENNIC, PERPETUY I FELICYTY | keep ## | Feast or liturgical day. |
| 35 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 39 | H2 | 8 marca ŚW. JANA BOŻEGO, ZAKONNIKA | keep ## | Feast or liturgical day. |
| 43 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 47 | H2 | 9 marca ŚW. FRANCISZKI RZYMIANKI, ZAKONNICY | keep ## | Feast or liturgical day. |
| 51 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 55 | H2 | 15 marca | keep ## | Feast or liturgical day. |
| 63 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 67 | H2 | 17 marca ŚW. PATRYKA, BISKUPA | keep ## | Feast or liturgical day. |
| 71 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 75 | H2 | 18 marca ŚW. CYRYLA JEROZOLIMSKIEGO, BISKUPA I DOKTORA KOŚCIOŁA | keep ## | Feast or liturgical day. |
| 79 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 83 | H2 | 19 marca ŚW. JÓZEFA, OBLUBIEŃCA NAJŚWIĘTSZEJ MARYI PANNY | keep ## | Feast or liturgical day. |
| 87 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 93 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 97 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 101 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 105 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 109 | H2 | 23 marca ŚW. TURYBIUSZA Z MONGROVEJO, BISKUPA | keep ## | Feast or liturgical day. |
| 113 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 117 | H2 | 25 marca ZWIASTOWANIE PAŃSKIE | keep ## | Feast or liturgical day. |
| 121 | H2 | 25 marca już w VI wieku. W Kościele Zachodnim wprowadzono je dopiero w… | keep ## | Feast or liturgical day. |
| 123 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 129 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 137 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 141 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 148 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 152 | H2 | 26 marca | keep ## | Feast or liturgical day. |
| 156 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 160 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 164 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 168 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 174 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |

#### `content/06-sanctorum/04-kwiecien.md` (39 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Proprium sanctorum — kwiecień | keep # | File title — sole H1 per convention. |
| 3 | H2 | KWIECIEŃ | keep ## | Feast or liturgical day. |
| 5 | H2 | 2 kwietnia ŚW. FRANCISZKA Z PAULI, PUSTELNIKA | keep ## | Feast or liturgical day. |
| 9 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 13 | H2 | 4 kwietnia ŚW. IZYDORA, BISKUPA I DOKTORA KOŚCIOŁA | keep ## | Feast or liturgical day. |
| 17 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 21 | H2 | 5 kwietnia ŚW. WINCENTEGO FERRERIUSZA, KAPŁANA | keep ## | Feast or liturgical day. |
| 25 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 29 | H2 | 7 kwietnia ŚW. JANA CHRZCICIELA DE LA SALLE, KAPŁANA | keep ## | Feast or liturgical day. |
| 33 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 37 | H2 | 13 kwietnia ŚW. MARCINA I, PAPIEŻA I MĘCZENNIKA | keep ## | Feast or liturgical day. |
| 41 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 45 | H2 | 21 kwietnia ŚW. ANZELMA, BISKUPA I DOKTORA KOŚCIOŁA | keep ## | Feast or liturgical day. |
| 49 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 53 | H2 | 23 kwietnia ŚW. WOJCIECHA, BISKUPA I MĘCZENNIKA, | keep ## | Feast or liturgical day. |
| 57 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 65 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 71 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 75 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 82 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 86 | H2 | 24 kwietnia ŚW. FIDELISA Z SIGMARINGEN, KAPŁANA I MĘCZENNIKA | keep ## | Feast or liturgical day. |
| 90 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 96 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 100 | H2 | 25 kwietnia ŚW. MARKA EWANGELISTY | keep ## | Feast or liturgical day. |
| 104 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 114 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 118 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 124 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 131 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 135 | H2 | 28 kwietnia ŚW. PIOTRA CHANELA, KAPŁANA I MĘCZENNIKA | keep ## | Feast or liturgical day. |
| 139 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 143 | H2 | 29 kwietnia ŚW. KATARZYNY SIENEŃSKIEJ, DZIEWICY I DOKTORA KOŚCIOŁA | keep ## | Feast or liturgical day. |
| 149 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 153 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 157 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 161 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 167 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 171 | H2 | 30 kwietnia ŚW. PIUSA V, PAPIEŻA | keep ## | Feast or liturgical day. |
| 175 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |

#### `content/06-sanctorum/05-maj.md` (82 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Proprium sanctorum — maj | keep # | File title — sole H1 per convention. |
| 3 | H2 | MAJ | keep ## | Feast or liturgical day. |
| 7 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 14 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 18 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 22 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 29 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 33 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 41 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 45 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 49 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 54 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 58 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 64 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 70 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 74 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 81 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 85 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 93 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 99 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 103 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 108 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 112 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 116 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 122 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 126 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 130 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 137 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 141 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 146 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 150 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 154 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 161 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 165 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 171 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 177 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 181 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 188 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 199 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 203 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 207 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 215 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 219 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 223 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 231 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 235 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 242 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 246 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 250 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 257 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 261 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 265 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 269 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 277 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 281 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 285 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 290 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 294 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 299 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 303 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 307 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 313 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 317 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 321 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 325 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 329 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 336 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 340 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 344 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 352 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 356 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 360 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 364 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 372 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 380 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 384 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 390 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 395 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 406 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 410 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 416 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 428 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |

#### `content/06-sanctorum/06-czerwiec.md` (99 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Proprium sanctorum — czerwiec | keep # | File title — sole H1 per convention. |
| 3 | H2 | CZERWIEC | keep ## | Feast or liturgical day. |
| 7 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 14 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 18 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 22 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 29 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 33 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 37 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 42 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 46 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 50 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 58 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 62 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 67 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 71 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 75 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 81 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 85 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 89 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 93 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 97 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 105 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 109 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 113 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 118 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 122 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 129 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 133 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 137 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 144 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 148 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 152 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 159 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 163 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 167 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 173 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 177 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 181 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 185 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 189 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 193 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 197 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 201 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 205 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 209 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 213 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 217 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 221 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 229 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 233 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 237 | H2 | MSZA W WIGILIĘ | keep ## | Feast or liturgical day. |
| 241 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 247 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 253 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 257 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 261 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 265 | H2 | MSZA W DZIEŃ | keep ## | Feast or liturgical day. |
| 267 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 273 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 279 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 283 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 287 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 291 | H2 | ŚWIĘTOGÓRSKIEJ Z GOSTYNIA | keep ## | Feast or liturgical day. |
| 295 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 303 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 307 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 311 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 316 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 320 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 324 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 328 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 334 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 342 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 346 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 351 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 355 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 359 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 363 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 367 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 373 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 377 | H2 | MSZA W WIGILIĘ | keep ## | Feast or liturgical day. |
| 381 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 387 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 393 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 397 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 401 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 405 | H2 | MSZA W DZIEŃ | keep ## | Feast or liturgical day. |
| 407 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 413 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 419 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 423 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 427 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 435 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 439 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 446 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 450 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 454 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 462 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |

#### `content/06-sanctorum/07-lipiec.md` (102 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Proprium sanctorum — lipiec | keep # | File title — sole H1 per convention. |
| 3 | H2 | LIPIEC | keep ## | Feast or liturgical day. |
| 7 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 11 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 17 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 21 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 27 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 34 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 38 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 44 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 48 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 52 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 56 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 60 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 64 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 68 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 72 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 76 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 80 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 84 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 88 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 92 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 98 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 102 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 106 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 110 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 114 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 122 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 126 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 130 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 137 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 141 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 148 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 152 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 156 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 161 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 165 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 169 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 173 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 177 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 181 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 185 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 189 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 193 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 197 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 201 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 205 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 209 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 215 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 219 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 226 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 230 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 234 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 242 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 246 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 253 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 257 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 261 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 266 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 270 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 274 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 278 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 282 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 286 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 290 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 294 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 298 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 305 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 309 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 313 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 318 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 322 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 328 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 332 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 336 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 340 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 344 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 348 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 352 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 356 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 360 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 364 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 368 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 374 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 378 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 382 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 386 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 390 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 394 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 398 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 402 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 406 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 410 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 414 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 418 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 422 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 426 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 430 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 434 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 438 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 442 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 446 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |

#### `content/06-sanctorum/08-sierpien.md` (128 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Proprium sanctorum — sierpień | keep # | File title — sole H1 per convention. |
| 3 | H2 | SIERPIEŃ | keep ## | Feast or liturgical day. |
| 5 | H2 | 1 sierpnia ŚW. ALFONSA MARII LIGUORIEGO, BISKUPA I DOKTORA KOŚCIOŁA | keep ## | Feast or liturgical day. |
| 9 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 13 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 17 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 21 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 25 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 29 | H2 | 2 sierpnia ŚW. EUZEBIUSZA Z VERCELLI, BISKUPA | keep ## | Feast or liturgical day. |
| 33 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 37 | H2 | 4 sierpnia ŚW. JANA MARII VIANNEYA, KAPŁANA | keep ## | Feast or liturgical day. |
| 41 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 45 | H2 | 5 sierpnia ROCZNICA POŚWIĘCENIA RZYMSKIEJ BAZYLIKI NAJŚWIĘTSZEJ MARYI … | keep ## | Feast or liturgical day. |
| 53 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 57 | H2 | 6 sierpnia PRZEMIENIENIE PAŃSKIE | keep ## | Feast or liturgical day. |
| 61 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 67 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 71 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 75 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 81 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 85 | H2 | 7 sierpnia ŚWIĘTYCH MĘCZENNIKÓW SYKSTUSA II, PAPIEŻA, I TOWARZYSZY | keep ## | Feast or liturgical day. |
| 89 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 95 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 99 | H2 | 8 sierpnia ŚW. DOMINIKA, KAPŁANA | keep ## | Feast or liturgical day. |
| 103 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 107 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 111 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 115 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 119 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 123 | H2 | 10 sierpnia ŚW. WAWRZYŃCA, DIAKONA I MĘCZENNIKA | keep ## | Feast or liturgical day. |
| 127 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 133 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 137 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 141 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 145 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 149 | H2 | 11 sierpnia ŚW. KLARY, DZIEWICY | keep ## | Feast or liturgical day. |
| 153 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 159 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 164 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 168 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 174 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 180 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 184 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 188 | H2 | 13 sierpnia | keep ## | Feast or liturgical day. |
| 192 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 198 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 202 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 206 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 212 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 216 | H2 | 14 sierpnia W diecezji gdańskiej: 18 sierpnia ŚW. MAKSYMILIANA MARII K… | keep ## | Feast or liturgical day. |
| 220 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 224 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 230 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 234 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 238 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 242 | H2 | 15 sierpnia WNIEBOWZIĘCIE NAJŚWIĘTSZEJ MARYI PANNY | keep ## | Feast or liturgical day. |
| 246 | H2 | MSZA W WIGILIĘ | keep ## | Feast or liturgical day. |
| 250 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 256 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 262 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 266 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 270 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 274 | H2 | MSZA W DZIEŃ | keep ## | Feast or liturgical day. |
| 276 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 282 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 290 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 294 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 298 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 302 | H2 | 15 sierpnia | keep ## | Feast or liturgical day. |
| 306 | H2 | 16 sierpnia ŚW. STEFANA WĘGIERSKIEGO | keep ## | Feast or liturgical day. |
| 310 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 314 | H2 | 17 sierpnia ŚW. JACKA, KAPŁANA | keep ## | Feast or liturgical day. |
| 318 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 322 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 326 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 330 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 334 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 338 | H2 | 19 sierpnia ŚW. JANA EUDESA, KAPŁANA | keep ## | Feast or liturgical day. |
| 342 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 346 | H2 | 20 sierpnia ŚW. BERNARDA, OPATA I DOKTORA KOŚCIOŁA | keep ## | Feast or liturgical day. |
| 350 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 354 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 358 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 362 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 366 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 370 | H2 | 21 sierpnia ŚW. PIUSA X, PAPIEŻA | keep ## | Feast or liturgical day. |
| 374 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 378 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 382 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 386 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 390 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 394 | H2 | 22 sierpnia NAJŚWIĘTSZEJ MARYI PANNY, KRÓLOWEJ | keep ## | Feast or liturgical day. |
| 398 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 402 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 406 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 410 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 414 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 418 | H2 | 23 sierpnia ŚW. RÓŻY Z LIMY, DZIEWICY | keep ## | Feast or liturgical day. |
| 422 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 426 | H2 | 24 sierpnia ŚW. BARTŁOMIEJA APOSTOŁA | keep ## | Feast or liturgical day. |
| 430 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 436 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 440 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 444 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 448 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 452 | H2 | 25 sierpnia ŚW. LUDWIKA | keep ## | Feast or liturgical day. |
| 456 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 466 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 470 | H2 | 26 sierpnia NAJŚWIĘTSZEJ MARYI PANNY CZĘSTOCHOWSKIEJ | keep ## | Feast or liturgical day. |
| 474 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 482 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 488 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 492 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 499 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 503 | H2 | 27 sierpnia ŚW. MONIKI | keep ## | Feast or liturgical day. |
| 507 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 511 | H2 | 28 sierpnia ŚW. AUGUSTYNA, BISKUPA I DOKTORA KOŚCIOŁA | keep ## | Feast or liturgical day. |
| 515 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 519 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 523 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 527 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 531 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 535 | H2 | 29 sierpnia MĘCZEŃSTWO ŚW. JANA CHRZCICIELA | keep ## | Feast or liturgical day. |
| 539 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 543 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 547 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 551 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 555 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |

#### `content/06-sanctorum/09-wrzesien.md` (95 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Proprium sanctorum — wrzesień | keep # | File title — sole H1 per convention. |
| 3 | H2 | WRZESIEŃ | keep ## | Feast or liturgical day. |
| 7 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 14 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 18 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 22 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 29 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 33 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 37 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 41 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 45 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 49 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 53 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 57 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 61 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 65 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 69 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 73 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 77 | H2 | MSZA WOTYWNA O NAJŚWIĘTSZEJ MARYI PANNIE GIETRZWAŁDZKIEJ | keep ## | Feast or liturgical day. |
| 79 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 83 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 87 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 91 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 95 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 99 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 103 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 111 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 115 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 119 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 123 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 127 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 131 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 135 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 139 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 143 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 147 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 151 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 157 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 161 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 165 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 169 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 173 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 177 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 181 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 185 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 189 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 193 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 197 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 201 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 205 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 213 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 217 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 221 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 225 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 229 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 233 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 237 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 241 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 245 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 249 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 253 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 261 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 265 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 269 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 273 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 277 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 284 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 288 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 292 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 300 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 304 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 308 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 312 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 316 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 320 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 324 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 328 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 332 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 336 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 340 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 344 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 348 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 352 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 356 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 364 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 368 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 374 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 378 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 382 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 386 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 390 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 394 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 398 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 402 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 406 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |

#### `content/06-sanctorum/10-pazdziernik.md` (81 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Proprium sanctorum — październik | keep # | File title — sole H1 per convention. |
| 3 | H2 | PAŹDZIERNIK | keep ## | Feast or liturgical day. |
| 7 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 11 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 15 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 19 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 23 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 27 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 31 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 35 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 39 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 43 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 47 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 51 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 55 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 59 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 63 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 67 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 71 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 75 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 79 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 83 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 87 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 91 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 95 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 103 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 107 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 111 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 115 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 119 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 123 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 127 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 131 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 135 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 143 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 147 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 151 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 155 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 159 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 163 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 167 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 171 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 175 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 179 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 183 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 187 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 191 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 195 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 201 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 205 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 209 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 213 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 217 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 221 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 227 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 231 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 237 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 241 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 245 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 249 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 253 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 257 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 261 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 265 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 269 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 276 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 280 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 284 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 291 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 295 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 302 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 306 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 310 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 317 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 321 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 325 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 329 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 335 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 339 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 343 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 347 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |

#### `content/06-sanctorum/11-listopad.md` (97 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Proprium sanctorum — listopad | keep # | File title — sole H1 per convention. |
| 3 | H2 | LISTOPAD | keep ## | Feast or liturgical day. |
| 5 | H2 | 1 listopada WSZYSTKICH ŚWIĘTYCH | keep ## | Feast or liturgical day. |
| 9 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 15 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 21 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 25 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 29 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 33 | H2 | 2 listopada | keep ## | Feast or liturgical day. |
| 35 | H2 | WSPOMNIENIE WSZYSTKICH WIERNYCH ZMARŁYCH | keep ## | Feast or liturgical day. |
| 39 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 43 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 47 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 51 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 55 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 59 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 63 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 67 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 71 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 75 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 79 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 83 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 87 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 91 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 95 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 99 | H2 | 3 listopada ŚW. MARCINA DE PORRES, ZAKONNIKA | keep ## | Feast or liturgical day. |
| 103 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 107 | H2 | 4 listopada ŚW. KAROLA BOROMOEUSZA, BISKUPA | keep ## | Feast or liturgical day. |
| 111 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 115 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 119 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 123 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 127 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 131 | H2 | 9 listopada ROCZNICA POŚWIĘCENIA BAZYLIKI LATERAŃSKIEJ | keep ## | Feast or liturgical day. |
| 135 | H2 | 10 listopada ŚW. LEONA WIELKIEGO, PAPIEŻA I DOKTORA KOŚCIOŁA | keep ## | Feast or liturgical day. |
| 139 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 143 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 147 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 151 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 155 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 159 | H2 | 11 listopada ŚW. MARCINA Z TOURS, BISKUPA | keep ## | Feast or liturgical day. |
| 163 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 167 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 171 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 175 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 179 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 183 | H2 | 12 listopada ŚW. JOZAFATA, BISKUPA I MĘCZENNIKA | keep ## | Feast or liturgical day. |
| 187 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 191 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 195 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 199 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 203 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 207 | H2 | 13 listopada | keep ## | Feast or liturgical day. |
| 211 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 215 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 219 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 223 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 227 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 231 | H2 | 15 listopada ŚW. ALBERTA WIELKIEGO, BISKUPA I DOKTORA KOŚCIOŁA | keep ## | Feast or liturgical day. |
| 235 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 239 | H2 | 16 listopada ŚW. MAŁGORZATY SZKOCKIEJ | keep ## | Feast or liturgical day. |
| 243 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 249 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 255 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 263 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 267 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 271 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 277 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 281 | H2 | 17 listopada ŚW. ELŻBIETY WĘGIERSKIEJ | keep ## | Feast or liturgical day. |
| 285 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 289 | H2 | 18 listopada ROCZNICA POŚWIĘCENIA RZYMSKICH BAZYLIK ŚWIĘTYCH APOSTOŁÓW… | keep ## | Feast or liturgical day. |
| 293 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 297 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 301 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 309 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 313 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 317 | H2 | 19 listopada BŁ. SALOMEI, DZIEWICY | keep ## | Feast or liturgical day. |
| 321 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 326 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 330 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 334 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 341 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 345 | H2 | 20 listopada BŁ. RAFAŁA KALINOWSKIEGO, KAPŁANA | keep ## | Feast or liturgical day. |
| 353 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 357 | H2 | 21 listopada OFIAROWANIE NAJŚWIĘTSZEJ MARYI PANNY | keep ## | Feast or liturgical day. |
| 361 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 365 | H2 | 22 listopada ŚW. CECYLII, DZIEWICY I MĘCZENNICY | keep ## | Feast or liturgical day. |
| 369 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 373 | H2 | 23 listopada ŚW. KLEMENSA I, PAPIEŻA I MĘCZENNIKA | keep ## | Feast or liturgical day. |
| 377 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 383 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 387 | H2 | 30 listopada ŚW. ANDRZEJA APOSTOŁA | keep ## | Feast or liturgical day. |
| 391 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 395 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 399 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 403 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 407 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |

#### `content/06-sanctorum/12-grudzien.md` (61 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Proprium sanctorum — grudzień | keep # | File title — sole H1 per convention. |
| 3 | H2 | GRUDZIEŃ | keep ## | Feast or liturgical day. |
| 5 | H2 | 3 grudnia ŚW. FRANCISZKA KSAWEREGO, KAPŁANA | keep ## | Feast or liturgical day. |
| 9 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 13 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 17 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 21 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 25 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 29 | H2 | 4 grudnia ŚW. JANA DAMASCEŃSKIEGO, KAPŁANA I DOKTORA KOŚCIOŁA | keep ## | Feast or liturgical day. |
| 33 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 39 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 43 | H2 | 6 grudnia ŚW. MIKOŁAJA, BISKUPA | keep ## | Feast or liturgical day. |
| 47 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 51 | H2 | 7 grudnia ŚW. AMBROŻEGO, BISKUPA I DOKTORA KOŚCIOŁA | keep ## | Feast or liturgical day. |
| 55 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 59 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 63 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 67 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 71 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 75 | H2 | 8 grudnia NIEPOKALANE POCZĘCIE NAJŚWIĘTSZEJ MARYI PANNY | keep ## | Feast or liturgical day. |
| 81 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 87 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 93 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 97 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 101 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 105 | H2 | 11 grudnia ŚW. DAMAZEGO I, PAPIEŻA | keep ## | Feast or liturgical day. |
| 109 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 113 | H2 | 12 grudnia ŚW. JOANNY FRANCISZKI DE CHANTAL, ZAKONNICY | keep ## | Feast or liturgical day. |
| 117 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 121 | H2 | 13 grudnia ŚW. ŁUCJI, DZIEWICY I MĘCZENNICY | keep ## | Feast or liturgical day. |
| 125 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 129 | H2 | 14 grudnia ŚW. JANA OD KRZYŻA, KAPŁANA I DOKTORA KOŚCIOŁA | keep ## | Feast or liturgical day. |
| 133 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 137 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 141 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 145 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 151 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 155 | H2 | 21 grudnia ŚW. PIOTRA KANIZJUSZA, KAPŁANA I DOKTORA KOŚCIOŁA | keep ## | Feast or liturgical day. |
| 159 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 163 | H2 | 26 grudnia ŚW. SZCZEPANA, PIERWSZEGO MĘCZENNIKA | keep ## | Feast or liturgical day. |
| 167 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 171 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 175 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 179 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 183 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 187 | H2 | 27 grudnia ŚW. JANA, APOSTOŁA I EWANGELISTY | keep ## | Feast or liturgical day. |
| 191 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 199 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 203 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 207 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 211 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 215 | H2 | 28 grudnia ŚWIĘTYCH MŁODZIANKÓW, MĘCZENNIKÓW | keep ## | Feast or liturgical day. |
| 219 | H3 | Antyfona na wejście | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 225 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 229 | H3 | Modlitwa nad darami | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 233 | H3 | Antyfona na Komunię | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 237 | H3 | Modlitwa po Komunii | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 241 | H2 | 29 grudnia ŚW. TOMASZA BECKETA, BISKUPA I MĘCZENNIKA | keep ## | Feast or liturgical day. |
| 245 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |
| 249 | H2 | 31 grudnia ŚW. SYLWESTRA I, PAPIEŻA | keep ## | Feast or liturgical day. |
| 253 | H3 | Kolekta | keep ### | Mass part (Antyfona, Kolekta…) under feast/day ##. |

### `07-msze-wspolne/`

#### `content/07-msze-wspolne/00-index.md` (1 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Msze wspólne (Commune sanctorum) | keep # | File title — sole H1 per convention. |

#### `content/07-msze-wspolne/01-poswiecenie-kosciola.md` (14 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Msze wspólne — poświęcenie kościoła | keep # | File title — sole H1 per convention. |
| 3 | H2 | I. MSZE WSPÓLNE W ROCZNICĘ POŚWIĘCENIA KOŚCIOŁA [^1]. | keep ## | Roman division (I., II.). |
| 5 | H3 | MSZA W ROCZNICĘ POŚWIĘCENIA WŁASNEGO KOŚCIOŁA | keep ### | Subsection — hierarchy appears consistent. |
| 7 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 13 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 21 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 29 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 36 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 40 | H3 | 2. MSZA W ROCZNICĘ POŚWIĘCENIA INNEGO KOŚCIOŁA | keep ### | Individual mass under Roman ##. |
| 42 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 50 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 58 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 64 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 70 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |

#### `content/07-msze-wspolne/02-maryja-panna.md` (38 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Msze wspólne — Najświętsza Maryja Panna | keep # | File title — sole H1 per convention. |
| 3 | H2 | II. MSZE WSPÓLNE O NAJŚWIĘTSZEJ MARYI PANNIE | keep ## | Roman division (I., II.). |
| 7 | H3 | MSZA O NAJŚWIĘTSZEJ MARYI PANNIE | keep ### | Subsection — hierarchy appears consistent. |
| 9 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 13 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 19 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 23 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 27 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 31 | H3 | 4. MSZA O NAJŚWIĘTSZEJ MARYI PANNIE | keep ### | Individual mass under Roman ##. |
| 33 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 37 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 45 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 49 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 53 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 57 | H3 | 5. MSZA O NAJŚWIĘTSZEJ MARYI PANNIE | keep ### | Individual mass under Roman ##. |
| 59 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 63 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 71 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 79 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 83 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 87 | H3 | 6. MSZA O NAJŚWIĘTSZEJ MARYI PANNIE W ADWENCIE | keep ### | Individual mass under Roman ##. |
| 89 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 93 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 97 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 103 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 107 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 111 | H3 | 7. MSZA O NAJŚWIĘTSZEJ MARYI PANNIE | keep ### | Individual mass under Roman ##. |
| 115 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 119 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 123 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 127 | H4 | Antyfona na Komunię J 1, 14 | keep #### | Sub-subsection — hierarchy appears consistent. |
| 131 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 135 | H3 | 8. MSZA O NAJŚWIĘTSZEJ MARYI PANNIE | keep ### | Individual mass under Roman ##. |
| 139 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 143 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 151 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 155 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 159 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |

#### `content/07-msze-wspolne/03-meczennicy.md` (74 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Msze wspólne — męczennicy | keep # | File title — sole H1 per convention. |
| 3 | H2 | III. MSZE WSPÓLNE O MĘCZENNIKACH | keep ## | Roman division (I., II.). |
| 5 | H3 | 9. MSZA O WIELU MĘCZENNIKACH POZA OKRESEM WIELKANOCNYM | keep ### | Individual mass under Roman ##. |
| 7 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 11 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 15 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 19 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 23 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 27 | H3 | MSZA O WIELU MĘCZENNIKACH POZA OKRESEM WIELKANOCNYM | keep ### | Subsection — hierarchy appears consistent. |
| 29 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 33 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 37 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 41 | H4 | Antyfona na Komunię J 15, 13 | keep #### | Sub-subsection — hierarchy appears consistent. |
| 45 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 49 | H3 | MSZA O WIELU MĘCZENNIKACH POZA OKRESEM WIELKANOCNYM | keep ### | Subsection — hierarchy appears consistent. |
| 51 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 55 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 61 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 65 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 69 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 73 | H3 | 12. MSZA O WIELU MĘCZENNIKACH POZA OKRESEM WIELKANOCNYM | keep ### | Individual mass under Roman ##. |
| 75 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 79 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 85 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 89 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 93 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 97 | H3 | 13. MSZA O WIELU MĘCZENNIKACH POZA OKRESEM WIELKANOCNYM | keep ### | Individual mass under Roman ##. |
| 99 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 103 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 107 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 113 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 117 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 121 | H3 | 14. MSZA O JEDNYM MĘCZENNIKU POZA OKRESEM WIELKANOCNYM | keep ### | Individual mass under Roman ##. |
| 123 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 127 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 131 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 135 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 141 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 145 | H3 | MSZA O JEDNYM MĘCZENNIKU POZA OKRESEM WIELKANOCNYM | keep ### | Subsection — hierarchy appears consistent. |
| 147 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 151 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 155 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 159 | H4 | Antyfona na Komunię J 15, 5 | keep #### | Sub-subsection — hierarchy appears consistent. |
| 163 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 167 | H3 | 16. MSZA O WIELU MĘCZENNIKACH | keep ### | Individual mass under Roman ##. |
| 171 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 175 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 179 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 183 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 187 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 191 | H3 | MSZA O WIELU MĘCZENNIKACH | keep ### | Subsection — hierarchy appears consistent. |
| 195 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 199 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 203 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 207 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 213 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 217 | H3 | MSZA O JEDNYM MĘCZENNIKU W OKRESIE WIELKANOCNYM | keep ### | Subsection — hierarchy appears consistent. |
| 219 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 223 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 227 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 231 | H4 | Antyfona na Komunię J 12, 24-25 | keep #### | Sub-subsection — hierarchy appears consistent. |
| 235 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 239 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 243 | H3 | 19. MSZA O MISJONARZACH MĘCZENNIKACH | keep ### | Individual mass under Roman ##. |
| 245 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 249 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 253 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 257 | H3 | 20. MSZA O DZIEWICY MĘCZENNICY | keep ### | Individual mass under Roman ##. |
| 259 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 263 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 267 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 271 | H3 | 21. MSZA O KOBIECIE MĘCZENNICY | keep ### | Individual mass under Roman ##. |
| 273 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 277 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |

#### `content/07-msze-wspolne/04-pasterze.md` (72 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Msze wspólne — pasterze | keep # | File title — sole H1 per convention. |
| 3 | H2 | IV. MSZE WSPÓLNE O PASTERZACH | keep ## | Roman division (I., II.). |
| 5 | H3 | 22. MSZA O PAPIEŻU LUB BISKUPIE | keep ### | Individual mass under Roman ##. |
| 7 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 13 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 17 | H4 | Antyfona na Komunię J 10, 11 | keep #### | Sub-subsection — hierarchy appears consistent. |
| 22 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 26 | H3 | 23. MSZA O PAPIEŻU LUB BISKUPIE | keep ### | Individual mass under Roman ##. |
| 28 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 34 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 38 | H4 | Antyfona na Komunię J 21, 17 | keep #### | Sub-subsection — hierarchy appears consistent. |
| 43 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 47 | H3 | 24. MSZA O BISKUPIE | keep ### | Individual mass under Roman ##. |
| 49 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 56 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 60 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 64 | H4 | Antyfona na Komunię J 15, 16 | keep #### | Sub-subsection — hierarchy appears consistent. |
| 69 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 73 | H3 | 25. MSZA O BISKUPIE | keep ### | Individual mass under Roman ##. |
| 75 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 80 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 84 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 88 | H4 | Antyfona na Komunię J 10, 10 | keep #### | Sub-subsection — hierarchy appears consistent. |
| 92 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 96 | H3 | MSZA O JEDNYM PASTERZU | keep ### | Subsection — hierarchy appears consistent. |
| 98 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 105 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 109 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 113 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 120 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 128 | H3 | 27. MSZA O WIELU PASTERZACH | keep ### | Individual mass under Roman ##. |
| 130 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 140 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 144 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 148 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 155 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 159 | H3 | MSZA O WIELU PASTERZACH | keep ### | Subsection — hierarchy appears consistent. |
| 161 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 168 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 172 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 176 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 187 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 191 | H3 | MSZA O ZAŁOŻYCIELU MIEJSCOWEGO KOŚCIOŁA | keep ### | Subsection — hierarchy appears consistent. |
| 193 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 200 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 208 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 212 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 220 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 224 | H3 | 30. MSZA O ZAŁOŻYCIELACH MIEJSCOWEGO KOŚCIOŁA | keep ### | Individual mass under Roman ##. |
| 226 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 231 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 235 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 239 | H4 | Antyfona na Komunię J 15, 15 | keep #### | Sub-subsection — hierarchy appears consistent. |
| 244 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 248 | H3 | 31. MSZA O MISJONARZU | keep ### | Individual mass under Roman ##. |
| 250 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 255 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 259 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 263 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 270 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 274 | H3 | MSZA O MISJONARZU | keep ### | Subsection — hierarchy appears consistent. |
| 276 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 281 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 285 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 289 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 301 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 305 | H3 | 33. MSZA O WIELU MISJONARZACH | keep ### | Individual mass under Roman ##. |
| 307 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 314 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 318 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 322 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 327 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |

#### `content/07-msze-wspolne/05-doktorzy.md` (14 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Msze wspólne — doktorzy Kościoła | keep # | File title — sole H1 per convention. |
| 3 | H2 | V. MSZE WSPÓLNE O DOKTORACH KOŚCIOŁA | keep ## | Roman division (I., II.). |
| 5 | H3 | 34. MSZA O DOKTORZE KOŚCIOŁA | keep ### | Individual mass under Roman ##. |
| 7 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 16 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 20 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 24 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 31 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 35 | H3 | 35. MSZA O DOKTORZE KOŚCIOŁA | keep ### | Individual mass under Roman ##. |
| 37 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 44 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 48 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 52 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 57 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |

#### `content/07-msze-wspolne/06-dziewice.md` (26 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Msze wspólne — dziewice | keep # | File title — sole H1 per convention. |
| 3 | H2 | VI. MSZE WSPÓLNE O DZIEWICACH | keep ## | Roman division (I., II.). |
| 5 | H3 | 36. MSZA O DZIEWICY | keep ### | Individual mass under Roman ##. |
| 7 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 12 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 16 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 20 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 25 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 29 | H3 | MSZA O DZIEWICY | keep ### | Subsection — hierarchy appears consistent. |
| 31 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 36 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 40 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 44 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 52 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 56 | H3 | 38. MSZA O DZIEWICY | keep ### | Individual mass under Roman ##. |
| 58 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 63 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 67 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 71 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 76 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 80 | H3 | 39. MSZA O WIELU DZIEWICACH | keep ### | Individual mass under Roman ##. |
| 82 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 87 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 91 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 95 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 103 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |

#### `content/07-msze-wspolne/07-swieci-i-antyfony.md` (73 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Msze wspólne — święci i antyfony | keep # | File title — sole H1 per convention. |
| 3 | H2 | VII. MSZE WSPÓLNE O ŚWIĘTYCH MĘŻCZYZNACH I KOBIETACH | keep ## | Roman division (I., II.). |
| 7 | H3 | 40. MSZA O ŚWIĘTYM | keep ### | Individual mass under Roman ##. |
| 9 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 16 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 20 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 24 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 32 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 36 | H3 | 41. MSZA O ŚWIĘTYM | keep ### | Individual mass under Roman ##. |
| 38 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 45 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 49 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 53 | H4 | Antyfona na Komunię J 12, 26 | keep #### | Sub-subsection — hierarchy appears consistent. |
| 59 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 63 | H3 | 42. MSZA O ŚWIĘTYM | keep ### | Individual mass under Roman ##. |
| 65 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 72 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 76 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 80 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 88 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 92 | H3 | 43. MSZA O ŚWIĘTYM | keep ### | Individual mass under Roman ##. |
| 94 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 101 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 105 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 109 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 115 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 119 | H3 | 44. MSZA O ŚWIĘTYM | keep ### | Individual mass under Roman ##. |
| 121 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 126 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 130 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 134 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 142 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 146 | H3 | 45. MSZA O ŚWIĘTYM | keep ### | Individual mass under Roman ##. |
| 148 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 154 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 158 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 162 | H4 | Antyfona na Komunię J 15, 9 | keep #### | Sub-subsection — hierarchy appears consistent. |
| 168 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 172 | H3 | 46. MSZA O ZAKONNIKACH | keep ### | Individual mass under Roman ##. |
| 174 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 181 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 185 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 189 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 194 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 198 | H3 | 47. MSZA O ZAKONNIKACH | keep ### | Individual mass under Roman ##. |
| 200 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 205 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 209 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 213 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 218 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 222 | H3 | 48. MSZA O ŚWIĘTYM, KTÓRY PEŁNIŁ DZIEŁA MIŁOSIERDZIA | keep ### | Individual mass under Roman ##. |
| 224 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 231 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 235 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 239 | H4 | Antyfona na Komunię J 15, 13 | keep #### | Sub-subsection — hierarchy appears consistent. |
| 249 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 253 | H3 | 49. MSZA O WYCHOWAWCACH | keep ### | Individual mass under Roman ##. |
| 255 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 264 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 268 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 272 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 284 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 288 | H3 | 50. MSZA O ŚWIĘTYCH KOBIETACH | keep ### | Individual mass under Roman ##. |
| 290 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 296 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 300 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 305 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 309 | H3 | MSZA O ŚWIĘTYCH KOBIETACH | keep ### | Subsection — hierarchy appears consistent. |
| 311 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 316 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 320 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 324 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 331 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |

#### `content/08-msze-obrzedowe/01-sakramenty-wtajemniczenia.md` (25 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Msze obrzędowe — sakramenty wtajemniczenia | keep # | File title — sole H1 per convention. |
| 3 | H2 | I. MSZE PRZY UDZIELANIU SAKRAMENTÓW WTAJEMNICZENIA CHRZEŚCIJAŃSKIEGO | keep ## | Roman division (I., II.). |
| 5 | H3 | 1. MSZA NA WYBÓR KATECHUMENÓW | keep ### | Individual mass under Roman ##. |
| 7 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 11 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 15 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 19 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 23 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 33 | H3 | 2. MSZA W CZASIE SKRUTYNIÓW | keep ### | Individual mass under Roman ##. |
| 35 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 39 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 43 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 54 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 64 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 68 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 72 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 80 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 88 | H4 | Antyfona na Komunię 1 J 3, 1 | keep #### | Sub-subsection — hierarchy appears consistent. |
| 96 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 104 | H3 | 4. MSZA PRZY UDZIELANIU BIERZMOWANIA | keep ### | Individual mass under Roman ##. |
| 106 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 110 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 122 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 130 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 138 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |

#### `content/08-msze-obrzedowe/02-swiecenia.md` (8 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Msze obrzędowe — święcenia | keep # | File title — sole H1 per convention. |
| 3 | H2 | II. | review | Check if Roman ## or flat mass structure. |
| 5 | H3 | MSZA PRZY UDZIELANIU ŚWIĘCEŃ | keep ### | Subsection — hierarchy appears consistent. |
| 9 | H3 | 5. MSZA PRZY UDZIELANIU ŚWIĘCEŃ | keep ### | Individual mass under Roman ##. |
| 11 | H4 | Antyfona na wejście J 12, 26 | keep #### | Sub-subsection — hierarchy appears consistent. |
| 15 | H2 | I. ŚWIĘCENIA BISKUPA | keep ## | Roman division (I., II.). |
| 19 | H2 | II. ŚWIĘCENIA KAPŁANÓW I DIAKONÓW | keep ## | Roman division (I., II.). |
| 23 | H3 | Antyfona na Komunię J 17, 17-18 | keep ### | Subsection — hierarchy appears consistent. |

#### `content/08-msze-obrzedowe/03-wiatyk.md` (9 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Msze obrzędowe — Wiatyk | keep # | File title — sole H1 per convention. |
| 3 | H2 | III. | review | Check if Roman ## or flat mass structure. |
| 5 | H3 | MSZA PRZY UDZIELANIU WIATYKU | keep ### | Subsection — hierarchy appears consistent. |
| 9 | H3 | 6. MSZA PRZY UDZIELANIU WIATYKU | keep ### | Individual mass under Roman ##. |
| 11 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 15 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 19 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 23 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 27 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |

#### `content/08-msze-obrzedowe/04-malzonkowie.md` (38 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Msze obrzędowe — małżonkowie | keep # | File title — sole H1 per convention. |
| 3 | H2 | IV. MSZE ZA MAŁŻONKÓW A. PRZY ZAWARCIU MAŁŻEŃSTWA | keep ## | Roman division (I., II.). |
| 9 | H3 | 7. MSZA ZA NOWOŻEŃCÓW | keep ### | Individual mass under Roman ##. |
| 11 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 18 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 22 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 43 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 49 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 65 | H3 | MSZA ZA NOWOŻEŃCÓW | keep ### | Subsection — hierarchy appears consistent. |
| 67 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 74 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 78 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 95 | H4 | Antyfona na Komunię J 13, 34 Daję wam przykazanie nowe, abyście się wz… | keep #### | Sub-subsection — hierarchy appears consistent. |
| 101 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 115 | H3 | 9. MSZA ZA NOWOŻEŃCÓW | keep ### | Individual mass under Roman ##. |
| 117 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 124 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 128 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 145 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 152 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 167 | H3 | 10. MSZA W ROCZNICĘ ZAWARCIA MAŁŻEŃSTWA | keep ### | Individual mass under Roman ##. |
| 169 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 174 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 178 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 182 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 193 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 197 | H3 | 11. MSZA W 25 ROCZNICĘ MAŁŻEŃSTWA | keep ### | Individual mass under Roman ##. |
| 199 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 204 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 208 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 212 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 223 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 240 | H3 | MSZA W 50 ROCZNICĘ MAŁŻEŃSTWA | keep ### | Subsection — hierarchy appears consistent. |
| 242 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 249 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 253 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 257 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 270 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |

#### `content/08-msze-obrzedowe/05-blogoslawienstwo-opata.md` (8 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Msze obrzędowe — błogosławieństwo opata lub ksieni | keep # | File title — sole H1 per convention. |
| 3 | H2 | V. | review | Check if Roman ## or flat mass structure. |
| 5 | H3 | MSZA PRZY UDZIELANIU BŁOGOSŁAWIEŃSTWA OPATOWI LUB KSIENI | keep ### | Subsection — hierarchy appears consistent. |
| 9 | H3 | 13. MSZA PRZY UDZIELANIU BŁOGOSŁAWIEŃSTWA OPATOWI LUB KSIENI | keep ### | Individual mass under Roman ##. |
| 11 | H4 | Antyfona na wejście J 15, 16 | keep #### | Sub-subsection — hierarchy appears consistent. |
| 19 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 23 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 34 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |

#### `content/08-msze-obrzedowe/06-konsekracja-dziewic.md` (9 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Msze obrzędowe — konsekracja dziewic | keep # | File title — sole H1 per convention. |
| 3 | H2 | VI. | review | Check if Roman ## or flat mass structure. |
| 5 | H3 | MSZA NA KONSEKRACJĘ DZIEWIC | keep ### | Subsection — hierarchy appears consistent. |
| 9 | H3 | 14. MSZA NA KONSEKRACJĘ DZIEWIC | keep ### | Individual mass under Roman ##. |
| 11 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 18 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 22 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 26 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 33 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |

#### `content/08-msze-obrzedowe/07-sluby-zakonne.md` (34 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Msze obrzędowe — śluby zakonne | keep # | File title — sole H1 per convention. |
| 3 | H2 | VII. MSZE NA ŚLUBY ZAKONNE | keep ## | Roman division (I., II.). |
| 7 | H3 | 15. MSZA NA DZIEŃ PIERWSZYCH ŚLUBÓW ZAKONNYCH | keep ### | Individual mass under Roman ##. |
| 9 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 16 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 20 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 24 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 30 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 34 | H3 | 16. MSZA NA DZIEŃ WIECZYSTYCH ŚLUBÓW ZAKONNYCH | keep ### | Individual mass under Roman ##. |
| 36 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 43 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 47 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 51 | H2 | I. ŚLUBY ZAKONNIKÓW | keep ## | Roman division (I., II.). |
| 55 | H2 | II. ŚLUBY ZAKONNIC | keep ## | Roman division (I., II.). |
| 59 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 66 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 83 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 90 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 94 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 98 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 103 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 118 | H3 | 18. MSZA W DNIU ODNOWIENIA ŚLUBÓW | keep ### | Individual mass under Roman ##. |
| 120 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 127 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 131 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 135 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 141 | H4 | MODLITWA PO KOMUNII ZA ZAKONNIKÓW | keep #### | Sub-subsection — hierarchy appears consistent. |
| 145 | H4 | MODLITWA PO KOMUNII ZA ZAKONNICE | keep #### | Sub-subsection — hierarchy appears consistent. |
| 149 | H3 | 19. MSZA NA 25 LUB 50 ROCZNICĘ ŚLUBÓW ZAKONNYCH | keep ### | Individual mass under Roman ##. |
| 151 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 158 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 162 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 166 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 173 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |

#### `content/08-msze-obrzedowe/08-poswiecenie-kosciola-oltarza.md` (14 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Msze obrzędowe — poświęcenie kościoła i ołtarza | keep # | File title — sole H1 per convention. |
| 3 | H2 | VIII. MSZE NA POŚWIĘCENIE KOŚCIOŁA I OŁTARZA [^20]. | keep ## | Roman division (I., II.). |
| 5 | H3 | MSZA W DNIU POŚWIĘCENIA KOŚCIOŁA | keep ### | Subsection — hierarchy appears consistent. |
| 7 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 16 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 20 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 24 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 33 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 48 | H3 | 21. MSZA W DNIU POŚWIĘCENIA OŁTARZA | keep ### | Individual mass under Roman ##. |
| 50 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 62 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 66 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 74 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 84 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |

### `09-msze-okolicznosciowe/`

#### `content/09-msze-okolicznosciowe/00-index.md` (1 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Msze i modlitwy w różnych potrzebach | keep # | File title — sole H1 per convention. |

#### `content/09-msze-okolicznosciowe/01-zycie-kosciola.md` (128 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Msze okolicznościowe — życie Kościoła | keep # | File title — sole H1 per convention. |
| 3 | H2 | I. ŻYCIE KOŚCIOŁA | keep ## | Roman division (I., II.). |
| 5 | H3 | 1. MSZA ZA KOŚCIÓŁ | keep ### | Individual mass under Roman ##. |
| 7 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 12 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 16 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 22 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 30 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 34 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 39 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 43 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 51 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 59 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 63 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 72 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 76 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 80 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 85 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 89 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 94 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 98 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 104 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 111 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 115 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 122 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 126 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 132 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 139 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 147 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 155 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 159 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 163 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 169 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 173 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 181 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 185 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 189 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 196 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 200 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 205 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 209 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 213 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 220 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 224 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 229 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 233 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 239 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 244 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 248 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 257 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 261 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 267 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 272 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 276 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 283 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 287 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 291 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 299 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 303 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 308 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 312 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 316 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 324 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 328 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 335 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 339 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 343 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 348 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 352 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 356 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 360 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 364 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 369 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 373 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 380 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 384 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 388 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 395 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 399 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 406 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 410 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 414 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 420 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 424 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 431 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 435 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 439 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 448 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 452 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 459 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 463 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 467 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 472 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 476 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 481 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 485 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 489 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 500 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 504 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 512 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 516 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 520 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 527 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 531 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 538 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 544 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 548 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 554 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 558 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 565 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 573 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 577 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 584 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 588 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 596 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 600 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 604 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 610 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 614 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 621 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 625 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 629 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 640 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 644 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 651 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 655 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 659 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 670 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |

#### `content/09-msze-okolicznosciowe/02-zycie-spolecznosci-swieckiej.md` (26 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Msze okolicznościowe — życie wspólnoty świeckiej | keep # | File title — sole H1 per convention. |
| 3 | H2 | II. ŻYCIE SPOŁECZNOŚCI ŚWIECKIEJ | keep ## | Roman division (I., II.). |
| 5 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 9 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 13 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 17 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 21 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 29 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 33 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 37 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 46 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 50 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 55 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 59 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 63 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 74 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 78 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 85 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 89 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 97 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 106 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 110 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 118 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 124 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 128 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 135 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |

#### `content/09-msze-okolicznosciowe/03-zycie-publiczne.md` (72 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Msze okolicznościowe — życie publiczne | keep # | File title — sole H1 per convention. |
| 3 | H2 | III. RÓŻNE OKOLICZNOŚCI ŻYCIA PUBLICZNEGO | keep ## | Roman division (I., II.). |
| 7 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 11 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 15 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 19 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 23 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 27 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 31 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 35 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 41 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 49 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 53 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 64 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 68 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 76 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 83 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 91 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 98 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 102 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 110 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 117 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 125 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 133 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 137 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 143 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 150 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 154 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 158 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 162 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 166 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 170 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 174 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 185 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 189 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 193 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 199 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 203 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 210 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 214 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 218 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 224 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 228 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 232 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 236 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 244 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 248 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 252 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 256 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 260 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 264 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 268 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 272 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 276 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 280 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 284 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 288 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 292 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 299 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 303 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 307 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 315 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 319 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 326 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 330 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 334 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 342 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 346 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 351 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 355 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 361 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 372 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |

#### `content/09-msze-okolicznosciowe/04-potrzeby-szczegolne.md` (38 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Msze okolicznościowe — szczególne potrzeby | keep # | File title — sole H1 per convention. |
| 3 | H2 | IV. SZCZEGÓLNE POTRZEBY | keep ## | Roman division (I., II.). |
| 7 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 11 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 15 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 23 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 27 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 31 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 36 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 40 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 44 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 52 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 56 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 61 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 65 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 69 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 73 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 77 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 83 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 87 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 91 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 97 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 101 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 106 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 110 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 114 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 122 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 126 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 131 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 135 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 139 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 143 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |
| 147 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 151 | H4 | Antyfona na wejście | keep #### | Mass part under ### mass. |
| 157 | H4 | Kolekta | keep #### | Mass part under ### mass. |
| 161 | H4 | Modlitwa nad darami | keep #### | Mass part under ### mass. |
| 165 | H4 | Antyfona na Komunię | keep #### | Mass part under ### mass. |
| 176 | H4 | Modlitwa po Komunii | keep #### | Mass part under ### mass. |

### `10-msze-wotywne/`

#### `content/10-msze-wotywne/00-index.md` (1 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Msze wotywne | keep # | File title — sole H1 per convention. |

#### `content/10-msze-wotywne/01-chrystus-i-tajemnice.md` (45 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Msze wotywne — Chrystus i tajemnice wiary | keep # | File title — sole H1 per convention. |
| 3 | H2 | 1. MSZA O NAJŚWIĘTSZEJ TRÓJCY | keep ## | Flat collection — individual mass at ##. |
| 7 | H2 | 2. MSZA O KRZYŻU ŚWIĘTYM | keep ## | Flat collection — individual mass at ##. |
| 13 | H2 | 3. MSZA O NAJŚWIĘTSZEJ EUCHARYSTII | keep ## | Flat collection — individual mass at ##. |
| 15 | H3 | Antyfona na wejście | keep ### | Mass part under ## mass. |
| 23 | H3 | Kolekta | keep ### | Mass part under ## mass. |
| 27 | H3 | Modlitwa nad darami | keep ### | Mass part under ## mass. |
| 31 | H3 | Antyfona na Komunię | keep ### | Mass part under ## mass. |
| 38 | H3 | Modlitwa po Komunii | keep ### | Mass part under ## mass. |
| 42 | H2 | 4. MSZA O JEZUSIE CHRYSTUSIE NAJWYŻSZYM I WIECZNYM KAPŁANIE | keep ## | Flat collection — individual mass at ##. |
| 46 | H3 | Antyfona na wejście | keep ### | Mass part under ## mass. |
| 53 | H3 | Kolekta | keep ### | Mass part under ## mass. |
| 57 | H3 | Modlitwa nad darami | keep ### | Mass part under ## mass. |
| 61 | H3 | Antyfona na Komunię | keep ### | Mass part under ## mass. |
| 68 | H3 | Modlitwa po Komunii | keep ### | Mass part under ## mass. |
| 72 | H3 | Antyfona na wejście | keep ### | Mass part under ## mass. |
| 79 | H3 | Kolekta | keep ### | Mass part under ## mass. |
| 83 | H3 | Modlitwa nad darami | keep ### | Mass part under ## mass. |
| 87 | H3 | Antyfona na Komunię | keep ### | Mass part under ## mass. |
| 91 | H3 | Modlitwa po Komunii | keep ### | Mass part under ## mass. |
| 95 | H3 | Antyfona na wejście | keep ### | Mass part under ## mass. |
| 100 | H3 | Kolekta | keep ### | Mass part under ## mass. |
| 104 | H3 | Modlitwa nad darami | keep ### | Mass part under ## mass. |
| 112 | H3 | Antyfona na Komunię | keep ### | Mass part under ## mass. |
| 117 | H3 | Modlitwa po Komunii | keep ### | Mass part under ## mass. |
| 121 | H3 | Antyfona na wejście | keep ### | Mass part under ## mass. |
| 128 | H3 | Kolekta | keep ### | Mass part under ## mass. |
| 132 | H3 | Modlitwa nad darami | keep ### | Mass part under ## mass. |
| 136 | H3 | Antyfona na Komunię | keep ### | Mass part under ## mass. |
| 148 | H3 | Modlitwa po Komunii | keep ### | Mass part under ## mass. |
| 152 | H3 | Antyfona na wejście | keep ### | Mass part under ## mass. |
| 157 | H3 | Kolekta | keep ### | Mass part under ## mass. |
| 161 | H3 | Modlitwa nad darami | keep ### | Mass part under ## mass. |
| 167 | H3 | Antyfona na Komunię | keep ### | Mass part under ## mass. |
| 172 | H3 | Modlitwa po Komunii | keep ### | Mass part under ## mass. |
| 176 | H3 | Antyfona na wejście | keep ### | Mass part under ## mass. |
| 183 | H3 | Kolekta | keep ### | Mass part under ## mass. |
| 191 | H3 | Modlitwa nad darami | keep ### | Mass part under ## mass. |
| 197 | H3 | Antyfona na Komunię | keep ### | Mass part under ## mass. |
| 205 | H3 | Modlitwa po Komunii | keep ### | Mass part under ## mass. |
| 209 | H3 | Antyfona na wejście | keep ### | Mass part under ## mass. |
| 216 | H3 | Kolekta | keep ### | Mass part under ## mass. |
| 220 | H3 | Modlitwa nad darami | keep ### | Mass part under ## mass. |
| 224 | H3 | Antyfona na Komunię | keep ### | Mass part under ## mass. |
| 232 | H3 | Modlitwa po Komunii | keep ### | Mass part under ## mass. |

#### `content/10-msze-wotywne/02-maryja-panna.md` (6 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Msze wotywne — Najświętsza Maryja Panna | keep # | File title — sole H1 per convention. |
| 5 | H3 | Antyfona na wejście | keep ### | Mass part under ## mass. |
| 12 | H3 | Kolekta | keep ### | Mass part under ## mass. |
| 16 | H3 | Modlitwa nad darami | keep ### | Mass part under ## mass. |
| 22 | H3 | Antyfona na Komunię | keep ### | Mass part under ## mass. |
| 29 | H3 | Modlitwa po Komunii | keep ### | Mass part under ## mass. |

#### `content/10-msze-wotywne/03-anioly-i-jozef.md` (13 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Msze wotywne — Aniołowie i św. Józef MSZA O ŚWIĘTYCH ANIOŁACH | keep # | File title — sole H1 per convention. |
| 3 | H3 | Antyfona na wejście | keep ### | Mass part under ## mass. |
| 8 | H3 | Kolekta | keep ### | Mass part under ## mass. |
| 12 | H3 | Modlitwa nad darami | keep ### | Mass part under ## mass. |
| 16 | H3 | Antyfona na Komunię | keep ### | Mass part under ## mass. |
| 23 | H3 | Modlitwa po Komunii | keep ### | Mass part under ## mass. |
| 27 | H2 | 19 marca, s. 33’; albo o św. Józefie Rzemieślniku z 1 maja, s. 48’; sz… | keep ## | Major section — hierarchy appears consistent. |
| 29 | H2 | 16. MSZA O ŚW. JÓZEFIE | keep ## | Flat collection — individual mass at ##. |
| 31 | H3 | Antyfona na wejście | keep ### | Mass part under ## mass. |
| 38 | H3 | Kolekta | keep ### | Mass part under ## mass. |
| 42 | H3 | Modlitwa nad darami | keep ### | Mass part under ## mass. |
| 46 | H3 | Antyfona na Komunię | keep ### | Mass part under ## mass. |
| 52 | H3 | Modlitwa po Komunii | keep ### | Mass part under ## mass. |

#### `content/10-msze-wotywne/04-apostolowie.md` (21 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Msze wotywne — Apostołowie MSZA O WSZYSTKICH ŚWIĘTYCH APOSTOŁACH | keep # | File title — sole H1 per convention. |
| 3 | H3 | Antyfona na wejście | keep ### | Mass part under ## mass. |
| 9 | H3 | Kolekta | keep ### | Mass part under ## mass. |
| 13 | H3 | Modlitwa nad darami | keep ### | Mass part under ## mass. |
| 17 | H3 | Antyfona na Komunię | keep ### | Mass part under ## mass. |
| 22 | H3 | Modlitwa po Komunii | keep ### | Mass part under ## mass. |
| 26 | H3 | Antyfona na wejście | keep ### | Mass part under ## mass. |
| 33 | H3 | Kolekta | keep ### | Mass part under ## mass. |
| 37 | H3 | Modlitwa nad darami | keep ### | Mass part under ## mass. |
| 43 | H3 | Antyfona na Komunię | keep ### | Mass part under ## mass. |
| 50 | H3 | Modlitwa po Komunii | keep ### | Mass part under ## mass. |
| 54 | H3 | Antyfona na wejście | keep ### | Mass part under ## mass. |
| 61 | H3 | Kolekta | keep ### | Mass part under ## mass. |
| 65 | H3 | Modlitwa nad darami | keep ### | Mass part under ## mass. |
| 71 | H3 | Antyfona na Komunię | keep ### | Mass part under ## mass. |
| 75 | H3 | Modlitwa po Komunii | keep ### | Mass part under ## mass. |
| 79 | H3 | Antyfona na wejście | keep ### | Mass part under ## mass. |
| 86 | H3 | Kolekta | keep ### | Mass part under ## mass. |
| 90 | H3 | Modlitwa nad darami | keep ### | Mass part under ## mass. |
| 94 | H3 | Antyfona na Komunię | keep ### | Mass part under ## mass. |
| 99 | H3 | Modlitwa po Komunii | keep ### | Mass part under ## mass. |

#### `content/10-msze-wotywne/05-swieci-i-milosierdzie.md` (11 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Msze wotywne — Święci i Miłosierdzie Boże [^22]. MSZA O WSZYSTKICH ŚWI… | keep # | File title — sole H1 per convention. |
| 3 | H3 | Antyfona na wejście | keep ### | Mass part under ## mass. |
| 8 | H3 | Kolekta | keep ### | Mass part under ## mass. |
| 12 | H3 | Modlitwa nad darami | keep ### | Mass part under ## mass. |
| 16 | H3 | Antyfona na Komunię | keep ### | Mass part under ## mass. |
| 22 | H3 | Modlitwa po Komunii | keep ### | Mass part under ## mass. |
| 26 | H3 | Antyfona na wejście | keep ### | Mass part under ## mass. |
| 39 | H3 | Kolekta | keep ### | Mass part under ## mass. |
| 43 | H3 | Modlitwa nad darami | keep ### | Mass part under ## mass. |
| 47 | H3 | Antyfona na Komunię | keep ### | Mass part under ## mass. |
| 58 | H3 | Modlitwa po Komunii | keep ### | Mass part under ## mass. |

### `11-msze-za-zmarlych/`

#### `content/11-msze-za-zmarlych/00-index.md` (1 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Msze za zmarłych | keep # | File title — sole H1 per convention. |

#### `content/11-msze-za-zmarlych/01-msze-pogrzebowe.md` (21 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Msze pogrzebowe | keep # | File title — sole H1 per convention. |
| 3 | H2 | I. MSZE POGRZEBOWE | keep ## | Major section — hierarchy appears consistent. |
| 5 | H3 | 1. MSZA POGRZEBOWA POZA OKRESEM WIELKANOCNYM | keep ### | Subsection — hierarchy appears consistent. |
| 7 | H4 | Antyfona na wejście | keep #### | Sub-subsection — hierarchy appears consistent. |
| 11 | H4 | Kolekta | keep #### | Sub-subsection — hierarchy appears consistent. |
| 19 | H4 | Modlitwa nad darami | keep #### | Sub-subsection — hierarchy appears consistent. |
| 23 | H4 | Antyfona na Komunię | keep #### | Sub-subsection — hierarchy appears consistent. |
| 27 | H4 | Modlitwa po Komunii | keep #### | Sub-subsection — hierarchy appears consistent. |
| 31 | H4 | Antyfona na wejście | keep #### | Sub-subsection — hierarchy appears consistent. |
| 35 | H4 | Kolekta | keep #### | Sub-subsection — hierarchy appears consistent. |
| 39 | H4 | Modlitwa nad darami | keep #### | Sub-subsection — hierarchy appears consistent. |
| 43 | H4 | Antyfona na Komunię | keep #### | Sub-subsection — hierarchy appears consistent. |
| 47 | H4 | Modlitwa po Komunii | keep #### | Sub-subsection — hierarchy appears consistent. |
| 51 | H4 | Antyfona na wejście | keep #### | Sub-subsection — hierarchy appears consistent. |
| 55 | H4 | Kolekta | keep #### | Sub-subsection — hierarchy appears consistent. |
| 59 | H4 | Modlitwa nad darami | keep #### | Sub-subsection — hierarchy appears consistent. |
| 63 | H4 | Antyfona na Komunię | keep #### | Sub-subsection — hierarchy appears consistent. |
| 67 | H4 | Modlitwa po Komunii | keep #### | Sub-subsection — hierarchy appears consistent. |
| 71 | H4 | Kolekta | keep #### | Sub-subsection — hierarchy appears consistent. |
| 75 | H4 | Modlitwa nad darami | keep #### | Sub-subsection — hierarchy appears consistent. |
| 79 | H4 | Modlitwa po Komunii | keep #### | Sub-subsection — hierarchy appears consistent. |

#### `content/11-msze-za-zmarlych/02-rocznica-smierci.md` (23 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Msze w rocznicę śmierci lub pogrzebu | keep # | File title — sole H1 per convention. |
| 3 | H2 | II. MSZE W ROCZNICĘ ŚMIERCI LUB POGRZEBU [^5]. MSZA W ROCZNICĘ ŚMIERCI… | keep ## | Major section — hierarchy appears consistent. |
| 5 | H4 | Antyfona na wejście | keep #### | Sub-subsection — hierarchy appears consistent. |
| 9 | H4 | Kolekta | keep #### | Sub-subsection — hierarchy appears consistent. |
| 13 | H4 | Modlitwa nad darami | keep #### | Sub-subsection — hierarchy appears consistent. |
| 17 | H4 | Antyfona na Komunię | keep #### | Sub-subsection — hierarchy appears consistent. |
| 21 | H4 | Modlitwa po Komunii | keep #### | Sub-subsection — hierarchy appears consistent. |
| 25 | H4 | Antyfona na wejście | keep #### | Sub-subsection — hierarchy appears consistent. |
| 29 | H4 | Kolekta | keep #### | Sub-subsection — hierarchy appears consistent. |
| 33 | H4 | Modlitwa nad darami | keep #### | Sub-subsection — hierarchy appears consistent. |
| 37 | H4 | Antyfona na Komunię | keep #### | Sub-subsection — hierarchy appears consistent. |
| 41 | H4 | Modlitwa po Komunii | keep #### | Sub-subsection — hierarchy appears consistent. |
| 45 | H4 | Antyfona na wejście | keep #### | Sub-subsection — hierarchy appears consistent. |
| 49 | H4 | Kolekta | keep #### | Sub-subsection — hierarchy appears consistent. |
| 53 | H4 | Modlitwa nad darami | keep #### | Sub-subsection — hierarchy appears consistent. |
| 57 | H4 | Antyfona na Komunię | keep #### | Sub-subsection — hierarchy appears consistent. |
| 61 | H4 | Modlitwa po Komunii | keep #### | Sub-subsection — hierarchy appears consistent. |
| 65 | H4 | Kolekta | keep #### | Sub-subsection — hierarchy appears consistent. |
| 69 | H4 | Modlitwa nad darami | keep #### | Sub-subsection — hierarchy appears consistent. |
| 73 | H4 | Modlitwa po Komunii | keep #### | Sub-subsection — hierarchy appears consistent. |
| 77 | H4 | Kolekta | keep #### | Sub-subsection — hierarchy appears consistent. |
| 81 | H4 | Modlitwa nad darami | keep #### | Sub-subsection — hierarchy appears consistent. |
| 85 | H4 | Modlitwa po Komunii | keep #### | Sub-subsection — hierarchy appears consistent. |

#### `content/11-msze-za-zmarlych/03-wspomnienia-zmarlych.md` (28 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Msze w różne wspomnienia zmarłych | keep # | File title — sole H1 per convention. |
| 3 | H2 | III. MSZE W RÓŻNE WSPOMNIENIA ZMARŁYCH | keep ## | Major section — hierarchy appears consistent. |
| 5 | H3 | 10. MSZA ZA JEDNEGO ZMARŁEGO | keep ### | Subsection — hierarchy appears consistent. |
| 7 | H4 | Antyfona na wejście | keep #### | Sub-subsection — hierarchy appears consistent. |
| 11 | H4 | Kolekta | keep #### | Sub-subsection — hierarchy appears consistent. |
| 19 | H4 | Modlitwa nad darami | keep #### | Sub-subsection — hierarchy appears consistent. |
| 23 | H4 | Antyfona na Komunię | keep #### | Sub-subsection — hierarchy appears consistent. |
| 27 | H4 | Modlitwa po Komunii | keep #### | Sub-subsection — hierarchy appears consistent. |
| 31 | H4 | Antyfona na wejście | keep #### | Sub-subsection — hierarchy appears consistent. |
| 35 | H4 | Kolekta | keep #### | Sub-subsection — hierarchy appears consistent. |
| 39 | H4 | Modlitwa nad darami | keep #### | Sub-subsection — hierarchy appears consistent. |
| 43 | H4 | Antyfona na Komunię | keep #### | Sub-subsection — hierarchy appears consistent. |
| 47 | H4 | Modlitwa po Komunii | keep #### | Sub-subsection — hierarchy appears consistent. |
| 51 | H4 | Antyfona na wejście | keep #### | Sub-subsection — hierarchy appears consistent. |
| 55 | H4 | Kolekta | keep #### | Sub-subsection — hierarchy appears consistent. |
| 61 | H4 | Modlitwa nad darami | keep #### | Sub-subsection — hierarchy appears consistent. |
| 65 | H4 | Antyfona na Komunię | keep #### | Sub-subsection — hierarchy appears consistent. |
| 69 | H4 | Modlitwa po Komunii | keep #### | Sub-subsection — hierarchy appears consistent. |
| 77 | H4 | Antyfona na wejście | keep #### | Sub-subsection — hierarchy appears consistent. |
| 81 | H4 | Kolekta | keep #### | Sub-subsection — hierarchy appears consistent. |
| 89 | H4 | Modlitwa nad darami | keep #### | Sub-subsection — hierarchy appears consistent. |
| 93 | H4 | Antyfona na Komunię | keep #### | Sub-subsection — hierarchy appears consistent. |
| 97 | H4 | Modlitwa po Komunii | keep #### | Sub-subsection — hierarchy appears consistent. |
| 101 | H4 | Antyfona na wejście | keep #### | Sub-subsection — hierarchy appears consistent. |
| 105 | H4 | Kolekta | keep #### | Sub-subsection — hierarchy appears consistent. |
| 113 | H4 | Modlitwa nad darami | keep #### | Sub-subsection — hierarchy appears consistent. |
| 117 | H4 | Antyfona na Komunię | keep #### | Sub-subsection — hierarchy appears consistent. |
| 121 | H4 | Modlitwa po Komunii | keep #### | Sub-subsection — hierarchy appears consistent. |

#### `content/11-msze-za-zmarlych/04-modlitwy-za-zmarlych.md` (62 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Modlitwy mszalne za zmarłych | keep # | File title — sole H1 per convention. |
| 3 | H2 | IV. MODLITWY MSZALNE ZA ZMARŁYCH | keep ## | Major section — hierarchy appears consistent. |
| 5 | H4 | Kolekta | keep #### | Sub-subsection — hierarchy appears consistent. |
| 9 | H4 | Modlitwa nad darami | keep #### | Sub-subsection — hierarchy appears consistent. |
| 13 | H4 | Modlitwa po Komunii | keep #### | Sub-subsection — hierarchy appears consistent. |
| 17 | H4 | Kolekta | keep #### | Sub-subsection — hierarchy appears consistent. |
| 21 | H4 | Modlitwa nad darami | keep #### | Sub-subsection — hierarchy appears consistent. |
| 25 | H4 | Modlitwa po Komunii | keep #### | Sub-subsection — hierarchy appears consistent. |
| 29 | H4 | Kolekta | keep #### | Sub-subsection — hierarchy appears consistent. |
| 33 | H4 | Modlitwa nad darami | keep #### | Sub-subsection — hierarchy appears consistent. |
| 37 | H4 | Modlitwa po Komunii | keep #### | Sub-subsection — hierarchy appears consistent. |
| 41 | H4 | Kolekta | keep #### | Sub-subsection — hierarchy appears consistent. |
| 45 | H4 | Modlitwa nad darami | keep #### | Sub-subsection — hierarchy appears consistent. |
| 49 | H4 | Modlitwa po Komunii | keep #### | Sub-subsection — hierarchy appears consistent. |
| 53 | H4 | Kolekta | keep #### | Sub-subsection — hierarchy appears consistent. |
| 57 | H4 | Modlitwa nad darami | keep #### | Sub-subsection — hierarchy appears consistent. |
| 61 | H4 | Modlitwa po Komunii | keep #### | Sub-subsection — hierarchy appears consistent. |
| 65 | H4 | Kolekta | keep #### | Sub-subsection — hierarchy appears consistent. |
| 69 | H4 | Modlitwa nad darami | keep #### | Sub-subsection — hierarchy appears consistent. |
| 73 | H4 | Modlitwa po Komunii | keep #### | Sub-subsection — hierarchy appears consistent. |
| 77 | H4 | Kolekta | keep #### | Sub-subsection — hierarchy appears consistent. |
| 81 | H4 | Modlitwa nad darami | keep #### | Sub-subsection — hierarchy appears consistent. |
| 85 | H4 | Modlitwa po Komunii | keep #### | Sub-subsection — hierarchy appears consistent. |
| 89 | H4 | Kolekta | keep #### | Sub-subsection — hierarchy appears consistent. |
| 93 | H4 | Modlitwa nad darami | keep #### | Sub-subsection — hierarchy appears consistent. |
| 97 | H4 | Modlitwa po Komunii | keep #### | Sub-subsection — hierarchy appears consistent. |
| 101 | H4 | Kolekta | keep #### | Sub-subsection — hierarchy appears consistent. |
| 105 | H4 | Kolekta | keep #### | Sub-subsection — hierarchy appears consistent. |
| 109 | H4 | Modlitwa nad darami | keep #### | Sub-subsection — hierarchy appears consistent. |
| 113 | H4 | Modlitwa po Komunii | keep #### | Sub-subsection — hierarchy appears consistent. |
| 117 | H4 | Kolekta | keep #### | Sub-subsection — hierarchy appears consistent. |
| 121 | H4 | Modlitwa nad darami | keep #### | Sub-subsection — hierarchy appears consistent. |
| 125 | H4 | Modlitwa po Komunii | keep #### | Sub-subsection — hierarchy appears consistent. |
| 129 | H4 | Kolekta | keep #### | Sub-subsection — hierarchy appears consistent. |
| 133 | H4 | Modlitwa nad darami | keep #### | Sub-subsection — hierarchy appears consistent. |
| 137 | H4 | Modlitwa po Komunii | keep #### | Sub-subsection — hierarchy appears consistent. |
| 141 | H4 | Kolekta | keep #### | Sub-subsection — hierarchy appears consistent. |
| 145 | H4 | Kolekta | keep #### | Sub-subsection — hierarchy appears consistent. |
| 149 | H4 | Kolekta | keep #### | Sub-subsection — hierarchy appears consistent. |
| 153 | H4 | Kolekta | keep #### | Sub-subsection — hierarchy appears consistent. |
| 157 | H4 | Kolekta | keep #### | Sub-subsection — hierarchy appears consistent. |
| 161 | H4 | Kolekta | keep #### | Sub-subsection — hierarchy appears consistent. |
| 165 | H4 | Modlitwa nad darami | keep #### | Sub-subsection — hierarchy appears consistent. |
| 169 | H4 | Modlitwa po Komunii | keep #### | Sub-subsection — hierarchy appears consistent. |
| 173 | H4 | Kolekta | keep #### | Sub-subsection — hierarchy appears consistent. |
| 177 | H4 | Modlitwa nad darami | keep #### | Sub-subsection — hierarchy appears consistent. |
| 181 | H4 | Modlitwa po Komunii | keep #### | Sub-subsection — hierarchy appears consistent. |
| 185 | H4 | Kolekta | keep #### | Sub-subsection — hierarchy appears consistent. |
| 189 | H4 | Modlitwa nad darami | keep #### | Sub-subsection — hierarchy appears consistent. |
| 193 | H4 | Modlitwa po Komunii | keep #### | Sub-subsection — hierarchy appears consistent. |
| 197 | H4 | Kolekta | keep #### | Sub-subsection — hierarchy appears consistent. |
| 201 | H4 | Kolekta | keep #### | Sub-subsection — hierarchy appears consistent. |
| 205 | H4 | Modlitwa nad darami | keep #### | Sub-subsection — hierarchy appears consistent. |
| 209 | H4 | Modlitwa po Komunii | keep #### | Sub-subsection — hierarchy appears consistent. |
| 213 | H4 | Kolekta | keep #### | Sub-subsection — hierarchy appears consistent. |
| 217 | H4 | Modlitwa nad darami | keep #### | Sub-subsection — hierarchy appears consistent. |
| 221 | H4 | Modlitwa po Komunii | keep #### | Sub-subsection — hierarchy appears consistent. |
| 225 | H4 | Kolekta | keep #### | Sub-subsection — hierarchy appears consistent. |
| 229 | H4 | Kolekta | keep #### | Sub-subsection — hierarchy appears consistent. |
| 233 | H4 | Kolekta | keep #### | Sub-subsection — hierarchy appears consistent. |
| 237 | H4 | Modlitwa nad darami | keep #### | Sub-subsection — hierarchy appears consistent. |
| 241 | H4 | Modlitwa po Komunii | keep #### | Sub-subsection — hierarchy appears consistent. |

#### `content/11-msze-za-zmarlych/05-pogrzeby-dzieci.md` (12 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Msze w czasie pogrzebów dzieci | keep # | File title — sole H1 per convention. |
| 3 | H3 | 41. MSZA W CZASIE POGRZEBU DZIECKA OCHRZCZONEGO | keep ### | Subsection — hierarchy appears consistent. |
| 5 | H4 | Antyfona na wejście | keep #### | Sub-subsection — hierarchy appears consistent. |
| 10 | H4 | Kolekta | keep #### | Sub-subsection — hierarchy appears consistent. |
| 14 | H4 | Modlitwa nad darami | keep #### | Sub-subsection — hierarchy appears consistent. |
| 22 | H4 | Antyfona na Komunię | keep #### | Sub-subsection — hierarchy appears consistent. |
| 28 | H4 | Modlitwa po Komunii | keep #### | Sub-subsection — hierarchy appears consistent. |
| 36 | H4 | Antyfona na wejście | keep #### | Sub-subsection — hierarchy appears consistent. |
| 43 | H4 | Kolekta | keep #### | Sub-subsection — hierarchy appears consistent. |
| 47 | H4 | Modlitwa nad darami | keep #### | Sub-subsection — hierarchy appears consistent. |
| 51 | H4 | Antyfona na Komunię | keep #### | Sub-subsection — hierarchy appears consistent. |
| 58 | H4 | Modlitwa po Komunii | keep #### | Sub-subsection — hierarchy appears consistent. |

#### `content/11-msze-za-zmarlych/06-dla-niektorych-kosciolow.md` (33 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Msze dla niektórych kościołów | keep # | File title — sole H1 per convention. |
| 3 | H3 | NAJŚWIĘTSZEJ MARYI PANNY, MATKI DOBREJ RADY | keep ### | Subsection — hierarchy appears consistent. |
| 5 | H4 | Antyfona na wejście | keep #### | Sub-subsection — hierarchy appears consistent. |
| 13 | H4 | Kolekta | keep #### | Sub-subsection — hierarchy appears consistent. |
| 17 | H4 | Modlitwa nad darami | keep #### | Sub-subsection — hierarchy appears consistent. |
| 23 | H4 | Antyfona na Komunię | keep #### | Sub-subsection — hierarchy appears consistent. |
| 30 | H4 | Modlitwa po Komunii | keep #### | Sub-subsection — hierarchy appears consistent. |
| 34 | H4 | Antyfona na wejście | keep #### | Sub-subsection — hierarchy appears consistent. |
| 39 | H4 | Kolekta | keep #### | Sub-subsection — hierarchy appears consistent. |
| 43 | H4 | Modlitwa nad darami | keep #### | Sub-subsection — hierarchy appears consistent. |
| 47 | H4 | Antyfona na Komunię | keep #### | Sub-subsection — hierarchy appears consistent. |
| 54 | H4 | Modlitwa po Komunii | keep #### | Sub-subsection — hierarchy appears consistent. |
| 58 | H3 | NAJŚWIĘTSZEJ MARYI PANNY, KRÓLOWEJ APOSTOŁÓW | keep ### | Subsection — hierarchy appears consistent. |
| 60 | H4 | Antyfona na wejście | keep #### | Sub-subsection — hierarchy appears consistent. |
| 65 | H4 | Kolekta | keep #### | Sub-subsection — hierarchy appears consistent. |
| 69 | H4 | Modlitwa nad darami | keep #### | Sub-subsection — hierarchy appears consistent. |
| 75 | H4 | Antyfona na Komunię | keep #### | Sub-subsection — hierarchy appears consistent. |
| 84 | H4 | Modlitwa po Komunii | keep #### | Sub-subsection — hierarchy appears consistent. |
| 88 | H4 | Antyfona na wejście | keep #### | Sub-subsection — hierarchy appears consistent. |
| 95 | H4 | Kolekta | keep #### | Sub-subsection — hierarchy appears consistent. |
| 99 | H4 | Modlitwa nad darami | keep #### | Sub-subsection — hierarchy appears consistent. |
| 105 | H4 | Antyfona na Komunię | keep #### | Sub-subsection — hierarchy appears consistent. |
| 113 | H4 | Modlitwa po Komunii | keep #### | Sub-subsection — hierarchy appears consistent. |
| 117 | H4 | Antyfona na wejście | keep #### | Sub-subsection — hierarchy appears consistent. |
| 122 | H4 | Kolekta | keep #### | Sub-subsection — hierarchy appears consistent. |
| 126 | H4 | Modlitwa nad darami | keep #### | Sub-subsection — hierarchy appears consistent. |
| 130 | H4 | Antyfona na Komunię | keep #### | Sub-subsection — hierarchy appears consistent. |
| 137 | H4 | Modlitwa po Komunii | keep #### | Sub-subsection — hierarchy appears consistent. |
| 141 | H4 | Antyfona na wejście | keep #### | Sub-subsection — hierarchy appears consistent. |
| 148 | H4 | Kolekta | keep #### | Sub-subsection — hierarchy appears consistent. |
| 152 | H4 | Modlitwa nad darami | keep #### | Sub-subsection — hierarchy appears consistent. |
| 156 | H4 | Antyfona na Komunię | keep #### | Sub-subsection — hierarchy appears consistent. |
| 163 | H4 | Modlitwa po Komunii | keep #### | Sub-subsection — hierarchy appears consistent. |

### `12-dodatek/`

#### `content/12-dodatek/01-dodatek.md` (6 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Dodatek | keep # | File title — sole H1 per convention. |
| 68 | H2 | WIELKI CZWARTEK WIECZERZY PAŃSKIEJ WIECZORNA MSZA ŚWIĘTA On to w dzień… | keep ## | Major section — hierarchy appears consistent. |
| 118 | H2 | ZAKOŃCZENIE MODLITWY EUCHARYSTYCZNEJ | keep ## | Major section — hierarchy appears consistent. |
| 124 | H2 | OBRZĘDY WSTĘPNE | keep ## | Major section — hierarchy appears consistent. |
| 169 | H2 | OBRZĘDY ZAKOŃCZENIA | keep ## | Major section — hierarchy appears consistent. |
| 226 | H2 | MSZE ZA ZMARŁYCH | keep ## | Major section — hierarchy appears consistent. |

### `13-lacina/`

#### `content/13-lacina/00-index.md` (1 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Ordo Missae (łacina) | keep # | File title — sole H1 per convention. |

#### `content/13-lacina/01-ordo-cum-populo.md` (12 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Ordo Missae cum populo (łacina) | keep # | File title — sole H1 per convention. |
| 3 | H2 | RITUS INITIALES | keep ## | Major section — hierarchy appears consistent. |
| 22 | H3 | V. Kýrie, eléison. | keep ### | Subsection — hierarchy appears consistent. |
| 26 | H3 | V. Christe, eléison. | keep ### | Subsection — hierarchy appears consistent. |
| 30 | H3 | V. Kýrie, eléison. | keep ### | Subsection — hierarchy appears consistent. |
| 34 | H2 | LITURGIA VERBI | keep ## | Major section — hierarchy appears consistent. |
| 68 | H2 | LITURGIA EUCHARISTICA | keep ## | Major section — hierarchy appears consistent. |
| 72 | H3 | V. Dóminus vobíscum. | keep ### | Subsection — hierarchy appears consistent. |
| 76 | H3 | V. Sursum corda. | keep ### | Subsection — hierarchy appears consistent. |
| 80 | H3 | V. Grátias agámus Dómino Deo nostro. | keep ### | Subsection — hierarchy appears consistent. |
| 95 | H2 | RITUS COMMUNIONIS | keep ## | Major section — hierarchy appears consistent. |
| 127 | H2 | RITUS CONCLUSIONIS | keep ## | Major section — hierarchy appears consistent. |

#### `content/13-lacina/02-ordo-sine-populo.md` (38 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Ordo Missae sine populo (łacina) | keep # | File title — sole H1 per convention. |
| 3 | H2 | RITUS INITIALES | keep ## | Major section — hierarchy appears consistent. |
| 7 | H2 | LITURGIA VERBI | keep ## | Major section — hierarchy appears consistent. |
| 11 | H2 | LITURGIA EUCHARISTICA | keep ## | Major section — hierarchy appears consistent. |
| 15 | H2 | RITUS CONCLUSIONIS | keep ## | Major section — hierarchy appears consistent. |
| 19 | H3 | V. Dóminus vobiscum. R. Et cum spiritu tuo. | keep ### | Subsection — hierarchy appears consistent. |
| 21 | H3 | V. Sursum corda. R. Habémus ad Dóminum. | keep ### | Subsection — hierarchy appears consistent. |
| 23 | H3 | V. Gratias agámus Dómino Deo nostro. | keep ### | Subsection — hierarchy appears consistent. |
| 27 | H3 | V. Dóminus vobiscum. R. Et cum spiritu tuo. | keep ### | Subsection — hierarchy appears consistent. |
| 29 | H3 | V. Sursum corda. R. Habémus ad Dóminum. | keep ### | Subsection — hierarchy appears consistent. |
| 31 | H3 | V. Gratias agámus Dómino Deo nostro. | keep ### | Subsection — hierarchy appears consistent. |
| 35 | H3 | V. Dóminus vobiscum. R. Et cum spiritu tuo. | keep ### | Subsection — hierarchy appears consistent. |
| 37 | H3 | V. Sursum corda. R. Habémus ad Dóminum. | keep ### | Subsection — hierarchy appears consistent. |
| 39 | H3 | V. Gratias agámus Dómino Deo nostro. | keep ### | Subsection — hierarchy appears consistent. |
| 43 | H3 | V. Dóminus vobiscum. R. Et cum spiritu tuo. | keep ### | Subsection — hierarchy appears consistent. |
| 45 | H3 | V. Sursum corda. R. Habémus ad Dóminum. | keep ### | Subsection — hierarchy appears consistent. |
| 47 | H3 | V. Gratias agámus Dómino Deo nostro. | keep ### | Subsection — hierarchy appears consistent. |
| 51 | H3 | V. Dóminus vobiscum. R. Et cum spiritu tuo. | keep ### | Subsection — hierarchy appears consistent. |
| 53 | H3 | V. Sursum corda. R. Habémus ad Dóminum. | keep ### | Subsection — hierarchy appears consistent. |
| 55 | H3 | V. Gratias agámus Dómino Deo nostro. | keep ### | Subsection — hierarchy appears consistent. |
| 59 | H3 | V. Dóminus vobiscum. R. Et cum spiritu tuo. | keep ### | Subsection — hierarchy appears consistent. |
| 61 | H3 | V. Sursum corda. R. Habémus ad Dóminum. | keep ### | Subsection — hierarchy appears consistent. |
| 63 | H3 | V. Gratias agámus Dómino Deo nostro. | keep ### | Subsection — hierarchy appears consistent. |
| 67 | H3 | V. Dóminus vobiscum. R. Et cum spiritu tuo. | keep ### | Subsection — hierarchy appears consistent. |
| 69 | H3 | V. Sursum corda. R. Habémus ad Dóminum. | keep ### | Subsection — hierarchy appears consistent. |
| 71 | H3 | V. Gratias agámus Dómino Deo nostro. | keep ### | Subsection — hierarchy appears consistent. |
| 75 | H3 | V. Dóminus vobiscum. R. Et cum spiritu tuo. | keep ### | Subsection — hierarchy appears consistent. |
| 77 | H3 | V. Sursum corda. R. Habémus ad Dóminum. | keep ### | Subsection — hierarchy appears consistent. |
| 79 | H3 | V. Gratias agámus Dómino Deo nostro. | keep ### | Subsection — hierarchy appears consistent. |
| 83 | H3 | V. Dóminus vobiscum. R. Et cum spiritu tuo. | keep ### | Subsection — hierarchy appears consistent. |
| 85 | H3 | V. Sursum corda. R. Habémus ad Dóminum. | keep ### | Subsection — hierarchy appears consistent. |
| 87 | H3 | V. Gratias agámus Dómino Deo nostro. | keep ### | Subsection — hierarchy appears consistent. |
| 91 | H3 | V. Dóminus vobiscum. R. Et cum spiritu tuo. | keep ### | Subsection — hierarchy appears consistent. |
| 93 | H3 | V. Sursum corda. R. Habémus ad Dóminum. | keep ### | Subsection — hierarchy appears consistent. |
| 95 | H3 | V. Gratias agámus Dómino Deo nostro. | keep ### | Subsection — hierarchy appears consistent. |
| 99 | H3 | V. Dóminus vobiscum. R. Et cum spiritu tuo. | keep ### | Subsection — hierarchy appears consistent. |
| 101 | H3 | V. Sursum corda. R. Habémus ad Dóminum. | keep ### | Subsection — hierarchy appears consistent. |
| 103 | H3 | V. Gratias agámus Dómino Deo nostro. | keep ### | Subsection — hierarchy appears consistent. |

### `99-spis-tresci/`

#### `content/99-spis-tresci/01-spis-tresci.md` (39 headings, OK)

| Line | Level | Text | Decision | Justification |
|-----:|------:|------|----------|---------------|
| 1 | H1 | Spis treści | keep # | File title — sole H1 per convention. |
| 3 | H2 | DOKUMENTY WSTĘPNE | keep ## | Major section — hierarchy appears consistent. |
| 10 | H3 | Ogólne wprowadzenie do Mszału rzymskiego | keep ### | Subsection — hierarchy appears consistent. |
| 60 | H2 | MSZE ROKU LITURGICZNEGO | keep ## | Major section — hierarchy appears consistent. |
| 71 | H2 | OBRZĘDY MSZY ŚWIĘTEJ | keep ## | Major section — hierarchy appears consistent. |
| 90 | H2 | MSZE WŁASNE O ŚWIĘTYCH | keep ## | Major section — hierarchy appears consistent. |
| 105 | H2 | MSZE WSPÓLNE | keep ## | Major section — hierarchy appears consistent. |
| 107 | H3 | I. Msze wspólne w rocznicę poświęcenia kościoła | keep ### | Subsection — hierarchy appears consistent. |
| 112 | H3 | II. Msze wspólne o Najświętszej Maryi Pannie | keep ### | Subsection — hierarchy appears consistent. |
| 121 | H3 | III. Msze wspólne o męczennikach | keep ### | Subsection — hierarchy appears consistent. |
| 137 | H3 | IV. Msze wspólne o pasterzach | keep ### | Subsection — hierarchy appears consistent. |
| 152 | H3 | V. Msze wspólne o doktorach Kościoła | keep ### | Subsection — hierarchy appears consistent. |
| 157 | H3 | VI. Msze wspólne o dziewicach | keep ### | Subsection — hierarchy appears consistent. |
| 164 | H3 | VII. Msze wspólne o świętych mężczyznach i kobietach | keep ### | Subsection — hierarchy appears consistent. |
| 180 | H2 | MSZE OBRZĘDOWE | keep ## | Major section — hierarchy appears consistent. |
| 182 | H3 | I. Msze przy udzielaniu sakramentów wtajemniczenia chrześcijańskiego | keep ### | Subsection — hierarchy appears consistent. |
| 189 | H3 | II. Msza przy udzielaniu święceń | keep ### | Subsection — hierarchy appears consistent. |
| 193 | H3 | III. Msza przy udzielaniu Wiatyku | keep ### | Subsection — hierarchy appears consistent. |
| 197 | H3 | IV. Msze za małżonków | keep ### | Subsection — hierarchy appears consistent. |
| 199 | H4 | A. Przy zawarciu małżeństwa | keep #### | Sub-subsection — hierarchy appears consistent. |
| 205 | H4 | B. W rocznicę małżeństwa | keep #### | Sub-subsection — hierarchy appears consistent. |
| 211 | H3 | V. Msza przy udzielaniu błogosławieństwa opatowi lub ksieni | keep ### | Subsection — hierarchy appears consistent. |
| 215 | H3 | VI. Msza na konsekrację dziewic | keep ### | Subsection — hierarchy appears consistent. |
| 219 | H3 | VII. Msza na śluby zakonne | keep ### | Subsection — hierarchy appears consistent. |
| 227 | H3 | VIII. Msze na poświęcenie kościoła i ołtarza | keep ### | Subsection — hierarchy appears consistent. |
| 232 | H2 | MSZE I MODLITWY W RÓŻNYCH POTRZEBACH | keep ## | Major section — hierarchy appears consistent. |
| 234 | H3 | I. Życie Kościoła | keep ### | Subsection — hierarchy appears consistent. |
| 262 | H3 | II. Życie społeczności świeckiej | keep ### | Subsection — hierarchy appears consistent. |
| 273 | H3 | III. Różne okoliczności życia publicznego | keep ### | Subsection — hierarchy appears consistent. |
| 294 | H3 | VI. Szczególne potrzeby | keep ### | Subsection — hierarchy appears consistent. |
| 305 | H2 | [MSZE WOTYWNE](../10-msze-wotywne/00-index.md) | keep ## | Major section — hierarchy appears consistent. |
| 331 | H2 | [MSZE ZA ZMARŁYCH](../11-msze-za-zmarlych/00-index.md) | keep ## | Major section — hierarchy appears consistent. |
| 333 | H3 | [I. Msze pogrzebowe](../11-msze-za-zmarlych/01-msze-pogrzebowe.md) | keep ### | Subsection — hierarchy appears consistent. |
| 340 | H3 | [II. Msze w rocznicę śmierci lub pogrzebu](../11-msze-za-zmarlych/02-r… | keep ### | Subsection — hierarchy appears consistent. |
| 348 | H3 | [III. Msze w różne wspomnienia zmarłych](../11-msze-za-zmarlych/03-wsp… | keep ### | Subsection — hierarchy appears consistent. |
| 356 | H3 | [IV. Modlitwy za zmarłych](../11-msze-za-zmarlych/04-modlitwy-za-zmarl… | keep ### | Subsection — hierarchy appears consistent. |
| 385 | H3 | [V. Msze w czasie pogrzebów dzieci](../11-msze-za-zmarlych/05-pogrzeby… | keep ### | Subsection — hierarchy appears consistent. |
| 390 | H2 | [MSZE DLA NIEKTÓRYCH KOŚCIOŁÓW](../11-msze-za-zmarlych/06-dla-niektory… | keep ## | Major section — hierarchy appears consistent. |
| 399 | H2 | DODATEK | keep ## | Major section — hierarchy appears consistent. |

## Prevention

- `fix_ordo_missae_heading_hierarchy()` — Ordo 01/04/07 hierarchy, preface rubrics
- `fix_collection_heading_hierarchy()` — Roman ## / mass ### / part #### in 07–10
- `demote_numbered_paragraph_headings()` — KL norms in OWMR/normy
- `fix_misc_heading_issues()` — hagiography, kalendarz table, preface rubrics
- `scripts/generate_heading_qa.py --fix` — audit, fix, and regenerate `QA_HEADINGS.md`
- `patch_heading_hierarchy()` runs in `scripts/post_patch.py` pipeline
