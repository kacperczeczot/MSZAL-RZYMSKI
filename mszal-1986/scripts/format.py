#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Format segmented pages into Markdown files with YAML frontmatter."""

from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import (  # noqa: E402
    CONTENT,
    FOOTNOTE_REF_INLINE,
    LATIN_HINT,
    MASS_PARTS,
    MASS_TITLE_RE,
    ROOT,
    RUBRIC_STARTERS,
    SECTION_HEADING_RE,
    DIALOG_PATTERNS,
    PL_CHARS,
    load_json,
    load_pages,
    is_all_caps,
    is_footnote_bleed_fragment,
    is_footnote_line,
    join_numbered_paragraphs,
    split_merged_owmr_paragraphs,
    fix_line_spacing,
    polish_ordo_dialog_lines,
    convert_body_footnote_refs,
    ensure_footnote_periods,
    format_footnote_definition,
    normalize_markdown_spacing,
)

SEGMENTS_JSON = ROOT / "data" / "raw" / "segments.json"
LATIN_HEADING = "\u0141acina"

GC_MARKER = re.compile(r"^GC\s+")
ONE_K = re.compile(r"^1K\s+")
TWO_K = re.compile(r"^2K\s+")
NUMBERED_RUBRIC = re.compile(r"^\d+\.\s+")
PREFACE_RUBRIC = re.compile(r"^\d+\.?\s+prefacja", re.I)
PREFACE_NUM = re.compile(r"^\d+\.?\s+PREFACJA", re.I)
PREFACE_TITLE = re.compile(r"^PREFACJA ", re.I)
FALSE_HEADING_RE = re.compile(
    r"^(AAS |\(19|\(20|\d+ wrze\u015bnia|\d+ maja|\d+ czerwca|\d+ pa\u017adziernika|"
    r"\d+\.\s+Por\.|Eucharisticum|wyznanie wiary)",
    re.I,
)
OWMR_SUBSECTION_RE = re.compile(r"^[IVX]+\.\s+[A-Z\u0104\u0106\u0118\u0141\u0143\u00d3\u015a\u0179\u017b]", re.I)
OWMR_SECTION_RE = re.compile(
    r"^(OG\u00d3LNE WPROWADZENIE|DO MSZA\u0141U RZYMSKIEGO|WST\u0118P|\u015aWIADECTWO|WIERNO\u015a\u0106|DOSTOSOWANIE|ROZDZIA\u0141|"
    r"WEJ\u015aCIE|LITURGIA|PREFACJA|KANON|KOMUNIA|ZAKO\u0143CZENIE|"
    r"WSPOMNIENIE|DO MSZA\u0141U|CZYLI KANON)",
    re.I,
)
LATIN_PHRASE = re.compile(
    r"\b(Conf\u00edteor|Miser\u00e9re|K\u00fdrie|Sursum corda|Sanctus|Agnus Dei|"
    r"Per \u00f3mnia|In n\u00f3mine|Gr\u00e1tia|D\u00f3minus vob\u00edscum|"
    r"Et cum sp\u00edritu tuo|Populus respondet|Sacerdos)\b",
    re.I,
)
MARKER_SPLIT = re.compile(
    r"(?<=[^\s])\s+(?=(?:GC|1K|2K)\s)|(?<=[^\s])\s+(?=(?:sk?ada|robi|roz?o?ywszy|pochyla)\s)",
    re.I,
)
OWMR_CHAPTER_TITLE_RE = re.compile(
    r"^(ROZDZIA\u0141|ZNACZENIE|KONCELEBRACJA|STRUKTURA|OBOWI\u0104ZKI|PRZYGOTOWANIE|"
    r"OKRE\u015aLENIE|SPOS\u00d3B|MODLITWA EUCHARYSTYCZNA|KOMUNIA|ZAKO\u0143CZENIE|"
    r"Wyznanie wiary|Modlitwa powszechna|Obrz\u0119d Komunii|Spos\u00f3b wypowiadania)",
    re.I,
)
OWMR_CHAPTER_BOUNDARY_RE = re.compile(r"^ROZDZIA\u0141\s+[IVX]+", re.I)
OWMR_ROMAN = {
    "i": "I",
    "ii": "II",
    "iii": "III",
    "iv": "IV",
    "v": "V",
    "vi": "VI",
    "vii": "VII",
    "viii": "VIII",
}
ORDO_RUBRIC_SPLIT = re.compile(
    r"(?<=[^\s])\s+(?=(?:GC|1K|2K)\s)|"
    r"(?<=[^\s])\s+(?=(?:sk\u0142ada|robi|roz\u0142o\u017cywszy|pochyla|Nast\u0119pnie)\s)",
    re.I,
)
MSZA_BEZ_LUDU_ID = "05-ordo-missae/06-msza-bez-ludu"
DECEASED_SECTION = "11-msze-za-zmarlych"
CHURCHES_HEADING_RE = re.compile(r"MSZE DLA NIEKT\u00d3RYCH KO\u015aCI.{2,4}W", re.I)
INLINE_FN_TAIL = re.compile(
    r"(\d+)\s+(\d+)\.\s+(Por\.|Sesja|Tam\u017ce|Opuszczono|Konst\.|Dekret|Am )",
    re.I,
)
INLINE_FN_MID = re.compile(
    r"(\s)(\d+)\.\s+(Por\.|Konst\.|Sesja|Dekret|Am |Opuszczono)",
    re.I,
)
FRONT_TITLE_SPLIT = re.compile(
    r"(?=\bMSZA\u0141 RZYMSKI\b|\bWYDANIE PIERWSZE\b|\bISBN\b|\bW tekstach Msza\u0142u\b|"
    r"\bCopyright\b|\bJ\u00d3ZEF KARDYNA\u0141\b|\bN\. \d)",
)
DIALOG_CONT_RE = re.compile(
    r"^[A-Za-z\u0104\u0106\u0118\u0141\u0143\u00d3\u015a\u0179\u017b\u0105\u0107\u0119\u0142\u0144\u00f3\u015b\u017a\u017c\- ]+$"
)
SYLLABLE_LINE_RE = re.compile(r"[\- ]{2,}|[a-z]\-[a-z]", re.I)


