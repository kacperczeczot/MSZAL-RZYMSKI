#!/usr/bin/env python3
"""Apply manual content patches that cannot yet be fully automated."""

from __future__ import annotations

import re
import sys
from pathlib import Path

import fitz

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import (  # noqa: E402
    PDF_PATH,
    MASS_PARTS,
    fix_line_spacing,
    convert_file_footnotes,
    convert_body_footnote_refs,
    format_footnote_definition,
    fix_merged_footnote_definitions_in_text,
    audit_file_footnotes,
    polish_ordo_dialog_lines,
    normalize_missal_symbols,
    VERSE_BREAK_INLINE,
    split_merged_owmr_paragraphs,
    split_merged_owmr_paragraph_line,
    fix_digit_paren_sublist_punctuation,
    normalize_markdown_spacing,
)

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "content"
SPIS_PATH = ROOT.parent / "SPIS-TRESCI.md"
CONTENT_PATHS = {
    "wstep": Path("00-wstep/01-wstep.md"),
    "zmarli": Path("11-msze-za-zmarlych/04-modlitwy-za-zmarlych.md"),
}
FOOTNOTE_Y = 655
FN_START = re.compile(r"^(\d+)\.\s+")
CHAPTER_PAGES = {
    "rozdzial-i": (23, 23),
    "rozdzial-ii": (24, 34),
    "rozdzial-iii": (34, 36),
    "rozdzial-iv": (37, 55),
    "rozdzial-v": (56, 60),
    "rozdzial-vi": (60, 62),
    "rozdzial-vii": (63, 65),
    "rozdzial-viii": (66, 67),
}
CHAPTER_STOP = {
    "rozdzial-i": "ROZDZIA\u0141 II",
    "rozdzial-ii": "ROZDZIA\u0141 III",
    "rozdzial-iii": "ROZDZIA\u0141 IV",
    "rozdzial-iv": "ROZDZIA\u0141 V",
    "rozdzial-v": "ROZDZIA\u0141 VI",
    "rozdzial-vi": "ROZDZIA\u0141 VII",
    "rozdzial-vii": "ROZDZIA\u0141 VIII",
    "rozdzial-viii": None,
}
CHAPTER_FILES = {
    "rozdzial-i": "02-rozdzial-i.md",
    "rozdzial-ii": "03-rozdzial-ii.md",
    "rozdzial-iii": "04-rozdzial-iii.md",
    "rozdzial-iv": "05-rozdzial-iv.md",
    "rozdzial-v": "06-rozdzial-v.md",
    "rozdzial-vi": "07-rozdzial-vi.md",
    "rozdzial-vii": "08-rozdzial-vii.md",
    "rozdzial-viii": "09-rozdzial-viii.md",
}

KONSTYTUCJA_PRZYPISY = """### Przypisy

[^1]: Konst. apost. Quo Primam 14 lipca 1570 r.
[^2]: Por. Pius XII, Przemówienie do uczestników Pierwszego Międzynarodowego Kongresu Liturgii Pastorażowej, 22 września 1956 r.; AAS 48 (1956) 712.
[^3]: Por. Św. Kongr. Obrzędów, Dekret Dominicae Resurrectionis, 9 lutego 1951 r. AAS 43 (1951) 128 nn.; Dekret ogólny Maxima redemptionis nostrae mysteria, 16 list. 1955 r., AAS 47 (1955) 838 nn.
[^4]: KL, nr 21
[^5]: Por. KL, nr 50.
[^6]: Por. KL, nr 51.
[^7]: Por. KL, nr 58.
[^8]: Opuszczono mianowisko ojca. Por. KL nr 50.
[^9]: Por. KL nr 50.
[^10]: Por KL nr 50.
[^11]: Por KL nr 52.
[^12]: Por KL nr 53.
[^13]: Por KL nr 51.
[^14]: Por. Am 8, 11.
[^15]: Por. KL nr 38-40
"""

ROZDZIAL_I_PRZYPISY = """### Przypisy

[^1]: Por. KL nr 41; KK nr 11; DK nr 2, 5, 6; DB nr 30; DE nr 15; Święta Kong. Obrzędów, Instrukcja Eucharisticum mysterium, 25 maja 1967, nr 3 e, 6; AAS 59 (1967) 542, 544-545.
[^2]: Por. KL nr 10.
[^3]: Por. KL nr 102.
[^4]: Por. DK nr 5; KL nr 10;
[^5]: Por. KL nr 14, 19, 26, 28, 30.
[^6]: Por. KL nr 47.
[^7]: Por. KL nr 14.
[^8]: Por. KL nr 41.
[^9]: Por. DK nr 13.
[^10]: Por. KL nr 59.
[^11]: Por. o Mszach dla grup specjalnych: Św. Kongr. Kultu Bożego, Instrukcja Actio pastoralis, 15 maja 1969: AAS 61 (1969) 806-811; o Mszach z dziećmi: Dyrektorium o Mszach z dziećmi, 1 listopada 1973: AAS 66 (1974) 30-46; o łączeniu Liturgii godzin z Mszą: Ogólne wprowadzenie do Liturgii Godzin, wydanie wzorcowe 1971, nr 93-98.
[^12]: Por. KL nr 37-40.
"""

ROZDZIAL_II_PRZYPISY = """### Przypisy

[^13]: Por. DK nr 5; KL nr 33. AAS 59 (1967) 547
[^14]: Por. Sob. Tryd., Sesja XXII, r. I; Paweł VI, Enc. Eucharisticum mysterium, 25 maja 1967, nr 10: AAS 59 (1967) 547
[^15]: Por. KL nr 7; Paweł VI, Enc. Mysterium fidei, Uroczyste wyznanie wiary, 30 czerwca 1968, nr 24: AAS 60 (1968) 442
[^16]: Por. KL nr 56.
[^17]: Por. KL nr 48, 51; KO nr 21; DK nr 4.
[^18]: Por. KL nr 7, 33, 52; AAS 57 (1965) 764; Św. Kongr. Obrzędów, Instrukcja Eucharisticum mysterium, 25 maja 1967, nr 10:
[^19]: Por. KL, nr 33.
[^20]: Por. Św. Kongr. Kultu Bożego, Okólnik o Modlitwach eucharystycznych, 27 kwietnia 1973, nr 14: AAS 65 (1973) 346.
[^21]: Por. Św. Kongr. Obrzędów, Instrukcja Musicam sacram, 5 marca 1967, nr 14: AAS 59 (1967) 304.
[^22]: Por. KL nr 26, 27; Św. Kongr. Obrzędów, Instrukcja Eucharisticum mysterium, 25 maja 1967, nr 3 d: AAS 59 (1967) 542
[^23]: Por. KL nr 30.
[^24]: Por. Św. Kongr. Obrzędów, Instrukcja Musicam sacram, 5 marca 1967, nr 16 a: AAS 59 (1967) 305.
[^25]: Sermo 336, 1: PL 38, 1472
[^26]: Por. Św. Kongr. Obrzędów, Instrukcja Musicam sacram, 5 marca 1967, nr 7, 16: AAS 59 (1967) 302, 305; por. także Missale romanum, Ordo cantus Missae, wydanie wzorcowe 1972, Wstęp; Instrukcja Inter Oecumenici, 26 września 1964, nr 90: AAS 56 (1964) 897; Instrukcja Musicam sacram, 5 marca 1967, nr 47: AAS 59 (1967) 314.
[^27]: Por. KL nr 54; Św. Kongr. Obrzędów, Instrukcja Musicam sacram, 5 marca 1967, nr 7: AAS 59 (1967) 302.
[^28]: Por. KL nr 30.
[^29]: Por. KL nr 39.
[^30]: Por. KL nr 30; Św. Kongr. Obrzędów, Instr. Musicam sacram, 5 marca 1967, nr 17: AAS 59 (1967) 305.
[^31]: Por. KL nr 33.
[^32]: Por. KL, nr 7.
[^33]: Por. KL, nr 51.
[^34]: Por. Św. Kongr. Obrzędów, Instrukcja Inter Oecumenici, 26 września 1964, nr 50: AAS 56 (1964) 889
[^35]: Por. KL nr 52
[^36]: Por. Św. Kongr. Obrzędów, Instrukcja Inter Oecumenici, 26 września 1964, nr 54: AAS 56 (1964) 890.
[^37]: Por. Św. Kongr. Obrzędów, Instrukcja Inter Oecumenici, 26 września 1964, nr 53: AAS 56 (1964) 890.
[^38]: Por. KL nr 53.
[^39]: Por. Św. Kongr. Obrzędów, Instrukcja Inter Oecumenici, 26 września 1964, nr 56: AAS 56 (1964) 890.
[^40]: Por. KL nr 47; Św. Kongr. Obrzędów, Instrukcja Eucharisticum mysterium, 25 maja 1967, nr 3 a, b: AAS 59 (1967) 540-541; Instrukcja Eucharisticum mysterium, 25 maja 1967, nr 24: AAS 59 (1967) 554.
[^41]: Por. Św. Kongr. Obrzędów, Instrukcja Inter Oecumenici, 26 września 1964, nr 91: AAS 56 (1964) 898.
[^42]: Por. KL nr 48; DK nr 5; Św. Kongr. Obrzędów, Instrukcja Eucharisticum mysterium, 25 maja 1967, nr 12: AAS 59 (1967) 548-549.
[^43]: Por. Św. Kongr. Obrzędów, Instrukcja Eucharisticum mysterium, 25 maja 1967, nr 31, 32: AAS 59 (1967) 558-559; o możliwości powtórnego przyjmowania Komunii św. w tym samym dniu: por. KPK kan. 917.
[^44]: Por. Św. Kongr. Obrzędów, Instrukcja Eucharisticum mysterium, 25 maja 1967, nr 12, 33 a: AAS 59 (1967) 549, 559.
"""

OWMR_WSTEP_PRZYPISY = """### Przypisy

[^1]: Sesja XXII, 17 września 1562.
[^2]: KL nr 47; por. KK nr 3, 28; DP nry 2, 4, 5.
[^3]: Por. Sacram. Veronense, wyd. Mohlberg, nr 93.
[^4]: Por. 3 Modlitwa eucharystyczna.
[^5]: Por. 4 Modlitwa eucharystyczna.
[^6]: KL nr 7, 47; DL nr 5, 18.
[^7]: Por. Pius XII, Enc. Humani generis: AAS 42 (1950) 570-571; Paweł VI, Enc. Mysterium fidei, (1968) 442-443; Św. Kongr. Obrzędów, Instr. Eucharisticum mysterium, 25 maja 1967, nr 3 f, 9: AAS 59 (1967) 543, 547.
[^8]: Por. Sesja XIII, 11 października 1551: DS 1640; Uroczyste wyznanie wiary, 30 czerwca 1968, nr 24, AAS 60 (1968) 442-443; 3 września 1965: AAS 57 (1965) 762-769.
[^9]: Por. DK nr 2.
[^10]: Por. KL nr 11.
[^11]: KL nr 50.
[^12]: Sesja XXII, Doctr. de SS. Missae Sacrificio, cap. 8.
[^13]: Sesja XXII, Doctr. de SS. Missae Sacrificio, cap. 9.
[^14]: Tamże, cap. 8: DS 1749.
[^15]: Por. KL nr 33.
[^16]: Tamże, nr 36.
[^17]: Tamże, nr 52.
[^18]: Tamże, nr 35, 3.
[^19]: Tamże, nr 55.
[^20]: Sesja XXII, Doctrina de SS. Missae Sacrificio, cap. 6.
[^21]: Por. KL nr 55.
"""


def replace_przypisy_block(path: Path, new_block: str) -> bool:
    text = path.read_text(encoding="utf-8")
    marker = "### Przypisy"
    if marker not in text:
        path.write_text(text.rstrip() + "\n\n" + new_block.strip() + "\n", encoding="utf-8")
        return True
    head, _tail = text.rsplit(marker, 1)
    path.write_text(head.rstrip() + "\n\n" + new_block.strip() + "\n", encoding="utf-8")
    return True


def extract_chapter_footnotes(doc: fitz.Document, start: int, end: int, stop_at: str | None) -> list[str]:
    raw: list[tuple[int, float, float, str]] = []
    for page_num in range(start, end + 1):
        page = doc[page_num - 1]
        stop = False
        for block in page.get_text("dict")["blocks"]:
            if block["type"] != 0:
                continue
            for line in block["lines"]:
                text = " ".join(span["text"] for span in line["spans"]).strip()
                if not text or text == ".":
                    continue
                y0 = line["bbox"][1]
                x0 = line["bbox"][0]
                if stop_at and y0 < FOOTNOTE_Y and text.upper() == stop_at and page_num > start:
                    stop = True
                    break
                if y0 >= FOOTNOTE_Y or (y0 >= 620 and FN_START.match(text)):
                    raw.append((page_num, y0, x0, fix_line_spacing(text)))
            if stop:
                break
        if stop:
            break

    raw.sort(key=lambda item: (item[0], item[1], item[2]))

    merged: dict[str, str] = {}
    order: list[str] = []
    current: str | None = None
    for _page, _y, _x, line in raw:
        match = FN_START.match(line)
        if match:
            current = match.group(1)
            if current not in merged:
                order.append(current)
            merged[current] = line
        elif current:
            prev = merged[current]
            if prev.endswith("-") or prev.rstrip().endswith("Instruk-"):
                merged[current] = prev.rstrip("-") + line
            else:
                merged[current] = f"{prev} {line}"
    return [merged[num] for num in order]


def build_przypisy_block(notes: list[str]) -> str:
    lines = ["### Przypisy", ""]
    lines.extend(format_footnote_definition(note) for note in notes)
    return "\n".join(lines)


BODY_BLEED_MARKERS = (
    "Jednakże podczas",
    "Modlitwa eucharystyczna wymaga",
    "Zasadniczą część liturgii",
    "Po pozdrowieniu ludu",
    "tylko psalm responsoryjny",
    "Należy zwrócić baczną",
    "Liczba innych ołtarzy",
    "mowania Komunii",
    "Śpiewać można albo",
    "Wyznanie wiary",
    "z Mszą, na albę",
)


def sanitize_footnote_text(text: str) -> str:
    for marker in BODY_BLEED_MARKERS:
        if marker in text:
            text = text[: text.index(marker)].strip()
    text = re.sub(r"\s+\d+\.\s+Por\.", ". Por.", text)
    return text.strip()


def sanitize_przypisy_block(path: Path) -> None:
    text = path.read_text(encoding="utf-8")
    if "### Przypisy" not in text:
        return
    head, tail = text.split("### Przypisy", 1)
    notes = []
    for line in tail.splitlines():
        line = line.strip()
        if line.startswith("> "):
            cleaned = sanitize_footnote_text(line[2:])
            if cleaned and re.match(r"^\d+\.", cleaned):
                notes.append(format_footnote_definition(cleaned))
    if notes:
        path.write_text(head.rstrip() + "\n\n### Przypisy\n\n" + "\n".join(notes) + "\n", encoding="utf-8")


PL_BOOK = (
    r"(?:1\s+)?(?:Kor|J|Tes)|"
    r"Mt|Łk|Mk|J|Ps|Dz|Kol|Hbr|Rdz|Jr|Jl|Est|Am|Wj"
)
LA_BOOK = (
    r"(?:2\s+)?(?:Tim|Kor)|"
    r"Mt|Mc|Mk|Lc|Io|Ps|Zac|Act"
)
BOOK_PREFIX = r"(?:por\.|Cfr|Albo:)\s+"
TRUNCATED_REF_FIXES = {
    "Por. Dz    1,,,": "Por. Dz 1, 14",
    "Por. Łk    11,,,": "Por. Łk 11, 27",
    "Mt    16,,,": "Mt 16, 24",
}


def _bible_citation_patterns() -> list[tuple[str, str]]:
  """Regex replacements for footnote/comma corruption in Bible refs."""
  patterns: list[tuple[str, str]] = []
  for book in (PL_BOOK, LA_BOOK):
    patterns.extend(
      [
        # Footnote marker where chapter number should be: J [^6], -> J 6,
        (rf"\b({book})\s+\[\^(\d{{1,3}})\],", r"\1 \2,"),
        # Comma artifacts: Mt    18,,, 20 -> Mt 18, 20
        (rf"\b({book})\s+(\d+)\s*,{{2,}}\s*,?\s*", r"\1 \2, "),
        # Same after Por./Cfr prefixes
        (rf"({BOOK_PREFIX})({book})\s+\[\^(\d{{1,3}})\],", r"\1\2 \3,"),
        (rf"({BOOK_PREFIX})({book})\s+(\d+)\s*,{{2,}}\s*,?\s*", r"\1\2 \3, "),
      ]
    )
  patterns.extend(
    [
      # Parenthetical citations (OWMR style)
      (r"\(Mt\s+\[\^(\d+)\],,,+,?\s*(\d+)\)", r"(Mt \1,\2)"),
      (r"\(Mt\s+(\d+)\s*,,+,?\s*(\d+)\)", r"(Mt \1,\2)"),
      (r"\(Łk\s+\[\^(\d+)\],,,+,?\s*(\d+)\)", r"(Łk \1,\2)"),
      (r"\(Łk\s+(\d+)\s*,,+,?\s*(\d+)\)", r"(Łk \1,\2)"),
      (r"\(por\.\s+Kol\s+\[\^(\d+)\],,,+,?\s*(\d+)\)", r"(por. Kol \1,\2)"),
      (r"\(por\.\s+Kol\s+(\d+)\s*,,+,?\s*(\d+)\)", r"(por. Kol \1,\2)"),
      (r"\(por\.\s+Dz\s+\[\^(\d+)\],,,+,?\s*(\d+)\)", r"(por. Dz \1,\2)"),
      (r"\(por\.\s+Dz\s+(\d+)\s*,,+,?\s*(\d+)\)", r"(por. Dz \1,\2)"),
      (r"\(1\s+Kor\s+\[\^(\d+)\],,,+,?\s*(\d+)\)", r"(1 Kor \1,\2)"),
      (r"\(1\s+Kor\s+(\d+)\s*,,+,?\s*(\d+)\)", r"(1 Kor \1,\2)"),
      (r"\(por\.\s+Mt\s+\[\^(\d+)\],,,+,?\s*(\d+)\)", r"(por. Mt \1, \2)"),
      (r"\(por\.\s+Mt\s+(\d+)\s*,,+,?\s*(\d+)\)", r"(por. Mt \1, \2)"),
      (r"\(por\.\s+Łk\s+(\d+)\s*,,+,?\s*(\d+)\)", r"(por. Łk \1,\2)"),
      (r"\(por\.\s+Rdz\s+(\d+)\s*,,+,?\s*(\d+)\)", r"(por. Rdz \1, \2)"),
      (r"\(Mk\s+(\d+)\s*,,+,?\s*(\d+)\)", r"(Mk \1, \2)"),
      # OCR typo: l J -> 1 J
      (r"\bl J\s+(\d+)", r"1 J \1"),
      # Calendar dates corrupted like Dnia    29,,, 30
      (r"\bDnia\s+(\d+)\s*,{2,}\s*,?\s*(\d+)", r"Dnia \1, \2"),
    ]
  )
  return patterns


