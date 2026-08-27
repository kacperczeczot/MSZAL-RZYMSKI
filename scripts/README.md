[Strona główna](../README.md) > [scripts](README.md)

---

# `scripts/` (Pipeline Przetwarzania i Ekstrakcji)

* **Status:** ⚪ `[OPCJONALNY]`

Katalog zawiera skrypty Pythona do automatyzacji przetwarzania tekstów Mszału:

| Skrypt | Opis |
| :--- | :--- |
| [`validate.py`](validate.py) | Główny skrypt walidacji (sprawdza 90 plików, 626 kolekt, 13 spot-checków) |
| [`audit_headings.py`](audit_headings.py) | Audyt i generowanie raportu jakości nagłówków |
| [`format.py`](format.py) | Formatowanie Markdown i rubryk |
| [`extract.py`](extract.py) | Ekstrakcja stron z pliku PDF do `data/raw/pages.jsonl` |
| [`segment.py`](segment.py) | Podział tekstu na segmenty i rozdziały |
| [`build_dodatek.py`](build_dodatek.py) | Budowanie sekcji dodatku liturgicznego |
