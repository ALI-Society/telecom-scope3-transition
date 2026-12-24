# Source coverage of the company data cards

Date: 2026-12-22. Base `main`: `c4ff6233b43e61c382d11532de4d03900a052c76`. Read-only source-coverage map for the eleven companies in `docs/numbers/company-data-cards.json`, measured from `corpus/reference/company-data-cards.md` and its evidence file. No figure, citation, key or sentence was changed; no gap was filled or estimated, and no replacement is proposed for any `n.d.` cell.

## Totals

| Measure | Cells |
|---|---:|
| Companies | 11 |
| Counted table types | 4 (Summary, Target progress, Main series, GSMA comparison) |
| Counted data cells | 330 |
| Sourced value cells | 256 |
| Value cells with no source reference | 53 |
| Value cells with an unresolved reference | 0 |
| n.d. cells | 14 |
| n.v. cells | 6 |
| n.c. cells | 1 |
| Empty cells | 0 |

Value cells: 309 (256 sourced, 53 with no source, 0 unresolved). Non-value cells: 21 (14 n.d., 6 n.v., 1 n.c., 0 empty). Sourced cells split by resolution layer: 230 have a direct company-evidence entry and 26 resolve through the bibliography key register and source card only.

| Table | Companies | Rows | Fields | Cells | Sourced | Value, no source | Value, unresolved ref | n.d. | n.v. | n.c. | Empty |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Summary | 11 | 11 | 4 | 44 | 44 | 0 | 0 | 0 | 0 | 0 | 0 |
| Target progress | 11 | 11 | 5 | 55 | 55 | 0 | 0 | 0 | 0 | 0 | 0 |
| Main series (3-year) | 11 | 33 | 5 | 165 | 157 | 0 | 0 | 6 | 2 | 0 | 0 |
| GSMA comparison | 11 | 11 | 6 | 66 | 0 | 53 | 0 | 8 | 4 | 1 | 0 |
| **Total** | **11** | **66** | **20** | **330** | **256** | **53** | **0** | **14** | **6** | **1** | **0** |

The core main-series tables alone (11 companies x 3 years x 5 data fields) have 165 cells: 157 sourced values, 6 n.d., 2 n.v., 0 empty, 0 value cells with no source reference. The GSMA comparison table has 66 cells: 53 value cells with no source reference, 8 n.d., 4 n.v., 1 n.c.; its four category fields alone have 44 cells (31 values, 8 n.d., 4 n.v., 1 n.c.). The category completeness matrix has 165 qualitative markers (R/A/S/T/X/N), 0 n.d./empty, and is not counted in the 330 data cells.

## Source-reference rule and resolution

Counted cells are the non-label, non-reference data cells of four tables: Summary (11 rows), Target progress (11), Main series (11 companies x 3 years) and GSMA comparison (11 companies; the GSMA aggregate row is excluded). Row labels (Company, Year, Category) and source columns are not counted. A value cell is sourced only when its row carries a source reference whose citation keys resolve in the bibliography key register and to a held source card, or whose evidence id resolves in `docs/numbers/company-data-cards.evidence.json`. A value cell in a row with no source reference is `value_no_source`; a value cell with a reference that does not resolve is `value_unresolved`; n.d., n.v., n.c. and empty are counted separately.

- **`docs/numbers/bib.json` check:** 1 row (`bib-01`, card `gsmai-going-green-4e-2025`); keys checked: `bib-01`, `gsmai-going-green-4e-2025`. None of the 20 distinct citation keys in the card tables matches `bib.json` (0 matches). `bib.json` is a one-row quantity ledger, not the citation-key register. The keys resolve in the 95-entry bibliography register (`corpus/reference/bibliography.md`; `dist/bibliography.json` has the same keys: yes), and to source cards under `sources/` via `docs/sources/index.json` (378 source cards parsed; 378 indexed with a file).
- **Table keys:** 20 distinct citation keys appear in source columns; 20 resolve in the bibliography and map to source cards; 0 do not resolve. 0 table reference cells have no bracketed citation.
- **Evidence layer:** `company-data-cards.evidence.json` has 31 entries, all with page, SHA-256 and text; 31 entries are used by 63 of the 67 ledger rows. 26 sourced cells (4 summary, 10 target, 12 main) resolve through their bibliography key and source card but have no matching entry in the company evidence file (keys: `TIM-CTP-2026`, `VODAFONE-AR-2025`). The GSMA comparison table carries no citation in any row or cell; all 53 of its value cells are therefore `value_no_source`, not n.d.

