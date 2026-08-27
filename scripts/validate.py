#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Validate generated markdown against PDF source expectations."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import fitz

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import CONTENT, PDF_PATH, ROOT, audit_file_footnotes

KOLEKTA_RE = re.compile(r"^#{3,4} Kolekta\s*$", re.M | re.I)
KOLEKTA_RAW_RE = re.compile(r"^KOLEKTA\s*$", re.M)

SPOT_CHECKS = [
    {"name": "1 Niedziela Adwentu", "file": "content/04-msze-czasu/01-adwent.md", "must_include": ["1 NIEDZIELA ADWENTU", "### Kolekta", "### Antyfona na wej\u015bcie"]},
    {"name": "Wigilia Paschalna", "file": "content/04-msze-czasu/07-okres-wielkanocny.md", "must_include": ["WIGILIA PASCHALNA", "NIEDZIELA WIELKANOCNA"]},
    {"name": "1 Niedziela Wielkiego Postu", "file": "content/04-msze-czasu/04-wielki-post.md", "must_include": ["1 NIEDZIELA WIELKIEGO POSTU", "### Kolekta"]},
    {"name": "Niedziela Palmowa", "file": "content/04-msze-czasu/05-wielki-tydzien.md", "must_include": ["NIEDZIELA PALMOWA", "M\u0118KI PA\u0143SKIEJ"]},
    {"name": "Najswietszej Trojcy", "file": "content/04-msze-czasu/09-uroczystosci-ruchome.md", "must_include": ["NAJ\u015aWI\u0118TSZEJ TR\u00d3JCY", "NAJ\u015aWI\u0118TSZEGO CIA\u0141A", "### Kolekta"]},
    {"name": "Sanctorum styczen", "file": "content/06-sanctorum/01-styczen.md", "must_include": ["STYCZE\u0143", "BAZYLEGO WIELKIEGO", "### Kolekta"]},
    {"name": "Commune pasterze", "file": "content/07-msze-wspolne/04-pasterze.md", "must_include": ["MSZE WSP\u00d3LNE O PASTERZACH", "pasterz", "#### Kolekta"]},
    {"name": "Msza za Kosciol", "file": "content/09-msze-okolicznosciowe/01-zycie-kosciola.md", "must_include": ["MSZA ZA KO\u015aCI\u00d3\u0141", "#### Kolekta"]},
    {"name": "Msze za zmarlych", "file": "content/11-msze-za-zmarlych/01-msze-pogrzebowe.md", "must_include": ["## I. MSZE POGRZEBOWE", "### 1. MSZA POGRZEBOWA", "#### Kolekta"]},
    {"name": "Msze wotywne", "file": "content/10-msze-wotywne/01-chrystus-i-tajemnice.md", "must_include": ["## 1. MSZA O NAJ\u015aWI\u0118TSZEJ TR\u00d3JCY", "## 3. MSZA O NAJ\u015aWI\u0118TSZEJ EUCHARYSTII", "### Kolekta"]},
    {"name": "OWMR wstep", "file": "content/01-owmr/01-wstep.md", "must_include": ["Chrystus Pan", "\u015aWIADECTWO NIEZMIENIONEJ WIARY", "DOSTOSOWANIE DO NOWYCH WARUNK\u00d3W"]},
    {"name": "Modlitwy eucharystyczne", "file": "content/05-ordo-missae/04-modlitwy-eucharystyczne.md", "must_include": ["KANON RZYMSKI", "GC Ojcze", "1K Pami\u0119taj"]},
    {"name": "Ordo lacina", "file": "content/14-lacina/01-ordo-cum-populo.md", "must_include": ["RITUS INITIALES", "In n\u00f3mine Patris", "**W.** Amen"]},
]


def count_pdf_kolekta() -> int:
    doc = fitz.open(PDF_PATH)
    total = sum(len(KOLEKTA_RAW_RE.findall(doc[i].get_text())) for i in range(doc.page_count))
    doc.close()
    return total


def count_md_kolekta() -> int:
    return sum(len(KOLEKTA_RE.findall(path.read_text(encoding="utf-8"))) for path in CONTENT.rglob("*.md"))


