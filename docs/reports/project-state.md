# Project state — 2026-12-23

Checkpoint after aligning `main` to
`117eddd`. This is a restart note for the repository, updated from commands
run on 2026-12-23; no corpus file, number ledger, source card, verdict or
`docs/findings.html` was changed. Each count below names the command or check
that produced it.

## What the repository contains

- **Corpus.** 28 indexed documents, 339 retrieval chunks and 93 bibliography
  keys, all cited (`python3 tools/build_corpus.py --check`;
  `python3 tools/validate_corpus_exports.py`). `corpus/` has 29 Markdown
  files, including reference files (`find corpus -type f -name '*.md' | wc -l`).
- **Numeric data.** `docs/numbers/` holds the structured number ledgers,
  evidence and declared-arithmetic files: 18 committed ledger/page pairs
  checked by `python3 tools/check_numbers.py --check --ledger <ledger> --page
  <page>` carry 161 rows; 67 are company-card rows, 63 with a direct evidence
  id. 19 of the 32 JSON files under `docs/numbers/` carry `checked_on` dates
  (17 on 2026-12-18 and 2 on 2026-12-21).
- **Site.** A static HTML/CSS/JS site in `docs/`: 36 HTML pages, 886 local
  links and 2 JSON-LD blocks (`python3 tools/check_site_structure.py`). The
  pages are generated from the corpus and ledgers.
- **Reports.** `docs/reports/` has 311 relative Markdown links and 0 dead
  ones; the builders escape the label of a relative link so a copied corpus
  link renders as text (37 links were escaped before this base: 36 in
  `numbers-inventory.md` and 1 in `naming-consistency.md`).
- **Tools and tests.** `tools/` contains the generators and validators;
  `check_all.sh` is the offline runner for number-page, export and unit
  checks. `tests/` is the Python `unittest` suite; the full suite has 453
  tests at this base (this checkout ran 0 failures and 0 skips; see Controls).
  `docs/reports/declared-count-regression.md:93-102` describes its
  count-family guards and failure-message test.

## Controls and result at this base

Run on 2026-12-23 at base `117eddd`. All ten CI commands exit 0, and all 18
committed ledger/page pairs exit 0. The full suite ran 453 tests with 0 failures
and 0 skipped.

| Control | Exact command | What it checks | Result today |
|---|---|---|---|
| Claim-queue check | `python3 tools/build_claim_check_queue.py --check` | Generated queue matches the record | exit 0: `claim-check-queue.md is up to date` |
| Corpus build check | `python3 tools/build_corpus.py --check` | Built corpus, chunking, bibliography and citations are current: 28 documents, 339 chunks, 93 keys, all keys cited | exit 0: `OK: 28 documents, 339 chunks, 93 bibliography keys, all cited; ... current.` |
| Corpus export validation | `python3 tools/validate_corpus_exports.py` | Generated export shapes and counts: 339 chunks, 28 documents, 93 bibliography entries | exit 0: `OK: ... 339 chunks, 28 documents, 93 bibliography entries.` |
| Correction log check | `python3 tools/build_corrections.py --check` | Correction log matches the source | exit 0: `OK: 33 corrections ...` |
| Table export check | `python3 tools/export_tables.py --check` | Table exports and checksums | exit 0: `OK: 153 rows across 12 tables; CSV, JSON and SHA-256 checksums match.` |
| Table export validation | `python3 tools/check_tables.py` | Table JSON schema, CSV and rows | exit 0: `OK: dist/tables.json validates against dist/tables.schema.json; 153 rows across 12 tables match dist/tables.csv.` |
| Reference pages check | `python3 tools/build_reference_pages.py --check` | Bibliography and glossary pages current | exit 0: `OK: bibliography.html and glossary.html are current.` |
| Site structure | `python3 tools/check_site_structure.py` | 36 HTML pages, 886 local links, 2 JSON-LD blocks, unique IDs | exit 0: `OK: 36 HTML pages, 886 local links, 2 JSON-LD blocks; IDs are unique.` |
| Site exports | `python3 tools/check_site_exports.py` | JSON-LD and `llms.txt` list the 12 exports | exit 0: `OK: JSON-LD and llms.txt list the 12 exports in docs/dist/v0.6/.` |
| Citation lint | `python3 tools/lint_citations.py` | Every citation resolves and all 93 bibliography keys are cited | exit 0: `OK: every citation resolves and all 93 bibliography keys are cited` |
| Table-vs-prose check | `python3 tools/check_table_prose.py --check` | Structured quantity rows against corpus prose | exit 0: `OK: 156 coinciding, 0 diverging, 228 not comparable.` |
| Source coverage check | `python3 tools/check_source_coverage.py --check` | Source-coverage report and JSON match the generated census | exit 0: `OK: source coverage reports match the generated census.` |
| Source freshness check | `python3 tools/check_source_freshness.py --check` | Freshness-register report and JSON match the generated register | exit 0: `OK: source-freshness reports match the generated register.` |
| Numbers inventory check | `python3 tools/build_numbers_inventory.py --check` | Inventory report and JSON match a fresh build | exit 0: `OK: numbers inventory matches a fresh build` |
| Published-claims check | `python3 tools/check_published_claims.py --check` | No unsupported claim appears verbatim in published pages | exit 0: `OK: no unsupported claim appears verbatim in the published site` |
| Ledger/page pairs | `python3 tools/check_numbers.py --check --ledger <ledger> --page <page>` for all 18 `COMMITTED` pairs in `tests/test_number_checks.py` | Each ledger is internally consistent and its page matches it | exit 0 for all 18 pairs; 161 rows in total; each says `OK: ledger consistent and the page matches it` |
| Python unit tests | `python3 -m unittest discover -s tests -p 'test_*.py'` | Full `unittest` suite | exit 0: Ran 453 tests, `OK`, 0 skipped |

