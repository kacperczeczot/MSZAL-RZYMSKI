#!/usr/bin/env python3
"""Audit and fix markdown heading hierarchy across content/."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from collections import defaultdict
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from post_patch import (  # noqa: E402
    CONTENT,
    ROOT,
    audit_heading_issues,
    patch_heading_hierarchy,
)


def write_qa_report(per_file: dict[str, int], remaining: list[dict]) -> None:
    """Update QA_HEADINGS.md with re-audit results."""
    today = date.today().isoformat()
    files_with_fixes = {k: v for k, v in per_file.items() if v}
    total_fixes = sum(files_with_fixes.values())
    files_ok = 56 - len({f["file"] for f in remaining})

    lines = [
        "# QA Report: Heading Hierarchy",
        "",
        f"Generated: {today}",
        "",
        "## Summary",
        "",
        "- Files scanned: **56**",
        f"- Files with issues fixed: **{len(files_with_fixes)}**",
        f"- Total surgical fixes: **{total_fixes}**",
        f"- Files still flagged: **{len({f['file'] for f in remaining})}**",
        f"- Files OK after fix: **{files_ok}**",
        "",
        "### Conventions applied",
        "",
        "| File type | H1 | H2 | H3 | H4 |",
        "|-----------|----|----|----|----|",
        "| OWMR / Normy / Kalendarz | File title | `ROZDZIAŁ`, `TYTUŁ` sections | Roman `I.`, `II.` | Lettered `A)`, `B)` |",
        "| Numbered KL norms (`16.`, `313.`) | — | **plain paragraphs** | — | — |",
        "| Collection (Roman divisions) | File title | I./II./III. divisions | Individual masses | Mass parts |",
        "| Collection (flat, wotywne) | File title | Individual masses | Mass parts | — |",
        "| Proprium de tempore / sanctorum | File title | Feast/day | Mass parts | — |",
        "| Ordo / Dodatek / Index | File title | Sections | Subsections | — |",
        "",
        "### Summary table",
        "",
        "| File | Fixes | Status |",
        "|------|------:|--------|",
    ]

    all_files = sorted(p.relative_to(ROOT).as_posix() for p in CONTENT.rglob("*.md"))
    flagged_files = {f["file"] for f in remaining}
    for rel in all_files:
        content_rel = rel.removeprefix("content/")
        fixes = files_with_fixes.get(content_rel, 0)
        status = "FLAGGED" if content_rel in flagged_files else ("FIXED" if fixes else "OK")
        lines.append(f"| `{rel}` | {fixes} | {status} |")

    lines.extend(
        [
            "",
            "## Remaining flagged headings",
            "",
        ]
    )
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

    lines.extend(
        [
            "## Prevention",
            "",
            "- `demote_numbered_paragraph_headings()` in `scripts/post_patch.py`",
            "- Called from `scripts/format.py` after formatting normy/kalendarz/OWMR sections",
            "- `patch_heading_hierarchy()` runs in `post_patch.py` main pipeline",
            "",
        ]
    )

    (ROOT / "QA_HEADINGS.md").write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Audit/fix markdown heading hierarchy")
    parser.add_argument(
        "--fix",
        action="store_true",
        help="Apply surgical heading fixes (default: audit only)",
    )
    parser.add_argument("--json", action="store_true", help="Print findings as JSON")
    args = parser.parse_args()

    per_file: dict[str, int] = {}
    if args.fix:
        files_changed, total_fixes, per_file = patch_heading_hierarchy()
        print(f"Fixed {total_fixes} issues in {files_changed} files")

    findings, count = audit_heading_issues()
    if args.json:
        print(json.dumps({"findings": findings, "per_file": per_file}, ensure_ascii=False, indent=2))
    else:
        print(f"Suspicious headings: {count}")
        for item in findings[:40]:
            print(
                f"  {item['file']}:{item['line']} "
                f"[{','.join(item['issues'])}] {item['text'][:80]}"
            )
        if count > 40:
            print(f"  ... and {count - 40} more")

    if args.fix:
        write_qa_report(per_file, findings)
        print("Updated QA_HEADINGS.md — run scripts/generate_heading_qa.py for full inventory")
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "validate.py")],
            cwd=ROOT,
            capture_output=True,
            text=True,
        )
        print(result.stdout)
        if result.returncode != 0:
            print(result.stderr, file=sys.stderr)
            sys.exit(result.returncode)


if __name__ == "__main__":
    main()
