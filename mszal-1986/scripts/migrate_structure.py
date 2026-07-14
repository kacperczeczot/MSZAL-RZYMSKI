#!/usr/bin/env python3
"""One-off migration: align content/ structure with spis treści."""

from __future__ import annotations

import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "content"

DODATEK_SPLITS = (
    ("01-poswiecenie-wody.md", "Obrzęd poświęcenia wody i pokropienia wiernych", "## OBRZĘD POŚWIĘCENIA WODY", "## UPOWAŻNIENIE"),
    ("02-upowaznienie-komunii.md", "Upoważnienie do jednorazowego rozdawania Komunii świętej", "## UPOWAŻNIENIE", "## MELODIE MSZALNE"),
    ("03-melodie-mszalne.md", "Melodie mszalne", "## MELODIE MSZALNE", "## MELODIE DO WYBORU"),
    ("04-melodie-do-wyboru.md", "Melodie do wyboru", "## MELODIE DO WYBORU", "## ALFABETYCZNY SKOROWIDZ"),
    ("05-skorowidz.md", "Alfabetyczny skorowidz dni liturgicznych", "## ALFABETYCZNY SKOROWIDZ", "## WYKAZ PREFACJI"),
    ("06-wykaz-prefacji.md", "Wykaz prefacji", "## WYKAZ PREFACJI", None),
)

DODATEK_PDF = {
    "01-poswiecenie-wody.md": (1285, 1291),
    "02-upowaznienie-komunii.md": (1290, 1291),
    "03-melodie-mszalne.md": (1292, 1308),
    "04-melodie-do-wyboru.md": (1309, 1310),
    "05-skorowidz.md": (1311, 1317),
    "06-wykaz-prefacji.md": (1318, 1320),
}


def split_between(text: str, start: str, end: str | None) -> str:
    i = text.find(start)
    if i < 0:
        raise ValueError(f"Start marker not found: {start!r}")
    if end is None:
        return text[i:].strip()
    j = text.find(end, i + len(start))
    if j < 0:
        raise ValueError(f"End marker not found: {end!r}")
    return text[i:j].strip()


def frontmatter(entry_id: str, title: str, pdf_lo: int, pdf_hi: int) -> str:
    pages = list(range(pdf_lo, pdf_hi + 1))
    lines = [
        "---",
        f"id: {entry_id}",
        f"title: {title}",
        "missal_pages: []",
        "pdf_pages:",
    ]
    lines.extend(f"- {p}" for p in pages)
    lines += [
        "languages:",
        "- pl",
        "section: appendix",
        "---",
        "",
    ]
    return "\n".join(lines)


def split_dodatek() -> None:
    src = CONTENT / "13-dodatek" / "01-dodatek.md"
    text = src.read_text(encoding="utf-8")
    body = re.sub(r"^---.*?---\s*", "", text, count=1, flags=re.S)
    body = re.sub(r"^# Dodatek\s*\n", "", body, count=1)

    for fname, title, start, end in DODATEK_SPLITS:
        chunk = split_between(body, start, end)
        entry_id = f"13-dodatek/{fname[:-3]}"
        lo, hi = DODATEK_PDF[fname]
        heading = chunk.splitlines()[0].lstrip("# ").strip()
        out = frontmatter(entry_id, title, lo, hi) + f"# {heading}\n\n"
        out += "\n".join(chunk.splitlines()[1:]).strip() + "\n"
        (CONTENT / "13-dodatek" / fname).write_text(out, encoding="utf-8")

    src.unlink()

    index = """---
id: 13-dodatek/00-index
title: Dodatek
missal_pages: []
pdf_pages:
- 1285
- 1320
languages:
- pl
section: appendix
---

# Dodatek

- [Obrzęd poświęcenia wody i pokropienia wiernych](01-poswiecenie-wody.md)
- [Upoważnienie do jednorazowego rozdawania Komunii świętej](02-upowaznienie-komunii.md)
- [Melodie mszalne](03-melodie-mszalne.md)
- [Melodie do wyboru](04-melodie-do-wyboru.md)
- [Alfabetyczny skorowidz dni liturgicznych](05-skorowidz.md)
- [Wykaz prefacji](06-wykaz-prefacji.md)
"""
    (CONTENT / "13-dodatek" / "00-index.md").write_text(index, encoding="utf-8")


