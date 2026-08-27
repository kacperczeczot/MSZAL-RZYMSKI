[Strona główna](../../README.md) > [Dokumentacja](../README.md) > [ADR](README.md) > [ADR 0001](0001-markdown-extraction-pipeline.md)

---

# ADR 0001: Ekstrakcja do Markdown z Zachowaniem Rubryk i Struktury Liturgicznej

* **Status:** Zaakceptowany
* **Data:** 2026-07-14
* **Autorzy:** Kacper Czeczot

---

## Kontekst
Cyfryzacja pełnego *Mszału Rzymskiego dla diecezji polskich (1986)* ze skanu PDF wymagała zachowania ścisłej wierności liturgicznej, poprawnego formatowania rubryk (*kursywa*), modlitw kapłańskich i odpowiedzi wiernych (**W.**) oraz podziału na 90 logicznych plików Markdown.

## Decyzja
1. **Pipeline Ekstrakcji w Pythonie (`scripts/`):** Ekstrakcja tekstu przez `pymupdf` (PyMuPDF), segmentacja i formatowanie z zachowaniem numeracji stron oryginalnego wydania.
2. **Pliki Markdown w `docs/content/`:** 90 modularnych plików zgodnych ze spisem treści (`docs/spis-tresci.md`).
3. **Automatyczna Walidacja (`scripts/validate.py`):** Weryfikacja liczby 626 kolekt, kontrola wyrywkowa i audyt przypisów.

## Konsekwencje
### Pozytywne:
- 100% spójności tekstu ze skanem oficjalnego wydania.
- Teksty łatwe do indeksowania, przeszukiwania i konwersji do EPUB/aplikacji webowych.
