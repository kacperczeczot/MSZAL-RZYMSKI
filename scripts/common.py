# -*- coding: utf-8 -*-
"""Shared utilities for the Mszal 1986 extraction pipeline."""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_RAW = ROOT / "data" / "raw"
CONTENT = ROOT / "docs" / "content"
SPIS_PATH = ROOT / "docs" / "spis-tresci.md"
PDF_PATH = DATA_RAW / "Msza\u0142-rzymski-dla-diecezji-polskich-1986.pdf"
PAGES_JSONL = DATA_RAW / "pages.jsonl"
SEGMENTS_JSON = DATA_RAW / "segments.json"

MISSAL_PATTERNS = (
    ("bracket", re.compile(r"^\[\d+\]$")),
    ("star", re.compile(r"^(\d+)\*$")),
    ("prime", re.compile(r"^(\d+)'$")),
    ("double_prime", re.compile(r'^(\d+)"$')),
    ("plain", re.compile(r"^(\d+)$")),
)

PL_CHARS = re.compile(r"[\u0105\u0107\u0119\u0142\u0144\u00f3\u015b\u017a\u017c]", re.I)
SEPARATOR_RE = re.compile(r"^_{5,}$")

HEADER_FOOTER_RES = [
    re.compile(r"^Og\u00f3lne wprowadzenie do Msza\u0142u rzymskiego$", re.I),
    re.compile(r"^Og\u00f3lne normy roku liturgicznego i kalendarza$", re.I),
    re.compile(r"^KALENDARZ DIECEZJI POLSKICH$", re.I),
    re.compile(r"^Rok liturgiczny$", re.I),
    re.compile(r"^Liturgia eucharystyczna$", re.I),
    re.compile(r"^Obrz\u0119dy Mszy \u015bwi\u0119tej z ludem$", re.I),
    re.compile(r"^Obrz\u0119dy Mszy \u015bwi\u0119tej bez ludu$", re.I),
    re.compile(r"^Prefacje czytane$", re.I),
    re.compile(r"^Prefacje \u015bpiewane$", re.I),
    re.compile(r"^Msze i modlitwy w r\u00f3\u017cnych potrzebach$", re.I),
    re.compile(r"^Ordo Missae cum populo$", re.I),
    re.compile(r"^Ordo Missae sine populo$", re.I),
    re.compile(r"^Made by \u0141ukasz Kici\u0144ski$", re.I),
    re.compile(r"^http://chomikuj\.pl/lyturg$", re.I),
    re.compile(r"^Okres (Adwentu|Narodzenia Pa\u0144skiego|Wielkiego Postu|Wielkanocny|Zwyk\u0142y)$", re.I),
    re.compile(r"^Oktawa Wielkanocy$", re.I),
    re.compile(r"^Wigilia Paschalna$", re.I),
    re.compile(r"^Po Objawieniu Pa\u0144skim$", re.I),
    re.compile(r"^Dni po Popielcu$", re.I),
    re.compile(r"^\u015broda Popielcowa$", re.I),
    re.compile(r"^Chrzest Pa\u0144ski$", re.I),
    re.compile(r"^Objawienie Pa\u0144skie$", re.I),
    re.compile(r"^Zes\u0142anie Ducha \u015awi\u0119tego$", re.I),
    re.compile(r"^Drugi tydzie\u0144$", re.I),
    re.compile(r"^Msze na niedziele i dni powszednie$", re.I),
    re.compile(r"^Na okresy roku ko\u015bcielnego$", re.I),
    re.compile(r"^W liturgicznych dniach \u015awi\u0119tych$", re.I),
    re.compile(r"^Inne b\u0142ogos\u0142awie\u0144stwa$", re.I),
    re.compile(r"^Modlitwy nad ludem$", re.I),
    re.compile(r"^Uroczyste b\u0142ogos\u0142awie\u0144stwa$", re.I),
    re.compile(r"^Wst\u0119p$"),
    re.compile(r"^Obrz\u0119dy wst\u0119pne$"),
    re.compile(r"^Pierwsza Modlitwa eucharystyczna$", re.I),
    re.compile(r"^Druga Modlitwa eucharystyczna$", re.I),
    re.compile(r"^Trzecia Modlitwa eucharystyczna$", re.I),
    re.compile(r"^Czwarta Modlitwa eucharystyczna$", re.I),
    re.compile(r"^Pi\u0105ta Modlitwa eucharystyczna$", re.I),
    re.compile(r"^Konstytucja apostolska Paw\u0142a VI$", re.I),
    re.compile(r"^Struktura elementy i cz\u0119\u015bci Mszy \u015bwi\u0119tej$", re.I),
    re.compile(r"^Zadania i funkcje w czasie Mszy \u015bw\.?$", re.I),
    re.compile(r"^R\u00f3\u017cne formy odprawiania Mszy \u015bwi\u0119tej$", re.I),
    re.compile(r"^Urz\u0105dzenie i wystr\u00f3j ko\u015bcio\u0142a$", re.I),
    re.compile(r"^Rzeczy potrzebne do odprawiania Mszy \u015bwi\u0119tej$", re.I),
    re.compile(r"^Wyb\u00f3r Mszy i jej cz\u0119\u015bci$", re.I),
    re.compile(r"^Msze i modlitwy okoliczno\u015bciowe$", re.I),
    re.compile(r"^Przygotowanie dar\u00f3w$", re.I),
    re.compile(r"^Modlitwa eucharystyczna$", re.I),
]