def move_kosciolow() -> None:
    dest_dir = CONTENT / "12-msze-dla-kosciolow"
    dest_dir.mkdir(exist_ok=True)
    src = CONTENT / "11-msze-za-zmarlych" / "06-dla-niektorych-kosciolow.md"
    dest = dest_dir / "01-dla-niektorych-kosciolow.md"
    text = src.read_text(encoding="utf-8")
    text = text.replace("11-msze-za-zmarlych/06-dla-niektorych-kosciolow", "12-msze-dla-kosciolow/01-dla-niektorych-kosciolow")
    text = text.replace("section: deceased", "section: proprium-sanctorum")
    dest.write_text(text, encoding="utf-8")
    src.unlink()

    index = """---
id: 12-msze-dla-kosciolow/00-index
title: Msze dla niektórych kościołów
missal_pages: []
pdf_pages:
- 1281
- 1284
languages:
- pl
section: proprium-sanctorum
---

# Msze dla niektórych kościołów

- [Msze dla niektórych kościołów](01-dla-niektorych-kosciolow.md)
"""
    (dest_dir / "00-index.md").write_text(index, encoding="utf-8")


def renumber_folders() -> None:
    lacina = CONTENT / "13-lacina"
    dodatek = CONTENT / "12-dodatek"
    if lacina.exists():
        shutil.move(str(lacina), str(CONTENT / "14-lacina"))
    if dodatek.exists():
        shutil.move(str(dodatek), str(CONTENT / "13-dodatek"))


def patch_lacina_ids() -> None:
    for path in (CONTENT / "14-lacina").glob("*.md"):
        text = path.read_text(encoding="utf-8")
        text = text.replace("13-lacina/", "14-lacina/")
        path.write_text(text, encoding="utf-8")


def update_zmarli_index() -> None:
    path = CONTENT / "11-msze-za-zmarlych" / "00-index.md"
    text = path.read_text(encoding="utf-8")
    text = re.sub(r"\n- \[Msze dla niektórych kościołów\].*\n", "\n", text)
    path.write_text(text, encoding="utf-8")


def update_ordo_index() -> None:
    path = CONTENT / "05-ordo-missae" / "00-index.md"
    text = path.read_text(encoding="utf-8")
    note = "\n\n> Modlitwy eucharystyczne II–V, pojednanie i msze z udziałem dzieci: patrz [Modlitwy eucharystyczne (I–V, pojednanie, dzieci)](04-modlitwy-eucharystyczne.md).\n"
    if "Modlitwy eucharystyczne II–V" not in text:
        text = text.rstrip() + note
        path.write_text(text, encoding="utf-8")


