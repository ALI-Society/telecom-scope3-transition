"""Offline contract for the versioned distribution and its two link indexes."""

import contextlib
import hashlib
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from tools import check_site_exports as checker


FILES = (
    "corpus.jsonl", "manifest.json", "routing.json", "bibliography.json",
    "corrections.json", "corpus.md", "tables.csv", "tables.json",
    "tables.schema.json", "tables.sha256", "corpus.schema.json",
)


class SnapshotTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.dist = self.root / "dist"
        self.dist.mkdir()
        self.docs = self.root / "docs"
        self.snapshot = self.docs / "dist/v0.6"
        self.snapshot.mkdir(parents=True)
        lines = []
        for name in FILES:
            content = b'{"corpus_version":"0.6"}' if name == "manifest.json" else name.encode()
            (self.dist / name).write_bytes(content)
            (self.snapshot / name).write_bytes(content)
            lines.append(f"{hashlib.sha256(content).hexdigest()}  docs/dist/v0.6/{name}\n")
        self.sums = self.snapshot / "checksums.sha256"
        self.sums.write_text("".join(lines))
        (self.docs / "llms-full.txt").write_bytes((self.dist / "corpus.md").read_bytes())
        urls = [f"https://example.org/dist/v0.6/{name}" for name in (*FILES, self.sums.name)]
        data = {"distribution": [{"contentUrl": url} for url in urls]}
        (self.docs / "corpus.html").write_text(
            '<script type="application/ld+json">' + json.dumps(data) + "</script>"
        )
        (self.docs / "llms.txt").write_text("\n".join(f"[export]({url})" for url in urls))

    def check(self, expected, *messages):
        errors = io.StringIO()
        with patch.object(checker, "ROOT", self.root), contextlib.redirect_stderr(errors), \
                contextlib.redirect_stdout(io.StringIO()):
            result = checker.main()
        self.assertEqual(result, expected, errors.getvalue())
        for message in messages:
            self.assertIn(message, errors.getvalue())

    def test_matching_snapshot(self):
        self.check(0)

    def test_each_difference_fails_even_when_snapshot_hashes_are_valid(self):
        for name in FILES:
            with self.subTest(name=name):
                path = self.dist / name
                before = path.read_bytes()
                path.write_bytes(before + b" ")
                self.check(1, name)
                path.write_bytes(before)

    def test_multiple_differences_and_full_text_are_all_reported(self):
        names = ("manifest.json", "corpus.jsonl", "routing.json", "bibliography.json", "corpus.md")
        for name in names:
            path = self.dist / name
            path.write_bytes(path.read_bytes() + b" ")
        self.check(1, *names, "llms-full.txt")

    def test_full_text_alone_can_fail_the_check(self):
        (self.docs / "llms-full.txt").write_bytes(b"")
        self.check(1, "llms-full.txt")

    def test_invalid_link_indexes_fail_independently(self):
        for name in ("llms.txt", "corpus.html"):
            with self.subTest(name=name):
                path = self.docs / name
                before = path.read_bytes()
                path.write_bytes(before.replace(b"/v0.6/", b"/v0.5/"))
                self.check(1, name)
                path.write_bytes(before)

    def test_missing_inputs_and_invalid_links(self):
        (self.dist / "tables.csv").unlink()
        (self.snapshot / "tables.json").unlink()
        (self.docs / "llms-full.txt").unlink()
        (self.docs / "llms.txt").write_text("")
        self.check(1, "tables.csv", "tables.json", "llms-full.txt", "llms.txt")

    def test_checksum_inventory_must_be_exact(self):
        text = self.sums.read_text()
        first, rest = text.split("\n", 1)
        for contents in (rest, text + first + "\n", text + "invalid\n",
                         text.replace(first[:64], "0" * 64), text.replace("v0.6", "v0.5")):
            with self.subTest(first_line=contents[:100]):
                self.sums.write_text(contents)
                self.check(1, "checksums.sha256")
        self.sums.unlink()
        self.check(1, "checksums.sha256")

    def test_invalid_manifest_fails(self):
        for data in ("{", "{}", '{"corpus_version":"0.6/../v0.5"}'):
            (self.dist / "manifest.json").write_text(data)
            self.check(1, "manifest.json")