def is_front_matter(section_id: str) -> bool:
    return section_id.startswith("00-wstep")


def is_owmr(section_id: str) -> bool:
    return section_id.startswith("01-owmr")


def owmr_chapter_marker(section_id: str) -> str | None:
    match = re.search(r"rozdzial-([iv]+)$", section_id)
    if not match:
        return None
    return f"ROZDZIA\u0141 {OWMR_ROMAN[match.group(1)]}"


def trim_owmr_chapter(lines: list[str], section_id: str) -> list[str]:
    """Keep only lines belonging to the chapter named in section_id."""
    chapter = owmr_chapter_marker(section_id)
    if not chapter:
        return lines

    def is_target_chapter(line: str) -> bool:
        return line.strip().upper() == chapter

    start = 0
    for idx, line in enumerate(lines):
        if is_target_chapter(line):
            start = idx
            break

    end = len(lines)
    for idx in range(start + 1, len(lines)):
        upper = lines[idx].strip().upper()
        if OWMR_CHAPTER_BOUNDARY_RE.match(upper) and not is_target_chapter(lines[idx]):
            end = idx
            break
    return lines[start:end]


FN_INTRUSION_SPLIT = re.compile(
    r"(?<=[.;])\s+(?=(?:cja |menici|Instrukcja |AAS \d|sacram,|cam sacram|dlitwach|"
    r"Eucharisticum|Oecumenici|Uroczyste wyznanie|898;|304\.|302,|25\. Sermo|"
    r"Por\. ?w\. Kongr\.|risticum|sticum|Liturgicae|mensae ))",
    re.I,
)


def split_intruded_footnotes(line: str) -> tuple[str, list[str]]:
    """Split footnote fragments accidentally merged into body paragraphs."""
    parts = FN_INTRUSION_SPLIT.split(line)
    if len(parts) <= 1:
        return line, []
    body = parts[0].rstrip()
    notes = [part.strip() for part in parts[1:] if part.strip()]
    return body, notes


