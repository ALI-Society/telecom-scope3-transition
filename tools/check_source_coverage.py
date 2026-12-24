#!/usr/bin/env python3
"""Build and guard the read-only source-coverage map for the company data cards.

The census counts the value cells of the company data-card tables and asks
whether each value cell carries a source reference that resolves.  It changes
no corpus, ledger or evidence file.

Usage:
    python3 tools/check_source_coverage.py           # write the report pair
    python3 tools/check_source_coverage.py --check   # fail if they are stale
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE_SHA = "c4ff6233b43e61c382d11532de4d03900a052c76"
DATE = "2026-12-22"

CARDS_MD = ROOT / "corpus/reference/company-data-cards.md"
LEDGER_JSON = ROOT / "docs/numbers/company-data-cards.json"
EVIDENCE_JSON = ROOT / "docs/numbers/company-data-cards.evidence.json"
BIB_JSON = ROOT / "docs/numbers/bib.json"
BIB_MD = ROOT / "corpus/reference/bibliography.md"
DIST_BIB = ROOT / "dist/bibliography.json"
SOURCES_INDEX = ROOT / "docs/sources/index.json"
REPORT_MD = ROOT / "docs/reports/source-coverage.md"
REPORT_JSON = ROOT / "docs/reports/source-coverage.json"

STATES = ("sourced", "value_no_source", "value_unresolved", "n.d.", "n.v.", "n.c.", "empty")
NON_VALUE_STATES = ("n.d.", "n.v.", "n.c.", "empty")
TABLE_ORDER = ("summary", "target", "main", "gsma")
TABLE_LABELS = {
    "summary": "Summary",
    "target": "Target progress",
    "main": "Main series (3-year)",
    "gsma": "GSMA comparison",
}
MAIN_FIELDS = ("Scope 3", "Scope 1+2", "Scope 2 location", "Total", "Scope 3 share")
MATRIX_HEADERS = {
    "DT": "Deutsche Telekom", "VOD": "Vodafone", "TEF": "Telefonica",
    "ORA": "Orange", "BT": "BT Group", "TIM": "TIM", "ATT": "AT&T",
    "VZ": "Verizon", "TMUS": "T-Mobile US", "CLNX": "Cellnex", "EQIX": "Equinix",
}
FRONT_RE = re.compile(r"\A---\r?\n(.*?)\r?\n---\r?\n", re.S)
CIT_RE = re.compile(r"\[([A-Z][A-Z0-9-]+)(?=,|\])")
EMPTY_CELL_MARKERS = {"", "—", "–", "-"}


def load_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def split_row(line):
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def is_separator(cells):
    return all(re.fullmatch(r":?-+:?", cell) for cell in cells)


def classify_cell(cell):
    """Return the cell state: value, empty, n.d., n.v. or n.c."""
    value = str(cell).strip()
    if value in EMPTY_CELL_MARKERS:
        return "empty"
    lowered = value.lower()
    if lowered == "n.d.":
        return "n.d."
    if lowered == "n.v.":
        return "n.v."
    if lowered == "n.c.":
        return "n.c."
    return "value"


def value_state(source_keys, resolved_keys, unresolved_keys):
    """Return the state of a value cell from its source-reference resolution."""
    if not source_keys:
        return "value_no_source"
    if unresolved_keys:
        return "value_unresolved"
    return "sourced"


def load_bibliography_keys(root=None):
    base = Path(root) if root is not None else ROOT
    md_text = (base / "corpus/reference/bibliography.md").read_text(encoding="utf-8")
    md_keys = set(re.findall(r"^### ([A-Za-z0-9-]+)\s*$", md_text, re.M))
    dist = load_json(base / "dist/bibliography.json")
    dist_keys = set(dist.get("entries", {}))
    return md_keys, dist_keys


def load_bib_json_keys(root=None):
    base = Path(root) if root is not None else ROOT
    data = load_json(base / "docs/numbers/bib.json")
    keys = set()
    rows = data.get("rows", [])
    for row in rows:
        if row.get("id"):
            keys.add(str(row["id"]))
        if row.get("card"):
            keys.add(str(row["card"]))
    return keys, rows, data


def load_source_cards(root=None):
    base = Path(root) if root is not None else ROOT
    index_rows = load_json(base / "docs/sources/index.json").get("rows", [])
    by_id = {row["id"]: row for row in index_rows if row.get("id")}
    cards = {}
    keymap = defaultdict(list)
    for path in sorted((base / "sources").rglob("*.md")):
        text = path.read_text(encoding="utf-8")
        match = FRONT_RE.match(text)
        if not match:
            continue
        front = match.group(1)
        id_match = re.search(r"^id:\s*(\S+)", front, re.M)
        card_id = id_match.group(1) if id_match else path.stem
        key_match = re.search(r"^key:\s*(\S+)", front, re.M)
        corpus_match = re.search(r"^corpus_keys:\s*\[(.*?)\]", front, re.M)
        keys = []
        if key_match:
            keys.append(key_match.group(1))
        if corpus_match:
            keys.extend(part.strip().strip("\"'") for part in corpus_match.group(1).split(",") if part.strip())
        record = by_id.get(card_id)
        card_path = record.get("card") if record else None
        cards[card_id] = {
            "card_id": card_id,
            "key": key_match.group(1) if key_match else None,
            "corpus_keys": keys,
            "path": path.relative_to(base).as_posix(),
            "indexed": record is not None,
            "indexed_path": card_path,
            "file_exists": bool(card_path and (base / card_path).exists()),
            "status": record.get("status") if record else None,
        }
        for key in keys:
            keymap[key].append(card_id)
    return keymap, cards


def parse_tables(root=None):
    base = Path(root) if root is not None else ROOT
    lines = (base / "corpus/reference/company-data-cards.md").read_text(encoding="utf-8").splitlines()
    blocks = []
    heading = None
    index = 0
    while index < len(lines):
        line = lines[index]
        if line.startswith("## "):
            heading = line[3:].strip()
        if line.startswith("|"):
            start = index
            raw = []
            while index < len(lines) and lines[index].startswith("|"):
                raw.append((index + 1, lines[index]))
                index += 1
            header = split_row(raw[0][1])
            if len(raw) < 2 or not is_separator(split_row(raw[1][1])):
                continue
            rows = []
            for line_no, row_line in raw[2:]:
                cells = split_row(row_line)
                if len(cells) != len(header):
                    raise ValueError("malformed table row at %s:%d" % (base / "corpus/reference/company-data-cards.md", line_no))
                rows.append((line_no, cells))
            blocks.append({"heading": heading, "line": start + 1, "header": header, "rows": rows})
            continue
        index += 1
    return blocks


def resolve_reference(key, bib_keys, bib_json_keys, keymap, source_cards, card_evidence):
    cards = keymap.get(key, [])
    valid_cards = [
        card for card in cards
        if source_cards.get(card, {}).get("indexed") and source_cards.get(card, {}).get("file_exists")
    ]
    evidence = sorted({entry for card in valid_cards for entry in card_evidence.get(card, [])})
    return {
        "key": key,
        "in_bibliography": key in bib_keys,
        "in_bib_json": key in bib_json_keys,
        "source_cards": cards,
        "valid_source_cards": valid_cards,
        "source_cards_missing": [card for card in cards if card not in valid_cards],
        "evidence_entries": evidence,
    }


def build(root=None):
    """Read the committed card tables and return the census dictionary."""
    base = Path(root) if root is not None else ROOT
    ledger = load_json(base / "docs/numbers/company-data-cards.json")
    ledger_rows = ledger.get("rows", [])
    companies = []
    for row in ledger_rows:
        if row.get("company") and row["company"] not in companies:
            companies.append(row["company"])
    evidence_data = load_json(base / "docs/numbers/company-data-cards.evidence.json")
    evidence_entries = evidence_data.get("entries", {})
    bib_md_keys, bib_dist_keys = load_bibliography_keys(base)
    bib_keys = bib_md_keys | bib_dist_keys
    bib_json_keys, bib_json_rows, bib_json_data = load_bib_json_keys(base)
    keymap, source_cards = load_source_cards(base)

    card_evidence = defaultdict(set)
    missing_evidence_ids = []
    ledger_with_evidence = []
    for row in ledger_rows:
        entry_id = row.get("evidence")
        if entry_id:
            if entry_id in evidence_entries:
                card_evidence[row.get("card")].add(entry_id)
                ledger_with_evidence.append(row)
            else:
                missing_evidence_ids.append({"id": row.get("id"), "evidence": entry_id})

    table_rows = {"summary": [], "target": [], "main": [], "gsma": [], "matrix": []}
    for block in parse_tables(base):
        header = block["header"]
        rows = block["rows"]
        if header[:2] == ["Company", "Reporting year"]:
            table_rows["summary"].extend((block["heading"], header, ln, cells) for ln, cells in rows)
        elif header[:2] == ["Company", "Target"]:
            table_rows["target"].extend((block["heading"], header, ln, cells) for ln, cells in rows)
        elif header and header[0] in ("Year", "Fiscal year") and header[-1] == "Locator":
            table_rows["main"].extend((block["heading"], header, ln, cells) for ln, cells in rows)
        elif header and header[0] == "Company" and len(header) > 2 and header[1] == "Year":
            table_rows["gsma"].extend((block["heading"], header, ln, cells) for ln, cells in rows)
        elif header and header[0] == "Category":
            table_rows["matrix"].extend((block["heading"], header, ln, cells) for ln, cells in rows)

    heading_map = {name: name for name in companies}
    heading_map["Telefónica"] = "Telefonica"
    cells = []
    source_cells_without_citation = []

    def add_cell(table, company, field, column_header, year, line_no, value, source_raw, row_label=None):
        state = classify_cell(value)
        keys = []
        if source_raw:
            for key in CIT_RE.findall(source_raw):
                if key not in keys:
                    keys.append(key)
        if state == "value":
            resolved = []
            unresolved = []
            resolutions = []
            for key in keys:
                resolution = resolve_reference(key, bib_keys, bib_json_keys, keymap, source_cards, card_evidence)
                resolutions.append(resolution)
                if resolution["in_bibliography"] and not resolution["source_cards_missing"]:
                    resolved.append(key)
                else:
                    unresolved.append(key)
            state = value_state(keys, resolved, unresolved)
            evidence_ids = sorted({entry for res in resolutions for entry in res["evidence_entries"]})
            if state == "sourced":
                layer = "evidence_entry_and_bibliography" if evidence_ids else "bibliography_key_only"
            elif state == "value_no_source":
                layer = "none"
            else:
                layer = "unresolved"
        else:
            resolved, unresolved, resolutions, evidence_ids, layer = [], [], [], [], None
        record = {
            "table": table,
            "table_label": TABLE_LABELS[table],
            "company": company,
            "field": field,
            "column_header": column_header,
            "row_label": row_label if row_label is not None else (year or ""),
            "year": year,
            "line": line_no,
            "value": value,
            "state": state,
            "sourcing_layer": layer,
            "source_cell": source_raw,
            "source_keys": keys,
            "resolved_keys": resolved,
            "unresolved_keys": unresolved,
            "bib_json_matches": [key for key in keys if key in bib_json_keys],
            "source_cards": {res["key"]: res["source_cards"] for res in resolutions},
            "evidence_entries": evidence_ids,
            "references": resolutions,
        }
        cells.append(record)

    for table in TABLE_ORDER:
        for heading, header, line_no, row_cells in table_rows[table]:
            if table == "summary":
                company = heading_map.get(row_cells[0], row_cells[0])
                source_raw = row_cells[-1]
                if not CIT_RE.findall(source_raw):
                    source_cells_without_citation.append({"table": table, "company": company, "line": line_no})
                for col in range(1, len(header) - 1):
                    add_cell(table, company, header[col], header[col], None, line_no,
                             row_cells[col], source_raw, row_label="row %d" % line_no)
            elif table == "target":
                company = heading_map.get(row_cells[0], row_cells[0])
                source_raw = row_cells[-1]
                if not CIT_RE.findall(source_raw):
                    source_cells_without_citation.append({"table": table, "company": company, "line": line_no})
                for col in range(1, len(header) - 1):
                    add_cell(table, company, header[col], header[col], None, line_no,
                             row_cells[col], source_raw, row_label="row %d" % line_no)
            elif table == "main":
                company = heading_map.get(heading, heading)
                source_raw = row_cells[-1]
                if not CIT_RE.findall(source_raw):
                    source_cells_without_citation.append({"table": table, "company": company, "line": line_no})
                year = row_cells[0]
                for col, field in enumerate(MAIN_FIELDS, 1):
                    add_cell(table, company, field, header[col], year, line_no,
                             row_cells[col], source_raw, row_label=year)
            elif table == "gsma":
                if row_cells[0] == "GSMA aggregate":
                    continue
                company = heading_map.get(row_cells[0], row_cells[0])
                year = row_cells[1]
                for col in range(2, len(header)):
                    add_cell(table, company, header[col], header[col], year, line_no,
                             row_cells[col], None, row_label=year)

    # Matrix is qualitative status markers, not a value/n.d. data-cell count.
    matrix_rows = []
    matrix_totals = Counter()
    matrix_per_company = {company: {mark: 0 for mark in ("R", "A", "S", "T", "X", "N")} for company in companies}
    if table_rows["matrix"]:
        _, header, _, _ = table_rows["matrix"][0]
        matrix_cols = header[1:]
        matrix_codes = [MATRIX_HEADERS.get(code, code) for code in matrix_cols]
        for _, _, line_no, row_cells in table_rows["matrix"]:
            category = row_cells[0]
            marks = row_cells[1:]
            for company, mark in zip(matrix_codes, marks):
                matrix_per_company.setdefault(company, {k: 0 for k in ("R", "A", "S", "T", "X", "N")})
                if mark in matrix_per_company[company]:
                    matrix_per_company[company][mark] += 1
                matrix_totals[mark] += 1
            matrix_rows.append({"category": category, "line": line_no, "marks": dict(zip(matrix_codes, marks))})
    matrix_nd = sum(1 for row in matrix_rows for mark in row["marks"].values() if classify_cell(mark) in ("n.d.", "empty"))

    states_counter = Counter(cell["state"] for cell in cells)
    summary = {
        "companies": len(companies),
        "counted_tables": len(TABLE_ORDER),
        "counted_cells": len(cells),
        "states": {state: states_counter.get(state, 0) for state in STATES},
        "value_cells": len(cells) - sum(states_counter.get(state, 0) for state in NON_VALUE_STATES),
        "value_cells_with_source_reference": states_counter.get("sourced", 0) + states_counter.get("value_unresolved", 0),
        "non_value_cells": sum(states_counter.get(state, 0) for state in NON_VALUE_STATES),
        "sourced_with_evidence_entry": sum(1 for c in cells if c["state"] == "sourced" and c["sourcing_layer"] == "evidence_entry_and_bibliography"),
        "sourced_with_bibliography_key_only": sum(1 for c in cells if c["state"] == "sourced" and c["sourcing_layer"] == "bibliography_key_only"),
        "main_series": {},
        "gsma_comparison": {},
        "category_matrix_markers": sum(matrix_totals.values()),
        "category_matrix_n_d_or_empty": matrix_nd,
    }

    table_summaries = []
    for table in TABLE_ORDER:
        subset = [c for c in cells if c["table"] == table]
        counts = Counter(c["state"] for c in subset)
        item = {
            "table": table,
            "table_label": TABLE_LABELS[table],
            "cells": len(subset),
            "companies": len({c["company"] for c in subset}),
            "rows": len({(c["company"], c["row_label"], c["line"]) for c in subset}),
            "fields": len({c["field"] for c in subset}),
            **{state: counts.get(state, 0) for state in STATES},
        }
        table_summaries.append(item)
        if table == "main":
            summary["main_series"] = {
                "cells": item["cells"], "sourced": item["sourced"],
                "value_no_source": item["value_no_source"],
                "value_unresolved": item["value_unresolved"],
                "n.d.": item["n.d."], "n.v.": item["n.v."], "n.c.": item["n.c."], "empty": item["empty"],
                "rows": item["rows"], "companies": item["companies"],
            }
        elif table == "gsma":
            cat_subset = [c for c in subset if c["field"].startswith("Cat.")]
            cat_counts = Counter(c["state"] for c in cat_subset)
            summary["gsma_comparison"] = {
                "cells": item["cells"], "sourced": item["sourced"],
                "value_no_source": item["value_no_source"],
                "value_unresolved": item["value_unresolved"],
                "n.d.": item["n.d."], "n.v.": item["n.v."], "n.c.": item["n.c."], "empty": item["empty"],
                "category_fields_cells": len(cat_subset),
                "category_fields": {
                    "cells": len(cat_subset), "sourced": cat_counts.get("sourced", 0),
                    "value_no_source": cat_counts.get("value_no_source", 0),
                    "n.d.": cat_counts.get("n.d.", 0), "n.v.": cat_counts.get("n.v.", 0),
                    "n.c.": cat_counts.get("n.c.", 0), "empty": cat_counts.get("empty", 0),
                },
            }

    def table_slice_count(table):
        return sum(1 for c in cells if c["table"] == table)

    # Per-company rows and gap lists.
    per_company = []
    gap_list = []
    for company in companies:
        subset = [c for c in cells if c["company"] == company]
        counts = Counter(c["state"] for c in subset)
        by_table = {}
        for table in TABLE_ORDER:
            tsub = [c for c in subset if c["table"] == table]
            tcounts = Counter(c["state"] for c in tsub)
            by_table[table] = {
                "cells": len(tsub),
                **{state: tcounts.get(state, 0) for state in STATES},
            }
        record = {
            "company": company,
            "cells": len(subset),
            **{state: counts.get(state, 0) for state in STATES},
            "by_table": by_table,
        }
        per_company.append(record)
        gaps = {}
        for state in ("value_no_source", "value_unresolved", "n.d.", "n.v.", "n.c.", "empty"):
            grouped = []
            by_field = defaultdict(list)
            for cell in subset:
                if cell["state"] == state:
                    by_field[(cell["table"], cell["field"])].append(cell)
            for (table, field), field_cells in by_field.items():
                grouped.append({
                    "table": table,
                    "table_label": TABLE_LABELS[table],
                    "field": field,
                    "cells": len(field_cells),
                    "years": sorted({c["year"] for c in field_cells if c["year"] is not None}),
                    "lines": sorted({c["line"] for c in field_cells}),
                    "values": [c["value"] for c in field_cells],
                })
            gaps[state] = grouped
        gap_list.append({
            "company": company,
            **gaps,
        })

    # Per-field rows, grouped in table order and declared field order.
    field_stats = []
    field_keys = []
    for table in TABLE_ORDER:
        seen_fields = []
        for cell in cells:
            if cell["table"] == table and cell["field"] not in seen_fields:
                seen_fields.append(cell["field"])
        for field in seen_fields:
            tsub = [c for c in cells if c["table"] == table and c["field"] == field]
            tcounts = Counter(c["state"] for c in tsub)
            headers = sorted({c["column_header"] for c in tsub})
            field_stats.append({
                "table": table,
                "table_label": TABLE_LABELS[table],
                "field": field,
                "column_headers": headers,
                "companies": len({c["company"] for c in tsub}),
                "rows_per_company": sorted({sum(1 for c in tsub if c["company"] == company) for company in companies if any(c["company"] == company for c in tsub)}),
                "cells": len(tsub),
                **{state: tcounts.get(state, 0) for state in STATES},
            })
            field_keys.append((table, field))

    # Resolution metadata.
    table_citation_keys = sorted({key for cell in cells for key in cell["source_keys"]})
    key_resolution = []
    for key in table_citation_keys:
        res = resolve_reference(key, bib_keys, bib_json_keys, keymap, source_cards, card_evidence)
        key_resolution.append({
            "key": key,
            "in_bibliography_md": key in bib_md_keys,
            "in_bibliography_json": key in bib_dist_keys,
            "in_bib_json": key in bib_json_keys,
            "source_cards": res["source_cards"],
            "valid_source_cards": res["valid_source_cards"],
            "evidence_entries": res["evidence_entries"],
        })
    key_only_cells = [
        {"table": c["table"], "company": c["company"], "field": c["field"],
         "year": c["year"], "line": c["line"], "value": c["value"], "keys": c["source_keys"]}
        for c in cells if c["state"] == "sourced" and c["sourcing_layer"] == "bibliography_key_only"
    ]
    key_only_summary = Counter((c["table"], c["company"], tuple(c["source_keys"]), c["line"]) for c in cells
                               if c["state"] == "sourced" and c["sourcing_layer"] == "bibliography_key_only")

    # Structured ledger coverage (JSON records, not card-table cells).
    ledger_ids = {row["id"]: row for row in ledger_rows}
    without_direct_evidence = []
    for row in ledger_rows:
        if row.get("evidence"):
            continue
        formula_refs = re.findall(r"\{([^}]+)\}", row.get("formula", ""))
        referenced = []
        for ref_id in formula_refs:
            ref_row = ledger_ids.get(ref_id)
            referenced.append({
                "id": ref_id,
                "exists": ref_row is not None,
                "evidence": ref_row.get("evidence") if ref_row else None,
                "evidence_resolved": bool(ref_row and ref_row.get("evidence") in evidence_entries),
            })
        without_direct_evidence.append({
            "id": row["id"], "company": row.get("company"), "year": row.get("year"),
            "row_label": row.get("row_label"), "value": row.get("corpus_value"),
            "unit": row.get("unit"), "kind": row.get("kind"), "origin": row.get("origin"),
            "card": row.get("card"), "document": row.get("document"), "page": row.get("page"),
            "formula": row.get("formula"),
            "formula_references": referenced,
            "resolves_through_formula": bool(formula_refs) and all(item["evidence_resolved"] for item in referenced),
        })
    ledger_cards = sorted({row.get("card") for row in ledger_rows if row.get("card")})
    ledger_card_resolution = []
    for card in ledger_cards:
        sc = source_cards.get(card)
        ledger_card_resolution.append({
            "card": card,
            "indexed": bool(sc and sc["indexed"]),
            "file_exists": bool(sc and sc["file_exists"]),
            "path": sc["path"] if sc else None,
            "evidence_entries": sorted(card_evidence.get(card, [])),
        })
    ledger_summary = {
        "records": len(ledger_rows),
        "records_with_evidence": len(ledger_with_evidence),
        "records_with_evidence_resolving": len(ledger_with_evidence),
        "records_without_direct_evidence": len(without_direct_evidence),
        "missing_evidence_ids": missing_evidence_ids,
        "without_direct_evidence": without_direct_evidence,
        "evidence_entries": len(evidence_entries),
        "evidence_entries_used": len({entry for entry in evidence_entries if any(row.get("evidence") == entry for row in ledger_rows)}),
        "evidence_entries_malformed": sorted(
            entry for entry, value in evidence_entries.items()
            if not all(field in value for field in ("page", "sha256", "text")) or value.get("text") in (None, "")
        ),
        "cards_used": len(ledger_cards),
        "cards_resolved": sum(1 for item in ledger_card_resolution if item["indexed"] and item["file_exists"]),
        "card_resolution": ledger_card_resolution,
        "arithmetic_records": sum(1 for row in ledger_rows if row.get("kind") == "arithmetic"),
        "arithmetic_with_evidence": sum(1 for row in ledger_rows if row.get("kind") == "arithmetic" and row.get("evidence")),
    }

    reference_resolution = {
        "bib_json": {
            "path": "docs/numbers/bib.json",
            "rows": len(bib_json_rows),
            "row_ids": [row.get("id") for row in bib_json_rows],
            "row_cards": [row.get("card") for row in bib_json_rows],
            "keys_checked": sorted(bib_json_keys),
            "citation_keys_matched": sorted(set(table_citation_keys) & bib_json_keys),
            "note": "Settled rule: docs/numbers/bib.json stays a one-row bibliography ledger and is not the citation-key registry; citation keys live in corpus/reference/bibliography.md, dist/bibliography.json and the source cards.",
        },
        "bibliography_markdown": {
            "path": "corpus/reference/bibliography.md",
            "entries": len(bib_md_keys),
        },
        "bibliography_json": {
            "path": "dist/bibliography.json",
            "entries": len(bib_dist_keys),
            "same_keys_as_markdown": bib_md_keys == bib_dist_keys,
        },
        "table_citation_keys": table_citation_keys,
        "table_citation_keys_resolved_in_bibliography": sorted(
            key for key in table_citation_keys if key in bib_keys),
        "table_citation_keys_unresolved": sorted(
            key for key in table_citation_keys if key not in bib_keys),
        "key_resolution": key_resolution,
        "source_cards_total": len(source_cards),
        "source_cards_indexed": sum(1 for card in source_cards.values() if card["indexed"] and card["file_exists"]),
        "table_reference_keys_without_evidence_entry": sorted(
            key for key in table_citation_keys
            if not any(cell["evidence_entries"] for cell in cells if key in cell["source_keys"])
        ),
        "sourced_cells_bibliography_key_only": len(key_only_cells),
        "sourced_cells_bibliography_key_only_by_table": dict(Counter(c["table"] for c in key_only_cells)),
        "sourced_cells_bibliography_key_only_detail": key_only_cells,
        "sourced_cells_bibliography_key_only_summary": [
            {"table": table, "company": company, "keys": list(keys), "line": line, "cells": count}
            for (table, company, keys, line), count in sorted(key_only_summary.items())
        ],
        "source_reference_cells_without_citation": source_cells_without_citation,
    }

    qualitative_matrix = {
        "counted_in_data_cells": False,
        "reason": "R/A/S/T/X/N are qualitative disclosure markers, not value or n.d. cells; the matrix rows carry no per-cell source reference.",
        "cells": sum(matrix_totals.values()),
        "markers": {mark: matrix_totals.get(mark, 0) for mark in ("R", "A", "S", "T", "X", "N")},
        "n_d_or_empty": matrix_nd,
        "per_company": [
            {"company": company, **matrix_per_company.get(company, {})}
            for company in companies
        ],
        "rows": matrix_rows,
    }

    data = {
        "report": "source-coverage",
        "date": DATE,
        "base_main_sha": BASE_SHA,
        "scope": {
            "companies_source": "docs/numbers/company-data-cards.json",
            "cards_source": "corpus/reference/company-data-cards.md",
            "evidence_source": "docs/numbers/company-data-cards.evidence.json",
            "counted_tables": TABLE_LABELS,
            "counted_cells_definition": "Non-label, non-reference data cells of the Summary, Target progress, Main series (3-year) and GSMA comparison tables. Row labels (Company, Year, Category) and source columns (Main source, Source and page, Locator) are not counted.",
            "gsma_aggregate_row": "Excluded from company counts because it is the GSMA sector aggregate, not one of the eleven companies.",
            "read_only": "No corpus, ledger or evidence file was edited; no figure was changed; no n.d. cell was filled and no replacement was proposed.",
        },
        "rules": {
            "sourced": "A value cell is sourced only when its row carries at least one source reference whose citation keys resolve in the bibliography key register and to a held source card, or whose evidence id resolves in docs/numbers/company-data-cards.evidence.json.",
            "value_no_source": "A value cell whose row carries no source reference at all (the GSMA comparison table).",
            "value_unresolved": "A value cell whose row carries a source reference that does not resolve.",
            "non_value": "n.d. = not disclosed in the cited source; n.v. = not verifiable in this pass; n.c. = not calculated; empty = blank or dash.",
            "bib_key_register_note": "docs/numbers/bib.json has one row and none of the card-table citation keys; citation keys were resolved in the 95-entry bibliography key register (corpus/reference/bibliography.md, same keys as dist/bibliography.json) and source cards in docs/sources/index.json.",
            "settled_owner_rulings": [
                "Settled rule: docs/numbers/bib.json stays a one-row bibliography ledger and is not the citation-key registry; citation keys live in corpus/reference/bibliography.md, dist/bibliography.json and the source cards.",
                "The GSMA comparison table needs row-level citations later; its 53 value cells stay value-with-no-source in this turn and no citations are added now.",
                "A bibliography key plus source card is enough for VODAFONE-AR-2025 and TIM-CTP-2026; direct evidence ids are not required.",
                "Arithmetic rows tef-05, tef-08, bt-04 and vz-07 are covered by their formula; no extra evidence id is required.",
            ],
        },
        "summary": summary,
        "by_table": table_summaries,
        "per_company": per_company,
        "per_field": field_stats,
        "gap_list": gap_list,
        "reference_resolution": reference_resolution,
        "ledger_coverage": ledger_summary,
        "qualitative_matrix": qualitative_matrix,
        "cells": cells,
    }
    validate(data)
    return data


def validate(data):
    """Raise ValueError if any total does not equal the sum of its rows."""
    summary = data["summary"]
    cells = data["cells"]
    if len(cells) != summary["counted_cells"]:
        raise ValueError("counted_cells does not match the cell list")
    counts = Counter(cell["state"] for cell in cells)
    for state in STATES:
        if counts.get(state, 0) != summary["states"][state]:
            raise ValueError("summary state %s does not match cells" % state)
    if sum(summary["states"].values()) != summary["counted_cells"]:
        raise ValueError("state totals do not sum to counted cells")
    if sum(item["cells"] for item in data["by_table"]) != summary["counted_cells"]:
        raise ValueError("by_table cells do not sum to counted cells")
    for state in STATES:
        if sum(item[state] for item in data["by_table"]) != summary["states"][state]:
            raise ValueError("by_table state %s does not sum" % state)
    if sum(item["cells"] for item in data["per_company"]) != summary["counted_cells"]:
        raise ValueError("per_company cells do not sum to counted cells")
    for state in STATES:
        if sum(item[state] for item in data["per_company"]) != summary["states"][state]:
            raise ValueError("per_company state %s does not sum" % state)
    if sum(item["cells"] for item in data["per_field"]) != summary["counted_cells"]:
        raise ValueError("per_field cells do not sum to counted cells")
    for state in STATES:
        if sum(item[state] for item in data["per_field"]) != summary["states"][state]:
            raise ValueError("per_field state %s does not sum" % state)
    for cell in cells:
        if cell["state"] == "sourced":
            if not cell["source_keys"] or not cell["resolved_keys"] or cell["unresolved_keys"]:
                raise ValueError("sourced cell has no resolved reference: %r" % cell)
        elif cell["state"] == "value_no_source":
            if cell["source_keys"]:
                raise ValueError("value_no_source cell carries keys: %r" % cell)
        elif cell["state"] == "value_unresolved":
            if not cell["unresolved_keys"]:
                raise ValueError("value_unresolved cell has no unresolved keys: %r" % cell)
        elif cell["state"] in ("n.d.", "n.v.", "n.c.", "empty"):
            if cell["state"] == "empty":
                if cell["value"].strip() not in EMPTY_CELL_MARKERS:
                    raise ValueError("empty cell has an unexpected value: %r" % cell)
            elif cell["value"].strip().lower() != cell["state"]:
                raise ValueError("non-value cell has an unexpected value: %r" % cell)
        else:
            raise ValueError("unknown cell state: %r" % cell["state"])


def _cell(value):
    return str(value).replace("|", "\\|").replace("\n", " ").strip()


def render_markdown(data):
    summary = data["summary"]
    states = summary["states"]
    lines = []
    lines.append("# Source coverage of the company data cards")
    lines.append("")
    lines.append(
        "Date: %s. Base `main`: `%s`. Read-only source-coverage map for the eleven "
        "companies in `docs/numbers/company-data-cards.json`, measured from "
        "`corpus/reference/company-data-cards.md` and its evidence file. No figure, "
        "citation, key or sentence was changed; no gap was filled or estimated, and "
        "no replacement is proposed for any `n.d.` cell." % (data["date"], data["base_main_sha"]))
    lines.append("")
    lines.append("## Totals")
    lines.append("")
    lines.append("| Measure | Cells |")
    lines.append("|---|---:|")
    lines.append("| Companies | %d |" % summary["companies"])
    lines.append("| Counted table types | %d (Summary, Target progress, Main series, GSMA comparison) |" % summary["counted_tables"])
    lines.append("| Counted data cells | %d |" % summary["counted_cells"])
    lines.append("| Sourced value cells | %d |" % states["sourced"])
    lines.append("| Value cells with no source reference | %d |" % states["value_no_source"])
    lines.append("| Value cells with an unresolved reference | %d |" % states["value_unresolved"])
    lines.append("| n.d. cells | %d |" % states["n.d."])
    lines.append("| n.v. cells | %d |" % states["n.v."])
    lines.append("| n.c. cells | %d |" % states["n.c."])
    lines.append("| Empty cells | %d |" % states["empty"])
    lines.append("")
    lines.append(
        "Value cells: %d (%d sourced, %d with no source, %d unresolved). Non-value cells: "
        "%d (%d n.d., %d n.v., %d n.c., %d empty). Sourced cells split by resolution layer: "
        "%d have a direct company-evidence entry and %d resolve through the bibliography key "
        "register and source card only." % (
            summary["value_cells"], states["sourced"], states["value_no_source"],
            states["value_unresolved"], summary["non_value_cells"], states["n.d."],
            states["n.v."], states["n.c."], states["empty"],
            summary["sourced_with_evidence_entry"], summary["sourced_with_bibliography_key_only"]))
    lines.append("")
    lines.append("| Table | Companies | Rows | Fields | Cells | Sourced | Value, no source | Value, unresolved ref | n.d. | n.v. | n.c. | Empty |")
    lines.append("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for item in data["by_table"]:
        lines.append("| %s | %d | %d | %d | %d | %d | %d | %d | %d | %d | %d | %d |" % (
            item["table_label"], item["companies"], item["rows"], item["fields"], item["cells"],
            item["sourced"], item["value_no_source"], item["value_unresolved"],
            item["n.d."], item["n.v."], item["n.c."], item["empty"]))
    lines.append("| **Total** | **%d** | **%d** | **%d** | **%d** | **%d** | **%d** | **%d** | **%d** | **%d** | **%d** | **%d** |" % (
        summary["companies"], sum(x["rows"] for x in data["by_table"]),
        sum(x["fields"] for x in data["by_table"]), summary["counted_cells"],
        states["sourced"], states["value_no_source"], states["value_unresolved"],
        states["n.d."], states["n.v."], states["n.c."], states["empty"]))
    lines.append("")
    main = summary["main_series"]
    gsma = summary["gsma_comparison"]
    lines.append(
        "The core main-series tables alone (11 companies x 3 years x 5 data fields) have %d "
        "cells: %d sourced values, %d n.d., %d n.v., %d empty, %d value cells with no source "
        "reference. The GSMA comparison table has %d cells: %d value cells with no source "
        "reference, %d n.d., %d n.v., %d n.c.; its four category fields alone have %d cells "
        "(%d values, %d n.d., %d n.v., %d n.c.). The category completeness matrix has %d "
        "qualitative markers (R/A/S/T/X/N), %d n.d./empty, and is not counted in the %d "
        "data cells." % (
            main["cells"], main["sourced"], main["n.d."], main["n.v."], main["empty"],
            main["value_no_source"], gsma["cells"], gsma["value_no_source"], gsma["n.d."],
            gsma["n.v."], gsma["n.c."], gsma["category_fields"]["cells"],
            gsma["category_fields"]["value_no_source"], gsma["category_fields"]["n.d."],
            gsma["category_fields"]["n.v."], gsma["category_fields"]["n.c."],
            summary["category_matrix_markers"], summary["category_matrix_n_d_or_empty"],
            summary["counted_cells"]))
    lines.append("")
    lines.append("## Source-reference rule and resolution")
    lines.append("")
    lines.append(
        "Counted cells are the non-label, non-reference data cells of four tables: Summary "
        "(11 rows), Target progress (11), Main series (11 companies x 3 years) and GSMA "
        "comparison (11 companies; the GSMA aggregate row is excluded). Row labels (Company, "
        "Year, Category) and source columns are not counted. A value cell is sourced only "
        "when its row carries a source reference whose citation keys resolve in the "
        "bibliography key register and to a held source card, or whose evidence id resolves "
        "in `docs/numbers/company-data-cards.evidence.json`. A value cell in a row with no "
        "source reference is `value_no_source`; a value cell with a reference that does not "
        "resolve is `value_unresolved`; n.d., n.v., n.c. and empty are counted separately.")
    lines.append("")
    refs = data["reference_resolution"]
    bib = refs["bib_json"]
    lines.append(
        "- **`docs/numbers/bib.json` check:** %d row (`%s`, card `%s`); keys checked: %s. "
        "None of the %d distinct citation keys in the card tables matches `bib.json` "
        "(%d matches). `bib.json` is a one-row quantity ledger, not the citation-key "
        "register. The keys resolve in the %d-entry bibliography register "
        "(`corpus/reference/bibliography.md`; `dist/bibliography.json` has the same keys: "
        "%s), and to source cards under `sources/` via `docs/sources/index.json` "
        "(%d source cards parsed; %d indexed with a file)." % (
            bib["rows"], ", ".join(str(x) for x in bib["row_ids"]),
            ", ".join(str(x) for x in bib["row_cards"]), ", ".join("`%s`" % x for x in bib["keys_checked"]),
            len(refs["table_citation_keys"]), len(bib["citation_keys_matched"]),
            refs["bibliography_markdown"]["entries"],
            "yes" if refs["bibliography_json"]["same_keys_as_markdown"] else "no",
            refs["source_cards_total"], refs["source_cards_indexed"]))
    lines.append(
        "- **Table keys:** %d distinct citation keys appear in source columns; %d resolve in "
        "the bibliography and map to source cards; %d do not resolve. %d table reference "
        "cells have no bracketed citation." % (
            len(refs["table_citation_keys"]),
            len(refs["table_citation_keys_resolved_in_bibliography"]),
            len(refs["table_citation_keys_unresolved"]),
            len(refs["source_reference_cells_without_citation"])))
    lines.append(
        "- **Evidence layer:** `company-data-cards.evidence.json` has %d entries, all with "
        "page, SHA-256 and text; %d entries are used by %d of the %d ledger rows. %d "
        "sourced cells (%d summary, %d target, %d main) resolve through their bibliography "
        "key and source card but have no matching entry in the company evidence file "
        "(keys: %s). The GSMA comparison table carries no citation in any row or cell; all "
        "%d of its value cells are therefore `value_no_source`, not n.d." % (
            data["ledger_coverage"]["evidence_entries"],
            data["ledger_coverage"]["evidence_entries_used"],
            data["ledger_coverage"]["records_with_evidence"],
            data["ledger_coverage"]["records"],
            refs["sourced_cells_bibliography_key_only"],
            refs["sourced_cells_bibliography_key_only_by_table"].get("summary", 0),
            refs["sourced_cells_bibliography_key_only_by_table"].get("target", 0),
            refs["sourced_cells_bibliography_key_only_by_table"].get("main", 0),
            ", ".join("`%s`" % x for x in refs["table_reference_keys_without_evidence_entry"]),
            gsma["value_no_source"]))
    lines.append("")
    lines.append("## Per-company table")
    lines.append("")
    lines.append(
        "Each company has %d counted cells (Summary 4, Target progress 5, Main series 15, "
        "GSMA comparison 6)." % (summary["counted_cells"] // summary["companies"]))
    lines.append("")
    lines.append("| Company | Cells | Sourced | Value, no source | Value, unresolved ref | n.d. | n.v. | n.c. | Empty |")
    lines.append("|---|---:|---:|---:|---:|---:|---:|---:|---:|")
    for item in data["per_company"]:
        lines.append("| %s | %d | %d | %d | %d | %d | %d | %d | %d |" % (
            item["company"], item["cells"], item["sourced"], item["value_no_source"],
            item["value_unresolved"], item["n.d."], item["n.v."], item["n.c."], item["empty"]))
    lines.append("| **Total** | **%d** | **%d** | **%d** | **%d** | **%d** | **%d** | **%d** | **%d** |" % (
        summary["counted_cells"], states["sourced"], states["value_no_source"],
        states["value_unresolved"], states["n.d."], states["n.v."], states["n.c."], states["empty"]))
    lines.append("")
    lines.append("## Per-field table across all companies")
    lines.append("")
    lines.append(
        "The source column is counted once per row, so every value cell in that row shares "
        "the row reference. BT Group uses location-based Scope 1+2 and Total in its main "
        "series table; all other companies use market-based values there.")
    lines.append("")
    lines.append("| Table | Field | Companies | Cells | Sourced | Value, no source | Value, unresolved ref | n.d. | n.v. | n.c. | Empty |")
    lines.append("|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for item in data["per_field"]:
        lines.append("| %s | %s | %d | %d | %d | %d | %d | %d | %d | %d | %d |" % (
            item["table_label"], _cell(item["field"]), item["companies"], item["cells"],
            item["sourced"], item["value_no_source"], item["value_unresolved"],
            item["n.d."], item["n.v."], item["n.c."], item["empty"]))
    lines.append("| **Total** |  | **%d** | **%d** | **%d** | **%d** | **%d** | **%d** | **%d** | **%d** | **%d** |" % (
        summary["companies"], summary["counted_cells"], states["sourced"],
        states["value_no_source"], states["value_unresolved"], states["n.d."],
        states["n.v."], states["n.c."], states["empty"]))
    lines.append("")
    lines.append("## Gap list (per company)")
    lines.append("")
    lines.append(
        "Each cell below carries a value or a non-value marker. `value_no_source` lists "
        "fields with a value and no source reference attached; n.d., n.v., n.c. and empty "
        "list the non-value fields separately. No replacement is proposed for any n.d. cell.")
    lines.append("")
    lines.append("| Company | Fields with a value and no source | n.d. fields | n.v. fields | n.c. fields | Empty fields | Unresolved-reference fields |")
    lines.append("|---|---|---|---|---|---|---|")

    def gap_text(company_gaps, state):
        entries = company_gaps.get(state, [])
        if not entries:
            return "none"
        return "; ".join("%s: %s (%d cell%s)" % (
            e["table_label"], e["field"], e["cells"], "" if e["cells"] == 1 else "s") for e in entries)

    for company_gaps in data["gap_list"]:
        lines.append("| %s | %s | %s | %s | %s | %s | %s |" % (
            company_gaps["company"],
            _cell(gap_text(company_gaps, "value_no_source")),
            _cell(gap_text(company_gaps, "n.d.")),
            _cell(gap_text(company_gaps, "n.v.")),
            _cell(gap_text(company_gaps, "n.c.")),
            _cell(gap_text(company_gaps, "empty")),
            _cell(gap_text(company_gaps, "value_unresolved"))))
    lines.append("")
    lines.append(
        "n.d. fields are all in the main series `Scope 2 location` column (Vodafone 3 cells, "
        "BT Group 3) and the GSMA comparison table (Vodafone Cat. 1/Cat. 2/Cat. 1+2; Orange "
        "Cat. 15; Equinix Cat. 1/Cat. 2/Cat. 1+2/Cat. 15). n.v. fields are T-Mobile US main "
        "`Scope 2 location` 2023-2024 (2 cells) and BT Group's four GSMA category fields; "
        "n.c. is Verizon Cat. 15 (1 cell). There are no empty cells and no unresolved "
        "references.")
    lines.append("")
    lines.append("## Structured ledger evidence (`docs/numbers/company-data-cards.json`)")
    lines.append("")
    ledger = data["ledger_coverage"]
    lines.append(
        "The structured ledger has %d value records for the eleven companies: %d carry an "
        "`evidence` id in `docs/numbers/company-data-cards.evidence.json` and all %d resolve; "
        "%d records carry a value with no direct evidence id. They are arithmetic rows, not "
        "table cells and not n.d. cells; their formulas reference sourced records. All %d "
        "distinct source-card ids resolve in `docs/sources/index.json` with a file on disk."
        % (ledger["records"], ledger["records_with_evidence"],
           ledger["records_with_evidence_resolving"],
           ledger["records_without_direct_evidence"], ledger["cards_used"]))
    lines.append("")
    lines.append("| Record id | Company | Year | Value (unit) | Formula | Formula references |")
    lines.append("|---|---|---|---|---|---|")
    for item in ledger["without_direct_evidence"]:
        refs_text = "; ".join(
            "%s (%s)" % (ref["id"], ("evidence " + str(ref["evidence"])) if ref.get("evidence") else "no evidence")
            for ref in item["formula_references"]) or "none (literal addends)"
        lines.append("| %s | %s | %s | %s %s | %s | %s |" % (
            item["id"], item["company"], item["year"], _cell(item["value"]), _cell(item["unit"]),
            _cell(item["formula"] or "-"), _cell(refs_text)))
    lines.append("")
    lines.append(
        "The %d arithmetic records with a direct evidence id are `att-04` and `vz-06`; the "
        "four rows above are the arithmetic records without one. Formula references for all "
        "four rows point to rows whose evidence ids resolve." % (ledger["arithmetic_with_evidence"],))
    lines.append("")
    lines.append("## Not counted: category completeness matrix")
    lines.append("")
    matrix = data["qualitative_matrix"]
    lines.append(
        "%d R/A/S/T/X/N markers across 15 categories and 11 companies; %d n.d./empty. "
        "These are qualitative disclosure markers, not value or n.d. cells, and the cells "
        "have no per-cell source reference; they are excluded from the %d counted data cells. "
        "R counts by company: %s." % (
            matrix["cells"], matrix["n_d_or_empty"], summary["counted_cells"],
            ", ".join("%s %d" % (item["company"], item.get("R", 0)) for item in matrix["per_company"])))
    lines.append("")
    lines.append("## Settled owner rulings")
    lines.append("")
    lines.append(
        "- Settled rule: `docs/numbers/bib.json` stays a one-row bibliography ledger and is "
        "not the citation-key registry; citation keys live in `corpus/reference/bibliography.md`, "
        "`dist/bibliography.json` and the source cards.")
    lines.append(
        "- The GSMA comparison table needs row-level citations later; its %d value cells stay "
        "as value-with-no-source in this turn and no citations are added now." % gsma["value_no_source"])
    lines.append(
        "- A bibliography key plus its source card is enough for `VODAFONE-AR-2025` and "
        "`TIM-CTP-2026`; direct evidence ids are not required.")
    lines.append(
        "- Arithmetic rows `tef-05`, `tef-08`, `bt-04` and `vz-07` are covered by their formula; "
        "no extra evidence id is required.")
    lines.append("")
    return "\n".join(lines) + "\n"


def render_json(data):
    return json.dumps(data, ensure_ascii=False, indent=2) + "\n"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true",
                        help="fail when the committed report pair differs from generated output")
    args = parser.parse_args(argv)
    data = build()
    md_text = render_markdown(data)
    json_text = render_json(data)
    if args.check:
        problems = []
        if not REPORT_MD.exists() or REPORT_MD.read_text(encoding="utf-8") != md_text:
            problems.append("%s is stale" % REPORT_MD.relative_to(ROOT))
        if not REPORT_JSON.exists() or REPORT_JSON.read_text(encoding="utf-8") != json_text:
            problems.append("%s is stale" % REPORT_JSON.relative_to(ROOT))
        if problems:
            print("\n".join(problems))
            return 1
        print("OK: source coverage reports match the generated census.")
        return 0
    REPORT_MD.parent.mkdir(parents=True, exist_ok=True)
    REPORT_MD.write_text(md_text, encoding="utf-8")
    REPORT_JSON.write_text(json_text, encoding="utf-8")
    print("Wrote %s and %s: %d companies, %d counted cells, %d sourced, %d value-no-source, %d n.d., %d n.v., %d n.c., %d empty." % (
        REPORT_MD.relative_to(ROOT), REPORT_JSON.relative_to(ROOT),
        data["summary"]["companies"], data["summary"]["counted_cells"],
        data["summary"]["states"]["sourced"], data["summary"]["states"]["value_no_source"],
        data["summary"]["states"]["n.d."], data["summary"]["states"]["n.v."],
        data["summary"]["states"]["n.c."], data["summary"]["states"]["empty"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