## Known red state

No red items at base `d724ecb` on 2026-12-23.

## Quality reports, one line each

| Report | What it says |
|---|---|
| `docs/reports/table-prose-coherence.md` | 156 coinciding, 0 diverging, 228 not comparable; the 2026-12-22 structured-ledger census (18 files) finds 5 divergence rows in unit/vintage wording with no numeric value difference, proposals not applied. |
| `docs/reports/source-coverage.md` | 2026-12-22, base `c4ff623`: 11 companies, 4 tables, 330 cells — 256 sourced, 53 value-with-no-source (all GSMA comparison), 14 n.d., 6 n.v., 1 n.c., 0 empty, 0 unresolved; main series 165 = 157 sourced + 6 n.d. + 2 n.v.; 67 ledger rows, 63 with evidence, 4 arithmetic rows without a direct evidence id. |
| `docs/reports/source-freshness.md` | Reference 2026-12-22: 97 entries (104 identities before excluding 7 zero-dependency identities), 739 downstream values, 43 older than 18 months, 34 with ambiguous fiscal period, 5 in both, 72 in at least one, 105 source cards represented; read-only, no source changed. |
| `docs/reports/declared-count-regression.md` | 2026-12-22: verifies 28 documents, 339 chunks, 93 keys, 29 Markdown files, 36 HTML pages, 886 local links, 2 JSON-LD blocks, 12 tables/153 rows, 33 corrections, 11 companies, 161 page rows/73 published, 376 source cards (364 hashed, 12 metadata-only, 7 domains), 139 of 376 checked; 8 count-family tests plus 1 failure-message test; stale occurrences listed below remain unchanged. |
| `docs/reports/link-and-citation-sweep.md` | 2026-12-21: after repairs, 1,084 unique URLs — 938 resolve, 146 do not (117 blocked, 23 broken, 6 network/TLS); 31 broken own-site links repaired; 449 page citations checked, 0 out of range; 44 permanently redirected URLs refreshed (151 occurrences in 55 files) and 3 page citations corrected. |
| `docs/reports/naming-consistency.md` | 2026-12-21: 93 entries — 0 same-document key pairs, 0 two-year pairs, 1 key-year mismatch (`VODAFONE-ESG-2025`), 7 same-file card pairs, 6 one-key/multi-card keys (plus 2 Cellnex same-file keys), 5 human-eye findings; 8 terminology ideas and 56 spelling rows; nothing applied. |
| `docs/reports/numbers-inventory.md` | 6,572 numeric tokens across 29 files: year 1,502; percentage 563; emissions 140; energy 20; money 7; count 4,010; ratio 51; other 279. |
| `docs/reports/numbers-sample-check.md` | 2026-12-21: 40 tokens across 12 files — 28 conform, 0 non-conform, 2 source not found, 10 not checkable; 3 corpus citations corrected; universe 6,520 tokens after edits. |

## Executable backlog

Concrete open work, with the file and line to start from:

