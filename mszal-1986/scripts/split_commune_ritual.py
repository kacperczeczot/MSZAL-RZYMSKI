#!/usr/bin/env python3
"""Split msze wspólne and msze obrzędowe into separate folders; renumber subsequent sections."""

from __future__ import annotations

import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "content"

OBRZEDOWE_MOVES = [
    ("08-sakramenty-wtajemniczenia", "01-sakramenty-wtajemniczenia"),
    ("09-swiecenia", "02-swiecenia"),
    ("10-wiatyk", "03-wiatyk"),
    ("11-malzonkowie", "04-malzonkowie"),
    ("12-blogoslawienstwo-opata", "05-blogoslawienstwo-opata"),
    ("13-konsekracja-dziewic", "06-konsekracja-dziewic"),
    ("14-sluby-zakonne", "07-sluby-zakonne"),
    ("15-poswiecenie-kosciola-oltarza", "08-poswiecenie-kosciola-oltarza"),
]

FOLDER_RENAMES = [
    ("12-lacina", "13-lacina"),
    ("11-dodatek", "12-dodatek"),
    ("10-msze-za-zmarlych", "11-msze-za-zmarlych"),
    ("09-msze-wotywne", "10-msze-wotywne"),
    ("08-msze-okolicznosciowe", "09-msze-okolicznosciowe"),
]

OBRZEDOWE_INDEX = """---
id: 08-msze-obrzedowe/00-index
title: Msze obrzędowe
missal_pages: []
pdf_pages:
- 1097
- 1145
languages:
- pl
section: ritual
---

# Msze obrzędowe

- [Msze obrzędowe — sakramenty wtajemniczenia](01-sakramenty-wtajemniczenia.md)
- [Msze obrzędowe — święcenia](02-swiecenia.md)
- [Msze obrzędowe — Wiatyk](03-wiatyk.md)
- [Msze obrzędowe — małżonkowie](04-malzonkowie.md)
- [Msze obrzędowe — błogosławieństwo opata lub ksieni](05-blogoslawienstwo-opata.md)
- [Msze obrzędowe — konsekracja dziewic](06-konsekracja-dziewic.md)
- [Msze obrzędowe — śluby zakonne](07-sluby-zakonne.md)
- [Msze obrzędowe — poświęcenie kościoła i ołtarza](08-poswiecenie-kosciola-oltarza.md)
"""

COMMUNE_INDEX = """---
id: 07-msze-wspolne/00-index
title: Msze wspólne (Commune sanctorum)
missal_pages: []
pdf_pages:
- 1035
- 1096
languages:
- pl
section: commune
---

# Msze wspólne (Commune sanctorum)

1. Ze względu na wygodę, dla poszczególnych kategorii Świętych podano wiele kompletnych formularzy mszalnych, zawierających antyfony i modlitwy.

> Kapłan może zmieniać antyfony i oracje w obrębie formularzy tej samej kategorii, aby wybrać teksty najodpowiedniejsze ze względów pastoralnych.

Ponadto w Mszach na wspomnienia Świętych, kapłan może wybrać modlitwy nad darami i po Komunii także z dnia powszedniego odpowiedniego okresu liturgicznego.

2. W Mszach wspólnych o męczennikach oraz o świętych mężczyznach i kobietach, wszystkich modlitw przewidzianych dla mężczyzn można użyć z odpowiednimi zmianami w Mszach o świętych kobietach.

3. W poszczególnych formularzach można odmawiać w liczbie mnogiej teksty przewidziane dla jednej osoby i odwrotnie.

4. Formularzy przewidzianych na określone okresy roku kościelnego lub na pewne okoliczności nie wolno używać poza tymi okresami lub okolicznościami.

5. W Okresie Wielkanocnym na końcu antyfony na wejście i na Komunię, dodaje się jedno Alleluja.

6. W uroczystości i święta na wejście można odmówić jedną z antyfon do wyboru ze strony, s. 62

- [Msze wspólne — poświęcenie kościoła](01-poswiecenie-kosciola.md)
- [Msze wspólne — Najświętsza Maryja Panna](02-maryja-panna.md)
- [Msze wspólne — męczennicy](03-meczennicy.md)
- [Msze wspólne — pasterze](04-pasterze.md)
- [Msze wspólne — doktorzy Kościoła](05-doktorzy.md)
- [Msze wspólne — dziewice](06-dziewice.md)
- [Msze wspólne — święci i antyfony](07-swieci-i-antyfony.md)
"""


def update_obrzedowe_frontmatter(text: str, old_slug: str, new_slug: str) -> str:
    old_id = f"07-msze-wspolne/{old_slug.replace('.md', '')}"
    new_id = f"08-msze-obrzedowe/{new_slug.replace('.md', '')}"
    text = text.replace(f"id: {old_id}", f"id: {new_id}")
    text = text.replace("parent: 07-msze-wspolne", "parent: 08-msze-obrzedowe")
    text = text.replace("section: commune", "section: ritual", 1)
    return text


