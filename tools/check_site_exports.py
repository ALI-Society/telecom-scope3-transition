#!/usr/bin/env python3
"""Verify the snapshot bytes, checksum inventory, full text and export links.

The JSON-LD Dataset block in docs/corpus.html and the links in docs/llms.txt
must list exactly the files in docs/dist/<version>/. The check extracts the
URLs instead of searching for filenames, so removing a distribution entry
cannot pass because the same filename still appears in a visible link.

Usage:
    python3 tools/check_site_exports.py

The script uses only the Python standard library.
"""

from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
EXPORTS = (
    "corpus.jsonl", "manifest.json", "routing.json", "bibliography.json",
    "corrections.json", "corpus.md", "tables.csv", "tables.json",
    "tables.schema.json", "tables.sha256", "corpus.schema.json",
)

JSONLD_PATTERN = re.compile(
    r'<script type="application/ld\+json">(.*?)</script>', re.DOTALL
)
MARKDOWN_URL_PATTERN = re.compile(r"\]\((https?://[^)\s]+)\)")


def export_name(url: str, version: str) -> str:
    """Return the file name of an export URL under /dist/<version>/."""
    parts = urlsplit(url)
    if parts.scheme not in {"http", "https"} or not parts.netloc:
        raise ValueError(f"not an absolute HTTP URL: {url}")
    marker = f"/dist/{version}/"
    index = parts.path.find(marker)
    if index == -1:
        raise ValueError(f"not under /dist/{version}/: {url}")
    name = parts.path[index + len(marker) :]
    if not name or "/" in name:
        raise ValueError(f"not a file directly under /dist/{version}/: {url}")
    return name


def jsonld_names(html: str, version: str) -> list[str]:
    """Extract the contentUrl file names from the JSON-LD Dataset block."""
    blocks = JSONLD_PATTERN.findall(html)
    if len(blocks) != 1:
        raise ValueError(f"expected one JSON-LD block, found {len(blocks)}")
    data = json.loads(blocks[0])
    if not isinstance(data, dict):
        raise ValueError("JSON-LD block is not an object")
    distribution = data.get("distribution")
    if not isinstance(distribution, list) or not distribution:
        raise ValueError("JSON-LD block has no distribution list")
    names = []
    for item in distribution:
        if not isinstance(item, dict):
            raise ValueError("JSON-LD distribution entry is not an object")
        url = item.get("contentUrl")
        if not isinstance(url, str):
            raise ValueError("JSON-LD distribution entry has no contentUrl")
        names.append(export_name(url, version))
    return names


def llms_names(text: str, version: str) -> list[str]:
    """Extract the export file names from Markdown links in llms.txt."""
    urls = [
        url
        for url in MARKDOWN_URL_PATTERN.findall(text)
        if "/dist/" in urlsplit(url).path
    ]
    if not urls:
        raise ValueError("no export links found")
    return [export_name(url, version) for url in urls]


def report(source: str, names: list[str], files: set[str], version: str) -> list[str]:
    """Return the differences between one link list and the snapshot files."""
    errors = []
    found = set(names)
    duplicates = sorted({name for name in names if names.count(name) > 1})
    if duplicates:
        errors.append(f"{source}: duplicate exports: {', '.join(duplicates)}")
    missing = sorted(files - found)
    if missing:
        errors.append(f"{source}: missing exports: {', '.join(missing)}")
    extra = sorted(found - files)
    if extra:
        errors.append(f"{source}: not in docs/dist/{version}/: {', '.join(extra)}")
    return errors


def checksum_errors(snapshot: Path, digests: dict[str, str]) -> list[str]:
    """Require one checksum per expected export. Never open paths from the list."""
    path = snapshot / "checksums.sha256"
    label = path.relative_to(ROOT)
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except (OSError, UnicodeError) as exc:
        return [f"{label}: {exc}"]

    errors = []
    expected = {str((snapshot / name).relative_to(ROOT)) for name in EXPORTS}
    seen = set()
    for number, line in enumerate(lines, 1):
        match = re.fullmatch(r"([0-9a-f]{64})  (.+)", line)
        if not match:
            errors.append(f"{label}:{number}: invalid checksum entry")
            continue
        digest, name = match.groups()
        if name not in expected:
            errors.append(f"{label}:{number}: unexpected path {name}")
        elif name in seen:
            errors.append(f"{label}:{number}: duplicate path {name}")
        elif name in digests and digest != digests[name]:
            errors.append(f"{label}:{number}: SHA-256 mismatch for {name}")
        seen.add(name)
    for name in sorted(expected - seen):
        errors.append(f"{label}: missing checksum for {name}")
    return errors


def snapshot_errors(snapshot: Path) -> list[str]:
    errors = []
    digests = {}
    for name in EXPORTS:
        target = snapshot / name
        try:
            data = target.read_bytes()
            digests[str(target.relative_to(ROOT))] = hashlib.sha256(data).hexdigest()
            if (ROOT / "dist" / name).read_bytes() != data:
                errors.append(f"dist/{name} differs from {target.relative_to(ROOT)}")
        except OSError as exc:
            errors.append(str(exc))
    try:
        if (ROOT / "dist/corpus.md").read_bytes() != (ROOT / "docs/llms-full.txt").read_bytes():
            errors.append("dist/corpus.md differs from docs/llms-full.txt")
    except OSError as exc:
        errors.append(str(exc))
    errors.extend(checksum_errors(snapshot, digests))
    return errors


def main() -> int:
    try:
        manifest = json.loads((ROOT / "dist/manifest.json").read_text(encoding="utf-8"))
        version = "v" + manifest["corpus_version"]
        if not re.fullmatch(r"v[0-9]+(?:\.[0-9]+)+", version):
            raise ValueError(f"invalid corpus version {version!r}")
    except (OSError, KeyError, TypeError, ValueError) as exc:
        print(f"ERROR: dist/manifest.json: {exc}", file=sys.stderr)
        return 1

    snapshot = ROOT / "docs" / "dist" / version
    try:
        files = {path.name for path in snapshot.iterdir() if path.is_file()}
    except OSError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    errors = snapshot_errors(snapshot)
    for extra in sorted(files - set(EXPORTS) - {"checksums.sha256"}):
        errors.append(f"unexpected export in docs/dist/{version}/: {extra}")
    for path, parse in (("docs/corpus.html", jsonld_names), ("docs/llms.txt", llms_names)):
        try:
            names = parse((ROOT / path).read_text(encoding="utf-8"), version)
            errors.extend(report(path, names, files, version))
        except (OSError, ValueError) as exc:
            errors.append(f"{path}: {exc}")

    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        print(f"\nSite export check failed with {len(errors)} error(s).", file=sys.stderr)
        return 1

    print(
        f"OK: export bytes, checksums, full text and both link lists match "
        f"docs/dist/{version}/."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
