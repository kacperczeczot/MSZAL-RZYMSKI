# MSZAL-RZYMSKI

Cyfrowa baza treści [*Mszału rzymskiego dla diecezji polskich*](mszal-1986/) (Wydawnictwo Pallottinum, Poznań 1986), wyekstrahowana z PDF do plików Markdown z metadanymi YAML.

Cała treść, skrypty pipeline i artefakty budowania znajdują się w katalogu **`mszal-1986/`**.

## Uwaga prawna

Treść należy do **Konferencji Episkopatu Polski** (copyright 1986). Niniejsze repozytorium służy wyłącznie **użyciu prywatnemu, liturgicznemu i badawczemu**. Nie jest to oficjalne wydanie ani zamiennik druku mszału.

## Źródło

- Plik PDF: `Mszał-rzymski-dla-diecezji-polskich-1986.pdf` w katalogu głównym repozytorium (1398 stron, nie dołączany do repo — patrz `.gitignore`)
- Ekstrakcja z warstwy tekstowej (PyMuPDF), nie skan OCR

## Szybki start

```bash
cd mszal-1986
pip install -r requirements.txt
# Umieść plik PDF w katalogu głównym repozytorium (patrz .gitignore)
python scripts/run_pipeline.py
```

## Struktura repozytorium

```
MSZAL-RZYMSKI/
├── Mszał-rzymski-dla-diecezji-polskich-1986.pdf   # lokalnie, nie w repo
└── mszal-1986/
    ├── content/          # korpus Markdown
    ├── scripts/          # pipeline ekstrakcji i poprawek
    ├── data/raw/         # JSON/JSONL pośrednie
    ├── catalog.yaml      # indeks sekcji
    ├── QA_REVIEW.md      # raport ręcznej weryfikacji
    └── requirements.txt
```

## Struktura `content/`

Korpus (91 plików Markdown) leży w podfolderach sekcji:

```
content/
├── 00-wstep/
├── 01-owmr/
├── 02-normy-roku-liturgicznego/
├── 03-kalendarz-diecezji-polskich/
├── 04-msze-czasu/
├── 05-ordo-missae/
├── 06-sanctorum/
├── 07-msze-wspolne/
├── 08-msze-obrzedowe/
├── 09-msze-okolicznosciowe/
├── 10-msze-wotywne/
├── 11-msze-za-zmarlych/
├── 12-msze-dla-kosciolow/
├── 13-dodatek/
├── 14-lacina/
└── 99-spis-tresci/
```

**Konwencja folderów:** każda sekcja ma własny podfolder. Gdy jest więcej niż jeden plik — `00-index.md` z listą linków. Gdy jest jeden plik — bez indeksu. W spisie treści tytuł główny wieloplikowej sekcji linkuje do indeksu, jednoplikowej — bezpośrednio do pliku.

## Pipeline

Uruchamiany z katalogu `mszal-1986/`:

```bash
python scripts/run_pipeline.py
```

Kroki:

1. `extract.py` — surowy tekst → `data/raw/pages.jsonl`
2. `segment.py` — granice sekcji → `data/raw/segments.json`
3. `format.py` — Markdown → `content/`
4. `post_patch.py` — poprawki trwałe (Konstytucja, przypisy, cytaty, Ordo, indeksy folderów, spis treści)
5. `build_catalog.py` — `catalog.yaml`
6. `validate.py` — liczba KOLEKT, próbka mszy, obecność łaciny

## Jakość

Pełny raport ręcznej weryfikacji: [`mszal-1986/QA_REVIEW.md`](mszal-1986/QA_REVIEW.md).

Walidacja automatyczna (`validate.py`) sprawdza m.in. zgodność liczby KOLEKT z PDF oraz spot-checki wybranych mszy.

## Konwencje Markdown

- **Frontmatter YAML**: `id`, `title`, `missal_pages`, `pdf_pages`, `languages`, `section`
- **Rubryki**: blockquote (`>`)
- **Dialog**: `**K.**` / `**W.**` w osobnych liniach
- **Łacina**: `### Łacina` lub katalog `14-lacina/`
- **Przypisy**: odwołania inline `[^n]`, treść w sekcji `### Przypisy` na końcu pliku

## Znaki specjalne mszału

| Znak | Znaczenie |
|------|-----------|
| `GC` | Gest kapłański |
| `1K` | Klęknięcie |
| `2K` | Drugie klęknięcie |
| `†` | Znak krzyża |
| `*` | Pauza / podział modlitwy |

## Znane ograniczenia

- Ekstrakcja z warstwy tekstowej PDF; rubryki „Odmawia się Chwała/Wierzę" często pozostają inline.
- Prefacje śpiewane: podział sylabowy zachowany dosłownie.
- Antyfony responsoryjne: sporadyczne linie `**K.** (O.` bez pełnego `(O. P.`.
- OWMR: przypisy na marginesach PDF bywają trudne do automatycznego rozdzielenia.