MASS_PARTS = {
    "ANTYFONA NA WEJ\u015aCIE": "Antyfona na wej\u015bcie",
    "ANTYFONA WEJ\u015aCIOWA": "Antyfona na wej\u015bcie",
    "KOLEKTA": "Kolekta",
    "PIERWSZE CZYTANIE": "Pierwsze czytanie",
    "DRUGIE CZYTANIE": "Drugie czytanie",
    "PSALM": "Psalm",
    "PSALM RESPONSORYJNY": "Psalm responsoryjny",
    "AKLAMACJA": "Aklamacja",
    "EWANGELIA": "Ewangelia",
    "OR\u0118DZIE": "Or\u0119dzie",
    "OR\u0118DZIE WIELKANOCNE": "Or\u0119dzie wielkanocne",
    "MODLITWA NAD DARAMI": "Modlitwa nad darami",
    "PREFACJA": "Prefacja",
    "MODLITWA PO KOMUNII": "Modlitwa po Komunii",
    "ANTYFONA NA KOMUNI\u0118": "Antyfona na Komuni\u0119",
    "ANTYFONA KOMUNIJNA": "Antyfona na Komuni\u0119",
    "MODLITWA WIERNYCH": "Modlitwa wiernych",
    "MODLITWA POKUTNA": "Modlitwa pokutna",
    "MODLITWA UNIWERSALNA": "Modlitwa powszechna",
    "MODLITWA EUCHARYSTYCZNA": "Modlitwa eucharystyczna",
    "KOMUNIA \u015aWI\u0118TA": "Komunia \u015bwi\u0119ta",
    "PROCESJA": "Procesja",
    "B\u0141OGOS\u0141AWIENIE": "B\u0142ogos\u0142awienie",
}

RUBRIC_STARTERS = (
    "Kap\u0142an", "Gdy ", "Je\u017celi ", "Je\u015bli ", "Nast\u0119pnie ", "Potem ",
    "W tym ", "W czasie ", "Po ", "Przed ", "Podczas ", "Ministrant", "Diakon",
    "Lektor", "Lud ", "Wszyscy", "Mo\u017cna ", "Nale\u017cy ", "Odprawia si\u0119",
    "Odmawia si\u0119", "Nie odmawia si\u0119", "\u015apiewa si\u0119", "Recytuje si\u0119",
    "Wykonuje si\u0119", "U\u017cywa si\u0119", "Zaleca si\u0119", "Tam, gdzie",
    "Tego dnia", "Albo:", "Formularz", "W mszy", "W Mszy", "W OKRESIE", "W okresie",
    "W Wielkim", "W dniu", "W uroczysto\u015bci", "(je\u017celi", "(Je\u017celi", "(Wed\u0142ug",
    "Nast\u0119puj\u0105c\u0105", "Mo\u017cna j\u0105", "Kap\u0142an mo\u017ce", "Biskup", "Diakon mo\u017ce",
    "Po kr\u00f3tkim", "Dalej m\u00f3wi\u0105", "Kap\u0142an prosi", "Zamiast tej",
)

DIALOG_PATTERNS = [
    (re.compile(r"^K\.\s*(.*)$"), "**K.**"),
    (re.compile(r"^W\.\s*(.*)$"), "**W.**"),
    (re.compile(r"^Kap\u0142an:\s*(.*)$", re.I), "**K.**"),
    (re.compile(r"^Lud:\s*(.*)$", re.I), "**W.**"),
    (re.compile(r"^Wszyscy:\s*(.*)$", re.I), "**Wszyscy.**"),
    (re.compile(r"^Ministrant:\s*(.*)$", re.I), "**Ministrant.**"),
    (re.compile(r"^Ministrant odpowiada:\s*(.*)$", re.I), "**Ministrant.**"),
    (re.compile(r"^Populus respondet:\s*(.*)$", re.I), "**W.**"),
    (re.compile(r"^Sacerdos.*dicit:\s*(.*)$", re.I), "**K.**"),
]

LATIN_HINT = re.compile(
    r"[\u00e0-\u024f]|"
    r"\b(Pater|Conf\u00edteor|Miser\u00e9re|K\u00fdrie|Gloria|Sursum|Sanctus|Agnus|"
    r"Per|Amen|D\u00f3mine|Sp\u00edritus|F\u00edlii|Patris|Gr\u00e1tia|Populus|Sacerdos|"
    r"Misere\u00e1tur|Intro\u00edbo|Deo|\u00f3mnibus|vobis)\b",
    re.I,
)

MASS_TITLE_RE = re.compile(
    r"^("
    r"\d+\s+NIEDZIELA|\d+\s+TYDZIE\u0143|"
    r"NIEDZIELA|WTOREK|\u015aRODA|CZWARTEK|PI\u0104TEK|SOBOTA|PONIEDZIA\u0141EK|"
    r"\d+\s+(STYCZNIA|LUTEGO|MARCA|KWIETNIA|MAJA|CZERWCA|LIPIEC|LIPIEC|SIERPNIA|"
    r"WRZE\u015aNIA|PA\u0179DZIERNIKA|LISTOPADA|GRUDNIA)|"
    r"\u015aWI\u0118TO|UROCZYSTO\u015a\u0106|WSPOMNIENIE|"
    r"WIELKA SOBOTA|WIELKI CZWARTEK|WIELKI PI\u0104TEK|"
    r"NIEDZIELA PALMOWA|NIEDZIELA WIELKANOCNA|"
    r"NARODZENIE PA\u0143SKIE|CHRZEST PA\u0143SKI|"
    r"\u015aRODA POPIELCOWA|"
    r"MSZA |MODLITWA "
    r")",
    re.I,
)

SECTION_HEADING_RE = re.compile(
    r"^(ROZDZIA\u0141|OG\u00d3LNE WPROWADZENIE|OBRZ\u0118DY|MODLITWA EUCHARYSTYCZNA|"
    r"PIERWSZA MODLITWA|DRUGA MODLITWA|TRZECIA MODLITWA|"
    r"CZWARTA MODLITWA|PI\u0104TA MODLITWA|"
    r"MSZE WSP\u00d3LNE|MSZE OKOLICZNO\u015aCIOWE|MSZE WOTYWNE|MSZE ZA ZMAR\u0141YCH|"
    r"DODATEK|SPIS TRE\u015aCI|ORDO MISSAE|RITUS|STYCZE\u0143|LUTY|MARZEC|KWIECIE\u0143|"
    r"MAJ|CZERWIEC|LIPIEC|SIERPIE\u0143|WRZESIE\u0143|PA\u0179DZIERNIK|LISTOPAD|GRUDZIE\u0143|"
    r"OKRES |WIELKI TYDZIE\u0143|OKRES WIELKANOCNY|OKRES ZWYK\u0141Y|"
    r"WSPOMNIENIE |WIELKA |"
    r"I\. |II\. |III\. |IV\. |V\. |VI\. )",
    re.I,
)

