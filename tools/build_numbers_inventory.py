#!/usr/bin/env python3
"""Build a census of every numeric token written under corpus/.

The census reads every file under ``corpus/`` (including
``corpus/reference/``), finds numeric tokens on every active Markdown line,
and writes two files:

- ``docs/reports/numbers-inventory.md`` for a reader;
- ``docs/reports/numbers-inventory.json`` with the complete token list and
  the totals pinned by ``tests/test_numbers_inventory.py``.

Numbers inside YAML front matter and fenced code blocks are ignored. Numbers
inside Markdown tables are content and are kept. No corpus file is changed.

Token shapes found by the scanner:
  - integers and decimals (dot or comma decimal separator);
  - thousands separators (comma groups, or dot groups with a decimal comma);
  - percentages (``%`` or ``pp``);
  - ranges joined by an en dash (``80-90`` with U+2013);
  - values with an attached unit (for example ``GWh``, ``tCO2e``,
    ``Mt CO2eq``, ``m²``, ``EUR``, ``CHF``, ``Gbps``, ``kWh``), including
    compound units written with ``/`` or ``per``;
  - monetary amounts, with a currency code/symbol before or after the value
    and optional thousand/million/billion/trillion/bn scale word;
  - four-digit years.

Classification rule, first match wins (one type per token):
  1. ``year``: no unit or currency, and every numeric bound is a four-digit
     integer in 1900-2100. This covers the requested 1990-2030 year range and
     keeps target years such as 2035, 2040 and 2050 as years.
  2. ``money``: a currency prefix (EUR, CHF, USD, GBP, JPY, CNY, SEK, NOK,
     DKK, CAD, AUD, NZD, EUR-symbol, dollar or pound) or currency unit.
  3. ``percentage``: the unit is ``%``, ``pp``, or starts with ``%``
     (for example ``%/yr`` or ``% per year``).
  4. ``ratio``: the unit contains ``/`` or `` per `` (for example
     ``kgCO2e/kWh`` or ``kWh per GB``), or is ``x``, ``times``, ``fold`` or
     ``×``.
  5. ``emissions``: the base unit is a greenhouse-gas mass unit such as
     ``tCO2e``, ``MtCO2e``, ``MtCO2eq``, ``kgCO2e``, ``tCO2`` or ``CO2e``.
  6. ``energy``: the base unit is an energy or power unit: Wh, kWh, MWh, GWh,
     TWh, PWh, W, kW, MW, GW, TW or PW.
  7. ``count``: every numeric bound is an integer, and the token has no unit
     or has a time count unit (year, month, day, hour, week, minute, second).
  8. ``other``: everything else (for example bare decimals, temperatures,
     areas, data rates, material mass units and non-year four-digit numbers).

Normalisation: thousands separators are removed, a comma decimal separator
becomes a dot, trailing fractional zeros are dropped, scale words are
applied, and an en-dash range becomes ``lower-upper`` with an ASCII hyphen.
An attached leading minus sign is kept.

Every active Markdown line is scanned, including headings, lists, inline code,
links, citations and table rows. Only front matter and fenced code blocks are
skipped. ``column`` is the 1-based character position of the token start (or
of its currency prefix/sign) in the original line.

Usage:
    python3 tools/build_numbers_inventory.py           # write both outputs
    python3 tools/build_numbers_inventory.py --check   # exit 1 if stale
"""

from __future__ import annotations

import argparse
import collections
import json
import re
import sys
from decimal import Decimal, localcontext
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CORPUS_DIR = ROOT / "corpus"
REPORT_MD = ROOT / "docs" / "reports" / "numbers-inventory.md"
REPORT_JSON = ROOT / "docs" / "reports" / "numbers-inventory.json"

TYPES = (
    "year",
    "percentage",
    "emissions",
    "energy",
    "money",
    "count",
    "ratio",
    "other",
)
SENTENCE_LIMIT = 220
UNDER_LIMIT = 60

