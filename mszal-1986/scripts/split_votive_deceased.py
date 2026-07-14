#!/usr/bin/env python3
"""One-time split of 10-msze-wotywne and 11-msze-za-zmarlych into sub-chapters."""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "content"

MASS_PARTS = {
    "ANTYFONA NA WEJŚCIE",
    "KOLEKTA",
    "MODLITWA NAD DARAMI",
    "ANTYFONA NA KOMUNIĘ",
    "MODLITWA PO KOMUNII",
}


def parse_frontmatter(text: str) -> tuple[str, str]:
    if not text.startswith("---\n"):
        return "", text
    end = text.index("\n---\n", 4)
    return text[: end + 5], text[end + 5 :]


def make_frontmatter(meta: dict) -> str:
    lines = ["---"]
    for key in ("id", "title", "missal_pages", "pdf_pages", "languages", "section"):
        if key not in meta:
            continue
        val = meta[key]
        if isinstance(val, list):
            if not val:
                lines.append(f"{key}: []")
            else:
                lines.append(f"{key}:")
                for item in val:
                    lines.append(f"- {item}")
        else:
            lines.append(f"{key}: {val}")
    lines.append("---")
    return "\n".join(lines) + "\n"


def write_md(path: Path, meta: dict, title: str, body: str) -> None:
    path.write_text(
        make_frontmatter(meta) + f"\n# {title}\n\n{body.rstrip(chr(10))}\n",
        encoding="utf-8",
    )


def split_by_markers(body: str, start: str | None, end: str | None) -> str:
    start_idx = 0 if start is None else body.index(start)
    if end is None:
        chunk = body[start_idx:]
    else:
        end_idx = body.index(end, start_idx + (1 if start else 0))
        chunk = body[start_idx:end_idx]
    return chunk.strip("\n")


def fix_votive_blob(body: str) -> str:
    body = re.sub(r"^# Msze wotywne\n\n", "", body, count=1)
    body = re.sub(r"^## MSZE WOTYWNE\n\n", "", body, count=1)
    old_intro = (
        "182” Msze wotywne Msza z uroczystości, s. 278; szaty białe. "
        "1. MSZA O NAJŚWIĘTSZEJ TRÓJCY Msza ze święta Podwyższenia Krzyża Świętego, "
        "14 września s. 177’; szaty czerwone [^2]. MSZA O KRZYŻU ŚWIĘTYM"
    )
    new_intro = (
        "### 1. MSZA O NAJŚWIĘTSZEJ TRÓJCY\n\n"
        "Msza z uroczystości, s. 278; szaty białe.\n\n"
        "### 2. MSZA O KRZYŻU ŚWIĘTYM\n\n"
        "Msza ze święta Podwyższenia Krzyża Świętego, 14 września s. 177’; szaty czerwone [^2]."
    )
    if old_intro in body:
        body = body.replace(old_intro, new_intro, 1)
    body = re.sub(
        r"(Przez Chrystusa, Pana naszego\.) 4\. MSZA O JEZUSIE CHRYSTUSIE NAJWYŻSZYM I WIECZNYM KAPŁANIE Tę Mszę można odprawiać także jako wotywę o Najśw\. Eucharystii; szaty białe\n\n(### Antyfona na wejście)",
        r"\1\n\n### 4. MSZA O JEZUSIE CHRYSTUSIE NAJWYŻSZYM I WIECZNYM KAPŁANIE\n\nTę Mszę można odprawiać także jako wotywę o Najśw. Eucharystii; szaty białe\n\n\2",
        body,
        count=1,
    )
    body = re.sub(
        r"(Przez Chrystusa, Pana naszego\.) Msza o Najświętszej Maryi Pannie 189\"\[\^9\]\. MSZA O DUCHU ŚWIĘTYM\n\n(### Antyfona na wejście)",
        r"\1\n\n### 9. MSZA O DUCHU ŚWIĘTYM\n\n\2",
        body,
        count=1,
    )
    body = re.sub(
        r"^(\d+\. MSZA[^\n]+)$",
        r"### \1",
        body,
        flags=re.M,
    )
    return body


