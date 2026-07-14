# MSZAL-RZYMSKI

Cyfrowa baza treści [*Mszału rzymskiego dla diecezji polskich*](mszal-1986/) (Wydawnictwo Pallottinum, Poznań 1986), wyekstrahowana z PDF do plików Markdown z metadanymi YAML.

Cała treść, skrypty pipeline i artefakty budowania znajdują się w katalogu **`mszal-1986/`**.

## Uwaga prawna

Treść należy do **Konferencji Episkopatu Polski** (copyright 1986). Niniejsze repozytorium służy wyłącznie **użyciu prywatnemu, liturgicznemu i badawczemu**. Nie jest to oficjalne wydanie ani zamiennik druku mszału.

## Źródło

- Plik PDF `Mszał-rzymski-dla-diecezji-polskich-1986.pdf` (1398 stron)
- Ekstrakcja z warstwy tekstowej (PyMuPDF), nie skan OCR

## Struktura repozytorium

```
MSZAL-RZYMSKI/
├── Mszał-rzymski-dla-diecezji-polskich-1986.pdf   # lokalnie, nie w repo
├── SPIS-TRESCI.md        # spis treści (linki do mszal-1986/content/)
└── mszal-1986/
    ├── content/          # korpus Markdown
    ├── scripts/          # pipeline ekstrakcji i poprawek
    ├── data/raw/         # JSON/JSONL pośrednie
    ├── catalog.yaml      # indeks sekcji
    └── requirements.txt
```

## Struktura `content/`

Korpus (90 plików Markdown) leży w podfolderach sekcji. Spis treści: [`SPIS-TRESCI.md`](SPIS-TRESCI.md).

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
```

**Konwencja folderów:** każda sekcja ma własny podfolder. Gdy jest więcej niż jeden plik — `00-index.md` z listą linków. Gdy jest jeden plik — bez indeksu. W spisie treści tytuł główny wieloplikowej sekcji linkuje do indeksu, jednoplikowej — bezpośrednio do pliku.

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