## Per-company table

Each company has 30 counted cells (Summary 4, Target progress 5, Main series 15, GSMA comparison 6).

| Company | Cells | Sourced | Value, no source | Value, unresolved ref | n.d. | n.v. | n.c. | Empty |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Deutsche Telekom | 30 | 24 | 6 | 0 | 0 | 0 | 0 | 0 |
| Vodafone | 30 | 21 | 3 | 0 | 6 | 0 | 0 | 0 |
| Telefonica | 30 | 24 | 6 | 0 | 0 | 0 | 0 | 0 |
| Orange | 30 | 24 | 5 | 0 | 1 | 0 | 0 | 0 |
| BT Group | 30 | 21 | 2 | 0 | 3 | 4 | 0 | 0 |
| TIM | 30 | 24 | 6 | 0 | 0 | 0 | 0 | 0 |
| AT&T | 30 | 24 | 6 | 0 | 0 | 0 | 0 | 0 |
| Verizon | 30 | 24 | 5 | 0 | 0 | 0 | 1 | 0 |
| T-Mobile US | 30 | 22 | 6 | 0 | 0 | 2 | 0 | 0 |
| Cellnex | 30 | 24 | 6 | 0 | 0 | 0 | 0 | 0 |
| Equinix | 30 | 24 | 2 | 0 | 4 | 0 | 0 | 0 |
| **Total** | **330** | **256** | **53** | **0** | **14** | **6** | **1** | **0** |

## Per-field table across all companies

The source column is counted once per row, so every value cell in that row shares the row reference. BT Group uses location-based Scope 1+2 and Total in its main series table; all other companies use market-based values there.

| Table | Field | Companies | Cells | Sourced | Value, no source | Value, unresolved ref | n.d. | n.v. | n.c. | Empty |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Summary | Reporting year | 11 | 11 | 11 | 0 | 0 | 0 | 0 | 0 | 0 |
| Summary | Scope 3 | 11 | 11 | 11 | 0 | 0 | 0 | 0 | 0 | 0 |
| Summary | Scope 1+2 | 11 | 11 | 11 | 0 | 0 | 0 | 0 | 0 | 0 |
| Summary | Scope 3 share | 11 | 11 | 11 | 0 | 0 | 0 | 0 | 0 | 0 |
| Target progress | Target | 11 | 11 | 11 | 0 | 0 | 0 | 0 | 0 | 0 |
| Target progress | Base year | 11 | 11 | 11 | 0 | 0 | 0 | 0 | 0 | 0 |
| Target progress | Target year | 11 | 11 | 11 | 0 | 0 | 0 | 0 | 0 | 0 |
| Target progress | Scope 3 coverage | 11 | 11 | 11 | 0 | 0 | 0 | 0 | 0 | 0 |
| Target progress | Latest data | 11 | 11 | 11 | 0 | 0 | 0 | 0 | 0 | 0 |
| Main series (3-year) | Scope 3 | 11 | 33 | 33 | 0 | 0 | 0 | 0 | 0 | 0 |
| Main series (3-year) | Scope 1+2 | 11 | 33 | 33 | 0 | 0 | 0 | 0 | 0 | 0 |
| Main series (3-year) | Scope 2 location | 11 | 33 | 25 | 0 | 0 | 6 | 2 | 0 | 0 |
| Main series (3-year) | Total | 11 | 33 | 33 | 0 | 0 | 0 | 0 | 0 | 0 |
| Main series (3-year) | Scope 3 share | 11 | 33 | 33 | 0 | 0 | 0 | 0 | 0 | 0 |
| GSMA comparison | Scope 3 (Mt) | 11 | 11 | 0 | 11 | 0 | 0 | 0 | 0 | 0 |
| GSMA comparison | Scope 3 share* | 11 | 11 | 0 | 11 | 0 | 0 | 0 | 0 | 0 |
| GSMA comparison | Cat. 1 | 11 | 11 | 0 | 8 | 0 | 2 | 1 | 0 | 0 |
| GSMA comparison | Cat. 2 | 11 | 11 | 0 | 8 | 0 | 2 | 1 | 0 | 0 |
| GSMA comparison | Cat. 1+2 | 11 | 11 | 0 | 8 | 0 | 2 | 1 | 0 | 0 |
| GSMA comparison | Cat. 15 | 11 | 11 | 0 | 7 | 0 | 2 | 1 | 1 | 0 |
| **Total** |  | **11** | **330** | **256** | **53** | **0** | **14** | **6** | **1** | **0** |

