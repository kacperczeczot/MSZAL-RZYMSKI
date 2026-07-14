#!/usr/bin/env python3
"""Build properly formatted 13-dodatek split files from PDF OCR + embedded syllable text."""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "content"
TARGET = CONTENT / "13-dodatek" / "01-dodatek.md"
PAGES_JSONL = ROOT / "data" / "raw" / "pages.jsonl"
MELODIE_OCR = ROOT / "data" / "raw" / "dodatek_melodie_ocr.txt"
CROSS = "†"

DODATEK_SPLITS = (
    ("01-poswiecenie-wody.md", "Obrzęd poświęcenia wody i pokropienia wiernych", "## OBRZĘD POŚWIĘCENIA WODY", "## UPOWAŻNIENIE"),
    ("02-upowaznienie-komunii.md", "Upoważnienie do jednorazowego rozdawania Komunii świętej", "## UPOWAŻNIENIE", "## MELODIE MSZALNE"),
    ("03-melodie-mszalne.md", "Melodie mszalne", "## MELODIE MSZALNE", "## MELODIE DO WYBORU"),
    ("04-melodie-do-wyboru.md", "Melodie do wyboru", "## MELODIE DO WYBORU", "## ALFABETYCZNY SKOROWIDZ"),
    ("05-skorowidz.md", "Alfabetyczny skorowidz dni liturgicznych", "## ALFABETYCZNY SKOROWIDZ", "## WYKAZ PREFACJI"),
    ("06-wykaz-prefacji.md", "Wykaz prefacji", "## WYKAZ PREFACJI", None),
)

DODATEK_PDF = {
    "01-poswiecenie-wody.md": (1285, 1291),
    "02-upowaznienie-komunii.md": (1290, 1291),
    "03-melodie-mszalne.md": (1292, 1308),
    "04-melodie-do-wyboru.md": (1309, 1310),
    "05-skorowidz.md": (1311, 1317),
    "06-wykaz-prefacji.md": (1318, 1320),
}

FRONTMATTER = """---
id: 13-dodatek/01-dodatek
title: Dodatek
missal_pages: []
pdf_pages:
- 1285
- 1320
languages:
- pl
section: appendix
---"""

