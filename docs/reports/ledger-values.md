# Ledger value check — 2026-12-10

**Resolved finding (2026-12-21):** `bib-02` and `eq-18` published
`100 tCO2e` as a rounding precision, which no official Equinix
document prints. The corpus text was changed to quote the Data
Summary p. 3, and both rows were removed from the ledgers; no value
is changed.

| Row | Ledger | Document says | Source prints | Page | What was done |
|---|---|---|---|---|---|
| `bib-02` (removed) | `docs/numbers/bib.json` | `nearest 100 tCO2e` (value `100`) | no figure; only "Due to rounding, some of the totals and breakouts may differ." | Equinix 2025 Sustainability Data Summary, p. 3 | Removed on 2026-12-21 after the corpus claim was replaced with the p. 3 caveat. |
| `eq-18` (removed) | `docs/numbers/company-data-cards.json` | `100 tCO2e` | same page, same sentence, no figure | Equinix 2025 Sustainability Data Summary, p. 3 | Removed on 2026-12-21 after the corpus claim was replaced with the p. 3 caveat. |
| `sba-sustainability-report-2025` (no ledger row) | `sources/sba/sba-sustainability-report-2025.md` | `1.2 MWh per tower`, the card's arithmetic on 54.5 thousand MWh over 46,328 towers | "Electricity intensity per tower (MWh/towers) 1.0 0.9 0.8" | SBA 2025 Sustainability Report, Table 7, printed p. 113 (PDF p. 115) | Page opened on 2026-12-11. The owner ruled the source wins: the card now names the printed `0.8 MWh/tower`, and `1.2` is kept as history. Our 1.2 was wrong because 54.5 thousand MWh also covers data centres and offices. |

The 2023-2025 cells on p. 3 are multiples of 100 (27,600;
2,536,000; 2,478,700), so a precision of `100` is compatible with
the page, but the page prints no number for it. The corpus now
quotes the page's caveat and publishes no rounding unit.

One tool: `python3 tools/verify_ledger_values.py --text-dir .verify/text`.
The anchor rule is the one in `verify_values.py`: the number must stand
near the card's line or the ledger row's label and unit.

The 17 ledgers hold 73 rows for the 24
non-value cards. The earlier note said 73 rows; the ledgers hold
73.

## Summary

| Verdict | Rows |
|---|---:|
| ok | 66 |
| ok-ocr | 7 |
| mismatch | 0 |
| mismatch-ocr | 0 |
| not-locatable | 0 |
| not-locatable-ocr | 0 |
| never-verified | 0 |

## Declared arithmetic

- Cases in `docs/numbers/declared-arith.json`: 12.
- Cases applied in this run: 12.

## Register coverage

- Cards with a value reading: **28 of 94**.
- One value card is the accepted sum `att-ghg-2025`; the other 27 are read directly.
- OCR: **2 of 94**; the image rows were read with RapidOCR.
- Archive only (hash+bytes, no published number): **64 of 94**.
- The six value cards: 23 entries in `docs/values.json`, all ok.
- The ledger cards with at least one ok row: 22.

## Per-ledger reports

- `docs/numbers/emission-factors.json` (1 rows; `docs/numbers.html`): ok 1, ok-ocr 0, mismatch 0, mismatch-ocr 0, not-locatable 0, not-locatable-ocr 0, never-verified 0
- `docs/numbers/renewables.json` (1 rows; `docs/numbers-renewables.html`): ok 1, ok-ocr 0, mismatch 0, mismatch-ocr 0, not-locatable 0, not-locatable-ocr 0, never-verified 0
- `docs/numbers/calculation-recipes.json` (8 rows; `docs/numbers-recipes.html`): ok 8, ok-ocr 0, mismatch 0, mismatch-ocr 0, not-locatable 0, not-locatable-ocr 0, never-verified 0
- `docs/numbers/esrs-e1-1.json` (0 rows; `docs/numbers-e1-1.html`): ok 0, ok-ocr 0, mismatch 0, mismatch-ocr 0, not-locatable 0, not-locatable-ocr 0, never-verified 0
- `docs/numbers/data-centres.json` (2 rows; `docs/numbers-data-centres.html`): ok 2, ok-ocr 0, mismatch 0, mismatch-ocr 0, not-locatable 0, not-locatable-ocr 0, never-verified 0
- `docs/numbers/company-data-cards.json` (51 rows; `docs/numbers-company-cards.html`): ok 44, ok-ocr 7, mismatch 0, mismatch-ocr 0, not-locatable 0, not-locatable-ocr 0, never-verified 0
- `docs/numbers/cat1.json` (0 rows; `docs/numbers-cat1.html`): ok 0, ok-ocr 0, mismatch 0, mismatch-ocr 0, not-locatable 0, not-locatable-ocr 0, never-verified 0
- `docs/numbers/cat3.json` (0 rows; `docs/numbers-cat3.html`): ok 0, ok-ocr 0, mismatch 0, mismatch-ocr 0, not-locatable 0, not-locatable-ocr 0, never-verified 0
- `docs/numbers/verification.json` (9 rows; `docs/numbers-verification.html`): ok 9, ok-ocr 0, mismatch 0, mismatch-ocr 0, not-locatable 0, not-locatable-ocr 0, never-verified 0
- `docs/numbers/cat2.json` (0 rows; `docs/numbers-cat2.html`): ok 0, ok-ocr 0, mismatch 0, mismatch-ocr 0, not-locatable 0, not-locatable-ocr 0, never-verified 0
- `docs/numbers/cat11.json` (0 rows; `docs/numbers-cat11.html`): ok 0, ok-ocr 0, mismatch 0, mismatch-ocr 0, not-locatable 0, not-locatable-ocr 0, never-verified 0
- `docs/numbers/net12.json` (1 rows; `docs/numbers-net12.html`): ok 1, ok-ocr 0, mismatch 0, mismatch-ocr 0, not-locatable 0, not-locatable-ocr 0, never-verified 0
- `docs/numbers/en21.json` (0 rows; `docs/numbers-en21.html`): ok 0, ok-ocr 0, mismatch 0, mismatch-ocr 0, not-locatable 0, not-locatable-ocr 0, never-verified 0
- `docs/numbers/dn09.json` (0 rows; `docs/numbers-dn09.html`): ok 0, ok-ocr 0, mismatch 0, mismatch-ocr 0, not-locatable 0, not-locatable-ocr 0, never-verified 0
- `docs/numbers/in11.json` (0 rows; `docs/numbers-in11.html`): ok 0, ok-ocr 0, mismatch 0, mismatch-ocr 0, not-locatable 0, not-locatable-ocr 0, never-verified 0
- `docs/numbers/es22.json` (0 rows; `docs/numbers-es22.html`): ok 0, ok-ocr 0, mismatch 0, mismatch-ocr 0, not-locatable 0, not-locatable-ocr 0, never-verified 0
- `docs/numbers/bib.json` (0 rows; `docs/numbers-bib.html`): ok 0, ok-ocr 0, mismatch 0, mismatch-ocr 0, not-locatable 0, not-locatable-ocr 0, never-verified 0

## Never verified

None.
