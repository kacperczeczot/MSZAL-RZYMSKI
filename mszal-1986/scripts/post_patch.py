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
    fix_line_spacing,
    convert_file_footnotes,
    convert_body_footnote_refs,
    format_footnote_definition,
    polish_ordo_dialog_lines,
    normalize_missal_symbols,
)

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "content"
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


def patch_ordo_missal_formatting() -> tuple[int, int]:
    """Fix PUA cross glyphs, verse-break spacing, and orphan K./W. lines in Ordo."""
    paths = sorted((CONTENT / "05-ordo-missae").glob("*.md"))
    paths.extend(sorted((CONTENT / "12-lacina").glob("*.md")))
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

    zmarli = CONTENT / "10-msze-za-zmarlych.md"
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
}


def _toc_clean_title(title: str) -> str:
    title = re.sub(r"\s*\.(?:\s*\.)*\s*$", "", title)
    title = re.sub(r"\s+\.+\s+", " ", title)
    return re.sub(r"\s+", " ", title).strip()


def _toc_page_ref(page: str) -> str:
    page = page.strip()
    if len(page) >= 2 and page[0] in "[(" and page[-1] in "])":
        return f"s. {page[1:-1]}"
    return f"s. {page}"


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


def _toc_heading_level(heading: str) -> str:
    """Roman-numeral subsections (###); letter subsections A./B. (####)."""
    if TOC_LETTER_SUB_RE.match(heading):
        return "####"
    return "###"


def patch_spis_tresci() -> None:
    """Rebuild table of contents from PDF pages 1321-1328 (manual QA format)."""
    path = CONTENT / "99-spis-tresci.md"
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

    body: list[str] = ["# Spis treści"]
    for line in merged:
        s = line.strip()
        if _toc_is_major(s):
            if len(body) > 1:
                body.append("")
            body.append(f"## {s.rstrip(':')}")
            continue
        if s == "Ogólne wprowadzenie do Mszału rzymskiego:":
            body.append("### Ogólne wprowadzenie do Mszału rzymskiego")
            continue
        if _toc_is_subsection(s):
            heading = s.rstrip(":")
            body.append(f"{_toc_heading_level(heading)} {heading}")
            continue
        entry = _toc_parse_entry(s)
        if entry:
            title, page = entry
            body.append(f"- {title} ({page})")
            continue
        if s.startswith("Missae pro"):
            body.append(f"- {s}")

    frontmatter = """---
id: 99-spis-tresci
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


def rebuild_rozdzial_ii() -> None:
    from rebuild_rozdzial_ii import main as rebuild_main

    rebuild_main()


def main() -> None:
    rebuild_rozdzial_ii()
    patch_00_wstep(CONTENT / "00-wstep.md")
    patch_owmr_body_fixes()
    ordo_files, ordo_fixes = patch_ordo_missal_formatting()
    blessing_heading_fixes = patch_blogoslawienstwa_heading_order()
    patch_ordo_files()
    patch_owmr_footnotes()
    patch_all_footnote_format()
    patch_wstep_body_refs()
    patch_00_konstytucja_refs(CONTENT / "00-wstep.md")
    patch_spis_tresci()
    replace_przypisy_block(CONTENT / "00-wstep.md", KONSTYTUCJA_PRZYPISY)
    replace_przypisy_block(CONTENT / "01-owmr" / "01-wstep.md", OWMR_WSTEP_PRZYPISY)
    sublist_files, sublist_splits = patch_lettered_sublists()
    fixed_files = patch_bible_citations()
    print(
        f"Applied post-format content patches "
        f"({sublist_files} files / {sublist_splits} sublist splits; "
        f"{fixed_files} files with Bible citation fixes; "
        f"{ordo_files} Ordo files / ~{ordo_fixes} missal-format fixes; "
        f"{blessing_heading_fixes} blessing heading-order fixes)"
    )


if __name__ == "__main__":
    main()