# Units are deliberately an explicit, case-sensitive list: numbers followed by
# ordinary English words (for example "3 Standard") must not absorb a unit.
# Longer forms come before shorter ones.
EMISSION_UNIT = r"(?:kg|kt|Mt|Gt|mg|µg|g|t)?\s?CO(?:2|₂)(?:eq|e)?"
UNIT_ORDER = [
    EMISSION_UNIT,
    r"GWh|MWh|kWh|TWh|PWh|Wh|GW|MW|kW|TW|PW|W",
    r"Gbps|Mbps|kbps|bps|GiB|TiB|MiB|GB|TB|PB|MB|KB|GHz|MHz|Hz",
    r"km²|m²|cm²|km2|m2|cm2|km³|m³|cm³|km3|m3|cm3|km|cm|mm|m|"
    r"kg|mg|µg|g|kt|Mt|Gt|t|tonnes|tonne|tons|ton|litres|litre|liters|"
    r"liter|L|ha|hectares|hectare",
    r"years|year|yrs|yr|months|month|days|day|hours|hour|hrs|hr|"
    r"weeks|week|minutes|minute|mins|min|seconds|second|secs|sec",
    r"pp|%|x|times|fold|×|bn|thousand|million|billion|trillion",
    r"EUR|CHF|USD|GBP|JPY|CNY|SEK|NOK|DKK|CAD|AUD|NZD|€|\$|£",
    r"°C|°F",
]
UNIT_PATTERN = "|".join(UNIT_ORDER)
DENOM = r"(?:communications site|[A-Za-zµμ°²³][A-Za-z0-9µμ°²³]*(?:-[A-Za-z0-9]+)*)"

# A numeric atom: comma thousands, or dot-thousands with a decimal comma,
# or repeated dot thousands, or a plain integer / dot-or-comma decimal.
# A single dot is always read as a decimal separator, so "8.507" is 8.507.
ATOM = (
    r"(?:\d{1,3}(?:,\d{3})+(?:\.\d+)?"
    r"|\d{1,3}(?:\.\d{3})+,\d+"
    r"|\d{1,3}(?:\.\d{3}){2,}(?:,\d+)?"
    r"|\d+(?:[.,]\d+)?)"
)
NUMBER_CORE = rf"(?:{ATOM}\s*–\s*{ATOM}|{ATOM})"
CURRENCY = r"EUR|CHF|USD|GBP|JPY|CNY|SEK|NOK|DKK|CAD|AUD|NZD|€|\$|£"
TOKEN_RE = re.compile(
    rf"(?<![A-Za-z0-9_.])"
    rf"(?:(?P<currency>{CURRENCY})\s*)?"
    rf"(?P<sign>[−-])?"
    rf"(?P<number>{NUMBER_CORE})"
    rf"(?:\s*(?P<scale>(?i:thousand|million|billion|trillion|bn))\b)?"
    rf"(?:\s*(?P<unit>(?:{UNIT_PATTERN})"
    rf"(?:\s*(?:/\s*{DENOM}|\s+per\s+{DENOM}))?))?"
    rf"(?![A-Za-z0-9_])"
)

COUNT_UNITS = {
    "year",
    "years",
    "yr",
    "yrs",
    "month",
    "months",
    "day",
    "days",
    "hour",
    "hours",
    "hr",
    "hrs",
    "week",
    "weeks",
    "minute",
    "minutes",
    "min",
    "mins",
    "second",
    "seconds",
    "sec",
    "secs",
}
MONEY_UNITS = {
    "EUR",
    "CHF",
    "USD",
    "GBP",
    "JPY",
    "CNY",
    "SEK",
    "NOK",
    "DKK",
    "CAD",
    "AUD",
    "NZD",
    "€",
    "$",
    "£",
}
ENERGY_UNITS = {
    "wh",
    "kwh",
    "mwh",
    "gwh",
    "twh",
    "pwh",
    "w",
    "kw",
    "mw",
    "gw",
    "tw",
    "pw",
}
RATIO_UNITS = {"x", "times", "fold", "×"}
YEAR_MIN = 1900
YEAR_MAX = 2100

SCALE_FACTORS = {
    "thousand": 10**3,
    "million": 10**6,
    "billion": 10**9,
    "trillion": 10**12,
    "bn": 10**9,
}

FENCE_RE = re.compile(r"^\s*(`{3,}|~{3,})")
SENTENCE_END_RE = re.compile(r"[.!?]+(?=\s|$)")
ABBREVIATION_RE = re.compile(
    r"(?:^|[\s(])(?:p|pp|ch|Art|No|Nos|Fig|Tab|vs|al|e\.g|i\.e|approx|"
    r"paras?|Sec|Cap|cf|ed|eds|Vol|vol|St|Mr|Mrs|Dr|Inc|Ltd|Co|Corp)\."
    r"$",
    re.IGNORECASE,
)
INITIALISM_RE = re.compile(r"(?:[A-Za-z]\.){2,}$")


