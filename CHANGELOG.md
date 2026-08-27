# Dziennik Zmian (Changelog)

Wszystkie istotne zmiany w projekcie są dokumentowane w tym pliku zgodnie ze standardem [Keep a Changelog](https://keepachangelog.com/pl/1.1.0/) oraz [Semantic Versioning](https://semver.org/lang/pl/).

---

## [Unreleased]

### Added
- Dostosowanie repozytorium do standardów DevEx (Single-App).
- Struktura dokumentacji `docs/` z certyfikatem `docs/STANDARDS.md` i rejestrem `docs/adr/`.
- Pliki konfiguracyjne: `.editorconfig`, `.agents/rules/project.md`, `.github/pull_request_template.md`.

### Changed
- Reorganizacja struktury do Kanonu Root:
  - Wyciągnięcie podkatalogu `mszal-1986/` do root.
  - `content/` ➡️ `docs/content/` (z nagłówkami Breadcrumbs).
  - `SPIS-TRESCI.md` ➡️ `docs/spis-tresci.md`.
  - `Mszał-rzymski...pdf` ➡️ `data/raw/`.
- Zaktualizowanie ścieżek w `scripts/common.py` i `scripts/validate.py`.

---

## [1.0.0] - 2026-07-14

### Added
- Pełna baza 90 rozdziałów Mszału Rzymskiego 1986 w formacie Markdown.
- Skrypty automatycznej ekstrakcji i walidacji 626 kolekt liturgicznych.
