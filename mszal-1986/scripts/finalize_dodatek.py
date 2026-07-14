#!/usr/bin/env python3
"""Finalize dodatek: keep fixed rites + index, rebuild melodie block."""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / "content" / "13-dodatek" / "01-dodatek.md"

# Original OCR body (pre-fix) for melodie syllable text only.
ORIGINAL_MELODIE = r"""
MELODIE MSZALNE KOLEKTA, MODLITWA NAD DARAMI, MODLITWA PO KOMUNII Módl-my się Bo-że, Ty po-u-czy-łeś ser-ca wier-nych świat-łem Du-cha Świę-te-go, † daj nam w tym Du-chu po-znać, co jest pra-we * i za-wsze się ra-do-wać Je-go po-cie-chą. Przez na-sze-go Pa-na Je-zu-sa Chry-stu-sa, Two-je-go Sy-na, † któ-ry z To-bą ży-je i kró-lu-je w jed-no-ści Du-cha Świę-te-go, * Bóg,

**K.** przez wszy-stkie wie-ki wie-ków.
**W.** A-men Któ-ry z To-bą ży-je i kró-lu-je w jed-no-ści Du-cha Świę-te-go, *

**K.** Bóg, przez wszy-stkie wie-ki wie-ków.
**W.** A-men Któ-ry ży-jesz i kró-lu-jesz z Bo-giem Oj-cem w jed-no-ści Du-cha

**K.** Świę-te-go, * Bóg, przez wszy-stkie wie-ki wie-ków.
**W.** A-men (8)
Melodie mszalne

**K.** Przez Chry-stu-sa, Pa-na na-sze-go.
**W.** A-men **K.** Któ-ry ży-je i kró-lu-je na wie-ki wie-ków.
**W.** A-men **K.** Któ-ry ży-jesz i kró-lu-jesz na wie-ki wie-ków.
**W.** A-men On to w dzień przed mę-ką, wziął chleb w swo-je świę-te i czci-god-ne rę-ce, pod-niósł o-czy ku nie-bu, do Cie-bie, Bo-ga swo-je-go Oj-ca wszech-mo-gą-ce-go, i dzię-ki To-bie skła-da-jąc, bło-go-sła-wił, ła-mał i roz-da-wał swo-im ucz-niom, mó-wiąc: Bierz-cie i jedz-cie z te-go wszy-scy. To jest bo-wiem Cia-ło, mo-je, któ-re za was bę-dzie wy-da-ne. Melodie mszalne (9) Po-dob-nie po wie-cze-rzy wziął ten prze-sław-ny kie-lich w swo-je świę-te i czci-god-ne rę-ce, po-now-nie dzię-ki To-bie skła-da-jąc, bło-go-sła-wił, i po-dał swo-im ucz-niom mó-wiąc: Bierz-cie i pij-cie z nie-go wszy-scy. To jest bo-wiem kie-lich, Krwi mo-jej no-we-go i wiecz-ne-go przy-mie-rza, któ-ra za was i za wie-lu bę-dzie wy-la-na na od-pu-szcze-nie grze-chów. To czyń-cie na mo-ją pa-miąt-kę. (10) Melodie mszalne

WIELKI CZWARTEK WIECZERZY PAŃSKIEJ WIECZORNA MSZA ŚWIĘTA On to w dzień przed mę-ką, za zba-wie-nie na-sze i ca-łe-go świa-ta, to jest dzi-siaj, wziął chleb w swo-je świę-te i czci-god-ne rę-ce, pod-niósł o-czy ku nie-bu, do Cie-bie, Bo-ga swo-je-go Oj-ca wszech-mo-gą-ce-go, i dzię-ki To-bie skła-da-jąc, bło-go-sła-wił, ła-mał i roz-da-wał swo-im ucz-niom, mó-wiąc:

Bierz-cie i jedz-cie z te-go wszy-scy. To jest bo-wiem Cia-ło, mo-je, któ-re za was bę-dzie wy-da-ne.
Melodie mszalne (11)
Po-dob-nie po wie-cze-rzy wziął ten prze-sław-ny kie-lich w swo-je świę-te i czci-god-ne rę-ce, po-now-nie dzię-ki To-bie skła-da-jąc, bło-go-sła-wił, i po-dał swo-im ucz-niom mó-wiąc:
Bierz-cie i pij-cie z nie-go wszy-scy. To jest bo-wiem kie-lich, Krwi mo-jej no-we-go i wiecz-ne-go przy-mie-rza, któ-ra za was i za wie-lu bę-dzie wy-la-na na od-pu-szcze-nie grze-chów.
To czyń-cie na mo-ją pa-miąt-kę.
(12)
Melodie mszalne On to, gdy do-bro-wol-nie wy-dał się na mę-kę, wziął chleb i dzię-ki To-bie skła-da-jąc, ła-mał i roz-da-wał swo-im ucz-niom , mó-wiąc:
Bierz-cie i jedz-cie z te-go wszy-scy. To jest bo-wiem Cia-ło, mo-je, któ-re za was bę-dzie wy-da-ne.
Po-dob-nie po wie-cze-rzy wziął kie-lich i po-now-nie dzię-ki To-bie skła-da-jąc, po-dał swo-im ucz-niom, mó-wiąc:
Bierz-cie i pij-cie z nie-go wszy-scy. To jest bo-wiem kie-lich, Krwi mo-jej no-we-go i wiecz-ne-go przy-mie-rza, któ-ra za was i za wie-lu bę-dzie wy-la-na na od-pu-szcze-nie grze-chów.
To czyń-cie na mo-ją pa-miąt-kę.
Melodie mszalne (13)
On bo-wiem tej no-cy, któ-rej był wy-da-ny, wziął chleb i dzię-ki To-bie skła-da-jąc, bło-go-sła-wił, ła-mał i roz-da-wał swo-im ucz-niom , mó-wiąc:
Bierz-cie i jedz-cie z te-go wszy-scy. To jest bo-wiem Cia-ło, mo-je, któ-re za was bę-dzie wy-da-ne.
Po-dob-nie po wie-cze-rzy wziął kie-lich i dzię-ki To-bie skła-da-jąc, bło-go-sła-wił i po-dał swo-im ucz-niom, mó-wiąc:
Bierz-cie i pij-cie z nie-go wszy-scy. To jest bo-wiem kie-lich, Krwi mo-jej no-we-go i wiecz-ne-go przy-mie-rza, któ-ra za was i za wie-lu bę-dzie wy-la-na na od-pu-szcze-nie grze-chów.
To czyń-cie na mo-ją pa-miąt-kę.
(14)
Melodie mszalne Kie-dy na-de-szła go-dzi-na, a-by Je-zus zo-stał u-wiel-bio-ny przez Cie-bie, Oj-cze świę-ty, u-mi-ło-wa-wszy swo-ich, któ-rzy by-li na świe-cie, do koń-ca ich u-mi-ło-wał, i gdy spo-ży-wa-li wie-cze-rzę, wziął chleb bło-go-sła-wił, ła-mał i roz-da-wał, swo-im ucz-niom, mó-wiąc:
Bierz-cie i jedz-cie z te-go wszy-scy. To jest bo-wiem Cia-ło, mo-je, któ-re za was bę-dzie wy-da-ne.
Melodie mszalne (15)
Po-dob-nie wziął kie-lich na-peł-nio-ny wi-nem, dzię-ki skła-dał i po-dał swo-im ucz-niom mó-wiąc:
Bierz-cie i pij-cie z nie-go wszy-scy. To jest bo-wiem kie-lich, Krwi mo-jej no-we-go i wiecz-ne-go przy-mie-rza, któ-ra za was i za wie-lu bę-dzie wy-la-na na od-pu-szcze-nie grze-chów.
To czyń-cie na mo-ją pa-miąt-kę.
(16)
Melodie mszalne On to, w noc przed swo-ją mę-ką, pod-czas wie-cze-rzy wziął chleb i dzię-ki To-bie skła-da-jąc, ła-mał i roz-da-wał swo-im ucz-niom , mó-wiąc:
Bierz-cie i jedz-cie z te-go wszy-scy. To jest bo-wiem Cia-ło, mo-je, któ-re za was bę-dzie wy-da-ne.
Po-dob-nie wziął kie-lich z wi-nem, dzię-ki skła-da-jąc bło-go-sła-wił i po-dał swo-im ucz-niom, mó-wiąc:
Bierz-cie i pij-cie z nie-go wszy-scy. To jest bo-wiem kie-lich, Krwi mo-jej no-we-go i wiecz-ne-go przy-mie-rza, któ-ra za was i za wie-lu bę-dzie wy-la-na na od-pu-szcze-nie grze-chów.
To czyń-cie na mo-ją pa-miąt-kę.
Melodie mszalne (17)
AKLAMACJE PO PRZEISTOCZENIU AKLAMACJA PIERWSZA

**K.** O-to wiel-ka ta-jem-ni-ca wia-ry.
**W.** Gło-si-my śmierć Two-ją, Pa-nie Je-zu, wy-zna-je-my Two-je zmar-twych-wsta-nie i o-cze-ku-je-my Twe-go przyj-ścia w chwa-le AKLAMACJA DRUGA

**K.** Wiel-ka jest ta-jem-ni-ca na-szej wia-ry.
**W.** I-le ra-zy ten chleb spo-ży-wa-my i pi-je-my z te-go kie-li-cha gło-si-my śmierć Two-ją, Pa-nie, o-cze-ku-jąc Twe-go przyj-ścia w chwa-le.
(18)
Melodie mszalne AKLAMACJA TRZECIA

**K.** U-wiel-biaj-my ta-jem-ni-cę wia-ry.
**W.** Pa-nie, Ty nas wy-ba-wi-łeś, przez krzyż i zmar-twych- wsta-nie swo-je, Ty je-steś Zba-wi-cie-lem świa-ta.
AKLAMACJA CZWARTA

**K.** Ta-jem-ni-ca wia-ry.
**W.** Chry-stus u-marł, Chry-stus zmar-twych-wstał, Chry-stus po-wró-ci.

ZAKOŃCZENIE MODLITWY EUCHARYSTYCZNEJ

Przez Chry-stu-sa, z Chry-stu-sem i w Chry-stu-sie To-bie, Bo-że, Oj-cze wszech-mo-gą-cy, w jed-no-ści Du-cha Świę-te-go wsze-lka cześć i chwa-ła przez wszy-stkie wie-ki wie-ków.

**W.** A-men MELODIE DO WYBORU

OBRZĘDY WSTĘPNE

**K.** W i-mię Oj-ca i Sy-na, i Du-cha Świę-te-go.
**W.** A-men.

**K.** Mi-łość Bo-ga Oj-ca, ła-ska na-sze-go Pa-na Je-zu-sa Chry-stu-sa i dar jed-no-ści w Du-chu Świę-tym niech bę-dą

**K.** z wa-mi wszy-stki-mi.
**W.** I z du-chem two-im.
**K.** Ła-ska i po-kój od Bo-ga, na-sze-go Oj-ca, i od Pa-na Je-zu-sa **K.** Chry-stu-sa niech bę-dą z wa-mi.
**W.** I z du-chem two-im.
**K.** Ła-ska i po-kój od Te-go, któ-ry jest i któ-ry był, i któ-ry **K.** przy-cho-dzi, niech bę-dą z wa-mi.
**W.** I z du-chem two-im.
Melodie do wyboru

**K.** Ła-ska na-sze-go Pa-na Je-zu-sa Chry-stu-sa niech bę-dzie **K.** z wa-mi.
**W.** I z du-chem two-im.
**K.** Pan z wa-mi. (Biskup mówi: Po-kój z wa-mi)
**W.** I z du-chem two-im.
**K.** Niech się zmi-łu-je nad na-mi Bóg wszech-mo-gą-cy i od-pu- ści-wszy nam grze-chy do-pro-wa-dzi nas do ży-cia wiecz-ne-go.

**W.** A-men > (20)

Melodie do wyboru

> (21)

KOLEKTA, MODLITWA NAD DARAMI, MODLITWA PO KOMUNII Módl-my się Bo-że, Ty po-u-czy-łeś ser-ca wier-nych świat-łem Du-cha Świę-te-go, † daj nam w tym Du-chu, po-znać co jest pra-we * i za-wsze się ra-do-wać Je-go po-cie-chą. Przez na-sze-go Pa-na Je-zu-sa Chry-stu-sa, Two-je-go Sy-na, † któ-ry z To-bą ży-je i kró-lu-je w jed-no-ści Du-cha Świę-te-go, * Bóg, przez wszy-stkie wie-ki wie-ków

**W.** A-men Któ-ry z To-bą ży-je i kró-lu-je w jed-no-ści Du-cha Świę-te-go, *

**K.** Bóg, przez wszy-stkie wie-ki wie-ków.
**W.** A-men Któ-ry ży-jesz i kró-lu-jesz z Bo-giem Oj-cem w jed-no-ści Du-cha

**K.** Świę-te-go, * Bóg, przez wszy-stkie wie-ki wie-ków.
**W.** A-men (22)
Melodie do wyboru

**K.** Przez Chry-stu-sa, Pa-na na-sze-go.
**W.** A-men **K.** Któ-ry ży-je i kró-lu-je na wie-ki wie-ków.
**W.** A-men **K.** Któ-ry ży-jesz i kró-lu-jesz na wie-ki wie-ków.
**W.** A-men OBRZĘDY KOMUNII

Po-u-cze-ni przez Zba-wi-cie-la i po-słu-szni Je-go sło-wom, o-śmie-la-my się mó-wić: INNE WPROWADZENIA DO WYBORU W ADWENCIE Bóg nas tak u-mi-ło-wał, że ze-słał nam swo-je-go Sy-na, ja-ko Zba-wi-cie-la, dla-tego o-śmie-la-my się mó-wić: W OKRESIE NARODZENIA PAŃSKIEGO Syn Bo-ży stał się w peł-ni czło-wie-kiem, a-byś-my mo-gli stać się dzieć-mi Bo-ży-mi, dla-tego peł-ni wdzięcz-no-ści o-śmie-la-my się mó-wić: Melodie do wyboru (23) W WIELKIM POŚCIE Proś-my Oj-ca nie-bie-skie-go, a-by od-pu-ścił nam grze-chy i za-cho-wał nas od złe-go: W OKRESIE WIELKANOCNYM Na-zy-wa-my się dzieć-mi Bo-ży-mi i ni-mi je-steś-my, dla-te-go o-śmie-la-my się mó-wić: W OKRESIE ZWYKŁYM Módl-my się do Oj-ca nie-bie-skie-go, jak nas na-u- czył Je-zus Chry-stus: O-trzy-ma-liś-my Du-cha Świę-te-go, któ-ry nas u-czy- nił dzieć-mi Bo-ży-mi, dla- te-go o-śmie-la-my się mó-wić: PRZY CHRZCIE DZIECI No-wo o-chrzczo-ne dzie-ci bę-dą Pa-na Bo-ga na-zy-wać Oj-cem. W ich i-mie-niu módl-my się tak, jak nas na- u-czył Pan Je-zus: (24) Melodie do wyboru Oj-cze nasz, któ-ryś jest w nie-bie: święć się i-mię Two-je, przyjdź Kró-le-stwo Two-je, bądź wo-la Two-ja ja-ko w nie-bie, tak i na zie-mi. Chle-ba na-sze-go po-wszed-nie-go daj nam dzi-siaj. I od-puść nam na-sze wi-ny, ja-ko i my od-pu-szcza-my na-szym wi-no-waj-com. I nie wódź nas na po-ku-sze-nie, a-le nas zbaw o-de złe-go.

OBRZĘDY ZAKOŃCZENIA

**K.** Pan z wa-mi.
**W.** I z du-chem Two-im.

**K.** Niech was bło-go-sła-wi Bóg wszech-mo-gą-cy, Oj-ciec **K.** i Syn,  i Duch Świę-ty.
**W.** A-men.
**K.** Idź-cie w po-ko-ju Chry-stu-sa.
**W.** Bo-gu niech bę-dą dzię-ki. Melodie do wyboru

> (25)

BŁOGOSŁAWIEŃSTWO PONTYFIKALNE B. Niech i-mię Pań-skie bę-dzie bło-go-sła-wio-ne.

**W.** Te-raz i na wie-ki B. Wspo-mo-że-nie na-sze w i-mie-niu Pa-na.

**W.** Któ-ry stwo-rzył nie-bo i zie-mię.
B. Niech was bło-go-sła-wi Bóg wszech-mo-gą-cy, Oj-ciec

**K.** i Syn,  i Duch Świę-ty.
**W.** A-men.
**W.** A-men
"""