def update_section_map() -> None:
    path = ROOT / "data/raw/section_map.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    out: list[dict] = []
    for entry in data:
        eid = entry["id"]
        if eid == "11-msze-za-zmarlych/06-dla-niektorych-kosciolow":
            continue
        if eid == "12-dodatek/01-dodatek":
            out.append(
                {
                    "id": "13-dodatek/00-index",
                    "title": "Dodatek",
                    "path": "content/13-dodatek/00-index.md",
                    "section": "appendix",
                    "languages": ["pl"],
                    "pdf_start": 1285,
                    "pdf_end": 1320,
                }
            )
            for fname, title, _, _ in DODATEK_SPLITS:
                lo, hi = DODATEK_PDF[fname]
                stem = fname[:-3]
                out.append(
                    {
                        "id": f"13-dodatek/{stem}",
                        "title": title,
                        "path": f"content/13-dodatek/{fname}",
                        "section": "appendix",
                        "languages": ["pl"],
                        "pdf_start": lo,
                        "pdf_end": hi,
                    }
                )
            continue
        entry = dict(entry)
        entry["id"] = entry["id"].replace("12-dodatek/", "13-dodatek/").replace("13-lacina/", "14-lacina/")
        entry["path"] = entry["path"].replace("12-dodatek/", "13-dodatek/").replace("13-lacina/", "14-lacina/")
        out.append(entry)

    insert_at = next(i for i, e in enumerate(out) if e["id"].startswith("13-dodatek/"))
    kosciolow = [
        {
            "id": "12-msze-dla-kosciolow/00-index",
            "title": "Msze dla niektórych kościołów",
            "path": "content/12-msze-dla-kosciolow/00-index.md",
            "section": "proprium-sanctorum",
            "languages": ["pl"],
            "pdf_start": 1281,
            "pdf_end": 1284,
        },
        {
            "id": "12-msze-dla-kosciolow/01-dla-niektorych-kosciolow",
            "title": "Msze dla niektórych kościołów",
            "path": "content/12-msze-dla-kosciolow/01-dla-niektorych-kosciolow.md",
            "section": "proprium-sanctorum",
            "languages": ["pl"],
            "pdf_start": 1281,
            "pdf_end": 1284,
        },
    ]
    out[insert_at:insert_at] = kosciolow
    path.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def update_spis() -> None:
    path = CONTENT / "99-spis-tresci" / "01-spis-tresci.md"
    text = path.read_text(encoding="utf-8")

    if "03-okres-zwykly-przed-postem" not in text:
        text = text.replace(
            "- [Okres Narodzenia Pańskiego](../04-msze-czasu/02-narodzenie-i-oktawa.md) (s. 31)\n",
            "- [Okres Narodzenia Pańskiego](../04-msze-czasu/02-narodzenie-i-oktawa.md) (s. 31)\n"
            "- [Okres zwykły przed Wielkim Postem (rubryki przejściowe)](../04-msze-czasu/03-okres-zwykly-przed-postem.md) (s. 60)\n",
        )

    if "03-prefacje-spiewane" not in text:
        text = text.replace(
            "- [Prefacje](../05-ordo-missae/02-prefacje-czytane.md) (s. 18*)\n",
            "- [Prefacje](../05-ordo-missae/02-prefacje-czytane.md) (s. 18*)\n"
            "- [Prefacje śpiewane](../05-ordo-missae/03-prefacje-spiewane.md) (s. 109*)\n",
        )

    if "05-obrzedy-komunii" not in text:
        text = text.replace(
            "- Modlitwy nad ludem (s. 394*)\n",
            "- [Obrzędy Komunii świętej i zakończenia Mszy](../05-ordo-missae/05-obrzedy-komunii-i-zakonczenia.md) (s. 369*)\n"
            "- Modlitwy nad ludem (s. 394*)\n",
        )

    if "12-msze-dla-kosciolow" not in text:
        appendix = """

## [MSZE DLA NIEKTÓRYCH KOŚCIOŁÓW](../12-msze-dla-kosciolow/00-index.md)

- [Msze dla niektórych kościołów](../12-msze-dla-kosciolow/01-dla-niektorych-kosciolow.md) (s. 244”)

Najświętszej Maryi Panny, Matki Pocieszenia (s. 245”)
Najświętszej Maryi Panny, Królowej Apostołów (s. 246”)
Najświętszej Maryi Panny z Fatimy (s. 247”)
Katarzyny Aleksandryjskiej, dziewicy i męczennicy (s. 248”)
Wincentego Pallottiego, kapłana (s. 249”)



## [DODATEK](../13-dodatek/00-index.md)

- [Obrzęd poświęcenia wody i pokropienia wiernych](../13-dodatek/01-poswiecenie-wody.md) (s. 2)
- [Upoważnienie do jednorazowego rozdawania Komunii świętej](../13-dodatek/02-upowaznienie-komunii.md) (s. 6)
- [Melodie mszalne](../13-dodatek/03-melodie-mszalne.md) (s. 7)
- [Melodie do wyboru](../13-dodatek/04-melodie-do-wyboru.md) (s. 19)
- [Alfabetyczny skorowidz dni liturgicznych](../13-dodatek/05-skorowidz.md) (s. 27)
- [Wykaz prefacji](../13-dodatek/06-wykaz-prefacji.md) (s. 34)

Missae pro sacerdotibus qui aliam missam eligere non possunt (zob. Dodatek, cz. II, s. 1** – 59**)



## [ORDO MISSAE (łacina)](../14-lacina/00-index.md)

- [Ordo Missae cum populo](../14-lacina/01-ordo-cum-populo.md)
- [Ordo Missae sine populo](../14-lacina/02-ordo-sine-populo.md)
"""
        text = text.rstrip() + appendix

    path.write_text(text, encoding="utf-8")


def main() -> None:
    move_kosciolow()
    renumber_folders()
    patch_lacina_ids()
    split_dodatek()
    update_zmarli_index()
    update_ordo_index()
    update_section_map()
    update_spis()
    print("Migration complete.")


if __name__ == "__main__":
    main()
