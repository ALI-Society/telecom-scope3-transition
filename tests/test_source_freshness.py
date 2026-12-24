"""Guard for the read-only source-freshness register.

The committed Markdown and JSON must equal the output of
tools/check_source_freshness.py, the two lists must stay ordered by
downstream values, and the age and numeric-passage helpers are checked
on synthetic inputs.  The test changes no data file.
"""

from __future__ import annotations

import json
import sys
import unittest
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import check_source_freshness as sf  # noqa: E402


class SourceFreshnessTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = sf.build()
        cls.md = (ROOT / "docs/reports/source-freshness.md").read_text(encoding="utf-8")
        cls.json_text = (ROOT / "docs/reports/source-freshness.json").read_text(encoding="utf-8")

    def test_reports_match_tool_output(self):
        self.assertEqual(self.md, sf.render_markdown(self.data))
        self.assertEqual(self.json_text, sf.render_json(self.data))
        self.assertEqual(json.loads(self.json_text), self.data)
        self.assertIn(sf.BASE_SHA, self.md)
        self.assertEqual(self.data["base_main_sha"], sf.BASE_SHA)
        self.assertEqual(self.data["reference_date"], sf.REFERENCE_DATE)
        self.assertEqual(self.data["cutoff_date"], sf.CUTOFF_DATE)
        self.assertIn("Reference date: **2026-12-22**", self.md)
        self.assertIn("## List 1: sources older than 18 months", self.md)
        self.assertIn("## List 2: sources with an ambiguous fiscal period", self.md)

    def test_totals_recompute_and_known_counts(self):
        sf.validate(self.data)
        summary = self.data["summary"]
        self.assertEqual(summary["listed_entries"], 99)
        self.assertEqual(summary["dependency_identities_total"], 106)
        self.assertEqual(summary["zero_dependency_identities"], 7)
        self.assertEqual(summary["source_cards_covered"], 107)
        self.assertEqual(summary["older_than_18_months"], 43)
        self.assertEqual(summary["ambiguous_fiscal_period"], 34)
        self.assertEqual(summary["in_both_lists"], 5)
        self.assertEqual(summary["in_at_least_one_list"], 72)
        self.assertEqual(summary["distinct_sourced_company_cells"], 256)
        downstream = summary["downstream"]
        self.assertEqual(downstream["ledger_rows"], 161)
        self.assertEqual(downstream["company_cells"], 266)
        self.assertEqual(downstream["prose_passages"], 316)
        self.assertEqual(downstream["total"], 743)
        self.assertEqual(
            self.data["zero_dependency_omitted"],
            [
                "IEA",
                "IFRS-TRANSITION-GUIDANCE",
                "ITU-L1037",
                "ITU-L1390",
                "ITU-L1450",
                "SBTI-CNZS-V2-TOR-2026",
                "WORLD-BANK-GREENTEL",
            ],
        )

    def test_lists_are_ordered_and_match_flags(self):
        by_id = {item["id"]: item for item in self.data["entries"]}
        for list_name, flag in (
            ("older_than_18_months", "older_than_18_months"),
            ("ambiguous_fiscal_period", "period_ambiguous"),
        ):
            listed = self.data["lists"][list_name]
            self.assertEqual(listed, [item["id"] for item in self.data["entries"] if item[flag]])
            totals = [by_id[entry_id]["downstream"]["total"] for entry_id in listed]
            self.assertEqual(totals, sorted(totals, reverse=True))
            for left, right in zip(listed, listed[1:]):
                if by_id[left]["downstream"]["total"] == by_id[right]["downstream"]["total"]:
                    self.assertLess(left, right)
        for item in self.data["entries"]:
            expected_old = date.fromisoformat(item["anchor_date"]) < date.fromisoformat(sf.CUTOFF_DATE)
            self.assertEqual(item["older_than_18_months"], expected_old)
            self.assertEqual(item["period_ambiguous"], bool(item["ambiguity_reasons"]))
            self.assertTrue(item["document_type"])
            self.assertTrue(item["stated_period"])
            self.assertTrue(item["anchor_basis"])
        overlap = set(self.data["lists"]["older_than_18_months"]) & set(
            self.data["lists"]["ambiguous_fiscal_period"]
        )
        self.assertEqual(
            overlap,
            {
                "TIM-SR-2023",
                "TELEFONICA-AR-2023",
                "DT-AR-2024",
                "TIM-AR-2024",
                "VODAFONE-ESG-2025",
            },
        )
        top_old = [by_id[entry_id] for entry_id in self.data["lists"]["older_than_18_months"][:3]]
        self.assertEqual(
            [(item["id"], item["downstream"]["total"]) for item in top_old],
            [("GHGP-S3", 34), ("BT-AR-2025", 26), ("VODAFONE-AR-2025", 24)],
        )

    def test_pure_helpers(self):
        self.assertEqual(sf.age_months("2025-06-15", "2026-12-22"), 18.2)
        self.assertEqual(sf.age_months("2025-07-01", "2026-12-22"), 17.7)
        self.assertEqual(sf.age_months("2026-12-22", "2026-12-22"), 0.0)
        self.assertTrue(sf.line_has_numeric_outside_citations("The RAN uses 23% of energy [GHGP-S3, p. 2]."))
        self.assertFalse(sf.line_has_numeric_outside_citations("Published in 2025 [GHGP-S3, p. 2]."))
        self.assertFalse(sf.line_has_numeric_outside_citations("See the figure [GHGP-S3, p. 23]."))
        self.assertFalse(
            sf.line_has_numeric_outside_citations(
                "See <https://example.org/2024/report.pdf> [GHGP-S3]."
            )
        )
        self.assertEqual(
            sf.period_reasons({"reference_years": [2025], "document_year": 2026}),
            ["figure reference year 2025 differs from document year 2026"],
        )
        self.assertEqual(
            sf.period_reasons({"reference_years": [2025], "document_year": 2025}),
            [],
        )


if __name__ == "__main__":
    unittest.main()