def move_obrzedowe() -> int:
    dest_dir = CONTENT / "08-msze-obrzedowe"
    dest_dir.mkdir(exist_ok=True)
    moved = 0
    for old_name, new_name in OBRZEDOWE_MOVES:
        src = CONTENT / "07-msze-wspolne" / f"{old_name}.md"
        dst = dest_dir / f"{new_name}.md"
        text = src.read_text(encoding="utf-8")
        text = update_obrzedowe_frontmatter(text, old_name, new_name)
        dst.write_text(text, encoding="utf-8")
        src.unlink()
        moved += 1
    (dest_dir / "00-index.md").write_text(OBRZEDOWE_INDEX, encoding="utf-8")
    (CONTENT / "07-msze-wspolne" / "00-index.md").write_text(COMMUNE_INDEX, encoding="utf-8")
    return moved


def rename_folders() -> int:
    count = 0
    for old, new in FOLDER_RENAMES:
        src = CONTENT / old
        dst = CONTENT / new
        if src.exists():
            src.rename(dst)
            count += 1
    return count


def build_replacements() -> list[tuple[str, str]]:
    reps: list[tuple[str, str]] = []
    for old_name, new_name in OBRZEDOWE_MOVES:
        old_base = old_name.replace(".md", "")
        new_base = new_name.replace(".md", "")
        reps.append((f"07-msze-wspolne/{old_base}", f"08-msze-obrzedowe/{new_base}"))
        reps.append((f"content/07-msze-wspolne/{old_base}.md", f"content/08-msze-obrzedowe/{new_base}.md"))
    for old, new in FOLDER_RENAMES:
        reps.append((old, new))
        reps.append((f"content/{old}/", f"content/{new}/"))
    return reps


def apply_replacements() -> int:
    reps = build_replacements()
    # Longer keys first to avoid partial replacements.
    reps.sort(key=lambda pair: len(pair[0]), reverse=True)
    patterns = [
        ROOT / "catalog.yaml",
        ROOT / "data" / "raw" / "section_map.json",
        ROOT / "data" / "raw" / "segments.json",
        ROOT / "data" / "raw" / "validation.json",
        ROOT / "QA_HEADINGS.md",
        ROOT / "README.md",
    ]
    patterns.extend(ROOT.glob("scripts/*.py"))
    patterns.extend(CONTENT.rglob("*.md"))
    changed = 0
    for path in sorted(set(patterns)):
        if not path.is_file() or path.name == "split_commune_ritual.py":
            continue
        text = path.read_text(encoding="utf-8")
        original = text
        for old, new in reps:
            text = text.replace(old, new)
        if text != original:
            path.write_text(text, encoding="utf-8")
            changed += 1
    return changed


