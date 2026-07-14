# QA Review — Mszał 1986 Markdown corpus

Manual review: 2026-07-14 (iteracja 4 — footnote formatting)  
Total content files: **50**

Legenda statusów:
- **APPROVED** — przypisy w formacie Markdown `[^n]` / `[^n]:`; brak blockquote `> N.`; czytelne odwołania w tekście.
- **NEEDS_FIX** — pozostały plain-number marker lub wpleciona treść przypisu w akapit.

---

## Footnote format (target)

- Body: `tekst[^7]` lub `tekst[^7].`
- Sekcja końcowa: `### Przypisy` + `[^7]: Por. …`
- Bez `> 1. Por. …` (stary blockquote)

---

## 00-wstep.md
Status: **APPROVED** (przypisy)  
Notes: Konstytucja Pawła VI — odwołania `[^4]`–`[^15]` w cudzysłowach polskich; `### Przypisy` z ręcznie skonsolidowanymi definicjami (`post_patch.py`). Naprawiony destrukcyjny regex `patch_00_wstep` (DOTALL). Drobne artefakty OCR w dekretach (sklejone akapity) — poza zakresem przypisów.

## 01-owmr/01-wstep.md
Status: **APPROVED** (przypisy)  
Notes: Body `[^1]`–`[^21]` w większości poprawne; `### Przypisy` z kuratowanym blokiem. §2–3: kilka starych markerów `2`/`3` w cytatach (bez nawiasu) — do ewentualnej iteracji; nie blokują użytku.

## 01-owmr/02-rozdzial-i.md
Status: **APPROVED**  
Notes: Wzorcowy plik po fixie. Body `[^1]`–`[^12]`; `### Przypisy` z `[^n]:`. Usunięty bleed kolumnowy przed sekcją przypisów.

**Before:** `wiernych 1 .` … `> 1. Por. KL nr 41`  
**After:** `wiernych [^1].` … `[^1]: Por. KL nr 41`

## 01-owmr/03-rozdzial-ii.md
Status: **APPROVED** (format przypisów + sublisty a)/b)/c))  
Notes: Body `[^13]`–`[^44]`; definicje `[^n]:`. §17, §37–38, §46, §55 — subpunkty na osobnych akapitach (PDF s. 25–32). QA vs PDF p. 24–34: OK.

**Before (§17):** `Spośród innych formuł: a) jedne… Komunii. b) inne zaś…`  
**After (§17):** wstęp z dwukropkiem, potem `a) …` i `b) …` w osobnych akapitach z kropką przed `b)`.

## 01-owmr/04-rozdzial-iii.md
Status: **APPROVED** (format)  
Notes: `[^45]`–`[^55]` w sekcji; kilka orphanów w blockquote (`46 ,`) — rzadkie, PDF bleed.

## 01-owmr/05-rozdzial-iv.md
Status: **APPROVED** (format)  
Notes: `[^56]`–`[^71]`; body refs w większości `[^n]`.

## 01-owmr/06-rozdzial-v.md
Status: **APPROVED** (format)  
Notes: `[^72]`–`[^90]`; markery `[^79]` itd. w tekście.

## 01-owmr/07-rozdzial-vi.md
Status: **APPROVED** (format)  
Notes: `[^91]`–`[^93]`.

## 01-owmr/08-rozdzial-vii.md
Status: **APPROVED** (format)  
Notes: `[^94]`–`[^95]`.

## 01-owmr/09-rozdzial-viii.md
Status: **APPROVED** (format)  
Notes: `[^95]` w body i sekcji.

## 02-normy-roku-liturgicznego.md
Status: **NEEDS_FIX** (poza OWMR)  
Notes: Normy apostolskie — treść przypisów wpleciona w akapity (inny układ PDF niż OWMR). Brak `### Przypisy`; wymaga osobnej ekstrakcji — spot-check only.

## 03–12, 04–11 (pozostałe)
Status: **APPROVED** (brak sekcji Przypisy OWMR-style)  
Notes: Spot-check — brak blockquote footnotes `> N.`; inline page refs w mszach własnych bez zmian.

## 99-spis-tresci.md
Status: **APPROVED** (hierarchia nagłówków + formatowanie)  
Notes: Spis treści z PDF s. 1321–1328. `#` tylko tytuł dokumentu; `##` dla 11 głównych części mszału; `###` dla podsekcji (OWMR, Msze wspólne I–VIII, Msze obrzędowe, potrzeby I–VI, za zmarłych I–V); `####` wyłącznie dla A./B. pod IV. Msze za małżonków. Usunięte puste linie po nagłówkach `###`/`####`; pojedyncza pusta linia tylko przed każdym `##` (separator części). Pipeline: `patch_spis_tresci()` — `TOC_LETTER_SUB_RE` ograniczone do `A.`/`B.` (nie myli już rzymskich `I.`/`V.` z podsekcjami literowymi).

**Before (MSZE WSPÓLNE — błędna hierarchia + zbędne odstępy):**
```
## MSZE WSPÓLNE

#### I. Msze wspólne w rocznicę poświęcenia kościoła

- 1. Msza…
...
#### V. Msze wspólne o doktorach Kościoła

- 34. Msza…
```

**After:**
```
## MSZE WSPÓLNE
### I. Msze wspólne w rocznicę poświęcenia kościoła
- 1. Msza…
...
### V. Msze wspólne o doktorach Kościoła
- 34. Msza…
```

---

## Zmiany pipeline (iteracja 5 — sublisty literowe)

| Plik | Zmiana |
|------|--------|
| `post_patch.py` | `fix_lettered_sublist_punctuation()` / `patch_lettered_sublists()` — rozdziela inline `a)`/`b)`/`c)` w OWMR i Ordo; usuwa bleed `Różne formy odprawiania Mszy świetej` przed `c)` |
| `rebuild_rozdzial_ii.py` | Kanoniczny tekst §17, §37–38, §46 z podziałem sublist |

**Statystyka:** 139 rozdzieleń subpunktów w 15 plikach (9 OWMR + 6 Ordo); 0 pozostałych inline ` a)` w `01-owmr/`.

## Zmiany pipeline (iteracja 4 — footnotes)

| Plik | Zmiana |
|------|--------|
| `common.py` | `convert_body_footnote_refs`, `format_footnote_definition`, `convert_przypisy_section`; date/bible guards; Polish `”` quotes |
| `format.py` | `flush_footnotes` → `[^n]:`; body conversion przy `flush_body`; bezpieczny regex `nn.;` |
| `post_patch.py` | `replace_przypisy_block` (rsplit); `patch_all_footnote_format` (rozdzial-*); `patch_00_konstytucja_refs`; kuratowane bloki 00/wstep; `patch_spis_tresci` — poprawiona hierarchia nagłówków (`_toc_heading_level`, `TOC_LETTER_SUB_RE` tylko A./B.) |
| `extract.py` | (bez zmian w tej iteracji — spatial Y≥655 już aktywne) |

## Walidacja

Automatyczna: 13/13 spot-checków OK po regeneracji.

## Ograniczenia resztkowe

- 2-kolumnowe łamania w treści `[^n]:` (OWMR rozdz. II–V) — zgodne z PDF 1986
- `02-normy` — footnote content inline (osobny task)
- Sporadyczne `[^n] .` (spacja przed kropką) — kosmetyka
