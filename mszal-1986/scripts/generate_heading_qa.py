#!/usr/bin/env python3
"""Generate QA_HEADINGS.md with per-heading inventory and decisions."""

from __future__ import annotations

import re
import sys
from collections import defaultdict
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import MASS_PARTS  # noqa: E402
from post_patch import (  # noqa: E402
    CONTENT,
    ROOT,
    CANON_SECTIONS,
    HEADING_LINE_RE,
    HAGIOGRAPHY_HEADING_RE,
    KALENDARZ_TABLE_HEADING_RE,
    MASS_TITLE_HEADING_RE,
    NUMBERED_HEADING_RE,
    OWMR_PARAGRAPH_RE,
    PREFACE_RUBRIC_HEADING_RE,
    _is_instruction_text,
    _keep_numbered_heading,
    _rel_content_path,
    _should_demote_numbered_heading,
    audit_heading_issues,
    patch_heading_hierarchy,
)

MASS_PART_HEADINGS = {v.upper() for v in MASS_PARTS.values()} | set(MASS_PARTS)
ORDO_MAJOR = frozenset(
    {
        "OBRZĘDY MSZY ŚWIĘTEJ",
        "OBRZĘDY KOMUNII",
        "OBRZĘDY ZAKOŃCZENIA",
        "OBRZĘDY WSTĘPNE",
        "LITURGIA SŁOWA",
        "LITURGIA EUCHARYSTYCZNA",
    }
)
ROMAN_DIV_RE = re.compile(r"^(?:I{1,3}|IV|VI{0,3}|IX|X+)\.\s+", re.I)
TYTUL_RE = re.compile(r"^TYTUŁ\s+[IVX]+", re.I)
OWMR_ROMAN_SUB_RE = re.compile(r"^(?:I{1,3}|IV|VI{0,3}|IX|X+)\.\s+", re.I)
LETTER_SUB_RE = re.compile(r"^[A-Z]\)\s+", re.I)
PREFACE_TITLE_RE = re.compile(r"^PREFACJA\b", re.I)
BLESSING_NUM_RE = re.compile(r"^\d+\.\s+(?:W |O |NA |PRZY |PO )", re.I)


def _section_folder(rel: str) -> str:
    return rel.split("/")[0] if "/" in rel else rel


def _file_kind(rel: str) -> str:
    if rel.startswith("01-owmr/"):
        return "owmr"
    if rel.startswith("02-normy") or rel.startswith("03-kalendarz"):
        return "normy"
    if rel.startswith("04-msze-czasu/") or rel.startswith("06-sanctorum/"):
        return "proprium"
    if rel.startswith("05-ordo-missae/") or rel.startswith("14-lacina/"):
        return "ordo"
    if rel.startswith(("07-msze-wspolne/", "08-msze-obrzedowe/", "09-msze-okolicznosciowe/")):
        return "collection_roman"
    if rel.startswith(("10-msze-wotywne/", "11-msze-za-zmarlych/")):
        return "collection_flat"
    if rel.startswith("13-dodatek/"):
        return "dodatek"
    if rel in {"SPIS-TRESCI.md", "../SPIS-TRESCI.md"}:
        return "index"
    if rel.startswith("00-wstep/"):
        return "wstep"
    return "other"


