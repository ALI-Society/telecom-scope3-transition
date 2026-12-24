#!/usr/bin/env python3
"""Regression tests for counts declared in public pages and metadata.

Every test family reads its expected value from the structured file that
declares it, or from the public page being guarded, and recomputes the actual
value from the repository files.  A failure names the count, the expected and
found values, the files they came from, and the files to inspect.

Only values that have no structured home are constants in this module: the
site-structure link and JSON-LD counts declared at
``docs/reports/declared-count-regression.md:30``.  The file and line are named
beside each constant.

Offline.  The tests read only committed files and call the same parser as
``tools/check_site_structure.py``.
"""

from __future__ import annotations

import csv
import io
import json
import re
import sys
import unittest
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "tests"))

import check_site_structure  # noqa: E402
import verify_sources  # noqa: E402
from test_page_ledger_provenance import (  # noqa: E402
    page_pairs,
    published_pages,
    table_rows as html_table_rows,
)

# Site-structure counts with no structured file.  Public declaration:
# docs/reports/declared-count-regression.md:30.
EXPECTED_LOCAL_LINKS = 886  # docs/reports/declared-count-regression.md:30
EXPECTED_JSONLD_BLOCKS = 2  # docs/reports/declared-count-regression.md:30

WORD_NUMBERS = {
    "eleven": 11,
    "eighteen": 18,
    "thirty-three": 33,
}


def read_text(relative: str) -> str:
    return (ROOT / relative).read_text(encoding="utf-8")


def read_json(relative: str):
    return json.loads(read_text(relative))


def count_message(label: str, expected: int, found: int,
                  expected_source: str, found_source: str) -> str:
    return (
        f"{label} changed: expected {expected} from {expected_source}; "
        f"found {found} in {found_source}. "
        f"Check {expected_source} and {found_source}."
    )


def site_structure_counts() -> tuple[int, int, int]:
    """Return HTML pages, local links and JSON-LD blocks under docs/."""
    root = (ROOT / "docs").resolve()
    paths = sorted(root.rglob("*.html"))
    pages = {}
    for path in paths:
        page, _errors = check_site_structure.parse_page(path, root)
        if page is not None:
            pages[path.resolve()] = page

    local_links = 0
    for page in pages.values():
        for link in page.links:
            value = link.value.strip()
            if not value:
                continue
            try:
                parts = urlsplit(value)
            except ValueError:
                continue
            if not parts.scheme and not parts.netloc:
                local_links += 1
    jsonld_blocks = sum(len(page.jsonld) for page in pages.values())
    return len(paths), local_links, jsonld_blocks


class CountCase(unittest.TestCase):
    """Shared assertion helpers with a useful failure message."""

    def check_count(self, label: str, expected: int, found: int,
                    expected_source: str, found_source: str) -> None:
        if expected != found:
            self.fail(count_message(label, expected, found,
                                    expected_source, found_source))

    def check_declaration(self, relative: str, label: str, pattern: str,
                          expected, expected_source: str) -> None:
        """Check every match of *pattern* in *relative* against *expected*."""
        text = read_text(relative)
        matches = list(re.finditer(pattern, text, re.MULTILINE | re.DOTALL))
        expected_values = list(expected) if isinstance(expected, (list, tuple)) else [expected]
        if not matches:
            self.fail(
                f"{label} declaration is missing in {relative}: expected "
                f"{expected} from {expected_source}; found no matching text in "
                f"{relative}. Check {relative} and {expected_source}."
            )
        for match in matches:
            line = text.count("\n", 0, match.start()) + 1
            if len(match.groups()) != len(expected_values):
                self.fail(
                    f"test pattern for {label} in {relative}:{line} has "
                    f"{len(match.groups())} groups, expected "
                    f"{len(expected_values)} values"
                )
            for index, expected_value in enumerate(expected_values, start=1):
                found = int(match.group(index))
                suffix = f" group {index}" if len(expected_values) > 1 else ""
                self.check_count(
                    f"{label}{suffix}",
                    expected_value,
                    found,
                    expected_source,
                    f"{relative}:{line}",
                )

    def check_word_declaration(self, relative: str, label: str, pattern: str,
                               expected: int, expected_source: str) -> None:
        """Like check_declaration for a spelled-out number in group 1."""
        text = read_text(relative)
        matches = list(re.finditer(pattern, text, re.MULTILINE | re.DOTALL))
        if not matches:
            self.fail(
                f"{label} declaration is missing in {relative}: expected "
                f"{expected} from {expected_source}; found no matching text in "
                f"{relative}. Check {relative} and {expected_source}."
            )
        for match in matches:
            line = text.count("\n", 0, match.start()) + 1
            word = match.group(1).lower()
            if word not in WORD_NUMBERS:
                self.fail(
                    f"{label} uses unknown number word {word!r} in "
                    f"{relative}:{line}; expected {expected} from "
                    f"{expected_source}. Check {relative} and {expected_source}."
                )
            self.check_count(label, expected, WORD_NUMBERS[word],
                             expected_source, f"{relative}:{line}")


