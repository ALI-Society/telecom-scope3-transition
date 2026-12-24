"""Refresh derived inventory and current distribution from validated inputs.

Use the committed dist/ build, including its original generated_at timestamp.
No corpus, schema, prior version, or source document is rewritten.
"""

import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

if __package__:
    from . import check_site_exports as site
else:
    import check_site_exports as site

ROOT = site.ROOT


def update_counts(text, manifest, tables, corrections):
    """Only replace the derived counts in the machine-readable index."""
    fields = (
        (r"\d+ JSON Lines chunks", f"{manifest['chunk_count']} JSON Lines chunks"),
        (r"\d+ citation keys", f"{manifest['bibliography_keys']} citation keys"),
        (r"\d+ corrections recorded", f"{corrections['count']} corrections recorded"),
        (r"(?<=verification.html\): )(?:twenty-nine|\d+) corrections,",
         f"{corrections['count']} corrections,"),
        (r"\d+ rows across \d+ tables", f"{tables['row_count']} rows across {tables['table_count']} tables"),
    )
    for pattern, replacement in fields:
        text, count = re.subn(pattern, replacement, text)
        if count != 1:
            raise ValueError(f"docs/llms.txt: expected exactly one {pattern!r}")
    return text


def run(tool, *flags):
    subprocess.run([sys.executable, f"tools/{tool}.py", *flags], cwd=ROOT, check=True)


def main():
    # Fail before writing if this checkout cannot reproduce the source exports.
    run("build_corpus", "--check")
    run("validate_corpus_exports")
    run("build_corrections", "--check")
    run("export_tables", "--check")
    run("check_tables")
    dist = ROOT / "dist"
    files = {name: (dist / name).read_bytes() for name in site.EXPORTS}
    manifest = json.loads(files["manifest.json"])
    version = "v" + manifest["corpus_version"]
    if not re.fullmatch(r"v[0-9]+(?:\.[0-9]+)+", version):
        raise ValueError(f"invalid corpus version {version!r}")
    snapshot = ROOT / "docs/dist" / version
    index = ROOT / "docs/llms.txt"
    counts = update_counts(index.read_text(encoding="utf-8"), manifest,
                           json.loads(files["tables.json"]), json.loads(files["corrections.json"]))
    checksums = "".join(
        f"{hashlib.sha256(files[name]).hexdigest()}  docs/dist/{version}/{name}\n"
        for name in sorted(files)
    )
    run("inventory_numbers")
    run("inventory_numbers", "--check")
    snapshot.mkdir(parents=True, exist_ok=True)
    for name, data in files.items():
        (snapshot / name).write_bytes(data)
    (snapshot / "checksums.sha256").write_bytes(checksums.encode())
    (ROOT / "docs/llms-full.txt").write_bytes(files["corpus.md"])
    index.write_bytes(counts.encode())
    run("check_site_exports")


if __name__ == "__main__":
    main()
