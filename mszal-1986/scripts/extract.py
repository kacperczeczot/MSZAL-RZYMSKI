#!/usr/bin/env python3
"""Extract raw text from the Msza? 1986 PDF into pages.jsonl."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import fitz

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import (  # noqa: E402
    DATA_RAW,
    FOOTNOTE_START_RE,
    HYPHEN_JOIN,
    PDF_PATH,
    PAGES_JSONL,
    detect_missal_page,
    fix_line_spacing,
    is_all_caps,
    is_footnote_line,
    is_header_footer,
    split_inline_footnotes,
)

SYLLABLE_BREAK = re.compile(
    r"[\u0105\u0107\u0119\u0142\u0144\u00f3\u015b\u017a\u017c]-\s+[\u0105\u0107\u0119\u0142\u0144\u00f3\u015b\u017a\u017c]",
    re.I,
)

SENTENCE_END = re.compile(r"[.!?\u2026\"'\)]$")
NUMBERED_PARA = re.compile(r"^\d+\.?\s*$")
FOOTNOTE_Y_THRESHOLD = 655
OWMR_PAGE_RANGE = range(18, 68)


def extract_page_lines_spatial(page: fitz.Page) -> list[str]:
    """Separate body from bottom-of-page footnotes using Y coordinates."""
    body: list[str] = []
    foot_items: list[tuple[float, float, str]] = []
    for block in page.get_text("dict")["blocks"]:
        if block["type"] != 0:
            continue
        for line in block["lines"]:
            text = " ".join(span["text"] for span in line["spans"]).strip()
            if not text or text == ".":
                continue
            y0 = line["bbox"][1]
            x0 = line["bbox"][0]
            if y0 >= FOOTNOTE_Y_THRESHOLD or (
                y0 >= 620 and FOOTNOTE_START_RE.match(text)
            ):
                foot_items.append((y0, x0, text))
            else:
                body.append(text)
    foot_items.sort(key=lambda item: (item[0], item[1]))
    footnotes = [text for _, _, text in foot_items]
    return body + footnotes


def extract_page_text(page: fitz.Page, *, pdf_page: int, preserve_syllables: bool) -> list[str]:
    if not preserve_syllables and pdf_page in OWMR_PAGE_RANGE:
        return extract_page_lines_spatial(page)
    return page.get_text("text").splitlines()


def should_join_lines(current: str, nxt: str) -> bool:
    if not current or not nxt:
        return False
    if HYPHEN_JOIN.search(current):
        return True
    if NUMBERED_PARA.match(current):
        return False
    if current.isupper() and len(current) > 3 and is_all_caps(current):
        return False
    if is_all_caps(nxt) and len(nxt) > 3:
        return False
    if is_footnote_line(current) or is_footnote_line(nxt):
        return False
    if SENTENCE_END.search(current):
        return False
    if nxt[0].islower() or nxt[0] in "([ \u201e":
        return True
    if not SENTENCE_END.search(current) and len(nxt.split()) <= 10 and not nxt.isupper():
        return True
    return False


def reorder_footnotes(lines: list[str]) -> list[str]:
    """Move footnote blocks that appear before body continuations at page breaks."""
    result: list[str] = []
    idx = 0
    while idx < len(lines):
        line = lines[idx]
        if is_footnote_line(line):
            footnotes: list[str] = []
            body_after: list[str] = []
            while idx < len(lines) and is_footnote_line(lines[idx]):
                footnotes.append(lines[idx])
                idx += 1
            while idx < len(lines) and not is_footnote_line(lines[idx]):
                if is_all_caps(lines[idx]) and len(lines[idx]) > 15:
                    break
                if NUMBERED_PARA.match(lines[idx]):
                    break
                body_after.append(lines[idx])
                idx += 1
            result.extend(body_after)
            result.extend(footnotes)
            continue
        result.append(line)
        idx += 1
    return result


def merge_wrapped_lines(lines: list[str]) -> list[str]:
    merged: list[str] = []
    idx = 0
    while idx < len(lines):
        line = lines[idx]
        if is_footnote_line(line):
            merged.append(line)
            idx += 1
            continue
        while idx + 1 < len(lines) and should_join_lines(line, lines[idx + 1]):
            nxt = lines[idx + 1]
            if is_footnote_line(nxt):
                break
            if HYPHEN_JOIN.search(line):
                line = line.rstrip("-") + nxt
            else:
                line = line + " " + nxt
            idx += 1
        merged.append(line)
        idx += 1
    return merged


def postprocess_line(line: str) -> list[str]:
    """Normalize spacing and peel inline footnotes onto separate lines."""
    line = fix_line_spacing(line)
    body, notes = split_inline_footnotes(line)
    result = [body] if body else []
    result.extend(notes)
    return result


def clean_lines(lines: list[str], preserve_syllables: bool) -> list[str]:
    cleaned: list[str] = []
    for line in lines:
        stripped = line.strip()
        if not stripped:
            if cleaned and cleaned[-1] != "":
                cleaned.append("")
            continue
        if is_header_footer(stripped):
            continue
        if stripped == ".":
            continue
        for part in postprocess_line(stripped):
            if part:
                cleaned.append(part)

    if preserve_syllables:
        return [line for line in cleaned if line != ""]

    cleaned = reorder_footnotes(cleaned)
    cleaned = merge_wrapped_lines(cleaned)
    final: list[str] = []
    for line in cleaned:
        for part in postprocess_line(line):
            if part:
                final.append(part)
    return [line for line in final if line != ""]


def page_has_syllable_breaks(text: str) -> bool:
    return bool(SYLLABLE_BREAK.search(text)) or "po-sta-no-wie-nie" in text


def extract(pdf_path: Path = PDF_PATH, output_path: Path = PAGES_JSONL) -> int:
    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF not found: {pdf_path}")

    doc = fitz.open(pdf_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    count = 0
    with output_path.open("w", encoding="utf-8") as handle:
        for index in range(doc.page_count):
            pdf_page = index + 1
            preserve = 491 <= pdf_page <= 676 or page_has_syllable_breaks(
                doc[index].get_text("text")
            )
            raw_lines = extract_page_text(doc[index], pdf_page=pdf_page, preserve_syllables=preserve)
            raw_text = "\n".join(raw_lines)
            non_empty = [line.strip() for line in raw_lines if line.strip()]
            suffix, missal_value = detect_missal_page(non_empty)
            clean = clean_lines(raw_lines, preserve_syllables=preserve)

            record = {
                "pdf_page": pdf_page,
                "missal_suffix": suffix,
                "missal_page": missal_value,
                "raw_line_count": len(non_empty),
                "clean_line_count": len(clean),
                "preserve_syllables": preserve,
                "raw_text": raw_text,
                "lines": clean,
            }
            handle.write(json.dumps(record, ensure_ascii=False) + "\n")
            count += 1

    doc.close()
    return count


def main() -> None:
    total = extract()
    print(f"Extracted {total} pages -> {PAGES_JSONL}")


if __name__ == "__main__":
    main()