## Gap list (per company)

Each cell below carries a value or a non-value marker. `value_no_source` lists fields with a value and no source reference attached; n.d., n.v., n.c. and empty list the non-value fields separately. No replacement is proposed for any n.d. cell.

| Company | Fields with a value and no source | n.d. fields | n.v. fields | n.c. fields | Empty fields | Unresolved-reference fields |
|---|---|---|---|---|---|---|
| Deutsche Telekom | GSMA comparison: Scope 3 (Mt) (1 cell); GSMA comparison: Scope 3 share* (1 cell); GSMA comparison: Cat. 1 (1 cell); GSMA comparison: Cat. 2 (1 cell); GSMA comparison: Cat. 1+2 (1 cell); GSMA comparison: Cat. 15 (1 cell) | none | none | none | none | none |
| Vodafone | GSMA comparison: Scope 3 (Mt) (1 cell); GSMA comparison: Scope 3 share* (1 cell); GSMA comparison: Cat. 15 (1 cell) | Main series (3-year): Scope 2 location (3 cells); GSMA comparison: Cat. 1 (1 cell); GSMA comparison: Cat. 2 (1 cell); GSMA comparison: Cat. 1+2 (1 cell) | none | none | none | none |
| Telefonica | GSMA comparison: Scope 3 (Mt) (1 cell); GSMA comparison: Scope 3 share* (1 cell); GSMA comparison: Cat. 1 (1 cell); GSMA comparison: Cat. 2 (1 cell); GSMA comparison: Cat. 1+2 (1 cell); GSMA comparison: Cat. 15 (1 cell) | none | none | none | none | none |
| Orange | GSMA comparison: Scope 3 (Mt) (1 cell); GSMA comparison: Scope 3 share* (1 cell); GSMA comparison: Cat. 1 (1 cell); GSMA comparison: Cat. 2 (1 cell); GSMA comparison: Cat. 1+2 (1 cell) | GSMA comparison: Cat. 15 (1 cell) | none | none | none | none |
| BT Group | GSMA comparison: Scope 3 (Mt) (1 cell); GSMA comparison: Scope 3 share* (1 cell) | Main series (3-year): Scope 2 location (3 cells) | GSMA comparison: Cat. 1 (1 cell); GSMA comparison: Cat. 2 (1 cell); GSMA comparison: Cat. 1+2 (1 cell); GSMA comparison: Cat. 15 (1 cell) | none | none | none |
| TIM | GSMA comparison: Scope 3 (Mt) (1 cell); GSMA comparison: Scope 3 share* (1 cell); GSMA comparison: Cat. 1 (1 cell); GSMA comparison: Cat. 2 (1 cell); GSMA comparison: Cat. 1+2 (1 cell); GSMA comparison: Cat. 15 (1 cell) | none | none | none | none | none |
| AT&T | GSMA comparison: Scope 3 (Mt) (1 cell); GSMA comparison: Scope 3 share* (1 cell); GSMA comparison: Cat. 1 (1 cell); GSMA comparison: Cat. 2 (1 cell); GSMA comparison: Cat. 1+2 (1 cell); GSMA comparison: Cat. 15 (1 cell) | none | none | none | none | none |
| Verizon | GSMA comparison: Scope 3 (Mt) (1 cell); GSMA comparison: Scope 3 share* (1 cell); GSMA comparison: Cat. 1 (1 cell); GSMA comparison: Cat. 2 (1 cell); GSMA comparison: Cat. 1+2 (1 cell) | none | none | GSMA comparison: Cat. 15 (1 cell) | none | none |
| T-Mobile US | GSMA comparison: Scope 3 (Mt) (1 cell); GSMA comparison: Scope 3 share* (1 cell); GSMA comparison: Cat. 1 (1 cell); GSMA comparison: Cat. 2 (1 cell); GSMA comparison: Cat. 1+2 (1 cell); GSMA comparison: Cat. 15 (1 cell) | none | Main series (3-year): Scope 2 location (2 cells) | none | none | none |
| Cellnex | GSMA comparison: Scope 3 (Mt) (1 cell); GSMA comparison: Scope 3 share* (1 cell); GSMA comparison: Cat. 1 (1 cell); GSMA comparison: Cat. 2 (1 cell); GSMA comparison: Cat. 1+2 (1 cell); GSMA comparison: Cat. 15 (1 cell) | none | none | none | none | none |
| Equinix | GSMA comparison: Scope 3 (Mt) (1 cell); GSMA comparison: Scope 3 share* (1 cell) | GSMA comparison: Cat. 1 (1 cell); GSMA comparison: Cat. 2 (1 cell); GSMA comparison: Cat. 1+2 (1 cell); GSMA comparison: Cat. 15 (1 cell) | none | none | none | none |

