# Declared count regression — 2026-12-22

Date: 2026-12-22. Scope: repository-wide counts declared in `README.md`,
`dist/manifest.json` and the other exports under `dist/`, `docs/reports/INDEX.md`
and the report headers, the site-number census, and the published pages under
`docs/`. The guard is `tests/test_declared_count_regressions.py`, with one test
per count family. No corpus file, ledger, claim queue, published figure or
existing report content was changed; `docs/reports/INDEX.md` gains one row for
this new report.

## Values verified

| Family | Value | Read from the real files | Public declaration checked |
|---|---:|---|---|
| Indexed documents | 28 | `dist/manifest.json` `document_count`; unique `doc_id` in `dist/corpus.jsonl` | `README.md:7`; `docs/index.html:52,99,103,175`; `docs/corpus.html:20,51,153,181`; `docs/data.html:47` |
| Retrieval chunks | 339 | `dist/manifest.json` `chunk_count`; lines of `dist/corpus.jsonl`; `dist/routing.json` | `docs/index.html:53,99`; `docs/corpus.html:20,181,272`; `docs/data.html:46,65` |
| Bibliography keys | 93 | `dist/manifest.json` `bibliography_keys`; `dist/bibliography.json` `entry_count` and `entries`; `corpus/reference/bibliography.md` headings | `README.md:58,71`; `docs/index.html:54,99`; `docs/corpus.html:20,65,181,262`; `docs/bibliography.html:36,39` |
| Markdown corpus files | 29 | `dist/manifest.json` `markdown_file_count`; `corpus/**/*.md` | manifest metadata only |
| HTML pages | 36 | `docs/**/*.html`; `docs/reports/site-numbers.json` `counts.pages`; `docs/reports/site-numbers.md:25` | `docs/reports/site-numbers.md:25` |
| Local links | 886 | `docs/**/*.html` parsed by `tools/check_site_structure.py` | this report, line 30 |
| JSON-LD blocks | 2 | `docs/**/*.html` parsed by `tools/check_site_structure.py` | this report, line 30 |
| Table export | 12 tables, 153 rows | `dist/tables.json`; `dist/tables.csv`; 11 verification tables and the 33-row company table | `README.md:131` (tables, company rows); `docs/corpus.html:86,273`; `docs/data.html:52` |
| Corrections | 33 | `dist/corrections.json` `count` and `corrections` | `README.md:67`; `docs/index.html:55`; `docs/corpus.html:72,272`; `docs/data.html:50,65`; `docs/verification.html:45` |
| Company cards | 11 | `dist/tables.json` COMP-1 `company_count` and distinct companies | `README.md:131`; `docs/index.html:56`; `docs/corpus.html:273` |
| Number-page rows | 161 rows, 73 published | number pages and ledgers through `tests/test_page_ledger_provenance.py` helpers | `docs/rows.html:38` |
| Source archive | 376 cards, 364 hashed, 12 metadata-only, 7 domains | `docs/sources/index.json` totals and `rows`; `sources/` through `tools/verify_sources.py` | `README.md:60,169`; `docs/method.html:60`; `docs/sources.html:498` |
| Source verification snapshot | 139 of 376 checked, 237 not checked | `docs/sources/verification-state.json` cards; `docs/sources/index.json` totals | `docs/sources.html:498`; `docs/reports/verify-sources.md:3` |
| Site-number census header | 722 register, 866 text, 0 structural, 171 shapes, 1 orphan, 4866 excluded, 1760 tokens, 36 pages | `docs/reports/site-numbers.json` `counts`; `docs/reports/site-numbers.md:17-25` | `docs/reports/site-numbers.md:17-25` |

Site structure (`python3 tools/check_site_structure.py`): 36 HTML pages, 886 local links, 2 JSON-LD blocks.

## Divergences found and left unchanged

The task forbids editing published figures and existing reports. These
occurrences were found while scanning; they are reported here and their real
values are pinned by the tests. The stale text was not used as the expected
value.