def normalize_deceased_chunk(body: str, *, strip_roman: str | None = None) -> str:
    body = re.sub(r"^## MSZE ZA ZMARŁYCH\n\n", "", body, count=1)
    if strip_roman:
        body = body.replace(strip_roman, "", 1).lstrip("\n")
    lines: list[str] = []
    for line in body.splitlines():
        if re.match(r"^### [IVX]+\.", line):
            lines.append("##" + line[3:])
        elif re.match(r"^## \d+\.", line):
            lines.append("###" + line[2:])
        elif line.startswith("### ") and line[4:].upper() in MASS_PARTS:
            lines.append("####" + line[3:])
        else:
            lines.append(line)
    return "\n".join(lines).strip()


def split_votive() -> list[dict]:
    src = CONTENT / "10-msze-wotywne/01-msze-wotywne.md"
    _, body = parse_frontmatter(src.read_text(encoding="utf-8"))
    body = fix_votive_blob(body)

    files = [
        {
            "slug": "01-chrystus-i-tajemnice",
            "title": "Msze wotywne — Chrystus i tajemnice wiary",
            "start": None,
            "end": "Wybiera się formularz z Mszy wspólnych o Najśw. Maryi Pannie",
            "pdf_start": 1215,
            "pdf_end": 1224,
        },
        {
            "slug": "02-maryja-panna",
            "title": "Msze wotywne — Najświętsza Maryja Panna",
            "start": "Wybiera się formularz z Mszy wspólnych o Najśw. Maryi Pannie",
            "end": "MSZA O ŚWIĘTYCH ANIOŁACH",
            "pdf_start": 1225,
            "pdf_end": 1228,
        },
        {
            "slug": "03-anioly-i-jozef",
            "title": "Msze wotywne — Aniołowie i św. Józef",
            "start": "MSZA O ŚWIĘTYCH ANIOŁACH",
            "end": "MSZA O WSZYSTKICH ŚWIĘTYCH APOSTOŁACH",
            "pdf_start": 1229,
            "pdf_end": 1231,
        },
        {
            "slug": "04-apostolowie",
            "title": "Msze wotywne — Apostołowie",
            "start": "MSZA O WSZYSTKICH ŚWIĘTYCH APOSTOŁACH",
            "end": "[^22]. MSZA O WSZYSTKICH ŚWIĘTYCH",
            "pdf_start": 1232,
            "pdf_end": 1234,
        },
        {
            "slug": "05-swieci-i-milosierdzie",
            "title": "Msze wotywne — Święci i Miłosierdzie Boże",
            "start": "[^22]. MSZA O WSZYSTKICH ŚWIĘTYCH",
            "end": None,
            "pdf_start": 1235,
            "pdf_end": 1236,
        },
    ]

    out_dir = CONTENT / "10-msze-wotywne"
    entries = []
    index_links = []

    for spec in files:
        chunk = split_by_markers(body, spec["start"], spec["end"])
        path = out_dir / f"{spec['slug']}.md"
        meta = {
            "id": f"10-msze-wotywne/{spec['slug']}",
            "title": spec["title"],
            "missal_pages": [],
            "pdf_pages": [spec["pdf_start"], spec["pdf_end"]],
            "languages": ["pl"],
            "section": "votive",
        }
        write_md(path, meta, spec["title"], chunk)
        entries.append({**spec, "path": f"content/10-msze-wotywne/{spec['slug']}.md", "meta": meta})
        index_links.append((spec["title"], f"{spec['slug']}.md"))

    index_meta = {
        "id": "10-msze-wotywne/00-index",
        "title": "Msze wotywne",
        "missal_pages": [],
        "pdf_pages": [1215, 1236],
        "languages": ["pl"],
        "section": "votive",
    }
    index_body = "\n".join(f"- [{title}]({link})" for title, link in index_links)
    write_md(out_dir / "00-index.md", index_meta, "Msze wotywne", index_body)
    return entries