def split_active_lines(text: str) -> list[tuple[int, str]]:
    """Return (1-based line number, line) for active lines of one file.

    YAML front matter is a block that starts on line 1 with ``---`` and ends
    at the next line whose stripped text is ``---``. Fenced code blocks run
    from an opening line of at least three backticks or tildes through a
    closing fence of the same character and at least the same length. Fence
    lines and their contents are skipped; all other lines, including table
    rows, are returned unchanged.
    """

    lines = text.splitlines()
    active: list[tuple[int, str]] = []
    index = 0
    if lines and lines[0].strip() == "---":
        index = 1
        while index < len(lines) and lines[index].strip() != "---":
            index += 1
        if index < len(lines):
            index += 1
    fence: tuple[str, int] | None = None
    for number in range(index, len(lines)):
        line = lines[number]
        fence_match = FENCE_RE.match(line)
        if fence_match:
            marker = fence_match.group(1)
            if fence is None:
                fence = (marker[0], len(marker))
            elif marker[0] == fence[0] and len(marker) >= fence[1]:
                fence = None
            continue
        if fence is not None:
            continue
        active.append((number + 1, line))
    return active


def canonical_decimal(text: str) -> str:
    """Return a plain decimal string with trailing zeros removed."""

    with localcontext() as context:
        context.prec = 60
        value = Decimal(text)
        if value == 0:
            return "0"
        output = format(value, "f")
    if "." in output:
        output = output.rstrip("0").rstrip(".")
    sign = ""
    if output.startswith("-"):
        sign, output = "-", output[1:]
    if output.startswith("."):
        output = "0" + output
    if len(output) > 1 and output[0] == "0" and output[1] != ".":
        output = output.lstrip("0") or "0"
    return sign + output


def normalise_atom(text: str) -> str:
    """Normalise one number atom (thousands and decimal separators)."""

    text = text.strip()
    if "," in text and "." in text:
        if text.rfind(",") > text.rfind("."):
            text = text.replace(".", "").replace(",", ".")
        else:
            text = text.replace(",", "")
    elif "," in text:
        if re.fullmatch(r"\d{1,3}(?:,\d{3})+", text):
            text = text.replace(",", "")
        else:
            text = text.replace(",", ".")
    elif "." in text and re.fullmatch(r"\d{1,3}(?:\.\d{3}){2,}", text):
        text = text.replace(".", "")
    return canonical_decimal(text)


def normalise_number(number: str, scale: str | None = None) -> str:
    """Return the normalised value string for a numeric core and scale."""

    sign = ""
    if number[0] in "-−":
        sign, number = "-", number[1:]
    factor = SCALE_FACTORS[scale.lower()] if scale else 1

    def scaled(atom: str) -> str:
        value = normalise_atom(atom)
        if factor == 1:
            return value
        with localcontext() as context:
            context.prec = 60
            return canonical_decimal(str(Decimal(value) * factor))

    if "–" in number:
        lower, upper = number.split("–", 1)
        output = scaled(lower) + "-" + scaled(upper)
    else:
        output = scaled(number)
    return sign + output


INTEGER_ATOM_RE = re.compile(
    r"(?:\d+|\d{1,3}(?:,\d{3})+|\d{1,3}(?:\.\d{3}){2,})"
)


def is_integer_core(number: str) -> bool:
    """True when every bound is an integer, with thousands allowed."""

    clean = number.lstrip("−-")
    parts = clean.split("–") if "–" in clean else [clean]
    return all(INTEGER_ATOM_RE.fullmatch(part.strip()) is not None for part in parts)


def is_year_core(number: str) -> bool:
    """True when every bound is a four-digit year in the year window."""

    clean = number.lstrip("−-")
    parts = clean.split("–") if "–" in clean else [clean]
    return all(
        re.fullmatch(r"\d{4}", part.strip()) is not None
        and YEAR_MIN <= int(part) <= YEAR_MAX
        for part in parts
    )


def classify(number: str, unit: str, currency: str) -> str:
    """Return one type for a token using the ordered rule in the docstring."""

    if not unit and not currency and is_year_core(number):
        return "year"
    if currency or unit in MONEY_UNITS:
        return "money"
    if unit in {"%", "pp"} or unit.startswith("%"):
        return "percentage"
    base = re.split(r"\s*/\s*|\s+per\s+", unit, maxsplit=1)[0] if unit else ""
    if unit and ("/" in unit or re.search(r"\bper\b", unit) or unit in RATIO_UNITS):
        return "ratio"
    if re.fullmatch(r"(?:kg|kt|Mt|Gt|mg|µg|g|t)?CO(?:2|₂)(?:eq|e)?", base.replace(" ", "")):
        return "emissions"
    if base.lower() in ENERGY_UNITS:
        return "energy"
    if is_integer_core(number) and (not unit or unit in COUNT_UNITS):
        return "count"
    return "other"