MARKERS = [
    ("## MELODIE MSZALNE", None),
    ("### KOLEKTA, MODLITWA NAD DARAMI, MODLITWA PO KOMUNII", "KOLEKTA, MODLITWA NAD DARAMI"),
    ("### PIERWSZA MODLITWA EUCHARYSTYCZNA", "On to w dzień przed mę-ką, wziął chleb"),
    ("### PIERWSZA MODLITWA EUCHARYSTYCZNA (ciąg dalszy)", "Po-dob-nie po wie-cze-rzy wziął ten prze-sław-ny kie-lich"),
    ("### WIELKI CZWARTEK WIECZERZY PAŃSKIEJ WIECZORNA MSZA ŚWIĘTA", "WIELKI CZWARTEK WIECZERZY PAŃSKIEJ"),
    ("### DRUGA MODLITWA EUCHARYSTYCZNA", "On to, gdy do-bro-wol-nie"),
    ("### TRZECIA MODLITWA EUCHARYSTYCZNA", "On bo-wiem tej no-cy"),
    ("### CZWARTA MODLITWA EUCHARYSTYCZNA", "Kie-dy na-de-szła go-dzi-na"),
    ("### PIĄTA MODLITWA EUCHARYSTYCZNA", "On to, w noc przed swo-ją mę-ką"),
    ("### AKLAMACJE PO PRZEISTOCZENIU", "AKLAMACJE PO PRZEISTOCZENIU"),
    ("#### AKLAMACJA PIERWSZA", "AKLAMACJA PIERWSZA"),
    ("#### AKLAMACJA DRUGA", "AKLAMACJA DRUGA"),
    ("#### AKLAMACJA TRZECIA", "AKLAMACJA TRZECIA"),
    ("#### AKLAMACJA CZWARTA", "AKLAMACJA CZWARTA"),
    ("### ZAKOŃCZENIE MODLITWY EUCHARYSTYCZNEJ", "ZAKOŃCZENIE MODLITWY EUCHARYSTYCZNEJ"),
    ("## MELODIE DO WYBORU", "MELODIE DO WYBORU"),
    ("### OBRZĘDY WSTĘPNE", "OBRZĘDY WSTĘPNE"),
    ("### KOLEKTA, MODLITWA NAD DARAMI, MODLITWA PO KOMUNII", "KOLEKTA, MODLITWA NAD DARAMI, MODLITWA PO KOMUNII Módl-my"),
    ("### OBRZĘDY KOMUNII", "OBRZĘDY KOMUNII"),
    ("#### INNE WPROWADZENIA DO WYBORU", "INNE WPROWADZENIA DO WYBORU"),
    ("> W ADWENCIE", "W ADWENCIE"),
    ("> W OKRESIE NARODZENIA PAŃSKIEGO", "W OKRESIE NARODZENIA PAŃSKIEGO"),
    ("> W WIELKIM POŚCIE", "W WIELKIM POŚCIE"),
    ("> W OKRESIE WIELKANOCNYM", "W OKRESIE WIELKANOCNYM"),
    ("> W OKRESIE ZWYKŁYM", "W OKRESIE ZWYKŁYM"),
    ("> PRZY CHRZCIE DZIECI", "PRZY CHRZCIE DZIECI"),
    ("### OBRZĘDY ZAKOŃCZENIA", "OBRZĘDY ZAKOŃCZENIA"),
    ("### BŁOGOSŁAWIEŃSTWO PONTYFIKALNE", "BŁOGOSŁAWIEŃSTWO PONTYFIKALNE"),
]