def peel_body_footnote_bleed(lines: list[str]) -> list[str]:
    """Move orphaned footnote fragments out of paragraph flow."""
    cleaned: list[str] = []
    pending_note: list[str] = []
    for line in lines:
        body, intruded = split_intruded_footnotes(line)
        if intruded:
            if body:
                cleaned.append(body)
            cleaned.extend(intruded)
            continue
        if is_footnote_bleed_fragment(line):
            pending_note.append(line)
            continue
        if pending_note:
            cleaned.extend(pending_note)
            pending_note = []
        cleaned.append(line)
    cleaned.extend(pending_note)
    return cleaned


def split_front_matter_blocks(lines: list[str]) -> list[str]:
    """Split merged title-page lines from PDF extraction."""
    expanded: list[str] = []
    for line in lines:
        if len(line) > 200 and "MSZA\u0141 RZYMSKI" in line.upper():
            parts = FRONT_TITLE_SPLIT.split(line)
            for part in parts:
                part = part.strip()
                if part:
                    expanded.append(part)
            continue
        expanded.append(line)
    return expanded


def defer_footnotes_to_end(lines: list[str]) -> list[str]:
    """Pull footnote lines out of the stream; re-append after body (OWMR/front matter)."""
    body: list[str] = []
    notes: list[str] = []
    for line in lines:
        if is_footnote_line(line):
            notes.append(line)
        else:
            body.append(line)
    return body + notes


def preprocess_lines(lines: list[str], *, section_id: str) -> list[str]:
    """Section-specific line normalization before markdown formatting."""
    lines = [fix_line_spacing(line) for line in lines if line.strip()]

    if is_owmr(section_id) or is_front_matter(section_id):
        lines = join_numbered_paragraphs(lines)

    if is_owmr(section_id):
        lines = split_merged_owmr_paragraphs(lines)

    if is_owmr(section_id) or is_front_matter(section_id):
        lines = peel_body_footnote_bleed(lines)
        lines = defer_footnotes_to_end(lines)

    if is_front_matter(section_id):
        lines = split_front_matter_blocks(lines)
        deduped: list[str] = []
        seen_title = False
        seen_title_block = False
        for line in lines:
            upper = line.upper().strip()
            if upper in {"MSZA\u0141 RZYMSKI", "DLA", "DIECEZJI POLSKICH"}:
                if seen_title_block:
                    continue
                if upper == "DIECEZJI POLSKICH":
                    seen_title_block = True
            if "MSZA\u0141 RZYMSKI DLA DIECEZJI POLSKICH" in upper:
                if seen_title:
                    continue
                seen_title = True
            deduped.append(line)
        lines = deduped

    if is_front_matter(section_id):
        joined = "\n".join(lines)
        joined = re.sub(
            r"do zreformowania\s+nn\.;[^\n]{0,200}?wania Msza\u0142u rzymskiego niema\u0142o",
            "do zreformowania Msza\u0142u rzymskiego niema\u0142o",
            joined,
        )
        joined = joined.replace("homilia 11 11,", "homilia 11,")
        joined = re.sub(r'Pisma ?w\."13 13,', 'Pisma ?w."13,', joined)
        lines = joined.split("\n")

    return lines


def extract_inline_footnote_tail(text: str) -> tuple[str, str | None]:
    """Pull trailing or mid-paragraph footnote content from a merged paragraph."""
    match = INLINE_FN_TAIL.search(text)
    if match:
        body = text[: match.start()].rstrip()
        note = text[match.start(2) :].strip()
        return body, note
    match = INLINE_FN_MID.search(text)
    if match:
        body = text[: match.start()].rstrip()
        note = text[match.start(2) :].strip()
        return body, note
    return text, None


def merge_footnotes(notes: list[str]) -> list[str]:
    """Combine continuation lines and deduplicate by footnote number."""
    merged: list[str] = []
    for note in notes:
        note = note.strip()
        if not note:
            continue
        num_match = re.match(r"^(\d+)\.", note)
        if num_match and merged:
            num = num_match.group(1)
            prev_match = re.match(r"^(\d+)\.", merged[-1])
            if prev_match and prev_match.group(1) == num:
                merged[-1] = f"{merged[-1]} {note[len(num_match.group(0)):].strip()}"
                continue
        if re.match(r"^\d+\.", note) or not merged:
            merged.append(note)
        else:
            merged[-1] = f"{merged[-1]} {note}"

    def key(note: str) -> tuple[int, str]:
        m = re.match(r"^(\d+)", note)
        return (int(m.group(1)) if m else 999, note)

    return sorted(merged, key=key)