LETTERED_SUB_SPLIT = re.compile(r"(?<=[.:;,]) (?=[a-z]\) )")
LETTERED_SUB_INLINE = re.compile(r" (?=[a-z]\) )")
LETTERED_SUB_HEADING = re.compile(r"^#{1,6}\s+[A-Z]\)")
LETTERED_SUB_BLEED = re.compile(r"\. Różne formy odprawiania Mszy świetej (?=c\) )")
SUB_LIST_CONTEXT = re.compile(r"(?:^\d+\.\s|:\s*a\)|^a\))")


def _split_lettered_sublist_body(body: str) -> tuple[str, int]:
    """Split inline lettered sub-items within a single logical line."""
    body = body.replace(" b/ ", " b) ")
    body = LETTERED_SUB_BLEED.sub(".\n\n", body)
    splits = 0

    while LETTERED_SUB_SPLIT.search(body):
        parts = LETTERED_SUB_SPLIT.split(body, maxsplit=1)
        body = f"{parts[0]}\n\n{parts[1]}"
        splits += 1

    if SUB_LIST_CONTEXT.search(body):
        while LETTERED_SUB_INLINE.search(body):
            parts = LETTERED_SUB_INLINE.split(body, maxsplit=1)
            if len(parts) < 2:
                break
            body = f"{parts[0]}\n\n{parts[1]}"
            splits += 1

    return body, splits


def fix_lettered_sublist_line(line: str) -> tuple[str, int]:
    """Split inline a)/b)/c) sub-items onto separate paragraphs (per OWMR PDF layout)."""
    if not line or line.startswith("#") or line.startswith("[^"):
        return line, 0
    if LETTERED_SUB_HEADING.match(line):
        return line, 0

    prefix = ""
    body = line
    if body.startswith("> "):
        prefix = "> "
        body = body[2:]

    if not LETTERED_SUB_INLINE.search(body):
        return line, 0

    fixed_body, splits = _split_lettered_sublist_body(body)
    if splits == 0 and fixed_body == body:
        return line, 0
    return prefix + fixed_body, splits


def fix_lettered_sublist_punctuation(text: str) -> tuple[str, int]:
    """Apply lettered-sublist punctuation fixes to a markdown document."""
    total = 0
    out_lines: list[str] = []
    for line in text.splitlines():
        fixed, count = fix_lettered_sublist_line(line)
        out_lines.append(fixed)
        total += count
    return "\n".join(out_lines), total


def patch_lettered_sublists() -> tuple[int, int]:
    """Fix inline a)/b)/c) sublists in OWMR and Ordo rubric files."""
    paths = sorted((CONTENT / "01-owmr").glob("*.md"))
    paths.extend(sorted((CONTENT / "05-ordo-missae").glob("*.md")))
    files_changed = 0
    splits_total = 0
    for path in paths:
        original = path.read_text(encoding="utf-8")
        fixed, splits = fix_lettered_sublist_punctuation(original)
        if fixed != original:
            path.write_text(fixed + ("\n" if not fixed.endswith("\n") else ""), encoding="utf-8")
            files_changed += 1
            splits_total += splits
    return files_changed, splits_total


def patch_digit_paren_sublists() -> tuple[int, int]:
    """Fix inline 1)/2)/3) sublists merged onto one line during OCR extraction."""
    paths = sorted((CONTENT / "01-owmr").glob("*.md"))
    files_changed = 0
    splits_total = 0
    for path in paths:
        original = path.read_text(encoding="utf-8")
        fixed, splits = fix_digit_paren_sublist_punctuation(original)
        if fixed != original:
            path.write_text(fixed + ("\n" if not fixed.endswith("\n") else ""), encoding="utf-8")
            files_changed += 1
            splits_total += splits
    return files_changed, splits_total


def patch_bible_citations() -> int:
    """Fix footnote markers merged into Bible verse numbers during PDF extraction."""
    patterns = _bible_citation_patterns()
    fixes = 0
    for path in CONTENT.rglob("*.md"):
        text = path.read_text(encoding="utf-8")
        original = text
        for broken, repaired in TRUNCATED_REF_FIXES.items():
            text = text.replace(broken, repaired)
        for pattern, repl in patterns:
            text = re.sub(pattern, repl, text)
        if text != original:
            path.write_text(text, encoding="utf-8")
            fixes += 1
    return fixes


def patch_owmr_footnotes() -> None:
    replace_przypisy_block(CONTENT / "01-owmr" / "02-rozdzial-i.md", ROZDZIAL_I_PRZYPISY)
    replace_przypisy_block(CONTENT / "01-owmr" / "03-rozdzial-ii.md", ROZDZIAL_II_PRZYPISY)
    for chapter in CHAPTER_PAGES:
        path = CONTENT / "01-owmr" / CHAPTER_FILES[chapter]
        if path.exists():
            sanitize_przypisy_block(path)


NORMY_PATH = CONTENT / "02-normy-roku-liturgicznego" / "01-normy-roku-liturgicznego.md"
KALENDARZ_PATH = CONTENT / "03-kalendarz-diecezji-polskich" / "01-kalendarz-diecezji-polskich.md"

ORPHAN_FN_LINE_RE = re.compile(
    r"^\d+\.\s+(?:Por\.|KL\b|Św\.)",
    re.I,
)
ORPHAN_FN_BLEED_RE = re.compile(
    r"^\d+\.\s+Por\.\s+KL\s+nr\s+\[\^",
    re.I,
)
KALENDARZ_INLINE_FN_RE = re.compile(
    r"^\d+\.\s+Por\.\s+Św\.\s+Kongr\.\s+Kultu\s+Bożego,\s+Instr\.\s+Calendaria",
    re.I,
)


def _remove_orphan_footnote_lines(lines: list[str]) -> tuple[list[str], int]:
    """Drop standalone footnote-definition lines wrongly left in body text."""
    kept: list[str] = []
    removed = 0
    for line in lines:
        stripped = line.strip()
        if ORPHAN_FN_LINE_RE.match(stripped) or ORPHAN_FN_BLEED_RE.match(stripped):
            removed += 1
            continue
        kept.append(line)
    return kept, removed


def patch_kalendarz_footnotes() -> int:
    """Move inline Calendaria-particularia footnote blob into ## Przypisy."""
    if not KALENDARZ_PATH.exists():
        return 0
    text = KALENDARZ_PATH.read_text(encoding="utf-8")
    if "## Przypisy" in text and "[^15]:" in text:
        return 0
    lines = text.splitlines()
    fixed: list[str] = []
    moved = 0
    fn_def = (
        "[^15]: Por. Św. Kongr. Kultu Bożego, Instr. Calendaria particularia, "
        "24 czerwca 1970: AAS 62 (1970) 651-663."
    )
    for line in lines:
        if KALENDARZ_INLINE_FN_RE.match(line.strip()):
            moved += 1
            before, _sep, after = line.partition(". b)")
            if after:
                fixed.append(before.rstrip(". ") + ".")
                fixed.append("")
                fixed.append("b)" + after)
            continue
        fixed.append(line)
    if not moved:
        return 0
    while fixed and not fixed[-1].strip():
        fixed.pop()
    if "## Przypisy" not in "\n".join(fixed):
        fixed.extend(["", "## Przypisy", "", fn_def])
    KALENDARZ_PATH.write_text("\n".join(fixed) + "\n", encoding="utf-8")
    return moved


def patch_normy_footnotes() -> int:
    """Convert inline normy/kalendarz footnote blobs to [^n] refs + Przypisy blocks."""
    moved = patch_kalendarz_footnotes()
    if not NORMY_PATH.exists():
        return moved
    text = NORMY_PATH.read_text(encoding="utf-8")
    if "## Przypisy — Pismo apostolskie" in text:
        return moved
    lines, removed = _remove_orphan_footnote_lines(text.splitlines())
    text = "\n".join(lines)

    # §16: attach [^4][^5] to item a), split b)/c)
    text = re.sub(
        r"(dniami liturgicznymi)\.\s*\n\s*\n(?:4\. Por\. KL nr 103-104\.\s*\n\s*\n)?"
        r"5\. Por\. KL nr 111\.\s+b\)",
        r"\1.[^4][^5]\n\nb)",
        text,
    )
    text = re.sub(
        r"(dniami liturgicznymi)\.\s*\n\s*4\. Por\. KL nr 103-104\.\s*\n\s*"
        r"5\. Por\. KL nr 111\.\s+b\)",
        r"\1.[^4][^5]\n\nb)",
        text,
    )
    if "dniami liturgicznymi." in text and "[^4][^5]" not in text:
        text = text.replace(
            "dniami liturgicznymi.",
            "dniami liturgicznymi.[^4][^5]",
            1,
        )

    # Remove mid-body footnote bleed after §25
    text = re.sub(
        r"\(por\. nr 7\)\.\s+ty 1966, II, § 3: AAS 58 \(1966\) 184\.\s*",
        "(por. nr 7).\n\n",
        text,
    )

    # Fix date ranges mis-converted to footnote refs
    text = re.sub(
        r"między \[\^2\] a (\d+) stycznia",
        r"między 2 a \1 stycznia",
        text,
    )
    text = re.sub(
        r"dni od \[\^17\] do",
        "dni od 17 do",
        text,
    )

    # Strip errant footnote markers from headings
    text = re.sub(
        r"^(#{1,3}\s+.+?)\[\^(?:3|4|8|17)\]\s*$",
        r"\1",
        text,
        flags=re.M,
    )

    # Remove zakonnym footnote bleed on §9
    text = re.sub(r"(zakonnym)\[\^2\]", r"\1", text)

    # Split §9 / §10 merged line
    text = re.sub(
        r"(zakonnym)\.\s*\n\s*10\.",
        r"\1.\n\n10.",
        text,
    )
    text = re.sub(r"(zakonnym)\[\^2\]\s+10\.", r"\1.\n\n10.", text)

    # Detach footnote 3 bleed from §6 item d)
    text = re.sub(
        r"3\. Por\. KL nr 106\.\s+d\)",
        "d)",
        text,
    )
    text = re.sub(
        r"3\. Por\. KL nr \[\^3\]\.\s+d\)",
        "d)",
        text,
    )

    if removed:
        moved += removed
    NORMY_PATH.write_text(text.rstrip() + "\n", encoding="utf-8")
    return moved


def _split_markdown_frontmatter(text: str) -> tuple[str, str]:
    if text.startswith("---\n"):
        end = text.find("\n---\n", 4)
        if end != -1:
            return text[: end + 5], text[end + 5 :]
    return "", text


BLESSING_HEADING_RE = re.compile(r"^\d+\.\s+[A-ZĄĆĘŁŃÓŚŹŻ]")
ORDO_DIALOG_K_RE = re.compile(r"^\*\*K\.\*\*")
ORDO_DIALOG_W_RE = re.compile(r"^\*\*W\.\*\*")
CLOSING_BLESSING_RE = re.compile(r"Niech was błogosławi Bóg wszechmogący", re.I)


def _ordo_has_dialog_after(lines: list[str], start: int) -> bool:
    for idx in range(start, len(lines)):
        stripped = lines[idx].strip()
        if not stripped:
            continue
        if BLESSING_HEADING_RE.match(stripped) or stripped.startswith("###"):
            return False
        if ORDO_DIALOG_K_RE.match(stripped):
            return True
        if stripped.startswith("(") or stripped.startswith(">"):
            continue
        return False
    return False


def _ordo_find_misplaced_block(lines: list[str], heading_idx: int) -> tuple[int, int] | None:
    """Return dialog block immediately before an orphan numbered heading."""
    prev_heading = None
    for idx in range(heading_idx - 1, -1, -1):
        stripped = lines[idx].strip()
        if BLESSING_HEADING_RE.match(stripped):
            prev_heading = idx
            break

    if prev_heading is None:
        return None

    first_close: int | None = None
    for idx in range(prev_heading + 1, heading_idx):
        if CLOSING_BLESSING_RE.search(lines[idx]):
            for follow in range(idx, min(idx + 5, heading_idx)):
                if ORDO_DIALOG_W_RE.match(lines[follow].strip()) and "Amen" in lines[follow]:
                    first_close = follow
                    break
            if first_close is not None:
                break

    if first_close is None:
        return None

    start = first_close + 1
    while start < heading_idx:
        stripped = lines[start].strip()
        if not stripped:
            start += 1
            continue
        if stripped.startswith("###"):
            start += 1
            continue
        break
    end = heading_idx - 1
    while end > start and not lines[end].strip():
        end -= 1
    if start > end or not ORDO_DIALOG_K_RE.match(lines[start].strip()):
        return None
    return start, end


def fix_orphan_blessing_headings(text: str) -> tuple[str, int]:
    """Move dialog blocks that PDF extraction left before their numbered headings."""
    lines = text.splitlines()
    orphans = [
        idx
        for idx, line in enumerate(lines)
        if BLESSING_HEADING_RE.match(line.strip()) and not _ordo_has_dialog_after(lines, idx + 1)
    ]

    fixes = 0
    for heading_idx in reversed(orphans):
        block = _ordo_find_misplaced_block(lines, heading_idx)
        if block is None:
            continue
        start, end = block
        moved = lines[start : end + 1]
        lines = lines[:start] + lines[end + 1 :]
        heading_idx -= end - start + 1

        insert_at = heading_idx + 1
        if insert_at < len(lines) and not lines[insert_at].strip():
            lines[insert_at : insert_at] = moved
        else:
            lines[insert_at:insert_at] = [""] + moved
        fixes += 1

    return "\n".join(lines), fixes


def patch_blogoslawienstwa_heading_order() -> int:
    """Fix blessings whose K./W. dialog was extracted before the numbered heading."""
    path = CONTENT / "05-ordo-missae" / "07-uroczyste-blogoslawienstwa.md"
    if not path.exists():
        return 0
    original = path.read_text(encoding="utf-8")
    frontmatter, body = _split_markdown_frontmatter(original)
    fixed, fixes = fix_orphan_blessing_headings(body)
    # collapse triple blank lines introduced by moves
    fixed = re.sub(r"\n{3,}", "\n\n", fixed)
    if not fixed.endswith("\n"):
        fixed += "\n"
    updated = frontmatter + fixed
    if updated != original:
        path.write_text(updated, encoding="utf-8")
    return fixes


LACINA_SKIP_LINE = re.compile(
    r"^(#{1,6}\s|>\s|\*\*[KW]\.\*\*|---|id:|title:|missal_|pdf_|languages:|section:)"
)
LACINA_PAGE_MARKER = re.compile(r"^\d+\*\*$")
LACINA_PAGE_NUM_MERGE = re.compile(r"^(\d+\*\*)\s+(\d+\.)\s*(.*)$")
LACINA_PAGE_TEXT_MERGE = re.compile(r"^(\d+\*\*)\s+(.+)$")
LACINA_TRAILING_PAGE = re.compile(r"^(.+?)\s+(\d+\*\*)\s*$")
LACINA_GLUED_ITEM = re.compile(r"(.+?[.!?])\s+(\d{1,2})\.\s+(.+)$")
LACINA_TRAILING_ITEM = re.compile(r"(.+?[.!?])\s+(\d{1,2})\.\s*$")
LACINA_MID_PAGE_NUM = re.compile(r"^(.+?)\s+(\d+\*\*)\s+(\d+\.)\s*(.*)$")
LACINA_INLINE_PAGE_TEXT = re.compile(r"(.+?)\s+(\d+\*\*)\s+([A-ZÁÉÍÓÚÀÈÌÒÙÂÊÎÔÛÄËÏÖÜÑ].+)$")


def _lacina_should_split_item(num: str, rest: str) -> bool:
    """Heuristic: ordo step numbers vs. OCR noise in Latin ordo files."""
    try:
        value = int(num)
    except ValueError:
        return False
    if value < 1 or value > 60:
        return False
    if not rest:
        return True
    # New rubric paragraphs usually start with a capital letter or a label.
    return bool(re.match(r"[A-ZÁÉÍÓÚÀÈÌÒÙÂÊÎÔÛÄËÏÖÜÑĂĂ]", rest))


def _apply_lacina_verse_breaks(line: str) -> list[str]:
    stripped = line.strip()
    if not stripped or LACINA_SKIP_LINE.match(stripped) or " * " not in stripped:
        return [line.rstrip("\n")] if line.endswith("\n") else [line]
    prefix = ""
    body = stripped
    numbered = re.match(r"^(\d+\.\s+)(.*)$", stripped)
    if numbered:
        prefix = numbered.group(1)
        body = numbered.group(2)
    split_body = VERSE_BREAK_INLINE.sub("\n* ", body)
    if "\n" not in split_body:
        return [line.rstrip("\n")] if line.endswith("\n") else [line]
    parts = split_body.split("\n")
    out = [prefix + parts[0]] if prefix else [parts[0]]
    out.extend(parts[1:])
    return out


