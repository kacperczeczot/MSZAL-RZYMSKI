#!/usr/bin/env python3
"""Segment extracted pages into logical sections."""

from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import PAGES_JSONL, SEGMENTS_JSON, ROOT, load_pages, save_json

SECTION_MAP = ROOT / "data" / "raw" / "section_map.json"


def missal_label(page: dict) -> str | None:
    if not page.get("missal_page"):
        return None
    label = str(page["missal_page"])
    suffix = page.get("missal_suffix")
    if suffix == "bracket":
        return f"[{label.strip('[]')}]"
    if suffix == "star":
        return f"{label}*"
    if suffix == "prime":
        return f"{label}'"
    if suffix == "double_prime":
        return f'{label}"'
    return label


def segment() -> list[dict]:
    pages = load_pages()
    page_map = {page["pdf_page"]: page for page in pages}
    specs = json.loads(SECTION_MAP.read_text(encoding="utf-8"))
    segments = []
    for spec in specs:
        start, end = spec["pdf_start"], spec["pdf_end"]
        section_pages = [page_map[p] for p in range(start, end + 1) if p in page_map]
        missal = [missal_label(p) for p in section_pages if missal_label(p)]
        segments.append({
            **spec,
            "pdf_pages": [start, end],
            "missal_pages": [missal[0], missal[-1]] if missal else [],
            "page_numbers": list(range(start, end + 1)),
        })
    save_json(SEGMENTS_JSON, segments)
    return segments


def main() -> None:
    segments = segment()
    print(f"Segmented {len(segments)} sections -> {SEGMENTS_JSON}")


if __name__ == "__main__":
    main()