def merge_antiphon_dialog(output: list[str]) -> list[str]:
    """Join **K.** (O. lines split from responsorial antiphons."""
    merged: list[str] = []
    idx = 0
    while idx < len(output):
        line = output[idx]
        if re.match(r"^\*\*K\.\*\* \(O\.\s*$", line) and idx + 1 < len(output):
            parts = [line.replace("**K.** ", "").strip()]
            idx += 1
            while idx < len(output):
                nxt = output[idx]
                if nxt.startswith("**W.**") or nxt.startswith("#") or nxt.startswith(">"):
                    break
                parts.append(nxt.strip())
                idx += 1
                if "(O. P." in nxt or nxt.rstrip().endswith(")"):
                    break
            merged.append(f"**K.** {' '.join(parts)}")
            continue
        merged.append(line)
        idx += 1
    return merged


def dedupe_consecutive_headings(output: list[str]) -> list[str]:
    """Remove repeated running-header ## lines from PDF page breaks."""
    result: list[str] = []
    last_heading: str | None = None
    for line in output:
        if line.startswith("## ") and line == last_heading:
            continue
        if line.startswith("## "):
            last_heading = line
        result.append(line)
    return result


def merge_dialog_continuations(output: list[str]) -> list[str]:
    """Join syllable-broken dialog lines and bare continuations after K./W."""
    merged: list[str] = []
    pending_prefix: str | None = None

    for line in output:
        if line.startswith("**K.**") or line.startswith("**W.**"):
            merged.append(line)
            pending_prefix = line[:6]
            continue

        if (
            pending_prefix
            and not line.startswith("#")
            and not line.startswith(">")
            and (
                SYLLABLE_LINE_RE.search(line)
                or DIALOG_CONT_RE.match(line)
                or (merged and merged[-1].rstrip().endswith("(O."))
            )
            and not format_dialog(line)
        ):
            merged[-1] = merged[-1] + " " + line.strip()
            continue

        pending_prefix = None
        merged.append(line)

    return merged


def expand_rubric_markers(line: str, *, in_ordo: bool) -> list[str]:
    if not in_ordo:
        return [line]
    line = re.sub(r"\b3 K\b", "1K", line)
    if not ORDO_RUBRIC_SPLIT.search(line) and not MARKER_SPLIT.search(line):
        return [line]
    parts = ORDO_RUBRIC_SPLIT.split(line)
    if len(parts) == 1:
        parts = MARKER_SPLIT.split(line)
    return [part.strip() for part in parts if part.strip()]


def is_mass_content(section_id: str) -> bool:
    return (
        section_id.startswith("04-msze-czasu")
        or section_id.startswith("06-sanctorum")
        or section_id.startswith("07-msze-wspolne")
        or section_id.startswith("08-msze-obrzedowe")
        or section_id.startswith("09-msze-okolicznosciowe")
        or section_id.startswith("10-msze-wotywne")
        or section_id.startswith("11-msze-za-zmarlych")
    )


def is_rubric_line(line: str, *, in_ordo: bool, in_owmr: bool) -> bool:
    if line.startswith(">"):
        return False
    if re.match(r"^\d+\.\s", line):
        return False
    if GC_MARKER.match(line) or ONE_K.match(line) or TWO_K.match(line):
        return True
    if line.startswith("(") and ")" in line and len(line) < 200:
        return True
    if any(line.startswith(starter) for starter in RUBRIC_STARTERS):
        return True
    if NUMBERED_RUBRIC.match(line) and in_ordo:
        return True
    if re.match(
        r"^(sk\u0142ada|robi|roz\u0142o\u017cywszy|pochyla|kl\u0119ka|ca\u0142uje|zwraca|podnosi)",
        line,
        re.I,
    ):
        return in_ordo
    if in_owmr and re.match(r"^(Por\.|Zob\.|Patrz )", line, re.I):
        return True
    return False


