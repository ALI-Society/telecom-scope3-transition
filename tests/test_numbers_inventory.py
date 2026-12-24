#!/usr/bin/env python3
"""Pin the numbers inventory and prove the report and JSON cannot go stale.

The expected values live in one place only: ``EXPECTED`` below. The test reads
the totals from ``docs/reports/numbers-inventory.json`` (the machine-readable
companion to the Markdown report) and compares them with the pinned values. A
failure names the changed total, the file it was read from, and the expected
and actual values, so a change in the census becomes a visible decision. The
``--check`` subprocess test proves the generated Markdown report and JSON are
fresh, and the synthetic cases prove a stale or missing output fails with a
clear message.

Offline. The test reads committed files and runs the tool with ``--check``; it
does not regenerate the outputs.
"""

from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import build_numbers_inventory as inv

TOOL = ROOT / "tools" / "build_numbers_inventory.py"
REPORT_JSON = ROOT / "docs" / "reports" / "numbers-inventory.json"
REPORT_MD = ROOT / "docs" / "reports" / "numbers-inventory.md"
JSON_NAME = "docs/reports/numbers-inventory.json"

# --------------------------------------------------------------------------
# The expected values. Update only after checking by hand why a number
# changed.
# --------------------------------------------------------------------------
EXPECTED = {
    "total_tokens": 6694,
    "by_type": {
        "year": 1537,
        "percentage": 564,
        "emissions": 140,
        "energy": 20,
        "money": 11,
        "count": 4085,
        "ratio": 51,
        "other": 286,
    },
    "per_file": {
        "corpus/00-telecom-value-chain.md": 166,
        "corpus/01-scopes-boundaries-consolidation.md": 150,
        "corpus/02-scope3-categories.md": 134,
        "corpus/03-data-quality-uncertainty.md": 70,
        "corpus/04-emission-factors.md": 60,
        "corpus/05-cat1-purchased-goods-services.md": 56,
        "corpus/06-cat2-capital-goods.md": 46,
        "corpus/07-cat3-fuel-energy-related.md": 66,
        "corpus/08-other-upstream.md": 76,
        "corpus/09-downstream-non-use.md": 70,
        "corpus/10-cat11-use-of-sold-products.md": 69,
        "corpus/11-cat15-investments.md": 64,
        "corpus/12-network-energy-efficiency.md": 46,
        "corpus/13-renewables-self-generation.md": 92,
        "corpus/14-circular-economy.md": 69,
        "corpus/15-supplier-engagement.md": 66,
        "corpus/16-target-setting-sbti.md": 186,
        "corpus/17-transition-plan-frameworks.md": 62,
        "corpus/18-transition-plan-components.md": 56,
        "corpus/19-measurement-workflow.md": 119,
        "corpus/20-calculation-recipes.md": 114,
        "corpus/21-enablement-avoided-emissions.md": 30,
        "corpus/22-csrd-esrs-2026.md": 541,
        "corpus/23-esrs-e1-1-transition-plan.md": 195,
        "corpus/24-data-centres-ai-demand.md": 230,
        "corpus/reference/bibliography.md": 876,
        "corpus/reference/company-data-cards.md": 2038,
        "corpus/reference/glossary.md": 73,
        "corpus/reference/verification.md": 874,
    },
}


def read_report() -> dict:
    """Return the committed JSON report."""

    return json.loads(REPORT_JSON.read_text(encoding="utf-8"))


def count_problems(actual: dict, expected: dict | None = None) -> list[str]:
    """Return one clear message per changed total. Pure."""

    if expected is None:
        expected = EXPECTED
    problems: list[str] = []
    actual_total = actual.get("total_tokens")
    if actual_total != expected["total_tokens"]:
        problems.append(
            "total_tokens changed in %s: expected %d, got %s"
            % (JSON_NAME, expected["total_tokens"], actual_total)
        )
    actual_by_type = actual.get("by_type", {})
    for name in inv.TYPES:
        wanted = expected["by_type"][name]
        if name not in actual_by_type:
            problems.append(
                "by_type[%s] missing from %s: expected %d"
                % (name, JSON_NAME, wanted)
            )
        elif actual_by_type[name] != wanted:
            problems.append(
                "by_type[%s] changed in %s: expected %d, got %d"
                % (name, JSON_NAME, wanted, actual_by_type[name])
            )
    for name in sorted(set(actual_by_type) - set(inv.TYPES)):
        problems.append(
            "by_type[%s] is not a known type in %s: got %d"
            % (name, JSON_NAME, actual_by_type[name])
        )
    actual_per_file = actual.get("per_file", {})
    for name in sorted(set(expected["per_file"]) | set(actual_per_file)):
        if name not in expected["per_file"]:
            problems.append(
                "per_file[%s] is unexpected in %s: got %s"
                % (name, JSON_NAME, actual_per_file[name])
            )
        elif name not in actual_per_file:
            problems.append(
                "per_file[%s] missing from %s: expected %d"
                % (name, JSON_NAME, expected["per_file"][name])
            )
        elif actual_per_file[name] != expected["per_file"][name]:
            problems.append(
                "per_file[%s] changed in %s: expected %d, got %d"
                % (
                    name,
                    JSON_NAME,
                    expected["per_file"][name],
                    actual_per_file[name],
                )
            )
    return problems