def clean_noise(text: str) -> str:
    text = re.sub(r"\s*Melodie (mszalne|do wyboru)\s*(\(\d{1,3}\))?\s*", "\n", text, flags=re.I)
    text = re.sub(r"\s+\(\d{1,3}\)\s*", "\n", text)
    text = re.sub(r"\s+\[\^\d+\]", "", text)
    text = re.sub(r"\s*>\s*\(\d{1,3}\)\s*", "", text)
    text = text.replace("\uf058", "†")
    return text.strip()


def split_kw(line: str) -> list[str]:
    parts = re.split(r"(?=\*\*[KW]\.\*\*)", line)
    out: list[str] = []
    for part in parts:
        part = part.strip()
        if not part:
            continue
        if part.startswith("B."):
            out.append("**K.** " + part[2:].strip())
        else:
            out.append(part)
    return out


def split_merged_kw_lines(text: str) -> list[str]:
    lines: list[str] = []
    for raw in text.splitlines():
        raw = raw.strip()
        if not raw:
            lines.append("")
            continue
        if raw.count("**K.**") + raw.count("**W.**") > 1:
            lines.extend(split_kw(raw))
        else:
            lines.append(raw)
    return lines


def extract_section(blob: str, start: str, end: str | None = None) -> str:
    i = blob.find(start)
    if i < 0:
        return ""
    i += len(start)
    if end:
        j = blob.find(end, i)
        return blob[i:j].strip() if j >= 0 else blob[i:].strip()
    return blob[i:].strip()


