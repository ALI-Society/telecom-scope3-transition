"""Bind historical proposals to the reviewed text, independently of queue positions."""

import argparse
import hashlib
import json
from pathlib import Path
import re

if __package__:
    from .proposal_rows import proposals, read_rows
else:
    from proposal_rows import proposals, read_rows

ROOT = Path(__file__).resolve().parents[1]
ACTIONS = {"applicata", "corretta", "già_applicata", "duplicata", "respinta", "obsoleta"}
REVIEW = {"accolta", "respinta", "riformulata"}


def digest(text):
    return hashlib.sha256(text.encode()).hexdigest()


def fingerprint(row):
    return digest(json.dumps(row, ensure_ascii=False, sort_keys=True))


def validate(rows, sheet, review, sections, queue, read_line):
    errors = []
    ids = [row["id"] for row in rows]
    if sorted(ids) != sorted(sheet) or not set(review) <= set(ids):
        errors.append("missing, unexpected or duplicate proposal or review ID")
    seen = set()
    for row in rows:
        rid = row["id"]
        p = sheet.get(rid)
        if not p:
            continue
        if row["proposal_sha256"] != fingerprint(p):
            errors.append(f"{rid}: historical proposal changed")
        for field in ("exiting", "entering"):
            if digest(" ".join(p[field].split())) != p["hash_" + field]:
                errors.append(f"{rid}: invalid {field} hash")
        if row["decision"] not in ACTIONS or not row["reason"].strip() or not row["bindings"]:
            errors.append(f"{rid}: incomplete decision")
        if rid in review:
            if (row["review"] not in REVIEW or row["review_sha256"] != fingerprint(review[rid])
                    or row["section_sha256"] != digest(sections[rid])):
                errors.append(f"{rid}: review or prior wording mismatch")
        elif row["review"] != "-":
            errors.append(f"{rid}: no such earlier request")
        if ("[ISO-IEC-30134-2," in p["entering"] + p["exiting"]) != bool(row.get("pending")):
            errors.append(f"{rid}: unresolved ISO reference mismatch")
        for binding in row["bindings"]:
            order = binding["order"]
            c = queue[order]
            if order in seen or fingerprint(c) != binding["proof_sha256"]:
                errors.append(f"{rid}: duplicate or changed queue record {order}")
            seen.add(order)
            location = f"{c['file']}:{c['line']}"
            if location != binding["location"] or c["file"] != p["location"].rsplit(":", 1)[0]:
                errors.append(f"{rid}: wrong corpus location {location}")
                continue
            line = read_line(c["file"], c["line"])
            if digest(line) != binding["line_sha256"] or c["sentence"] not in line:
                errors.append(f"{rid}: text changed at {location}")
            if not binding["before"].strip() or c["verdict"] != "supported" or not c["quote"].strip():
                errors.append(f"{rid}: missing evidence at {location}")
            if row["decision"] == "applicata" and p["entering"] not in line:
                errors.append(f"{rid}: literal replacement absent")
            if row["decision"] in {"già_applicata", "respinta", "obsoleta"} and binding["before"] != c["sentence"]:
                errors.append(f"{rid}: historical decision changed the sentence")
            for ref in ("covered_by", "duplicate_of"):
                if ref in c and queue[c[ref]]["sentence"] != c["sentence"]:
                    errors.append(f"{rid}: unrelated {ref} in queue {order}")
    return errors


def check_files(root, records):
    """Hash only files cited in this review, once per distinct path."""
    errors = []
    hashes = {}
    for c in records:
        sources = [{"path": c["read_from"], "sha256": c["sha256"]}, *c.get("also_read", [])]
        for item in sources:
            path = (root / item["path"]).resolve()
            if not path.is_relative_to(root / ".verify"):
                raise ValueError(f"invalid evidence path {path}")
            if path not in hashes:
                with path.open("rb") as stream:
                    if path.suffix == ".pdf" and not stream.read(5) == b"%PDF-":
                        errors.append(f"invalid PDF: {path}")
                    stream.seek(0)
                    hashes[path] = hashlib.file_digest(stream, "sha256").hexdigest()
            if hashes[path] != item["sha256"]:
                errors.append(f"{c['order']}: checksum mismatch for {path}")
    return errors


