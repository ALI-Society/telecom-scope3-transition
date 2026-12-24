"""Read the Markdown rows used by the two read-only proposal checks."""

import re
from pathlib import Path


def read_rows(path, *, review=False):
    """Reject missing, duplicate and malformed records instead of skipping them."""
    header, width = ("Row", 3) if review else ("ID", 8)
    rows = {}
    for number, line in enumerate(Path(path).read_text(encoding="utf-8").splitlines(), 1):
        line = line.strip()
        if not line.startswith("|"):
            continue
        cells = [c.strip().replace(r"\|", "|") for c in re.split(r"(?<!\\)\|", line[1:-1])]
        if not line.endswith("|") or len(cells) != width:
            raise ValueError(f"{path}:{number}: expected {width} columns")
        if cells[0] == header or all(re.fullmatch(r":?-+:?", c) for c in cells):
            continue
        if not re.fullmatch(r"[1-9][0-9]*", cells[0]):
            raise ValueError(f"{path}:{number}: invalid row ID {cells[0]!r}")
        rid = int(cells[0])
        if rid in rows:
            raise ValueError(f"{path}:{number}: duplicate row ID {rid}")
        rows[rid] = cells
    if not rows:
        raise ValueError(f"{path}: no data rows")
    return rows


def proposals(path):
    names = ("id", "location", "exiting", "entering", "hash_exiting", "hash_entering",
             "kind", "passage")
    return [dict(zip(names, cells, strict=True)) for cells in read_rows(path).values()]