def check_latin() -> dict:
    ordo = (CONTENT / "14-lacina/01-ordo-cum-populo.md").read_text(encoding="utf-8")
    me = (CONTENT / "05-ordo-missae/04-modlitwy-eucharystyczne.md").read_text(encoding="utf-8")
    return {
        "ordo_cum_populo_latin_hits": len(re.findall(r"Populo|Sacerdos|Conf\u00edteor|Sanctus", ordo, re.I)),
        "me_gc_marker": "GC Ojcze" in me or "GC " in me,
        "me_1k_marker": "1K Pami\u0119taj" in me or "1K " in me,
        "me_canon_heading": "KANON RZYMSKI" in me,
        "ordo_has_in nomine": "In n\u00f3mine" in ordo or "In nomine" in ordo,
    }


def check_footnotes() -> dict:
    """Audit footnote integrity across all markdown content files."""
    issues: list[dict] = []
    owmr_issues: list[dict] = []
    for path in sorted(CONTENT.rglob("*.md")):
        rel = str(path.relative_to(ROOT))
        report = audit_file_footnotes(path.read_text(encoding="utf-8"), rel)
        if not report["ok"] or report["gaps"]:
            entry = {k: v for k, v in report.items() if k != "ok" and v}
            issues.append(entry)
            if rel.startswith("content/01-owmr/"):
                owmr_issues.append(entry)
    merged_remaining = sum(1 for item in issues if item.get("merged_lines"))
    return {
        "files_with_issues": len(issues),
        "merged_lines_remaining": merged_remaining,
        "owmr_files_with_issues": len(owmr_issues),
        "issues": issues,
        "footnotes_ok": merged_remaining == 0,
    }


def validate() -> dict:
    pdf_kolekta = count_pdf_kolekta()
    md_kolekta = count_md_kolekta()
    spot_results = []
    for check in SPOT_CHECKS:
        subpath = check["file"].replace("content/", "")
        text = (CONTENT / subpath).read_text(encoding="utf-8")
        missing = [item for item in check["must_include"] if item not in text]
        spot_results.append({"name": check["name"], "file": check["file"], "ok": not missing, "missing": missing})
    md_files = sorted(str(p.relative_to(ROOT)) for p in CONTENT.rglob("*.md"))
    latin = check_latin()
    footnotes = check_footnotes()
    return {
        "markdown_file_count": len(md_files),
        "kolekta_pdf": pdf_kolekta,
        "kolekta_markdown": md_kolekta,
        "kolekta_delta": md_kolekta - pdf_kolekta,
        "kolekta_ok": abs(md_kolekta - pdf_kolekta) <= 15,
        "spot_checks": spot_results,
        "spot_checks_ok": all(item["ok"] for item in spot_results),
        "latin": latin,
        "latin_ok": latin["ordo_cum_populo_latin_hits"] > 10 and latin["me_canon_heading"],
        "footnotes": footnotes,
        "footnotes_ok": footnotes["footnotes_ok"],
        "files": md_files,
    }


def main() -> None:
    report = validate()
    out = ROOT / "data/raw/validation.json"
    out.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print("Validation report")
    print(f"  Markdown files: {report['markdown_file_count']}")
    print(f"  KOLEKTA PDF: {report['kolekta_pdf']}")
    print(f"  KOLEKTA MD:  {report['kolekta_markdown']} (delta {report['kolekta_delta']:+d})")
    print(f"  KOLEKTA OK:  {report['kolekta_ok']}")
    print(f"  Spot checks: {sum(1 for s in report['spot_checks'] if s['ok'])}/{len(report['spot_checks'])}")
    print(f"  Latin OK:    {report['latin_ok']}")
    print(f"  Footnotes:   {report['footnotes']['files_with_issues']} files with issues "
          f"({report['footnotes']['merged_lines_remaining']} merged-line files remaining)")
    for spot in report["spot_checks"]:
        status = "OK" if spot["ok"] else "FAIL"
        print(f"    [{status}] {spot['name']}")
        if spot["missing"]:
            print(f"          missing: {spot['missing']}")
    if not report["kolekta_ok"] or not report["spot_checks_ok"] or not report["latin_ok"]:
        sys.exit(1)


if __name__ == "__main__":
    main()