1. State not measured this pass: **Resolve the claim 274 leak.** Remove or attenuate the sentence
   `a supplier-specific footprint with a truncated boundary can be worse than
   a well-matched industry average` at `docs/findings.html:84` and its corpus
   source `corpus/03-data-quality-uncertainty.md:51`, or cite a held passage
   that states it; the guide pages 11-12 do not
   (`docs/reports/claim-check-queue.json` order 274). This is the one defect
   reported by `python3 tools/check_published_claims.py --check`.
2. State not measured this pass: **Fix the CSRD transposition sentence and register row.**
   `corpus/22-csrd-esrs-2026.md:36` says Member States must transpose by
   19 March 2027 without the later deadline; split 19 March 2027 for Articles
   1-3 and 26 July 2028 for Article 4 (`docs/reports/csrd-2026-470-citation-audit.md:26`;
   proposal 107 awaiting approval). In `corpus/reference/verification.md:67`,
   replace the unsupported `Art. 5(1)-(2)` deadline citation and in
   `corpus/reference/verification.md:230` cite recital 31 for the 1 January
   2027 scope instead of Art. 5(2)
   (`docs/reports/csrd-2026-470-citation-audit.md:51`).
3. State not measured this pass: **Fix the CSRD auditor/IASP citation.**
   `corpus/22-csrd-esrs-2026.md:114` is `passage not found` in the held
   Directive (EU) 2026/470; obtain a held copy/card of consolidated Directive
   2013/34/EU (EUR-Lex version 18/03/2026) citing Art. 34(1) first
   subparagraph, Art. 34(3) and Art. 34(4), or get an owner decision to drop
   or reword the sentence (`docs/reports/csrd-2026-470-citation-audit.md:31,55`).
4. State not measured this pass: **Source or remove the CSRD self-declaration recommendation.**
   `corpus/22-csrd-esrs-2026.md:105` ends with
   `The self-declaration should be dated and kept with the request record.`
   The held text does not print that recommendation
   (`docs/reports/csrd-2026-470-citation-audit.md:29`).
5. State not measured this pass: **Rewrite the default-boundary sentence.**
   `corpus/22-csrd-esrs-2026.md:75` attributes a financial-control default to
   the GHG Protocol Corporate Standard; ch. 3 prints no default. Apply the
   open proposal: attribute the boundary to ESRS E1-8 AR 19 and cite
   `[ESRS-2026-1563, ESRS E1-8, para. 30(b); AR 19]` plus the Corporate
   Standard's consistent-choice requirement
   (`docs/reports/ghgp-corp-citation-audit.md:31,64-67`).
6. State not measured this pass: **Apply the Kyoto-gas glossary correction.**
    `corpus/reference/glossary.md:59` says the Kyoto basket has seven gases;
    the held Corporate Standard prints six and puts NF3 among additional
    gases. Proposal 261 is awaiting approval; rewrite and keep the corrected
    locator `[GHGP-CORP, Introduction, p. 3]`
    (`docs/reports/ghgp-corp-citation-audit.md:34,61-64`).
7. State not measured this pass: **Correct the GSMA-CIRC sentence.**
    `corpus/14-circular-economy.md:47` says devices `must be repaired, reused
    or transferred to controlled recycling organisations`; the held
    definitions print `repaired, reused or recycled` and a voluntary target.
    Reword to the printed text or cite the operator commitment page, and
    replace `must` with voluntary wording
    (`docs/reports/gsma-circ-citation-audit.md:23,50-52`; proposal 278 at
    `docs/reports/proposal-sheet.md:84`).
8. State not measured this pass: **Resolve the NGMN-ESR and ITU-SUP57 passage-not-found rows.**
    Drop the NGMN-ESR citation from
    `corpus/01-scopes-boundaries-consolidation.md:65` and
    `corpus/08-other-upstream.md:112`, or use the awaiting-approval rewrites
    in `docs/reports/ngmn-esr-citation-audit.md:46-48` (proposals 17 and 51 at
    `docs/reports/proposal-sheet.md:18,27`). The two ITU-SUP57 rows at
    `corpus/01-scopes-boundaries-consolidation.md:61` and
    `corpus/18-transition-plan-components.md:54` also remain
    `passage not found` and were left untouched
    (`docs/reports/itu-sup57-citation-audit.md:54`).
9. State not measured this pass: **Add row-level citations to the GSMA comparison cells.** The 53 value
    cells in the 11-company GSMA comparison table still have no source
    reference; the settled owner ruling is that they need row-level citations
    later (`docs/reports/source-coverage.md:27,30,127`).