class CorpusManifestCountsTest(CountCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.manifest = read_json("dist/manifest.json")
        cls.routing = read_json("dist/routing.json")
        cls.chunks = [
            json.loads(line)
            for line in read_text("dist/corpus.jsonl").splitlines()
            if line.strip()
        ]

    def test_corpus_document_chunk_and_markdown_counts(self) -> None:
        manifest = self.manifest
        routing = self.routing
        documents_actual = len({str(chunk["doc_id"]) for chunk in self.chunks})
        chunks_actual = len(self.chunks)
        markdown_files_actual = len(list((ROOT / "corpus").rglob("*.md")))
        documents_metadata = manifest["document_count"]
        chunks_metadata = manifest["chunk_count"]

        self.check_count(
            "indexed document count",
            documents_metadata,
            documents_actual,
            "dist/manifest.json document_count",
            "dist/corpus.jsonl unique doc_id values",
        )
        self.check_count(
            "indexed_document_count",
            documents_metadata,
            manifest["indexed_document_count"],
            "dist/manifest.json document_count",
            "dist/manifest.json indexed_document_count",
        )
        self.check_count(
            "manifest documents list",
            documents_metadata,
            len(manifest["documents"]),
            "dist/manifest.json document_count",
            "dist/manifest.json documents list",
        )
        self.check_count(
            "retrieval chunk count",
            chunks_metadata,
            chunks_actual,
            "dist/manifest.json chunk_count",
            "dist/corpus.jsonl lines",
        )
        self.check_count(
            "manifest per-document chunk sum",
            chunks_metadata,
            sum(int(document.get("chunks", 0)) for document in manifest["documents"]),
            "dist/manifest.json chunk_count",
            "dist/manifest.json documents[].chunks",
        )
        self.check_count(
            "routing document_count",
            documents_metadata,
            routing["document_count"],
            "dist/manifest.json document_count",
            "dist/routing.json document_count",
        )
        self.check_count(
            "routing routes list",
            documents_metadata,
            len(routing["routes"]),
            "dist/manifest.json document_count",
            "dist/routing.json routes list",
        )
        self.check_count(
            "routing per-route chunk sum",
            chunks_metadata,
            sum(int(route.get("chunks", 0)) for route in routing["routes"]),
            "dist/manifest.json chunk_count",
            "dist/routing.json routes[].chunks",
        )
        self.check_count(
            "markdown_file_count",
            manifest["markdown_file_count"],
            markdown_files_actual,
            "dist/manifest.json markdown_file_count",
            "corpus/**/*.md",
        )

        # Public declarations of the document and chunk counts.
        self.check_declaration(
            "README.md", "README indexed documents",
            r"structured knowledge base of (\d+) indexed documents",
            documents_metadata, "dist/manifest.json document_count",
        )
        self.check_declaration(
            "docs/index.html", "index stat Indexed documents",
            r'<span class="stat-value">(\d+)</span><span class="stat-label">Indexed documents</span>',
            documents_metadata, "dist/manifest.json document_count",
        )
        self.check_declaration(
            "docs/index.html", "index stat Retrieval chunks",
            r'<span class="stat-value">(\d+)</span><span class="stat-label">Retrieval chunks</span>',
            chunks_metadata, "dist/manifest.json chunk_count",
        )
        self.check_declaration(
            "docs/index.html", "index summary counts",
            r"The corpus contains (\d+) indexed documents and (\d+) retrieval chunks; all \d+ bibliography entries are cited in the text\.",
            [documents_metadata, chunks_metadata],
            "dist/manifest.json document_count and chunk_count",
        )
        self.check_declaration(
            "docs/index.html", "index organisation caption",
            r"How the corpus is organised</span> (\d+) indexed documents across eight editorial parts",
            documents_metadata, "dist/manifest.json document_count",
        )
        self.check_declaration(
            "docs/index.html", "index canonical text line",
            r"The (\d+) indexed documents, the bibliography and the glossary",
            documents_metadata, "dist/manifest.json document_count",
        )
        self.check_declaration(
            "docs/corpus.html", "corpus page metadata documents",
            r"Index of the (\d+) indexed documents in the telecommunications Scope 3 corpus\.",
            documents_metadata, "dist/manifest.json document_count",
        )
        self.check_declaration(
            "docs/corpus.html", "corpus JSON-LD documents and chunks",
            r": (\d+) indexed documents, (\d+) retrieval chunks, \d+ bibliography entries",
            [documents_metadata, chunks_metadata],
            "dist/manifest.json document_count and chunk_count",
        )
        self.check_declaration(
            "docs/corpus.html", "corpus manifest description",
            r"Inventory of the (\d+) indexed documents with editorial order",
            documents_metadata, "dist/manifest.json document_count",
        )
        self.check_declaration(
            "docs/corpus.html", "corpus map caption",
            r"(\d+) indexed documents in eight parts",
            documents_metadata, "dist/manifest.json document_count",
        )
        self.check_declaration(
            "docs/corpus.html", "corpus body document and chunk counts",
            r"The corpus contains (\d+) indexed documents, (\d+) retrieval chunks and \d+ sources;",
            [documents_metadata, chunks_metadata],
            "dist/manifest.json document_count and chunk_count",
        )
        self.check_declaration(
            "docs/corpus.html", "corpus snapshot chunk count",
            r"refreshes those fields with (\d+) chunks and \d+ corrections",
            chunks_metadata, "dist/manifest.json chunk_count",
        )
        self.check_declaration(
            "docs/data.html", "data corpus.jsonl chunks",
            r"corpus\.jsonl</code></a></td><td>(\d+) retrieval chunks\.",
            chunks_metadata, "dist/manifest.json chunk_count",
        )
        self.check_declaration(
            "docs/data.html", "data manifest documents",
            r"manifest\.json</code></a></td><td>The (\d+) indexed documents",
            documents_metadata, "dist/manifest.json document_count",
        )
        self.check_declaration(
            "docs/data.html", "data snapshot chunk count",
            r"refreshes the exports with (\d+) chunks and \d+ corrections",
            chunks_metadata, "dist/manifest.json chunk_count",
        )


class BibliographyCountsTest(CountCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.manifest = read_json("dist/manifest.json")
        cls.bibliography = read_json("dist/bibliography.json")
        cls.markdown_keys = re.findall(
            r"^###\s+([A-Z][A-Z0-9-]+)\s*$",
            read_text("corpus/reference/bibliography.md"),
            re.MULTILINE,
        )

    def test_bibliography_key_counts(self) -> None:
        manifest_keys = self.manifest["bibliography_keys"]
        export_count = self.bibliography["entry_count"]
        export_entries = len(self.bibliography["entries"])
        markdown_count = len(self.markdown_keys)

        self.check_count(
            "manifest bibliography_keys",
            manifest_keys,
            export_count,
            "dist/manifest.json bibliography_keys",
            "dist/bibliography.json entry_count",
        )
        self.check_count(
            "bibliography export entries",
            export_count,
            export_entries,
            "dist/bibliography.json entry_count",
            "dist/bibliography.json entries keys",
        )
        self.check_count(
            "bibliography markdown entries",
            manifest_keys,
            markdown_count,
            "dist/manifest.json bibliography_keys",
            "corpus/reference/bibliography.md ### headings",
        )

        self.check_declaration(
            "README.md", "README cited sources",
            r"All (\d+) cited sources with identifiers and links",
            manifest_keys, "dist/manifest.json bibliography_keys",
        )
        self.check_declaration(
            "README.md", "README bibliography entries",
            r"The bibliography contains (\d+) entries, and every entry is cited in the corpus\.",
            manifest_keys, "dist/manifest.json bibliography_keys",
        )
        self.check_declaration(
            "docs/index.html", "index stat Cited sources",
            r'<span class="stat-value">(\d+)</span><span class="stat-label">Cited sources</span>',
            manifest_keys, "dist/manifest.json bibliography_keys",
        )
        self.check_declaration(
            "docs/index.html", "index bibliography entries",
            r"all (\d+) bibliography entries are cited in the text\.",
            manifest_keys, "dist/manifest.json bibliography_keys",
        )
        self.check_declaration(
            "docs/corpus.html", "corpus JSON-LD bibliography entries",
            r"indexed documents, \d+ retrieval chunks, (\d+) bibliography entries",
            manifest_keys, "dist/manifest.json bibliography_keys",
        )
        self.check_declaration(
            "docs/corpus.html", "corpus bibliography description",
            r"The (\d+) citation keys with reference text",
            manifest_keys, "dist/manifest.json bibliography_keys",
        )
        self.check_declaration(
            "docs/corpus.html", "corpus body bibliography citations",
            r"retrieval chunks and (\d+) sources; all (\d+) are cited in the text\.",
            [manifest_keys, manifest_keys],
            "dist/manifest.json bibliography_keys",
        )
        self.check_declaration(
            "docs/corpus.html", "corpus bibliography table row",
            r"The (\d+) bibliography entries, all cited in the corpus",
            manifest_keys, "dist/manifest.json bibliography_keys",
        )
        self.check_declaration(
            "docs/bibliography.html", "bibliography page sources",
            r"The (\d+) sources cited in the corpus\.",
            manifest_keys, "dist/manifest.json bibliography_keys",
        )
        self.check_declaration(
            "docs/bibliography.html", "bibliography page entries",
            r"This page renders the (\d+) entries in the bibliography register",
            manifest_keys, "dist/manifest.json bibliography_keys",
        )


class SiteStructureCountsTest(CountCase):
    def test_html_page_link_and_jsonld_counts(self) -> None:
        site_numbers = read_json("docs/reports/site-numbers.json")["counts"]
        expected_pages = site_numbers["pages"]
        pages, links, jsonld = site_structure_counts()

        self.check_count(
            "HTML pages under docs/",
            expected_pages,
            pages,
            "docs/reports/site-numbers.json counts.pages (also docs/reports/site-numbers.md:25)",
            "docs/**/*.html parsed by tools/check_site_structure.py",
        )
        self.check_declaration(
            "docs/reports/site-numbers.md", "site-numbers Pages read",
            r"^Pages read: (\d+)\.$",
            expected_pages, "docs/reports/site-numbers.json counts.pages",
        )
        self.check_count(
            "local links under docs/",
            EXPECTED_LOCAL_LINKS,
            links,
            "docs/reports/declared-count-regression.md:30 (no structured file holds this count)",
            "docs/**/*.html parsed by tools/check_site_structure.py",
        )
        self.check_count(
            "JSON-LD blocks under docs/",
            EXPECTED_JSONLD_BLOCKS,
            jsonld,
            "docs/reports/declared-count-regression.md:30 (no structured file holds this count)",
            "docs/**/*.html parsed by tools/check_site_structure.py",
        )
        self.check_declaration(
            "docs/reports/declared-count-regression.md",
            "declared site-structure line",
            r"Site structure \(`python3 tools/check_site_structure\.py`\): "
            r"(\d+) HTML pages, (\d+) local links, (\d+) JSON-LD blocks\.",
            [expected_pages, EXPECTED_LOCAL_LINKS, EXPECTED_JSONLD_BLOCKS],
            "docs/reports/site-numbers.json counts.pages and "
            "docs/reports/declared-count-regression.md:30",
        )


class SiteNumbersReportHeaderTest(CountCase):
    def test_site_numbers_report_header_matches_census_json(self) -> None:
        counts = read_json("docs/reports/site-numbers.json")["counts"]
        rows = [
            ("in the register", "register"),
            ("declared text", "text"),
            ("declared structural", "declared_structural"),
            ("excluded by shape", "shapes"),
            ("orphans", "orphans"),
            ("structural, excluded", "excluded"),
            ("number tokens read", "numbers"),
        ]
        for label, key in rows:
            self.check_declaration(
                "docs/reports/site-numbers.md",
                f"site-number census {label}",
                r"^\|\s*" + re.escape(label) + r"\s*\|\s*(\d+)\s*\|$",
                counts[key],
                f"docs/reports/site-numbers.json counts.{key}",
            )
        self.check_declaration(
            "docs/reports/site-numbers.md", "site-number census Pages read",
            r"^Pages read: (\d+)\.$",
            counts["pages"],
            "docs/reports/site-numbers.json counts.pages",
        )


class TableExportCountsTest(CountCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.tables_doc = read_json("dist/tables.json")

    def test_table_export_counts(self) -> None:
        tables = self.tables_doc
        table_list = tables["tables"]
        table_count_actual = len(table_list)
        row_count_actual = sum(len(table.get("rows", [])) for table in table_list)
        csv_rows = list(csv.reader(io.StringIO(read_text("dist/tables.csv"))))
        csv_row_count = sum(1 for row in csv_rows[1:] if any(cell.strip() for cell in row))
        verification_tables = [
            table for table in table_list
            if str(table.get("table_id", "")).startswith("VER-")
        ]
        company_table = next(
            table for table in table_list
            if table.get("table_id") == "COMP-1"
        )
        company_rows = len(company_table.get("rows", []))
        companies = len({row.get("company") for row in company_table.get("rows", [])})

        self.check_count(
            "table_count",
            tables["table_count"],
            table_count_actual,
            "dist/tables.json table_count",
            "dist/tables.json tables list",
        )
        self.check_count(
            "scope included table count",
            tables["table_count"],
            len(tables["scope"]["included"]),
            "dist/tables.json table_count",
            "dist/tables.json scope.included",
        )
        self.check_count(
            "row_count",
            tables["row_count"],
            row_count_actual,
            "dist/tables.json row_count",
            "dist/tables.json tables[].rows",
        )
        self.check_count(
            "CSV row_count",
            tables["row_count"],
            csv_row_count,
            "dist/tables.json row_count",
            "dist/tables.csv data rows",
        )
        self.check_count(
            "CSV metadata row_count",
            tables["row_count"],
            tables["csv"]["row_count"],
            "dist/tables.json row_count",
            "dist/tables.json csv.row_count",
        )
        for entry in tables["scope"]["included"]:
            table_id = entry["table_id"]
            table = next(item for item in table_list if item["table_id"] == table_id)
            self.check_count(
                f"scope row_count for {table_id}",
                entry["row_count"],
                len(table.get("rows", [])),
                f"dist/tables.json scope.included[{table_id}].row_count",
                f"dist/tables.json tables[{table_id}].rows",
            )
        self.check_count(
            "verification table count",
            len(verification_tables),
            table_count_actual - 1,
            "dist/tables.json VER-* tables",
            "dist/tables.json tables list minus COMP-1",
        )
        self.check_count(
            "company rows",
            company_table["company_count"] * 3,
            company_rows,
            "dist/tables.json COMP-1 company_count * 3 years",
            "dist/tables.json COMP-1 rows",
        )
        self.check_count(
            "company count",
            company_table["company_count"],
            companies,
            "dist/tables.json COMP-1 company_count",
            "dist/tables.json COMP-1 distinct company values",
        )

        # Public declarations that agree with the export.  The stale 149-row
        # wording is reported in docs/reports/declared-count-regression.md and
        # is deliberately not asserted here.
        self.check_declaration(
            "README.md", "README quantitative tables",
            r"The table exporter covers the (\d+) quantitative tables.*?normalised into one (\d+)-row table",
            [len(verification_tables), company_rows],
            "dist/tables.json VER-* tables and COMP-1 rows",
        )
        self.check_word_declaration(
            "README.md", "README company data cards",
            r"and the (eleven) company data cards\.",
            companies, "dist/tables.json COMP-1 distinct company values",
        )
        self.check_declaration(
            "README.md", "README table count",
            r"The export contains \d+ rows across (\d+) tables\.",
            table_count_actual, "dist/tables.json tables list",
        )
        self.check_declaration(
            "docs/index.html", "index stat Company cards",
            r'<span class="stat-value">(\d+)</span><span class="stat-label">Company cards</span>',
            companies, "dist/tables.json COMP-1 distinct company values",
        )
        self.check_declaration(
            "docs/corpus.html", "corpus JSON-LD table count",
            r"\d+ rows across (\d+) tables, one row per value or company-year observation",
            table_count_actual, "dist/tables.json tables list",
        )
        self.check_word_declaration(
            "docs/corpus.html", "corpus company data cards",
            r"the (eleven) company data cards are exported",
            companies, "dist/tables.json COMP-1 distinct company values",
        )
        self.check_declaration(
            "docs/corpus.html", "corpus company card rows",
            r"The cards become (\d+) rows, one per company and year",
            company_rows, "dist/tables.json COMP-1 rows",
        )
        self.check_declaration(
            "docs/data.html", "data table count",
            r"\d+ quantitative rows across (\d+) tables, one row per value or company-year observation",
            table_count_actual, "dist/tables.json tables list",
        )


class CorrectionsCountsTest(CountCase):
    def test_correction_counts(self) -> None:
        document = read_json("dist/corrections.json")
        declared = document["count"]
        actual = len(document["corrections"])
        self.check_count(
            "corrections count",
            declared,
            actual,
            "dist/corrections.json count",
            "dist/corrections.json corrections list",
        )
        self.check_word_declaration(
            "README.md", "README corrections",
            r"^- (thirty-three) corrections, each with the source",
            declared, "dist/corrections.json count",
        )
        self.check_declaration(
            "docs/index.html", "index stat Recorded corrections",
            r'<span class="stat-value">(\d+)</span><span class="stat-label">Recorded corrections</span>',
            declared, "dist/corrections.json count",
        )
        self.check_declaration(
            "docs/corpus.html", "corpus corrections description",
            r"The (\d+) corrections recorded in the verification register",
            declared, "dist/corrections.json count",
        )
        self.check_declaration(
            "docs/corpus.html", "corpus snapshot corrections",
            r"refreshes those fields with \d+ chunks and (\d+) corrections",
            declared, "dist/corrections.json count",
        )
        self.check_declaration(
            "docs/data.html", "data corrections description",
            r"The (\d+) corrections recorded in the verification register",
            declared, "dist/corrections.json count",
        )
        self.check_declaration(
            "docs/data.html", "data snapshot corrections",
            r"refreshes the exports with \d+ chunks and (\d+) corrections",
            declared, "dist/corrections.json count",
        )
        self.check_declaration(
            "docs/verification.html", "verification total corrections",
            r"Total: (\d+) corrections\.",
            declared, "dist/corrections.json count",
        )


class NumberPageRowsTest(CountCase):
    def test_number_page_row_counts(self) -> None:
        pairs = page_pairs()
        all_rows = sum(
            len(html_table_rows(page.read_text(encoding="utf-8")))
            for _ledger, page in pairs
        )
        published = published_pages(pairs)
        published_rows = sum(len(rows) for rows in published.values())

        self.check_declaration(
            "docs/rows.html", "rows page counts",
            r"(\d+) rows, one per ledger row of the eighteen number pages; "
            r"(\d+) published rows carry a value on a page\.",
            [all_rows, published_rows],
            "number-page tables and ledgers via tests/test_page_ledger_provenance.py",
        )
        self.check_word_declaration(
            "docs/rows.html", "rows page number page count",
            r"one per ledger row of the (eighteen) number pages",
            len(pairs),
            "docs/numbers/ledgers.json and docs/numbers/scope3-totals.json page pairs",
        )


class SourceArchiveCountsTest(CountCase):
    def test_source_archive_counts(self) -> None:
        index = read_json("docs/sources/index.json")
        totals = index["totals"]
        rows = index["rows"]
        cards_actual = len(rows)
        hashed_actual = sum(1 for row in rows if row.get("sha256"))
        metadata_actual = cards_actual - hashed_actual
        domains_actual = len({row.get("domain") for row in rows})
        card_keys = len(verify_sources.collect_keys())

        self.check_count(
            "source card count",
            totals["sources"],
            cards_actual,
            "docs/sources/index.json totals.sources",
            "docs/sources/index.json rows",
        )
        self.check_count(
            "source card count in sources/",
            totals["sources"],
            card_keys,
            "docs/sources/index.json totals.sources",
            "sources/ card frontmatter via tools/verify_sources.py",
        )
        self.check_count(
            "downloaded source card count",
            totals["downloaded"],
            hashed_actual,
            "docs/sources/index.json totals.downloaded",
            "docs/sources/index.json rows with sha256",
        )
        self.check_count(
            "metadata-only source card count",
            totals["metadata_only"],
            metadata_actual,
            "docs/sources/index.json totals.metadata_only",
            "docs/sources/index.json rows without sha256",
        )
        self.check_count(
            "source domain count",
            totals["domains"],
            domains_actual,
            "docs/sources/index.json totals.domains",
            "docs/sources/index.json distinct domain values",
        )

        state_cards = len(read_json("docs/sources/verification-state.json")["cards"])
        not_checked = totals["sources"] - state_cards
        self.check_count(
            "verified source snapshot coverage",
            totals["sources"],
            state_cards + not_checked,
            "docs/sources/index.json totals.sources",
            "docs/sources/verification-state.json cards plus remainder",
        )
        self.check_declaration(
            "README.md", "README source card count",
            r"holds (\d+) cards in (\d+) domains: (\d+) with a downloaded and hashed file "
            r"and (\d+) metadata-only",
            [cards_actual, domains_actual, hashed_actual, metadata_actual],
            "docs/sources/index.json totals and rows",
        )
        self.check_declaration(
            "docs/method.html", "method source card count",
            r"table of (?:<!--[^>]*-->)?(\d+)(?:<!--[^>]*-->)? source cards",
            cards_actual, "docs/sources/index.json totals.sources",
        )
        self.check_declaration(
            "docs/sources.html", "sources page checked and total cards",
            r"(\d+) of (\d+) cards reached a verdict",
            [state_cards, cards_actual],
            "docs/sources/verification-state.json cards and docs/sources/index.json totals.sources",
        )
        self.check_declaration(
            "docs/reports/verify-sources.md", "verify-sources report header",
            r"Checked: (\d+) of (\d+) register cards; not checked: (\d+)\.",
            [state_cards, cards_actual, not_checked],
            "docs/sources/verification-state.json cards and docs/sources/index.json totals.sources",
        )


class FailureMessageTest(CountCase):
    def test_count_message_names_count_expected_found_and_files(self) -> None:
        message = count_message(
            "HTML pages under docs/",
            36,
            37,
            "docs/reports/site-numbers.json counts.pages",
            "docs/**/*.html",
        )
        for fragment in (
            "HTML pages under docs/ changed",
            "expected 36",
            "from docs/reports/site-numbers.json counts.pages",
            "found 37 in docs/**/*.html",
            "Check docs/reports/site-numbers.json counts.pages",
        ):
            self.assertIn(fragment, message, message)


if __name__ == "__main__":
    unittest.main()
