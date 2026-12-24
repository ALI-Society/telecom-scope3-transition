#!/usr/bin/env python3
"""Guardian: the claim-check queue registry agrees with the other documents.

Compares docs/reports/claim-check-queue.json (the registry) with the proposal
sheet, the claim-replacements review, and the signature sheet. Reports every
mismatch as "document:line: message" so the offending row is easy to find.

Checks:
  1. Identify unresolved negative verdicts in the live queue.
  2. Verify signature text and hashes.
  3. Check both historical sheets and their decisions against the live lines.

Usage:
    python3 tools/check_claim_check_consistency.py           # exit 1 on mismatch
    python3 tools/check_claim_check_consistency.py --check   # same
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))

from pathlib import Path
import editorial_decisions

QUEUE = os.path.join(ROOT, "docs", "reports", "claim-check-queue.json")
SIGNATURE_SHEET = os.path.join(ROOT, "docs", "reports", "signature-sheet.md")


def norm(text):
    return " ".join(text.split())


def load_queue():
    with open(QUEUE, encoding="utf-8") as handle:
        data = json.load(handle)
    return {c["order"]: c for c in data["checks"]}


def issue(document, line_no, message):
    return "%s:%d: %s" % (document, line_no, message)


def check_one():
    problems = []
    queue = load_queue()
    bad_verdicts = {"overstated", "unsupported"}
    bad_orders = {o for o, c in queue.items() if c["verdict"] in bad_verdicts}

    # Historical numbers and queue orders belong to different namespaces.
    problems.extend(editorial_decisions.check(Path(ROOT)))
    for order in sorted(bad_orders):
        c = queue[order]
        problems.append(issue(c["file"], c["line"],
                              f"queue {order}: unresolved {c['verdict']}"))

    # --- Check 2: signature sheet <-> queue + corpus ---
    # parse signature sheet
    sig_rows = []
    with open(SIGNATURE_SHEET, encoding="utf-8") as handle:
        for idx, line in enumerate(handle, 1):
            m = re.match(r"^\|\s*(\d+)\s*\|\s*([^|]+?)\s*\|\s*(.+?)\s*\|\s*([0-9a-f]{64})\s*\|$",
                         line.strip())
            if m:
                sig_rows.append((int(m.group(1)), m.group(2).strip(), m.group(3).strip().replace("\\|", "|"),
                                 m.group(4).strip(), idx))

    # map queue by normalised sentence
    queue_by_text = {}
    for o, c in queue.items():
        queue_by_text[norm(c["sentence"])] = (o, c)

    # corpus lines normalised (substring match, like check_signature_sheet)
    corpus_lines_norm = []
    corpus_dir = os.path.join(ROOT, "corpus")
    for dp, _dirs, files in os.walk(corpus_dir):
        for name in files:
            if not name.endswith(".md"):
                continue
            path = os.path.join(dp, name)
            with open(path, encoding="utf-8") as handle:
                for line in handle:
                    corpus_lines_norm.append(norm(line))

    for rid, group, text, digest, ln in sig_rows:
        ntext = norm(text)
        # hash check
        expected_hash = hashlib.sha256(ntext.encode()).hexdigest()
        if digest != expected_hash:
            problems.append(issue("signature-sheet.md", ln,
                                  "row %d hash %s != computed %s" % (rid, digest, expected_hash)))
        # corpus presence (substring)
        if not any(ntext in cl for cl in corpus_lines_norm):
            problems.append(issue("signature-sheet.md", ln,
                                  "row %d sentence not found verbatim in corpus" % rid))
        # queue presence + verdict
        if ntext in queue_by_text:
            qorder, qcheck = queue_by_text[ntext]
            # text already identical by construction; verdict recorded
            if not qcheck.get("verdict"):
                problems.append(issue("signature-sheet.md", ln,
                                      "row %d sentence is in queue row %d but has no verdict"
                                      % (rid, qorder)))

    return problems


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args(argv)

    problems = check_one()
    if problems:
        print("Cross-document consistency: %d issue(s)" % len(problems))
        for p in problems:
            print("  " + p)
        return 1
    print("OK: claim-check queue consistent with proposal sheet, signature sheet and corpus")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
