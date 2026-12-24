"""The claim-check queue page must equal what the tool derives from the data.

The page is generated, so a hand edit or a stale run is a failure. The test
runs the tool's own guard, then checks the three hundred and thirty-five recorded checks and
the summary line the next turn depends on.
"""

import json
import pathlib
import re
import subprocess
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
TOOL = ROOT / "tools" / "build_claim_check_queue.py"
PAGE = ROOT / "docs" / "reports" / "claim-check-queue.md"
RECORD = ROOT / "docs" / "reports" / "claim-check-queue.json"
VERDICTS = ("supported", "overstated", "unsupported", "not checkable", "locator wrong")


class ClaimCheckQueueTest(unittest.TestCase):
    def test_the_page_matches_the_data(self):
        run = subprocess.run([sys.executable, str(TOOL), "--check"],
                             cwd=str(ROOT), capture_output=True, text=True)
        self.assertEqual(run.returncode, 0, run.stdout + run.stderr)

    def test_the_page_exists(self):
        self.assertTrue(PAGE.is_file(), "docs/reports/claim-check-queue.md is missing")

    def test_the_record_holds_all_three_hundred_and_thirty_five_rows(self):
        data = json.loads(RECORD.read_text(encoding="utf-8"))
        self.assertEqual(data["queue_size"], 337)
        self.assertEqual([check["order"] for check in data["checks"]],
                         list(range(1, 333)) + [338, 339, 340])

    def test_every_check_keeps_the_three_fields(self):
        data = json.loads(RECORD.read_text(encoding="utf-8"))
        for check in data["checks"]:
            with self.subTest(order=check["order"]):
                self.assertTrue(check.get("sentence"))
                self.assertTrue(check.get("source_page"))
                self.assertRegex(check.get("sha256", ""), r"^[0-9a-f]{64}$")
                self.assertTrue(check.get("read_from"))
                self.assertIn(check.get("verdict"), VERDICTS)
                self.assertTrue(check.get("reason"))
                if check["verdict"] != "not checkable":
                    self.assertTrue(check.get("quote"), "a checked verdict needs the document's words")

    def test_coverage_is_for_the_same_claim(self):
        checks = {row["order"]: row for row in json.loads(RECORD.read_text())["checks"]}
        covered = {n: row["covered_by"] for n, row in checks.items() if row.get("covered_by")}
        self.assertEqual(covered, {69: 33, 94: 33})
        for order, original in covered.items():
            for key in ("sentence", "key", "sha256"):
                self.assertEqual(checks[order][key], checks[original][key], order)
        self.assertEqual(checks[123]["key"], "ESRS-2026-1563")
        self.assertEqual(PAGE.read_text().count("covered by 33"), 2)

    def test_the_summary_names_the_next_row(self):
        page = PAGE.read_text(encoding="utf-8")
        self.assertIn(
            "**Queue:** 337 sentences; **checked:** 335; **verdicts:** "
            "supported 328, overstated 4, unsupported 1, not checkable 0, locator wrong 0, covered 2; "
            "**next row:** 341.",
            page,
        )


if __name__ == "__main__":
    unittest.main()