RITES = f"""
# Dodatek

## OBRZĘD POŚWIĘCENIA WODY I POKROPIENIA WIERNYCH

1. Obrzęd poświęcenia wody i pokropienia nią wiernych może się odbywać we wszystkich kościołach i kaplicach podczas każdej Mszy niedzielnej, choćby była odprawiana w sobotę wieczorem. Obrzęd ten zastępuje akt pokuty przewidziany na początku Mszy.

2. Śpiew na wejście wykonuje się jak zwykle. Po ukończeniu śpiewu na wejście kapłan i wierni stojąc żegnają się, gdy kapłan mówi:

**K.** W imię Ojca i Syna, i Ducha Świętego.
**W.** Amen.

> Potem kapłan zwraca się do ludu i, rozkładając ręce, pozdrawia go, mówiąc: Miłość Boga Ojca, łaska naszego Pana Jezusa Chrystusa i dar jedności w Duchu Świętym niech będą z wami wszystkimi.

**W.** I z duchem twoim.

> Można użyć innego pozdrowienia.

Po pozdrowieniu wiernych kapłan stojąc przy krześle i mając przed sobą naczynie z wodą, która ma być poświęcona, zwrócony do ludu zachęca go do modlitwy słowami niżej podanymi lub podobnymi:

> Pokornie prośmy Pana Boga, aby pobłogosławił tę wodę, którą będziemy pokropieni na pamiątkę naszego chrztu.

> Niech Bóg nam dopomaga, abyśmy byli wierni Duchowi Świętemu, którego otrzymaliśmy.

**K.** Po krótkiej ciszy celebrans, trzymając ręce złożone, mówi: Wszechmogący, wieczny Boże, Ty chcesz, aby przez wodę, która podtrzymuje życie i służy do oczyszczenia, także nasze dusze zostały oczyszczone i otrzymały zadatek życia wiecznego, prosimy Cię, pobłogosław {CROSS} tę wodę, którą będziemy pokropieni w dniu Twoim, Panie. Odnów w nas źródło swojej łaski i broń od wszelkiego zła nasze dusze i ciała, abyśmy mogli zbliżyć się do Ciebie z czystym sercem i otrzymać Twoje zbawienie. Przez Chrystusa, Pana naszego.
**W.** Amen.

**K.** Albo: Panie, Boże wszechmogący, Ty jesteś źródłem i początkiem życia ciała i duszy. Prosimy Cię, pobłogosław {CROSS} tę wodę, którą z ufnością się posługujemy, aby uprosić przebaczenie naszych grzechów i uzyskać obronę przeciwko wszelkim chorobom i zasadzkom szatana. Spraw, Boże, w miłosierdziu swoim, niech źródła żywej wody zawsze tryskają dla naszego zbawienia, abyśmy mogli zbliżyć się do Ciebie wewnętrznie oczyszczeni i uniknęli wszelkich niebezpieczeństw duszy i ciała. Przez Chrystusa, Pana naszego.
**W.** Amen.

> Zamiast tej modlitwy, w Okresie Wielkanocnym można odmówić następującą: Panie, Boże wszechmogący, wysłuchaj łaskawie próśb swojego ludu, który wspomina wspaniałe dzieło stworzenia i jeszcze wspanialsze dzieło odkupienia i pobłogosław {CROSS} tę wodę. Stworzyłeś ją, aby przez nią użyźniać ziemię oraz wzmacniać i oczyszczać nasze ciała. Woda była również narzędziem Twojego miłosierdzia: przez nią wyprowadziłeś Twój lud z niewoli i ugasiłeś jego pragnienie na pustyni.

**K.** Prorocy zapowiedzieli wodę jako znak nowego przymierza, które miałeś zawrzeć z ludźmi. Przez wodę, którą Chrystus uświęcił w Jordanie, odnowiłeś w odradzającej kąpieli chrztu naszą upadłą naturę. Niech ta woda przypomina nam przyjęty chrzest, abyśmy się radowali z naszymi braćmi ochrzczonymi w czasie uroczystości wielkanocnych. Przez Chrystusa, Pana naszego.
**W.** Amen.

3. Jeżeli miejscowe zwyczaje lub tradycja zalecają zachować przy poświęceniu wody obrzęd zmieszania jej z solą, kapłan błogosławi sól, mówiąc: Wszechmogący Boże, pokornie Cię prosimy, w swojej ojcowskiej dobroci pobłogosław {CROSS} tę sól. Ty kazałeś prorokowi Elizeuszowi wrzucić sól do wody, aby oczyszczona woda mogła służyć życiu. Prosimy Cię, Panie, spraw, niech wszędzie tam, gdzie padną krople tej poświęconej wody, ustaną napaści szatana i niech nas zawsze strzeże obecność Ducha Świętego. Przez Chrystusa, Pana naszego.
**W.** Amen.

> Kapłan wrzuca sól do wody, nic nie mówiąc.

4.

> Kapłan bierze kropidło, kropi siebie i usługujących, następnie duchowieństwo i lud. Jeżeli trzeba, przechodzi przez kościół. W tym czasie wykonuje się odpowiedni śpiew.

> POZA OKRESEM WIELKANOCNYM

Antyfona: Pokrop mnie, Panie, a stanę się czysty, obmyj mnie, a nad śnieg wybieleję.

Psalm 51(50), 3-5, 11

Zmiłuj się nade mną, Boże, w łaskawości swojej, *
w ogromie swej litości zgładź nieprawość moją.

Obmyj mnie zupełnie z mojej winy *
i oczyść mnie z grzechu mojego.

Antyfona.

Uznaję bowiem nieprawość moją, *
a grzech mój jest zawsze przede mną.

Odwróć swe oblicze od moich grzechów *
i zmaż wszystkie moje przewinienia.

Antyfona.

> W OKRESIE WIELKANOCNYM

Antyfona: Zostaliśmy obmyci, uświęceni i usprawiedliwieni, w imię naszego Pana Jezusa Chrystusa, i przez Ducha Boga naszego. Alleluja.

Psalm 107(106), 1-2. 22-22

Wysławiajcie Pana, bo jest dobry, *
bo Jego łaska trwa na wieki.

Tak niech mówią odkupieni przez Pana, *
których wybawił z rąk przeciwnika.

Antyfona.

Niech dziękują Panu za dobroć Jego, *
za Jego cuda wobec synów ludzkich.

Niech składają dziękczynne ofiary, *
niech sławią z radością Jego dzieła.

Antyfona.

5.

> Kapłan wraca do krzesła i gdy śpiew się skończy, zwrócony do ludu, trzymając ręce złożone, mówi: Niech Bóg wszechmogący oczyści nas z grzechów i sprawi, abyśmy przez odprawienie tej eucharystycznej Ofiary stali się godnymi udziału w uczcie niebieskiej.

**W.** Amen.

6.

> Następnie śpiewa się lub odmawia hymn Chwała na wysokości, gdy jest przewidziany. W Adwencie i Wielkim Poście następuje bezpośrednio kolekta.

## UPOWAŻNIENIE DO JEDNORAZOWEGO ROZDAWANIA KOMUNII ŚWIĘTEJ

1. Ordynariusze miejscowi mogą pozwolić poszczególnym kapłanom, aby w razie prawdziwej potrzeby upoważnili odpowiednią osobę, która jednorazowo będzie rozdawała Komunię św.

2. Jest rzeczą stosowną, aby osoba wyznaczona do jednorazowego rozdawania Komunii św. otrzymała upoważnienie w sposób niżej opisany.

3.

> Gdy odbywa się łamanie Chleba, wyznaczony do rozdawania Komunii podchodzi do ołtarza i staje przed celebransem. Po skończeniu „Baranku Boży” kapłan błogosławi go mówiąc: Niech Bóg Cię {CROSS} błogosławi, abyś godnie rozdawał swoim braciom i siostrom Ciało Chrystusa.

Wyznaczony odpowiada: Amen.

4.

> Gdy kapłan przyjmie Najświętszy Sakrament, komunikuje szafarza, jeżeli on tego pragnie. Następnie podaje mu puszkę lub naczynie z komunikantami i razem z nim przystępuje do rozdawania Komunii wiernym.
""".strip()