10. State not measured this pass: **Apply the five table-prose divergence fixes.**
    `docs/numbers/calculation-recipes.json` rows `cr-82` and `cr-83` store
    `unit: MWh` while the prose at `corpus/20-calculation-recipes.md:141`
    states `MWh per site` and `MWh per tower`; store the intensity units.
    `docs/numbers/net12.json` row `c12-05` and `docs/numbers/bib.json` row
    `bib-01` store `kWh` while `corpus/12-network-energy-efficiency.md:35` and
    `corpus/reference/bibliography.md:505` say `kWh/GB`, and the ledgers name
    the 2025 fourth edition against the cited GSMAI-EE second edition
    (February 2023, benchmark year 2021). For `ef-03`, qualify
    `corpus/04-emission-factors.md:54` so 0.14396 is identified as the 2025
    historical-row printed total in the 2026 methodology paper while the 2026
    workbook cells sum to 0.14395. All proposals and evidence are at
    `docs/reports/table-prose-coherence.md:506-512`.
11. State not measured this pass: **Re-check the oldest source dependencies.** 43 entries are older than 18
    months; the largest are `GHGP-S3` (33 downstream values), `BT-AR-2025`
    (26), `VODAFONE-AR-2025` (24) and `GHGP-S2` (18)
    (`docs/reports/source-freshness.md:30-39`). This is a re-check flag, not
    an automatic replacement.
12. State not measured this pass: **Review unresolved external links.** 23 broken URLs, 117 blocked URLs and
    6 network errors remain unfixed (`docs/reports/link-and-citation-sweep.md:986,1347-1363`);
    blocked and network rows are recorded, while the 23 broken external URLs
    are candidates for archival or replacement. No page citation is out of
    range (Table 3 has 0 rows, `:1145,1367`).

## Decisions for the owner

Separate from the executable backlog:

1. **Range bounds in the `exact-token` rule.** Decide whether to exclude
   range bounds such as `20 MtCO2e` and `160 MtCO2e` at
   `corpus/reference/verification.md:176-177,253` from quantity counts and
   whether to re-read the 27 `header-unit` rows not sampled; reason: the
   current rule counts 2 range bounds as quantities
   (`docs/reports/orphan-rules-audit.md`; `docs/reports/INDEX.md:77-86`).
2. **Which row count is official.** Choose between the readings kept by the
   2026-12-10 audits (132 ledger rows, 128 page rows, 155 all-page rows, 75
   published values); reason: the audits keep all readings and choose none,
   while later pages print 161 rows/73 published values
   (`docs/reports/INDEX.md:87-93`; `docs/reports/declared-count-regression.md:27`).
3. **How unreachable/no-file sources count as evidence.** Decide whether to
   record archive reads as evidence and whether a 403 paywall or bot
   challenge counts as `unreachable`; reason: 12 sources were retried with 0
   valid served PDFs from registered URLs, and no status was changed
   (`docs/reports/INDEX.md:108-119`; `docs/reports/source-retry.md`).
4. **What to do with the 28 `not-verifiable` rows.** Decide whether to record
   the page reads as evidence, keep derived totals as declared arithmetic,
   and acquire the locked GSMA report; reason: triage found 21 `tool-limit`,
   4 `missing-in-source`, 3 `unresolved`, with no ledger status changed
   (`docs/reports/INDEX.md:120-129`; `docs/reports/not-verifiable-triage.md`).
5. **Next reading queue for the 66 unread cards.** Decide whether the 55
   `has-figures` cards with no figure reading become the next reading queue
   and whether the 2 `text-only` cards (`ckh-ghg`, `ifrs-s2`) close without a
   read; reason: inventory records 63 `has-figures`, 2 `text-only`, 1
   `unreadable`, with nothing read or changed
   (`docs/reports/INDEX.md:130-138`;
   `docs/reports/card-figure-inventory.md:151`).
6. **Image-only table in `ghgp-corp-2004`.** Decide whether the p. 30
   image-only table is read by machine, and by which tool, and whether the
   card-reading round is complete; reason: the table cannot be read by the
   current text pass (`docs/reports/card-reading.md:486-503`).
7. **Approve or reject pending claim replacements.** Approve or reject the
   proposed replacement text for the chapter sentences still awaiting owner
   sign-off; reason: factual/wording changes to the corpus require approval
   — `claim-replacements.md` states 43 `awaiting approval`, 16 `applied`, 3
   `to decide` and 2 `discarded`, and `proposal-sheet.md` lists 68 proposals
   (`docs/reports/claim-replacements.md:4-12`;
   `docs/reports/proposal-sheet.md:5-8,18`).