def _split_lacina_numbered_line(line: str) -> tuple[list[str], int]:
    """Split one lacina ordo line on page markers and glued step numbers."""
    stripped = line.strip()
    if not stripped or LACINA_SKIP_LINE.match(stripped):
        return [line.rstrip("\n")] if line.endswith("\n") else [line], 0

    splits = 0
    pieces: list[str] = [stripped]

    def emit(parts: list[str]) -> list[str]:
        nonlocal splits
        out: list[str] = []
        for piece in parts:
            piece = piece.strip()
            if not piece:
                continue
            match = LACINA_PAGE_NUM_MERGE.match(piece)
            if match:
                splits += 1
                out.append(match.group(1))
                remainder = match.group(2)
                if match.group(3):
                    remainder += " " + match.group(3)
                out.extend(emit([remainder]))
                continue
            match = LACINA_MID_PAGE_NUM.match(piece)
            if match:
                splits += 1
                out.append(match.group(1).rstrip())
                out.append(match.group(2))
                remainder = match.group(3)
                if match.group(4):
                    remainder += " " + match.group(4)
                out.extend(emit([remainder]))
                continue
            match = LACINA_INLINE_PAGE_TEXT.match(piece)
            if match:
                splits += 1
                out.append(match.group(1).rstrip())
                out.append(match.group(2))
                out.extend(emit([match.group(3)]))
                continue
            match = LACINA_PAGE_TEXT_MERGE.match(piece)
            if match and not re.match(r"^\d+\.", match.group(2)):
                splits += 1
                out.append(match.group(1))
                out.extend(emit([match.group(2)]))
                continue
            match = LACINA_TRAILING_PAGE.match(piece)
            if match:
                splits += 1
                out.extend(emit([match.group(1)]))
                out.append(match.group(2))
                continue

            changed = True
            while changed:
                changed = False
                trailing = LACINA_TRAILING_ITEM.match(piece)
                if trailing and _lacina_should_split_item(trailing.group(2), ""):
                    splits += 1
                    out.append(trailing.group(1))
                    out.append(f"{trailing.group(2)}.")
                    changed = False
                    piece = ""
                    break
                glued = LACINA_GLUED_ITEM.match(piece)
                if glued and _lacina_should_split_item(glued.group(2), glued.group(3)):
                    splits += 1
                    out.append(glued.group(1))
                    piece = f"{glued.group(2)}. {glued.group(3)}"
                    changed = True
                    continue
                out.append(piece)
                piece = ""
        return out

    result = emit(pieces)
    expanded: list[str] = []
    for piece in result:
        expanded.extend(_apply_lacina_verse_breaks(piece))
    return expanded, splits


def patch_lacina_numbering() -> tuple[int, int]:
    """Split merged ordo step numbers and page markers in Latin ordo files."""
    paths = [
        CONTENT / "14-lacina" / "01-ordo-cum-populo.md",
        CONTENT / "14-lacina" / "02-ordo-sine-populo.md",
    ]
    files_changed = 0
    splits_total = 0
    for path in paths:
        if not path.exists():
            continue
        original = path.read_text(encoding="utf-8")
        frontmatter, content = _split_markdown_frontmatter(original)
        out_lines: list[str] = []
        file_splits = 0
        for _ in range(6):
            round_splits = 0
            out_lines = []
            for line in content.splitlines():
                split_lines, n = _split_lacina_numbered_line(line)
                round_splits += n
                out_lines.extend(split_lines)
            file_splits += round_splits
            content = "\n".join(out_lines)
            if round_splits == 0:
                break
        updated_body = content
        if updated_body and not updated_body.endswith("\n"):
            updated_body += "\n"
        updated = frontmatter + updated_body
        if updated != original:
            path.write_text(updated, encoding="utf-8")
            files_changed += 1
            splits_total += file_splits
    return files_changed, splits_total


def patch_ordo_missal_formatting() -> tuple[int, int]:
    """Fix PUA cross glyphs, verse-break spacing, and orphan K./W. lines in Ordo."""
    paths = sorted((CONTENT / "05-ordo-missae").glob("*.md"))
    paths.extend(sorted((CONTENT / "14-lacina").glob("*.md")))
    files_changed = 0
    fixes = 0
    for path in paths:
        original = path.read_text(encoding="utf-8")
        frontmatter, content = _split_markdown_frontmatter(original)
        before_cross = content.count("\uf058")
        polished = polish_ordo_dialog_lines(content.splitlines())
        content = "\n".join(polished)
        content = normalize_missal_symbols(content)
        if content and not content.endswith("\n"):
            content += "\n"
        updated = frontmatter + content
        line_diffs = sum(
            1 for a, b in zip(original.splitlines(), updated.splitlines()) if a != b
        ) + abs(len(original.splitlines()) - len(updated.splitlines()))
        if updated != original:
            path.write_text(updated, encoding="utf-8")
            files_changed += 1
            fixes += max(before_cross, 0) + line_diffs
    return files_changed, fixes


def patch_ordo_files() -> None:
    modlitwy = CONTENT / "05-ordo-missae" / "04-modlitwy-eucharystyczne.md"
    if modlitwy.exists():
        text = modlitwy.read_text(encoding="utf-8")
        text = re.sub(
            r"> Kapłan z rozłożonymi rękami mówi: GC Ojcze nieskończenie dobry, \* pokornie Cię błagamy przez Jezusa Chrystusa, Twojego Syna, naszego Pana, \* składa ręce i mówi: abyś przyjął robi jeden znak krzyża nad chlebem i kielichem, mówiąc: i pobłogosławił . te święte dary ofiarne\. \* rozłożywszy ręce mówi: Składamy je Tobie przede wszystkim \* za Twój święty Kościół powszechny, \* razem z Twoim sługą, naszym Papieżem N\. \* i naszym biskupem N\. . \* oraz wszystkimi, którzy wiernie strzegą \* wiary katolickiej i apostolskiej\. \* Obdarz swój Kościół pokojem i jednością, \* otaczaj opieką i rządź nim na całej ziemi\.",
            "> Kapłan z rozłożonymi rękami mówi:\n> GC Ojcze nieskończenie dobry, * pokornie Cię błagamy przez Jezusa Chrystusa, Twojego Syna, naszego Pana, *\n> składa ręce i mówi: abyś przyjął\n> robi jeden znak krzyża nad chlebem i kielichem, mówiąc: i pobłogosławił te święte dary ofiarne. *\n> rozłożywszy ręce mówi: Składamy je Tobie przede wszystkim * za Twój święty Kościół powszechny, * razem z Twoim sługą, naszym Papieżem N. * i naszym biskupem N. * oraz wszystkimi, którzy wiernie strzegą * wiary katolickiej i apostolskiej. * Obdarz swój Kościół pokojem i jednością, * otaczaj opieką i rządź nim na całej ziemi.",
            text,
        )
        text = re.sub(r"\brobi jeden znak\b", "róbi jeden znak", text)
        text = re.sub(r"\b3 K\b", "1K", text)
        modlitwy.write_text(text, encoding="utf-8")

    msza = CONTENT / "05-ordo-missae" / "06-msza-bez-ludu.md"
    if msza.exists():
        text = msza.read_text(encoding="utf-8")
        text = text.replace(
            "Potem, stosownie do przepisów, kapłan razem z ministrantem odmawia Następną cześć liturgii, modlitwę powszechną, można odmówić również i w tej Mszy, wtedy kapłan odczytuje intencje, a ministrant odpowiada. s Przygotowanie darów i Modlitwa eucharystyczna odbywają się w zwykły sposób Obrzędy Komunii odbywają się jak w Mszy z udziałem ludu; wyjątek stanowi obrzęd łamania postaci. Kapłan recytując z ministrantem Baranku Boży, łamie hostię nad pateną.",
            "Potem, stosownie do przepisów, kapłan razem z ministrantem odmawia wyznanie wiary.\n\n> Następną część liturgii, modlitwę powszechną, można odmówić również i w tej Mszy, wtedy kapłan odczytuje intencje, a ministrant odpowiada.\n\n## LITURGIA EUCHARYSTYCZNA\n\n> Przygotowanie darów i Modlitwa eucharystyczna odbywają się w zwykły sposób.\n\n> Obrzędy Komunii odbywają się jak w Mszy z udziałem ludu; wyjątek stanowi obrzęd łamania postaci. Kapłan recytując z ministrantem Baranku Boży, łamie hostię nad pateną.",
        )
        text = text.replace("\n\nwyznanie wiary.\n", "\n")
        msza.write_text(text, encoding="utf-8")

    zmarli = CONTENT / CONTENT_PATHS["zmarli"]
    if zmarli.exists():
        text = zmarli.read_text(encoding="utf-8")
        text = re.sub(
            r"(Przez Chrystusa, Pana naszego\.)\s*MSZE DLA NIEKTÓRYCH KOŚCI.{2,4}W\s+\d+[\s\u201c\u201d\"']*",
            r"\1\n\n## MSZE DLA NIEKTÓRYCH KOŚCIOŁÓW\n\n",
            text,
        )
        text = re.sub(
            r"MSZE DLA NIEKTÓRYCH KOŚCI.{2,4}W\s+\d+[\s\u201c\u201d\"']*",
            "\n\n## MSZE DLA NIEKTÓRYCH KOŚCIOŁÓW\n\n",
            text,
        )
        text = re.sub(
            r"Dla niektórych kościołów\s+NAJŚWIĘTSZEJ",
            "\n\n### NAJŚWIĘTSZEJ",
            text,
        )
        text = re.sub(r"\s+Msze (pogrzebowe|za zmarłych)\s+\d+\"\s*", " ", text)
        text = re.sub(r"\s+Dla niektórych kościołów\s+\d+\"\s*", "\n\n### ", text)
        text = re.sub(r"\s+(\d{3})\"\s*(?=[A-ZŚ])", " ", text)
        zmarli.write_text(text, encoding="utf-8")


def patch_owmr_paragraph_structure() -> tuple[int, int]:
    """Split merged OWMR numbered paragraphs and restore missing chapter ## titles."""
    files_changed = 0
    splits_total = 0
    for path in sorted((CONTENT / "01-owmr").glob("*.md")):
        original = path.read_text(encoding="utf-8")
        marker = "### Przypisy"
        if marker in original:
            head, tail = original.split(marker, 1)
            przypisy = marker + tail
        else:
            head, przypisy = original, ""

        body_lines = head.splitlines()
        split_lines = split_merged_owmr_paragraphs(body_lines)
        splits_total += max(0, len(split_lines) - len(body_lines))
        head = "\n".join(split_lines)
        if przypisy:
            head = head.rstrip() + "\n\n" + przypisy.lstrip("\n")
        else:
            head = head.rstrip() + "\n"

        if head != original:
            path.write_text(head, encoding="utf-8")
            files_changed += 1
    return files_changed, splits_total


def patch_owmr_body_fixes() -> None:
    fixes = {
        "02-rozdzial-i.md": [
            (r" \[\^(\d+)\]", r"[^\1]"),
            (r"\[\^(\d+)\] ,", r"[^\1],"),
            (r"\[\^10\]\. dlatego", r"[^10]. Dlatego"),
            (r"odprawiania\.\s*\[\^11\]\s*\.", "odprawiania[^11]."),
            (
                r"stają się one w pewien sposób stają się obecne",
                "stają się one w pewien sposób obecne",
            ),
        ],
        "03-rozdzial-ii.md": [
            (r" \[\^(\d+)\]", r"[^\1]"),
            (r"\[\^(\d+)\] ,", r"[^\1],"),
        ],
        "05-rozdzial-iv.md": [
            (
                r"wejście\. 59 \(1967\) 555\. KK nr 28; DK nr 5; ca 1967, nr 16, 27: AAS 59 \(1967\) 305, 308 59 \(1967\) 565; Św\. Kongregacja Kultu Bożego,\n",
                "wejście.\n\n",
            ),
        ],
        "06-rozdzial-v.md": [
            (
                r"prezbidów, Instrukcja Inter Oecumenici.*?terium, tj\.",
                "prezbiterium, tj.",
            ),
            (
                r"280\. Urządzanie.*?zgromadzenia\.",
                "280. Urządzanie i wyposażenie kościoła i pomieszczeń przyległych powinno odpowiadać potrzebom naszych czasów. Dlatego należy zadbać nie tylko o te rzeczy, które są bezpośrednio związane ze sprawowaniem świętych czynności, ale także przewidzieć urządzenia mające służyć wygodzie wiernych, jakie zwykle przewiduje się w miejscach, gdzie się odbywają zgromadzenia.",
            ),
            (
                r"(Krzesła lub ławki należy tak ustawić, by wierni mogli przyjmować postawę właściwą dla odpowiednich części liturgii i swobodnie przystępować do Komunii św\.)\n\n> Należy zwrócić baczną uwagę na to, by wierni mogli nie tylko dobrze widzieć kapłana i usługujących, lecz także dobrze ich słyszeć przy użyciu współczesnych środków technicznych\.\n\n56 \(1964\) 899\.\n\n",
                r"\1 Należy zwrócić baczną uwagę na to, by wierni mogli nie tylko dobrze widzieć kapłana i usługujących, lecz także dobrze ich słyszeć przy użyciu współczesnych środków technicznych.\n\n",
            ),
        ],
        "07-rozdzial-vi.md": [
            (
                r"299\. Kapłan odprawiając Mszę oraz inne czynności liturgiczne połączone bezpośrednio\n\n300\.",
                "299. Kapłan odprawiając Mszę oraz inne czynności liturgiczne połączone bezpośrednio z Mszą, na albę i stułę wkłada ornat, chyba że przewidziano inną szatę.\n\n300.",
            ),
        ],
        "08-rozdzial-vii.md": [
            (
                r"w Mszach z własnym Boże , przyjmij łaskawie tę ofiarę ,",
                "w Mszach z własnym Zjednoczeniem i Modlitwą: Zjednoczeni z Chrystusem razem z Tobą, o Boże, przyjmij łaskawie tę ofiarę,",
            ),
            (
                r"własne Zjednoczeni i w Mszach",
                "własne Zjednoczenie i w Mszach",
            ),
        ],
        "04-rozdzial-iii.md": [
            (
                r">\s*Jeśli w Mszy z udziałem ludu jest tylko jeden usługujący.*?\n\n",
                "72. Jeśli w Mszy z udziałem ludu jest tylko jeden usługujący, to może on spełniać różne funkcje.\n\n",
            ),
        ],
    }
    for filename, replacements in fixes.items():
        path = CONTENT / "01-owmr" / filename
        if not path.exists():
            continue
        text = path.read_text(encoding="utf-8")
        for pattern, repl in replacements:
            text = re.sub(pattern, repl, text, flags=re.DOTALL)
        path.write_text(text, encoding="utf-8")


def patch_00_wstep(path: Path) -> None:
    text = path.read_text(encoding="utf-8")
    text = re.sub(
        r"do zreformowania\s+nn\.;[^\n]{0,200}?wania Mszału rzymskiego niemało",
        "do zreformowania Mszału rzymskiego niemało",
        text,
    )
    text = text.replace("homilia 11 11,", "homilia 11,")
    text = re.sub(r'Pisma św\."13 13,', 'Pisma św."13,', text)
    text = re.sub(r"\[\^13\]\s+13,", "[^13],", text)
    path.write_text(text, encoding="utf-8")


def fix_merged_footnote_definitions() -> int:
    """Split lines with multiple [^N]: footnote definitions onto separate lines."""
    fixed_files = 0
    for path in sorted(CONTENT.rglob("*.md")):
        text = path.read_text(encoding="utf-8")
        updated, changes = fix_merged_footnote_definitions_in_text(text)
        if changes:
            path.write_text(updated, encoding="utf-8")
            fixed_files += 1
    return fixed_files


def patch_all_footnote_format() -> None:
    """Ensure OWMR chapter files use [^n] refs and [^n]: definitions."""
    for path in sorted((CONTENT / "01-owmr").glob("rozdzial-*.md")):
        updated = convert_file_footnotes(path.read_text(encoding="utf-8"))
        path.write_text(updated, encoding="utf-8")


def patch_wstep_body_refs() -> None:
    path = CONTENT / "01-owmr" / "01-wstep.md"
    if not path.exists():
        return
    text = path.read_text(encoding="utf-8")
    marker = "### Przypisy"
    if marker in text:
        head, tail = text.rsplit(marker, 1)
        head = "\n".join(convert_body_footnote_refs(line) for line in head.splitlines())
        text = head.rstrip() + "\n\n" + marker + tail
    else:
        text = "\n".join(convert_body_footnote_refs(line) for line in text.splitlines())
    path.write_text(text, encoding="utf-8")


