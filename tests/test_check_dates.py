#!/usr/bin/env python3
"""Guard the hand-typed dates the site presents as the time of its data.

Three hand-typed dates claim when the data behind a page was last checked or
changed:

- ``docs/numbers/*.json`` ``checked_on``, which every number page prints as
  "Checked on <date> ...". The page the sentence sits on is generated from the
  ledger, so the date must move with the ledger's rows, not with the page;
- ``docs/corpus.html`` ``dateModified`` in the JSON-LD block, which describes
  the corpus under ``corpus/``;
- ``docs/sources.html`` "Last automated check: <date>", which describes the
  register state in ``docs/sources/verification-state.json``.

A date is stale when the data it describes changed in a later commit: the page
then dates data that changed after the date. For a ledger the comparison ignores
commits that only rewrite the date line, so correcting a date cannot make the
guard fail on itself. Byte-identical ledgers at the imported root use
their archived data-change dates. Later edits use ordinary Git history.
The guard skips in a shallow clone (a workflow checkout at depth 1 makes every path's last
commit the checkout itself, and the comparison would be noise). Set
``CHECK_DATES_LEDGER_DIR`` to a copy of ``docs/numbers`` to run the ledger scan
against a copy; that is how the guard was shown to fail.
"""

import hashlib
import json
import os
import re
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from tools import ledger_history

ROOT = Path(__file__).resolve().parents[1]
LEDGER_DIR = Path(os.environ.get("CHECK_DATES_LEDGER_DIR") or (ROOT / "docs" / "numbers"))
CORPUS_PAGE = ROOT / "docs" / "corpus.html"
SOURCES_PAGE = ROOT / "docs" / "sources.html"
STATE_FILE = "docs/sources/verification-state.json"


def git(*arguments):
    result = subprocess.run(
        ["git"] + list(arguments), cwd=str(ROOT), capture_output=True, text=True, check=False
    )
    if result.returncode != 0:
        raise unittest.SkipTest("not a git checkout: " + result.stderr.strip())
    return result.stdout


def is_shallow():
    return git("rev-parse", "--is-shallow-repository").strip() == "true"


def last_commit_date(path):
    return git("log", "-1", "--format=%cs", "--", path).strip()


def last_data_change(path):
    return ledger_history.last_change(ROOT, path)


def is_stale(dated, file_date):
    """True when a date is earlier than the last commit of what it describes."""

    if not file_date:
        return False
    return dated < file_date