def split_deceased() -> list[dict]:
    src = CONTENT / "11-msze-za-zmarlych/01-msze-za-zmarlych.md"
    _, body = parse_frontmatter(src.read_text(encoding="utf-8"))
    body = re.sub(r"^# Msze za zmarłych\n\n", "", body.lstrip("\n"), count=1)
    body = re.sub(r"^## MSZE ZA ZMARŁYCH\n\n", "", body, count=1)
    intro = split_by_markers(body, "1. Chociaż ze względu", "### I. MSZE POGRZEBOWE")

    files = [
        {
            "slug": "01-msze-pogrzebowe",
            "title": "Msze pogrzebowe",
            "start": "### I. MSZE POGRZEBOWE",
            "end": "### II. MSZE W ROCZNICĘ",
            "strip_roman": None,
            "pdf_start": 1237,
            "pdf_end": 1248,
        },
        {
            "slug": "02-rocznica-smierci",
            "title": "Msze w rocznicę śmierci lub pogrzebu",
            "start": "### II. MSZE W ROCZNICĘ",
            "end": "### III. MSZE W RÓŻNE",
            "strip_roman": None,
            "pdf_start": 1249,
            "pdf_end": 1256,
        },
        {
            "slug": "03-wspomnienia-zmarlych",
            "title": "Msze w różne wspomnienia zmarłych",
            "start": "### III. MSZE W RÓŻNE",
            "end": "### IV. MODLITWY MSZALNE",
            "strip_roman": None,
            "pdf_start": 1257,
            "pdf_end": 1264,
        },
        {
            "slug": "04-modlitwy-za-zmarlych",
            "title": "Modlitwy mszalne za zmarłych",
            "start": "### IV. MODLITWY MSZALNE",
            "end": "### II. MSZE W CZASIE POGRZEBÓW DZIECI",
            "strip_roman": None,
            "pdf_start": 1265,
            "pdf_end": 1276,
        },
        {
            "slug": "05-pogrzeby-dzieci",
            "title": "Msze w czasie pogrzebów dzieci",
            "start": "### II. MSZE W CZASIE POGRZEBÓW DZIECI",
            "end": "## MSZE DLA NIEKTÓRYCH KOŚCIOŁÓW",
            "strip_roman": "### II. MSZE W CZASIE POGRZEBÓW DZIECI",
            "pdf_start": 1277,
            "pdf_end": 1280,
        },
        {
            "slug": "06-dla-niektorych-kosciolow",
            "title": "Msze dla niektórych kościołów",
            "start": "## MSZE DLA NIEKTÓRYCH KOŚCIOŁÓW",
            "end": None,
            "strip_roman": "## MSZE DLA NIEKTÓRYCH KOŚCIOŁÓW",
            "pdf_start": 1281,
            "pdf_end": 1284,
        },
    ]

    out_dir = CONTENT / "11-msze-za-zmarlych"
    entries = []
    index_links = []

    for spec in files:
        chunk = split_by_markers(body, spec["start"], spec["end"])
        chunk = normalize_deceased_chunk(chunk, strip_roman=spec.get("strip_roman"))
        path = out_dir / f"{spec['slug']}.md"
        meta = {
            "id": f"11-msze-za-zmarlych/{spec['slug']}",
            "title": spec["title"],
            "missal_pages": [],
            "pdf_pages": [spec["pdf_start"], spec["pdf_end"]],
            "languages": ["pl"],
            "section": "deceased",
        }
        write_md(path, meta, spec["title"], chunk)
        entries.append({**spec, "path": f"content/11-msze-za-zmarlych/{spec['slug']}.md", "meta": meta})
        index_links.append((spec["title"], f"{spec['slug']}.md"))

    index_body = intro + "\n\n" + "\n".join(f"- [{title}]({link})" for title, link in index_links)
    index_meta = {
        "id": "11-msze-za-zmarlych/00-index",
        "title": "Msze za zmarłych",
        "missal_pages": [],
        "pdf_pages": [1237, 1284],
        "languages": ["pl"],
        "section": "deceased",
    }
    write_md(out_dir / "00-index.md", index_meta, "Msze za zmarłych", index_body)
    return entries