def load_pages(lo: int, hi: int) -> dict[int, str]:
    out: dict[int, str] = {}
    with PAGES_JSONL.open(encoding="utf-8") as handle:
        for line in handle:
            row = json.loads(line)
            p = row["pdf_page"]
            if lo <= p <= hi:
                out[p] = row["raw_text"]
    return out


def split_kw_line(line: str) -> list[str]:
    line = re.sub(r"(\*\*W\.\*\* A-men)\s+(?=[A-ZĄĆĘŁŃÓŚŹŻ*])", r"\1\n", line)
    line = re.sub(r"(\*\*W\.\*\* A-men)\s+(Któ-ry)", r"\1\n\n**K.** \2", line)
    parts = re.split(r"(?=\*\*[KW]\.\*\*)", line)
    rows: list[str] = []
    for part in parts:
        part = part.strip()
        if not part:
            continue
        if part.startswith("B."):
            rows.append("**K.** " + part[2:].strip())
        else:
            rows.append(part)
    return rows


def emit_body(text: str) -> list[str]:
    text = text.replace("\uf058", CROSS)
    text = re.sub(r"\s*Melodie (mszalne|do wyboru)\s*(\(\d{1,3}\))?\s*", "\n", text, flags=re.I)
    text = re.sub(r"\s+\(\d{1,3}\)\s*", "\n", text)
    text = re.sub(r"\s+\[\^\d+\]", "", text)
    text = re.sub(r"\s*>\s*\(\d{1,3}\)\s*", "", text)
    text = re.sub(r"\*\*W\.\*\* A-men\s+>", "**W.** A-men.", text)
    text = re.sub(r"\s*Melodie do wyboru\s*(\(\d{1,3}\))?\s*", "\n", text, flags=re.I)
    text = re.sub(r"^\s*>\s*$", "", text, flags=re.M)
    text = re.sub(
        r"^KOLEKTA, MODLITWA NAD DARAMI, MODLITWA PO KOMUNII\s+",
        "",
        text.strip(),
        flags=re.M,
    )
    lines: list[str] = []
    for raw in text.splitlines():
        raw = raw.strip()
        if not raw:
            lines.append("")
            continue
        if raw.count("**K.**") + raw.count("**W.**") > 1:
            lines.extend(split_kw_line(raw))
        else:
            lines.append(raw)
    return lines