def split_combined_dialog(line: str) -> list[str]:
    if re.match(r"^(\*\*K\.\*\*|\*\*W\.\*\*|K\.|W\.)", line):
        body = line
        if re.search(r"\sW\.\s*", body):
            k_part, w_part = re.split(r"\sW\.\s*", body, maxsplit=1)
            results = [k_part.strip()]
            if w_part.strip():
                if w_part.strip().startswith("**"):
                    results.append(w_part.strip())
                else:
                    results.append(f"**W.** {w_part.strip()}")
            return results
        return [line]
    if re.search(r"\sW\.\s*", line) and not line.startswith("W."):
        parts = re.split(r"\sW\.\s*", line, maxsplit=1)
        results = []
        before = parts[0].strip()
        if before.strip():
            if before.startswith("K.") or re.search(r"\bK\.\s", before):
                results.append(before)
            else:
                results.append(f"K. {before}")
        if len(parts) > 1 and parts[1].strip():
            results.append(f"W. {parts[1].strip()}")
        return results if results else [line]
    return [line]


def format_dialog(line: str, *, section_id: str = "") -> str | None:
    for pattern, prefix in DIALOG_PATTERNS:
        match = pattern.match(line)
        if match:
            text = match.group(1).strip()
            if section_id == MSZA_BEZ_LUDU_ID and prefix == "**Ministrant.**":
                prefix = "**W.**"
            if text:
                return f"{prefix} {text}"
            return None
    if re.match(
        r"^(Amen\.|Et cum spiritu tuo\.|Kyrie.*|Pan z wami\.|W imi\u0119 Ojca)",
        line,
        re.I,
    ):
        return f"**W.** {line}"
    return None


def is_latin_line(line: str) -> bool:
    if PL_CHARS.search(line):
        return False
    if LATIN_PHRASE.search(line):
        return True
    if LATIN_HINT.search(line) and len(re.findall(r"[A-Za-z\u00c0-\u024f]+", line)) >= 3:
        return True
    return False


def title_case_mass_part(label: str) -> str:
    return MASS_PARTS.get(label.upper(), label.title())


def is_major_heading(line: str, section_id: str) -> bool:
    if FALSE_HEADING_RE.match(line):
        return False
    if is_front_matter(section_id):
        upper = line.upper().strip()
        front_exact = {
            "D E K R E T",
            "SACRA CONGREGATIO PRO CULTU DIVINO",
            "P O L O N I A E",
            "DECRETUM",
            "DE EDITIONE TYPICA ALTERA",
            "KONSTYTUCJA APOSTOLSKA",
        }
        if upper in front_exact:
            return True
        if line == "Konstytucja apostolska Paw\u0142a VI":
            return True
        return False
    if PREFACE_NUM.match(line) or (PREFACE_TITLE.match(line) and is_all_caps(line)):
        return True
    if PREFACE_RUBRIC.match(line):
        return False
    if line.upper() in MASS_PARTS:
        return False
    if SECTION_HEADING_RE.match(line) and is_all_caps(line):
        return True
    if MASS_TITLE_RE.match(line) and (is_all_caps(line) or re.match(r"^\d+\s", line)):
        return True
    if OWMR_SECTION_RE.match(line) and is_all_caps(line):
        return True
    return False


def is_sub_heading(line: str, section_id: str) -> bool:
    upper = line.upper()
    if upper in MASS_PARTS:
        return True
    if OWMR_SUBSECTION_RE.match(line):
        return True
    if section_id.startswith("01-owmr") and upper in {
        "KOLEKTA", "MODLITWA EUCHARYSTYCZNA", "EWANGELIA", "PREFACJA",
    }:
        return True
    return False


def heading_level(line: str, section_id: str) -> str:
    upper = line.upper()
    if upper in MASS_PARTS and is_mass_content(section_id):
        return "###"
    if OWMR_SUBSECTION_RE.match(line):
        return "###"
    if section_id.startswith("01-owmr") and upper in MASS_PARTS:
        return "###"
    if MASS_TITLE_RE.match(line):
        return "##"
    return "##"