class NumbersInventoryTest(unittest.TestCase):
    def setUp(self):
        self.report = read_report()

    def test_the_json_pins_match_current_report(self):
        problems = count_problems(self.report)
        self.assertEqual(
            problems,
            [],
            "numbers inventory changed; check the cause by hand, then update "
            "EXPECTED in tests/test_numbers_inventory.py:\n" + "\n".join(problems),
        )

    def test_totals_reconcile_with_the_token_list(self):
        total = self.report["total_tokens"]
        self.assertEqual(
            total,
            len(self.report["tokens"]),
            "total_tokens must equal the number of records in tokens",
        )
        self.assertEqual(
            total,
            sum(self.report["by_type"].values()),
            "total_tokens must equal the sum of by_type",
        )
        self.assertEqual(
            total,
            sum(self.report["per_file"].values()),
            "total_tokens must equal the sum of per_file",
        )
        self.assertEqual(
            len(self.report["per_file"]),
            self.report["file_count"],
            "per_file must have one entry per scanned file",
        )

    def test_report_and_json_are_not_stale(self):
        run = subprocess.run(
            [sys.executable, str(TOOL), "--check"],
            cwd=str(ROOT),
            capture_output=True,
            text=True,
        )
        self.assertEqual(run.returncode, 0, run.stdout + run.stderr)

    def test_the_markdown_report_has_the_required_sections_and_full_table(self):
        text = REPORT_MD.read_text(encoding="utf-8")
        for heading in (
            "## How to read this",
            "## Totals",
            "## Files",
            "## Ten files with the most emissions and energy tokens",
            "## Files with fewer than 60 tokens: every token",
        ):
            self.assertIn(
                heading,
                text,
                "docs/reports/numbers-inventory.md is missing section %r" % heading,
            )
        under = [
            name
            for name, count in self.report["per_file"].items()
            if count < 60
        ]
        expected_rows = sum(self.report["per_file"][name] for name in under)
        section = text.split(
            "## Files with fewer than 60 tokens: every token", 1
        )[1]
        rows = [
            line
            for line in section.splitlines()
            if line.startswith("| `corpus/")
        ]
        self.assertEqual(
            len(rows),
            expected_rows,
            "the full table must list every token (%d rows) of the files "
            "with fewer than 60 tokens, found %d"
            % (expected_rows, len(rows)),
        )

    def test_a_changed_count_is_reported_with_file_and_values(self):
        changed = json.loads(json.dumps(self.report))
        changed["total_tokens"] += 1
        changed["by_type"]["year"] += 1
        name = "corpus/00-telecom-value-chain.md"
        changed["per_file"][name] += 1
        problems = count_problems(changed)
        joined = "\n".join(problems)
        self.assertIn("total_tokens changed in %s" % JSON_NAME, joined)
        self.assertIn("by_type[year] changed in %s" % JSON_NAME, joined)
        self.assertIn("per_file[%s] changed in %s" % (name, JSON_NAME), joined)
        self.assertIn("expected %d" % EXPECTED["total_tokens"], joined)
        self.assertIn("got %d" % (EXPECTED["total_tokens"] + 1), joined)

    def test_a_stale_or_missing_output_is_reported_with_clear_message(self):
        expected = {REPORT_MD: "fresh markdown", REPORT_JSON: "fresh json"}
        problems = inv.stale_problems(
            expected,
            {REPORT_MD: "old markdown", REPORT_JSON: None},
        )
        self.assertEqual(len(problems), 2, problems)
        self.assertEqual(
            problems[0],
            "docs/reports/numbers-inventory.md: out of date; "
            "run python3 tools/build_numbers_inventory.py",
        )
        self.assertEqual(
            problems[1],
            "docs/reports/numbers-inventory.json: missing; "
            "run python3 tools/build_numbers_inventory.py",
        )


def tokens_for(line: str) -> list[dict]:
    return inv.tokenise_line(line, "synthetic.md", 1)


def by_raw(line: str) -> dict[str, dict]:
    return {token["raw"]: token for token in tokens_for(line)}