TOC_PAGE = r"(?:\[\d+\]|\(\d+\)|\d+[\*]|\d+[\u2019\u201d]|\d+)"
TOC_PAGE_END = re.compile(rf"\s*({TOC_PAGE})\s*$")
TOC_LETTER_SUB_RE = re.compile(r"^(A\.|B\.)\s+")
TOC_SKIP_RE = re.compile(
    r"^(Spis treści|\(\d+\)|Ks\. Kazimierz|Drukarnia Pallotinum|Printed in Poland|"
    r"^MISSAE$|^PRO SACERDOTIBUS$|^QUI ALIAM$|^ELIGERE NON$|"
    r"Dodatek do Mszału rzymskiego)",
    re.I,
)
TOC_MAJOR = {
    "DOKUMENTY WSTĘPNE",
    "MSZE ROKU LITURGICZNEGO",
    "OBRZĘDY MSZY ŚWIĘTEJ",
    "MSZE WŁASNE O ŚWIĘTYCH",
    "MSZE WSPÓLNE",
    "MSZE OBRZĘDOWE",
    "MSZE I MODLITWY W RÓŻNYCH POTRZEBACH",
    "MSZE WOTYWNE",
    "MSZE ZA ZMARŁYCH",
    "MSZE DLA NIEKTÓRYCH KOŚCIOŁÓW",
    "DODATEK",
    "ORDO MISSAE (łacina)",
}
TOC_OWMR_INTRO = "Ogólne wprowadzenie do Mszału rzymskiego"
TOC_OWMR_MAJOR = "OGÓLNE WPROWADZENIE DO MSZAŁU RZYMSKIEGO"
TOC_NORMY_HEADER = "Ogólne normy roku liturgicznego i kalendarza"
TOC_NORMY_MAJOR = "OGÓLNE NORMY ROKU LITURGICZNEGO I KALENDARZ"
ROZDZIAL_RE = re.compile(r"^Rozdział\s+", re.I)
ROMAN_SECTION_RE = re.compile(r"^[IVX]+\.?\s+")
TOC_NUMBERED_ENTRY_RE = re.compile(r"^\d+\.\s+")

TOC_MAJOR_LINKS = {
    "DOKUMENTY WSTĘPNE": "content/00-wstep/01-wstep.md",
    "MSZE ROKU LITURGICZNEGO": "content/04-msze-czasu/00-index.md",
    "OBRZĘDY MSZY ŚWIĘTEJ": "content/05-ordo-missae/00-index.md",
    "MSZE WŁASNE O ŚWIĘTYCH": "content/06-sanctorum/00-index.md",
    "MSZE WSPÓLNE": "content/07-msze-wspolne/00-index.md",
    "MSZE OBRZĘDOWE": "content/08-msze-obrzedowe/00-index.md",
    "MSZE I MODLITWY W RÓŻNYCH POTRZEBACH": "content/09-msze-okolicznosciowe/00-index.md",
    "MSZE WOTYWNE": "content/10-msze-wotywne/00-index.md",
    "MSZE ZA ZMARŁYCH": "content/11-msze-za-zmarlych/00-index.md",
    "MSZE DLA NIEKTÓRYCH KOŚCIOŁÓW": "content/12-msze-dla-kosciolow/00-index.md",
    "DODATEK": "content/13-dodatek/00-index.md",
    "ORDO MISSAE (łacina)": "content/14-lacina/00-index.md",
}

OWMR_ROZDZIAL_PATHS = {
    "I": "content/01-owmr/02-rozdzial-i.md",
    "II": "content/01-owmr/03-rozdzial-ii.md",
    "III": "content/01-owmr/04-rozdzial-iii.md",
    "IV": "content/01-owmr/05-rozdzial-iv.md",
    "V": "content/01-owmr/06-rozdzial-v.md",
    "VI": "content/01-owmr/07-rozdzial-vi.md",
    "VII": "content/01-owmr/08-rozdzial-vii.md",
    "VIII": "content/01-owmr/09-rozdzial-viii.md",
}

TOC_TEMPORAL_LINKS = {
    "Okres Adwentu": "content/04-msze-czasu/01-adwent.md",
    "Okres Narodzenia Pańskiego": "content/04-msze-czasu/02-narodzenie-i-oktawa.md",
    "Okres zwykły przed Wielkim Postem": "content/04-msze-czasu/03-okres-zwykly-przed-postem.md",
    "Okres Wielkiego Postu": "content/04-msze-czasu/04-wielki-post.md",
    "Wielki Tydzień": "content/04-msze-czasu/05-wielki-tydzien.md",
    "Święte Triduum Paschalne": "content/04-msze-czasu/06-triduum-paschalne.md",
    "Okres Wielkanocny": "content/04-msze-czasu/07-okres-wielkanocny.md",
    "Okres Zwykły": "content/04-msze-czasu/08-okres-zwykly-po-zeslane.md",
    "Uroczystości Pańskie w Okresie Zwykłym": "content/04-msze-czasu/09-uroczystosci-ruchome.md",
}

TOC_MONTH_LINKS = {
    "Styczeń": "content/06-sanctorum/01-styczen.md",
    "Luty": "content/06-sanctorum/02-luty.md",
    "Marzec": "content/06-sanctorum/03-marzec.md",
    "Kwiecień": "content/06-sanctorum/04-kwiecien.md",
    "Maj": "content/06-sanctorum/05-maj.md",
    "Czerwiec": "content/06-sanctorum/06-czerwiec.md",
    "Lipiec": "content/06-sanctorum/07-lipiec.md",
    "Sierpień": "content/06-sanctorum/08-sierpien.md",
    "Wrzesień": "content/06-sanctorum/09-wrzesien.md",
    "Październik": "content/06-sanctorum/10-pazdziernik.md",
    "Listopad": "content/06-sanctorum/11-listopad.md",
    "Grudzień": "content/06-sanctorum/12-grudzien.md",
}

TOC_COMMUNE_LINKS = {
    "I": "content/07-msze-wspolne/01-poswiecenie-kosciola.md",
    "II": "content/07-msze-wspolne/02-maryja-panna.md",
    "III": "content/07-msze-wspolne/03-meczennicy.md",
    "IV": "content/07-msze-wspolne/04-pasterze.md",
    "V": "content/07-msze-wspolne/05-doktorzy.md",
    "VI": "content/07-msze-wspolne/06-dziewice.md",
    "VII": "content/07-msze-wspolne/07-swieci-i-antyfony.md",
}

TOC_OBRZEDOWE_LINKS = {
    "I": "content/08-msze-obrzedowe/01-sakramenty-wtajemniczenia.md",
    "II": "content/08-msze-obrzedowe/02-swiecenia.md",
    "III": "content/08-msze-obrzedowe/03-wiatyk.md",
    "IV": "content/08-msze-obrzedowe/04-malzonkowie.md",
    "V": "content/08-msze-obrzedowe/05-blogoslawienstwo-opata.md",
    "VI": "content/08-msze-obrzedowe/06-konsekracja-dziewic.md",
    "VII": "content/08-msze-obrzedowe/07-sluby-zakonne.md",
    "VIII": "content/08-msze-obrzedowe/08-poswiecenie-kosciola-oltarza.md",
}

TOC_OKOLICZNOSCI_LINKS = {
    "I": "content/09-msze-okolicznosciowe/01-zycie-kosciola.md",
    "II": "content/09-msze-okolicznosciowe/02-zycie-spolecznosci-swieckiej.md",
    "III": "content/09-msze-okolicznosciowe/03-zycie-publiczne.md",
    "VI": "content/09-msze-okolicznosciowe/04-potrzeby-szczegolne.md",
}

TOC_ZMARLI_LINKS = {
    "I": "content/11-msze-za-zmarlych/01-msze-pogrzebowe.md",
    "II": "content/11-msze-za-zmarlych/02-rocznica-smierci.md",
    "III": "content/11-msze-za-zmarlych/03-wspomnienia-zmarlych.md",
    "IV": "content/11-msze-za-zmarlych/04-modlitwy-za-zmarlych.md",
    "V": "content/11-msze-za-zmarlych/05-pogrzeby-dzieci.md",
}

TOC_ORDO_LINKS = (
    ("Obrzędy Mszy świętej z ludem", "content/05-ordo-missae/01-obrzedy-wstepne-i-slowo.md"),
    ("Prefacje", "content/05-ordo-missae/02-prefacje-czytane.md"),
    ("Prefacje śpiewane", "content/05-ordo-missae/03-prefacje-spiewane.md"),
    ("Pierwsza Modlitwa eucharystyczna", "content/05-ordo-missae/04-modlitwy-eucharystyczne.md"),
    ("Modlitwa eucharystyczna o tajemnicy pojednania", "content/05-ordo-missae/04-modlitwy-eucharystyczne.md"),
    ("Modlitwy eucharystyczne w Mszach z udziałem dzieci", "content/05-ordo-missae/04-modlitwy-eucharystyczne.md"),
    ("Modlitwa eucharystyczna w Mszy z udziałem dzieci", "content/05-ordo-missae/04-modlitwy-eucharystyczne.md"),
    ("Obrzędy Komunii", "content/05-ordo-missae/05-obrzedy-komunii-i-zakonczenia.md"),
    ("Obrzędy Mszy świętej bez ludu", "content/05-ordo-missae/06-msza-bez-ludu.md"),
    ("Uroczyste błogosławieństwa", "content/05-ordo-missae/07-uroczyste-blogoslawienstwa.md"),
    ("Modlitwy nad ludem", "content/05-ordo-missae/07-uroczyste-blogoslawienstwa.md"),
)

TOC_DODATEK_LINKS = {
    "Obrzęd poświęcenia wody": "content/13-dodatek/01-poswiecenie-wody.md",
    "Upoważnienie do jednorazowego rozdawania Komunii": "content/13-dodatek/02-upowaznienie-komunii.md",
    "Melodie mszalne": "content/13-dodatek/03-melodie-mszalne.md",
    "Melodie do wyboru": "content/13-dodatek/04-melodie-do-wyboru.md",
    "Alfabetyczny skorowidz dni liturgicznych": "content/13-dodatek/05-skorowidz.md",
    "Wykaz prefacji": "content/13-dodatek/06-wykaz-prefacji.md",
}

TOC_LACINA_LINKS = {
    "Ordo Missae cum populo": "content/14-lacina/01-ordo-cum-populo.md",
    "Ordo Missae sine populo": "content/14-lacina/02-ordo-sine-populo.md",
}


def _toc_clean_title(title: str) -> str:
    title = re.sub(r"\s*\.(?:\s*\.)*\s*$", "", title)
    title = re.sub(r"\s+\.+\s+", " ", title)
    return re.sub(r"\s+", " ", title).strip()


def _toc_page_ref(page: str) -> str:
    page = page.strip()
    if len(page) >= 2 and page[0] in "[(" and page[-1] in "])":
        inner = page[1:-1]
    else:
        inner = page
    inner = re.sub(r'[\u201d"]+$', "", inner)
    return f"s. {inner}"


def _toc_parse_entry(line: str) -> tuple[str, str] | None:
    s = re.sub(r"\s+", " ", line.strip())
    match = TOC_PAGE_END.search(s)
    if not match:
        return None
    title = _toc_clean_title(s[: match.start()])
    if not title:
        return None
    return title, _toc_page_ref(match.group(1))


def _toc_is_major(line: str) -> bool:
    return line.strip().rstrip(":") in TOC_MAJOR


def _toc_is_subsection(line: str) -> bool:
    s = line.strip()
    if _toc_is_major(s) or _toc_parse_entry(s):
        return False
    if s.endswith(":"):
        return True
    return bool(re.match(r"^[IVX]+\.?\s+", s))


def _toc_normalize_title(title: str) -> str:
    title = re.sub(r"^IV\s+Ołtarz", "IV. Ołtarz", title)
    title = re.sub(r"^Rozdział VIII\s+", "Rozdział VIII: ", title)
    if title == "Wstęp.":
        return "Wstęp"
    return title.rstrip(".")


def _toc_entry_title(s: str) -> str:
    entry = _toc_parse_entry(s)
    if entry:
        return _toc_normalize_title(entry[0])
    return _toc_normalize_title(s.rstrip(":"))


TOC_BODY_LINK_RE = re.compile(
    r"^((?:(?:#{2,4})\s+|-\s+)?)\[([^\]]+)\]\((\.\./[^)]+)\)(.*)$"
)
TOC_LINK_PRIORITIES = {"##": 4, "###": 3, "####": 2, "-": 1}


def _toc_line_link_level(line: str) -> str | None:
    if line.startswith("## "):
        return "##"
    if line.startswith("### "):
        return "###"
    if line.startswith("#### "):
        return "####"
    if line.startswith("- ") or TOC_BODY_LINK_RE.match(line):
        return "-"
    return None


def _toc_dedupe_links(body: list[str]) -> tuple[list[str], int, list[str]]:
    """Keep one markdown link per relative target path (higher heading wins)."""
    winners: dict[str, tuple[int, int]] = {}
    for index, line in enumerate(body):
        match = TOC_BODY_LINK_RE.match(line)
        if not match:
            continue
        path = match.group(3)
        level = _toc_line_link_level(line)
        if not level:
            continue
        priority = TOC_LINK_PRIORITIES[level]
        current = winners.get(path)
        if current is None or priority > current[0] or (
            priority == current[0] and index < current[1]
        ):
            winners[path] = (priority, index)

    deduped: list[str] = []
    removed = 0
    dup_files: set[str] = set()
    for index, line in enumerate(body):
        match = TOC_BODY_LINK_RE.match(line)
        if not match:
            deduped.append(line)
            continue
        prefix, text, path, suffix = match.groups()
        if winners.get(path, (-1, -1))[1] != index:
            deduped.append(f"{prefix}{text}{suffix}")
            removed += 1
            dup_files.add(path)
            continue
        deduped.append(line)

    return deduped, removed, sorted(dup_files)


def _toc_md_link(text: str, target: str | None) -> str:
    if not target:
        return text
    if target.startswith("content/"):
        target = f"mszal-1986/{target}"
    return f"[{text}]({target})"


def _toc_heading_with_page(title: str, page: str, level: str, target: str | None = None) -> str:
    norm = _toc_normalize_title(title)
    return f"{level} {_toc_md_link(norm, target)} ({page})"


def _toc_roman_prefix(text: str) -> str | None:
    match = re.match(r"^([IVXLC]+)\.?\s+", text)
    return match.group(1) if match else None


def _toc_votive_path(norm: str) -> str:
    match = re.match(r"^(\d+)\.", norm)
    if not match:
        return "content/10-msze-wotywne/00-index.md"
    number = int(match.group(1))
    if number <= 10:
        return "content/10-msze-wotywne/01-chrystus-i-tajemnice.md"
    if number <= 14:
        return "content/10-msze-wotywne/02-maryja-panna.md"
    if number <= 16:
        return "content/10-msze-wotywne/03-anioly-i-jozef.md"
    if number <= 21:
        return "content/10-msze-wotywne/04-apostolowie.md"
    return "content/10-msze-wotywne/05-swieci-i-milosierdzie.md"


def _toc_resolve_path(s: str, state: dict) -> str | None:
    norm = _toc_entry_title(s)
    major = state.get("major", "")

    if _toc_is_major(s):
        return TOC_MAJOR_LINKS.get(s.rstrip(":"))

    if s == f"{TOC_OWMR_INTRO}:":
        return "content/01-owmr/01-wstep.md"

    if norm == "Wstęp":
        return "content/01-owmr/01-wstep.md"

    roz_match = re.match(r"^Rozdział\s+([IVXLC]+)", norm, re.I)
    if roz_match:
        if state.get("in_normy"):
            return "content/02-normy-roku-liturgicznego/01-normy-roku-liturgicznego.md"
        return OWMR_ROZDZIAL_PATHS.get(roz_match.group(1).upper())

    if norm.startswith(TOC_NORMY_HEADER):
        return "content/02-normy-roku-liturgicznego/01-normy-roku-liturgicznego.md"

    if norm.startswith("Pismo Apostolskie"):
        return "content/02-normy-roku-liturgicznego/01-normy-roku-liturgicznego.md"

    if "Tabela pierwszeństwa" in norm:
        return "content/02-normy-roku-liturgicznego/01-normy-roku-liturgicznego.md"

    if norm == "Kalendarz diecezji polskich":
        return "content/03-kalendarz-diecezji-polskich/01-kalendarz-diecezji-polskich.md"

    if "Tabela świąt ruchomych" in norm:
        return "content/03-kalendarz-diecezji-polskich/01-kalendarz-diecezji-polskich.md"

    if major == "DOKUMENTY WSTĘPNE" and not state.get("in_owmr_intro"):
        if any(norm.startswith(prefix) for prefix in ("Dekret", "Konstytucja")):
            return "content/00-wstep/01-wstep.md"

    if major == "MSZE ROKU LITURGICZNEGO":
        for key, path in TOC_TEMPORAL_LINKS.items():
            if norm.startswith(key):
                return path

    if major == "OBRZĘDY MSZY ŚWIĘTEJ":
        for key, path in TOC_ORDO_LINKS:
            if norm.startswith(key):
                return path

    if major == "MSZE WŁASNE O ŚWIĘTYCH":
        return TOC_MONTH_LINKS.get(norm)

    if major == "MSZE WSPÓLNE":
        roman = _toc_roman_prefix(norm)
        if roman and roman in TOC_COMMUNE_LINKS:
            return TOC_COMMUNE_LINKS[roman]

    if major == "MSZE OBRZĘDOWE":
        roman = _toc_roman_prefix(norm)
        if roman and roman in TOC_OBRZEDOWE_LINKS:
            return TOC_OBRZEDOWE_LINKS[roman]

    if major == "MSZE I MODLITWY W RÓŻNYCH POTRZEBACH":
        roman = _toc_roman_prefix(norm)
        if roman and roman in TOC_OKOLICZNOSCI_LINKS:
            return TOC_OKOLICZNOSCI_LINKS[roman]

    if major == "MSZE WOTYWNE":
        return _toc_votive_path(norm)

    if major == "MSZE ZA ZMARŁYCH":
        roman = _toc_roman_prefix(norm)
        if roman and roman in TOC_ZMARLI_LINKS:
            return TOC_ZMARLI_LINKS[roman]
        return state.get("current_file")

    if major == "MSZE DLA NIEKTÓRYCH KOŚCIOŁÓW":
        if norm.startswith("Najświętszej") or norm.startswith("Katarzyny") or norm.startswith("Wincentego"):
            return "content/12-msze-dla-kosciolow/01-dla-niektorych-kosciolow.md"
        return "content/12-msze-dla-kosciolow/00-index.md"

    if major == "DODATEK":
        for key, path in TOC_DODATEK_LINKS.items():
            if norm.startswith(key):
                return path
        return "content/13-dodatek/00-index.md"

    if major == "ORDO MISSAE (łacina)":
        for key, path in TOC_LACINA_LINKS.items():
            if key.lower() in norm.lower():
                return path
        return "content/14-lacina/00-index.md"

    if s.startswith("Missae pro"):
        return "content/14-lacina/02-ordo-sine-populo.md"

    if (
        state.get("after_rozdzial")
        and state.get("in_owmr_intro")
        and ROMAN_SECTION_RE.match(norm)
    ):
        if "okolicznościowe" in norm.lower():
            return "content/09-msze-okolicznosciowe/01-zycie-kosciola.md"
        if "za zmarłych" in norm.lower():
            return "content/11-msze-za-zmarlych/00-index.md"
        return state.get("current_rozdzial_file")

    return state.get("current_file")