def segment_entry(spec: dict) -> dict:
    pages = list(range(spec["pdf_start"], spec["pdf_end"] + 1))
    return {
        "id": spec["meta"]["id"],
        "title": spec["meta"]["title"],
        "path": spec["path"],
        "section": spec["meta"]["section"],
        "languages": ["pl"],
        "pdf_start": spec["pdf_start"],
        "pdf_end": spec["pdf_end"],
        "pdf_pages": [spec["pdf_start"], spec["pdf_end"]],
        "missal_pages": [],
        "page_numbers": pages,
    }


def section_map_entry(spec: dict) -> dict:
    return {
        "id": spec["meta"]["id"],
        "title": spec["meta"]["title"],
        "path": spec["path"],
        "section": spec["meta"]["section"],
        "languages": ["pl"],
        "pdf_start": spec["pdf_start"],
        "pdf_end": spec["pdf_end"],
    }


def catalog_entry(spec: dict) -> dict:
    parent = spec["meta"]["id"].split("/")[0]
    return {
        "id": spec["meta"]["id"],
        "title": spec["meta"]["title"],
        "path": spec["path"],
        "section": spec["meta"]["section"],
        "languages": ["pl"],
        "pdf_pages": [spec["pdf_start"], spec["pdf_end"]],
        "missal_pages": [],
        "parent": parent,
    }


def replace_segments(old_prefix: str, new_entries: list[dict]) -> None:
    path = ROOT / "data/raw/segments.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    data = [e for e in data if not e["id"].startswith(old_prefix)]
    idx = next(i for i, e in enumerate(data) if e["id"].startswith("12-dodatek"))
    for offset, spec in enumerate(new_entries):
        data.insert(idx + offset, segment_entry(spec))
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def replace_section_map(old_prefix: str, new_entries: list[dict]) -> None:
    path = ROOT / "data/raw/section_map.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    data = [e for e in data if not e["id"].startswith(old_prefix)]
    idx = next(i for i, e in enumerate(data) if e["id"].startswith("12-dodatek"))
    for offset, spec in enumerate(new_entries):
        data.insert(idx + offset, section_map_entry(spec))
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def update_catalog(votive: list[dict], deceased: list[dict]) -> None:
    path = ROOT / "catalog.yaml"
    text = path.read_text(encoding="utf-8")

    lines = text.splitlines()
    out: list[str] = []
    skip = False
    for line in lines:
        if line.startswith("- id: 10-msze-wotywne/") or line.startswith("- id: 11-msze-za-zmarlych/"):
            skip = True
            continue
        if skip and line.startswith("- id: 12-dodatek/01-dodatek"):
            skip = False
        if not skip:
            out.append(line)
    text = "\n".join(out) + "\n"

    blocks = []
    for spec in votive + deceased:
        e = catalog_entry(spec)
        blocks.append(
            "\n".join(
                [
                    f"- id: {e['id']}",
                    f"  title: {e['title']}",
                    f"  path: {e['path']}",
                    f"  section: {e['section']}",
                    "  languages:",
                    "  - pl",
                    "  pdf_pages:",
                    f"  - {e['pdf_pages'][0]}",
                    f"  - {e['pdf_pages'][1]}",
                    "  missal_pages: []",
                    f"  parent: {e['parent']}",
                ]
            )
        )

    insert_marker = "- id: 12-dodatek/01-dodatek"
    pos = text.index(insert_marker)
    text = text[:pos] + "\n".join(blocks) + "\n" + text[pos:]

    text = re.sub(
        r"  10-msze-wotywne:\n  - 10-msze-wotywne/01-msze-wotywne",
        "  10-msze-wotywne:\n" + "\n".join(f"  - 10-msze-wotywne/{s['slug']}" for s in votive),
        text,
    )
    text = re.sub(
        r"  11-msze-za-zmarlych:\n  - 11-msze-za-zmarlych/01-msze-za-zmarlych",
        "  11-msze-za-zmarlych:\n" + "\n".join(f"  - 11-msze-za-zmarlych/{s['slug']}" for s in deceased),
        text,
    )
    path.write_text(text, encoding="utf-8")