def format_lines(
    lines: list[str],
    *,
    section_id: str,
    is_latin_doc: bool,
    is_sung_prefaces: bool,
) -> list[str]:
    lines = preprocess_lines(lines, section_id=section_id)
    output: list[str] = []
    in_ordo = section_id.startswith("05-ordo") or section_id.startswith("14-lacina")
    in_owmr = is_owmr(section_id)
    in_front = is_front_matter(section_id)
    enable_latin_blocks = in_ordo and not is_latin_doc
    rubric_buffer: list[str] = []
    latin_buffer: list[str] = []
    body_buffer: list[str] = []
    footnote_buffer: list[str] = []
    last_body_ends_sentence = True

    def flush_body(*, as_paragraph: bool = True, force_paragraph: bool = False) -> None:
        nonlocal body_buffer, last_body_ends_sentence
        if not body_buffer:
            return
        use_paragraph = (
            as_paragraph
            and not is_sung_prefaces
            and (force_paragraph or len(body_buffer) > 1)
        )
        if use_paragraph:
            text = ensure_footnote_periods(
                convert_body_footnote_refs(" ".join(body_buffer))
            )
            output.append(text)
            last_body_ends_sentence = bool(re.search(r"[.!?\u2026\"'\)]$", text))
        else:
            converted = [convert_body_footnote_refs(line) for line in body_buffer]
            output.extend(converted)
            if body_buffer:
                last_body_ends_sentence = bool(
                    re.search(r"[.!?\u2026\"'\)]$", converted[-1])
                )
        output.append("")
        body_buffer = []

    def flush_rubric() -> None:
        nonlocal rubric_buffer
        if rubric_buffer:
            output.append(f"> {' '.join(rubric_buffer)}")
            output.append("")
            rubric_buffer = []

    def flush_latin() -> None:
        nonlocal latin_buffer
        if latin_buffer and enable_latin_blocks:
            output.append(f"### {LATIN_HEADING}")
            output.extend(latin_buffer)
            output.append("")
            latin_buffer = []
        elif latin_buffer:
            body_buffer.extend(latin_buffer)
            latin_buffer = []

    def flush_footnotes() -> None:
        nonlocal footnote_buffer
        if footnote_buffer:
            output.append("### Przypisy")
            output.append("")
            for note in merge_footnotes(footnote_buffer):
                output.append(format_footnote_definition(note))
            output.append("")
            footnote_buffer = []

    def add_footnote(note: str) -> None:
        note = note.strip()
        if note and note not in footnote_buffer:
            footnote_buffer.append(note)

    for raw_line in lines:
        expanded = expand_rubric_markers(raw_line.strip(), in_ordo=section_id.startswith("05-ordo"))
        for chunk in expanded:
            for line in split_combined_dialog(chunk):
                if not line:
                    flush_body()
                    flush_latin()
                    flush_rubric()
                    continue

                if is_footnote_line(line) and (in_owmr or in_front):
                    flush_body()
                    flush_latin()
                    flush_rubric()
                    add_footnote(line)
                    continue

                upper = line.upper()
                if upper in MASS_PARTS:
                    flush_body(as_paragraph=not is_sung_prefaces)
                    flush_latin()
                    flush_rubric()
                    level = heading_level(line, section_id)
                    output.append(f"{level} {title_case_mass_part(upper)}")
                    output.append("")
                    continue

                if is_sub_heading(line, section_id) and upper not in MASS_PARTS:
                    flush_body()
                    flush_latin()
                    flush_rubric()
                    output.append(convert_body_footnote_refs(f"### {line}"))
                    output.append("")
                    continue

                if in_owmr:
                    chapter_marker = owmr_chapter_marker(section_id)
                    stripped_upper = line.strip().upper()
                    if chapter_marker and stripped_upper == chapter_marker:
                        continue
                    if section_id == "01-owmr/01-wstep" and stripped_upper in {
                        "OG\u00d3LNE WPROWADZENIE DO MSZA\u0141U RZYMSKIEGO",
                        "WST\u0118P",
                    }:
                        continue
                    if chapter_marker and stripped_upper.startswith(chapter_marker + " "):
                        from post_patch import _normalize_owmr_h2_lines, _owmr_chapter_roman

                        flush_body(force_paragraph=True)
                        flush_latin()
                        flush_rubric()
                        for heading_line in _normalize_owmr_h2_lines(
                            line.strip()[len(chapter_marker) :].strip(),
                            section_id=section_id,
                            chapter_roman=_owmr_chapter_roman(section_id),
                        ) or []:
                            if heading_line:
                                output.append(heading_line)
                        output.append("")
                        continue

                if in_owmr and OWMR_CHAPTER_TITLE_RE.match(line) and not line.startswith("ROZDZIA\u0141"):
                    flush_body(force_paragraph=True)
                    flush_latin()
                    flush_rubric()
                    output.append(f"## {line}")
                    output.append("")
                    continue

                if PREFACE_RUBRIC.match(line):
                    flush_body(as_paragraph=not is_sung_prefaces)
                    flush_latin()
                    flush_rubric()
                    output.append(f"> {line}")
                    output.append("")
                    continue

                if PREFACE_NUM.match(line) or (PREFACE_TITLE.match(line) and is_all_caps(line)):
                    flush_body()
                    flush_latin()
                    flush_rubric()
                    output.append(f"## {line}")
                    output.append("")
                    continue

                if is_major_heading(line, section_id):
                    flush_body(force_paragraph=True)
                    flush_latin()
                    flush_rubric()
                    level = heading_level(line, section_id)
                    output.append(convert_body_footnote_refs(f"{level} {line}"))
                    output.append("")
                    continue

                dialog = format_dialog(line, section_id=section_id)
                if dialog:
                    flush_body(as_paragraph=False)
                    flush_latin()
                    flush_rubric()
                    output.append(dialog)
                    continue

                if is_rubric_line(line, in_ordo=in_ordo, in_owmr=in_owmr) and last_body_ends_sentence:
                    flush_body(as_paragraph=not is_sung_prefaces)
                    flush_latin()
                    rubric_buffer.append(line)
                    continue

                if enable_latin_blocks and is_latin_line(line):
                    flush_body(as_paragraph=False)
                    flush_rubric()
                    latin_buffer.append(line)
                    continue

                flush_latin()
                flush_rubric()

                if is_sung_prefaces:
                    output.append(convert_body_footnote_refs(line))
                elif in_front:
                    flush_body(force_paragraph=True)
                    body, tail = extract_inline_footnote_tail(line)
                    if tail:
                        add_footnote(tail)
                    if body:
                        body_buffer = [body]
                        flush_body(force_paragraph=True)
                elif re.match(r"^\d+\.\s", line) and (in_owmr or in_front):
                    flush_body(force_paragraph=True)
                    body, tail = extract_inline_footnote_tail(line)
                    if tail:
                        add_footnote(tail)
                    if body:
                        body_buffer = [body]
                elif re.match(r"^\d+\.?$", line) and body_buffer:
                    body_buffer[-1] = body_buffer[-1] + " " + line
                else:
                    body, tail = extract_inline_footnote_tail(line)
                    if tail:
                        flush_body(as_paragraph=not is_sung_prefaces)
                        add_footnote(tail)
                        if body:
                            body_buffer.append(body)
                    else:
                        body_buffer.append(line)

    flush_body(as_paragraph=not is_sung_prefaces)
    flush_latin()
    flush_rubric()
    flush_footnotes()

    cleaned: list[str] = []
    for item in output:
        if item == "" and cleaned and cleaned[-1] == "":
            continue
        cleaned.append(item)
    while cleaned and cleaned[-1] == "":
        cleaned.pop()

    if in_ordo or is_mass_content(section_id):
        cleaned = merge_dialog_continuations(cleaned)
        cleaned = merge_antiphon_dialog(cleaned)

    if in_ordo:
        cleaned = polish_ordo_dialog_lines(cleaned)

    cleaned = dedupe_consecutive_headings(cleaned)

    if section_id.startswith(DECEASED_SECTION):
        cleaned = clean_deceased_output(cleaned)

    if in_owmr:
        from post_patch import fix_owmr_redundant_headings

        cleaned, _ = fix_owmr_redundant_headings(cleaned, section_id=section_id)

    if (
        is_owmr(section_id)
        or section_id.startswith("02-normy-roku-liturgicznego")
        or section_id.startswith("03-kalendarz-diecezji-polskich")
    ):
        from post_patch import fix_heading_hierarchy, fix_movabl_feasts_table_text

        body_text = "\n".join(cleaned)
        fixed_body, _ = fix_heading_hierarchy(
            body_text, rel=f"{section_id}.md"
        )
        if section_id.startswith("03-kalendarz-diecezji-polskich"):
            fixed_body, _ = fix_movabl_feasts_table_text(fixed_body)
        cleaned = fixed_body.rstrip("\n").splitlines()

    if is_mass_content(section_id) or section_id.startswith("05-ordo") or section_id.startswith("13-dodatek"):
        from post_patch import merge_split_heading_lines

        cleaned, _ = merge_split_heading_lines(cleaned)

    return cleaned


