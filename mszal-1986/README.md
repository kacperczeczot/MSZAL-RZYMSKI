# Msza? Rzymski dla diecezji polskich (1986) — baza Markdown

Cyfrowa baza tre?ci *Msza?u rzymskiego dla diecezji polskich* (Wydawnictwo Pallottinum, Pozna? 1986), wyekstrahowana z PDF do plików Markdown z metadanymi YAML.

## Uwaga prawna

Tre?? nale?y do **Konferencji Episkopatu Polski** (copyright 1986). Niniejsze repozytorium s?u?y wy??cznie **u?yciu prywatnemu, liturgicznemu i badawczemu**. Nie jest to oficjalne wydanie ani zamiennik druku msza?u.

## ?ród?o

- Plik PDF: `../Msza?-rzymski-dla-diecezji-polskich-1986.pdf` (1398 stron, nie do??czany do repo)
- Warstwa tekstowa (PyMuPDF), nie skan OCR

## Struktura katalogów

Korpus sk?ada si? z **50 plików Markdown** w katalogu `content/`:

```
content/
??? 00-wstep.md
??? 01-owmr/
?   ??? 01-wstep.md
?   ??? 02-rozdzial-i.md … 09-rozdzial-viii.md
??? 02-normy-roku-liturgicznego.md
??? 03-kalendarz-diecezji-polskich.md
??? 04-msze-czasu/          (01-adwent.md … 08-uroczystosci-ruchome.md)
??? 05-ordo-missae/         (01-obrzedy-wstepne-i-slowo.md … 07-uroczyste-blogoslawienstwa.md)
??? 06-sanctorum/           (01-styczen.md … 12-grudzien.md)
??? 07-msze-wspolne.md
??? 08-msze-okolicznosciowe/ (01-zycie-kosciola.md … 04-potrzeby-szczegolne.md)
??? 09-msze-wotywne.md
??? 10-msze-za-zmarlych.md
??? 11-dodatek.md
??? 12-lacina/              (01-ordo-cum-populo.md, 02-ordo-sine-populo.md)
??? 99-spis-tresci.md
```

OWMR jest podzielone na osobne pliki: wst?p ogólny oraz rozdzia?y I–VIII.

Pozosta?e artefakty pipeline: `data/raw/` (JSON/JSONL), `catalog.yaml`, skrypty w `scripts/`.

## Pipeline

```bash
cd mszal-1986
pip install -r requirements.txt
python scripts/run_pipeline.py
```

Kroki:

1. `extract.py` — surowy tekst ? `data/raw/pages.jsonl`
2. `segment.py` — granice sekcji ? `data/raw/segments.json`
3. `format.py` — Markdown ? `content/`
4. `post_patch.py` — poprawki trwa?e (Konstytucja, przypisy, cytaty, Ordo)
5. `build_catalog.py` — `catalog.yaml`
6. `validate.py` — liczba KOLEKT, próbka mszy, obecno?? ?aciny

## Jako??

Pe?ny raport r?cznej weryfikacji: [`QA_REVIEW.md`](QA_REVIEW.md).

Status (2026-07-14): **50/50 plików APPROVED**, 0 NEEDS_FIX. Walidacja automatyczna: 13/13 spot-checków OK.

## Konwencje Markdown

- **Frontmatter YAML**: `id`, `title`, `missal_pages`, `pdf_pages`, `languages`, `section`
- **Rubryki**: blockquote (`>`)
- **Dialog**: `**K.**` / `**W.**` w osobnych liniach
- **?acina**: `### ?acina` lub katalog `12-lacina/`
- **Przypisy**: odwo?ania inline `[^n]`, tre?? w sekcji `### Przypisy` na ko?cu pliku

## Znaki specjalne msza?u

| Znak | Znaczenie |
|------|-----------|
| `GC` | Gest kap?a?ski |
| `1K` | Kl?kni?cie |
| `2K` | Drugie kl?kni?cie |
| `†` | Znak krzy?a |
| `*` | Pauza / podzia? modlitwy |

## Znane ograniczenia

- Ekstrakcja z warstwy tekstowej PDF; rubryki „Odmawia si? Chwa?a/Wierz?” cz?sto pozostaj? inline.
- Prefacje ?piewane: podzia? sylabowy zachowany dos?ownie.
- Antyfony responsoryjne: sporadyczne linie `**K.** (O.` bez pe?nego `(O. P.`.
- OWMR: przypisy na marginesach PDF bywaj? trudne do automatycznego rozdzielenia.