def _toc_store_path(state: dict, path: str | None) -> None:
    if path:
        state["current_file"] = path


def _toc_skip_link(s: str, state: dict, path: str | None) -> bool:
    """Suppress links on subsections that share a file with a parent heading."""
    if not path:
        return True
    norm = _toc_entry_title(s)
    if state.get("in_owmr_intro") and (
        norm == "Wstęp" or ROMAN_SECTION_RE.match(norm)
    ):
        return True
    if state.get("in_normy") and ROZDZIAL_RE.match(norm):
        return True
    return False


def _toc_is_roman_chapter(s: str, state: dict) -> bool:
    """Roman-numeraled divisions that map to their own content files."""
    norm = _toc_entry_title(s)
    roman = _toc_roman_prefix(norm)
    if not roman:
        return False
    major = state.get("major", "")
    if major == "MSZE WSPÓLNE":
        return roman in TOC_COMMUNE_LINKS
    if major == "MSZE OBRZĘDOWE":
        return roman in TOC_OBRZEDOWE_LINKS
    if major == "MSZE I MODLITWY W RÓŻNYCH POTRZEBACH":
        return roman in TOC_OKOLICZNOSCI_LINKS
    if major == "MSZE ZA ZMARŁYCH":
        return roman in TOC_ZMARLI_LINKS
    return False


def _toc_heading_level(s: str, state: dict) -> str | None:
    """Return markdown TOC line prefix: ##, ###, ####, -, or None to skip."""
    if _toc_is_major(s):
        return "##"
    if s == f"{TOC_OWMR_INTRO}:":
        return "###"
    if s.startswith(TOC_NORMY_HEADER):
        return "###"
    if ROZDZIAL_RE.match(s):
        if state.get("in_normy"):
            return "-"
        return "###"
    if TOC_LETTER_SUB_RE.match(s):
        return "####"
    if _toc_is_roman_chapter(s, state):
        return "###"
    if (
        state.get("after_rozdzial")
        and state.get("in_owmr_intro")
        and ROMAN_SECTION_RE.match(_toc_entry_title(s))
    ):
        return "-"
    if _toc_is_subsection(s):
        return "-"
    if _toc_parse_entry(s):
        return "-"
    return None


def _toc_render_list_line(norm: str, link_path: str | None, page: str | None = None) -> str:
    linked = _toc_md_link(norm, link_path)
    body = f"{linked} ({page})" if page else linked
    if TOC_NUMBERED_ENTRY_RE.match(norm) or ROMAN_SECTION_RE.match(norm):
        return body
    return f"- {body}"


def _toc_render_line(s: str, state: dict) -> list[str]:
    """Assign heading levels and relative file links for the table of contents.

    Duplicate targets are linked on every matching line here; patch_spis_tresci()
    runs _toc_dedupe_links() afterward so each relative path is linked once
    (highest heading level wins, then earliest line).
    """
    path = _toc_resolve_path(s, state)

    if _toc_is_major(s):
        major = s.rstrip(":")
        state["major"] = major
        state["in_owmr_intro"] = False
        state["in_normy"] = False
        state["after_rozdzial"] = False
        state["current_file"] = path
        state["current_rozdzial_file"] = None
        return [f"## {_toc_md_link(major, path)}"]

    if s == f"{TOC_OWMR_INTRO}:":
        state["in_owmr_intro"] = True
        state["in_normy"] = False
        state["after_rozdzial"] = False
        _toc_store_path(state, path)
        return [
            f"## {_toc_md_link(TOC_OWMR_MAJOR, 'content/01-owmr/00-index.md')}",
            f"### {_toc_md_link(TOC_OWMR_INTRO, path)}",
        ]

    if s.startswith(TOC_NORMY_HEADER):
        state["in_normy"] = True
        state["in_owmr_intro"] = False
        state["after_rozdzial"] = False
        entry = _toc_parse_entry(s)
        _toc_store_path(state, path)
        lines = [
            f"## {_toc_md_link(TOC_NORMY_MAJOR, 'content/02-normy-roku-liturgicznego/01-normy-roku-liturgicznego.md')}",
        ]
        if entry:
            title, page = entry
            lines.append(_toc_heading_with_page(title, page, "###", path))
        else:
            lines.append(f"### {_toc_md_link(TOC_NORMY_HEADER, path)}")
        return lines

    if ROZDZIAL_RE.match(s):
        entry = _toc_parse_entry(s)
        state["after_rozdzial"] = state["in_owmr_intro"] or state["in_normy"]
        if path and state["in_owmr_intro"]:
            state["current_rozdzial_file"] = path
        _toc_store_path(state, path)
        level = _toc_heading_level(s, state)
        if entry:
            title, page = entry
            norm = _toc_normalize_title(title)
            link_path = None if _toc_skip_link(s, state, path) else path
            if level == "-":
                return [_toc_render_list_line(norm, link_path, page)]
            return [_toc_heading_with_page(title, page, level or "###", link_path)]
        heading = _toc_normalize_title(s)
        link_path = None if _toc_skip_link(s, state, path) else path
        if level == "-":
            return [_toc_render_list_line(heading, link_path)]
        return [f"### {_toc_md_link(heading, link_path)}"]

    level = _toc_heading_level(s, state)
    if level is None:
        if s.startswith("Missae pro"):
            link_path = path or "content/13-dodatek/00-index.md"
            return [f"- {_toc_md_link(s, link_path)}"]
        return []

    if level == "####":
        heading = s.rstrip(":")
        link_path = path or state.get("current_file")
        _toc_store_path(state, link_path)
        return [f"#### {_toc_md_link(heading, link_path)}"]

    if level == "###" and _toc_is_roman_chapter(s, state):
        heading = _toc_normalize_title(s.rstrip(":"))
        link_path = path or state.get("current_file")
        _toc_store_path(state, link_path)
        return [f"### {_toc_md_link(heading, link_path)}"]

    entry = _toc_parse_entry(s)
    if entry:
        title, page = entry
        norm = _toc_normalize_title(title)
        if norm.startswith("Pismo Apostolskie"):
            state["in_owmr_intro"] = False
            state["after_rozdzial"] = False
        link_path = path or state.get("current_file")
        _toc_store_path(state, link_path)
        if state["in_owmr_intro"] and norm == "Wstęp":
            state["after_rozdzial"] = False
        if _toc_skip_link(s, state, link_path):
            link_path = None
        return [_toc_render_list_line(norm, link_path, page)]

    if _toc_is_subsection(s):
        heading = _toc_normalize_title(s.rstrip(":"))
        link_path = path or state.get("current_file")
        _toc_store_path(state, link_path)
        if _toc_skip_link(s, state, link_path):
            link_path = None
        return [_toc_render_list_line(heading, link_path)]

    return []


def patch_spis_tresci() -> None:
    """Rebuild table of contents from PDF pages 1321-1328 (manual QA format)."""
    path = SPIS_PATH
    doc = fitz.open(str(PDF_PATH))
    raw_lines: list[str] = []
    for pdf_page in range(1320, 1328):
        for raw in doc[pdf_page].get_text().splitlines():
            raw = raw.strip()
            if raw and raw != "Spis treści" and not TOC_SKIP_RE.match(raw):
                raw_lines.append(raw)

    merged: list[str] = []
    buf = ""
    for line in raw_lines:
        if _toc_is_major(line):
            if buf:
                merged.append(buf)
                buf = ""
            merged.append(line)
        elif line.endswith(":") and not _toc_parse_entry(line):
            if buf:
                merged.append(buf)
                buf = ""
            merged.append(line)
        elif line.startswith(("Ogólne wprowadzenie", "Pismo Apostolskie")):
            if buf:
                merged.append(buf)
            buf = line
        elif buf:
            buf = re.sub(r"\s+", " ", f"{buf} {line}")
            if _toc_parse_entry(buf):
                merged.append(buf)
                buf = ""
        elif (
            _toc_parse_entry(line)
            or line.startswith("Rozdział ")
            or line.startswith("Wstęp.")
            or line.startswith("Missae pro")
            or _toc_is_subsection(line)
        ):
            merged.append(line)
        else:
            merged.append(line)
    if buf:
        merged.append(buf)

    body: list[str] = ["# SPIS TREŚCI"]
    state: dict = {
        "major": "",
        "in_owmr_intro": False,
        "in_normy": False,
        "after_rozdzial": False,
        "current_file": None,
        "current_rozdzial_file": None,
    }
    for line in merged:
        rendered = _toc_render_line(line.strip(), state)
        if not rendered:
            continue
        if rendered[0].startswith("## ") and len(body) > 1:
            body.append("")
        body.extend(rendered)

    body, _, _ = _toc_dedupe_links(body)

    frontmatter = """---
id: spis-tresci
title: Spis treści
missal_pages: []
pdf_pages:
- 1321
- 1334
languages:
- pl
section: index
---

"""
    path.write_text(frontmatter + "\n".join(body).rstrip() + "\n", encoding="utf-8")


SPLIT_HEADING_PREFIXES = (
    "04-msze-czasu/",
    "05-ordo-missae/",
    "06-sanctorum/",
    "07-msze-wspolne/",
    "08-msze-obrzedowe/",
    "09-msze-okolicznosciowe/",
    "10-msze-wotywne/",
    "11-msze-za-zmarlych/",
    "12-msze-dla-kosciolow/",
    "13-dodatek/",
)
HEADING_LINE_RE = re.compile(r"^(#{1,6})\s+(.+)$")
FN_DEF_RE = re.compile(r"^\[\^\d+\]:")
WEEKDAYS = frozenset({"PONIEDZIAŁEK", "WTOREK", "ŚRODA", "CZWARTEK", "PIĄTEK", "SOBOTA"})
TITLE_BODY_SPLIT_RE = re.compile(
    r"^((?:[A-ZĄĆĘŁŃÓŚŹŻ0-9][A-ZĄĆĘŁŃÓŚŹŻ0-9 .,\-–—\[\]()/]*?))\s+([A-ZĄĆĘŁŃÓŚŹŻ][a-ząćęłńóśźż].*)$"
)
OWMR_PARAGRAPH_RE = re.compile(r"^\d+\.\s+[a-ząćęłńóśźż]")
INCOMPLETE_HEADING_END = re.compile(
    r"\b(W|NA|ZA|PO|PRZY|I|LUB|ALBO|O|DO|OD|DLA|Z|ZE|,)\s*$",
    re.I,
)
HEADING_MASS_PARTS = {name.upper() for name in MASS_PARTS} | {
    part.upper() for part in MASS_PARTS.values()
}
HEADING_MASS_PARTS |= {
    "ŁACINA",
    "PRZYPISY",
    "ANTYFONA NA WEJŚCIE",
    "ANTYFONA NA KOMUNIĘ",
    "MODLITWA NAD DARAMI",
    "MODLITWA PO KOMUNII",
}


def _uppercase_ratio(text: str) -> float:
    letters = [c for c in text if c.isalpha()]
    if not letters:
        return 0.0
    return sum(1 for c in letters if c.isupper()) / len(letters)


def _split_title_body(line: str) -> tuple[str, str | None]:
    """Split 'ALL CAPS TITLE Body sentence…' into title and body."""
    stripped = line.strip()
    match = TITLE_BODY_SPLIT_RE.match(stripped)
    if not match:
        return stripped, None
    title = match.group(1).strip()
    body = match.group(2).strip()
    if len(title) < 5 or _uppercase_ratio(title) < 0.75:
        return stripped, None
    return title, body


def _is_pure_caps_fragment(text: str) -> bool:
    title_part, body = _split_title_body(text)
    fragment = title_part if body else text.strip()
    return _uppercase_ratio(fragment) >= 0.9 and len(fragment) <= 80


def _heading_looks_incomplete(text: str) -> bool:
    stripped = text.strip()
    upper = stripped.upper()
    if upper in WEEKDAYS:
        return True
    if upper in {"UROCZYSTOŚĆ", "WSPOMNIENIE", "MSZA WOTYWNA"}:
        return True
    if INCOMPLETE_HEADING_END.search(stripped):
        return True
    if re.match(r"^PREFACJA ", stripped, re.I) and stripped.rstrip().endswith(","):
        return True
    if re.match(r"^\d+\.\s+MODLITWA EUCHARYSTYCZNA$", stripped, re.I):
        return True
    if upper == "WSPOMNIENIE TAJEMNICY DNIA":
        return True
    if re.match(r"^WIELKI CZWARTEK", stripped, re.I) and "WIECZORNA" not in upper:
        return True
    if re.match(r"^[IVX]+\.\s+MSZE", stripped, re.I) and not re.search(
        r"\b(MĘŻCZYZNACH|KOBIETACH|MAŁŻONKÓW)\b", upper
    ):
        return False
    return False


def _is_title_fragment(text: str) -> bool:
    text = text.strip()
    if not text or OWMR_PARAGRAPH_RE.match(text):
        return False
    if re.match(r"^(LUB|ALBO)\b", text, re.I):
        return True
    title_part, body = _split_title_body(text)
    if body:
        return len(title_part) >= 3 and _uppercase_ratio(title_part) >= 0.75
    if len(text) > 120:
        return False
    if _uppercase_ratio(text) >= 0.85:
        return True
    if re.match(r"^[A-Z]\.\s+", text) and _uppercase_ratio(text) >= 0.7 and len(text) <= 80:
        return True
    return False


def _is_mass_part_heading(text: str) -> bool:
    stripped = text.strip()
    upper = stripped.upper()
    if upper in HEADING_MASS_PARTS or upper == "ŁACINA":
        return True
    return stripped in MASS_PARTS.values()


def _should_merge_heading_continuation(heading_text: str, cont: str) -> bool:
    cont = cont.strip()
    if _is_mass_part_heading(heading_text):
        return False
    if cont[0].islower() or re.match(r"^Albo\b", cont):
        return False
    if cont.startswith((">", "**", "-", "*", "`")):
        return False
    if cont.upper() in HEADING_MASS_PARTS:
        return False
    if not _is_title_fragment(cont):
        return False
    if re.match(r"^(LUB|ALBO)\b", cont, re.I):
        return True
    if heading_text.strip().upper() in WEEKDAYS and "TYGODN" in cont.upper():
        return True
    title_part, _body = _split_title_body(cont)
    if re.match(r"^\d+\.\s+", title_part):
        return False
    if _heading_looks_incomplete(heading_text) or _is_pure_caps_fragment(cont):
        return True
    if re.match(r"^[A-Z]\.\s+", title_part) and re.match(r"^[IVX]+\.", heading_text):
        return True
    return False


def _promote_split_continuation(heading_text: str, cont: str) -> str | None:
    cont = cont.strip()
    title_part, body = _split_title_body(cont)
    if re.match(r"^\d+\.\s+", title_part):
        if len(title_part) > 90 or _uppercase_ratio(title_part) < 0.65:
            return None
        if OWMR_PARAGRAPH_RE.match(cont) or len(title_part.split()) > 12:
            return None
        return f"## {title_part}"
    if re.match(r"^[A-Z]\.\s+", title_part) and re.match(r"^[IVX]+\.", heading_text):
        if len(title_part) > 80:
            return None
        return f"### {title_part}"
    return None


def merge_split_heading_lines(
    lines: list[str],
) -> tuple[list[str], list[tuple[str, str, str]]]:
    """Merge or promote heading lines split across a blank line by PDF extraction."""
    out: list[str] = []
    changes: list[tuple[str, str, str]] = []
    idx = 0
    while idx < len(lines):
        line = lines[idx]
        match = HEADING_LINE_RE.match(line)
        if not match:
            out.append(line)
            idx += 1
            continue

        level, heading_text = match.group(1), match.group(2)
        if heading_text.strip().upper() == "PRZYPISY":
            out.append(line)
            idx += 1
            continue

        j = idx + 1
        while j < len(lines) and not lines[j].strip():
            j += 1

        if j < len(lines) and not HEADING_LINE_RE.match(lines[j]):
            cont = lines[j].strip()
            if _should_merge_heading_continuation(heading_text, cont):
                title_part, body = _split_title_body(cont)
                merged = f"{level} {heading_text} {title_part}".strip()
                out.append(merged)
                changes.append(("merge", heading_text, f"{heading_text} {title_part}"))
                if body:
                    out.append("")
                    out.append(body)
                idx = j + 1
                continue

            promoted = _promote_split_continuation(heading_text, cont)
            if promoted:
                out.append(line)
                out.append("")
                out.append(promoted)
                title_part, body = _split_title_body(cont)
                if body:
                    out.append("")
                    out.append(body)
                changes.append(("promote", title_part, promoted))
                idx = j + 1
                continue

        out.append(line)
        idx += 1

    return out, changes


def _split_heading_target(path: Path) -> bool:
    rel = path.relative_to(CONTENT).as_posix()
    if "/" not in rel or path.name == "00-index.md":
        return False
    return rel.startswith(SPLIT_HEADING_PREFIXES)