FOOTNOTE_START_RE = re.compile(
    r"^\d+\.?\s+(Por\.|Sesja|KL |KL nr|DK |\u015aw\.|Por |Por\.|Enc\.|Instr\.|Doctr\.|Rytua\u0142|"
    r"Tam\u017ce|Opuszczono|Konst\.|Dekret|Am |Deklaracja|Liturgicae|mensae )",
    re.I,
)

FOOTNOTE_BLEED_RE = re.compile(
    r"^(cja |menici|sacram|Instrukcja |Por\.|AAS |Eucharisticum|risticum|Oecumenici|"
    r"sticum|dlitwach|cam sacram|Deklaracja|Liturgicae|mensae |tam\u017ce|Tam\u017ce|"
    r"Dyrektorium|Kultu Bo\u017cego|Actio pastoralis|z Msz\u0105|wydanie wzorcowe|"
    r"Missae,|Missale |Ordo cantus|Rytua\u0142 rzymski|KPK kan\.|nr \d|cap\. \d)",
    re.I,
)

FOOTNOTE_CONT_RE = re.compile(
    r"^(AAS |\(19|\(20|\d+ wrze\u015bnia|\d+ maja|\d+ czerwca|\d+ pa\u017adziernika|"
    r"Eucharisticum|wyznanie wiary|Instr\.|Enc\.|nr \d|cap\. \d|wydanie wzorcowe|"
    r"mysteria,|Resurrectionis,|Dyrektorium|Kultu Bo\u017cego|Actio pastoralis|z Msz\u0105)",
    re.I,
)

HYPHEN_JOIN = re.compile(r"([a-z\u0105\u0107\u0119\u0142\u0144\u00f3\u015b\u017a\u017c])-\s*$", re.I)
LOWER_UPPER_GAP = re.compile(
    r"([a-z\u0105\u0107\u0119\u0142\u0144\u00f3\u015b\u017a\u017c])([A-Z\u0104\u0106\u0118\u0141\u0143\u00d3\u015a\u0179\u017b])"
)
LETTER_DIGIT_GAP = re.compile(
    r"([a-zA-Z\u0105\u0107\u0119\u0142\u0144\u00f3\u015b\u017a\u017c\u0104\u0106\u0118\u0141\u0143\u00d3\u015a\u0179\u017b])(\d)"
)
DIGIT_LETTER_GAP = re.compile(
    r"(\d)([a-zA-Z\u0105\u0107\u0119\u0142\u0144\u00f3\u015b\u017a\u017c\u0104\u0106\u0118\u0141\u0143\u00d3\u015a\u0179\u017b])"
)
PERIOD_GAP = re.compile(r"\.([A-Za-z\u0105\u0107\u0119\u0142\u0144\u00f3\u015b\u017a\u017c\u0104\u0106\u0118\u0141\u0143\u00d3\u015a\u0179\u017b])")
INLINE_FN_DUP = re.compile(
    r"([a-z\u0105\u0107\u0119\u0142\u0144\u00f3\u015b\u017a\u017c.,;\"\u00bb])\s*(\d+)\s+\2\.\s+",
    re.I,
)
NUMBER_ONLY = re.compile(r"^\d+\.?\s*$")
NUMBERED_SECTION_RE = re.compile(r"^\d+\.\s")
OWMR_PARAGRAPH_BOUNDARY_RE = re.compile(
    r"(?<=[.;!?\u00bb\"\)])\s+(?=\d{1,3}\.\s+[A-Z\u0104\u0106\u0118\u0141\u0143\u00d3\u015a\u0179\u017b\"(])"
)
OWMR_INLINE_SUBSECTIONS = (
    "Czytania",
    "Modlitwy",
    "\u015apiewy",
    "Specjalne uprawnienia",
)
OWMR_INLINE_SUBSECTION_RE = re.compile(
    r"(?<=\.)\s+("
    + "|".join(re.escape(label) for label in OWMR_INLINE_SUBSECTIONS)
    + r")\s*$"
)
OWMR_CHAPTER_THEME_H2 = {
    "04-rozdzial-iii": "ZADANIA I FUNKCJE W CZASIE MSZY \u015aW.",
    "08-rozdzial-vii": "WYB\u00d3R MSZY I JEJ CZ\u0118\u015aCI",
}
SENTENCE_END_RE = re.compile(r"[.:;?!\u2026\"'\)]\s*$")
OWMR_HEADING_RE = re.compile(
    r"^(ROZDZIA\u0141|OG\u00d3LNE WPROWADZENIE|ZNACZENIE|KONCELEBRACJA|STRUKTURA|"
    r"OBOWI\u0104ZKI|PRZYGOTOWANIE|OKRE\u015aLENIE|SPOS\u00d3B|WST\u0118P|"
    r"MODLITWA EUCHARYSTYCZNA|KOMUNIA|ZAKO\u0143CZENIE|Wyznanie wiary)\b",
    re.I,
)
FOOTNOTE_MISSING_PERIOD = re.compile(
    r"(\[\^\d+\])\s+(?=[A-Z\u0104\u0106\u0118\u0141\u0143\u00d3\u015a\u0179\u017b])"
)
FN_ORPHAN_SPACE_COMMA = re.compile(
    r"(?<=[a-z\u0105\u0107\u0119\u0142\u0144\u00f3\u015b\u017a\u017c"
    r"A-Z\u0104\u0106\u0118\u0141\u0143\u00d3\u015a\u0179\u017b])\s+"
    r"(\d{1,2})\s*,(?=\s)",
)

FOOTNOTE_REF_INLINE = re.compile(r"\s+\d{2,3}[\"']?\s*$")

