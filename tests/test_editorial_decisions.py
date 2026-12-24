"""Regression checks for mixed proposal and queue revisions."""

from pathlib import Path
import json
import os
import tempfile
import unittest
from unittest.mock import patch

from tools import build_corpus, editorial_decisions as ed


class DecisionTest(unittest.TestCase):
    def setUp(self):
        self.sentence = "Reviewed text."
        self.line = "Context. " + self.sentence
        p = {"id": "7", "location": "corpus/a.md:1", "exiting": "Old text.",
             "entering": self.sentence}
        for field in ("entering", "exiting"):
            p["hash_" + field] = ed.digest(p[field])
        self.sheet = {7: p}
        self.review = {7: ["7", "title", "request"]}
        self.queue = {91: {"file": "corpus/a.md", "line": 3, "sentence": self.sentence,
                           "verdict": "supported", "quote": "Evidence."}}
        self.row = {"id": 7, "decision": "applicata", "reason": "Reason.", "review": "accolta",
                    "review_sha256": ed.fingerprint(self.review[7]), "section_sha256": ed.digest("history"),
                    "proposal_sha256": ed.fingerprint(p), "bindings": [
                        {"order": 91, "location": "corpus/a.md:3", "before": p["exiting"],
                         "proof_sha256": ed.fingerprint(self.queue[91]), "line_sha256": ed.digest(self.line)}
                    ]}

    def check(self, rows=None):
        return ed.validate([self.row] if rows is None else rows, self.sheet, self.review,
                           {7: "history"}, self.queue, lambda name, number: self.line)

    def test_nonpositional_link_and_moved_line(self):
        self.assertEqual(self.check(), [])

    def test_missing_duplicate_and_drift(self):
        self.assertTrue(self.check([]))
        self.assertTrue(self.check([self.row, self.row]))
        self.line = "New context. " + self.sentence
        self.assertTrue(self.check())

    def test_reviewer_did_not_decide_a_different_wording(self):
        self.review[7][2] = "Another request"
        self.assertTrue(self.check())

    def test_unverified_or_unrelated_evidence_cannot_pass(self):
        self.queue[91]["quote"] = ""
        self.assertTrue(self.check())
        self.queue[91].update(quote="Evidence.", covered_by=1)
        self.queue[1] = {"sentence": "Another claim"}
        self.assertTrue(any("unrelated" in error for error in self.check()))

    def test_error_body_with_matching_digest_is_not_a_pdf(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            path = root / ".verify/example.pdf"
            path.parent.mkdir()
            path.write_text("Resource not found")
            record = {"order": 91, "read_from": ".verify/example.pdf",
                      "sha256": ed.digest("Resource not found")}
            self.assertTrue(ed.check_files(root, [record]))

    def test_replay_build_timestamp(self):
        with patch.dict(os.environ, SOURCE_DATE_EPOCH="0"):
            self.assertEqual(build_corpus.build_timestamp(), "1970-01-01T00:00:00+00:00")

class EvidenceContractTest(unittest.TestCase):
    def test_ihs_source_values_are_in_their_own_quoted_rows(self):
        ledger = json.loads((ed.ROOT / "docs/numbers/calculation-recipes.json").read_text())
        rows = {r["id"]: r for r in ledger["rows"]}
        for rid, value in [("cr-66", "3,833,903"), ("cr-69", "3,426,268")]:
            self.assertEqual(rows[rid]["quoted_line"].split()[-1], value, rid)
        self.assertTrue(rows["cr-69"]["quoted_line"].startswith("Diesel (tower) "))

    def test_public_definition_uses_the_public_formula(self):
        verification = (ed.ROOT / "corpus/reference/verification.md").read_text()
        row, = [line for line in verification.splitlines() if line.startswith("| PUE definition |")]
        self.assertIn("EDC/EIT", row)
        self.assertIn("EU-DC-2024, Annex III(a)", row)
