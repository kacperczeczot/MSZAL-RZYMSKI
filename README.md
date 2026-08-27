# Mszał Rzymski dla Diecezji Polskich (1986) — Baza Markdown

> Kompletna, cyfrowa edycja oficjalnego wydania *Mszału Rzymskiego dla diecezji polskich (1986)* w formacie Markdown z zachowaniem rubryk, numeracji stron oraz modularnej struktury.

---

## 1. Nawigacja po tekstach liturgicznych


| Dokument / Sekcja | Opis |
| :--- | :--- |
| [Baza Dokumentacji (`docs/README.md`)](docs/README.md) | Centralny hub dokumentacyjny projektu |
| [Spis Treści Mszału (`docs/spis-tresci.md`)](docs/spis-tresci.md) | Kanoniczny spis 14 części i 90 formularzy |
| [Rozdziały Mszału (`docs/content/`)](docs/content/README.md) | 90 plików Markdown z formularzami liturgicznymi |
| [Reguły AI Projektu (`.agents/rules/project.md`)](.agents/rules/project.md) | Wytyczne domenowe dla asystentów AI |

---

## 2. Mapa Repozytorium

* 📁 [**`docs/`**](docs/README.md) — Teksty Mszału (`content/`), spis treści i dokumentacja.
* 📁 [**`data/`**](data/README.md) — Surowy skan PDF (`data/raw/`) oraz metadane segmentacji (`catalog.yaml`).
* 📁 [**`scripts/`**](scripts/README.md) — Pipeline ekstrakcji, formatowania i walidacji w Pythonie.

---

## 3. Uruchomienie Walidacji

```bash
# Instalacja zależności
pip install -r requirements.txt

# Uruchomienie pełnego testu walidacji (90 plików, 626 kolekt, 13 spot-checków)
python3 scripts/validate.py
```