def build_melodie() -> list[str]:
    blob = clean_noise(ORIGINAL_MELODIE)
    lines: list[str] = []

    def add_heading(h: str) -> None:
        lines.append(h)
        lines.append("")

    def add_body(section: str) -> None:
        section = section.strip()
        if not section:
            return
        for line in split_merged_kw_lines(section):
            lines.append(line)
        lines.append("")

    add_heading("## MELODIE MSZALNE")

    kolekta = extract_section(blob, "KOLEKTA, MODLITWA NAD DARAMI, MODLITWA PO KOMUNII", "Melodie mszalne")
    add_heading("### KOLEKTA, MODLITWA NAD DARAMI, MODLITWA PO KOMUNII")
    add_body(kolekta.split("**K.** przez", 1)[0])
    add_body("**K.** przez" + kolekta.split("**K.** przez", 1)[1] if "**K.** przez" in kolekta else "")

    przez = extract_section(blob, "**K.** Przez Chry-stu-sa", "On to w dzień przed mę-ką")
    add_body(przez)

    add_heading("### PIERWSZA MODLITWA EUCHARYSTYCZNA")
    first = extract_section(blob, "On to w dzień przed mę-ką, wziął chleb", "Melodie mszalne (9)")
    add_body(first)
    first2 = extract_section(blob, "Po-dob-nie po wie-cze-rzy wziął ten prze-sław-ny kie-lich", "Melodie mszalne")
    add_body(first2.split("WIELKI CZWARTEK")[0])

    add_heading("### WIELKI CZWARTEK WIECZERZY PAŃSKIEJ WIECZORNA MSZA ŚWIĘTA")
    wc = extract_section(blob, "WIELKI CZWARTEK WIECZERZY PAŃSKIEJ", "Melodie mszalne (12)")
    wc = wc.replace("WIELKI CZWARTEK WIECZERZY PAŃSKIEJ WIECZORNA MSZA ŚWIĘTA", "", 1).strip()
    add_body(wc)

    add_heading("### DRUGA MODLITWA EUCHARYSTYCZNA")
    add_body(extract_section(blob, "On to, gdy do-bro-wol-nie", "Melodie mszalne (13)"))

    add_heading("### TRZECIA MODLITWA EUCHARYSTYCZNA")
    add_body(extract_section(blob, "On bo-wiem tej no-cy", "(14)"))

    add_heading("### CZWARTA MODLITWA EUCHARYSTYCZNA")
    fourth = extract_section(blob, "Kie-dy na-de-szła go-dzi-na", "Melodie mszalne (15)")
    add_body(fourth)
    add_body(extract_section(blob, "Po-dob-nie wziął kie-lich na-peł-nio-ny", "(16)"))

    add_heading("### PIĄTA MODLITWA EUCHARYSTYCZNA")
    add_body(extract_section(blob, "On to, w noc przed swo-ją mę-ką", "Melodie mszalne (17)"))

    add_heading("### AKLAMACJE PO PRZEISTOCZENIU")
    add_heading("#### AKLAMACJA PIERWSZA")
    add_body(extract_section(blob, "AKLAMACJA PIERWSZA", "AKLAMACJA DRUGA").replace("AKLAMACJA PIERWSZA", ""))
    add_heading("#### AKLAMACJA DRUGA")
    add_body(extract_section(blob, "AKLAMACJA DRUGA", "AKLAMACJA TRZECIA").replace("AKLAMACJA DRUGA", ""))
    add_heading("#### AKLAMACJA TRZECIA")
    add_body(extract_section(blob, "AKLAMACJA TRZECIA", "AKLAMACJA CZWARTA").replace("AKLAMACJA TRZECIA", ""))
    add_heading("#### AKLAMACJA CZWARTA")
    add_body(extract_section(blob, "AKLAMACJA CZWARTA", "ZAKOŃCZENIE").replace("AKLAMACJA CZWARTA", ""))

    add_heading("### ZAKOŃCZENIE MODLITWY EUCHARYSTYCZNEJ")
    add_body(extract_section(blob, "Przez Chry-stu-sa, z Chry-stu-sem", "MELODIE DO WYBORU"))

    add_heading("## MELODIE DO WYBORU")
    add_heading("### OBRZĘDY WSTĘPNE")
    add_body(extract_section(blob, "OBRZĘDY WSTĘPNE", "Melodie do wyboru"))

    add_heading("### KOLEKTA, MODLITWA NAD DARAMI, MODLITWA PO KOMUNII")
    add_body(extract_section(blob, "KOLEKTA, MODLITWA NAD DARAMI, MODLITWA PO KOMUNII Módl-my", "OBRZĘDY KOMUNII"))

    add_heading("### OBRZĘDY KOMUNII")
    add_body(extract_section(blob, "Po-u-cze-ni przez Zba-wi-cie-la", "INNE WPROWADZENIA"))
    add_heading("#### INNE WPROWADZENIA DO WYBORU")
    intro = extract_section(blob, "INNE WPROWADZENIA DO WYBORU", "OBRZĘDY ZAKOŃCZENIA")
    for title in (
        "W ADWENCIE",
        "W OKRESIE NARODZENIA PAŃSKIEGO",
        "W WIELKIM POŚCIE",
        "W OKRESIE WIELKANOCNYM",
        "W OKRESIE ZWYKŁYM",
        "PRZY CHRZCIE DZIECI",
    ):
        chunk = extract_section(intro, title, None)
        nxt_titles = [t for t in (
            "W ADWENCIE", "W OKRESIE NARODZENIA PAŃSKIEGO", "W WIELKIM POŚCIE",
            "W OKRESIE WIELKANOCNYM", "W OKRESIE ZWYKŁYM", "PRZY CHRZCIE DZIECI",
        ) if t != title]
        for nt in nxt_titles:
            if nt in chunk:
                chunk = chunk.split(nt, 1)[0]
        chunk = chunk.replace(title, "", 1).strip()
        lines.append(f"> {title}")
        lines.append("")
        if chunk:
            lines.append(chunk)
            lines.append("")

    add_heading("### OBRZĘDY ZAKOŃCZENIA")
    add_body(extract_section(blob, "OBRZĘDY ZAKOŃCZENIA", "BŁOGOSŁAWIEŃSTWO"))

    add_heading("### BŁOGOSŁAWIEŃSTWO PONTYFIKALNE")
    blog = extract_section(blob, "BŁOGOSŁAWIEŃSTWO PONTYFIKALNE", None)
    blog = blog.replace("BŁOGOSŁAWIEŃSTWO PONTYFIKALNE", "").strip()
    add_body(blog)

    return lines