def update_spis() -> None:
    path = CONTENT / "99-spis-tresci/01-spis-tresci.md"
    text = path.read_text(encoding="utf-8")
    replacements = [
        (
            "## [MSZE WOTYWNE](../10-msze-wotywne/01-msze-wotywne.md)",
            "## [MSZE WOTYWNE](../10-msze-wotywne/00-index.md)",
        ),
        (
            "## [MSZE ZA ZMARŁYCH](../11-msze-za-zmarlych/01-msze-za-zmarlych.md)",
            "## [MSZE ZA ZMARŁYCH](../11-msze-za-zmarlych/00-index.md)",
        ),
        (
            "## [MSZE DLA NIEKTÓRYCH KOŚCIOŁÓW](../11-msze-za-zmarlych/01-msze-za-zmarlych.md)",
            "## [MSZE DLA NIEKTÓRYCH KOŚCIOŁÓW](../11-msze-za-zmarlych/06-dla-niektorych-kosciolow.md)",
        ),
        (
            "### I. Msze pogrzebowe - 1. Msza pogrzebowa poza Okresem Wielkanocnym (s. 204”)",
            "### [I. Msze pogrzebowe](../11-msze-za-zmarlych/01-msze-pogrzebowe.md) - 1. Msza pogrzebowa poza Okresem Wielkanocnym (s. 204”)",
        ),
        (
            "### II. Msze w rocznicę śmierci lub pogrzebu - 5. Msza w rocznicę śmierci poza Okresem Wielkanocnym (s. 209”)",
            "### [II. Msze w rocznicę śmierci lub pogrzebu](../11-msze-za-zmarlych/02-rocznica-smierci.md) - 5. Msza w rocznicę śmierci poza Okresem Wielkanocnym (s. 209”)",
        ),
        (
            "### III. Msze w różne wspomnienia zmarłych - 10. Msza za jednego zmarłego (s. 214”)",
            "### [III. Msze w różne wspomnienia zmarłych](../11-msze-za-zmarlych/03-wspomnienia-zmarlych.md) - 10. Msza za jednego zmarłego (s. 214”)",
        ),
        (
            "### IV. Modlitwy za zmarłych - 15. Modlitwy za zmarłego papieża (s. 221”)",
            "### [IV. Modlitwy za zmarłych](../11-msze-za-zmarlych/04-modlitwy-za-zmarlych.md) - 15. Modlitwy za zmarłego papieża (s. 221”)",
        ),
        (
            "### V. Msze w czasie pogrzebów dzieci - 41. Msza w czasie pogrzebu dziecka ochrzczonego (s. 239”)",
            "### [V. Msze w czasie pogrzebów dzieci](../11-msze-za-zmarlych/05-pogrzeby-dzieci.md) - 41. Msza w czasie pogrzebu dziecka ochrzczonego (s. 239”)",
        ),
    ]
    for old, new in replacements:
        text = text.replace(old, new)
    path.write_text(text, encoding="utf-8")


def update_validate() -> None:
    path = ROOT / "scripts/validate.py"
    text = path.read_text(encoding="utf-8")
    text = text.replace(
        '"file": "content/11-msze-za-zmarlych/01-msze-za-zmarlych.md", "must_include": ["## I. MSZE POGRZEBOWE", "### 1. MSZA POGRZEBOWA", "#### Kolekta"]',
        '"file": "content/11-msze-za-zmarlych/01-msze-pogrzebowe.md", "must_include": ["## I. MSZE POGRZEBOWE", "### 1. MSZA POGRZEBOWA", "#### Kolekta"]',
    )
    text = text.replace(
        '"file": "content/10-msze-wotywne/01-msze-wotywne.md", "must_include": ["### 3. MSZA O NAJ\u015aWI\u0118TSZEJ EUCHARYSTII", "#### Kolekta"]',
        '"file": "content/10-msze-wotywne/01-chrystus-i-tajemnice.md", "must_include": ["### 1. MSZA O NAJ\u015aWI\u0118TSZEJ TR\u00d3JCY", "### 3. MSZA O NAJ\u015aWI\u0118TSZEJ EUCHARYSTII", "#### Kolekta"]',
    )
    path.write_text(text, encoding="utf-8")