KNOWN_TYPOS = {
    "iosti\u0119": "Ofiar\u0119",
    "\u017cr\u00f3d\u0142a": "\u017ar\u00f3d\u0142a",
    "prawidle": "prawid\u0142o",
    "prawid\u0142o modlitwy": "prawid\u0142owo modlitwy",
    "ki obwie\u015bci\u0142": "i obwie\u015bci\u0142",
    "Trydenc- ki": "Trydencki",
    "Trydenc-": "Trydencki",
    "storalnej": "stora\u017cowej",
    "lidzi": "ludzi",
    "wytazem": "wyrazem",
    "Ressurectionis": "Resurrectionis",
    "8 cie to,": ",",
    "zreformo- nn.": "zreformowania.",
    "zreformo-": "zreformowania",
    "\u017awi\u0119ty": "\u015bwi\u0119ty",
    "\u017awi\u0119tego": "\u015bwi\u0119tego",
    "liczbe nale\u017cy": "liczb\u0119 nale\u017cy",
    "ministranten": "ministrantem",
    "Modlitwaeucharystyczna": "Modlitwa eucharystyczna",
    "cz\u0105stke": "cz\u0105stk\u0119",
    "zasn\u0119li": "zasn\u0119li",
    "przy\u015bjcie": "przyjd\u017acie",
    "staj\u0105 si\u0119 one w pewien spos\u00f3b staj\u0105 si\u0119 obecne": "staj\u0105 si\u0119 one w pewien spos\u00f3b obecne",
}


def is_all_caps(line: str) -> bool:
    """True when line is all-uppercase (Polish isupper() fails on \u00d3, \u0141, etc.)."""
    return line == line.upper()


FRONT_MATTER_HEADINGS = (
    "D E K R E T",
    "SACRA CONGREGATIO",
    "KONSTYTUCJA APOSTOLSKA",
    "DECRETUM",
    "DE EDITIONE TYPICA",
    "P O L O N I A E",
)


# Private-use glyphs from Pallottinum 1986 missal fonts.
MISSAL_CROSS_PUA = "\uf058"  # consecration / Trinitarian blessing sign -> dagger
MISSAL_RUBRIC_PUA = frozenset({"\uf070", "\uf075", "\uf0a9"})  # bishop / seasonal / variable rubrics

VERSE_BREAK_INLINE = re.compile(r" \* ")
ORPHAN_PRIEST_DIALOG = re.compile(
    r"^(Niech|B\u00f3g|Bo\u017ce|Radujecie|Jezus|Wszechmog\u0105cy|Panie|Duch|Mi\u0142osierny)\b",
    re.I,
)
W_AMEN_NO_PERIOD = re.compile(r"^(\*\*W\.\*\* Amen)$")


def normalize_missal_symbols(text: str) -> str:
    """Map missal font PUA glyphs to portable Unicode (preserve rubric markers)."""
    text = text.replace(MISSAL_CROSS_PUA, "\u2020")
    text = re.sub(
        r"\u2020(?=[A-Za-z\u0104\u0106\u0118\u0141\u0143\u00d3\u015a\u0179\u017b\u0105\u0107\u0119\u0142\u0144\u00f3\u015b\u017a\u017c])",
        "\u2020 ",
        text,
    )
    return text


def should_split_verse_breaks(line: str) -> bool:
    """True when inline ' * ' marks a printed line break in liturgical text."""
    if not line or line.startswith("#"):
        return False
    if line.startswith("**K.**") or line.startswith("**W.**") or line.startswith("> "):
        return True
    stripped = line.strip()
    if stripped.startswith("**"):
        return False
    return bool(ORPHAN_PRIEST_DIALOG.match(stripped))


def split_inline_verse_breaks(line: str) -> str:
    """Turn missal verse markers ' * ' into line breaks (asterisk kept at line start)."""
    line = normalize_missal_symbols(line)
    if " * " not in line or not should_split_verse_breaks(line):
        return line
    return VERSE_BREAK_INLINE.sub("\n* ", line)


def prefix_orphan_priest_dialog(line: str) -> str:
    """Add **K.** to priest blessing lines missing dialog prefix."""
    stripped = line.strip()
    if not stripped or stripped.startswith(("**", "#", ">", "-", "id:", "title:", "missal_", "pdf_", "languages:", "section:", "---")):
        return line
    if ORPHAN_PRIEST_DIALOG.match(stripped):
        return f"**K.** {stripped}"
    return line


def fix_w_amen_period(line: str) -> str:
    return W_AMEN_NO_PERIOD.sub(r"\1.", line)


def polish_ordo_dialog_lines(lines: list[str]) -> list[str]:
    """Normalize missal symbols, verse breaks, and K./W. dialog in Ordo output."""
    polished: list[str] = []
    for line in lines:
        line = prefix_orphan_priest_dialog(line)
        line = split_inline_verse_breaks(line)
        line = fix_w_amen_period(line)
        if "\n" in line:
            polished.extend(part for part in line.split("\n") if part.strip() or part == "")
        else:
            polished.append(line)
    return polished


def fix_line_spacing(line: str) -> str:
    """Repair missing spaces from PDF extraction (joined words, dates)."""
    protected: list[str] = []

    def shield(match: re.Match) -> str:
        protected.append(match.group(0))
        return f"\ufffc{len(protected) - 1}\ufffc"

    line = re.sub(r"\b(?:GC|1K|2K)\b", shield, line)
    line = PERIOD_GAP.sub(r". \1", line)
    line = LOWER_UPPER_GAP.sub(r"\1 \2", line)
    line = LETTER_DIGIT_GAP.sub(r"\1 \2", line)
    line = DIGIT_LETTER_GAP.sub(r"\1 \2", line)
    line = re.sub(r"\s{2,}", " ", line)
    for idx, value in enumerate(protected):
        line = line.replace(f"\ufffc{idx}\ufffc", value)
    for wrong, right in KNOWN_TYPOS.items():
        line = line.replace(wrong, right)
    line = re.sub(r"\(O\.\s*$", "(O. P.", line)
    line = re.sub(r"\*\*K\.\*\* \(O\.\s*$", "**K.** (O. P.", line)
    return normalize_missal_symbols(line.strip())


