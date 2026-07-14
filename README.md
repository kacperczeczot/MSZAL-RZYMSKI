# MSZAL-RZYMSKI

Cyfrowa baza treści [*Mszału rzymskiego dla diecezji polskich*](mszal-1986/) (Pallottinum, Poznań 1986) w formacie Markdown.

Szczegóły struktury, pipeline ekstrakcji i uwaga prawna: **[mszal-1986/README.md](mszal-1986/README.md)**.

## Szybki start

```bash
cd mszal-1986
pip install -r requirements.txt
# Umieść plik PDF w katalogu głównym repozytorium (patrz .gitignore)
python scripts/run_pipeline.py
```

## Zawartość

- `mszal-1986/content/` — 50 plików Markdown (pełny mszał)
- `mszal-1986/scripts/` — pipeline ekstrakcji z PDF
- `mszal-1986/catalog.yaml` — indeks sekcji