def build_frontmatter(spec: dict) -> str:
    meta = {
        "id": spec["id"],
        "title": spec["title"],
        "missal_pages": spec.get("missal_pages", []),
        "pdf_pages": spec.get("pdf_pages", []),
        "languages": spec.get("languages", ["pl"]),
        "section": spec.get("section", ""),
    }
    if spec.get("note"):
        meta["note"] = spec["note"]
    dumped = yaml.safe_dump(meta, allow_unicode=True, sort_keys=False).strip()
    return f"---\n{dumped}\n---"


def clean_deceased_output(output: list[str]) -> list[str]:
    """Fix OCR artifacts and insert missing headings in Msze za zmar?ych."""
    cleaned: list[str] = []
    for line in output:
        line = line.replace("potrzebne. x 2.", "potrzebne.")
        line = FOOTNOTE_REF_INLINE.sub("", line)
        line = re.sub(r"\s+(\d{3})\"\s*", r" ", line)
        line = re.sub(r"\s+Msze (pogrzebowe|za zmar\u0142ych)\s+\d+\"\s*", " ", line)
        if CHURCHES_HEADING_RE.search(line) and not line.startswith("#"):
            before, after = CHURCHES_HEADING_RE.split(line, maxsplit=1)
            if before.strip():
                cleaned.append(before.strip())
                cleaned.append("")
            cleaned.append("## MSZE DLA NIEKT\u00d3RYCH KO\u015aCI\u00d3\u0141\u00d3W")
            cleaned.append("")
            rest = after.strip()
            if rest:
                cleaned.append(rest)
            continue
        cleaned.append(line)
    return cleaned