# Body-text footnote marker patterns (plain number -> [^n])
FN_AFTER_WORD_DOT = re.compile(
    r"(?<=[a-z\u0105\u0107\u0119\u0142\u0144\u00f3\u015b\u017a\u017c"
    r"A-Z\u0104\u0106\u0118\u0141\u0143\u00d3\u015a\u0179\u017b\"\u00bb'\)])\s*"
    r"(\d{1,2})\s*\.(?=\s|$|[,;])",
)
FN_AFTER_WORD_COMMA = re.compile(
    r"(?<=[a-z\u0105\u0107\u0119\u0142\u0144\u00f3\u015b\u017a\u017c"
    r"A-Z\u0104\u0106\u0118\u0141\u0143\u00d3\u015a\u0179\u017b])\s+"
    r"(\d{1,2})\s*,",
)
FN_DOUBLE_SPACE = re.compile(
    r"(?<=[a-z\u0105\u0107\u0119\u0142\u0144\u00f3\u015b\u017a\u017c])\s+"
    r"(\d{1,2})\s{2,}(?=[a-z\u0105\u0107\u0119\u0142\u0144\u00f3\u015b\u017a\u017c])",
)
FN_BEFORE_SHORT_WORD = re.compile(
    r"(?<=[a-z\u0105\u0107\u0119\u0142\u0144\u00f3\u015b\u017a\u017c])\s+"
    r"(\d{1,2})\s+(?=[a-z\u0105\u0107\u0119\u0142\u0144\u00f3\u015b\u017a\u017c]{1,4}\b)",
)
FN_DOUBLE_TRAILING = re.compile(
    r"(?<=[a-z\u0105\u0107\u0119\u0142\u0144\u00f3\u015b\u017a\u017c])\s+"
    r"(\d{1,2})\s+(\d{1,2})\s*\.(?=\s|$)",
)
FN_HEADING_TRAIL = re.compile(r"^(#{1,3}\s+.+?)\s+(\d{1,2})\s*\.?\s*$")
FN_QUOTED = re.compile(r'(["\u00bb\'\)\u201d])(\d{1,2})(?=[,.\s]|$)')
FN_QUOTED_SPACE = re.compile(r'(["\u00bb\'\)\u201d])\s+(\d{1,2})\s*([,\.])')
FN_ORPHAN_AFTER_PERIOD = re.compile(r"(?<=[.;])\s+(\d{1,2})\s+\.(?=\s)")
FN_BLOCKQUOTE_DEF = re.compile(r"^>\s*(\d+)\.\s+(.*)$")
FN_MD_DEF = re.compile(r"^\[\^(\d+)\]:\s*(.*)$")
FN_MD_REF = re.compile(r"\[\^(\d+)\](?!:)")
MERGED_FN_DEF_ON_LINE = re.compile(r"\[\^\d+\]:.*\[\^\d+\]:")
MERGED_FN_DEF_SPLIT = re.compile(r"(?<=\S)\s+(\[\^\d+\]:)")
PRZYPISY_HEADING_RE = re.compile(r"^#{1,3}\s+Przypisy", re.I)
INLINE_FN_BLOB_RE = re.compile(
    r"(?<!\[)(?<!\^)(\d+)\s+\1\.\s+(?:Por\.|KL\b|\u015aw\.)",
    re.I,
)
INLINE_FN_BLOB_PLAIN_RE = re.compile(
    r"(?:^|\s)(\d+)\.\s+(?:Por\.|KL\b|\u015aw\.)",
    re.I | re.M,
)
MONTH_WORD_RE = re.compile(
    r"^(stycznia|lutego|marca|kwietnia|maja|czerwca|lipca|sierpnia|"
    r"wrze\u015bnia|pa\u017adziernika|listopada|grudnia|ianuarii|aprilis|"
    r"martii|ap|anni)\b",
    re.I,
)
DATE_PREFIX_RE = re.compile(
    r"\b(dnia|die|dniu|roku|Tygodnia|aprili|martii|ianuarii)\s*$",
    re.I,
)

def _is_date_context(text: str, start: int, end: int) -> bool:
    before = text[max(0, start - 24):start]
    after = text[end:].lstrip()
    if DATE_PREFIX_RE.search(before):
        return True
    if MONTH_WORD_RE.match(after):
        return True
    return False


def _is_biblical_context(text: str, start: int, end: int) -> bool:
    before = text[max(0, start - 16):start]
    if re.search(
        r"\b(?:1\s+(?:Kor|J|Tes)|Mt|\u0141k|Mk|J|Ps|Dz|Kol|Hbr|Rdz|Jr|Jl|Est|Am|Wj|Jud|Obj|por\.)\s*$",
        before,
        re.I,
    ):
        return True
    return False


def _should_skip_fn_ref(text: str, start: int, end: int) -> bool:
    return _is_date_context(text, start, end) or _is_biblical_context(text, start, end)


def _sub_footnote_ref(match: re.Match, text: str, group: int = 1) -> str:
    start = match.start(group)
    end = match.end(group)
    if _should_skip_fn_ref(text, start, end):
        return match.group(0)
    return f"[^%s]" % match.group(group)


def _apply_fn_pattern(text: str, pattern: re.Pattern, group: int = 1) -> str:
    result: list[str] = []
    last_end = 0
    for match in pattern.finditer(text):
        replacement = _sub_footnote_ref(match, text, group)
        result.append(text[last_end : match.start()])
        if replacement == match.group(0):
            result.append(match.group(0))
        else:
            suffix = match.group(0)[match.end(group) - match.start() :]
            result.append(replacement + suffix)
        last_end = match.end()
    result.append(text[last_end:])
    return "".join(result)


def _convert_refs_in_text(text: str) -> str:
    """Convert inline plain-number footnote markers to [^n] within a text fragment."""
    text = INLINE_FN_DUP.sub(r"\1 ", text)
    text = FN_DOUBLE_TRAILING.sub(r"[^\2]", text)
    for pattern in (
        FN_ORPHAN_SPACE_COMMA,
        FN_AFTER_WORD_DOT,
        FN_AFTER_WORD_COMMA,
        FN_DOUBLE_SPACE,
        FN_BEFORE_SHORT_WORD,
        FN_ORPHAN_AFTER_PERIOD,
    ):
        text = _apply_fn_pattern(text, pattern)
    text = FN_QUOTED.sub(r"\1[^\2]", text)
    text = FN_QUOTED_SPACE.sub(r"\1[^\2]\3", text)
    return ensure_footnote_periods(text)