def evaluate_heading(rel: str, level: int, text: str, *, is_first_h1: bool) -> tuple[str, str]:
    """Return (decision, justification) for one heading."""
    stripped = text.strip()
    upper = stripped.upper()
    kind = _file_kind(rel)

    if level == 1:
        if is_first_h1:
            return "keep #", "File title — sole H1 per convention."
        return "change to ##", "Secondary H1 should be demoted; only one H1 per file."

    if stripped == "Łacina" or upper == "ŁACINA":
        if kind == "ordo":
            return "keep ###/####", "Latin parallel text block within Ordo rite."
        return "keep ###", "Latin parallel text block."

    if upper == "PRZYPISY" or stripped == "Przypisy":
        if kind == "owmr":
            return "keep ###", "Footnote block under chapter."
        if kind == "normy":
            return "keep ##", "Footnote section in normy/kalendarz."
        return "keep ###", "Footnote block."

    if kind == "owmr":
        if TYTUL_RE.match(upper):
            return "keep ##", "Thematic TYTUŁ section — not redundant ROZDZIAŁ duplicate."
        if re.match(r"^ROZDZIAŁ\s+[IVX]+", upper):
            return "demote/remove", "ROZDZIAŁ duplicates file H1 — drop or merge into theme."
        if OWMR_ROMAN_SUB_RE.match(stripped) and level == 2:
            return "change to ###", "Roman subsection belongs under ## theme."
        if LETTER_SUB_RE.match(stripped) and level <= 3:
            return "change to ####", "Lettered subsection (A), B)) under Roman ###."
        if NUMBERED_HEADING_RE.match(f"{'#' * level} {stripped}") and _should_demote_numbered_heading(
            "#" * level, stripped, rel
        ):
            return "demote to plain text", "Numbered KL norm (e.g. 16., 313.) — paragraph, not heading."
        if level == 2:
            return "keep ##", "OWMR thematic section title."
        if level == 3:
            return "keep ###", "OWMR Roman subsection."
        if level == 4:
            return "keep ####", "OWMR lettered sub-item."

    if kind == "normy":
        if NUMBERED_HEADING_RE.match(f"{'#' * level} {stripped}") and _should_demote_numbered_heading(
            "#" * level, stripped, rel
        ):
            return "demote to plain text", "Numbered norm paragraph — not a heading."
        if TYTUL_RE.match(upper):
            return "keep ##", "TYTUŁ division in normy/kalendarz."
        if level == 2:
            return "keep ##", "Major thematic section."
        if level == 3:
            return "keep ###", "Roman or letter subsection."

    if kind == "proprium":
        if upper in MASS_PART_HEADINGS or stripped in MASS_PARTS.values():
            return "keep ###", "Mass part (Antyfona, Kolekta…) under feast/day ##."
        if level == 2:
            return "keep ##", "Feast or liturgical day."
        if level == 3:
            return "keep ###", "Mass part or subordinate liturgical unit."

    if kind == "ordo":
        if rel == "05-ordo-missae/01-obrzedy-wstepne-i-slowo.md":
            if upper == "OBRZĘDY MSZY ŚWIĘTEJ":
                return "keep ##", "Top-level liturgical division in Ordo."
            if upper == "OBRZĘDY WSTĘPNE":
                return "change to ###", "Sub-part under OBRZĘDY MSZY ŚWIĘTEJ."
            if upper in {"WEJŚCIE", "KOLEKTA"} or stripped in MASS_PARTS.values():
                return "change to ####", "Individual rite under OBRZĘDY WSTĘPNE."
            if upper == "LITURGIA SŁOWA":
                return "change to ###", "Major part parallel to OBRZĘDY WSTĘPNE."
        if rel == "05-ordo-missae/07-uroczyste-blogoslawienstwa.md":
            if ROMAN_DIV_RE.match(stripped):
                return "change to ##", "Roman division (I., II., III.)."
            if BLESSING_NUM_RE.match(stripped):
                return "change to ###", "Numbered blessing under Roman ## division."
        if rel == "05-ordo-missae/04-modlitwy-eucharystyczne.md":
            if upper == "CZYLI KANON RZYMSKI":
                return "demote to plain text", "Subtitle of H1 — italic text, not heading."
            if upper in CANON_SECTIONS:
                return "change to ###", "Canon subsection under prayer H1."
        if PREFACE_TITLE_RE.match(stripped):
            return "keep ##", "Individual preface title."
        if PREFACE_RUBRIC_HEADING_RE.match(stripped):
            return "demote to blockquote", "Usage rubric, not a section title."
        if upper in ORDO_MAJOR and level == 2:
            return "keep ##", "Major Ordo liturgical part."
        if rel == "05-ordo-missae/06-msza-bez-ludu.md" and upper in ORDO_MAJOR:
            return "keep ##", "Standalone file — major parts at ## without parent wrapper."

    if kind == "collection_roman":
        if ROMAN_DIV_RE.match(stripped) and level == 2:
            return "keep ##", "Roman division (I., II.)."
        if MASS_TITLE_HEADING_RE.match(stripped):
            if level == 3:
                return "keep ###", "Individual mass under Roman ##."
            if level == 2 and not ROMAN_DIV_RE.match(stripped):
                return "change to ###", "Mass title should be ### when Roman ## present."
        if upper in MASS_PART_HEADINGS and level == 4:
            return "keep ####", "Mass part under ### mass."
        if level == 2 and not ROMAN_DIV_RE.match(stripped):
            return "review", "Check if Roman ## or flat mass structure."

    if kind == "collection_flat":
        if MASS_TITLE_HEADING_RE.match(stripped) and level == 2:
            return "keep ##", "Flat collection — individual mass at ##."
        if upper in MASS_PART_HEADINGS and level == 3:
            return "keep ###", "Mass part under ## mass."

    if HAGIOGRAPHY_HEADING_RE.match(f"{'#' * level} {stripped}"):
        return "demote to plain text", "Hagiography date line — not a section heading."

    if rel.startswith("03-kalendarz") and KALENDARZ_TABLE_HEADING_RE.match(
        f"{'#' * level} {stripped}"
    ):
        return "demote to plain text", "Concatenated table row — not a heading."

  # Generic fallbacks
    if level == 2:
        return "keep ##", "Major section — hierarchy appears consistent."
    if level == 3:
        return "keep ###", "Subsection — hierarchy appears consistent."
    if level == 4:
        return "keep ####", "Sub-subsection — hierarchy appears consistent."
    return "keep", f"H{level} — no rule triggered; left unchanged."