def _split_between(text: str, start: str, end: str | None) -> str:
    i = text.find(start)
    if i < 0:
        raise ValueError(f"Start marker not found: {start!r}")
    if end is None:
        return text[i:].strip()
    j = text.find(end, i + len(start))
    if j < 0:
        raise ValueError(f"End marker not found: {end!r}")
    return text[i:j].strip()


def _dodatek_frontmatter(entry_id: str, title: str, pdf_lo: int, pdf_hi: int) -> str:
    pages = list(range(pdf_lo, pdf_hi + 1))
    lines = [
        "---",
        f"id: {entry_id}",
        f"title: {title}",
        "missal_pages: []",
        "pdf_pages:",
    ]
    lines.extend(f"- {p}" for p in pages)
    lines += [
        "languages:",
        "- pl",
        "section: appendix",
        "---",
        "",
    ]
    return "\n".join(lines)


def split_dodatek() -> None:
    src = TARGET
    text = src.read_text(encoding="utf-8")
    body = re.sub(r"^---.*?---\s*", "", text, count=1, flags=re.S)
    body = re.sub(r"^# Dodatek\s*\n", "", body, count=1)

    for fname, title, start, end in DODATEK_SPLITS:
        chunk = _split_between(body, start, end)
        entry_id = f"13-dodatek/{fname[:-3]}"
        lo, hi = DODATEK_PDF[fname]
        heading = chunk.splitlines()[0].lstrip("# ").strip()
        out = _dodatek_frontmatter(entry_id, title, lo, hi) + f"# {heading}\n\n"
        out += "\n".join(chunk.splitlines()[1:]).strip() + "\n"
        (CONTENT / "13-dodatek" / fname).write_text(out, encoding="utf-8")

    src.unlink()

    index = """---
id: 13-dodatek/00-index
title: Dodatek
missal_pages: []
pdf_pages:
- 1285
- 1320
languages:
- pl
section: appendix
---

# Dodatek

- [Obrzęd poświęcenia wody i pokropienia wiernych](01-poswiecenie-wody.md)
- [Upoważnienie do jednorazowego rozdawania Komunii świętej](02-upowaznienie-komunii.md)
- [Melodie mszalne](03-melodie-mszalne.md)
- [Melodie do wyboru](04-melodie-do-wyboru.md)
- [Alfabetyczny skorowidz dni liturgicznych](05-skorowidz.md)
- [Wykaz prefacji](06-wykaz-prefacji.md)
"""
    (CONTENT / "13-dodatek" / "00-index.md").write_text(index, encoding="utf-8")


