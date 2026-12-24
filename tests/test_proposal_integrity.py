"""Check proposal failures without editing the published review files."""

import hashlib
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from tools import check_signature_sheet as checker


class ProposalIntegrityTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        (root / "corpus").mkdir()
        (root / "corpus/sample.md").write_text("Before\n")
        self.sheet = root / "proposals.md"
        self.review = root / "review.md"
        self.review.write_text("| 1 | Before | Reason |\n")
        self.enter = hashlib.sha256(b"After").hexdigest()
        self.exit = hashlib.sha256(b"Before").hexdigest()
        self.row = (f"| 1 | corpus/sample.md:1 | Before | After | {self.exit} | "
                    f"{self.enter} | mechanical | Passage |\n")
        self.sheet.write_text(self.row)
        self.enterContext(patch.multiple(
            checker, ROOT=str(root), PROPOSAL_SHEET=self.sheet, REVIEW_PAGE=self.review
        ))

    def test_valid_row(self):
        self.assertEqual(checker.check_proposals(), ([], 1))

    def test_missing_or_nonpositive_line_is_invalid(self):
        for location in ("corpus/sample.md", "corpus/sample.md:0", "corpus/sample.md:-1"):
            with self.subTest(location=location):
                self.sheet.write_text(self.row.replace("corpus/sample.md:1", location))
                self.assertTrue(checker.check_proposals()[0])

    def test_duplicate_review_id_is_not_collapsed(self):
        self.review.write_text(self.review.read_text() * 2)
        self.assertTrue(checker.check_proposals()[0])

    def test_truncated_extra_row_is_not_ignored(self):
        self.sheet.write_text(self.row + "| 2 | missing columns |\n")
        self.assertTrue(checker.check_proposals()[0])

    def test_shared_id_does_not_override_a_stale_hash(self):
        self.sheet.write_text(self.row.replace(self.enter, self.exit))
        self.assertIn("entering hash mismatch for row 1", checker.check_proposals()[0])

    def test_escaped_pipe_does_not_split_the_passage(self):
        self.sheet.write_text(self.row.replace("Passage", r"Passage \| continuation"))
        self.assertEqual(checker.check_proposals(), ([], 1))

    def test_empty_inputs_are_not_a_match(self):
        self.sheet.write_text("")
        self.review.write_text("")
        self.assertTrue(checker.check_proposals()[0])