def render(rows, queue):
    lines = [
        "# Decisioni sulle 68 proposte editoriali", "",
        "Revisione delegata del 24 dicembre 2026 sul testo di `2a3fd471`. "
        "Non attribuisce approvazioni retroattive al proprietario.", "",
        "Gli ID identificano la [scheda originaria](proposal-sheet.md). "
        "La seconda decisione riguarda la richiesta storica nel [registro delle 43](claim-replacements-review.md). "
        "Il trattino indica che quella richiesta non esiste. Le due versioni possono differire. "
        "La formulazione finale prevale su entrambe.", "",
        "Il [registro strutturato](editorial-decisions.json) conserva le frasi precedenti e le impronte. "
        "La [coda](claim-check-queue.json) conserva estratti, pagine, percorsi e SHA-256 delle prove. "
        "Le posizioni di coda sono riferimenti, non identificativi delle proposte.", "",
        "Per le proposte 175, 177 e 182 sono stati esaminati GHGP-S3 §7.3 e cap. 11 "
        "e gli allegati II–IV del regolamento UE 2024/1364. La guida interna è distinta dalle prescrizioni. "
        "Per 183 e 187 resta in sospeso il riscontro diretto della clausola ISO a pagamento. "
        "Il corpus usa la formula pubblica dell’allegato III(a) e il §5.5 di GHGP-S3.", "",
    ]
    for row in rows:
        lines.extend([f"## {row['id']} · {row['decision'].replace('_', ' ')}", "",
                      f"Richiesta storica **{row['review']}**. {row['reason']}", ""])
        if row.get("pending"):
            lines.extend([f"**PENDING** — {row['pending']}", ""])
        for binding in row["bindings"]:
            c = queue[binding["order"]]
            lines.extend([f"**Coda {c['order']}** · [`{binding['location']}`]"
                          f"(../../{c['file']}#L{c['line']}) · {c['source_page']}", "",
                          "> " + c["sentence"], ""])
    return "\n".join(lines)


def check(root=ROOT, write=False):
    folder = root / "docs/reports"
    page = folder / "editorial-decisions.md"

    def read_line(name, number):
        path = (root / name).resolve()
        if not path.is_relative_to(root / "corpus") or number < 1:
            raise ValueError(f"invalid location {name}:{number}")
        return path.read_text(encoding="utf-8").splitlines()[number - 1]

    try:
        rows = json.loads((folder / "editorial-decisions.json").read_text(encoding="utf-8"))
        sheet = {int(p["id"]): p for p in proposals(folder / "proposal-sheet.md")}
        review = read_rows(folder / "claim-replacements-review.md", review=True)
        history = (folder / "claim-replacements.md").read_text(encoding="utf-8")
        sections = {int(s.split(".", 1)[0]): s for s in re.split(r"^## (?=\d+\.)", history, flags=re.M)[1:]}
        checks = json.loads((folder / "claim-check-queue.json").read_text(encoding="utf-8"))["checks"]
        queue = {c["order"]: c for c in checks}
        if len(queue) != len(checks) or len(sheet) != 68 or len(review) != 43:
            return ["unexpected historical coverage or duplicate queue order"]
        errors = validate(rows, sheet, review, sections, queue, read_line)
        errors.extend(check_files(root, (queue[b["order"]] for r in rows for b in r["bindings"])))
        expected = render(rows, queue)
        if not errors and write:
            page.write_text(expected, encoding="utf-8")
        elif page.read_text(encoding="utf-8") != expected:
            errors.append("editorial-decisions.md is stale")
        return errors
    except (OSError, ValueError, IndexError, KeyError, TypeError) as exc:
        return [f"editorial decisions: {exc}"]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="regenerate only the readable page")
    issues = check(write=parser.parse_args().write)
    for problem in issues:
        print(problem)
    raise SystemExit(int(bool(issues)))