def build_melodie() -> list[str]:
    blob = MELODIE_OCR.read_text(encoding="utf-8")
    out: list[str] = ["## MELODIE MSZALNE", ""]

    def slice_between(start: str, end: str) -> str:
        i = blob.find(start)
        if i < 0:
            return ""
        j = blob.find(end, i + len(start))
        return blob[i:j].strip() if j >= 0 else blob[i:].strip()

    # --- Melodie mszalne ---
    kolekta = slice_between(
        "KOLEKTA, MODLITWA NAD DARAMI, MODLITWA PO KOMUNII Módl-my",
        "**K.** Przez Chry-stu-sa",
    )
    out += ["### KOLEKTA, MODLITWA NAD DARAMI, MODLITWA PO KOMUNII", ""]
    out.extend(emit_body("Módl-my" + kolekta.split("Módl-my", 1)[-1]))
    out.append("")

    przez = slice_between("**K.** Przez Chry-stu-sa", "On to w dzień przed mę-ką")
    out.extend(emit_body(przez))

    out += ["### PIERWSZA MODLITWA EUCHARYSTYCZNA", ""]
    first = slice_between("On to w dzień przed mę-ką, wziął chleb", "Melodie mszalne (9)")
    first2 = slice_between(
        "Po-dob-nie po wie-cze-rzy wziął ten prze-sław-ny kie-lich",
        "Melodie mszalne",
    )
    first2 = first2.split("WIELKI CZWARTEK")[0].strip()
    out.extend(emit_body(first + "\n\n" + first2))
    out.append("")

    out += ["### WIELKI CZWARTEK WIECZERZY PAŃSKIEJ WIECZORNA MSZA ŚWIĘTA", ""]
    wc = slice_between("WIELKI CZWARTEK WIECZERZY PAŃSKIEJ", "On to, gdy do-bro-wol-nie")
    wc = re.sub(
        r"^WIELKI CZWARTEK WIECZERZY PAŃSKIEJ\s+WIECZORNA MSZA ŚWIĘTA\s*",
        "",
        wc,
    )
    out.extend(emit_body(wc))
    out.append("")

    for heading, start, end in (
        ("### DRUGA MODLITWA EUCHARYSTYCZNA", "On to, gdy do-bro-wol-nie", "Melodie mszalne (13)"),
        ("### TRZECIA MODLITWA EUCHARYSTYCZNA", "On bo-wiem tej no-cy", "(14)"),
        ("### CZWARTA MODLITWA EUCHARYSTYCZNA", "Kie-dy na-de-szła", "Melodie mszalne (15)"),
        ("### PIĄTA MODLITWA EUCHARYSTYCZNA", "On to, w noc przed", "Melodie mszalne (17)"),
    ):
        body = slice_between(start, end)
        if heading.startswith("### CZWARTA"):
            body2 = slice_between("Po-dob-nie wziął kie-lich na-peł-nio-ny", "(16)")
            body = body + "\n\n" + body2
        out += [heading, ""]
        out.extend(emit_body(body))
        out.append("")

    out += ["### AKLAMACJE PO PRZEISTOCZENIU", ""]
    for title in ("PIERWSZA", "DRUGA", "TRZECIA", "CZWARTA"):
        marker = f"AKLAMACJA {title}"
        i = blob.find(marker)
        if i < 0:
            continue
        nxt = blob.find("AKLAMACJA", i + len(marker))
        if title == "CZWARTA":
            nxt = blob.find("ZAKOŃCZENIE", i)
        body = blob[i:nxt].replace(marker, "").strip()
        body = re.sub(r"\s+AKLAMACJA \w+\s*$", "", body)
        out += [f"#### AKLAMACJA {title}", ""]
        out.extend(emit_body(body))
        out.append("")

    out += ["### ZAKOŃCZENIE MODLITWY EUCHARYSTYCZNEJ", ""]
    z = blob.split("ZAKOŃCZENIE MODLITWY EUCHARYSTYCZNEJ", 1)[-1]
    z = z.split("MELODIE DO WYBORU", 1)[0].strip()
    out.extend(emit_body(z))
    out.append("")

    # --- Melodie do wyboru ---
    out += ["## MELODIE DO WYBORU", "", "### OBRZĘDY WSTĘPNE", ""]
    wstep = blob.split("OBRZĘDY WSTĘPNE", 1)[-1].split("Melodie do wyboru", 1)[0]
    out.extend(emit_body(wstep))
    out.append("")

    out += ["### KOLEKTA, MODLITWA NAD DARAMI, MODLITWA PO KOMUNII", ""]
    second_kol_marker = "KOLEKTA, MODLITWA NAD DARAMI, MODLITWA PO KOMUNII Módl-my"
    first_kol = blob.find(second_kol_marker)
    second_kol = blob.find(second_kol_marker, first_kol + 1)
    kol = blob[second_kol:].split("OBRZĘDY KOMUNII", 1)[0]
    kol = kol.replace(second_kol_marker, "Módl-my", 1).strip()
    out.extend(emit_body(kol))
    out.append("")

    out += ["### OBRZĘDY KOMUNII", ""]
    after_kom = blob.split("Po-u-cze-ni przez Zba-wi-cie-la", 1)[-1]
    intro_blob, after_intro = after_kom.split("OBRZĘDY ZAKOŃCZENIA", 1)
    intro_blob = intro_blob.split("INNE WPROWADZENIA DO WYBORU", 1)[0]
    out.append(
        "Po-u-cze-ni przez Zba-wi-cie-la i po-słu-szni Je-go sło-wom, o-śmie-la-my się mó-wić:"
    )
    out.append("")
    out += ["#### INNE WPROWADZENIA DO WYBORU", ""]
    seasonal = after_kom.split("INNE WPROWADZENIA DO WYBORU", 1)[-1].split("OBRZĘDY ZAKOŃCZENIA", 1)[0]
    for title in (
        "W ADWENCIE",
        "W OKRESIE NARODZENIA PAŃSKIEGO",
        "W WIELKIM POŚCIE",
        "W OKRESIE WIELKANOCNYM",
        "W OKRESIE ZWYKŁYM",
        "PRZY CHRZCIE DZIECI",
    ):
        m = re.search(
            rf"{re.escape(title)}\s+(.+?)(?=\sW (?:ADWENCIE|OKRESIE|WIELKIM)|PRZY CHRZCIE|$)",
            seasonal,
            re.S,
        )
        if m:
            out.append(f"> {title}")
            out.append("")
            out.append(m.group(1).strip())
            out.append("")

    out += ["### OBRZĘDY ZAKOŃCZENIA", ""]
    zak = "OBRZĘDY ZAKOŃCZENIA" + after_intro if after_intro else ""
    zak = zak.split("BŁOGOSŁAWIEŃSTWO", 1)[0]
    out.extend(emit_body(zak.replace("OBRZĘDY ZAKOŃCZENIA", "", 1)))
    out.append("")

    out += ["### BŁOGOSŁAWIEŃSTWO PONTYFIKALNE", ""]
    blog = blob.split("BŁOGOSŁAWIEŃSTWO PONTYFIKALNE", 1)[-1].strip()
    out.extend(emit_body(blog))
    out.append("")

    return out