def patch_split_headings() -> tuple[int, int, list[tuple[str, list[tuple[str, str, str]]]]]:
    """Fix headings whose titles were split onto the following line."""
    files_changed = 0
    total_fixes = 0
    all_changes: list[tuple[str, list[tuple[str, str, str]]]] = []
    for path in sorted(CONTENT.rglob("*.md")):
        if not _split_heading_target(path):
            continue
        text = path.read_text(encoding="utf-8")
        if not text.startswith("---"):
            continue
        fm_end = text.index("---", 3) + 3
        frontmatter = text[:fm_end]
        body = text[fm_end:].lstrip("\n")
        new_lines, changes = merge_split_heading_lines(body.splitlines())
        if not changes:
            continue
        rel = path.relative_to(ROOT).as_posix()
        all_changes.append((rel, changes))
        path.write_text(
            frontmatter + "\n\n" + "\n".join(new_lines).rstrip() + "\n",
            encoding="utf-8",
        )
        files_changed += 1
        total_fixes += len(changes)
    return files_changed, total_fixes, all_changes


def patch_00_konstytucja_refs(path: Path) -> None:
    text = path.read_text(encoding="utf-8")
    marker = "KONSTYTUCJA APOSTOLSKA"
    przypisy = "### Przypisy"
    if marker not in text or przypisy not in text:
        return
    start = text.index(marker)
    end = text.rindex(przypisy)
    head, mid, tail = text[:start], text[start:end], text[end:]
    mid = "\n".join(convert_body_footnote_refs(line) for line in mid.splitlines())
    mid = re.sub(
        r"do zreformowania nn\.;[^\n]+",
        "do zreformowania Mszału rzymskiego niemało pomogły „studia nad starymi kodeksami, które wydobyto z Biblioteki Watykańskiej i zebrano z różnych stron”. Od tego czasu zostały odkryte i wydane najstarsze źródła liturgii oraz głębiej przestudiowano formuły liturgiczne Kościoła Wschodniego. Wielu pragnęło, aby te bogactwa doktryny i pobożności nie spoczywały dłużej w cieniu bibliotek, lecz wydobyte na światło, oświecały i karmiły dusze chrześcijan.",
        mid,
    )
    path.write_text(head + mid + tail, encoding="utf-8")


OWMR_ROMAN_BY_SLUG = {
    "i": "I",
    "ii": "II",
    "iii": "III",
    "iv": "IV",
    "v": "V",
    "vi": "VI",
    "vii": "VII",
    "viii": "VIII",
}
OWMR_CHAPTER_H1: dict[str, str] = {
    "02-rozdzial-i": "ROZDZIA\u0141 I ZNACZENIE I GODNO\u015a\u0106 SPRAWOWANIA EUCHARYSTII",
    "03-rozdzial-ii": "ROZDZIA\u0141 II STRUKTURA, ELEMENTY I CZ\u0118\u015aCI MSZY \u015aWI\u0118TEJ",
    "04-rozdzial-iii": "ROZDZIA\u0141 III ZADANIA I FUNKCJE W CZASIE MSZY \u015aW.",
    "05-rozdzial-iv": "ROZDZIA\u0141 IV R\u00d3\u017bNE FORMY SPRAWOWANIA MSZY \u015aWI\u0118TEJ",
    "06-rozdzial-v": (
        "ROZDZIA\u0141 V URZ\u0104DZENIE I WYSTR\u00d3J KO\u015aCIO\u0141A "
        "DO SPRAWOWANIA EUCHARYSTII"
    ),
    "07-rozdzial-vi": "ROZDZIA\u0141 VI RZECZY POTRZEBNE DO SPRAWOWANIA MSZY \u015aWI\u0118TEJ",
    "08-rozdzial-vii": "ROZDZIA\u0141 VII WYB\u00d3R MSZY I JEJ CZ\u0118\u015aCI",
    "09-rozdzial-viii": (
        "ROZDZIA\u0141 VIII MSZE I MODLITWY OKOLICZNO\u015aCIOWE ORAZ MSZE ZA ZMAR\u0141YCH"
    ),
}
OWMR_H2_ROZDZIAL_RE = re.compile(r"^ROZDZIA\u0141\s+([IVX]+)(?:\s+(.*))?$", re.I)
OWMR_ROMAN_SUBSECTION_TAIL_RE = re.compile(
    r"^(.*)\s((?:I{1,3}|IV|VI{0,3}|IX|X+))\.\s+([A-Z\u0104\u0106\u0118\u0141\u0143\u00d3\u015a\u0179\u017b].+)$"
)
OWMR_CHAPTER_ROMAN_H3_RE = re.compile(
    r"^###\s+((?:I{1,3}|IV|VI{0,3}|IX|X+|[IVX]+)\.\s+.+)$"
)
OWMR_MERGED_UWAGI_RE = re.compile(
    r"^##?\s+((?:I{1,3}|IV|VI{0,3}|IX|X+|[IVX]+)\.\s+.+?)\s+Uwagi wst\u0119pne\s*$",
    re.I,
)
OWMR_MERGED_SKLADANIE_RE = re.compile(
    r"^##?\s+(IV\.\s+NIEKT\u00d3RE PRZEPISY OG\u00d3LNE DOTYCZ\u0104CE WSZYSTKICH MSZY)\s+"
    r"(Sk\u0142adanie czci o\u0142tarzowi i ksi\u0119dze Ewangelii)\s*$",
    re.I,
)
OWMR_WSTEP_SKIP_H2 = {
    "OG\u00d3LNE WPROWADZENIE DO MSZA\u0141U RZYMSKIEGO",
    "WST\u0118P",
}
OWMR_WSTEP_INDEX_LABEL = "OWMR \u2014 Og\u00f3lne wprowadzenie (wst\u0119p)"
OWMR_CHAPTER_FILE_ORDER = (
    "01-wstep.md",
    "02-rozdzial-i.md",
    "03-rozdzial-ii.md",
    "04-rozdzial-iii.md",
    "05-rozdzial-iv.md",
    "06-rozdzial-v.md",
    "07-rozdzial-vi.md",
    "08-rozdzial-vii.md",
    "09-rozdzial-viii.md",
)
OWMR_THEME_DISPLAY_FIXES = (
    (r"\bmszy\b", "Mszy"),
    (r"\bmsze\b", "Msze"),
    (r"\bmsza\b", "Msza"),
    (r"\beucharystii\b", "Eucharystii"),
)


def _owmr_chapter_roman(section_id: str) -> str | None:
    match = re.search(r"rozdzial-([iv]+)$", section_id)
    if not match:
        return None
    return OWMR_ROMAN_BY_SLUG.get(match.group(1))


def _split_owmr_theme_subsection(text: str) -> tuple[str, str | None, str | None]:
    match = OWMR_ROMAN_SUBSECTION_TAIL_RE.match(text.strip())
    if not match:
        return text, None, None
    return match.group(1).strip(), match.group(2), match.group(3).strip()


def _normalize_owmr_h2_lines(
    heading: str,
    *,
    section_id: str,
    chapter_roman: str | None,
) -> list[str] | None:
    """Return replacement lines for a merged/redundant H2, or None to drop it."""
    upper = heading.upper()
    if section_id == "01-owmr/01-wstep" and upper in OWMR_WSTEP_SKIP_H2:
        return None

    uwagi = OWMR_MERGED_UWAGI_RE.match(f"## {heading}")
    if uwagi:
        return [f"## {uwagi.group(1).strip()}", "", "Uwagi wstępne", ""]

    skladanie = OWMR_MERGED_SKLADANIE_RE.match(f"## {heading}")
    if skladanie:
        return [
            f"## {skladanie.group(1).strip()}",
            "",
            f"### {skladanie.group(2).strip()}",
            "",
        ]

    text = heading
    rozdzial = OWMR_H2_ROZDZIAL_RE.match(text)
    if rozdzial:
        roman, rest = rozdzial.group(1).upper(), rozdzial.group(2)
        if chapter_roman and roman == chapter_roman:
            if not rest:
                return None
            text = rest.strip()

    theme, sub_roman, sub_title = _split_owmr_theme_subsection(text)
    if sub_roman and sub_title:
        return [f"## {sub_roman}. {sub_title}", ""]

    if text != heading:
        return [f"## {text}", ""]
    return [f"## {text}", ""]


def fix_owmr_merged_chapter_headings(
    lines: list[str],
    *,
    section_id: str,
    stem: str,
) -> tuple[list[str], int]:
    """Normalize OWMR chapter H1 and split merged chapter/Roman headings."""
    if not section_id.startswith("01-owmr/"):
        return lines, 0

    fixes = 0
    out: list[str] = []
    h1_set = False

    for line in lines:
        h1_match = re.match(r"^#\s+(.+)$", line)
        if h1_match and not h1_set:
            h1_set = True
            if stem in OWMR_CHAPTER_H1:
                canonical = OWMR_CHAPTER_H1[stem]
                if h1_match.group(1).strip() != canonical:
                    fixes += 1
                out.append(f"# {canonical}")
                continue
            if section_id == "01-owmr/01-wstep":
                out.append(line)
                continue
            out.append(line)
            continue

        h2_match = re.match(r"^##\s+(.+)$", line)
        if h2_match:
            replacement = _normalize_owmr_h2_lines(
                h2_match.group(1).strip(),
                section_id=section_id,
                chapter_roman=_owmr_chapter_roman(section_id),
            )
            if replacement is None:
                fixes += 1
                continue
            if replacement != [f"## {h2_match.group(1).strip()}", ""]:
                fixes += 1
            out.extend(replacement)
            continue

        roman_h3 = OWMR_CHAPTER_ROMAN_H3_RE.match(line)
        if roman_h3 and stem in OWMR_CHAPTER_H1:
            fixes += 1
            out.append(f"## {roman_h3.group(1)}")
            continue

        out.append(line)

    return out, fixes


def fix_owmr_redundant_headings(
    lines: list[str],
    *,
    section_id: str,
) -> tuple[list[str], int]:
    """Backward-compatible alias for OWMR chapter heading normalization."""
    stem = section_id.rsplit("/", 1)[-1]
    return fix_owmr_merged_chapter_headings(lines, section_id=section_id, stem=stem)


def _owmr_theme_display_title(theme: str) -> str:
    """Readable title case for OWMR thematic ## headings."""
    text = theme.strip().lower()
    if not text:
        return text
    text = text[0].upper() + text[1:]
    for pattern, replacement in OWMR_THEME_DISPLAY_FIXES:
        text = re.sub(pattern, replacement, text, flags=re.I)
    return text


def _first_owmr_chapter_theme(body: str, *, stem: str) -> str | None:
    if stem in OWMR_CHAPTER_H1:
        title = OWMR_CHAPTER_H1[stem]
        match = re.match(r"^ROZDZIA\u0141\s+[IVX]+\s+(.+)$", title, re.I)
        return match.group(1).strip() if match else title
    for line in body.splitlines():
        match = re.match(r"^##\s+(.+)$", line)
        if not match:
            continue
        heading = match.group(1).strip()
        if heading.upper() in OWMR_WSTEP_SKIP_H2:
            continue
        return heading
    return None


def _owmr_chapter_roman_from_stem(stem: str) -> str | None:
    match = re.match(r"\d+-rozdzial-([iv]+)$", stem)
    if not match:
        return None
    return OWMR_ROMAN_BY_SLUG.get(match.group(1))


def build_owmr_index_links() -> list[str]:
    links: list[str] = []
    owmr_dir = CONTENT / "01-owmr"
    for filename in OWMR_CHAPTER_FILE_ORDER:
        path = owmr_dir / filename
        if not path.exists():
            continue
        text = path.read_text(encoding="utf-8")
        if filename == "01-wstep.md":
            links.append(f"- [{OWMR_WSTEP_INDEX_LABEL}]({filename})")
            continue
        roman = _owmr_chapter_roman_from_stem(path.stem)
        if not roman:
            continue
        body = text
        if text.startswith("---"):
            fm_end = text.index("---", 3) + 3
            body = text[fm_end:].lstrip("\n")
        theme = _first_owmr_chapter_theme(body, stem=path.stem)
        if not theme:
            links.append(f"- [Rozdzia\u0142 {roman}]({filename})")
            continue
        display = _owmr_theme_display_title(theme)
        links.append(f"- [Rozdzia\u0142 {roman} \u2014 {display}]({filename})")
    return links


MSZE_WSPOLNE_INTRO_MARKER = "1. Ze względu na wygodę"


def format_msze_wspolne_intro_blob(raw: str) -> str:
    """Split merged OCR intro rubrics into readable paragraphs (points 1-6)."""
    text = re.sub(r"\s+", " ", raw.strip())
    text = re.sub(r'["""\u201d]+\s*$', "", text)

    points = [part.strip() for part in re.split(r"\s+(?=(?:[1-6])\.\s+)", text) if part.strip()]
    out: list[str] = []
    for point in points:
        if not point.startswith("1."):
            point = re.sub(r's\.\s*62["\u201d]*\s*$', "s. 62", point)
            out.append(point)
            continue

        body = re.sub(r"^1\.\s*", "", point).strip()
        body = re.sub(r"^>\s*", "", body)
        if "Kapłan może" in body:
            before, kaplan_rest = body.split("Kapłan może", 1)
            kaplan = ("Kapłan może" + kaplan_rest.split(".", 1)[0] + ".").strip()
            tail = kaplan_rest.split(".", 1)[1].strip() if "." in kaplan_rest else ""
            out.append(f"1. {before.strip()}")
            out.append(f"> {kaplan}")
            body = tail
        else:
            out.append(point)
            body = ""

        if body.startswith("Ponadto"):
            out.append(body)
        elif "Ponadto" in body:
            out.append(body[body.index("Ponadto") :].strip())
    return "\n\n".join(out)


def _parse_md_sections(text: str) -> tuple[str, str]:
    if text.startswith("---"):
        fm_end = text.index("---", 3) + 3
        return text[:fm_end], text[fm_end:].lstrip("\n")
    return "", text


def fix_msze_wspolne_intro() -> int:
    """Move section-wide Msze wspólne rubrics from the first commune file to 00-index."""
    index_path = CONTENT / "07-msze-wspolne" / "00-index.md"
    first_path = CONTENT / "07-msze-wspolne" / "01-poswiecenie-kosciola.md"
    if not index_path.exists() or not first_path.exists():
        return 0

    index_fm, index_body = _parse_md_sections(index_path.read_text(encoding="utf-8"))
    first_fm, first_body = _parse_md_sections(first_path.read_text(encoding="utf-8"))
    fixes = 0
    intro_in_index = MSZE_WSPOLNE_INTRO_MARKER in index_body

    intro_match = re.search(
        rf"(^# .+?\n\n)({re.escape(MSZE_WSPOLNE_INTRO_MARKER)}.+?)(?=\n\n##\s+I\.\s+MSZE WSPÓLNE)",
        first_body,
        re.S | re.I,
    )
    formatted_intro = None
    if intro_match:
        formatted_intro = format_msze_wspolne_intro_blob(intro_match.group(2))
        h1_match = re.match(r"(# .+?\n\n)", first_body, re.S)
        if not h1_match:
            return 0
        new_first_body = h1_match.group(1) + first_body[intro_match.end() :].lstrip("\n")
        first_path.write_text(
            first_fm + "\n\n" + new_first_body.rstrip() + "\n",
            encoding="utf-8",
        )
        fixes += 1
    elif not intro_in_index:
        return 0

    if intro_in_index or not formatted_intro:
        return fixes

    h1_match = re.match(r"(# .+?\n\n)", index_body, re.S)
    if not h1_match:
        return fixes
    h1 = h1_match.group(1)
    rest = index_body[len(h1) :]
    link_match = re.search(r"\n(- \[[^\]]+\]\([^\)]+\))", rest)
    if link_match:
        links = rest[link_match.start() :].lstrip("\n")
        new_index_body = h1 + formatted_intro + "\n\n" + links
    else:
        new_index_body = h1 + formatted_intro + "\n\n" + rest.lstrip("\n")
    index_path.write_text(
        index_fm + "\n\n" + new_index_body.rstrip() + "\n",
        encoding="utf-8",
    )
    fixes += 1
    return fixes


def patch_owmr_index() -> bool:
    """Refresh 01-owmr/00-index.md links with thematic chapter titles."""
    path = CONTENT / "01-owmr" / "00-index.md"
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        return False
    fm_end = text.index("---", 3) + 3
    frontmatter = text[:fm_end]
    rest = text[fm_end:].lstrip("\n")
    h1_match = re.match(r"(# .+?\n\n)", rest, re.S)
    if not h1_match:
        return False
    h1 = h1_match.group(1)
    links = build_owmr_index_links()
    new_body = h1 + "\n".join(links) + "\n"
    new_text = frontmatter + "\n\n" + new_body
    if new_text == text:
        return False
    path.write_text(new_text, encoding="utf-8")
    return True


def build_folder_indexes() -> int:
    """Rebuild section 00-index.md files that can be derived from content."""
    updated = 0
    if patch_owmr_index():
        updated += 1
    return updated


def patch_owmr_redundant_titles() -> int:
    """Strip H2 headings that repeat OWMR chapter titles already present in H1."""
    fixes = 0
    for path in sorted((CONTENT / "01-owmr").glob("*.md")):
        text = path.read_text(encoding="utf-8")
        if not text.startswith("---"):
            continue
        fm_end = text.index("---", 3) + 3
        frontmatter = text[:fm_end]
        body_lines = text[fm_end:].lstrip("\n").splitlines()
        section_id = re.search(r"^id:\s+(.+)$", frontmatter, re.M)
        if not section_id:
            continue
        new_lines, changed = fix_owmr_merged_chapter_headings(
            body_lines,
            section_id=section_id.group(1).strip(),
            stem=path.stem,
        )
        if not changed:
            continue
        fixes += changed
        path.write_text(
            frontmatter + "\n\n" + "\n".join(new_lines).rstrip() + "\n",
            encoding="utf-8",
        )
    return fixes