def build_preface(lines_src: list[str]) -> list[str]:
    start = next(i for i, l in enumerate(lines_src) if l.startswith("## WYKAZ PREFACJI"))
    blob = "\n".join(lines_src[start:])
    blob = re.sub(r"^##\s+#\s*$", "", blob, flags=re.M)
    blob = re.sub(r"^##\s+###\s+", "### ", blob, flags=re.M)
    blob = re.sub(r"\n\d+\.\s*\n", "\n", blob)
    blob = re.sub(r"\*\*K\.\*\*\s+\d+\.", "", blob)
    blob = re.sub(r"\*\*W\.\*\*\s+Postu:", "W. Postu:", blob)
    blob = re.sub(r"\s+Wykaz prefacji\s*", "\n", blob, flags=re.I)
    blob = re.sub(r"\[\^\d+\]", "", blob)
    return [l for l in blob.splitlines() if l.strip() != "##"]


def main() -> None:
    current = TARGET.read_text(encoding="utf-8").splitlines()
    rites_end = next(i for i, l in enumerate(current) if l == "## MELODIE MSZALNE")
    index_start = next(i for i, l in enumerate(current) if l == "## ALFABETYCZNY SKOROWIDZ DNI LITURGICZNYCH")

    front = current[:rites_end]
    index_and_preface = build_preface(current[index_start:])

    out = front + [""] + build_melodie() + [""] + index_and_preface
    # collapse excessive blank lines
    cleaned: list[str] = []
    blank = 0
    for line in out:
        if not line.strip():
            blank += 1
            if blank <= 1:
                cleaned.append("")
            continue
        blank = 0
        cleaned.append(line.rstrip())

    TARGET.write_text("\n".join(cleaned).rstrip() + "\n", encoding="utf-8")
    print(f"Wrote {len(cleaned)} lines to {TARGET}")


if __name__ == "__main__":
    main()
