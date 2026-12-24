"""Recover ledger change dates from an archived Git mirror with the import tree.

Run with a full mirror whose HEAD is the original snapshot. Output is the
reproducible, bounded provenance fixture for the offline date guard.
"""

import argparse
import datetime as dt
import hashlib
import json
from pathlib import Path
import subprocess

IMPORT = "f6f18b8034b5d57c144a2bee73ae648442579be5"
IMPORT_TREE = "25b734855cbf406e6c46b64f0d889086612a5d88"
BASELINE = Path(__file__).resolve().parents[1] / "tests/fixtures/imported_ledgers.json"


def git(repo, *args):
    return subprocess.check_output(["git", "-C", str(repo), *args])


def data(raw):
    document = json.loads(raw)
    if isinstance(document, dict):
        document.pop("checked_on", None)
    return document


def imported_date(path, raw, imported_on, baseline):
    """Only a byte-identical ledger at the known import may inherit a date."""
    entry = baseline["ledgers"].get(path)
    if not entry:
        return imported_on
    if baseline["root"] != IMPORT or baseline["tree"] != IMPORT_TREE:
        raise ValueError("Ledger provenance belongs to a different import")
    if entry["sha256"] != hashlib.sha256(raw).hexdigest():
        raise ValueError(f"{path}: imported ledger digest mismatch")
    date = dt.date.fromisoformat(entry["last_data_change"])
    if date > dt.date.fromisoformat(imported_on):
        raise ValueError(f"{path}: ledger date falls after the import")
    return date.isoformat()


def last_change(repo, path):
    """Ignore formatting and checked_on alone. A later edit always takes priority."""
    history = git(repo, "log", "--format=%H %cs %P", "--", path).decode()
    for line in history.splitlines():
        rev, date, *parents = line.split()
        if not git(repo, "ls-tree", rev, "--", path):
            continue
        raw = git(repo, "show", f"{rev}:{path}")
        if not parents:
            if rev == IMPORT:
                return imported_date(path, raw, date, json.loads(BASELINE.read_bytes()))
            return date
        if not git(repo, "ls-tree", parents[0], "--", path):
            return date
        if data(raw) != data(git(repo, "show", f"{parents[0]}:{path}")):
            return date
    raise ValueError(f"{path}: no committed ledger history")


def recover(repo):
    if git(repo, "rev-parse", "--is-shallow-repository").strip() != b"false":
        raise ValueError("Recovery requires complete history")
    if git(repo, "rev-parse", "HEAD^{tree}").decode().strip() != IMPORT_TREE:
        raise ValueError("Archive HEAD does not match the imported tree")
    if git(repo, "rev-parse", "HEAD").decode().strip() == IMPORT:
        raise ValueError("Use the original history, not the new root")
    entries = {}
    for path in git(repo, "ls-tree", "--name-only", "HEAD:docs/numbers").decode().splitlines():
        if not path.endswith(".json"):
            continue
        path = "docs/numbers/" + path
        raw = git(repo, "show", f"HEAD:{path}")
        doc = json.loads(raw)
        if isinstance(doc, dict) and "checked_on" in doc:
            entries[path] = {
                "sha256": hashlib.sha256(raw).hexdigest(),
                "last_data_change": last_change(repo, path),
            }
    return {"root": IMPORT, "tree": IMPORT_TREE, "ledgers": entries}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mirror", type=Path)
    print(json.dumps(recover(parser.parse_args().mirror), indent=2, sort_keys=True))