def sentence_bounds(line: str) -> list[tuple[int, int]]:
    """Return sentence end offsets for a prose line, skipping list markers."""

    bounds: list[tuple[int, int]] = []
    for match in SENTENCE_END_RE.finditer(line):
        before = line[: match.start()]
        if re.fullmatch(r"\s*[#>*\-]*\s*\d+", before):
            # The period of a numbered list item or heading, not a sentence end.
            continue
        if match.group(0)[0] == "." and (
            ABBREVIATION_RE.search(before + ".")
            or INITIALISM_RE.search(before + ".")
        ):
            continue
        end = match.end()
        while end < len(line) and line[end] in "\"')]}’”":
            end += 1
        rest = line[end:]
        next_char = rest[len(rest) - len(rest.lstrip()) :][:1]
        if next_char and not (
            next_char.isupper()
            or next_char.isdigit()
            or next_char in "\"“'‘([{`*#_"
        ):
            continue
        bounds.append((match.start(), end))
    return bounds


def trim_sentence(text: str, raw: str) -> str:
    """Trim a sentence to a readable window around its token."""

    collapsed = re.sub(r"\s+", " ", text).strip()
    if len(collapsed) <= SENTENCE_LIMIT:
        return collapsed
    position = collapsed.find(raw)
    if position < 0:
        position = len(collapsed) // 2
    half = max(20, (SENTENCE_LIMIT - len(raw)) // 2)
    left = max(0, position - half)
    right = min(len(collapsed), position + len(raw) + half)
    if right - left < SENTENCE_LIMIT:
        left = max(0, right - SENTENCE_LIMIT)
        right = min(len(collapsed), left + SENTENCE_LIMIT)
    piece = collapsed[left:right].strip()
    if left > 0:
        piece = "..." + piece
    if right < len(collapsed):
        piece = piece + "..."
    return piece


def sentence_for(line: str, start: int, raw: str) -> str:
    """Return the sentence (or table row) that contains the token."""

    if line.lstrip().startswith("|"):
        return trim_sentence(line, raw)
    bounds = sentence_bounds(line)
    sentence_start = 0
    for _punctuation_start, end in bounds:
        if start < end:
            return trim_sentence(line[sentence_start:end], raw)
        sentence_start = end
    return trim_sentence(line[sentence_start:], raw)


def tokenise_line(line: str, relative: str, line_number: int) -> list[dict[str, object]]:
    """Return all numeric token records found on one active line."""

    rows: list[dict[str, object]] = []
    for match in TOKEN_RE.finditer(line):
        currency = match.group("currency") or ""
        number = (match.group("sign") or "") + match.group("number")
        scale = match.group("scale")
        unit = (match.group("unit") or "").strip()
        if currency and not unit:
            unit = currency
        raw = match.group(0)
        rows.append(
            {
                "file": relative,
                "line": line_number,
                "column": match.start() + 1,
                "raw": raw,
                "normalised_value": normalise_number(number, scale),
                "unit": unit,
                "type": classify(number, unit, currency),
                "sentence": sentence_for(line, match.start(), raw),
            }
        )
    return rows


def scan_corpus() -> tuple[list[dict[str, object]], list[str]]:
    """Scan every file under corpus/ and return (tokens, file paths)."""

    files = sorted(
        path for path in CORPUS_DIR.rglob("*") if path.is_file()
    )
    tokens: list[dict[str, object]] = []
    relatives: list[str] = []
    for path in files:
        relative = path.relative_to(ROOT).as_posix()
        relatives.append(relative)
        text = path.read_text(encoding="utf-8")
        for line_number, line in split_active_lines(text):
            tokens.extend(tokenise_line(line, relative, line_number))
    return tokens, relatives


def build_payload() -> tuple[dict[str, object], list[str]]:
    """Compute the JSON payload and the list of scanned files."""

    tokens, files = scan_corpus()
    by_type = collections.Counter(token["type"] for token in tokens)
    per_file = collections.Counter(token["file"] for token in tokens)
    emissions_energy = []
    for relative in files:
        counts = collections.Counter(
            token["type"] for token in tokens if token["file"] == relative
        )
        emissions = counts.get("emissions", 0)
        energy = counts.get("energy", 0)
        emissions_energy.append(
            {
                "file": relative,
                "emissions": emissions,
                "energy": energy,
                "combined": emissions + energy,
            }
        )
    emissions_energy.sort(
        key=lambda item: (
            -item["combined"],
            -item["emissions"],
            -item["energy"],
            item["file"],
        )
    )
    top = emissions_energy[:10]
    under = [relative for relative in files if per_file.get(relative, 0) < UNDER_LIMIT]
    payload: dict[str, object] = {
        "schema_version": 1,
        "source": "corpus",
        "description": (
            "Complete census of numeric tokens in active Markdown text under "
            "corpus/, excluding front matter and fenced code blocks."
        ),
        "total_tokens": len(tokens),
        "file_count": len(files),
        "by_type": {name: by_type.get(name, 0) for name in TYPES},
        "per_file": {relative: per_file.get(relative, 0) for relative in sorted(files)},
        "top_emissions_energy": top,
        "files_under_60": under,
        "tokens": tokens,
    }
    return payload, files


_LINK_RELATIVE = re.compile(r"\[([^\[\]]*)\]\((?!https?://)")


def md_cell(value: object) -> str:
    """Escape a value for a Markdown table cell.

    A link that is relative to `corpus/` dies once the same text sits in
    `docs/reports/`, so the label and its brackets are escaped and the cell
    renders as text. A link with an http or https scheme is left alone.
    """

    text = _LINK_RELATIVE.sub(r"\\[\1\\](", str(value))
    return text.replace("|", "\\|").replace("\n", " ").strip()


def render_markdown(payload: dict[str, object]) -> str:
    """Render the reader-facing Markdown report from the payload."""

    total = payload["total_tokens"]
    files = payload["per_file"]
    by_type = payload["by_type"]
    lines = [
        "# Numbers inventory",
        "",
        "Census generated by `python3 tools/build_numbers_inventory.py` from "
        "every file under `corpus/`, including `corpus/reference/`. No corpus "
        "value, wording or table was changed.",
        "",
        "## How to read this",
        "",
        "- **Scope.** Every file under `corpus/` is scanned recursively. "
        "YAML front matter and fenced code blocks are ignored; numbers inside "
        "Markdown tables are kept because tables are content. Every other "
        "active Markdown line is scanned, including headings, lists, inline "
        "code, links, citations and table rows.",
        "- **Token shapes.** Integers; decimals with a dot or a comma as "
        "decimal separator; thousands separators; percentages (`%` or `pp`); "
        "ranges joined by an en dash; values with an attached unit (`GWh`, "
        "`tCO2e`, `Mt CO2eq`, `m²`, `EUR`, `CHF`, `Gbps`, `kWh`, and similar, "
        "including `/` or `per` compound units); monetary amounts; and "
        "four-digit years. A hyphen-separated pair such as `2026-12-05` is "
        "read as separate numeric tokens; only an en dash joins a range.",
        "- **Normalisation.** Thousands separators are removed, a comma "
        "decimal separator becomes a dot, trailing fractional zeros are "
        "dropped, scale words (`thousand`, `million`, `billion`, `trillion`, "
        "`bn`) are applied, and an en-dash range is written `lower-upper` with "
        "an ASCII hyphen. An attached leading minus sign is kept. `column` is "
        "the 1-based character position of the token start in the original "
        "line.",
        "- **One type per token, first match wins.** "
        "`year`: no unit or currency, and every bound is a four-digit integer "
        "in 1900-2100 (this covers the requested 1990-2030 range and keeps "
        "target years such as 2035, 2040 and 2050 as years). "
        "`money`: currency prefix or currency unit. "
        "`percentage`: unit `%`, `pp`, or a unit starting with `%`. "
        "`ratio`: unit with `/` or `per`, or unit `x`, `times`, `fold`, `×`. "
        "`emissions`: base unit is a greenhouse-gas mass unit such as `tCO2e`, "
        "`MtCO2e`, `Mt CO2eq`, `kgCO2e`, `tCO2` or `CO2e`. "
        "`energy`: base unit is an energy or power unit (Wh, kWh, MWh, GWh, "
        "TWh, PWh, W, kW, MW, GW, TW, PW). "
        "`count`: every bound is an integer and the token has no unit or a "
        "time count unit (year, month, day, hour, week, minute, second). "
        "`other`: everything else, such as bare decimals, temperatures, areas, "
        "data rates and material mass units.",
        "- **Sentence.** The sentence field is the sentence containing the "
        "token, or the table row for a table token, trimmed around the token "
        "to at most 220 characters plus ellipses when needed.",
        "",
        "## Totals",
        "",
        f"Total numeric tokens: **{total}** across **{payload['file_count']}** "
        "files.",
        "",
        "| Type | Tokens |",
        "|---|---:|",
    ]
    for name in TYPES:
        lines.append(f"| `{name}` | {by_type[name]} |")
    lines.extend(
        [
            "",
            "## Files",
            "",
            "Totals per file, largest first (ties sorted by path).",
            "",
            "| File | Tokens |",
            "|---|---:|",
        ]
    )
    ordered_files = sorted(files.items(), key=lambda item: (-item[1], item[0]))
    for relative, count in ordered_files:
        lines.append(f"| `{md_cell(relative)}` | {count} |")
    lines.extend(
        [
            "",
            "## Ten files with the most emissions and energy tokens",
            "",
            "Ranked by combined `emissions` + `energy` tokens, then by "
            "`emissions`, `energy` and path. All files are ranked, so the "
            "table has ten rows; a zero means the file has no token of "
            "either type.",
            "",
            "| Rank | File | Emissions | Energy | Combined |",
            "|---:|---|---:|---:|---:|",
        ]
    )
    for rank, item in enumerate(payload["top_emissions_energy"], start=1):
        lines.append(
            f"| {rank} | `{md_cell(item['file'])}` | {item['emissions']} | "
            f"{item['energy']} | {item['combined']} |"
        )
    under = payload["files_under_60"]
    lines.extend(
        [
            "",
            f"## Files with fewer than {UNDER_LIMIT} tokens: every token",
            "",
            f"{len(under)} files have fewer than {UNDER_LIMIT} numeric tokens "
            "and every token in them is listed below.",
            "",
            "| File | Line | Column | Raw token | Normalised | Unit | Type | Sentence |",
            "|---|---:|---:|---|---|---|---|---|",
        ]
    )
    under_set = set(under)
    for token in payload["tokens"]:
        if token["file"] not in under_set:
            continue
        unit_cell = f"`{md_cell(token['unit'])}`" if token["unit"] else "—"
        lines.append(
            "| `{file}` | {line} | {column} | `{raw}` | `{norm}` | "
            "{unit} | `{typ}` | {sentence} |".format(
                file=md_cell(token["file"]),
                line=token["line"],
                column=token["column"],
                raw=md_cell(token["raw"]),
                norm=md_cell(token["normalised_value"]),
                unit=unit_cell,
                typ=token["type"],
                sentence=md_cell(token["sentence"]),
            )
        )
    lines.append("")
    return "\n".join(lines)


def render_json(payload: dict[str, object]) -> str:
    """Render the machine-readable JSON with deterministic formatting."""

    return json.dumps(payload, ensure_ascii=False, indent=2) + "\n"


def stale_problems(
    expected: dict[Path, str], actual: dict[Path, str | None]
) -> list[str]:
    """Return one clear message per missing or stale output file."""

    problems: list[str] = []
    for path, text in expected.items():
        try:
            relative = path.relative_to(ROOT).as_posix()
        except ValueError:
            relative = str(path)
        current = actual.get(path)
        if current is None:
            problems.append(f"{relative}: missing; run python3 tools/build_numbers_inventory.py")
        elif current != text:
            problems.append(f"{relative}: out of date; run python3 tools/build_numbers_inventory.py")
    return problems


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="compare both outputs with a fresh build; exit 1 if stale",
    )
    args = parser.parse_args(argv)
    payload, _files = build_payload()
    expected = {
        REPORT_MD: render_markdown(payload),
        REPORT_JSON: render_json(payload),
    }
    if args.check:
        actual: dict[Path, str | None] = {}
        for path in expected:
            try:
                actual[path] = path.read_text(encoding="utf-8")
            except FileNotFoundError:
                actual[path] = None
        problems = stale_problems(expected, actual)
        if problems:
            for problem in problems:
                print(f"STALE: {problem}", file=sys.stderr)
            return 1
        print("OK: numbers inventory matches a fresh build")
        return 0
    for path, text in expected.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        print(f"wrote {path.relative_to(ROOT).as_posix()}")
    print(
        f"OK: {payload['total_tokens']} tokens across {payload['file_count']} files"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
