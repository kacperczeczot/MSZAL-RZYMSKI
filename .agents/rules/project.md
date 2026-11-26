---
name: Reguły Domenowe Mszał Rzymski 1986
description: Standardy edycji i walidacji tekstów liturgicznych Mszału Rzymskiego.
trigger: always_on
---

# Reguły Domenowe: Mszał Rzymski (1986)

Projekt stanowi ustandaryzowaną cyfrową edycję tekstów liturgicznych *Mszału Rzymskiego dla diecezji polskich (1986)*.

---

## 1. Wymogi dla Tekstów Liturgicznych (`docs/content/`)
- Wierność ze skanem oficjalnego wydania (`data/raw/`).
- Rubryki liturgiczne zapisywane kursywą (`*rubryka*`).
- Odpowiedzi wiernych oznaczane pogrubionym **W.**, wezwania kapłana przez **K.**
- Wszystkie modyfikacje tekstów muszą zachować 100% zgodności w teście `python3 scripts/validate.py`.

---

## 2. Standardy DevEx
Projekt bezwzględnie przestrzega reguł czystości root i Kanonu Root zdefiniowanego w:
👉 **[devex-standards](https://github.com/kacperczeczot/devex-standards)**