NUMBERED_HEADING_RE = re.compile(r"^(#{1,6})\s+(\d+)\.\s+(.+)$")
MASS_TITLE_HEADING_RE = re.compile(r"^\d+\.\s+(?:MSZA|MSZE)\b", re.I)
BLESSING_TITLE_RE = re.compile(r"^\d+\.\s+(?:W |O |NA )", re.I)
SPIS_INDEX_LINE_RE = re.compile(r"^\d+\.\s+\d+\.\s+O zmarłych", re.I)
EMBEDDED_SECTION_TITLE_RE = re.compile(
    r"\s+(TYTUŁ\s+[IVX]+\s+[A-ZĄĆĘŁŃÓŚŹŻ][^.\n]+?)(?:\s+(\[\^\d+\]))?\.\s+(.+)$"
)
ROMAN_NUMBERED_HEADING_RE = re.compile(
    r"^(#{1,6})\s+((?:I{1,3}|IV|VI{0,3}|IX|X+)\.\s+.+?)\s+(\d+\.\s+.+)$"
)
SECTION_TITLE_BODY_HEADING_RE = re.compile(
    r"^(## TYTUŁ\s+[IVX]+\s+[A-ZĄĆĘŁŃÓŚŹŻ][^.\n]+?)(?:\s+(\[\^\d+\]))(?:\.\s+|\s+)(.+)$"
)
PREFACE_O_ERRANT_GT_RE = re.compile(r"^(## PREFACJA (?:O|NA))\s*>\s*", re.I)
PREFACE_TITLE_SUBTITLE_RE = re.compile(
    r"^(## PREFACJA .+?)\s+>\s+(.+)$",
    re.I,
)
PREFACE_BLOCKQUOTE_MERGED_RE = re.compile(
    r"^>\s+(.+?)\s*>\s*(Następującą.+)$",
    re.I,
)
PREFACE_SUBTITLE_RUBRIC_RE = re.compile(
    r"^([A-ZĄĆĘŁŃÓŚŹŻ][^>]{5,}?)\s*>\s*(Następującą.+)$",
    re.I,
)
PREFACE_SUBTITLE_ONLY_RE = re.compile(
    r"^([A-ZĄĆĘŁŃÓŚŹŻ][^>]{5,}?)\s+(Następującą prefację.+)$",
    re.I,
)
HAGIOGRAPHY_HEADING_RE = re.compile(
    r"^##\s+\d{1,2}\s+\w+\s+\d{4}\s+roku\b",
    re.I,
)
MOVABLE_FEASTS_PDF_PAGE = 91  # PDF page 92 / missal p. 88
MOVABLE_FEASTS_TABLE_MARKER = "TABELA \u015aWI\u0104T RUCHOMYCH"
MOVABLE_FEASTS_OCR_FIXES = {"lutgeo": "lutego", "majja": "maja"}
POLISH_DATE_RE = re.compile(
    r"\d{1,2}\s+(?:stycznia|lutego|marca|kwietnia|maja|czerwca|lipca|"
    r"sierpnia|wrze\u015bnia|pa\u017adziernika|listopada|grudnia)",
    re.I,
)
KALENDARZ_MOVABLE_FEASTS_MERGED_RE = re.compile(
    r"(?P<prefix>.*?)\s+TABELA\s+\u015aWI\u0104T\s+RUCHOMYCH.*",
    re.I | re.S,
)
KALENDARZ_MSZE_ROKU_BLEED_RE = re.compile(r"^MSZE\s+ROKU\s+LITURGICZNEGO\s*$", re.I)

KALENDARZ_TABLE_HEADING_RE = re.compile(
    r"^##\s+(?=(?:\d{1,2}\s+\w+\s+){3,})"
)
LONG_HEADING_RE = re.compile(r"^#{1,6}\s+.{120,}")
MULTI_SENTENCE_HEADING_RE = re.compile(r"^#{1,6}\s+[^.]+\.[^#].+\.")

NORMY_KALENDARZ_OWMR_PREFIXES = (
    "01-owmr/",
    "02-normy-roku-liturgicznego/",
    "03-kalendarz-diecezji-polskich/",
)


def _fix_movabl_feasts_ocr(text: str) -> str:
    for wrong, right in MOVABLE_FEASTS_OCR_FIXES.items():
        text = text.replace(wrong, right)
    return re.sub(r"\s{2,}", " ", text.strip())


def _split_polish_dates(text: str) -> list[str]:
    cleaned = _fix_movabl_feasts_ocr(text)
    return [match.group(0) for match in POLISH_DATE_RE.finditer(cleaned)]


def extract_movabl_feasts_table_rows() -> tuple[list[tuple[str, list[str]]], list[str]]:
    """Extract Tabela \u015bwi\u0105t ruchomych (1986\u20132010) from the missal PDF."""
    doc = fitz.open(PDF_PATH)
    try:
        tables = doc[MOVABLE_FEASTS_PDF_PAGE].find_tables().tables
        if not tables:
            raise RuntimeError("movable feasts table not found on PDF page 92")
        data = tables[0].extract()
    finally:
        doc.close()

    years = [
        "2007" if year == "5007" else year
        for year in re.findall(r"\b\d{4}\b", data[10][3] or "")
    ]
    rows: list[tuple[str, list[str]]] = [
        ("Pierwsza niedziela Adwentu", _split_polish_dates(data[0][3] or "")),
        (
            "Tygodnie zwyk\u0142e po Wielkanocy (tygodnia)",
            re.findall(r"\b\d+\b", data[1][3] or ""),
        ),
        ("Tygodnie zwyk\u0142e \u2014 od dnia", _split_polish_dates(data[2][3] or "")),
        (
            "Tygodnie zwyk\u0142e przed Wielkim Postem (tygodnia)",
            re.findall(r"\b\d+\b", data[3][3] or ""),
        ),
        ("Tygodnie zwyk\u0142e \u2014 a\u017c do dnia", _split_polish_dates(data[4][3] or "")),
        ("Cia\u0142a i Krwi Pa\u0144skiej", _split_polish_dates(data[5][3] or "")),
        ("Zes\u0142anie Ducha \u015awi\u0119tego", _split_polish_dates(data[6][3] or "")),
        ("Wniebowst\u0105pienie", _split_polish_dates(data[7][3] or "")),
        ("Wielkanoc", _split_polish_dates(data[8][3] or "")),
        ("Popielec", _split_polish_dates(data[9][3] or "")),
    ]
    for label, values in rows:
        if len(values) != len(years):
            raise RuntimeError(
                f"movable feasts row {label!r}: expected {len(years)} values, got {len(values)}"
            )
    return rows, years


def format_movabl_feasts_table_md() -> str:
    """Render the movable-feasts table as a markdown table."""
    rows, years = extract_movabl_feasts_table_rows()
    header = "| Obch\u00f3d | " + " | ".join(years) + " |"
    separator = "| --- | " + " | ".join("---" for _ in years) + " |"
    body = [
        f"| {label} | " + " | ".join(values) + " |"
        for label, values in rows
    ]
    return "\n".join(
        [
            "## TABELA \u015aWI\u0104T RUCHOMYCH",
            "",
            "> Daty obchod\u00f3w ruchomych w latach 1986\u20132010 (PDF str. 92, s. msz. 88).",
            "",
            header,
            separator,
            *body,
        ]
    )


def fix_movabl_feasts_table_text(text: str) -> tuple[str, bool]:
    """Replace OCR-flattened Tabela \u015bwi\u0105t ruchomych with a PDF-extracted markdown table."""
    if MOVABLE_FEASTS_TABLE_MARKER not in text:
        return text, False
    if text.startswith("---"):
        fm_end = text.index("---", 3) + 3
        frontmatter, body = text[:fm_end], text[fm_end:].lstrip("\n")
    else:
        frontmatter, body = "", text

    if re.search(r"^## TABELA\s+\u015aWI\u0104T\s+RUCHOMYCH\s*$", body, re.M) and "| Obch\u00f3d |" in body:
        return text, False

    match = KALENDARZ_MOVABLE_FEASTS_MERGED_RE.search(body)
    if not match:
        return text, False

    prefix = match.group("prefix").rstrip()
    tail_lines = body[match.end() :].splitlines()
    kept_tail: list[str] = []
    for line in tail_lines:
        if KALENDARZ_MSZE_ROKU_BLEED_RE.match(line.strip()):
            break
        if line.strip() and not line.startswith("|"):
            if re.search(
                r"(?:listopada|lutego|marca|maja|czerwca|kwietnia|Wielkanoc|Popielec|"
                r"Wniebowst|Zes\u0142anie|Cia\u0142a|Tygodnie|Rok Pa\u0144ski)",
                line,
                re.I,
            ):
                continue
        kept_tail.append(line)

    new_body = prefix.rstrip() + "\n\n" + format_movabl_feasts_table_md()
    if kept_tail:
        trimmed = "\n".join(line for line in kept_tail if line.strip())
        if trimmed:
            new_body += "\n\n" + trimmed
    new_body = new_body.rstrip() + "\n"
    fixed = (frontmatter + "\n\n" + new_body) if frontmatter else new_body
    return fixed, True


def patch_kalendarz_movable_feasts_table() -> bool:
    """Replace OCR-flattened Tabela \u015bwi\u0105t ruchomych with a PDF-extracted markdown table."""
    path = CONTENT / "03-kalendarz-diecezji-polskich/01-kalendarz-diecezji-polskich.md"
    text = path.read_text(encoding="utf-8")
    fixed, changed = fix_movabl_feasts_table_text(text)
    if changed:
        path.write_text(fixed, encoding="utf-8")
    return changed


def _rel_content_path(path: Path) -> str:
    return path.relative_to(CONTENT).as_posix()


def _is_instruction_text(rel: str) -> bool:
    return rel.startswith(NORMY_KALENDARZ_OWMR_PREFIXES)


def _keep_numbered_heading(rel: str, text: str) -> bool:
    stripped = text.strip()
    if MASS_TITLE_HEADING_RE.match(stripped):
        return True
    if rel == "05-ordo-missae/07-uroczyste-blogoslawienstwa.md" and BLESSING_TITLE_RE.match(
        stripped
    ):
        return True
    if rel.startswith("09-msze-okolicznosciowe/") and MASS_TITLE_HEADING_RE.match(stripped):
        return True
    if (
        rel.startswith(("07-msze-wspolne/", "08-msze-obrzedowe/", "10-msze-wotywne/", "11-msze-za-zmarlych/"))
        and MASS_TITLE_HEADING_RE.match(stripped)
    ):
        return True
    if SPIS_INDEX_LINE_RE.match(stripped):
        return False
    return False


def _should_demote_numbered_heading(level: str, text: str, rel: str) -> bool:
    if _keep_numbered_heading(rel, text):
        return False
    if _is_instruction_text(rel):
        return True
    if rel.startswith("13-dodatek/") and re.match(r"^\d+\.\s+\d+\.", text):
        return True
    if level in {"##", "###"} and (
        len(text) > 120 or text.count(". ") >= 2 or OWMR_PARAGRAPH_RE.match(text)
    ):
        if MASS_TITLE_HEADING_RE.match(text.strip()):
            return False
        return True
    return False


def _split_embedded_section_titles(line: str) -> list[str]:
    """Pull TYTUŁ I … out of a paragraph or heading blob."""
    if "TYTUŁ " not in line:
        return [line]
    match = EMBEDDED_SECTION_TITLE_RE.search(line)
    if not match:
        return [line]
    before = line[: match.start()].rstrip()
    title = match.group(1).strip()
    footnote = match.group(2) or ""
    after = match.group(3).strip()
    out: list[str] = []
    if before:
        out.append(before)
    out.append(f"## {title}{(' ' + footnote) if footnote else ''}")
    if after:
        out.append(after)
    return out


def _split_roman_numbered_heading(line: str) -> list[str]:
    match = ROMAN_NUMBERED_HEADING_RE.match(line)
    if not match:
        return [line]
    level, roman_part, numbered_part = match.group(1), match.group(2), match.group(3)
    return [f"{level} {roman_part}", numbered_part]


def _split_section_title_body_heading(line: str) -> list[str]:
    match = SECTION_TITLE_BODY_HEADING_RE.match(line)
    if not match:
        return [line]
    title = match.group(1)
    footnote = match.group(2) or ""
    body = match.group(3)
    return [f"{title}{(' ' + footnote) if footnote else ''}", body]


def _fix_preface_spiewane_line(line: str) -> list[str]:
    if PREFACE_O_ERRANT_GT_RE.match(line):
        line = PREFACE_O_ERRANT_GT_RE.sub(r"\1 ", line)
    merged_bq = PREFACE_BLOCKQUOTE_MERGED_RE.match(line)
    if merged_bq:
        return [
            f"> {merged_bq.group(1).strip()}",
            f"> {merged_bq.group(2).strip()}",
        ]
    if line.startswith("## PREFACJA") and " > " in line:
        title_sub = PREFACE_TITLE_SUBTITLE_RE.match(line)
        if title_sub:
            title, rest = title_sub.group(1).strip(), title_sub.group(2).strip()
            pieces = [title]
            for segment in rest.split(" > "):
                segment = segment.strip()
                if segment:
                    pieces.append(f"> {segment}")
            return pieces
    if not line.startswith("#"):
        body = line[2:].strip() if line.startswith("> ") else line
        for pattern in (PREFACE_SUBTITLE_RUBRIC_RE, PREFACE_SUBTITLE_ONLY_RE):
            sub = pattern.match(body)
            if sub:
                return [f"> {sub.group(1).strip()}", f"> {sub.group(2).strip()}"]
    return [line]


def demote_numbered_paragraph_headings(
    lines: list[str],
    *,
    rel: str,
) -> tuple[list[str], int]:
    """Demote KL norm / rubric numbered paragraphs wrongly marked as headings."""
    out: list[str] = []
    fixes = 0
    for line in lines:
        match = NUMBERED_HEADING_RE.match(line)
        if match and _should_demote_numbered_heading(match.group(1), match.group(3), rel):
            fixes += 1
            out.append(f"{match.group(2)}. {match.group(3)}")
            continue
        out.append(line)
    return out, fixes


def fix_instruction_text_headings(lines: list[str], *, rel: str) -> tuple[list[str], int]:
    """Split and demote merged normy / kalendarz / OWMR heading blobs."""
    lines, fixes = demote_numbered_paragraph_headings(lines, rel=rel)
    expanded: list[str] = []
    for line in lines:
        if line.startswith("## TYTUŁ "):
            title_split = _split_section_title_body_heading(line)
            if len(title_split) > 1:
                fixes += 1
                expanded.extend(title_split)
                continue
        if line.startswith("## ") and "TYTUŁ " in line:
            pieces = _split_embedded_section_titles(line[3:])
            if len(pieces) > 1:
                fixes += 1
                for piece in pieces:
                    if piece.startswith("TYTUŁ "):
                        expanded.append(f"## {piece}")
                    else:
                        expanded.extend(split_merged_owmr_paragraph_line(piece))
                continue
        if line.startswith("#"):
            roman_split = _split_roman_numbered_heading(line)
            if len(roman_split) > 1:
                fixes += 1
                for piece in roman_split:
                    if piece.startswith("#"):
                        expanded.append(piece)
                    else:
                        expanded.extend(split_merged_owmr_paragraph_line(piece))
                continue
            expanded.append(line)
            continue
        if "TYTUŁ " in line:
            for piece in _split_embedded_section_titles(line):
                if piece.startswith("TYTUŁ "):
                    fixes += 1
                    expanded.append(f"## {piece}")
                else:
                    expanded.extend(split_merged_owmr_paragraph_line(piece))
            continue
        expanded.extend(split_merged_owmr_paragraph_line(line))
    if _is_instruction_text(rel):
        expanded = split_merged_owmr_paragraphs(expanded)
    return expanded, fixes


def fix_misc_heading_issues(lines: list[str], *, rel: str) -> tuple[list[str], int]:
    """Demote hagiography, kalendarz table garbage, split preface rubrics."""
    out: list[str] = []
    fixes = 0
    for line in lines:
        if rel == "05-ordo-missae/03-prefacje-spiewane.md":
            pieces = _fix_preface_spiewane_line(line)
            if pieces != [line]:
                fixes += 1
                out.extend(pieces)
                continue
        if rel.startswith("06-sanctorum/") and HAGIOGRAPHY_HEADING_RE.match(line):
            fixes += 1
            out.append(line[3:].lstrip())
            continue
        if rel.startswith("03-kalendarz-diecezji-polskich/") and KALENDARZ_TABLE_HEADING_RE.match(
            line
        ):
            fixes += 1
            out.append(line[3:].lstrip())
            continue
        if rel.startswith("13-dodatek/") and NUMBERED_HEADING_RE.match(line):
            text = NUMBERED_HEADING_RE.match(line).group(3)  # type: ignore[union-attr]
            if re.search(r"\.\s+\.\s+\.\s+\.", text) or SPIS_INDEX_LINE_RE.match(
                f"86. {text}"
            ):
                fixes += 1
                out.append(line[3:].lstrip())
                continue
        out.append(line)
    return out, fixes


# --- Ordo Missae heading hierarchy (manual QA conventions) ---