| File and line | Declared | Real value | Reason and treatment |
|---|---:|---:|---|
| `docs/data.html:49` | 87 citation keys | 93 | Stale v0.6 description (`CHANGELOG.md:57` records the old 87). The test pins 93 from `dist/manifest.json`, `dist/bibliography.json` and the bibliography headings; the row is excluded from the equality assertion. |
| `README.md:131`, `docs/data.html:52`, `docs/corpus.html:20,86` | 149 rows | 153 | `dist/tables.json` and `dist/tables.csv` now hold 153 rows across the same 12 tables. The table count (12) is asserted; the 149 row occurrence is excluded from the equality assertion and recorded here. |
| `README.md:163` | 17 rows for `calculation-recipes.json` | 21 | The recipes ledger has 21 rows, all matching. The test uses the ledger surface already guarded by `tests/test_declared_counts.py`; no README text changed. |
| `README.md:163` | 24 rows for `verification.json` | 28 | The verification ledger has 28 rows (26 matches, 1 differs, 1 not verifiable). Existing total counts are guarded by `tests/test_declared_counts.py`; no README text changed. |
| `README.md:163` | 6 covered, 4 partial, 19 no figures | 7 covered, 3 partial, 19 no figures | `docs/numbers-coverage.html:38,44` and the coverage computation give 7 covered and 3 partial. Existing `tests/test_declared_counts.py` pins the real values; no README text changed. |
| `docs/reports/site-page-ledger-audit.md:3,255-271` | 8 pages, 75 published values, 128 page rows, 132 ledger rows, 155 all-page rows | 7 pages, 73 published values, 133 page rows, 138 ledger rows, 161 all-page rows | Dated audit (2026-12-10) kept unchanged as a historical record. `docs/rows.html:38` is pinned at 161/73 by the new test; the other current values are pinned by `tests/test_declared_prose_counts.py`. |
| `docs/reports/bibliography-duplicates.md:3` | 89 entries | 93 | Dated snapshot of 2026-12-17, before the four later bibliography entries. Excluded as historical record. |
| `sources/cycle-index.md:116` | 87 bibliography keys | 93 | Stale sentence beside the generated coverage table (line 120 says 93). The generated table and README status block are already guarded by `tests/test_build_status.py`; no file changed. |

On 2026-12-23 the seven occurrences above were corrected in place to the real values: 93 bibliography keys, 153 quantitative rows, 21 recipe rows, 28 verification rows, and 7 covered plus 3 partial documents. The census in docs/reports/site-numbers.json was regenerated, and tests/test_declared_prose_counts.py now pins the corrected fragments. The table above stays as the record of the state before that change.

## Occurrences excluded from assertions

- **Historical snapshots and release history.** `docs/about.html:78` (23
  documents), `docs/method.html:119`, `docs/index.html:83` (139-row and
  162-row exports), `CHANGELOG.md`, and dated reports such as
  `docs/reports/declared-counts-audit.md`, `reproducibility-2026-12-14.md`,
  `clean-clone-reproduction.md`, `corpus-link-citation-check.md` and the
  citation-audit headers. These describe an earlier run and changing them
  would falsify the record.
- **Source-document metadata.** Page counts, byte counts, SHA-256 hashes,
  printed page locators and publication years in report headers and source
  cards describe external documents, not repository artifact counts. They are
  guarded by the source, fingerprint and citation checks, not by this test.
- **Source data and illustrative numbers.** Emissions, energy, shares,
  formulas, worked-example inputs and claims from external publications are
  not repository counts. The site-number census in
  `tests/test_site_numbers.py` covers every number token on the published
  pages, while `docs/numbers/` and corpus checks cover the quantitative rows.
- **Placeholders and examples.** `docs/how-to-verify.html:59` shows
  `all 2 bibliography keys are cited` as a sample output and says the count
  changes; it is an example, not a declaration.
- **Non-count numbers.** Version strings (`0.6`, `1.3`), dates, section and
  category ranges, list ordinals, schema identifiers, HTTP status codes and
  file hashes are not counts and are excluded.
- **Counts already guarded by existing regression tests.** Ledger aggregates,
  coverage rows, substitutions, declared arithmetic, workflow job count,
  source verdict totals, `source-freshness` and `source-coverage` totals are
  covered by `tests/test_declared_counts.py`,
  `tests/test_declared_prose_counts.py`, `tests/test_build_status.py`,
  `tests/test_site_numbers.py`, `tests/test_source_freshness.py` and
  `tests/test_source_coverage.py`. Report-specific outcome counts in
  `docs/reports/INDEX.md` belong to those dated reports and are not repeated
  as a single repository count.

## Tests

`tests/test_declared_count_regressions.py` groups the counts into eight family
tests: corpus manifest, bibliography, site structure, site-number census
header, table export, corrections, number-page rows and source archive. A
ninth test checks the failure-message format. Each expected value is read from
the structured file that declares it, or from the public page being checked;
the actual value is recomputed from the repository files. The two
site-structure counts with no structured file (886 local links and 2 JSON-LD
blocks) are constants with a comment naming the declaration line in this
report. A mismatch message names the changed count, the expected value and its
source, the found value and its file, and the files to inspect.