def convert_body_footnote_refs(text: str) -> str:
    """Convert plain footnote numbers in body text to Markdown [^n] references."""
    if not text or text.startswith(">") or text.startswith("**"):
        return text
    if FN_MD_DEF.match(text.strip()):
        return text

    if text.startswith("#"):
        match = FN_HEADING_TRAIL.match(text)
        if match:
            return f"{match.group(1)}[^{match.group(2)}]"
        return text

    prefix_match = re.match(r"^(\d+\.\s)", text)
    if prefix_match:
        prefix = prefix_match.group(1)
        return prefix + _convert_refs_in_text(text[len(prefix) :])

    return _convert_refs_in_text(text)


def format_footnote_definition(note: str) -> str:
    """Convert 'N. text' or '> N. text' to '[^N]: text'."""
    note = note.strip()
    if note.startswith(">"):
        note = note[2:].strip()
    match = re.match(r"^(\d+)\.\s*(.*)$", note, re.DOTALL)
    if match:
        body = match.group(2).strip()
        return f"[^{match.group(1)}]: {body}"
    return note


def split_merged_footnote_definition_line(line: str) -> list[str]:
    """Split one line containing multiple [^N]: definitions onto separate lines."""
    stripped = line.strip()
    if not FN_MD_DEF.match(stripped) or not MERGED_FN_DEF_ON_LINE.search(stripped):
        return [line.rstrip("\n")]
    parts = MERGED_FN_DEF_SPLIT.split(stripped)
    result = [parts[0]]
    for idx in range(1, len(parts), 2):
        marker = parts[idx]
        body = parts[idx + 1] if idx + 1 < len(parts) else ""
        result.append(marker + body)
    return result


def fix_merged_footnote_definitions_in_text(text: str) -> tuple[str, int]:
    """Split merged [^N]: definitions; return updated text and split count."""
    lines = text.splitlines()
    fixed: list[str] = []
    changes = 0
    for line in lines:
        split = split_merged_footnote_definition_line(line)
        if len(split) > 1:
            changes += len(split) - 1
        fixed.extend(split)
    return "\n".join(fixed) + ("\n" if text.endswith("\n") else ""), changes


def _footnote_sections(text: str) -> list[tuple[str, str]]:
    """Return (body, footnote_block) pairs for each Przypisy section in a file."""
    lines = text.splitlines()
    przypisy_idxs = [idx for idx, line in enumerate(lines) if PRZYPISY_HEADING_RE.match(line.strip())]
    if not przypisy_idxs:
        return [(text, "")]

    sections: list[tuple[str, str]] = []
    prev_content_end = 0
    for section_idx, przypisy_idx in enumerate(przypisy_idxs):
        body = "\n".join(lines[prev_content_end:przypisy_idx])
        fn_start = przypisy_idx + 1
        while fn_start < len(lines) and not lines[fn_start].strip():
            fn_start += 1
        fn_end = przypisy_idxs[section_idx + 1] if section_idx + 1 < len(przypisy_idxs) else len(lines)
        footnotes = "\n".join(lines[fn_start:fn_end])
        sections.append((body, footnotes))
        prev_content_end = fn_end
    return sections


def audit_file_footnotes(text: str, rel_path: str = "") -> dict:
    """Audit footnote integrity for one markdown file."""
    merged_lines: list[int] = []
    orphan_refs: list[int] = []
    orphan_defs: list[int] = []
    duplicate_defs: list[int] = []
    gaps: list[str] = []
    inline_blobs: list[str] = []

    for line_no, line in enumerate(text.splitlines(), start=1):
        if MERGED_FN_DEF_ON_LINE.search(line.strip()) and FN_MD_DEF.match(line.strip()):
            merged_lines.append(line_no)

    for body, footnotes in _footnote_sections(text):
        refs = {int(num) for num in FN_MD_REF.findall(body)}
        def_lines = [ln.strip() for ln in footnotes.splitlines() if FN_MD_DEF.match(ln.strip())]
        defs: list[int] = []
        seen: set[int] = set()
        for def_line in def_lines:
            num = int(FN_MD_DEF.match(def_line).group(1))  # type: ignore[union-attr]
            defs.append(num)
            if num in seen:
                duplicate_defs.append(num)
            seen.add(num)

        orphan_refs.extend(sorted(refs - set(defs)))
        orphan_defs.extend(sorted(set(defs) - refs))

        if defs:
            lo, hi = min(defs), max(defs)
            missing = [str(n) for n in range(lo, hi + 1) if n not in set(defs)]
            if missing:
                gaps.append(f"{lo}-{hi}: missing {', '.join(missing)}")

        for line in body.splitlines():
            stripped = line.strip()
            if not stripped or stripped.startswith("#") or FN_MD_DEF.match(stripped):
                continue
            if INLINE_FN_BLOB_RE.search(line):
                inline_blobs.append(stripped[:80])
            elif INLINE_FN_BLOB_PLAIN_RE.search(line) and "[^" not in line:
                inline_blobs.append(stripped[:80])

    return {
        "file": rel_path,
        "merged_lines": merged_lines,
        "orphan_refs": sorted(set(orphan_refs)),
        "orphan_defs": sorted(set(orphan_defs)),
        "duplicate_defs": sorted(set(duplicate_defs)),
        "gaps": gaps,
        "inline_blobs": inline_blobs[:10],
        "ok": not any([merged_lines, orphan_refs, orphan_defs, duplicate_defs, inline_blobs]),
    }


def convert_przypisy_section(text: str) -> str:
    """Rewrite ### Przypisy block from blockquote to Markdown footnote definitions."""
    marker = "### Przypisy"
    if marker not in text:
        return text
    head, tail = text.split(marker, 1)
    lines: list[str] = []
    for line in tail.splitlines():
        stripped = line.strip()
        if not stripped:
            continue
        if FN_MD_DEF.match(stripped):
            lines.append(stripped)
            continue
        match = FN_BLOCKQUOTE_DEF.match(stripped)
        if match:
            lines.append(f"[^{match.group(1)}]: {match.group(2).strip()}")
            continue
        if stripped.startswith(">"):
            lines.append(format_footnote_definition(stripped))
    if not lines:
        return text
    return head.rstrip() + "\n\n" + marker + "\n\n" + "\n".join(lines) + "\n"