def format_section(spec: dict, page_map: dict[int, dict]) -> str:
    lines: list[str] = []
    for page_num in spec["page_numbers"]:
        page = page_map.get(page_num)
        if page:
            lines.extend(page["lines"])

    if is_owmr(spec["id"]) and owmr_chapter_marker(spec["id"]):
        lines = trim_owmr_chapter(lines, spec["id"])

    is_latin = spec["id"].startswith("14-lacina")
    is_sung = spec["id"] == "05-ordo-missae/03-prefacje-spiewane"
    body = format_lines(
        lines,
        section_id=spec["id"],
        is_latin_doc=is_latin,
        is_sung_prefaces=is_sung,
    )

    parts = [build_frontmatter(spec), ""]
    parts.append(f"# {spec['title']}")
    parts.append("")
    if is_sung:
        parts.extend(
            [
                "> **Uwaga:** Poni\u017cej prefacje zachowuj\u0105 podzia\u0142 sylabowy z druku msza\u0142u (1986).",
                "",
            ]
        )
    parts.extend(body)
    while parts and parts[-1] == "":
        parts.pop()
    text = "\n".join(parts) + "\n"
    text, _ = normalize_markdown_spacing(text)
    return text


def format_all() -> list[Path]:
    pages = load_pages()
    page_map = {page["pdf_page"]: page for page in pages}
    segments = load_json(SEGMENTS_JSON)

    written: list[Path] = []
    for spec in segments:
        markdown = format_section(spec, page_map)
        out_path = ROOT / spec["path"]
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(markdown, encoding="utf-8")
        written.append(out_path)
    return written


def main() -> None:
    paths = format_all()
    print(f"Formatted {len(paths)} markdown files under {CONTENT}")


if __name__ == "__main__":
    main()