def patch_catalog_groups() -> None:
    path = ROOT / "catalog.yaml"
    text = path.read_text(encoding="utf-8")
    # Split 07-msze-wspolne group and insert 08-msze-obrzedowe.
    old_group = """  07-msze-wspolne:
  - 07-msze-wspolne/01-poswiecenie-kosciola
  - 07-msze-wspolne/02-maryja-panna
  - 07-msze-wspolne/03-meczennicy
  - 07-msze-wspolne/04-pasterze
  - 07-msze-wspolne/05-doktorzy
  - 07-msze-wspolne/06-dziewice
  - 07-msze-wspolne/07-swieci-i-antyfony
  - 07-msze-wspolne/08-sakramenty-wtajemniczenia
  - 07-msze-wspolne/09-swiecenia
  - 07-msze-wspolne/10-wiatyk
  - 07-msze-wspolne/11-malzonkowie
  - 07-msze-wspolne/12-blogoslawienstwo-opata
  - 07-msze-wspolne/13-konsekracja-dziewic
  - 07-msze-wspolne/14-sluby-zakonne
  - 07-msze-wspolne/15-poswiecenie-kosciola-oltarza"""
    new_group = """  07-msze-wspolne:
  - 07-msze-wspolne/01-poswiecenie-kosciola
  - 07-msze-wspolne/02-maryja-panna
  - 07-msze-wspolne/03-meczennicy
  - 07-msze-wspolne/04-pasterze
  - 07-msze-wspolne/05-doktorzy
  - 07-msze-wspolne/06-dziewice
  - 07-msze-wspolne/07-swieci-i-antyfony
  08-msze-obrzedowe:
  - 08-msze-obrzedowe/01-sakramenty-wtajemniczenia
  - 08-msze-obrzedowe/02-swiecenia
  - 08-msze-obrzedowe/03-wiatyk
  - 08-msze-obrzedowe/04-malzonkowie
  - 08-msze-obrzedowe/05-blogoslawienstwo-opata
  - 08-msze-obrzedowe/06-konsekracja-dziewic
  - 08-msze-obrzedowe/07-sluby-zakonne
  - 08-msze-obrzedowe/08-poswiecenie-kosciola-oltarza"""
    if old_group in text:
        text = text.replace(old_group, new_group)
    else:
        # Already partially migrated — ensure group exists.
        if "08-msze-obrzedowe:" not in text:
            text = text.replace(
                "  - 07-msze-wspolne/07-swieci-i-antyfony\n  09-msze-okolicznosciowe:",
                "  - 07-msze-wspolne/07-swieci-i-antyfony\n"
                "  08-msze-obrzedowe:\n"
                "  - 08-msze-obrzedowe/01-sakramenty-wtajemniczenia\n"
                "  - 08-msze-obrzedowe/02-swiecenia\n"
                "  - 08-msze-obrzedowe/03-wiatyk\n"
                "  - 08-msze-obrzedowe/04-malzonkowie\n"
                "  - 08-msze-obrzedowe/05-blogoslawienstwo-opata\n"
                "  - 08-msze-obrzedowe/06-konsekracja-dziewic\n"
                "  - 08-msze-obrzedowe/07-sluby-zakonne\n"
                "  - 08-msze-obrzedowe/08-poswiecenie-kosciola-oltarza\n"
                "  09-msze-okolicznosciowe:",
            )
    # Insert catalog entries for obrzędowe section + index after commune block.
    if "08-msze-obrzedowe/01-sakramenty-wtajemniczenia" not in text:
        insert_after = """  parent: 07-msze-wspolne
- id: 09-msze-okolicznosciowe/01-zycie-kosciola"""
        obrzedowe_entries = """  parent: 07-msze-wspolne
- id: 08-msze-obrzedowe/00-index
  title: Msze obrzędowe
  path: content/08-msze-obrzedowe/00-index.md
  section: ritual
  languages:
  - pl
  pdf_pages:
  - 1097
  - 1145
  missal_pages: []
  parent: 08-msze-obrzedowe
- id: 08-msze-obrzedowe/01-sakramenty-wtajemniczenia
  title: Msze obrzędowe — sakramenty wtajemniczenia
  path: content/08-msze-obrzedowe/01-sakramenty-wtajemniczenia.md
  section: ritual
  languages:
  - pl
  pdf_pages:
  - 1097
  - 1108
  missal_pages: []
  parent: 08-msze-obrzedowe
- id: 08-msze-obrzedowe/02-swiecenia
  title: Msze obrzędowe — święcenia
  path: content/08-msze-obrzedowe/02-swiecenia.md
  section: ritual
  languages:
  - pl
  pdf_pages:
  - 1109
  - 1112
  missal_pages: []
  parent: 08-msze-obrzedowe
- id: 08-msze-obrzedowe/03-wiatyk
  title: Msze obrzędowe — Wiatyk
  path: content/08-msze-obrzedowe/03-wiatyk.md
  section: ritual
  languages:
  - pl
  pdf_pages:
  - 1113
  - 1114
  missal_pages: []
  parent: 08-msze-obrzedowe
- id: 08-msze-obrzedowe/04-malzonkowie
  title: Msze obrzędowe — małżonkowie
  path: content/08-msze-obrzedowe/04-malzonkowie.md
  section: ritual
  languages:
  - pl
  pdf_pages:
  - 1115
  - 1124
  missal_pages: []
  parent: 08-msze-obrzedowe
- id: 08-msze-obrzedowe/05-blogoslawienstwo-opata
  title: Msze obrzędowe — błogosławieństwo opata lub ksieni
  path: content/08-msze-obrzedowe/05-blogoslawienstwo-opata.md
  section: ritual
  languages:
  - pl
  pdf_pages:
  - 1125
  - 1126
  missal_pages: []
  parent: 08-msze-obrzedowe
- id: 08-msze-obrzedowe/06-konsekracja-dziewic
  title: Msze obrzędowe — konsekracja dziewic
  path: content/08-msze-obrzedowe/06-konsekracja-dziewic.md
  section: ritual
  languages:
  - pl
  pdf_pages:
  - 1127
  - 1128
  missal_pages: []
  parent: 08-msze-obrzedowe
- id: 08-msze-obrzedowe/07-sluby-zakonne
  title: Msze obrzędowe — śluby zakonne
  path: content/08-msze-obrzedowe/07-sluby-zakonne.md
  section: ritual
  languages:
  - pl
  pdf_pages:
  - 1129
  - 1142
  missal_pages: []
  parent: 08-msze-obrzedowe
- id: 08-msze-obrzedowe/08-poswiecenie-kosciola-oltarza
  title: Msze obrzędowe — poświęcenie kościoła i ołtarza
  path: content/08-msze-obrzedowe/08-poswiecenie-kosciola-oltarza.md
  section: ritual
  languages:
  - pl
  pdf_pages:
  - 1143
  - 1145
  missal_pages: []
  parent: 08-msze-obrzedowe
- id: 09-msze-okolicznosciowe/01-zycie-kosciola"""
        text = text.replace(insert_after, obrzedowe_entries)
        # Remove old obrzędowe entries still under 07-msze-wspolne.
        for old_name, _ in OBRZEDOWE_MOVES:
            pattern = re.compile(
                rf"- id: 07-msze-wspolne/{re.escape(old_name)}\n"
                rf"  title:.*?\n"
                rf"  path: content/07-msze-wspolne/{re.escape(old_name)}\.md\n"
                rf"  section: commune\n"
                rf"  languages:\n"
                rf"  - pl\n"
                rf"  pdf_pages:\n"
                rf"  - \d+\n"
                rf"  - \d+\n"
                rf"  missal_pages: \[\]\n"
                rf"  parent: 07-msze-wspolne\n",
                re.S,
            )
            text = pattern.sub("", text)
    text = re.sub(r"section_count: \d+", "section_count: 51", text, count=1)
    path.write_text(text, encoding="utf-8")


