"""Guard for the read-only company-card source-coverage census.

The committed Markdown and JSON must equal the output of
tools/check_source_coverage.py, the totals must recompute from the cell
list, and value-with-no-source must stay separate from n.d. cells.  The
pure classification tests use synthetic inputs; they change no data file.
"""

from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import check_source_coverage as sc  # noqa: E402


class SourceCoverageTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = sc.build()
        cls.md = (ROOT / "docs/reports/source-coverage.md").read_text(encoding="utf-8")
        cls.json_text = (ROOT / "docs/reports/source-coverage.json").read_text(encoding="utf-8")

    def test_reports_match_tool_output(self):
        self.assertEqual(self.md, sc.render_markdown(self.data))
        self.assertEqual(self.json_text, sc.render_json(self.data))
        self.assertEqual(json.loads(self.json_text), self.data)
        self.assertIn(sc.BASE_SHA, self.md)
        self.assertEqual(self.data["base_main_sha"], sc.BASE_SHA)
        self.assertIn("## Totals", self.md)
        self.assertIn("## Per-company table", self.md)
        self.assertIn("## Gap list (per company)", self.md)
        self.assertIn("value_no_source", self.json_text)

    def test_totals_recompute_and_known_counts(self):
        sc.validate(self.data)
        summary = self.data["summary"]
        states = summary["states"]
        self.assertEqual(summary["companies"], 11)
        self.assertEqual(summary["counted_cells"], 330)
        self.assertEqual(states["sourced"], 256)
        self.assertEqual(states["value_no_source"], 53)
        self.assertEqual(states["value_unresolved"], 0)
        self.assertEqual(states["n.d."], 14)
        self.assertEqual(states["n.v."], 6)
        self.assertEqual(states["n.c."], 1)
        self.assertEqual(states["empty"], 0)
        self.assertEqual(sum(states.values()), summary["counted_cells"])
        self.assertEqual(summary["main_series"]["cells"], 165)
        self.assertEqual(summary["main_series"]["sourced"], 157)
        self.assertEqual(summary["main_series"]["n.d."], 6)
        self.assertEqual(summary["main_series"]["n.v."], 2)
        self.assertEqual(summary["main_series"]["value_no_source"], 0)
        self.assertEqual(summary["gsma_comparison"]["cells"], 66)
        self.assertEqual(summary["gsma_comparison"]["value_no_source"], 53)
        self.assertEqual(summary["gsma_comparison"]["n.d."], 8)
        self.assertEqual(summary["gsma_comparison"]["n.v."], 4)
        self.assertEqual(summary["gsma_comparison"]["n.c."], 1)
        self.assertEqual(sum(item["cells"] for item in self.data["per_company"]), 330)
        self.assertEqual(sum(item["cells"] for item in self.data["per_field"]), 330)
        self.assertEqual(sum(item["cells"] for item in self.data["by_table"]), 330)

    def test_gap_list_separates_no_source_from_non_value(self):
        gaps = {item["company"]: item for item in self.data["gap_list"]}
        self.assertEqual(set(gaps), {item["company"] for item in self.data["per_company"]})
        # GSMA value cells have no reference and are not n.d.
        gsma_values = [c for c in self.data["cells"] if c["table"] == "gsma" and c["state"] == "value_no_source"]
        self.assertEqual(len(gsma_values), 53)
        self.assertTrue(all(not c["source_keys"] for c in gsma_values))
        # n.d. fields are the two main location columns and the GSMA categories.
        self.assertEqual(
            [(g["table"], g["field"], g["cells"]) for g in gaps["Vodafone"]["n.d."]],
            [("main", "Scope 2 location", 3), ("gsma", "Cat. 1", 1),
             ("gsma", "Cat. 2", 1), ("gsma", "Cat. 1+2", 1)])
        self.assertEqual(
            [(g["table"], g["field"], g["cells"]) for g in gaps["Equinix"]["n.d."]],
            [("gsma", "Cat. 1", 1), ("gsma", "Cat. 2", 1),
             ("gsma", "Cat. 1+2", 1), ("gsma", "Cat. 15", 1)])
        self.assertEqual(
            [(g["table"], g["field"], g["cells"]) for g in gaps["BT Group"]["n.v."]],
            [("gsma", "Cat. 1", 1), ("gsma", "Cat. 2", 1),
             ("gsma", "Cat. 1+2", 1), ("gsma", "Cat. 15", 1)])
        self.assertEqual(
            [(g["table"], g["field"], g["cells"]) for g in gaps["Verizon"]["n.c."]],
            [("gsma", "Cat. 15", 1)])
        self.assertTrue(all(not item["empty"] for item in gaps.values()))
        self.assertTrue(all(not item["value_unresolved"] for item in gaps.values()))

    def test_reference_resolution_and_ledger_gaps(self):
        refs = self.data["reference_resolution"]
        self.assertEqual(refs["bib_json"]["rows"], 1)
        self.assertEqual(refs["bib_json"]["citation_keys_matched"], [])
        self.assertEqual(len(refs["table_citation_keys"]), 20)
        self.assertEqual(refs["table_citation_keys_unresolved"], [])
        self.assertEqual(refs["bibliography_markdown"]["entries"], 95)
        self.assertTrue(refs["bibliography_json"]["same_keys_as_markdown"])
        self.assertTrue(all(item["in_bibliography_md"] for item in refs["key_resolution"]))
        self.assertTrue(all(item["valid_source_cards"] for item in refs["key_resolution"]))
        ledger = self.data["ledger_coverage"]
        self.assertEqual(ledger["records"], 67)
        self.assertEqual(ledger["records_with_evidence"], 63)
        self.assertEqual(ledger["records_without_direct_evidence"], 4)
        self.assertEqual(
            [item["id"] for item in ledger["without_direct_evidence"]],
            ["tef-05", "tef-08", "bt-04", "vz-07"])
        self.assertTrue(all(item["resolves_through_formula"] for item in ledger["without_direct_evidence"]))
        self.assertEqual(ledger["cards_used"], 25)
        self.assertEqual(ledger["cards_resolved"], 25)
        self.assertEqual(ledger["evidence_entries"], 31)
        self.assertEqual(ledger["evidence_entries_malformed"], [])

    def test_settled_owner_rulings_are_recorded(self):
        rule = (
            "Settled rule: `docs/numbers/bib.json` stays a one-row bibliography "
            "ledger and is not the citation-key registry; citation keys live in "
            "`corpus/reference/bibliography.md`, `dist/bibliography.json` and the source cards."
        )
        self.assertIn(rule, self.md)
        self.assertNotIn("Notes for the owner", self.md)
        self.assertNotIn("Owner decision needed", self.md)
        self.assertEqual(len(self.data["rules"]["settled_owner_rulings"]), 4)
        self.assertTrue(self.data["rules"]["settled_owner_rulings"][0].startswith("Settled rule: docs/numbers/bib.json"))

    def test_cell_classification_and_states_are_pure(self):
        self.assertEqual(sc.classify_cell(""), "empty")
        self.assertEqual(sc.classify_cell("—"), "empty")
        self.assertEqual(sc.classify_cell("n.d."), "n.d.")
        self.assertEqual(sc.classify_cell(" n.v. "), "n.v.")
        self.assertEqual(sc.classify_cell("n.c."), "n.c.")
        self.assertEqual(sc.classify_cell("1,234"), "value")
        self.assertEqual(sc.value_state([], [], []), "value_no_source")
        self.assertEqual(sc.value_state(["KEY"], ["KEY"], []), "sourced")
        self.assertEqual(sc.value_state(["KEY"], [], ["KEY"]), "value_unresolved")


if __name__ == "__main__":
    unittest.main()