def update_post_patch() -> None:
    path = ROOT / "scripts/post_patch.py"
    text = path.read_text(encoding="utf-8")
    text = text.replace(
        '"zmarli": Path("11-msze-za-zmarlych/01-msze-za-zmarlych.md"),',
        '"zmarli": Path("11-msze-za-zmarlych/04-modlitwy-za-zmarlych.md"),',
    )
    path.write_text(text, encoding="utf-8")


def body_text(path: Path) -> str:
    text = path.read_text(encoding="utf-8")
    _, body = parse_frontmatter(text)
    body = body.lstrip("\n")
    body = re.sub(r"^# .+\n\n", "", body, count=1)
    return body.rstrip("\n")


def verify_combined_text() -> None:
    votive_src = CONTENT / "10-msze-wotywne/01-msze-wotywne.md"
    deceased_src = CONTENT / "11-msze-za-zmarlych/01-msze-za-zmarlych.md"

    old_votive = fix_votive_blob(body_text(votive_src))
    votive_parts = [
        body_text(CONTENT / "10-msze-wotywne" / slug)
        for slug in [
            "01-chrystus-i-tajemnice.md",
            "02-maryja-panna.md",
            "03-anioly-i-jozef.md",
            "04-apostolowie.md",
            "05-swieci-i-milosierdzie.md",
        ]
    ]
    if re.sub(r"\s+", " ", old_votive) != re.sub(r"\s+", " ", "".join(votive_parts)):
        raise SystemExit("votive text mismatch after split")

    _, raw_deceased = parse_frontmatter(deceased_src.read_text(encoding="utf-8"))
    raw_deceased = raw_deceased.lstrip("\n")
    raw_deceased = re.sub(r"^# Msze za zmarłych\n\n", "", raw_deceased, count=1)
    raw_deceased = re.sub(r"^## MSZE ZA ZMARŁYCH\n\n", "", raw_deceased, count=1)
    raw_deceased = normalize_deceased_chunk(raw_deceased)
    old_len = len(re.sub(r"\s+", " ", raw_deceased))
    index_body = body_text(CONTENT / "11-msze-za-zmarlych/00-index.md")
    part_bodies = "".join(
        body_text(CONTENT / "11-msze-za-zmarlych" / slug)
        for slug in [
            "01-msze-pogrzebowe.md",
            "02-rocznica-smierci.md",
            "03-wspomnienia-zmarlych.md",
            "04-modlitwy-za-zmarlych.md",
            "05-pogrzeby-dzieci.md",
            "06-dla-niektorych-kosciolow.md",
        ]
    )
    # index has intro + links; compare only textual mass content length budget
    combined = index_body.split("\n\n")[0] + part_bodies
    combined = re.sub(r"^## MSZE ZA ZMARŁYCH\n\n", "", combined, count=1)
    combined = combined.replace("- [Msze pogrzebowe]", "").replace("(01-msze-pogrzebowe.md)", "")
    # strip index link lines from combined for rough check
    combined = "\n".join(
        line for line in combined.splitlines() if not line.startswith("- [")
    )
    new_len = len(re.sub(r"\s+", " ", combined))
    if abs(old_len - new_len) > 150:
        raise SystemExit(f"deceased text length mismatch: {old_len} vs {new_len}")


def main() -> None:
    votive = split_votive()
    deceased = split_deceased()
    verify_combined_text()
    replace_segments("10-msze-wotywne/", votive)
    replace_segments("11-msze-za-zmarlych/", deceased)
    replace_section_map("10-msze-wotywne/", votive)
    replace_section_map("11-msze-za-zmarlych/", deceased)
    update_catalog(votive, deceased)
    update_spis()
    update_validate()
    update_post_patch()
    (CONTENT / "10-msze-wotywne/01-msze-wotywne.md").unlink()
    (CONTENT / "11-msze-za-zmarlych/01-msze-za-zmarlych.md").unlink()
    print(f"Split complete: {len(votive)} votive + {len(deceased)} deceased files")


if __name__ == "__main__":
    main()