def convert_file_footnotes(text: str) -> str:
    """Apply body ref conversion and Przypisy block formatting to a markdown file."""
    marker = "### Przypisy"
    if marker in text:
        head, tail = text.split(marker, 1)
        body_lines = [convert_body_footnote_refs(line) for line in head.splitlines()]
        text = "\n".join(body_lines) + "\n\n" + marker + tail
    else:
        text = "\n".join(convert_body_footnote_refs(line) for line in text.splitlines())
    return convert_przypisy_section(text)


def split_inline_footnotes(line: str) -> tuple[str, list[str]]:
    """Split body text from duplicated inline footnote markers (e.g. 'istoty8 8. Por.')."""
    notes: list[str] = []
    match = INLINE_FN_DUP.search(line)
    if match:
        num = match.group(2)
        rest = line[match.end() :]
        notes.append(f"{num}. {rest}")
        line = line[: match.start(1) + 1].rstrip()
    return line, notes


def is_structural_line(line: str) -> bool:
    """Lines that must not be merged with a preceding paragraph."""
    stripped = line.strip()
    if not stripped:
        return True
    if NUMBERED_SECTION_RE.match(stripped):
        return True
    if OWMR_HEADING_RE.match(stripped) and is_all_caps(stripped):
        return True
    if is_footnote_line(stripped) or is_footnote_bleed_fragment(stripped):
        return True
    return False


def should_join_paragraph_lines(prev: str, nxt: str) -> bool:
    """True when nxt is a PDF line-wrap continuation of prev (same section)."""
    if is_structural_line(nxt):
        return False
    prev_stripped = prev.rstrip()
    nxt_stripped = nxt.lstrip()
    if not prev_stripped or not nxt_stripped:
        return False
    if NUMBERED_SECTION_RE.match(nxt_stripped):
        return False
    if SENTENCE_END_RE.search(prev_stripped):
        return bool(re.match(r"[a-z\u0105\u0107\u0119\u0142\u0144\u00f3\u015b\u017a\u017c]", nxt_stripped))
    return True


def join_numbered_paragraphs(lines: list[str]) -> list[str]:
    """Join PDF line wraps within numbered numbered sections and orphan 'N.' lines."""
    joined: list[str] = []
    idx = 0
    while idx < len(lines):
        line = lines[idx]
        if NUMBER_ONLY.match(line) and idx + 1 < len(lines):
            num = line.rstrip(".")
            joined.append(f"{num}. {lines[idx + 1]}")
            idx += 2
            continue
        joined.append(line)
        idx += 1

    merged: list[str] = []
    for line in joined:
        if merged and should_join_paragraph_lines(merged[-1], line):
            merged[-1] = f"{merged[-1].rstrip()} {line.lstrip()}"
        else:
            merged.append(line)
    return merged


def split_merged_owmr_paragraph_line(line: str) -> list[str]:
    """Split one markdown line that contains multiple OWMR numbered paragraphs."""
    stripped = line.strip()
    if (
        not stripped
        or stripped.startswith("#")
        or stripped.startswith("[^")
        or stripped.startswith(">")
        or stripped.startswith("-")
    ):
        return [line]

    prefix = ""
    body = line
    if body.startswith("> "):
        prefix = "> "
        body = body[2:]

    subsection: str | None = None
    sub_match = OWMR_INLINE_SUBSECTION_RE.search(body)
    if sub_match:
        body = body[: sub_match.start()].rstrip()
        subsection = sub_match.group(1)

    parts = OWMR_PARAGRAPH_BOUNDARY_RE.split(body)
    if len(parts) <= 1 and not subsection:
        return [line]

    result: list[str] = []
    for part in parts:
        part = part.strip()
        if part:
            result.append(prefix + part)
    if subsection:
        result.append(f"#### {subsection}")
    return result or [line]


def split_merged_owmr_paragraphs(lines: list[str]) -> list[str]:
    """Split lines where PDF extraction merged multiple OWMR numbered paragraphs."""
    result: list[str] = []
    for line in lines:
        result.extend(split_merged_owmr_paragraph_line(line))
    return result


DIGIT_PAREN_SUB_SPLIT = re.compile(r"(?<![(\d])(?<=[.:;]) (?=\d+\) )")
DIGIT_PAREN_SUB_INLINE = re.compile(r"(?<![(\d]) (?=\d+\) )")
DIGIT_PAREN_SUBLIST_CONTEXT = re.compile(r"(?:\d+\) .+\d+\)|:\s*\d+\))")


def _split_digit_paren_sublist_body(body: str) -> tuple[str, int]:
    """Split inline 1)/2)/3) sub-items within a single logical line."""
    splits = 0
    while DIGIT_PAREN_SUB_SPLIT.search(body):
        parts = DIGIT_PAREN_SUB_SPLIT.split(body, maxsplit=1)
        body = f"{parts[0]}\n\n{parts[1]}"
        splits += 1
    if DIGIT_PAREN_SUBLIST_CONTEXT.search(body):
        while DIGIT_PAREN_SUB_INLINE.search(body):
            parts = DIGIT_PAREN_SUB_INLINE.split(body, maxsplit=1)
            if len(parts) < 2:
                break
            body = f"{parts[0]}\n\n{parts[1]}"
            splits += 1
    return body, splits


def fix_digit_paren_sublist_line(line: str) -> tuple[str, int]:
    """Split inline 1)/2)/3) sub-items onto separate paragraphs (per OWMR PDF layout)."""
    if not line or line.startswith("#") or line.startswith("[^"):
        return line, 0

    prefix = ""
    body = line
    if body.startswith("> "):
        prefix = "> "
        body = body[2:]

    if not DIGIT_PAREN_SUB_INLINE.search(body):
        return line, 0
    if not DIGIT_PAREN_SUBLIST_CONTEXT.search(body):
        return line, 0

    fixed_body, splits = _split_digit_paren_sublist_body(body)
    if splits == 0 and fixed_body == body:
        return line, 0
    return prefix + fixed_body, splits