ORDO_MAJOR_PARTS = frozenset(
    {
        "OBRZĘDY MSZY ŚWIĘTEJ",
        "OBRZĘDY KOMUNII",
        "OBRZĘDY ZAKOŃCZENIA",
        "OBRZĘDY WSTĘPNE",
        "LITURGIA SŁOWA",
        "LITURGIA EUCHARYSTYCZNA",
        "LITURGIA EUCHARYSTYCZNA I KOMUNIA",
    }
)
ORDO_WSTEPNE_RITES = frozenset({"WEJŚCIE", "KOLEKTA"})
ORDO_WSTEPNE_RITES |= {p.upper() for p in MASS_PARTS} | {p.upper() for p in MASS_PARTS.values()}
CANON_SECTIONS = frozenset(
    {
        "WSPOMNIENIE ŻYJĄCYCH",
        "WSPOMNIENIE ŚWIĘTYCH",
        "WSPOMNIENIE TAJEMNICY DNIA W NIEDZIELE",
        "WSPOMNIENIE ZMARŁYCH",
        "MODLITWA WSTAWIENNICZA ZA KOŚCIÓŁ",
    }
)
PREFACE_RUBRIC_HEADING_RE = re.compile(
    r"^\d{1,2}\s+(?:grudnia|stycznia|lutego|marca|kwietnia|maja|czerwca|lipca|"
    r"sierpnia|września|października|listopada)\s+oraz\b",
    re.I,
)
PREFACE_TITLE_PAGE_BLEED_RE = re.compile(r"(\d{1,3})\s*$")
ORDO_BLESSING_ROMAN_H_RE = re.compile(
    r"^#{1,6}\s+((?:I{1,3}|IV|VI{0,3}|IX|X+)\.\s+[A-ZĄĆĘŁŃÓŚŹŻ].+)$"
)
ORDO_BLESSING_NUMBERED_H_RE = re.compile(
    r"^#{1,6}\s+(\d+\.\s+(?:W |O |NA |PRZY |PO ).+)$", re.I
)


def fix_ordo_obrzedy_wstepne_headings(lines: list[str]) -> tuple[list[str], int]:
    """Fix flat ## siblings in 01-obrzedy-wstepne-i-slowo.md."""
    fixes = 0
    out: list[str] = []
    in_ordo_wrapper = False
    in_wstepne = False
    wstepne_depth = 0  # 3 = ### wstepne, 4 = #### rite
    for line in lines:
        match = HEADING_LINE_RE.match(line)
        if not match:
            out.append(line)
            continue
        level, text = match.group(1), match.group(2).strip()
        upper = text.upper()
        if upper == "OBRZĘDY MSZY ŚWIĘTEJ":
            in_ordo_wrapper = True
            in_wstepne = False
            wstepne_depth = 0
            out.append(f"## {text}")
            continue
        if in_ordo_wrapper and upper == "OBRZĘDY WSTĘPNE":
            in_wstepne = True
            wstepne_depth = 3
            if level == "##":
                fixes += 1
                out.append(f"### {text}")
                continue
        if in_wstepne and upper in ORDO_WSTEPNE_RITES:
            wstepne_depth = 4
            if level == "##":
                fixes += 1
                out.append(f"#### {text}")
                continue
        if in_wstepne and upper == "ŁACINA" and level == "###" and wstepne_depth >= 4:
            fixes += 1
            out.append("#### Łacina")
            continue
        if in_ordo_wrapper and upper == "LITURGIA SŁOWA":
            in_wstepne = False
            wstepne_depth = 0
            if level == "##":
                fixes += 1
                out.append(f"### {text}")
                continue
        if upper == "LITURGIA SŁOWA":
            in_wstepne = False
            wstepne_depth = 0
        out.append(line)
    return out, fixes


def fix_ordo_blogoslawienstwa_headings(lines: list[str]) -> tuple[list[str], int]:
    """Promote Roman divisions to ## and demote numbered blessings to ###."""
    fixes = 0
    out: list[str] = []
    in_roman_section = False
    for line in lines:
        roman = ORDO_BLESSING_ROMAN_H_RE.match(line)
        if roman:
            title = roman.group(1)
            if line.startswith("### "):
                fixes += 1
                in_roman_section = True
                out.append(f"## {title}")
                continue
            in_roman_section = True
            out.append(line)
            continue
        numbered = ORDO_BLESSING_NUMBERED_H_RE.match(line)
        if numbered and in_roman_section and line.startswith("## "):
            fixes += 1
            out.append(f"### {numbered.group(1)}")
            continue
        if line.strip() == "### Łacina" and in_roman_section:
            fixes += 1
            out.append("#### Łacina")
            continue
        out.append(line)
    return out, fixes


def fix_ordo_modlitwy_eucharystyczne_headings(lines: list[str]) -> tuple[list[str], int]:
    """Demote canon subtitle and promote canon sections under H1."""
    fixes = 0
    out: list[str] = []
    for line in lines:
        match = HEADING_LINE_RE.match(line)
        if not match:
            out.append(line)
            continue
        level, text = match.group(1), match.group(2).strip()
        upper = text.upper()
        if upper == "CZYLI KANON RZYMSKI" and level == "##":
            fixes += 1
            out.append(f"*{text}*")
            continue
        if upper in CANON_SECTIONS and level == "##":
            fixes += 1
            out.append(f"### {text}")
            continue
        out.append(line)
    return out, fixes


def fix_preface_rubric_headings(lines: list[str]) -> tuple[list[str], int]:
    """Demote preface usage rubrics wrongly marked as ## headings."""
    fixes = 0
    out: list[str] = []
    idx = 0
    while idx < len(lines):
        line = lines[idx]
        match = HEADING_LINE_RE.match(line)
        if match and match.group(1) == "##":
            text = match.group(2).strip()
            if PREFACE_RUBRIC_HEADING_RE.match(text):
                fixes += 1
                out.append(f"> Następującą prefację odmawia się {text[0].lower()}{text[1:]}")
                idx += 1
                continue
            page_bleed = PREFACE_TITLE_PAGE_BLEED_RE.search(text)
            if text.upper().startswith("PREFACJA ") and page_bleed:
                clean = PREFACE_TITLE_PAGE_BLEED_RE.sub("", text).strip()
                if clean != text:
                    fixes += 1
                    out.append(f"## {clean}")
                    idx += 1
                    continue
            split_pref = re.match(r"^(PREFACJA NA \d+)\.\s*$", text, re.I)
            if split_pref and idx + 1 < len(lines):
                j = idx + 1
                while j < len(lines) and not lines[j].strip():
                    j += 1
                if j < len(lines):
                    cont = lines[j].strip()
                    if cont.startswith("> ") and not cont.lower().startswith("> następującą"):
                        subtitle = cont[2:].strip()
                        if _uppercase_ratio(subtitle) >= 0.85 and len(subtitle) < 80:
                            fixes += 1
                            out.append(f"## {split_pref.group(1)}. {subtitle}")
                            idx = j + 1
                            continue
        out.append(line)
        idx += 1
    return out, fixes


COLLECTION_ROMAN_PREFIXES = (
    "07-msze-wspolne/",
    "08-msze-obrzedowe/",
    "09-msze-okolicznosciowe/",
    "11-msze-za-zmarlych/",
)
COLLECTION_FLAT_PREFIXES = ("10-msze-wotywne/",)
COLLECTION_ROMAN_DIV_RE = re.compile(
    r"^#{1,6}\s+((?:I{1,3}|IV|VI{0,3}|IX|X+)\.\s+[A-ZĄĆĘŁŃÓŚŹŻ].+)$"
)


def _is_mass_part_heading_text(text: str) -> bool:
    stripped = text.strip()
    upper = stripped.upper()
    return upper in HEADING_MASS_PARTS or stripped in MASS_PARTS.values()


def fix_collection_heading_hierarchy(lines: list[str], *, rel: str) -> tuple[list[str], int]:
    """Normalize ##/###/#### in mass collection files (07–10)."""
    if rel.endswith("00-index.md"):
        return lines, 0
    is_roman = rel.startswith(COLLECTION_ROMAN_PREFIXES)
    is_flat = rel.startswith(COLLECTION_FLAT_PREFIXES)
    if not is_roman and not is_flat:
        return lines, 0

    fixes = 0
    out: list[str] = []
    in_roman = False
    in_mass = False

    for line in lines:
        match = HEADING_LINE_RE.match(line)
        if not match:
            out.append(line)
            continue

        level = len(match.group(1))
        text = match.group(2).strip()
        roman = COLLECTION_ROMAN_DIV_RE.match(line)

        if is_roman and roman and level == 3:
            in_roman = True
            in_mass = False
            fixes += 1
            out.append(f"## {roman.group(1)}")
            continue

        if MASS_TITLE_HEADING_RE.match(text):
            if is_roman and level == 2:
                in_mass = True
                fixes += 1
                out.append(f"### {text}")
                continue
            if is_flat and level == 3:
                in_mass = True
                fixes += 1
                out.append(f"## {text}")
                continue
            in_mass = True

        if _is_mass_part_heading_text(text):
            if is_roman and in_roman and level == 3:
                fixes += 1
                out.append(f"#### {text}")
                continue
            if is_roman and in_mass and level == 3:
                fixes += 1
                out.append(f"#### {text}")
                continue
            if is_flat and in_mass and level == 3:
                out.append(line)
                continue

        if is_roman and roman and level == 2:
            in_roman = True
            in_mass = False
        if MASS_TITLE_HEADING_RE.match(text) and level == 3 and is_roman:
            in_mass = True

        out.append(line)

    return out, fixes


def fix_ordo_missae_heading_hierarchy(lines: list[str], *, rel: str) -> tuple[list[str], int]:
    """Apply Ordo Missae-specific heading level corrections."""
    total = 0
    if rel == "05-ordo-missae/01-obrzedy-wstepne-i-slowo.md":
        lines, n = fix_ordo_obrzedy_wstepne_headings(lines)
        total += n
    elif rel == "05-ordo-missae/07-uroczyste-blogoslawienstwa.md":
        lines, n = fix_ordo_blogoslawienstwa_headings(lines)
        total += n
    elif rel == "05-ordo-missae/04-modlitwy-eucharystyczne.md":
        lines, n = fix_ordo_modlitwy_eucharystyczne_headings(lines)
        total += n
    if rel in {
        "05-ordo-missae/02-prefacje-czytane.md",
        "05-ordo-missae/03-prefacje-spiewane.md",
    }:
        lines, n = fix_preface_rubric_headings(lines)
        total += n
    return lines, total


def fix_heading_hierarchy(text: str, *, rel: str) -> tuple[str, int]:
    """Apply all surgical heading fixes for one markdown file body."""
    if text.startswith("---"):
        fm_end = text.index("---", 3) + 3
        frontmatter, body = text[:fm_end], text[fm_end:].lstrip("\n")
    else:
        frontmatter, body = "", text

    lines = body.splitlines()
    total = 0
    if _is_instruction_text(rel):
        lines, n = fix_instruction_text_headings(lines, rel=rel)
        total += n
    else:
        lines, n = demote_numbered_paragraph_headings(lines, rel=rel)
        total += n
    lines, n = fix_misc_heading_issues(lines, rel=rel)
    total += n
    if rel.startswith(COLLECTION_ROMAN_PREFIXES + COLLECTION_FLAT_PREFIXES):
        lines, n = fix_collection_heading_hierarchy(lines, rel=rel)
        total += n
    if rel.startswith("05-ordo-missae/"):
        lines, n = fix_ordo_missae_heading_hierarchy(lines, rel=rel)
        total += n
    new_body = "\n".join(lines).rstrip() + "\n"
    if frontmatter:
        return frontmatter + "\n\n" + new_body, total
    return new_body, total


def audit_heading_issues() -> tuple[list[dict], int]:
    """Scan content/*.md and return suspicious headings with line numbers."""
    findings: list[dict] = []
    for path in sorted(CONTENT.rglob("*.md")):
        rel = _rel_content_path(path)
        text = path.read_text(encoding="utf-8")
        body = text
        if text.startswith("---"):
            body = text[text.index("---", 3) + 3 :].lstrip("\n")
        for idx, line in enumerate(body.splitlines(), start=1):
            issues: list[str] = []
            if rel.startswith("13-dodatek/") and "WIECZORNA MSZA" in line:
                continue
            num_match = NUMBERED_HEADING_RE.match(line)
            if num_match and _should_demote_numbered_heading(
                num_match.group(1), num_match.group(3), rel
            ):
                issues.append("numbered_paragraph_as_heading")
            if "TYTUŁ " in line and not re.match(r"^##\s+TYTUŁ\s+", line):
                issues.append("embedded_section_title")
            if ROMAN_NUMBERED_HEADING_RE.match(line):
                issues.append("roman_section_merged_with_numbered_paragraph")
            if PREFACE_O_ERRANT_GT_RE.match(line) or (
                line.startswith("## PREFACJA")
                and " > " in line
                and re.search(r">\s+[a-ząćęłńóśźż]", line)
            ):
                issues.append("preface_title_merged_with_rubric")
            if HAGIOGRAPHY_HEADING_RE.match(line):
                issues.append("hagiography_as_heading")
            if rel.startswith("03-kalendarz") and KALENDARZ_TABLE_HEADING_RE.match(line):
                issues.append("kalendarz_table_garbage_heading")
            if LONG_HEADING_RE.match(line) and not line.startswith("# "):
                if not MASS_TITLE_HEADING_RE.search(line):
                    issues.append("heading_too_long")
            if issues:
                findings.append(
                    {
                        "file": rel,
                        "line": idx,
                        "level": num_match.group(1) if num_match else line.split()[0],
                        "text": line[:140],
                        "issues": issues,
                    }
                )
    return findings, len(findings)


def patch_heading_hierarchy() -> tuple[int, int, dict[str, int]]:
    """Apply heading hierarchy fixes across content/."""
    per_file: dict[str, int] = {}
    files_changed = 0
    total_fixes = 0
    for path in sorted(CONTENT.rglob("*.md")):
        rel = _rel_content_path(path)
        original = path.read_text(encoding="utf-8")
        fixed, fixes = fix_heading_hierarchy(original, rel=rel)
        if fixes:
            fixed, spacing_fixes = normalize_markdown_spacing(fixed)
            fixes += spacing_fixes
        if fixed != original:
            path.write_text(fixed, encoding="utf-8")
            files_changed += 1
            per_file[rel] = fixes
            total_fixes += fixes
    return files_changed, total_fixes, per_file


def patch_markdown_spacing() -> tuple[int, int]:
    """Normalize blank-line spacing and orphan numbered paragraphs across content/."""
    files_changed = 0
    fixes_total = 0
    for path in sorted(CONTENT.rglob("*.md")):
        original = path.read_text(encoding="utf-8")
        fixed, fixes = normalize_markdown_spacing(original)
        if fixed != original:
            path.write_text(fixed, encoding="utf-8")
            files_changed += 1
            fixes_total += fixes
    return files_changed, fixes_total


def patch_dodatek_formatting() -> tuple[int, int]:
    """Rebuild and split appendix (dodatek) markdown from PDF OCR."""
    from build_dodatek import main as build_main

    build_main()
    files = list((CONTENT / "13-dodatek").glob("0*.md"))
    return len(files), 1


def rebuild_rozdzial_ii() -> None:
    from rebuild_rozdzial_ii import main as rebuild_main

    rebuild_main()


def main() -> None:
    rebuild_rozdzial_ii()
    patch_00_wstep(CONTENT / CONTENT_PATHS["wstep"])
    owmr_para_files, owmr_para_splits = patch_owmr_paragraph_structure()
    patch_owmr_body_fixes()
    owmr_title_fixes = patch_owmr_redundant_titles()
    lacina_files, lacina_splits = patch_lacina_numbering()
    ordo_files, ordo_fixes = patch_ordo_missal_formatting()
    dodatek_files, dodatek_fixes = patch_dodatek_formatting()
    blessing_heading_fixes = patch_blogoslawienstwa_heading_order()
    patch_ordo_files()
    patch_owmr_footnotes()
    patch_normy_footnotes()
    fix_merged_footnote_definitions()
    patch_all_footnote_format()
    patch_wstep_body_refs()
    patch_00_konstytucja_refs(CONTENT / CONTENT_PATHS["wstep"])
    patch_spis_tresci()
    msze_wspolne_intro_fixes = fix_msze_wspolne_intro()
    index_updates = build_folder_indexes()
    split_files, split_fixes, _ = patch_split_headings()
    heading_files, heading_fixes, _ = patch_heading_hierarchy()
    movable_feasts_patched = patch_kalendarz_movable_feasts_table()
    replace_przypisy_block(CONTENT / CONTENT_PATHS["wstep"], KONSTYTUCJA_PRZYPISY)
    replace_przypisy_block(CONTENT / "01-owmr" / "01-wstep.md", OWMR_WSTEP_PRZYPISY)
    sublist_files, sublist_splits = patch_lettered_sublists()
    digit_paren_files, digit_paren_splits = patch_digit_paren_sublists()
    spacing_files, spacing_fixes = patch_markdown_spacing()
    fixed_files = patch_bible_citations()
    print(
        f"Applied post-format content patches "
        f"({owmr_para_files} OWMR files / {owmr_para_splits} paragraph splits; "
        f"{sublist_files} files / {sublist_splits} sublist splits; "
        f"{digit_paren_files} files / {digit_paren_splits} digit-paren splits; "
        f"{spacing_files} files / {spacing_fixes} spacing fixes; "
        f"{fixed_files} files with Bible citation fixes; "
        f"{owmr_title_fixes} OWMR redundant-title fixes; "
        f"{lacina_files} lacina files / {lacina_splits} numbering splits; "
        f"{split_files} files / {split_fixes} split-heading fixes; "
        f"{heading_files} files / {heading_fixes} heading-hierarchy fixes; "
        f"movable-feasts table patched={movable_feasts_patched}; "
        f"{ordo_files} Ordo files / ~{ordo_fixes} missal-format fixes; "
        f"{dodatek_files} dodatek files / ~{dodatek_fixes} formatting fixes; "
        f"{blessing_heading_fixes} blessing heading-order fixes; "
        f"{msze_wspolne_intro_fixes} msze-wspolne intro fixes; "
        f"{index_updates} folder index updates)"
    )


if __name__ == "__main__":
    main()