class TokenizerTest(unittest.TestCase):
    def test_front_matter_and_fences_are_skipped_and_tables_are_kept(self):
        text = (
            "---\n"
            "title: 2024\n"
            "---\n"
            "Table:\n"
            "| Year | Value |\n"
            "|---|---|\n"
            "| 2024 | 12.5 kWh |\n"
            "```text\n"
            "99 GWh\n"
            "```\n"
            "After 7%.\n"
        )
        active = inv.split_active_lines(text)
        self.assertEqual([number for number, _line in active], [4, 5, 6, 7, 11])
        raws = [
            token["raw"]
            for number, line in active
            for token in inv.tokenise_line(line, "synthetic.md", number)
        ]
        self.assertEqual(raws, ["2024", "12.5 kWh", "7%"])
        self.assertNotIn("99 GWh", raws)

    def test_ranges_decimals_separators_and_unusual_units(self):
        line = (
            "Ranges 80–90% and 10–20 MtCO2e; decimals 1,5 and 8.507; "
            "thousands 1,234.56, 1.234.567 and 1,000 employees."
        )
        found = by_raw(line)
        self.assertEqual(found["80–90%"]["normalised_value"], "80-90")
        self.assertEqual(found["80–90%"]["unit"], "%")
        self.assertEqual(found["80–90%"]["type"], "percentage")
        self.assertEqual(found["10–20 MtCO2e"]["normalised_value"], "10-20")
        self.assertEqual(found["10–20 MtCO2e"]["unit"], "MtCO2e")
        self.assertEqual(found["10–20 MtCO2e"]["type"], "emissions")
        self.assertEqual(found["1,5"]["normalised_value"], "1.5")
        self.assertEqual(found["8.507"]["normalised_value"], "8.507")
        self.assertEqual(found["1,234.56"]["normalised_value"], "1234.56")
        self.assertEqual(found["1.234.567"]["normalised_value"], "1234567")
        self.assertEqual(found["1.234.567"]["type"], "count")
        self.assertEqual(found["1,000"]["normalised_value"], "1000")
        self.assertEqual(found["1,000"]["type"], "count")

    def test_money_units_years_ratios_and_signs(self):
        line = (
            "EUR 450 million, CHF 159, 5 GWh, 4 tCO2e, 3 Mt CO2eq, "
            "2 m², 7 Gbps, 6 kWh, 9 EUR, 2024, 2040, 4x, 2.7 times, "
            "0.13 kWh/GB, 130 tCO2e/GWh, 1.5°C, −55% and -13%."
        )
        found = by_raw(line)
        self.assertEqual(found["EUR 450 million"]["normalised_value"], "450000000")
        self.assertEqual(found["EUR 450 million"]["unit"], "EUR")
        self.assertEqual(found["EUR 450 million"]["type"], "money")
        self.assertEqual(found["CHF 159"]["normalised_value"], "159")
        self.assertEqual(found["CHF 159"]["type"], "money")
        self.assertEqual(found["5 GWh"]["unit"], "GWh")
        self.assertEqual(found["5 GWh"]["type"], "energy")
        self.assertEqual(found["4 tCO2e"]["type"], "emissions")
        self.assertEqual(found["3 Mt CO2eq"]["unit"], "Mt CO2eq")
        self.assertEqual(found["3 Mt CO2eq"]["type"], "emissions")
        self.assertEqual(found["2 m²"]["unit"], "m²")
        self.assertEqual(found["7 Gbps"]["unit"], "Gbps")
        self.assertEqual(found["6 kWh"]["type"], "energy")
        self.assertEqual(found["9 EUR"]["type"], "money")
        self.assertEqual(found["2024"]["type"], "year")
        self.assertEqual(found["2040"]["type"], "year")
        self.assertEqual(found["4x"]["type"], "ratio")
        self.assertEqual(found["2.7 times"]["type"], "ratio")
        self.assertEqual(found["0.13 kWh/GB"]["type"], "ratio")
        self.assertEqual(found["130 tCO2e/GWh"]["type"], "ratio")
        self.assertEqual(found["1.5°C"]["unit"], "°C")
        self.assertEqual(found["1.5°C"]["type"], "other")
        self.assertEqual(found["−55%"]["normalised_value"], "-55")
        self.assertEqual(found["−55%"]["type"], "percentage")
        self.assertEqual(found["-13%"]["normalised_value"], "-13")
        self.assertEqual(found["-13%"]["type"], "percentage")

    def test_sentence_is_trimmed_and_citations_do_not_split_p_abbreviations(self):
        line = "The report 2030 cites [REF-2024, p. 14] and ends."
        found = by_raw(line)
        self.assertIn("p. 14", found["2030"]["sentence"])
        self.assertLessEqual(len(found["2030"]["sentence"]), inv.SENTENCE_LIMIT + 10)


if __name__ == "__main__":
    unittest.main()