def ledger_entries(directory=None):
    directory = Path(directory or LEDGER_DIR)
    entries = []
    for path in sorted(directory.glob("*.json")):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (ValueError, UnicodeDecodeError):
            continue
        if not isinstance(data, dict):
            continue
        checked = data.get("checked_on")
        if not isinstance(checked, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", checked):
            continue
        entries.append((path.name, checked))
    return entries


def stale_ledgers(directory=None):
    stale = []
    for name, checked in ledger_entries(directory):
        recorded = last_data_change("docs/numbers/" + name)
        if is_stale(checked, recorded):
            stale.append((name, checked, recorded))
    return stale


class DateRuleTest(unittest.TestCase):
    def test_a_date_before_the_file_commit_is_stale(self):
        self.assertTrue(is_stale("2026-12-09", "2026-12-11"))

    def test_a_date_on_the_commit_day_is_current(self):
        self.assertFalse(is_stale("2026-12-11", "2026-12-11"))

    def test_a_date_after_the_commit_is_not_stale_by_this_rule(self):
        self.assertFalse(is_stale("2026-12-12", "2026-12-11"))

    def test_a_missing_commit_date_is_not_stale(self):
        self.assertFalse(is_stale("2026-12-09", ""))


class ImportTest(unittest.TestCase):
    def test_only_an_exact_import_can_use_the_archived_date(self):
        raw = b'{"value":1}'
        path = "sample.json"
        baseline = {
            "root": ledger_history.IMPORT,
            "tree": ledger_history.IMPORT_TREE,
            "ledgers": {path: {
                "sha256": hashlib.sha256(raw).hexdigest(),
                "last_data_change": "2026-12-11",
            }},
        }
        recorded = ledger_history.imported_date(path, raw, "2026-12-24", baseline)
        self.assertEqual(recorded, "2026-12-11")
        self.assertTrue(is_stale("2026-12-10", recorded))
        with self.assertRaisesRegex(ValueError, "digest mismatch"):
            ledger_history.imported_date(path, raw + b" ", "2026-12-24", baseline)
        self.assertEqual(ledger_history.imported_date(
            "other.json", raw, "2026-12-24", baseline), "2026-12-24")

    def test_later_data_edit_wins_over_the_import(self):
        history = f"child 2026-12-25 {ledger_history.IMPORT}\n{ledger_history.IMPORT} 2026-12-24"
        with mock.patch.object(ledger_history, "git", side_effect=[
            history.encode(), b"child entry", b'{"value":2}',
            b"parent entry", b'{"value":1}',
        ]):
            self.assertEqual(last_data_change("docs/numbers/bib.json"), "2026-12-25")


class LastDataChangeTest(unittest.TestCase):
    def _run(self, repo, *args, date):
        env = os.environ.copy()
        env["GIT_AUTHOR_DATE"] = date + "T12:00:00+00:00"
        env["GIT_COMMITTER_DATE"] = date + "T12:00:00+00:00"
        subprocess.run(
            ["git", *args], cwd=str(repo), env=env, check=True,
            capture_output=True, text=True,
        )

    def _commit(self, repo, ledger, text, date, message):
        ledger.parent.mkdir(parents=True, exist_ok=True)
        ledger.write_text(text, encoding="utf-8")
        self._run(repo, "add", str(ledger.relative_to(repo)), date=date)
        self._run(repo, "commit", "-q", "-m", message, date=date)

    def test_reordering_keys_is_not_a_data_change_but_a_value_change_is(self):
        with tempfile.TemporaryDirectory() as temporary:
            repo = Path(temporary)
            self._run(repo, "init", "-q", date="2026-12-09")
            self._run(repo, "config", "user.name", "Test", date="2026-12-09")
            self._run(repo, "config", "user.email", "test@example.com",
                      date="2026-12-09")
            ledger = repo / "docs" / "numbers" / "sample.json"
            self._commit(
                repo, ledger,
                '{"checked_on": "2026-12-09", "a": 1, "b": 2}\n',
                "2026-12-09", "Add ledger",
            )
            with mock.patch.dict(globals(), {"ROOT": repo}):
                self.assertEqual(
                    last_data_change("docs/numbers/sample.json"), "2026-12-09"
                )
                self._commit(
                    repo, ledger,
                    '{"checked_on": "2026-12-10", "b": 2, "a": 1}\n',
                    "2026-12-10", "Reorder keys",
                )
                recorded = last_data_change("docs/numbers/sample.json")
                self.assertEqual(recorded, "2026-12-09")
                self.assertFalse(is_stale("2026-12-09", recorded))
                self._commit(
                    repo, ledger,
                    '{"checked_on": "2026-12-09", "b": 3, "a": 1}\n',
                    "2026-12-11", "Change a value",
                )
                recorded = last_data_change("docs/numbers/sample.json")
                self.assertEqual(recorded, "2026-12-11")
                self.assertTrue(is_stale("2026-12-09", recorded))


class SiteDatesTest(unittest.TestCase):
    def setUp(self):
        if is_shallow():
            self.skipTest("shallow clone: every path's last commit is the checkout itself")

    def test_every_checked_on_date_is_not_older_than_its_ledger(self):
        stale = stale_ledgers()
        self.assertEqual(stale, [], "%d ledger(s) changed after the date its page prints: "
                                    "set checked_on to the day of the last row change" % len(stale))

    def test_the_ledger_scan_finds_the_ledgers(self):
        self.assertGreater(len(ledger_entries()), 0, "no ledger carries a checked_on date")

    def test_the_corpus_page_modification_date_is_not_older_than_the_corpus(self):
        text = CORPUS_PAGE.read_text(encoding="utf-8")
        match = re.search(r'"dateModified":\s*"(\d{4}-\d{2}-\d{2})"', text)
        self.assertIsNotNone(match, "docs/corpus.html has no dateModified in its JSON-LD")
        recorded = last_commit_date("corpus/")
        self.assertFalse(
            is_stale(match.group(1), recorded),
            "docs/corpus.html says dateModified %s but corpus/ changed on %s"
            % (match.group(1), recorded),
        )

    def test_the_sources_page_check_date_is_not_older_than_the_state(self):
        text = SOURCES_PAGE.read_text(encoding="utf-8")
        match = re.search(r"Last automated check: (\d{4}-\d{2}-\d{2})", text)
        self.assertIsNotNone(match, "docs/sources.html has no 'Last automated check' date")
        recorded = last_commit_date(STATE_FILE)
        self.assertFalse(
            is_stale(match.group(1), recorded),
            "docs/sources.html says the last check was %s but the register state changed on %s"
            % (match.group(1), recorded),
        )


if __name__ == "__main__":
    unittest.main()
