# QA Structure Audit — Mszał 1986

**Date:** 2026-07-14  
**Scope:** Full `content/**/*.md`, `catalog.yaml`, indexes, TOC, validation pipeline

## Phase 0 — align-folders completion

| Item | Status |
|------|--------|
| `12-msze-dla-kosciolow/` (from zmarli split) | ✅ Present |
| `13-dodatek/` / `14-lacina/` renumber | ✅ Renumbered from 12/13 |
| `08-msze-obrzedowe/` separate from wspólne | ✅ Own folder + catalog tree |
| Ordo TOC links | ✅ `05-ordo-missae/00-index.md` + spis links |
| Msze czasu `03-okres-zwykly-przed-postem` in spis | ✅ Linked in TOC + index |
| Dodatek split (6 files) | ✅ `13-dodatek/01`–`06` |
| Łacina in spis | ✅ `14-lacina/00-index.md` linked |
| `validate.py` 13/13 | ✅ Pass |

## Phase 1 — Full audit results

### 1. Structure vs spis treści

- **91** markdown files under `content/`
- **88** unique relative links in spis treści; **0** broken links
- **0** duplicate primary TOC links (one-link-per-file rule)
- All `##` / `###` linked sections resolve to existing files

### 2. Heading hierarchy (spot-check)

| Area | Sample | Status |
|------|--------|--------|
| OWMR | `01-owmr/05-rozdzial-iv.md` | ✅ `#` chapter → `##` Roman |
| Ordo | `05-ordo-missae/04-modlitwy-eucharystyczne.md` | ✅ |
| Commune | `07-msze-wspolne/04-pasterze.md` | ✅ |
| Obrzędowe | `08-msze-obrzedowe/04-malzonkowie.md` | ✅ `#### A./B.` |
| Proprium | `04-msze-czasu/01-adwent.md` | ✅ |
| TOC | `99-spis-tresci/01-spis-tresci.md` | ✅ `##` parts, `###` subsections |

### 3. Footnotes

- **0** merged `[^N]:` definition lines (after fix pass)
- **62** files with non-blocking orphan/gap issues (mostly inline blobs in normy, expected)
- OWMR IV–VII: orphan refs only in edge cases; no merged definitions

### 4. TOC formatting

- **0** `- N.` double-bullet patterns
- Correct `##` / `###` / plain / `####` levels for wspólne, obrzędowe, okolicznościowe, zmarli

### 5. catalog.yaml

- `section_count: 83` matches `sections` array length
- All catalog paths exist on disk
- Tree: `08-msze-obrzedowe` is sibling of `07-msze-wspolne` (not nested)
- **Note:** 8 navigational `00-index.md` files exist but are not catalog entries (only wotywne/zmarli/kościoły/dodatek indexes are in catalog). Intentional — indexes are navigation, not content sections.

### 6. Indexes

All multi-file folders have `00-index.md` with working relative links:

| Folder | Index |
|--------|-------|
| `01-owmr/` | ✅ |
| `04-msze-czasu/` | ✅ |
| `05-ordo-missae/` | ✅ |
| `06-sanctorum/` | ✅ |
| `07-msze-wspolne/` | ✅ |
| `08-msze-obrzedowe/` | ✅ |
| `09-msze-okolicznosciowe/` | ✅ |
| `10-msze-wotywne/` | ✅ |
| `11-msze-za-zmarlych/` | ✅ |
| `12-msze-dla-kosciolow/` | ✅ |
| `13-dodatek/` | ✅ |
| `14-lacina/` | ✅ |

Single-file folders (`00-wstep/`, `02-normy/`, `03-kalendarz/`, `99-spis-tresci/`) — no index required.

### 7. validate.py

```
Markdown files: 91
KOLEKTA: 626 PDF / 626 MD (delta 0)
Spot checks: 13/13
Latin OK: True
Merged footnotes: 0
```

### 8. post_patch.py

- `main()` runs without import errors (after restoring `split_merged_owmr_paragraphs` and `normalize_markdown_spacing` in `common.py`)
- Merged footnote fix applied to 6 files after spacing pass

## Phase 2 — Fixes applied this session

1. Restored missing `common.py` helpers: `split_merged_owmr_paragraph_line`, `split_merged_owmr_paragraphs`, `normalize_markdown_spacing`
2. Split merged footnote definitions in 6 files (wstęp, OWMR II–V, normy)
3. Ran `post_patch.main()` spacing/normalization pass (352 spacing fixes across corpus)

## Outstanding (non-blocking)

- Footnote orphan/gap warnings in 62 files — mostly normy apostolskie inline style and expected OWMR edge cases
- `00-index.md` files for OWMR/ordo/sanctorum/etc. not in `catalog.yaml` sections (navigation-only)