n.d. fields are all in the main series `Scope 2 location` column (Vodafone 3 cells, BT Group 3) and the GSMA comparison table (Vodafone Cat. 1/Cat. 2/Cat. 1+2; Orange Cat. 15; Equinix Cat. 1/Cat. 2/Cat. 1+2/Cat. 15). n.v. fields are T-Mobile US main `Scope 2 location` 2023-2024 (2 cells) and BT Group's four GSMA category fields; n.c. is Verizon Cat. 15 (1 cell). There are no empty cells and no unresolved references.

## Structured ledger evidence (`docs/numbers/company-data-cards.json`)

The structured ledger has 67 value records for the eleven companies: 63 carry an `evidence` id in `docs/numbers/company-data-cards.evidence.json` and all 63 resolve; 4 records carry a value with no direct evidence id. They are arithmetic rows, not table cells and not n.d. cells; their formulas reference sourced records. All 25 distinct source-card ids resolve in `docs/sources/index.json` with a file on disk.

| Record id | Company | Year | Value (unit) | Formula | Formula references |
|---|---|---|---|---|---|
| tef-05 | Telefonica | 2023 | 2005643 tCO2e | 1970583 + {tef-04} | tef-04 (evidence tef-114) |
| tef-08 | Telefonica | 2025 | 2947371 tCO2e | {tef-07} + 129431.93 | tef-07 (evidence tef-aenor-10) |
| bt-04 | BT Group | FY25 | 2087363 tCO2e | {bt-02} + {bt-03} | bt-02 (evidence bt-158); bt-03 (evidence bt-159) |
| vz-07 | Verizon | 2025 | 13161463 tCO2e | {vz-05} + {vz-06} | vz-05 (evidence vz-3); vz-06 (evidence vz-3) |

The 2 arithmetic records with a direct evidence id are `att-04` and `vz-06`; the four rows above are the arithmetic records without one. Formula references for all four rows point to rows whose evidence ids resolve.

## Not counted: category completeness matrix

165 R/A/S/T/X/N markers across 15 categories and 11 companies; 0 n.d./empty. These are qualitative disclosure markers, not value or n.d. cells, and the cells have no per-cell source reference; they are excluded from the 330 counted data cells. R counts by company: Deutsche Telekom 12, Vodafone 1, Telefonica 9, Orange 10, BT Group 11, TIM 13, AT&T 9, Verizon 10, T-Mobile US 11, Cellnex 8, Equinix 0.

## Settled owner rulings

- Settled rule: `docs/numbers/bib.json` stays a one-row bibliography ledger and is not the citation-key registry; citation keys live in `corpus/reference/bibliography.md`, `dist/bibliography.json` and the source cards.
- The GSMA comparison table needs row-level citations later; its 53 value cells stay as value-with-no-source in this turn and no citations are added now.
- A bibliography key plus its source card is enough for `VODAFONE-AR-2025` and `TIM-CTP-2026`; direct evidence ids are not required.
- Arithmetic rows `tef-05`, `tef-08`, `bt-04` and `vz-07` are covered by their formula; no extra evidence id is required.