def patch_spis_tresci() -> None:
    path = CONTENT / "99-spis-tresci" / "01-spis-tresci.md"
    text = path.read_text(encoding="utf-8")
    text = text.replace(
        "## MSZE OBRZĘDOWE\n###",
        "## [MSZE OBRZĘDOWE](../08-msze-obrzedowe/00-index.md)\n###",
    )
    path.write_text(text, encoding="utf-8")


def patch_post_patch() -> None:
    path = ROOT / "scripts" / "post_patch.py"
    text = path.read_text(encoding="utf-8")
    text = text.replace(
        '"MSZE OBRZĘDOWE": "../07-msze-wspolne/00-index.md",',
        '"MSZE OBRZĘDOWE": "../08-msze-obrzedowe/00-index.md",',
    )
    if '"08-msze-obrzedowe/",' not in text:
        text = text.replace(
            '    "07-msze-wspolne/",\n    "09-msze-okolicznosciowe/",',
            '    "07-msze-wspolne/",\n    "08-msze-obrzedowe/",\n    "09-msze-okolicznosciowe/",',
        )
        text = text.replace(
            '        rel.startswith(("07-msze-wspolne/", "10-msze-wotywne/", "11-msze-za-zmarlych/"))',
            '        rel.startswith(("07-msze-wspolne/", "08-msze-obrzedowe/", "10-msze-wotywne/", "11-msze-za-zmarlych/"))',
        )
        text = text.replace(
            '    "07-msze-wspolne/",\n    "09-msze-okolicznosciowe/",\n    "11-msze-za-zmarlych/",',
            '    "07-msze-wspolne/",\n    "08-msze-obrzedowe/",\n    "09-msze-okolicznosciowe/",\n    "11-msze-za-zmarlych/",',
        )
    path.write_text(text, encoding="utf-8")


def patch_format_and_qa() -> None:
    fmt = ROOT / "scripts" / "format.py"
    text = fmt.read_text(encoding="utf-8")
    if 'startswith("08-msze-obrzedowe")' not in text:
        text = text.replace(
            '        or section_id.startswith("07-msze-wspolne")\n        or section_id.startswith("09-msze-okolicznosciowe")',
            '        or section_id.startswith("07-msze-wspolne")\n        or section_id.startswith("08-msze-obrzedowe")\n        or section_id.startswith("09-msze-okolicznosciowe")',
        )
    fmt.write_text(text, encoding="utf-8")

    qa = ROOT / "scripts" / "generate_heading_qa.py"
    qtext = qa.read_text(encoding="utf-8")
    if 'startswith("08-msze-obrzedowe/")' not in qtext:
        qtext = qtext.replace(
            '    if rel.startswith(("07-msze-wspolne/", "09-msze-okolicznosciowe/")):',
            '    if rel.startswith(("07-msze-wspolne/", "08-msze-obrzedowe/", "09-msze-okolicznosciowe/")):',
        )
    qa.write_text(qtext, encoding="utf-8")


def main() -> None:
    moved = move_obrzedowe()
    renamed = rename_folders()
    files_changed = apply_replacements()
    patch_catalog_groups()
    patch_spis_tresci()
    patch_post_patch()
    patch_format_and_qa()
    print(f"Moved obrzędowe files: {moved}")
    print(f"Renamed top-level folders: {renamed}")
    print(f"Updated files with path replacements: {files_changed}")


if __name__ == "__main__":
    main()
