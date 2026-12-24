# Verification record for the v0.6 refresh

Comparison base `1c1acbc0962db142770cab377ff0d4080fa21b2f`.
The Markdown tree `corpus/` remains `a6fb1560fcc514095c1ebfbac955fa842bc19529`.
The build inputs and the source inventory under `dist/` are unchanged.

## Reproduction

Run `python3 tools/refresh_exports.py` twice. After each pass record
`sha256sum docs/dist/v0.6/* docs/llms*.txt reports/numbers-inventory.*`
with `LC_ALL=C` and compare the two lists. Both lists had SHA-256
`df9af8da379fff572836ed7e5b60117061849d2a118537bbe63a47566adbc397`.
The timestamp in `dist/manifest.json` belongs to the validated source build.
The snapshot copies its bytes. Earlier versions remain unchanged.

The inventory scans 29 Markdown files and `dist/tables.csv`. Comparing
multisets of (path, placement, printed value) against the base gives 35
additional occurrences and two removed occurrences, all in prose. This
reconciles 4,660 to 4,693. Totals for tables (2,012) and code (37) are unchanged.

The ledger provenance in `tests/fixtures/imported_ledgers.json` was recovered
from the complete archived Git history at the same tree as the import. The
last substantive data changes were on 9 December 2026 (7 ledgers), 10 December
(2), 11 December (8) and 21 December (2). No checked_on field changed.
See README.md for the reproduction command. Run `bash check_all.sh` with full
Git history to include the date guard.

## Proposal evidence

For the 25 relocated rows the exiting sentence has a single matching line
in the same Markdown file after whitespace normalization. Its SHA-256 agrees
with the sheet and the queue identifies the same sentence, file and new line.
The two sentence fields, both sentence hashes, row IDs and types remain intact.

Three passage cells had truncated or concatenated evidence. Each labelled
excerpt now occurs on the specified page, with whitespace normalized.
For each row the PDF matched the SHA-256 in `docs/reports/claim-check-queue.json`.
The quote checker also verified each excerpt against the archived extraction.

| Proposal | PDF SHA-256 | Printed pages | PDF pages |
| --- | --- | --- | --- |
| 73 | `c748e35216aedd90fff3dc580b233f37cbaf9e6cefd211c88e92965bded54b91` | 38, 39 | 40, 41 |
| 77 | `de3599df7749c845f63ef25421f3835725457f236e9ef7b56ecfae2fbee8ec54` | 20 | 26 |
| 129 | `cff2ff88c4afc0e9120bfcacc078ddee1b16a99521ab964869d0e62dd31cd3d5` | 74, 51 | 74, 51 |

### Open decisions

Run `python3 tools/check_proposal_quotes.py --check` and
`python3 tools/check_signature_sheet.py --check` to reproduce the open cases.

- 175, 177 and 182 describe what the cited sources omit about cloud
  allocation, AI comparisons and AI reporting. Review the scope of the
  sources and decide whether to omit, recast or support each statement.
- 183 and 187 cite ISO/IEC 30134-2. Other passages match, but a licensed
  copy is needed to assess the ISO citation itself.
- The 43 rows in `claim-replacements-review.md` match the recorded sections
  awaiting approval in `claim-replacements.md`. The 68-row proposal sheet is
  from another revision. Of its 25 additional IDs, the older record labels
  15, 26, 33, 73, 77, 86, 88, 100, 125, 162, 168, 200 and 202 as applied and
  51, 179 and 183 as needing a decision. It has no section for 69, 94, 123,
  149, 201, 215, 254, 275 and 278. Compare the actual wording before carrying
  forward any decision.
- The exiting sentences of 69, 81, 91, 94, 100, 101, 102, 123, 168, 219, 261,
  264 and 275 no longer match at the specified locations. Decide whether to
  retire or rewrite those proposals. For 162, 165 and 168 the two texts are
  identical. These categories overlap.
- Run `python3 tools/check_claim_check_consistency.py --check` separately
  to compare with the live queue. A queue order is positional. For example,
  the text of proposal 278 matches queue entry 277, and 275 has two candidate
  entries (274 and 313) at one location. No IDs or approval states were reassigned.