def build_index() -> list[str]:
    pages = load_pages(1311, 1317)
    lines = ["## ALFABETYCZNY SKOROWIDZ DNI LITURGICZNYCH", ""]
    for p in range(1311, 1318):
        text = pages.get(p, "")
        text = re.sub(r"ALFABETYCZNY SKOROWIDZ DNI LITURGICZNYCH\s*", "", text, flags=re.I)
        text = re.sub(r"Alfabetyczny skorowidz dni liturgicznych\s*(\(\d+\))?\s*", "", text, flags=re.I)
        for raw in text.splitlines():
            row = raw.strip()
            if not row or re.fullmatch(r"[\s\(\)\-\d]+", row):
                continue
            if row.startswith("—"):
                lines.append(row)
            else:
                lines.append(re.sub(r"\s+", " ", row))
    return lines


def build_preface() -> list[str]:
    pages = load_pages(1318, 1320)
    lines = ["## WYKAZ PREFACJI", ""]
    current_h3 = ""
    for p in range(1318, 1321):
        text = pages.get(p, "")
        text = re.sub(r"Wykaz prefacji\s*(\(\d+\))?\s*", "", text, flags=re.I)
        for raw in text.splitlines():
            row = raw.strip()
            if not row or re.fullmatch(r"[\s\(\)\-\d]+", row):
                continue
            if row in {
                "OKRESY ROKU LITURGICZNEGO",
                "ŚWIĘTA I TAJEMNICE PAŃSKIE",
                "ŚWIĘTA NAJŚW. MARYI PANNY I ŚWIĘTYCH",
                "MSZE OBRZĘDOWE I W RÓŻNYCH POTRZEBACH",
                "MSZE ZA ZMARŁYCH",
                "PREFACJE MODLITW EUCHARYSTYCZNYCH (ŚPIEWEANE)",
            }:
                current_h3 = row
                lines += ["", f"### {current_h3}", ""]
                continue
            row = re.sub(r"\s+", " ", row)
            lines.append(row)
    return lines


def main() -> None:
    parts = [FRONTMATTER, "", RITES, ""] + build_melodie() + [""] + build_index() + [""] + build_preface()
    text = "\n".join(parts).rstrip() + "\n"
    text = re.sub(r"\n{3,}", "\n\n", text)
    text = re.sub(r"([^\n])\n(#{2,4} )", r"\1\n\n\2", text)
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(text, encoding="utf-8")
    split_dodatek()
    print(f"Wrote dodatek split files under {TARGET.parent}")


if __name__ == "__main__":
    main()
