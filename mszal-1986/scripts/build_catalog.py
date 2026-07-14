#!/usr/bin/env python3
"""Build catalog.yaml from segment metadata."""

from __future__ import annotations

import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT, load_json  # noqa: E402

SEGMENTS_JSON = ROOT / "data" / "raw" / "segments.json"
CATALOG_PATH = ROOT / "catalog.yaml"


def parent_id(section_id: str) -> str | None:
    if "/" not in section_id:
        return None
    return section_id.split("/", 1)[0]


def build_catalog() -> dict:
    segments = load_json(SEGMENTS_JSON)
    entries = []
    for spec in segments:
        entries.append(
            {
                "id": spec["id"],
                "title": spec["title"],
                "path": spec["path"],
                "section": spec["section"],
                "languages": spec.get("languages", ["pl"]),
                "pdf_pages": spec.get("pdf_pages", []),
                "missal_pages": spec.get("missal_pages", []),
                "parent": parent_id(spec["id"]),
            }
        )

    tree: dict[str, list[str]] = {}
    for entry in entries:
        parent = entry["parent"] or "root"
        tree.setdefault(parent, []).append(entry["id"])

    return {
        "source": {
            "title": "Msza? rzymski dla diecezji polskich",
            "publisher": "Wydawnictwo Pallottinum, Pozna?",
            "year": 1986,
            "copyright": "Konferencja Episkopatu Polski",
            "pdf_pages": 1398,
        },
        "section_count": len(entries),
        "sections": entries,
        "tree": tree,
    }


def main() -> None:
    catalog = build_catalog()
    with CATALOG_PATH.open("w", encoding="utf-8") as handle:
        yaml.safe_dump(catalog, handle, allow_unicode=True, sort_keys=False)
    print(f"Wrote catalog with {catalog['section_count']} sections -> {CATALOG_PATH}")


if __name__ == "__main__":
    main()