def inventory_file(rel: str, body: str) -> list[dict]:
    items: list[dict] = []
    seen_h1 = False
    for idx, line in enumerate(body.splitlines(), start=1):
        match = HEADING_LINE_RE.match(line)
        if not match:
            continue
        level = len(match.group(1))
        text = match.group(2).strip()
        decision, justification = evaluate_heading(
            rel, level, text, is_first_h1=(level == 1 and not seen_h1)
        )
        if level == 1:
            seen_h1 = True
        items.append(
            {
                "line": idx,
                "level": level,
                "text": text,
                "decision": decision,
                "justification": justification,
            }
        )
    return items


def write_qa_report(
    *,
    per_file_fixes: dict[str, int],
    remaining: list[dict],
    inventories: dict[str, list[dict]],
) -> None:
    today = date.today().isoformat()
    all_files = sorted(_rel_content_path(p) for p in CONTENT.rglob("*.md"))
    total_headings = sum(len(v) for v in inventories.values())
    files_changed = sum(1 for v in per_file_fixes.values() if v)
    total_fixes = sum(per_file_fixes.values())

    by_folder: dict[str, list[str]] = defaultdict(list)
    for rel in all_files:
        by_folder[_section_folder(rel)].append(rel)

    lines = [
        "# QA Report: Heading Hierarchy",
        "",
        f"Generated: {today}",
        "",
        "## Summary",
        "",
        f"- Files scanned: **{len(all_files)}**",
        f"- Headings reviewed: **{total_headings}**",
        f"- Files with fixes applied: **{files_changed}**",
        f"- Surgical fix operations: **{total_fixes}**",
        f"- Remaining automated flags: **{len(remaining)}**",
        "",
        "### Conventions applied",
        "",
        "| File type | H1 | H2 | H3 | H4 |",
        "|-----------|----|----|----|----|",
        "| OWMR / Normy / Kalendarz | File title | `TYTUŁ`, themes (not `ROZDZIAŁ`) | Roman `I.`, `II.` | Lettered `A)`, `B)` |",
        "| Numbered KL norms (`16.`, `313.`) | — | **plain paragraphs** | — | — |",
        "| Collection (Roman divisions) | File title | I./II./III. divisions | Individual masses | Mass parts |",
        "| Collection (flat, wotywne/zmarli) | File title | Individual masses | Mass parts | — |",
        "| Proprium de tempore / sanctorum | File title | Feast/day | Mass parts | — |",
        "| Ordo Missae | File title | Major parts / Roman divisions | Sub-parts / blessings | Rites / Łacina |",
        "| Dodatek / Index | File title | Sections | Subsections | — |",
        "",
        "### Summary table",
        "",
        "| File | Headings | Fixes | Status |",
        "|------|--------:|------:|--------|",
    ]

    flagged = {f["file"] for f in remaining}
    for rel in all_files:
        fixes = per_file_fixes.get(rel, 0)
        count = len(inventories.get(rel, []))
        if rel in flagged:
            status = "FLAGGED"
        elif fixes:
            status = "FIXED"
        else:
            status = "OK"
        lines.append(f"| `content/{rel}` | {count} | {fixes} | {status} |")

    lines.extend(["", "## Remaining flagged headings", ""])
    if remaining:
        by_file: dict[str, list[dict]] = defaultdict(list)
        for item in remaining:
            by_file[item["file"]].append(item)
        for rel in sorted(by_file):
            lines.append(f"### `content/{rel}`")
            lines.append("")
            for item in by_file[rel]:
                issues = ", ".join(item["issues"])
                lines.append(f"- L{item['line']}: `{item['text']}` — {issues}")
            lines.append("")
    else:
        lines.append("_None — all automated checks pass._")
        lines.append("")

    lines.append("## Per-file heading inventory")
    lines.append("")

    for folder in sorted(by_folder):
        lines.append(f"### `{folder}/`")
        lines.append("")
        for rel in by_folder[folder]:
            items = inventories.get(rel, [])
            if not items:
                continue
            fixes = per_file_fixes.get(rel, 0)
            status = "FLAGGED" if rel in flagged else ("FIXED" if fixes else "OK")
            lines.append(f"#### `content/{rel}` ({len(items)} headings, {status})")
            lines.append("")
            lines.append("| Line | Level | Text | Decision | Justification |")
            lines.append("|-----:|------:|------|----------|---------------|")
            for item in items:
                text = item["text"].replace("|", "\\|")[:70]
                if len(item["text"]) > 70:
                    text += "…"
                just = item["justification"].replace("|", "\\|")
                lines.append(
                    f"| {item['line']} | H{item['level']} | {text} | {item['decision']} | {just} |"
                )
            lines.append("")

    lines.extend(
        [
            "## Prevention",
            "",
            "- `fix_ordo_missae_heading_hierarchy()` — Ordo 01/04/07 hierarchy",
            "- `demote_numbered_paragraph_headings()` — KL norms in OWMR/normy",
            "- `fix_misc_heading_issues()` — hagiography, kalendarz table, preface rubrics",
            "- `patch_heading_hierarchy()` runs in `scripts/post_patch.py` pipeline",
            "",
        ]
    )

    (ROOT / "QA_HEADINGS.md").write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--fix", action="store_true", help="Apply heading fixes first")
    args = parser.parse_args()

    per_file: dict[str, int] = {}
    if args.fix:
        _, total, per_file = patch_heading_hierarchy()
        print(f"Applied {total} fixes across {len(per_file)} files")

    inventories: dict[str, list[dict]] = {}
    for path in sorted(CONTENT.rglob("*.md")):
        rel = _rel_content_path(path)
        text = path.read_text(encoding="utf-8")
        body = text
        if text.startswith("---"):
            body = text[text.index("---", 3) + 3 :].lstrip("\n")
        inventories[rel] = inventory_file(rel, body)

    remaining, count = audit_heading_issues()
    write_qa_report(per_file_fixes=per_file, remaining=remaining, inventories=inventories)
    print(f"Wrote QA_HEADINGS.md — {sum(len(v) for v in inventories.values())} headings, {count} flags")


if __name__ == "__main__":
    main()