def fix_digit_paren_sublist_punctuation(text: str) -> tuple[str, int]:
    """Apply digit-paren sublist punctuation fixes to a markdown document."""
    total = 0
    out_lines: list[str] = []
    for line in text.splitlines():
        fixed, count = fix_digit_paren_sublist_line(line)
        out_lines.append(fixed)
        total += count
    return "\n".join(out_lines), total


def ensure_footnote_periods(text: str) -> str:
    """Insert a period before [^n] when it ends a clause and the next sentence begins."""
    return FOOTNOTE_MISSING_PERIOD.sub(r"\1. ", text)


def detect_missal_page(lines: list[str]) -> tuple[str | None, str | None]:
    candidates: list[tuple[int, str, str]] = []
    for idx, line in enumerate(lines):
        stripped = line.strip()
        for suffix, pattern in MISSAL_PATTERNS:
            match = pattern.match(stripped)
            if match:
                value = match.group(1) if match.lastindex else stripped.strip("[]")
                if suffix == "bracket":
                    value = stripped.strip("[]")
                priority = 0 if idx < 5 else 1 if idx >= len(lines) - 5 else 2
                candidates.append((priority, suffix, value if suffix != "bracket" else stripped))
    if not candidates:
        return None, None
    candidates.sort(key=lambda item: item[0])
    _, suffix, value = candidates[0]
    return suffix, value


def is_missal_page_line(line: str) -> bool:
    stripped = line.strip()
    return any(pattern.match(stripped) for _, pattern in MISSAL_PATTERNS)


def is_header_footer(line: str) -> bool:
    stripped = line.strip()
    if not stripped:
        return True
    if is_missal_page_line(stripped):
        return True
    if SEPARATOR_RE.match(stripped):
        return True
    return any(pattern.match(stripped) for pattern in HEADER_FOOTER_RES)


def is_footnote_line(line: str) -> bool:
    stripped = line.strip()
    if not stripped or stripped == ".":
        return False
    if FOOTNOTE_START_RE.match(stripped):
        return True
    if FOOTNOTE_CONT_RE.match(stripped):
        return True
    if FOOTNOTE_BLEED_RE.match(stripped):
        return True
    if re.match(r"^\d+\.\s+[A-Z]{2,}", stripped) and len(stripped) < 120:
        return True
    return False


def is_footnote_bleed_fragment(line: str) -> bool:
    """Detect footnote continuation fragments wrongly left in body text."""
    stripped = line.strip()
    if not stripped:
        return False
    if is_footnote_line(stripped):
        return True
    if FOOTNOTE_BLEED_RE.match(stripped):
        return True
    if re.match(r"^\d+\.\s+Por\.", stripped) and len(stripped) < 80:
        return True
    return False


def load_pages() -> list[dict]:
    pages = []
    with PAGES_JSONL.open(encoding="utf-8") as handle:
        for line in handle:
            pages.append(json.loads(line))
    return pages


def save_json(path: Path, data) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as handle:
        json.dump(data, handle, ensure_ascii=False, indent=2)


def load_json(path: Path):
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


MARKDOWN_HEADING_RE = re.compile(r"^(#{1,6})\s+")
SPACING_HEADING_RE = re.compile(r"^#{2,6}\s+")
NUMBERED_PARAGRAPH_LINE_RE = re.compile(r"^>?\s*\d+\.\s+\S")
BLOCKQUOTE_LINE_RE = re.compile(r"^>\s*\S")
DIALOG_LINE_RE = re.compile(r"^\*\*(?:K\.|W\.|Wszyscy\.|Ministrant\.)\*\*")
LIST_LINE_RE = re.compile(r"^[-*]\s+\S")
FOOTNOTE_DEF_LINE_RE = re.compile(r"^\[\^\d+\]:")


def _collapse_extra_blank_lines(lines: list[str]) -> list[str]:
    collapsed: list[str] = []
    for line in lines:
        if not line.strip():
            if collapsed and not collapsed[-1].strip():
                continue
            collapsed.append("")
        else:
            collapsed.append(line)
    return collapsed


def _continues_same_block(prev: str, nxt: str) -> bool:
    """True when nxt is a continuation of prev (no blank line should separate them)."""
    if BLOCKQUOTE_LINE_RE.match(prev) and BLOCKQUOTE_LINE_RE.match(nxt):
        return True
    if DIALOG_LINE_RE.match(prev) and DIALOG_LINE_RE.match(nxt):
        return True
    if LIST_LINE_RE.match(prev) and LIST_LINE_RE.match(nxt):
        return True
    if FOOTNOTE_DEF_LINE_RE.match(prev) and FOOTNOTE_DEF_LINE_RE.match(nxt):
        return True
    if prev.startswith("    ") and nxt.startswith("    "):
        return True
    return False


def normalize_markdown_spacing(text: str) -> tuple[str, int]:
    """Enforce blank lines around headings and join orphan numbered paragraphs."""
    if not text:
        return text, 0

    frontmatter = ""
    body = text
    if text.startswith("---\n"):
        end = text.find("\n---\n", 4)
        if end != -1:
            frontmatter = text[: end + 5]
            body = text[end + 5 :]

    lines = join_numbered_paragraphs(body.splitlines())
    out: list[str] = []
    fixes = 0

    for line in lines:
        stripped = line.strip()
        if not stripped:
            if out and out[-1].strip():
                out.append("")
            continue

        if SPACING_HEADING_RE.match(stripped):
            if out and out[-1].strip():
                out.append("")
                fixes += 1
            out.append(line)
            continue

        if out and out[-1].strip():
            prev = out[-1].strip()
            if MARKDOWN_HEADING_RE.match(prev):
                out.append("")
                fixes += 1
            elif (
                NUMBERED_PARAGRAPH_LINE_RE.match(prev)
                and NUMBERED_PARAGRAPH_LINE_RE.match(stripped)
                and not _continues_same_block(prev, stripped)
            ):
                out.append("")
                fixes += 1
        out.append(line)

    collapsed = _collapse_extra_blank_lines(out)
    result = frontmatter + "\n".join(collapsed)
    if body and not result.endswith("\n"):
        result += "\n"
    return result, fixes