8. **Resolve `VODAFONE-ESG-2025`.** Decide whether to rename the key and
   citation year to `VODAFONE-ESG-2026` for the held 2026 edition or restore
   the 2025 Addendum named by the entry; reason: the entry and card say 2025
   while the matching held PDF is the 2026 edition
   (`docs/reports/naming-consistency.md:24-35`;
   `corpus/reference/bibliography.md:271,273`;
   `sources/vodafone/vodafone-esg-2025.md:6,8,15`).
9. **Accept or reject naming-consistency proposals.** Decide whether to merge
   the 7 same-file source-card pairs, resolve the 5 human-eye findings and
   apply any of the 8 terminology ideas or 56 spelling-row forms; reason:
   citation keys and source-card identities change, and nothing has been
   applied (`docs/reports/naming-consistency.md:5-7,17-25,230-244`).
10. **Order 330 — Equinix boundary year.** `corpus/reference/company-data-cards.md:347`
    states:

    > Equinix states: "Due to rounding, some of the totals and breakouts may differ." The company updated its GHG boundary in 2025. [EQUINIX-2025, p. 3]

    The check found no page that gives 2025 as the year of the boundary
    update. EQUINIX-2025 printed p. 3 (PDF p. 3) says:
    "To better reflect the climate impact of our operational footprint, we have updated our GHG boundary, and the resulting adjustments explain the minor discrepancies between current figures and historical values. Due to rounding, some of the totals and breakouts may differ."
    Verdict `overstated` (`docs/reports/claim-check-queue.json` order 330).
    Options: remove the year, or qualify it.
11. **Order 331 — avoided emissions wording.** `corpus/reference/glossary.md:27`
    states:

    > They are reported separately from Scope 1, 2 and 3 and are not deducted from the inventory. `[GHGP-PRODUCT, §11.2-11.3.2]` `[ITU-L1480, §3.2]`

    The held Product Standard says at §11.2, printed p. 86 (PDF p. 88):
    "Companies shall not include the following when quantifying inventory results:" ... "Avoided emissions".
    At §11.3.2, printed p. 87 (PDF p. 89):
    "Purchased offsets and avoided emissions shall not be deducted from the product’s total inventory results, but may be reported separately."
    At printed p. 91 (PDF p. 93):
    "This standard does not allow avoided emissions to be subtracted from the total inventory results. However, companies may report avoided emissions separately in the inventory report."
    Verdict `overstated` (`docs/reports/claim-check-queue.json` order 331);
    ITU-L1480 has no held file. Options: align the wording with "may be
    reported separately", or leave it as a narrowing the corpus makes on
    purpose.

## Commands whose output this file restates

Run on 2026-12-23 at base `117eddd`:

- `git pull --ff-only origin main`; `git rev-parse HEAD`
- `python3 -m unittest discover -s tests -p 'test_*.py'`
- `python3 tools/build_claim_check_queue.py --check`
- `python3 tools/build_corpus.py --check`
- `python3 tools/validate_corpus_exports.py`
- `python3 tools/build_corrections.py --check`
- `python3 tools/export_tables.py --check`
- `python3 tools/check_tables.py`
- `python3 tools/build_reference_pages.py --check`
- `python3 tools/check_site_structure.py`
- `python3 tools/check_site_exports.py`
- `python3 tools/lint_citations.py`
- `python3 tools/check_numbers.py --check --ledger <ledger> --page <page>` for each of the 18 `COMMITTED` pairs in `tests/test_number_checks.py`
- `python3 tools/check_table_prose.py --check`
- `python3 tools/check_source_coverage.py --check`
- `python3 tools/check_source_freshness.py --check`
- `python3 tools/build_numbers_inventory.py --check`
- `python3 tools/check_published_claims.py --check`
- `python3 -m unittest tests.test_check_dates.SiteDatesTest.test_every_checked_on_date_is_not_older_than_its_ledger -v`
- `python3 -m unittest tests.test_check_dates.SiteDatesTest.test_the_corpus_page_modification_date_is_not_older_than_the_corpus -v`
- `find corpus -type f -name '*.md' | wc -l`
- `rg -n "dateModified" docs/corpus.html`
- read-only `python3` census commands for: `docs/numbers/` row, evidence and `checked_on` counts; queue checks 322-332 and `duplicate_of`; relative Markdown links in `docs/reports/` at `2252a68^` and `HEAD`; and `docs/reports/numbers-inventory.json` totals.
