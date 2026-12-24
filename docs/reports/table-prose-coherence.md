# Table and prose coherence check

Date: 2026-12-10. Tool: `tools/check_table_prose.py`. No value was changed by this check.

## Factor gaps: formulas that multiply by a factor and whether the corpus prints its value

Seventh pass (30e6db1). Every fenced formula line that multiplies by a named factor was checked: the corpus must print the factor's value, with its unit, somewhere in the corpus. 14 published DESNZ workbook factor kinds have their value printed; 0 do not. The owner decided on 2026-12-11 that the four that had no value be printed; they are named at the end of this section. Descriptive formulas (ratios of two activity values, products of measured quantities) are not judged.

Factors of the same DESNZ set whose value IS printed in the corpus: 0.13096 kgco2e per kwh (corpus/04-emission-factors.md); 0.01299 kgco2e per kwh (corpus/04-emission-factors.md); 0.18231 kgco2e per kwh (corpus/04-emission-factors.md); 2.58354 kgco2e per litre (corpus/04-emission-factors.md); 0.17265 kgco2e per vehicle-kilometre (corpus/04-emission-factors.md); 0.03682 kgco2e per kwh (corpus/04-emission-factors.md); 0.61101 kgco2e per litre (corpus/04-emission-factors.md); 0.13 kgco2e per kwh (corpus/04-emission-factors.md); 0.07835 kgco2e per tonne-kilometre (corpus/20-calculation-recipes.md); 520.58 kgco2e per tonne (corpus/20-calculation-recipes.md); 9.00687 kgco2e per tonne (corpus/20-calculation-recipes.md); 0.15282 kgco2e per passenger-kilometre (corpus/20-calculation-recipes.md); 2.075 kgco2e per litre (corpus/reference/verification.md); 0.17265 kgco2e per kilometre (corpus/reference/verification.md).

Named factors with no ledger row and no fixed value anywhere (a supplier footprint, a sector EEIO value, a mode factor): the corpus states the method and the source to obtain the value, so there is no number to print. They are not gaps in this list.

## Factor gaps closed

The owner decided on 2026-12-11 that the four DESNZ 2026 factors the recipes multiply by are printed in the corpus, not left in the ledger alone. Recipe 7 states the factor for an articulated lorry over 33 tonnes (0.07835 kgCO2e per tonne-kilometre, "Freighting goods"!D57). Recipe 8 states both landfill factors: 520.58 kgCO2e per tonne for commercial and industrial waste ("Waste disposal"!I52, the cell at two decimals) and 9.00687 kgCO2e per tonne for mixed waste electrical and electronic equipment ("Waste disposal"!I59). Recipe 9 states the long-haul average passenger factor with radiative forcing (0.15282 kgCO2e per passenger-kilometre, "Business travel- air"!E27). Each value names its worksheet row, has a row in the calculation-recipes ledger and has a row in the verification register, so a reader can redo each calculation from the corpus alone.

## Result

| Result | Quantities |
|---|---:|
| Coincides (table and prose, same value) | 156 |
| Diverges (table and prose, different values) | 0 |
| Not comparable (reason given) | 228 |

Sixth pass (3eb495a): the shared-clause rule (Rule C) joins a bare value to the single unit expression of its clause run. Four of the six quantities that the fifth pass found beside their unit are now joined to a prose occurrence (2.0, 1.9, 0.5 and 53.1 MWh per site, all at `corpus/20-calculation-recipes.md:138`); they stay not comparable because no table occurrence exists to compare them against. Two stay unjoined (113,801 sites and 37,590 towers): their noun is the measure of the count, and an energy unit stands in the same sentence, so the rule refuses to borrow it. No quantity moved to coincides or diverges.

Taxonomy since the fifth pass (88e8a4f): the not-comparable count mixes two different things. 135 quantities occur only in a card table and have no prose counterpart to compare against (table only, no prose counterpart): the prose never repeats them, so there is nothing to check for coherence, and they are not a defect. 6 quantities have no unit word next to the printed value (unit unknown): that is a true limit of this scan, and each one is listed below with the full line that carries the value. The true not-comparable remainder is 87. Coincides + diverging + true not comparable + table only + unit unknown = 384, the compared total.

| Taxonomy | Quantities |
|---|---:|
| Coincides | 156 |
| Diverges | 0 |
| Not comparable (true) | 87 |
| Table only, no prose counterpart | 135 |
| Unit unknown | 6 |
| Total | 384 |

A quantity with a row in `docs/numbers/verification-summary.md` uses that row as its reference; the row id and its summary status are named in every list. Coincidence between the corpus occurrences does not change the summary verdict: several coinciding quantities below are `not-verifiable` against their source.

Normalisations applied before any comparison: thousands separators (commas, and spaces in the research table); kgCO2eq read as kgCO2e; MtCO2e and ktCO2e converted to tCO2e by the identities the corpus states; comparison at the coarser of the two printed precisions. Fiscal-year labels are never merged with calendar years. Anything needing a further transformation is listed as not comparable, with the reason.

Zero diverging quantities is a finding, not an assumption: every labelled quantity that appears in both a table and prose agrees at its printed precision once the stated perimeter, vintage and derivation tags are respected. The apparent divergences a reader can spot by eye are each explained in the card prose itself (a plan perimeter against an inventory perimeter, a restated vintage, a category sum against a printed total, a rounding precision) and are listed as not comparable with that reason, so they stay visible.

Two older discrepancies are not new findings and are not revised here. The old average-car value 0.16591 stays in the verification table as the superseded register value; the prose gives the corrected 0.17265 and the summary records vr-09 as mismatch. The consumed-electricity total 0.14396 is the DESNZ printed total; the worksheet cells sum to 0.14395, which the verification chapter states openly (rounding aside).

## Change since the first pass (3e67985)

| | First pass | This pass |
|---|---:|---:|
| Coincides | 115 | 156 |
| Diverges | 0 | 0 |
| Not comparable | 274 | 228 |

41 quantities moved from not comparable to coincides by a declared mechanical rule; none moved to diverges. Every moved quantity is listed here with its rule, its summary row where one anchors it, and both places. Quantities that needed a non-mechanical transformation did not move.

| Quantity | Rule | Summary row(s) | Table place(s) | Prose place(s) |
|---|---|---|---|---|
| 1.162 mtco2e | exact-token | (none) | corpus/reference/company-data-cards.md:47 | corpus/reference/company-data-cards.md:242 |
| 115 mtco2e | exact-token | (none) | corpus/reference/verification.md:105; corpus/reference/verification.md:249 | corpus/reference/company-data-cards.md:302; corpus/reference/company-data-cards.md:32 |
| 16 mtco2e | exact-token | (none) | corpus/reference/verification.md:129; corpus/reference/verification.md:252 | corpus/13-renewables-self-generation.md:82 |
| 29.5 mtco2e | exact-token | (none) | corpus/reference/verification.md:184; corpus/reference/verification.md:254 | corpus/00-telecom-value-chain.md:68 |
| 3.835 mtco2e | exact-token | (none) | corpus/reference/company-data-cards.md:46 | corpus/reference/company-data-cards.md:222 |
| 310 mtco2e | exact-token | (none) | corpus/reference/verification.md:107; corpus/reference/verification.md:249 | corpus/reference/company-data-cards.md:302; corpus/reference/company-data-cards.md:32 |
| 7.832 mtco2e | exact-token | (none) | corpus/reference/company-data-cards.md:46; corpus/reference/company-data-cards.md:64 | corpus/reference/company-data-cards.md:224 |
| 1025455 tco2e | header-unit | ora-03 | corpus/reference/company-data-cards.md:158 | corpus/reference/company-data-cards.md:164 |
| 1036537 tco2e | header-unit | tef-01 | corpus/reference/company-data-cards.md:138 | corpus/reference/company-data-cards.md:146 |
| 1063777 tco2e | header-unit | ora-01 | corpus/reference/company-data-cards.md:156 | corpus/reference/company-data-cards.md:164 |
| 1104385 tco2e | header-unit | ora-02 | corpus/reference/company-data-cards.md:157 | corpus/reference/company-data-cards.md:164 |
| 1715200 tco2e | header-unit | eq-11 | corpus/reference/company-data-cards.md:287 | corpus/reference/company-data-cards.md:294 |
| 2478700 tco2e | header-unit | eq-03 | corpus/reference/company-data-cards.md:288 | corpus/reference/company-data-cards.md:294 |
| 2482200 tco2e | header-unit | eq-02 | corpus/reference/company-data-cards.md:287 | corpus/reference/company-data-cards.md:294 |
| 2536000 tco2e | header-unit | eq-01 | corpus/reference/company-data-cards.md:286 | corpus/reference/company-data-cards.md:294 |
| 2618452 tco2e | header-unit | tmus-01 | corpus/reference/company-data-cards.md:250 | corpus/reference/company-data-cards.md:256; corpus/reference/company-data-cards.md:260 |
| 264179 tco2e | header-unit | eq-09, vr-20 | corpus/reference/company-data-cards.md:288; corpus/reference/verification.md:88 | corpus/reference/company-data-cards.md:294 |
| 273263 tco2e | header-unit | eq-08, vr-19 | corpus/reference/company-data-cards.md:287; corpus/reference/verification.md:88 | corpus/reference/company-data-cards.md:294 |
| 273970 tco2e | header-unit | eq-07, vr-18 | corpus/reference/company-data-cards.md:286; corpus/reference/verification.md:88 | corpus/reference/company-data-cards.md:294 |
| 288926 tco2e | header-unit | cx-08 | corpus/reference/company-data-cards.md:268 | corpus/reference/company-data-cards.md:272; corpus/reference/company-data-cards.md:274 |
| 302249 tco2e | header-unit | tim-04 | corpus/reference/company-data-cards.md:196 | corpus/reference/company-data-cards.md:202 |
| 31853 tco2e | header-unit | tim-05 | corpus/reference/company-data-cards.md:196 | corpus/reference/company-data-cards.md:206 |
| 331703 tco2e | header-unit | cx-05 | corpus/reference/company-data-cards.md:267 | corpus/reference/company-data-cards.md:274 |
| 3335994 tco2e | header-unit | vz-03 | corpus/reference/company-data-cards.md:232 | corpus/reference/company-data-cards.md:238 |
| 346207 tco2e | header-unit | cx-02 | corpus/reference/company-data-cards.md:266 | corpus/reference/company-data-cards.md:274 |
| 350081 tco2e | header-unit | tim-03 | corpus/reference/company-data-cards.md:195 | corpus/reference/company-data-cards.md:202 |
| 3511076 tco2e | header-unit | vz-01 | corpus/reference/company-data-cards.md:230 | corpus/reference/company-data-cards.md:238 |
| 3596917 tco2e | header-unit | vz-02 | corpus/reference/company-data-cards.md:231 | corpus/reference/company-data-cards.md:238 |
| 3736800 tco2e | header-unit | dt-05 | corpus/reference/company-data-cards.md:104 | corpus/reference/company-data-cards.md:110 |
| 3979565 tco2e | header-unit | dt-03 | corpus/reference/company-data-cards.md:102 | corpus/reference/company-data-cards.md:110 |
| 4002218 tco2e | header-unit | dt-04 | corpus/reference/company-data-cards.md:103 | corpus/reference/company-data-cards.md:110 |
| 4479117 tco2e | header-unit | att-02 | corpus/reference/company-data-cards.md:213 | corpus/reference/company-data-cards.md:220 |
| 4553005 tco2e | header-unit | att-03 | corpus/reference/company-data-cards.md:214 | corpus/reference/company-data-cards.md:220 |
| 456936 tco2e | header-unit | cx-01 | corpus/reference/company-data-cards.md:266 | corpus/reference/company-data-cards.md:280 |
| 4816513 tco2e | header-unit | att-01 | corpus/reference/company-data-cards.md:212 | corpus/reference/company-data-cards.md:220 |
| 6037157 tco2e | header-unit | tmus-02 | corpus/reference/company-data-cards.md:248 | corpus/reference/company-data-cards.md:256 |
| 705207 tco2e | header-unit | tef-03 | corpus/reference/company-data-cards.md:140 | corpus/reference/company-data-cards.md:146 |
| 721983 tco2e | header-unit | tef-02 | corpus/reference/company-data-cards.md:139 | corpus/reference/company-data-cards.md:146 |
| 803745 tco2e | header-unit | cx-06 | corpus/reference/company-data-cards.md:267 | corpus/reference/company-data-cards.md:274; corpus/reference/company-data-cards.md:276 |
| 824286 tco2e | header-unit | cx-07 | corpus/reference/company-data-cards.md:267 | corpus/reference/company-data-cards.md:280 |
| 9733536 tco2e | header-unit | dt-02 | corpus/reference/company-data-cards.md:103 | corpus/reference/company-data-cards.md:110 |

## Anchors since the second pass (02bb227)

| | Second pass | This pass |
|---|---:|---:|
| Coincides | 155 | 156 |
| Diverges | 0 | 0 |
| Not comparable | 234 | 228 |

An anchor is a ledger row that states the same quantity with its document and page. Rule A anchors a mass quantity printed in MtCO2e or ktCO2e when exactly one ledger row for the same company, in the same chapter, converts to the printed value rounded at the printed precision. Anchoring does not move a quantity between categories; it records which quantities had no anchor and what was done with each.

Of the 28 quantities with no anchor in the second pass, 4 are anchored by Rule A and 2 are listed as unprovenanced in `docs/reports/unprovenanced-numbers.md`, with corpus place, document and page as cited, and the words around the number.

| Quantity | Anchored by | Ledger row value |
|---|---|---|
| 0.032 mtco2e | tim-05 | 31853 tCO2e |
| 0.264 mtco2e | eq-09 | 264179 tCO2e |
| 1.624 mtco2e | eq-15 | 1623917 tCO2e |
| 11.999 mtco2e | vz-05 | 11999234 tCO2e |

Of the 32 quantities that occur only in prose, 32 carry a summary row and 0 are listed as unprovenanced. None of the 32 is listed as unprovenanced.

The guard `test_unprovenanced_guard` fails when a quantity with no anchor and no summary row is missing from `docs/reports/unprovenanced-numbers.md`.

## Source-text anchors since the third pass (c11326e)

Each of the 24 quantities listed as unprovenanced in the third pass was searched in the text of the document its card declares as source, in point and comma decimal forms, with and without thousands separators, and with the unit written out. Sources print tonnes or ktCO2e; the card prints MtCO2e rounded, so a source figure anchors the card figure when, converted at 1 MtCO2e = 1,000,000 tCO2e and rounded at the card precision, it equals the card figure on a page that labels the scope. The search record, with pages checked per document, is `docs/reports/source-text-evidence.json`. 22 of the 24 were found and are anchored; 2 were searched and not found, and the register states how many pages were checked for each.

| Quantity | Document | Page | Source figure |
|---|---|---|---|
| 0.094 mtco2e | TMOBILE-2025 | 3 | 94,243 tCO2e, Scope 1 emissions, 2025 column |
| 0.129 mtco2e | TELEFONICA-AR-2025 | 104 | 129,432 tCO2e, Scopes 1+2 (market-based method), 2025 column |
| 0.24 mtco2e | DT-AR-2025 | 133 | 240,165 tCO2e, Scope 1 and 2 (market-based), 2025 |
| 0.27 mtco2e | VODAFONE-AR-2025 | 41 | 0.27 million tonnes CO2e, Total Scope 1 and Scope 2 (market-based), continuing operations, FY25; also p.12 summary table |
| 0.603 mtco2e | CELLNEX-2025 | 101 | 603,073 tCO2e, Total Gross indirect (Scope 3) GHG emissions, 2025 column |
| 0.65 mtco2e | BT-AR-2025 | 73 | 649,572 tCO2e, SBTi Scope 1 & 2 worldwide (location-based), FY25 column, p.73 (printed p.71) |
| 0.852 mtco2e | ORANGE-URD-2025 | 381 | 851,608 tons CO2eq, GHG emissions from scopes 1 and 2 (market based), 2025 (PDF page 383, printed p.381) |
| 1.95 mtco2e | VODAFONE-AR-2025 | 58 | 1.95 million tonnes CO2e, Total Scope 2 location-based, Group total column |
| 11.005 mtco2e | AT&T corporate-responsibility KPI table | 1 | 11,004,731 MT CO2e, Scope 3 GHG emissions, 2023 column (11.005 MtCO2e at card precision) |
| 2.07 mtco2e | VODAFONE-AR-2025 | 58 | 2.07 million tonnes CO2e, Total Scope 2 location-based, Vodafone column |
| 2.17 mtco2e | VODAFONE-AR-2025 | 41 | 2.17 million tonnes CO2e, Scope 1 and Scope 2 (location-based), from continuing operations, FY25 |
| 2.202 mtco2e | TIM-AR-2025 | 188 | 2,202,376.07 tCO2eq, Gross Scope 3 GHG emissions, 2025 column |
| 2.224 mtco2e | TIM-CTP-2026 | 16 | 2.223,5 ktCO2e, FY25 total, chart p.16 (2.224 MtCO2e at card precision); PDF page 20 |
| 2.465 mtco2e | VERIZON-2024 | 18 | 2,464,848 tCO2e, Scope 1+2, 2023 |
| 2.8 mtco2e | TELEFONICA-AR-2025 | 104 | 2,800,109 tCO2e, Scope 3 significant categories, 2025 column |
| 2.854 mtco2e | BT-AR-2025 | 73 | 2,853,536 tCO2e, Scope 3 emissions, FY25 column, p.73 (printed p.71) |
| 2223.5 ktco2e | TIM-CTP-2026 | 16 | 2.223,5 ktCO2eq, FY25 total bar, chart p.16 (printed in Italian decimal-comma form) |
| 2302.8 ktco2e | TIM-CTP-2026 | 16 | 2.302,8 ktCO2eq, FY24 baseline total bar, chart p.16 (printed in Italian decimal-comma form) |
| 4.055 mtco2e | ORANGE-URD-2025 | 381 | 4,054,932 tons CO2eq, scope 3 (market based), 2025 (PDF page 383, printed p.381) |
| 4.991 mtco2e | TMOBILE-2025 | 3 | 4,991,221 tCO2e, Total Scope 3 emissions, 2025 column |
| 8.507 mtco2e | DT-AR-2025 | 133 | 8,507,234 tCO2e, Scope 3 (total), 2025 |
| 8.54 mtco2e | AT&T corporate-responsibility KPI table | 1 | 8,540,371 MT CO2e, Scope 3 GHG emissions, 2024 column (8.540 MtCO2e at card precision) |

Searched and not found: 0.005 mtco2e (CELLNEX-2025, 424 pages checked), 2.193 mtco2e (TIM-CTP-2026, 30 pages checked).

## Table-only quantities with no ledger row, resolved (f58ffe3)

20 quantities occur only in a company-card table and no ledger row states the same quantity. Each one was re-searched in every ledger at scale (the same conversion and printed-precision rounding as Rule A, over all chapters, not only the company chapter), in point and comma decimal forms, with and without thousands separators and with the unit written out; failing that, the extracted text of the document its card declares was searched again in the same forms. 4 are anchored by a register row at scale (Rule A), 14 more are anchored in the declared source text, and 2 were searched in both places and not found; those 2 stay in `docs/reports/unprovenanced-numbers.md` with the pages checked for each. Anchoring records provenance only: every one of the 20 stays table only in the taxonomy above, because no prose occurrence exists to compare it against, so the total is unchanged: 155 coincides + 0 diverges + 89 truly not comparable + 135 table only + 10 unit unknown = 389.

| Quantity | Anchored by register row | Anchored in declared source text | Searched, not found |
|---|---|---|---|
| 0.005 mtco2e | - | - | CELLNEX-2025, 424 pages checked |
| 0.032 mtco2e | tim-05 | - | - |
| 0.094 mtco2e | - | TMOBILE-2025, p. 3: 94,243 tCO2e, Scope 1 emissions, 2025 column | - |
| 0.129 mtco2e | - | TELEFONICA-AR-2025, p. 104: 129,432 tCO2e, Scopes 1+2 (market-based method), 2025 column | - |
| 0.24 mtco2e | - | DT-AR-2025, p. 133: 240,165 tCO2e, Scope 1 and 2 (market-based), 2025 | - |
| 0.264 mtco2e | eq-09 | - | - |
| 0.27 mtco2e | - | VODAFONE-AR-2025, p. 41: 0.27 million tonnes CO2e, Total Scope 1 and Scope 2 (market-based), continuing operations, FY25; also p.12 summary table | - |
| 0.603 mtco2e | - | CELLNEX-2025, p. 101: 603,073 tCO2e, Total Gross indirect (Scope 3) GHG emissions, 2025 column | - |
| 0.65 mtco2e | - | BT-AR-2025, p. 73: 649,572 tCO2e, SBTi Scope 1 & 2 worldwide (location-based), FY25 column, p.73 (printed p.71) | - |
| 0.852 mtco2e | - | ORANGE-URD-2025, p. 381: 851,608 tons CO2eq, GHG emissions from scopes 1 and 2 (market based), 2025 (PDF page 383, printed p.381) | - |
| 1.624 mtco2e | eq-15 | - | - |
| 11.999 mtco2e | vz-05 | - | - |
| 2.193 mtco2e | - | - | TIM-CTP-2026, 30 pages checked |
| 2.202 mtco2e | - | TIM-AR-2025, p. 188: 2,202,376.07 tCO2eq, Gross Scope 3 GHG emissions, 2025 column | - |
| 2.224 mtco2e | - | TIM-CTP-2026, p. 16: 2.223,5 ktCO2e, FY25 total, chart p.16 (2.224 MtCO2e at card precision); PDF page 20 | - |
| 2.8 mtco2e | - | TELEFONICA-AR-2025, p. 104: 2,800,109 tCO2e, Scope 3 significant categories, 2025 column | - |
| 2.854 mtco2e | - | BT-AR-2025, p. 73: 2,853,536 tCO2e, Scope 3 emissions, FY25 column, p.73 (printed p.71) | - |
| 4.055 mtco2e | - | ORANGE-URD-2025, p. 381: 4,054,932 tons CO2eq, scope 3 (market based), 2025 (PDF page 383, printed p.381) | - |
| 4.991 mtco2e | - | TMOBILE-2025, p. 3: 4,991,221 tCO2e, Total Scope 3 emissions, 2025 column | - |
| 8.507 mtco2e | - | DT-AR-2025, p. 133: 8,507,234 tCO2e, Scope 3 (total), 2025 | - |

## Why quantities stay not comparable

Counted by cause, largest first. A quantity stays here when no declared mechanical rule joins its two places, or when only one place exists.

| Cause | Quantities |
|---|---:|
| occurs only in tables (company card; no prose restatement) | 135 |
| token quantity occurs only in prose (no table occurrence) | 32 |
| table only, and no ledger row anchors it | 20 |
| same quantity, different stated perimeter, vintage or derivation | 9 |
| verification restatement with no prose occurrence in its chapter | 9 |
| prose only, and no ledger row anchors it | 8 |
| unit unknown | 6 |
| unit joined by the shared-clause rule, prose only | 4 |
| research cell and ledger row name different perimeters | 2 |
| unit found next to the value, token scan still unjoined | 2 |
| the audit (docs/reports/research-source-audit.md) already records this | 1 |

## Diverging quantities

None. Every labelled quantity that appears in both a table and prose agrees at its printed precision, except where a stated perimeter, vintage or derivation makes the occurrences different quantities (listed under not comparable).

## Coinciding quantities

| Quantity | Summary row(s) | Table place(s) | Prose place(s) |
|---|---|---|---|
| 0.01299 kgco2e per kwh | c3-02, cr-13, ef-02, vr-03 | corpus/reference/verification.md:200 | corpus/04-emission-factors.md:54; corpus/07-cat3-fuel-energy-related.md:55 |
| 0.07835 kgco2e per tonne-kilometre | cr-90, s3-19, vr-50 | corpus/reference/verification.md:207 | corpus/20-calculation-recipes.md:96 |
| 0.13 kwh | bib-01, c12-05, vr-23 | corpus/reference/verification.md:251; corpus/reference/verification.md:293 | corpus/12-network-energy-efficiency.md:35; corpus/reference/bibliography.md:519 |
| 0.13096 kgco2e per kwh | cr-09, ef-01, s3-09, s3-10, s3-13, s3-14, s3-15, s3-16, s3-17, s3-18, vr-01 | corpus/reference/verification.md:198 | corpus/04-emission-factors.md:54; corpus/20-calculation-recipes.md:42 |
| 0.15282 kgco2e per passenger-kilometre | cr-93, s3-23, vr-51 | corpus/reference/verification.md:208 | corpus/20-calculation-recipes.md:114 |
| 0.17265 kgco2e per vehicle-kilometre | ef-06, s3-20, s3-21, s3-22, vr-07, vr-08 | corpus/reference/verification.md:52 | corpus/04-emission-factors.md:54 |
| 0.18231 kgco2e per kwh | ef-04, vr-04 | corpus/reference/verification.md:201 | corpus/04-emission-factors.md:54 |
| 1025455 tco2e | ora-03 | corpus/reference/company-data-cards.md:158 | corpus/reference/company-data-cards.md:164 |
| 1036537 tco2e | tef-01 | corpus/reference/company-data-cards.md:138 | corpus/reference/company-data-cards.md:146 |
| 1063777 tco2e | ora-01 | corpus/reference/company-data-cards.md:156 | corpus/reference/company-data-cards.md:164 |
| 1104385 tco2e | ora-02 | corpus/reference/company-data-cards.md:157 | corpus/reference/company-data-cards.md:164 |
| 1715200 tco2e | eq-11 | corpus/reference/company-data-cards.md:287 | corpus/reference/company-data-cards.md:294 |
| 2.58354 kgco2e per litre | cr-10, ef-05, vr-05 | corpus/reference/verification.md:202 | corpus/04-emission-factors.md:54; corpus/20-calculation-recipes.md:53 |
| 2087363 tco2e | bt-04, vr-21 | corpus/reference/verification.md:89 | corpus/reference/company-data-cards.md:329 |
| 2478700 tco2e | eq-03 | corpus/reference/company-data-cards.md:288 | corpus/reference/company-data-cards.md:294 |
| 2482200 tco2e | eq-02 | corpus/reference/company-data-cards.md:287 | corpus/reference/company-data-cards.md:294 |
| 2536000 tco2e | eq-01 | corpus/reference/company-data-cards.md:286 | corpus/reference/company-data-cards.md:294 |
| 2618452 tco2e | tmus-01 | corpus/reference/company-data-cards.md:250 | corpus/reference/company-data-cards.md:256; corpus/reference/company-data-cards.md:260 |
| 264179 tco2e | eq-09, vr-20 | corpus/reference/company-data-cards.md:288; corpus/reference/verification.md:88 | corpus/reference/company-data-cards.md:294 |
| 273263 tco2e | eq-08, vr-19 | corpus/reference/company-data-cards.md:287; corpus/reference/verification.md:88 | corpus/reference/company-data-cards.md:294 |
| 273970 tco2e | eq-07, vr-18 | corpus/reference/company-data-cards.md:286; corpus/reference/verification.md:88 | corpus/reference/company-data-cards.md:294 |
| 288926 tco2e | cx-08 | corpus/reference/company-data-cards.md:268 | corpus/reference/company-data-cards.md:272; corpus/reference/company-data-cards.md:274 |
| 300 twh | c12-01, vr-13 | corpus/reference/verification.md:114; corpus/reference/verification.md:251 | corpus/12-network-energy-efficiency.md:21 |
| 302249 tco2e | tim-04 | corpus/reference/company-data-cards.md:196 | corpus/reference/company-data-cards.md:202 |
| 31853 tco2e | tim-05 | corpus/reference/company-data-cards.md:196 | corpus/reference/company-data-cards.md:206 |
| 331703 tco2e | cx-05 | corpus/reference/company-data-cards.md:267 | corpus/reference/company-data-cards.md:274 |
| 3335994 tco2e | vz-03 | corpus/reference/company-data-cards.md:232 | corpus/reference/company-data-cards.md:238 |
| 346207 tco2e | cx-02 | corpus/reference/company-data-cards.md:266 | corpus/reference/company-data-cards.md:274 |
| 350081 tco2e | tim-03 | corpus/reference/company-data-cards.md:195 | corpus/reference/company-data-cards.md:202 |
| 3511076 tco2e | vz-01 | corpus/reference/company-data-cards.md:230 | corpus/reference/company-data-cards.md:238 |
| 3596917 tco2e | vz-02 | corpus/reference/company-data-cards.md:231 | corpus/reference/company-data-cards.md:238 |
| 3736800 tco2e | dt-05 | corpus/reference/company-data-cards.md:104 | corpus/reference/company-data-cards.md:110 |
| 3979565 tco2e | dt-03 | corpus/reference/company-data-cards.md:102 | corpus/reference/company-data-cards.md:110 |
| 4002218 tco2e | dt-04 | corpus/reference/company-data-cards.md:103 | corpus/reference/company-data-cards.md:110 |
| 415 twh | dc-01, vr-15 | corpus/reference/verification.md:218 | corpus/24-data-centres-ai-demand.md:33 |
| 4479117 tco2e | att-02 | corpus/reference/company-data-cards.md:213 | corpus/reference/company-data-cards.md:220 |
| 4553005 tco2e | att-03 | corpus/reference/company-data-cards.md:214 | corpus/reference/company-data-cards.md:220 |
| 456936 tco2e | cx-01 | corpus/reference/company-data-cards.md:266 | corpus/reference/company-data-cards.md:280 |
| 4816513 tco2e | att-01 | corpus/reference/company-data-cards.md:212 | corpus/reference/company-data-cards.md:220 |
| 485 twh | dc-03, vr-17 | corpus/reference/verification.md:220 | corpus/24-data-centres-ai-demand.md:33 |
| 520.58 kgco2e per tonne | cr-91, s3-11, s3-12, vr-48 | corpus/reference/verification.md:205 | corpus/20-calculation-recipes.md:104 |
| 54 twh | rn-01, vr-14 | corpus/reference/verification.md:128; corpus/reference/verification.md:252 | corpus/13-renewables-self-generation.md:82 |
| 6037157 tco2e | tmus-02 | corpus/reference/company-data-cards.md:248 | corpus/reference/company-data-cards.md:256 |
| 705207 tco2e | tef-03 | corpus/reference/company-data-cards.md:140 | corpus/reference/company-data-cards.md:146 |
| 721983 tco2e | tef-02 | corpus/reference/company-data-cards.md:139 | corpus/reference/company-data-cards.md:146 |
| 77.2 kgco2e | c11-10, vr-22 | corpus/reference/verification.md:189; corpus/reference/verification.md:257; corpus/reference/verification.md:59 | corpus/10-cat11-use-of-sold-products.md:76 |
| 803745 tco2e | cx-06 | corpus/reference/company-data-cards.md:267 | corpus/reference/company-data-cards.md:274; corpus/reference/company-data-cards.md:276 |
| 824286 tco2e | cx-07 | corpus/reference/company-data-cards.md:267 | corpus/reference/company-data-cards.md:280 |
| 9.00687 kgco2e per tonne | cr-92, s3-06, s3-07, s3-08, vr-49 | corpus/reference/verification.md:206 | corpus/20-calculation-recipes.md:104 |
| 945 twh | dc-02, vr-16 | corpus/reference/verification.md:219 | corpus/24-data-centres-ai-demand.md:33 |
| 9733536 tco2e | dt-02 | corpus/reference/company-data-cards.md:103 | corpus/reference/company-data-cards.md:110 |
| UK grid electricity, generated (DESNZ 2026) | ef-01, cr-09, vr-01 | - | - |
| UK grid electricity, generated, rounded to two decimals | ef-09 | - | - |
| UK grid electricity, generated, per MWh and per GWh (derived from the two-decimal rounding) | ef-10, ef-11 | - | - |
| Average car, diesel column (DESNZ 2026) | ef-06, vr-07, vr-08, vr-47 | - | - |
| UK electricity, consumed, printed total (methodology paper) | ef-03, vr-02 | - | - |
| TIM Scope 2 location-based, 2023 | tim-06, tim-07, tim-08 | - | - |
| 27% (percent, verification section 4.1) | - | - | - |
| 73% (percent, verification section 4.1) | - | - | - |
| 92% (percent, verification section 4.1) | - | - | - |
| 60% (percent, verification section 4.1) | - | - | - |
| 300 twh | - | - | - |
| 0.13 kwh | - | - | - |
| 1% (percent, verification section 4.1) | - | - | - |
| 15% (percent, verification section 4.1) | - | - | - |
| 87% (percent, verification section 4.1) | - | - | - |
| 54 twh | - | - | - |
| 16 mtco2e | - | - | - |
| 37% (percent, verification section 4.1) | - | - | - |
| 100% (percent, verification section 4.1) | - | - | - |
| 57% (percent, verification section 4.1) | - | - | - |
| 26% (percent, verification section 4.1) | - | - | - |
| 16% (percent, verification section 4.1) | - | - | - |
| 29.5 mtco2e | - | - | - |
| 50% (percent, verification section 4.1) | - | - | - |
| 46% (percent, verification section 4.1) | - | - | - |
| 4% (percent, verification section 4.1) | - | - | - |
| 80% (percent, verification section 4.1) | - | - | - |
| 77.2 kgco2e | - | - | - |
| 76% (percent, verification section 4.1) | - | - | - |
| 11% (percent, verification section 4.1) | - | - | - |
| 25% (percent, verification section 4.1) | - | - | - |
| AT&T, 2023, Scope 2 location | - | corpus/reference/company-data-cards.md:212 | corpus/reference/company-data-cards.md:220 |
| AT&T, 2023, Scope 3 | - | corpus/reference/company-data-cards.md:212 | corpus/reference/company-data-cards.md:224 |
| AT&T, 2024, Scope 2 location | - | corpus/reference/company-data-cards.md:213 | corpus/reference/company-data-cards.md:220 |
| AT&T, 2024, Scope 3 | - | corpus/reference/company-data-cards.md:213 | corpus/reference/company-data-cards.md:224 |
| AT&T, 2025, Category 1 share | - | corpus/reference/company-data-cards.md:313 | corpus/reference/company-data-cards.md:222 |
| AT&T, 2025, Category 1+2 share | - | corpus/reference/company-data-cards.md:313 | corpus/reference/company-data-cards.md:222 |
| AT&T, 2025, Category 15 share | - | corpus/reference/company-data-cards.md:313 | corpus/reference/company-data-cards.md:222 |
| AT&T, 2025, Category 2 share | - | corpus/reference/company-data-cards.md:313 | corpus/reference/company-data-cards.md:222 |
| AT&T, 2025, Scope 2 location | - | corpus/reference/company-data-cards.md:214 | corpus/reference/company-data-cards.md:220 |
| AT&T, 2025, Scope 3 share | - | corpus/reference/company-data-cards.md:214; corpus/reference/company-data-cards.md:313; corpus/reference/company-data-cards.md:46 | corpus/reference/company-data-cards.md:222 |
| BT Group, FY25, Scope 3 share | - | corpus/reference/company-data-cards.md:176; corpus/reference/company-data-cards.md:311; corpus/reference/company-data-cards.md:44 | corpus/reference/company-data-cards.md:182; corpus/reference/company-data-cards.md:184 |
| BT Group, FY25, Scope 3 share (market-based, derived) | - | corpus/reference/company-data-cards.md:311 | corpus/reference/company-data-cards.md:184 |
| Cellnex, 2025, Category 1 share | - | corpus/reference/company-data-cards.md:316 | corpus/reference/company-data-cards.md:278 |
| Cellnex, 2025, Category 1+2 share | - | corpus/reference/company-data-cards.md:316 | corpus/reference/company-data-cards.md:278 |
| Cellnex, 2025, Category 15 share | - | corpus/reference/company-data-cards.md:316 | corpus/reference/company-data-cards.md:278 |
| Cellnex, 2025, Category 2 share | - | corpus/reference/company-data-cards.md:316 | corpus/reference/company-data-cards.md:278 |
| Cellnex, 2025, Scope 2 location | - | corpus/reference/company-data-cards.md:268 | corpus/reference/company-data-cards.md:272 |
| Cellnex, 2025, Scope 3 share | - | corpus/reference/company-data-cards.md:268; corpus/reference/company-data-cards.md:316; corpus/reference/company-data-cards.md:49 | corpus/reference/company-data-cards.md:278 |
| Deutsche Telekom, 2025, Category 1 share | - | corpus/reference/company-data-cards.md:307 | corpus/reference/company-data-cards.md:112 |
| Deutsche Telekom, 2025, Category 1+2 share | - | corpus/reference/company-data-cards.md:307 | corpus/reference/company-data-cards.md:112 |
| Deutsche Telekom, 2025, Category 15 share | - | corpus/reference/company-data-cards.md:307 | corpus/reference/company-data-cards.md:112 |
| Deutsche Telekom, 2025, Category 2 share | - | corpus/reference/company-data-cards.md:307 | corpus/reference/company-data-cards.md:112 |
| Deutsche Telekom, 2025, Scope 3 share | - | corpus/reference/company-data-cards.md:104; corpus/reference/company-data-cards.md:307; corpus/reference/company-data-cards.md:40 | corpus/reference/company-data-cards.md:112 |
| Equinix, 2023, Scope 2 location | - | corpus/reference/company-data-cards.md:286 | corpus/reference/company-data-cards.md:294 |
| Equinix, 2024, Scope 2 location | - | corpus/reference/company-data-cards.md:287 | corpus/reference/company-data-cards.md:294 |
| Equinix, 2025, Scope 2 location | - | corpus/reference/company-data-cards.md:288 | corpus/reference/company-data-cards.md:294 |
| Equinix, 2025, Scope 3 share | - | corpus/reference/company-data-cards.md:288; corpus/reference/company-data-cards.md:317; corpus/reference/company-data-cards.md:50 | corpus/reference/company-data-cards.md:296 |
| Orange, 2023, Scope 2 location | - | corpus/reference/company-data-cards.md:156 | corpus/reference/company-data-cards.md:164 |
| Orange, 2024, Scope 2 location | - | corpus/reference/company-data-cards.md:157 | corpus/reference/company-data-cards.md:164 |
| Orange, 2025, Category 1 share | - | corpus/reference/company-data-cards.md:310 | corpus/reference/company-data-cards.md:166 |
| Orange, 2025, Category 1+2 share | - | corpus/reference/company-data-cards.md:310 | corpus/reference/company-data-cards.md:166 |
| Orange, 2025, Category 2 share | - | corpus/reference/company-data-cards.md:310 | corpus/reference/company-data-cards.md:166 |
| Orange, 2025, Scope 2 location | - | corpus/reference/company-data-cards.md:158 | corpus/reference/company-data-cards.md:164 |
| Orange, 2025, Scope 3 share | - | corpus/reference/company-data-cards.md:158; corpus/reference/company-data-cards.md:310; corpus/reference/company-data-cards.md:43 | corpus/reference/company-data-cards.md:166 |
| T-Mobile US, 2025, Category 1 share | - | corpus/reference/company-data-cards.md:315 | corpus/reference/company-data-cards.md:258 |
| T-Mobile US, 2025, Category 1+2 share | - | corpus/reference/company-data-cards.md:315 | corpus/reference/company-data-cards.md:258 |
| T-Mobile US, 2025, Category 15 share | - | corpus/reference/company-data-cards.md:315 | corpus/reference/company-data-cards.md:258 |
| T-Mobile US, 2025, Category 2 share | - | corpus/reference/company-data-cards.md:315 | corpus/reference/company-data-cards.md:258 |
| T-Mobile US, 2025, Scope 3 share | - | corpus/reference/company-data-cards.md:250; corpus/reference/company-data-cards.md:315; corpus/reference/company-data-cards.md:48 | corpus/reference/company-data-cards.md:258 |
| TIM, 2023, Scope 2 location | - | corpus/reference/company-data-cards.md:194 | corpus/reference/company-data-cards.md:202 |
| TIM, 2024, Scope 2 location | - | corpus/reference/company-data-cards.md:195 | corpus/reference/company-data-cards.md:202 |
| TIM, 2025, Category 1 share | - | corpus/reference/company-data-cards.md:312 | corpus/reference/company-data-cards.md:204 |
| TIM, 2025, Category 1+2 share | - | corpus/reference/company-data-cards.md:312 | corpus/reference/company-data-cards.md:204 |
| TIM, 2025, Category 15 share | - | corpus/reference/company-data-cards.md:312 | corpus/reference/company-data-cards.md:204 |
| TIM, 2025, Category 2 share | - | corpus/reference/company-data-cards.md:312 | corpus/reference/company-data-cards.md:204 |
| TIM, 2025, Scope 2 location | - | corpus/reference/company-data-cards.md:196 | corpus/reference/company-data-cards.md:202 |
| TIM, 2025, Scope 3 share | - | corpus/reference/company-data-cards.md:196; corpus/reference/company-data-cards.md:312; corpus/reference/company-data-cards.md:45 | corpus/reference/company-data-cards.md:204 |
| Telefónica, 2025, Category 1 share | - | corpus/reference/company-data-cards.md:309 | corpus/reference/company-data-cards.md:148 |
| Telefónica, 2025, Category 1+2 share | - | corpus/reference/company-data-cards.md:309 | corpus/reference/company-data-cards.md:148 |
| Telefónica, 2025, Category 15 share | - | corpus/reference/company-data-cards.md:309 | corpus/reference/company-data-cards.md:148 |
| Telefónica, 2025, Category 2 share | - | corpus/reference/company-data-cards.md:309 | corpus/reference/company-data-cards.md:148 |
| Telefónica, 2025, Scope 3 share | - | corpus/reference/company-data-cards.md:140; corpus/reference/company-data-cards.md:309; corpus/reference/company-data-cards.md:42 | corpus/reference/company-data-cards.md:148 |
| Verizon, 2023, Scope 1+2 (market) | - | corpus/reference/company-data-cards.md:230 | corpus/reference/company-data-cards.md:242 |
| Verizon, 2023, Scope 2 location | - | corpus/reference/company-data-cards.md:230 | corpus/reference/company-data-cards.md:238 |
| Verizon, 2024, Scope 2 location | - | corpus/reference/company-data-cards.md:231 | corpus/reference/company-data-cards.md:238 |
| Verizon, 2025, Category 1 share | - | corpus/reference/company-data-cards.md:314 | corpus/reference/company-data-cards.md:240 |
| Verizon, 2025, Category 1+2 share | - | corpus/reference/company-data-cards.md:314 | corpus/reference/company-data-cards.md:240 |
| Verizon, 2025, Category 2 share | - | corpus/reference/company-data-cards.md:314 | corpus/reference/company-data-cards.md:240 |
| Verizon, 2025, Scope 1+2 (market) | - | corpus/reference/company-data-cards.md:232 | corpus/reference/company-data-cards.md:242 |
| Verizon, 2025, Scope 2 location | - | corpus/reference/company-data-cards.md:232 | corpus/reference/company-data-cards.md:238 |
| Verizon, 2025, Scope 3 share | - | corpus/reference/company-data-cards.md:232; corpus/reference/company-data-cards.md:314; corpus/reference/company-data-cards.md:47 | corpus/reference/company-data-cards.md:240 |
| Vodafone, FY25, Category 15 share | - | corpus/reference/company-data-cards.md:308 | corpus/reference/company-data-cards.md:130 |
| Vodafone, FY25, Scope 3 share | - | corpus/reference/company-data-cards.md:122; corpus/reference/company-data-cards.md:308; corpus/reference/company-data-cards.md:41 | corpus/reference/company-data-cards.md:130 |
| Telenor Scope 3 total 1 097 573 (s3-01) | s3-01 | docs/research/operators-scope3-2025.md:7 | - |
| Telia Scope 3 total 579 277 (s3-02) | s3-02 | docs/research/operators-scope3-2025.md:8 | - |
| Tele2 Scope 3 total 240 827 (s3-03) | s3-03 | docs/research/operators-scope3-2025.md:10 | - |
| Chunghwa Scope 3 total 1 706 690 (s3-05) | s3-05 | docs/research/operators-scope3-2025.md:11 | - |
| 1.162 mtco2e | - | corpus/reference/company-data-cards.md:47 | corpus/reference/company-data-cards.md:242 |
| 115 mtco2e | - | corpus/reference/verification.md:105; corpus/reference/verification.md:249 | corpus/reference/company-data-cards.md:302; corpus/reference/company-data-cards.md:32 |
| 16 mtco2e | - | corpus/reference/verification.md:129; corpus/reference/verification.md:252 | corpus/13-renewables-self-generation.md:82 |
| 29.5 mtco2e | - | corpus/reference/verification.md:184; corpus/reference/verification.md:254 | corpus/00-telecom-value-chain.md:68 |
| 3.835 mtco2e | - | corpus/reference/company-data-cards.md:46 | corpus/reference/company-data-cards.md:222 |
| 310 mtco2e | - | corpus/reference/verification.md:107; corpus/reference/verification.md:249 | corpus/reference/company-data-cards.md:302; corpus/reference/company-data-cards.md:32 |
| 7.832 mtco2e | - | corpus/reference/company-data-cards.md:46; corpus/reference/company-data-cards.md:64 | corpus/reference/company-data-cards.md:224 |

## Unit unknown quantities

Each quantity below was searched in the surrounding corpus text for its unit word on the line that prints the value. No unit word stands next to the value, so the scan cannot join value and unit; nothing was inferred from the table around it. The full sentence or line that carries the value is printed verbatim beside each quantity.

| Quantity | Ledger row(s) | Lines checked | Full line carrying the value |
|---|---|---|---|
| 1097573 tco2e | s3-01 | docs/research/operators-scope3-2025.md:7 | \| **Telenor** \| 2025 \| 1 097 573 [telenor-2025, p. 94] [telenor-2025, p. 95] \| 10 \| Spend‑based (categories 1–2), average‑data (category 3), supplier‑specific where available \| Categories 5, 9–14 deemed immaterial; category 8 not reported; boundary excludes financial activities \| |
| 13161463 tco2e | vz-07 | corpus/reference/company-data-cards.md:232 | \| 2025 \| 11,999,234 \| 1,162,229 \| 3,335,994 \| 13,161,463 (D) \| 91.17% \| [VERIZON-2025, p. 1] \| |
| 1706690.1409 tco2e | s3-05 | docs/research/operators-scope3-2025.md:11 | \| **Chunghwa** \| 2025 \| 1 787 620 (Tracenable; not printed in the source document; checked [chunghwa-2025, p. 30] [chunghwa-2025, p. 32]) / 1 706 690 (GHG portal) [chunghwa-2025, p. 30] [chunghwa-2025, p. 32] \| 13 \| Mix: supplier‑specific (cat 1–2), average‑data/EEIO (cat 3–5), reported data (cat 6–9) \| Categories 10–15 partially reported; upstream leased assets (cat 8) included; boundary covers consolidated group and subsidiaries \| |
| 240827 tco2e | s3-03 | docs/research/operators-scope3-2025.md:10 | \| **Tele2** \| 2025 \| 240 827 [tele2-2025, p. 74] \| 9 \| Spend‑based (cat 1), supplier‑specific (cat 2), average‑data (cat 3–7) \| Remaining categories 8–15 assessed as not material and not reported (`not reported`); boundary aligned with GHG Protocol but materiality threshold applied \| |
| 5392175 tco2e | s3-04 | no corpus line prints this value | ledger row(s) s3-04 (value in the ledger JSON, no corpus line) |
| 579277 tco2e | s3-02 | docs/research/operators-scope3-2025.md:8 | \| **Telia** \| 2025 \| 579 277 [telia-ar-2025, p. 86] \| 12 \| Mix: supplier‑specific (cat 1–2), average‑data (cat 3–5), estimated (cat 6–7) \| Cat 8 not reported per annual report; divestment of TV & Media ops affects boundary; some categories restano vuote (`not reported`) \| |

## Not comparable quantities

| Quantity | Reason | Places |
|---|---|---|
| 0.03682 kgco2e per kwh [c3-01, cr-12, ef-07, vr-10] | occurs only in prose; no table occurrence to compare | corpus/04-emission-factors.md:56 (prose); corpus/07-cat3-fuel-energy-related.md:55 (prose); corpus/reference/verification.md:212 (prose) |
| 0.5 mwh per site [cr-61] | unit found by the shared-clause rule (corpus/20-calculation-recipes.md:134); prose occurrence only, no table occurrence to compare | corpus/20-calculation-recipes.md:134 (prose) |
| 0.61101 kgco2e per litre [c3-03, cr-11, ef-08, vr-11] | occurs only in prose; no table occurrence to compare | corpus/04-emission-factors.md:56 (prose); corpus/07-cat3-fuel-energy-related.md:55 (prose); corpus/20-calculation-recipes.md:53 (prose); corpus/reference/verification.md:212 (prose) |
| 1.9 mwh per site [cr-60] | unit found by the shared-clause rule (corpus/20-calculation-recipes.md:134); prose occurrence only, no table occurrence to compare | corpus/20-calculation-recipes.md:134 (prose) |
| 10141734 tco2e [dt-01] | occurs only in prose; no table occurrence to compare | corpus/reference/company-data-cards.md:110 (prose) |
| 102 mwh [cr-83] | occurs only in prose; no table occurrence to compare | corpus/20-calculation-recipes.md:134 (prose) |
| 11 mwh per site [cr-58] | occurs only in prose; no table occurrence to compare | corpus/20-calculation-recipes.md:134 (prose) |
| 113801 sites [cr-64] | unit found in the surrounding text (corpus/20-calculation-recipes.md:134) but still unjoined: the value is joined to no table cell and no clause gives it a plain unit (scanner limit) | - |
| 12.5 mwh [cr-82] | occurs only in prose; no table occurrence to compare | corpus/20-calculation-recipes.md:134 (prose) |
| 1421442 mwh [cr-63] | occurs only in prose; no table occurrence to compare | corpus/20-calculation-recipes.md:134 (prose) |
| 1623917 tco2e [eq-15] | occurs only in prose; no table occurrence to compare | corpus/reference/company-data-cards.md:294 (prose) |
| 17830 tco2e [tef-06] | occurs only in prose; no table occurrence to compare | corpus/reference/company-data-cards.md:150 (prose) |
| 18189022 tco2e [vz-04] | occurs only in prose; no table occurrence to compare | corpus/reference/company-data-cards.md:238 (prose) |
| 1862225 tco2e [bt-02] | occurs only in prose; no table occurrence to compare | corpus/reference/company-data-cards.md:184 (prose); corpus/reference/company-data-cards.md:329 (prose) |
| 1888096 tco2e [eq-16] | occurs only in prose; no table occurrence to compare | corpus/reference/company-data-cards.md:294 (prose) |
| 2 mwh per site [cr-59] | unit found by the shared-clause rule (corpus/20-calculation-recipes.md:134); prose occurrence only, no table occurrence to compare | corpus/20-calculation-recipes.md:134 (prose) |
| 2005643 tco2e [tef-05] | occurs only in prose; no table occurrence to compare | corpus/reference/company-data-cards.md:150 (prose) |
| 2025399.85 tco2e [tim-01] | occurs only in prose; no table occurrence to compare | corpus/reference/company-data-cards.md:202 (prose) |
| 207907 tco2e [bt-05] | occurs only in prose; no table occurrence to compare | corpus/reference/company-data-cards.md:184 (prose) |
| 2170925.37 tco2e [tim-02] | occurs only in prose; no table occurrence to compare | corpus/reference/company-data-cards.md:202 (prose) |
| 220544 tco2e [bt-06] | occurs only in prose; no table occurrence to compare | corpus/reference/company-data-cards.md:184 (prose) |
| 225138 tco2e [bt-03] | occurs only in prose; no table occurrence to compare | corpus/reference/company-data-cards.md:184 (prose); corpus/reference/company-data-cards.md:329 (prose) |
| 234018 tco2e [eq-14] | occurs only in prose; no table occurrence to compare | corpus/reference/company-data-cards.md:294 (prose) |
| 2691172 tco2e [bt-07] | occurs only in prose; no table occurrence to compare | corpus/reference/company-data-cards.md:186 (prose) |
| 2817939 tco2e [tef-07] | occurs only in prose; no table occurrence to compare | corpus/reference/company-data-cards.md:150 (prose) |
| 2947371 tco2e [tef-08] | occurs only in prose; no table occurrence to compare | corpus/reference/company-data-cards.md:150 (prose) |
| 297577.28 tco2e [cx-04] | occurs only in prose; no table occurrence to compare | corpus/reference/company-data-cards.md:274 (prose); corpus/reference/company-data-cards.md:276 (prose) |
| 30161 tco2e [eq-13] | occurs only in prose; no table occurrence to compare | corpus/reference/company-data-cards.md:294 (prose) |
| 3345937 tco2e [bt-09] | occurs only in prose; no table occurrence to compare | corpus/reference/company-data-cards.md:186 (prose) |
| 3426268 mwh [cr-69] | occurs only in prose; no table occurrence to compare | corpus/20-calculation-recipes.md:134 (prose) |
| 35060 tco2e [tef-04] | occurs only in prose; no table occurrence to compare | corpus/reference/company-data-cards.md:150 (prose) |
| 37590 towers [cr-67] | unit found in the surrounding text (corpus/20-calculation-recipes.md:134) but still unjoined: the value is joined to no table cell and no clause gives it a plain unit (scanner limit) | - |
| 3833903 mwh [cr-66] | occurs only in prose; no table occurrence to compare | corpus/20-calculation-recipes.md:134 (prose) |
| 414708.87 tco2e [cx-03] | occurs only in prose; no table occurrence to compare | corpus/reference/company-data-cards.md:274 (prose) |
| 53.1 mwh per site [cr-62] | unit found by the shared-clause rule (corpus/20-calculation-recipes.md:134); prose occurrence only, no table occurrence to compare | corpus/20-calculation-recipes.md:134 (prose) |
| 59111 tco2e [bt-01] | occurs only in prose; no table occurrence to compare | corpus/reference/company-data-cards.md:182 (prose) |
| 654765 tco2e [bt-08] | occurs only in prose; no table occurrence to compare | corpus/reference/company-data-cards.md:186 (prose) |
| 7831938 tco2e [att-04] | occurs only in prose; no table occurrence to compare | corpus/reference/company-data-cards.md:224 (prose) |
| 115 mtco2e | the verification restatement has no prose occurrence with this value and unit in the referenced chapter | - |
| 310 mtco2e | the verification restatement has no prose occurrence with this value and unit in the referenced chapter | - |
| 37% (percent, verification section 4.1) | the verification restatement has no prose occurrence with this value and unit in the referenced chapter | - |
| 15% (percent, verification section 4.1) | the verification restatement has no prose occurrence with this value and unit in the referenced chapter | - |
| 4% (percent, verification section 4.1) | the verification restatement has no prose occurrence with this value and unit in the referenced chapter | - |
| 1.4% (percent, verification section 4.1) | the verification restatement has no prose occurrence with this value and unit in the referenced chapter | - |
| 33% (percent, verification section 4.1) | the verification restatement has no prose occurrence with this value and unit in the referenced chapter | - |
| 45% (percent, verification section 4.1) | the verification restatement has no prose occurrence with this value and unit in the referenced chapter | - |
| 7% (percent, verification section 4.1) | the verification restatement has no prose occurrence with this value and unit in the referenced chapter | - |
| AT&T, 2025, Scope 3 | the occurrences carry different tags (inventory, sum of category lines); the card prose states the perimeter, vintage or derivation difference, so the values are not the same quantity | corpus/reference/company-data-cards.md:214 (table-three-year, inventory); corpus/reference/company-data-cards.md:224 (prose, inventory); corpus/reference/company-data-cards.md:224 (prose, sum of category lines); corpus/reference/company-data-cards.md:313 (table-gsma, inventory); corpus/reference/company-data-cards.md:46 (table-summary, inventory); corpus/reference/company-data-cards.md:64 (table-target, inventory) |
| BT Group, FY25, Scope 1+2 (location) | the occurrences carry different tags (BT-AR-2026 restatement, inventory); the card prose states the perimeter, vintage or derivation difference, so the values are not the same quantity | corpus/reference/company-data-cards.md:176 (table-three-year, inventory); corpus/reference/company-data-cards.md:186 (prose, BT-AR-2026 restatement) |
| BT Group, FY25, Scope 3 | the occurrences carry different tags (BT-AR-2026 restatement, inventory); the card prose states the perimeter, vintage or derivation difference, so the values are not the same quantity | corpus/reference/company-data-cards.md:176 (table-three-year, inventory); corpus/reference/company-data-cards.md:186 (prose, BT-AR-2026 restatement); corpus/reference/company-data-cards.md:311 (table-gsma, inventory); corpus/reference/company-data-cards.md:44 (table-summary, inventory); corpus/reference/company-data-cards.md:62 (table-target, inventory) |
| BT Group, FY25, Total | the occurrences carry different tags (BT-AR-2026 restatement, inventory); the card prose states the perimeter, vintage or derivation difference, so the values are not the same quantity | corpus/reference/company-data-cards.md:176 (table-three-year, inventory); corpus/reference/company-data-cards.md:186 (prose, BT-AR-2026 restatement) |
| Equinix, 2025, Scope 3 | the occurrences carry different tags (inventory, inventory (report, tonne precision)); the card prose states the perimeter, vintage or derivation difference, so the values are not the same quantity | corpus/reference/company-data-cards.md:288 (table-three-year, inventory); corpus/reference/company-data-cards.md:294 (prose, inventory (report, tonne precision)); corpus/reference/company-data-cards.md:317 (table-gsma, inventory); corpus/reference/company-data-cards.md:50 (table-summary, inventory); corpus/reference/company-data-cards.md:68 (table-target, inventory) |
| Equinix, 2025, Total | the occurrences carry different tags (inventory, inventory (report, tonne precision)); the card prose states the perimeter, vintage or derivation difference, so the values are not the same quantity | corpus/reference/company-data-cards.md:288 (table-three-year, inventory); corpus/reference/company-data-cards.md:294 (prose, inventory (report, tonne precision)) |
| TIM, 2025, Scope 3 | the occurrences carry different tags (inventory, plan); the card prose states the perimeter, vintage or derivation difference, so the values are not the same quantity | corpus/reference/company-data-cards.md:196 (table-three-year, inventory); corpus/reference/company-data-cards.md:312 (table-gsma, inventory); corpus/reference/company-data-cards.md:45 (table-summary, inventory); corpus/reference/company-data-cards.md:63 (table-target, plan) |
| TIM, 2025, Total | the occurrences carry different tags (inventory, plan); the card prose states the perimeter, vintage or derivation difference, so the values are not the same quantity | corpus/reference/company-data-cards.md:196 (table-three-year, inventory); corpus/reference/company-data-cards.md:63 (table-target, plan) |
| Telefónica, 2025, Scope 3 | the occurrences carry different tags (including categories 5, 12 and 14, inventory); the card prose states the perimeter, vintage or derivation difference, so the values are not the same quantity | corpus/reference/company-data-cards.md:140 (table-three-year, inventory); corpus/reference/company-data-cards.md:150 (prose, including categories 5, 12 and 14); corpus/reference/company-data-cards.md:309 (table-gsma, inventory); corpus/reference/company-data-cards.md:42 (table-summary, inventory); corpus/reference/company-data-cards.md:60 (table-target, inventory) |
| KDDI Scope 3 total 5 060 794 (s3-04) [s3-04] | the cell prints a consolidated total (and a group total the audit already records as not printed in the source); ledger row s3-04 is the non-consolidated total, so the perimeter labels differ | docs/research/operators-scope3-2025.md:9 |
| KDDI Scope 3 total 10 370 447 (s3-04) [s3-04] | the cell prints a consolidated total (and a group total the audit already records as not printed in the source); ledger row s3-04 is the non-consolidated total, so the perimeter labels differ | docs/research/operators-scope3-2025.md:9 |
| Chunghwa Scope 3 total 1 787 620 (s3-05) [s3-05] | the audit (docs/reports/research-source-audit.md) already records this total as not printed in the source document; no ledger row anchors it | docs/research/operators-scope3-2025.md:11 |
| 0.005 mtco2e | table only, and no ledger row anchors it | corpus/reference/company-data-cards.md:49 (table) |
| 0.032 mtco2e | table only, and no ledger row anchors it; anchored by row tim-05 under Rule A (scale anchor), still not comparable | corpus/reference/company-data-cards.md:45 (table) |
| 0.094 mtco2e | table only, and no ledger row anchors it; anchored in the source text (TMOBILE-2025, p. 3: 94,243 tCO2e, Scope 1 emissions, 2025 column), still not comparable | corpus/reference/company-data-cards.md:48 (table) |
| 0.129 mtco2e | table only, and no ledger row anchors it; anchored in the source text (TELEFONICA-AR-2025, p. 104: 129,432 tCO2e, Scopes 1+2 (market-based method), 2025 column), still not comparable | corpus/reference/company-data-cards.md:42 (table) |
| 0.24 mtco2e | table only, and no ledger row anchors it; anchored in the source text (DT-AR-2025, p. 133: 240,165 tCO2e, Scope 1 and 2 (market-based), 2025), still not comparable | corpus/reference/company-data-cards.md:40 (table) |
| 0.264 mtco2e | table only, and no ledger row anchors it; anchored by row eq-09 under Rule A (scale anchor), still not comparable | corpus/reference/company-data-cards.md:50 (table) |
| 0.27 mtco2e | table only, and no ledger row anchors it; anchored in the source text (VODAFONE-AR-2025, p. 41: 0.27 million tonnes CO2e, Total Scope 1 and Scope 2 (market-based), continuing operations, FY25; also p.12 summary table), still not comparable | corpus/reference/company-data-cards.md:122 (table); corpus/reference/company-data-cards.md:41 (table) |
| 0.603 mtco2e | table only, and no ledger row anchors it; anchored in the source text (CELLNEX-2025, p. 101: 603,073 tCO2e, Total Gross indirect (Scope 3) GHG emissions, 2025 column), still not comparable | corpus/reference/company-data-cards.md:49 (table); corpus/reference/company-data-cards.md:67 (table) |
| 0.65 mtco2e | table only, and no ledger row anchors it; anchored in the source text (BT-AR-2025, p. 73: 649,572 tCO2e, SBTi Scope 1 & 2 worldwide (location-based), FY25 column, p.73 (printed p.71)), still not comparable | corpus/reference/company-data-cards.md:44 (table) |
| 0.852 mtco2e | table only, and no ledger row anchors it; anchored in the source text (ORANGE-URD-2025, p. 381: 851,608 tons CO2eq, GHG emissions from scopes 1 and 2 (market based), 2025 (PDF page 383, printed p.381)), still not comparable | corpus/reference/company-data-cards.md:43 (table) |
| 1.624 mtco2e | table only, and no ledger row anchors it; anchored by row eq-15 under Rule A (scale anchor), still not comparable | corpus/reference/company-data-cards.md:50 (table); corpus/reference/company-data-cards.md:68 (table) |
| 1.95 mtco2e | prose only, and no ledger row anchors it; anchored in the source text (VODAFONE-AR-2025, p. 58: 1.95 million tonnes CO2e, Total Scope 2 location-based, Group total column), still not comparable | corpus/reference/company-data-cards.md:126 (prose) |
| 11.005 mtco2e | prose only, and no ledger row anchors it; anchored in the source text (AT&T corporate-responsibility KPI table, p. 1: 11,004,731 MT CO2e, Scope 3 GHG emissions, 2023 column (11.005 MtCO2e at card precision)), still not comparable | corpus/reference/company-data-cards.md:224 (prose) |
| 11.999 mtco2e | table only, and no ledger row anchors it; anchored by row vz-05 under Rule A (scale anchor), still not comparable | corpus/reference/company-data-cards.md:47 (table); corpus/reference/company-data-cards.md:65 (table) |
| 2.07 mtco2e | prose only, and no ledger row anchors it; anchored in the source text (VODAFONE-AR-2025, p. 58: 2.07 million tonnes CO2e, Total Scope 2 location-based, Vodafone column), still not comparable | corpus/reference/company-data-cards.md:126 (prose) |
| 2.17 mtco2e | prose only, and no ledger row anchors it; anchored in the source text (VODAFONE-AR-2025, p. 41: 2.17 million tonnes CO2e, Scope 1 and Scope 2 (location-based), from continuing operations, FY25), still not comparable | corpus/reference/company-data-cards.md:126 (prose) |
| 2.193 mtco2e | table only, and no ledger row anchors it | corpus/reference/company-data-cards.md:63 (table) |
| 2.202 mtco2e | table only, and no ledger row anchors it; anchored in the source text (TIM-AR-2025, p. 188: 2,202,376.07 tCO2eq, Gross Scope 3 GHG emissions, 2025 column), still not comparable | corpus/reference/company-data-cards.md:45 (table) |
| 2.224 mtco2e | table only, and no ledger row anchors it; anchored in the source text (TIM-CTP-2026, p. 16: 2.223,5 ktCO2e, FY25 total, chart p.16 (2.224 MtCO2e at card precision); PDF page 20), still not comparable | corpus/reference/company-data-cards.md:63 (table) |
| 2.465 mtco2e | prose only, and no ledger row anchors it; anchored in the source text (VERIZON-2024, p. 18: 2,464,848 tCO2e, Scope 1+2, 2023), still not comparable | corpus/reference/company-data-cards.md:242 (prose) |
| 2.8 mtco2e | table only, and no ledger row anchors it; anchored in the source text (TELEFONICA-AR-2025, p. 104: 2,800,109 tCO2e, Scope 3 significant categories, 2025 column), still not comparable | corpus/reference/company-data-cards.md:42 (table); corpus/reference/company-data-cards.md:60 (table) |
| 2.854 mtco2e | table only, and no ledger row anchors it; anchored in the source text (BT-AR-2025, p. 73: 2,853,536 tCO2e, Scope 3 emissions, FY25 column, p.73 (printed p.71)), still not comparable | corpus/reference/company-data-cards.md:44 (table); corpus/reference/company-data-cards.md:62 (table) |
| 2223.5 ktco2e | prose only, and no ledger row anchors it; anchored in the source text (TIM-CTP-2026, p. 16: 2.223,5 ktCO2eq, FY25 total bar, chart p.16 (printed in Italian decimal-comma form)), still not comparable | corpus/reference/company-data-cards.md:72 (prose) |
| 2302.8 ktco2e | prose only, and no ledger row anchors it; anchored in the source text (TIM-CTP-2026, p. 16: 2.302,8 ktCO2eq, FY24 baseline total bar, chart p.16 (printed in Italian decimal-comma form)), still not comparable | corpus/reference/company-data-cards.md:72 (prose) |
| 4.055 mtco2e | table only, and no ledger row anchors it; anchored in the source text (ORANGE-URD-2025, p. 381: 4,054,932 tons CO2eq, scope 3 (market based), 2025 (PDF page 383, printed p.381)), still not comparable | corpus/reference/company-data-cards.md:43 (table); corpus/reference/company-data-cards.md:61 (table) |
| 4.991 mtco2e | table only, and no ledger row anchors it; anchored in the source text (TMOBILE-2025, p. 3: 4,991,221 tCO2e, Total Scope 3 emissions, 2025 column), still not comparable | corpus/reference/company-data-cards.md:48 (table); corpus/reference/company-data-cards.md:66 (table) |
| 8.507 mtco2e | table only, and no ledger row anchors it; anchored in the source text (DT-AR-2025, p. 133: 8,507,234 tCO2e, Scope 3 (total), 2025), still not comparable | corpus/reference/company-data-cards.md:40 (table); corpus/reference/company-data-cards.md:58 (table) |
| 8.54 mtco2e | prose only, and no ledger row anchors it; anchored in the source text (AT&T corporate-responsibility KPI table, p. 1: 8,540,371 MT CO2e, Scope 3 GHG emissions, 2024 column (8.540 MtCO2e at card precision)), still not comparable | corpus/reference/company-data-cards.md:224 (prose) |

## Limits of this check

- Token quantities without a ledger row are listed as not comparable (unanchored), even when a table and a prose occurrence share the value: identity is established only by a summary row, a Doc cross-reference, or a labelled company cell.
- Company prose that restates a table value in words (for example a share repeated in the closing bullets of the company file) is not scanned; the check compares the card tables with the card paragraphs.
- A diverging entry here is a defect to settle with a source, not a value to edit: corrections belong with the ledger row that anchors the quantity.


## Structured-ledger vs prose census (2026-12-22)

Read-only census at base `main` `df68ed7b7d89b76051f30eebfae26c8eb9faef9f`: every numeric value in the 18 structured quantity files under `docs/numbers/` was listed with its record id, field, unit, year and source reference, then paired with prose sentences in `corpus/**/*.md` (29 files, including `corpus/reference/`) only where entity, metric, scope/category and year match. No corpus sentence, citation, key, figure or data value was changed; every proposal below is marked not applied.

### Census summary

| Item | Count |
|---|---:|
| Structured quantity files in scope | 18 |
| Files with at least one numeric value | 11 |
| Empty quantity files (no rows) | 7 |
| Numeric records across the 18 files | 136 |
| Records with at least one verified prose pair | 127 |
| Records with no prose restatement | 9 |
| Pairs checked (record x distinct prose line) | 166 |
| Divergence rows | 5 (0 value differences; 4 unit-field, 3 year/vintage/edition; c12-05 and bib-01 count in both) |
| Near-matches rejected | 18 |

Table side: field `corpus_value` on each ledger row, and field `real.value` on the three substitution candidates in `substitutions.json`; `source_value` and `round` are recorded as evidence context, not as a second table value. Page, cell and pdf references come from the rows and the evidence files beside each ledger; for `sub:cr-58` the evidence id `at-4` is in `docs/numbers/calculation-recipes.evidence.json`, not in the substitutions evidence file. Output rows in the census table below quote the table value verbatim.

### Normalisation and comparison rules

- Thin and non-breaking spaces: all 29 Markdown files under `corpus/` were scanned for U+00A0 NBSP, U+2009 thin space, U+202F narrow NBSP and U+2011 non-breaking hyphen; 0 occurrences. The normalisation is declared and was still applied: those spaces and thousands-grouping spaces are removed or read as group separators before comparison. Decimal separators: a decimal-comma pattern had 0 matches in the corpus today; the rule still reads a comma inside a decimal token as a decimal point and never as a thousands separator. Comma thousands separators are removed.
- Units are aligned before comparison: `kgCO2eq` = `kgCO2e`; `kgCO2e/kWh` = `kgCO2e per kWh`; `kgCO2e/L` = `kgCO2e per litre`; `kgCO2e/litre` = per litre; `kWh per kilowatt-hour` = per kWh; `MWh per communications site` = `MWh per site`; mass units are converted at 1 t = 1,000 kg, 1 kt = 1,000 t, 1 Mt = 1,000,000 t. An absolute figure, a percentage, an intensity and a ratio are never compared without aligning the unit dimension.
- Rounding: values are compared at the coarser of the two printed precisions, rounding half-up; a difference that disappears at that precision is not a divergence, and the precision used is stated for every non-default case below and for every pair in the JSON. Fiscal-year labels (FY25, FY25.3) are kept as fiscal labels and are never merged with calendar 2025.

### Divergences

5 rows. None is a table-vs-prose value difference: in every row the numeric value agrees at the stated precision. The divergences are in the stored unit field (cr-82, cr-83, c12-05, bib-01), in the source edition/year attribution (c12-05, bib-01), and in the factor vintage wording (ef-03). Where the files do not settle which side is right, the row says so.

| Record id | Table value and unit | Table file; field | Year | Prose file:line and exact text | Kind of divergence | Value, unit, year, boundary and rounding | Which side is right | Proposal (not applied) |
|---|---|---|---|---|---|---|---|---|
| cr-82 | 12.5 MWh | `docs/numbers/calculation-recipes.json`; `corpus_value` | 2025 (derived from 2025 rows) | `corpus/20-calculation-recipes.md:141` — "Cellnex reports **1,421,442 MWh** of total energy consumption over **113,801 sites**, which is **12.5 MWh per site** by the arithmetic of this document, not a figure the company states `[CELLNEX-2025, pp. 67, 100]`." | unit/boundary: stored `unit` is absolute energy (MWh) while prose states intensity (MWh per site) | Value: Value agrees: 12.5 = 1,421,442 / 113,801 = 12.490593... rounded to 1 decimal (round field 1). Unit: Table `unit` field is `MWh`; prose and the row's own corpus_text/formula say per site. The two sides are different units (absolute vs intensity) until the denominator is added. Year/boundary: Year 2025 and boundary Cellnex total energy over 113,801 sites match prose and rows cr-63/cr-64. Rounding: Compared at 1 decimal place (MWh per site): 12.490593... -> 12.5; equal at that precision; no value divergence. | The prose, row corpus_text (`**12.5 MWh per site**`) and formula ({cr-63} / {cr-64}) all state a per-site intensity; the stored `unit` field is the incomplete side. No value side is in dispute. | Not applied: change docs/numbers/calculation-recipes.json row cr-82 field `unit` from `MWh` to `MWh per site`. Value and prose unchanged. |
| cr-83 | 102.0 MWh | `docs/numbers/calculation-recipes.json`; `corpus_value` | 2025 (derived from 2025 rows) | `corpus/20-calculation-recipes.md:141` — "IHS Towers reports **3,833,903 MWh** over **37,590 towers**, which is **102.0 MWh per tower** by the same arithmetic, of which **3,426,268 MWh** is diesel burned at the towers `[IHS-2025, p. 3; p. 30]`." | unit/boundary: stored `unit` is absolute energy (MWh) while prose states intensity (MWh per tower) | Value: Value agrees: 102.0 = 3,833,903 / 37,590 = 101.992631... rounded to 1 decimal (round field 1). Unit: Table `unit` field is `MWh`; prose and the row's own corpus_text/formula say per tower. Absolute energy and intensity are different units before alignment. Year/boundary: Year 2025 and boundary IHS Towers total energy over 37,590 towers match prose and rows cr-66/cr-67. Rounding: Compared at 1 decimal place (MWh per tower): 101.992631... -> 102.0; equal at that precision; no value divergence. | The prose, row corpus_text (`**102.0 MWh per tower**`) and formula ({cr-66} / {cr-67}) all state a per-tower intensity; the stored `unit` field is the incomplete side. No value side is in dispute. | Not applied: change docs/numbers/calculation-recipes.json row cr-83 field `unit` from `MWh` to `MWh per tower`. Value and prose unchanged. |
| c12-05 | 0.13 kWh | `docs/numbers/net12.json`; `corpus_value` | 2021 benchmark (prose); ledger card names the 2025 fourth edition | `corpus/12-network-energy-efficiency.md:35` — "A GSMA Intelligence benchmark found 87% of network energy in the RAN and an average of 0.13 kWh per GB transferred in the RAN in 2021." | unit and year/source edition: stored `unit` is kWh (absolute energy) while prose says kWh per GB (intensity); ledger card is the 2025 fourth edition while prose cites GSMAI-EE second edition (February 2023), benchmark year 2021 | Value: 0.13 = prose 0.13 exactly at 2 decimal places; no value divergence. Unit: Table unit `kWh` omits the denominator; prose and row_label (`energy per gigabyte`) say kWh per GB. Unit alignment requires reading the stored unit as an intensity. Year/boundary: Prose gives the benchmark year as 2021 and cites GSMAI-EE (second edition, February 2023) p. 11. The ledger names card gsmai-going-green-4e-2025 (2025 fourth edition, 22 pages, March 2025), page 'cited ... not read', verdict `not verifiable`. The 2025 edition is not held; I cannot check whether it prints the 2021 benchmark. Rounding: Compared at 2 decimal places (0.13 = 0.13); equal; no value divergence. | The value side is not in dispute. The prose citation is supported by a held second-edition 2023 PDF: docs/reports/gsmai-ee-citation-audit.md (2026-12-18) records that p. 11 prints '0.13 kWh per GB ... in 2021'. The ledger names a different 2025 edition that is not held. I cannot tell from the files whether the fourth edition also prints the same 2021 benchmark, so I do not choose between the editions. | Not applied: change docs/numbers/net12.json row c12-05 field `unit` from `kWh` to `kWh per GB`; align card/page to gsmai-going-green-2e-2023 (GSMAI-EE, second edition 2023) p. 11, or record that the 2025 fourth edition is intended and verify it. Value and corpus citation unchanged. |
| bib-01 | 0.13 kWh | `docs/numbers/bib.json`; `corpus_value` | 2021 benchmark (prose); ledger card names the 2025 fourth edition | `corpus/reference/bibliography.md:505` — "The 87% RAN share and 0.13 kWh/GB figure are on p. 11." | unit and year/source edition: stored `unit` is kWh (absolute energy) while prose says 0.13 kWh/GB (intensity); ledger card is the 2025 fourth edition while the bibliography entry is GSMAI-EE second edition, February 2023, benchmark year 2021 | Value: 0.13 = prose 0.13 exactly at 2 decimal places; no value divergence. Unit: Table unit `kWh` omits the denominator; prose says `0.13 kWh/GB` and row_label says `Energy per gigabyte`. Unit alignment requires reading the stored unit as an intensity. Year/boundary: The bibliography entry at line 505 is GSMAI-EE, second edition, February 2023; prose line 35 says the benchmark is for 2021. The ledger names card gsmai-going-green-4e-2025 (2025 fourth edition, 22 pages, March 2025), page 'cited ... not read', verdict `not verifiable`. The 2025 edition is not held; I cannot check whether it prints the 2021 benchmark. Rounding: Compared at 2 decimal places (0.13 = 0.13); equal; no value divergence. | The value side is not in dispute. The bibliography entry is GSMAI-EE second edition (2023), which docs/reports/gsmai-ee-citation-audit.md (2026-12-18) confirms prints the passage on p. 11; the ledger card names a 2025 fourth edition that is not held. I cannot tell from the files whether the fourth edition prints the same benchmark, so I do not choose between the editions. | Not applied: change docs/numbers/bib.json row bib-01 field `unit` from `kWh` to `kWh per GB`; align card/page to gsmai-going-green-2e-2023 (GSMAI-EE, second edition 2023) p. 11, or record that the 2025 fourth edition is intended and verify it. Value and bibliography text unchanged. |
| ef-03 | 0.14396 kgCO2e per kWh | `docs/numbers/emission-factors.json`; `corpus_value` | 2025 historical row printed in the 2026 methodology paper | `corpus/04-emission-factors.md:54` — "The UK 2026 set illustrates the level of detail available: grid electricity generated 0.13096 kgCO2e per kWh; transmission and distribution losses 0.01299 kgCO2e per kWh; the published consumed figure is their sum, 0.14396 kgCO2e per kWh (rounding aside); natural gas 0.18231 kgCO2e per kWh (gross calorific value); diesel (average biofuel blend) 2.58354 kgCO2e per litre; and an average diesel car 0.17265 kgCO2e per vehicle-kilometre." | year/vintage (and stated derivation): row cites the 2025 historical row of the DESNZ 2026 methodology paper (printed consumed total 0.14396), while prose presents 0.14396 as part of the 'UK 2026 set' and calls it the sum of 0.13096 and 0.01299; the 2026 workbook cells sum to 0.14395 at 5 dp (1e-5 rounding difference) | Value: Value agrees exactly: table 0.14396 = prose 0.14396 at 5 decimal places. No value divergence between table row and prose. Unit: Unit agrees: kgCO2e per kWh both sides. Year/boundary: Table page says 'DESNZ 2026 methodology paper, PDF page 35, historical table, 2025 row' (evidence anchor line starts 2025** ... 0.14396); prose says 'The UK 2026 set illustrates ... the published consumed figure is their sum, 0.14396 kgCO2e per kWh (rounding aside)'. Prose line 54 and corpus/reference/verification.md (table rows) call the 0.14396 a printed total, while workbook rows ef-01+ef-02 sum to 0.14395 at printed precision. Rounding: Compared at 5 decimal places: 0.14396 = 0.14396; equal. The component sum 0.13096 + 0.01299 = 0.14395 differs by 0.00001 (1e-5), which the prose brackets as 'rounding aside' and the verification register records openly. | I cannot tell whether 'UK 2026 set' in the prose means the 2026 publication (the methodology paper is the 2026 publication and prints the 2025 historical row) or the 2026 factor year (the workbook carries the 2026 factors, whose cells sum to 0.14395). The printed 0.14396 is the 2025-row total and the table page says so; the prose's attribution is the loose side, but the sentence already says 'rounding aside'. Do not pick a side: clarify the vintage attribution without changing the number. | Not applied: qualify corpus/04-emission-factors.md line 54 (or the row's year/page note) so 0.14396 is identified as the 2025 historical-row printed consumed total in the 2026 methodology paper, while the 2026 workbook cells sum to 0.14395 (rounding aside). Value 0.14396, unit and citations unchanged. |

### Pairs checked

A pair is one structured record matched to one distinct prose line; a record that appears on two prose lines has two pairs. Counts by table file:

| Table file | Values in file | Records paired | Pairs checked | Divergence records | Records without prose pair | Notes |
|---|---:|---:|---:|---:|---:|---|
| `docs/numbers/company-data-cards.json` | 67 | 63 | 69 | 0 | 4 | - |
| `docs/numbers/scope3-totals.json` | 23 | 18 | 26 | 0 | 5 | - |
| `docs/numbers/cat1.json` | 0 | 0 | 0 | 0 | 0 | No rows; no sourced unit-bearing quantities (empty ledger). |
| `docs/numbers/cat2.json` | 0 | 0 | 0 | 0 | 0 | No rows; no sourced unit-bearing quantities (empty ledger). |
| `docs/numbers/cat3.json` | 3 | 3 | 9 | 0 | 0 | - |
| `docs/numbers/cat11.json` | 1 | 1 | 1 | 0 | 0 | - |
| `docs/numbers/emission-factors.json` | 11 | 11 | 19 | 1 | 0 | Divergence rows: ef-03 |
| `docs/numbers/renewables.json` | 1 | 1 | 1 | 0 | 0 | - |
| `docs/numbers/net12.json` | 2 | 2 | 3 | 1 | 0 | Divergence rows: c12-05 |
| `docs/numbers/data-centres.json` | 3 | 3 | 3 | 0 | 0 | - |
| `docs/numbers/dn09.json` | 0 | 0 | 0 | 0 | 0 | No rows; no sourced unit-bearing quantities (empty ledger). |
| `docs/numbers/en21.json` | 0 | 0 | 0 | 0 | 0 | No rows; no sourced unit-bearing quantities (empty ledger). |
| `docs/numbers/es22.json` | 0 | 0 | 0 | 0 | 0 | No rows; no sourced unit-bearing quantities (empty ledger). |
| `docs/numbers/esrs-e1-1.json` | 0 | 0 | 0 | 0 | 0 | No rows; no sourced unit-bearing quantities (empty ledger). |
| `docs/numbers/in11.json` | 0 | 0 | 0 | 0 | 0 | No rows; no sourced unit-bearing quantities (empty ledger). |
| `docs/numbers/calculation-recipes.json` | 21 | 21 | 29 | 2 | 0 | Divergence rows: cr-82, cr-83 |
| `docs/numbers/substitutions.json` | 3 | 3 | 4 | 0 | 0 | - |
| `docs/numbers/bib.json` | 1 | 1 | 2 | 1 | 0 | Divergence rows: bib-01 |
| **Total** | **136** | **127** | **166** | **5** | **9** | 18 files |

Non-default precision and rounding notes (each listed record's pairs were compared as stated):

- `att-04`: Table 7,831,938 tCO2e equals the prose category-line sum 7,831,938 tCO2e exactly at 0 dp; prose says it is one tonne above the reported total 7,831,937 (different metric, not paired).
- `bib-01`: Value 0.13 equals prose 0.13 exactly at 2 dp; unit kWh vs prose kWh/GB and card edition 2025 vs bibliography second edition Feb 2023 (benchmark year 2021) flagged in Divergences.
- `c12-05`: Value 0.13 equals prose 0.13 exactly at 2 dp; unit kWh vs prose kWh per GB and card edition 2025 vs GSMAI-EE second edition 2023 (benchmark year 2021) flagged in Divergences.
- `cr-82`: Table 12.5 is 1,421,442 / 113,801 = 12.490593... rounded to 1 dp (round: 1); prose line 141 prints 12.5 MWh per site by the arithmetic; value agrees at 1 dp. Unit field MWh vs prose MWh per site flagged in Divergences.
- `cr-83`: Table 102.0 is 3,833,903 / 37,590 = 101.992631... rounded to 1 dp (round: 1); prose line 141 prints 102.0 MWh per tower by the same arithmetic; value agrees at 1 dp. Unit field MWh vs prose MWh per tower flagged in Divergences.
- `cx-02`: Prose line 274 prints 346,207 tCO2e and parenthetical 346,206.87 printed; table 346,207 tCO2e is 346,206.87 rounded to 0 dp; agrees at 0 dp.
- `cx-03`: Prose line 274 prints 414,708.87 tCO2e and says the card table rounds it to the nearest tonne (414,709); table row stores 414,708.87 tCO2e; exact at 2 dp and agrees at 0 dp.
- `ef-03`: Value and unit equal at 5 dp (0.14396 kgCO2e per kWh). Prose says the published consumed figure is their sum, 0.14396 (rounding aside); workbook rows ef-01+ef-02 sum to 0.14395 at 5 dp (1e-5 difference). Year/source vintage flagged in Divergences: row page cites the 2025 historical row, prose says UK 2026 set.
- `ef-09`: Table 0.13 kgCO2e per kWh is the 2 dp rounded form of source 0.13096 (round: 2); prose line 78 prints 0.13 kgCO2e/kWh; agrees at 2 dp; full factor 0.13096 is prose line 54 and ef-01.
- `tim-03`: Table 350,081 tCO2e is the prose source value 350,081.45 tCO2e rounded to 0 decimal places (nearest tonne); at 0 dp both are 350,081 tCO2e. Prose line 202 prints both 350,081 and 350,081.45; agrees at 0 dp.
- `tim-04`: Table 302,249 tCO2e is the prose source value 302,249.37 tCO2e rounded to 0 decimal places; at 0 dp both are 302,249 tCO2e. Prose line 202 prints both 302,249 and 302,249.37; agrees at 0 dp.
- `tim-06`: Prose line 202 prints 408,430.773 tCO2e and the rounded 408,431 tCO2e; table 408,430.773 tCO2e is equal at 3 dp and equals 408,431 at 0 dp.
- `tim-07`: Prose prints 408,430,773 kgCO2eq; kgCO2eq is read as kgCO2e (unit spelling synonym) and 408,430,773 kg = 408,430.773 tCO2e; exact at 0 dp kg; unit aligned.
- `tim-08`: Table 408,431 tCO2e is 408,430.773 tCO2e rounded to 0 dp; prose line 202 prints both 408,431 and 408,430.773; agrees at coarser 0 dp.
- `tmus-02`: Table 6,037,157 tCO2e equals the prose printed 2023 total exactly; prose says it is one tonne below the sum of its printed components (table keeps the reported total; the component sum is not a structured row).
- `vz-06`: Prose 1.162 MtCO2e has 3 decimal places in MtCO2e (nearest 1,000 tCO2e); table 1,162,229 tCO2e = 1.162229 MtCO2e, which rounds to 1.162 at 3 dp. Unit aligned tCO2e to MtCO2e; no divergence at that precision.

The JSON file lists all 166 pairs with `prose_file`, `prose_line`, `prose_text_exact`, table value, unit, year, value/unit/year/boundary/rounding checks and result.

### Structured value inventory (136 records)

Every numeric value in the 18 structured quantity files, one row per record: table file, record id, field, value, unit, year and page/source reference from the row and the evidence file beside the ledger. The seven empty files (cat1, cat2, dn09, en21, es22, esrs-e1-1, in11) have no rows. The same list, with evidence file and evidence id fields, is in `table-prose-coherence.json`.

| Table file | Record id | Field | Value | Unit | Year | Source reference |
|---|---|---|---|---|---|---|
| `docs/numbers/company-data-cards.json` | dt-01 | `corpus_value` | 10141734 | tCO2e | 2024 | Deutsche Telekom - Annual Report 2024, p. 135, gross Scopes 1, 2, 3 table, Scope 3 (total) row, 2024 column; document Deutsche Telekom - Annual Report 2024; card dt-ar-2024; PDF p. 135; line 31; evidence dt-135 |
| `docs/numbers/company-data-cards.json` | dt-02 | `corpus_value` | 9733536 | tCO2e | 2024 | Deutsche Telekom - Annual Report 2025, p. 133, gross Scopes 1, 2, 3 table, Scope 3 (total) row, 2024 column; document Deutsche Telekom - Annual Report 2025; card dt-ar-2025; PDF p. 133; line 20; evidence dt-133 |
| `docs/numbers/company-data-cards.json` | dt-03 | `corpus_value` | 3979565 | tCO2e | 2023 | Deutsche Telekom Corporate Responsibility Report 2025, PDF page 5 (printed p. 39), Scope 2 location-based table; document Deutsche Telekom - Annual Report 2024; card telekom-climate-transition-plan-2025; evidence dtcr-5 |
| `docs/numbers/company-data-cards.json` | dt-04 | `corpus_value` | 4002218 | tCO2e | 2024 | Deutsche Telekom AG 2025 CDP Corporate Questionnaire 2025, PDF page 438, question 7.7.1 (reporting year 2024); document Deutsche Telekom - Annual Report 2025; card telekom-cdp-climate-response-2025; evidence dt-438 |
| `docs/numbers/company-data-cards.json` | dt-05 | `corpus_value` | 3736800 | tCO2e | 2025 | Deutsche Telekom Corporate Responsibility Report 2025, PDF page 5 (printed p. 39), Scope 2 location-based table; document Deutsche Telekom - Annual Report 2025; card telekom-climate-transition-plan-2025; evidence dtcr-5 |
| `docs/numbers/company-data-cards.json` | vod-01 | `corpus_value` | 6.61 | MtCO2e | FY25 | Vodafone CDP Climate Change Questionnaire 2025, PDF page 137 (printed page 136), section 5.11.9 engagement text; document Vodafone - Annual Report 2025; card vodafone-cdp-climate-response-2025; line 23; evidence vod-137 |
| `docs/numbers/company-data-cards.json` | tef-01 | `corpus_value` | 1036537 | tCO2e | 2023 | Telefonica - Annual Report 2023, p. 113, GHG emissions table, Scope 2 (location-based method) row, 2023 column; document Telefonica - Annual Report 2023; card telefonica-ar-2023; PDF p. 113; line 33; evidence tef-113 |
| `docs/numbers/company-data-cards.json` | tef-02 | `corpus_value` | 721983 | tCO2e | 2024 | Telefonica CDP Corporate Questionnaire 2026, PDF page 153, question 7.7.1 past year 1 (2024); document Telefonica - Annual Report 2025; card telefonica-cdp-climate-response-2026; evidence tef-153 |
| `docs/numbers/company-data-cards.json` | tef-03 | `corpus_value` | 705207 | tCO2e | 2025 | Telefonica CDP Corporate Questionnaire 2026, PDF page 152, question 7.7.1 reporting year (2025); document Telefonica - Annual Report 2025; card telefonica-cdp-climate-response-2026; evidence tef-152 |
| `docs/numbers/company-data-cards.json` | tef-04 | `corpus_value` | 35060 | tCO2e | 2023 | Telefonica - Annual Report 2023, p. 114, Category 15 paragraph (the value was read there, not on p. 113); document Telefonica - Annual Report 2023; card telefonica-ar-2023; PDF p. 114; line 13; evidence tef-114 |
| `docs/numbers/company-data-cards.json` | tef-05 | `corpus_value` | 2005643 | tCO2e | 2023 | Telefonica - Annual Report 2023, p. 113 Scope 3 row plus p. 114 Category 15 value; document Telefonica - Annual Report 2023; card telefonica-ar-2023 |
| `docs/numbers/company-data-cards.json` | tef-06 | `corpus_value` | 17830 | tCO2e | 2025 | Telefonica - Consolidated Annual Report 2025, printed p. 105 (PDF page 105), non-significant categories paragraph; document Telefonica - Consolidated Annual Report 2025; card telefonica-ar-2025; line 6; evidence tef-ar2025-105 |
| `docs/numbers/company-data-cards.json` | tef-07 | `corpus_value` | 2817939 | tCO2e | 2025 | Telefonica - AENOR verification statement 2025, printed p. 9 (PDF page 10), Gross Scope 3 emissions row, TOTAL column; document Telefonica - AENOR verification statement 2025; card telefonica-aenor-2025; line 102; evidence tef-aenor-10; source_value 2817938.96; round 0 |
| `docs/numbers/company-data-cards.json` | tef-08 | `corpus_value` | 2947371 | tCO2e | 2025 | Telefonica - AENOR verification statement 2025, printed p. 9 (PDF page 10), Gross Scope 1, market-based Scope 2 and Gross Scope 3 rows (via tef-07), plus Consolidated Annual Report 2025, printed p....; document Telefonica - AENOR verification statement 2025 plus Consolidated Annual Report 2025; card telefonica-aenor-2025; round 0 |
| `docs/numbers/company-data-cards.json` | ora-01 | `corpus_value` | 1063777 | tCO2e | 2023 | Orange - Universal Registration Document 2025, printed p. 381 (PDF page 383), E1-6 table, "Gross GHG emissions from scope 2 (location based)" block, 2023 comparable-basis column (Group total); document Orange - Universal Registration Document 2025; card orange-urd-2025; line 110; evidence ora-383 |
| `docs/numbers/company-data-cards.json` | ora-02 | `corpus_value` | 1104385 | tCO2e | 2024 | Orange - Universal Registration Document 2025, printed p. 381 (PDF page 383), E1-6 table, "Gross GHG emissions from scope 2 (location based)" block, 2024 comparable-basis column (Group total); document Orange - Universal Registration Document 2025; card orange-urd-2025; line 109; evidence ora-383 |
| `docs/numbers/company-data-cards.json` | ora-03 | `corpus_value` | 1025455 | tCO2e | 2025 | Orange - Universal Registration Document 2025, printed p. 381 (PDF page 383), E1-6 table, "Gross GHG emissions from scope 2 (location based)" block, 2025 column (Group total); document Orange - Universal Registration Document 2025; card orange-urd-2025; line 108; evidence ora-383 |
| `docs/numbers/company-data-cards.json` | bt-01 | `corpus_value` | 59111 | tCO2e | FY25 | BT Group - Annual Report 2025, printed p. 71 (PDF page 73), worldwide energy and GHG table, Scope 2 (electricity incl nuclear and CHP) block, FY25 non-UK column; document BT Group - Annual Report 2025; card bt-ar-2025; line 126; evidence bt71-73 |
| `docs/numbers/company-data-cards.json` | bt-02 | `corpus_value` | 1862225 | tCO2e | FY25 | BT Group 2025 CDP Corporate Questionnaire 2025, PDF page 158, question 7.8.2, Purchased goods and services; document BT Group - Carbon Reduction Plan 2025; card bt-cdp-climate-response-2025; evidence bt-158 |
| `docs/numbers/company-data-cards.json` | bt-03 | `corpus_value` | 225138 | tCO2e | FY25 | BT Group 2025 CDP Corporate Questionnaire 2025, PDF page 159, question 7.8.2, Capital goods; document BT Group - Carbon Reduction Plan 2025; card bt-cdp-climate-response-2025; evidence bt-159 |
| `docs/numbers/company-data-cards.json` | bt-04 | `corpus_value` | 2087363 | tCO2e | FY25 | BT Group 2025 CDP Corporate Questionnaire, PDF page 158 (Category 1) and PDF page 159 (Category 2), question 7.8.2; document BT Group - CDP Corporate Questionnaire 2025; card bt-cdp-climate-response-2025 |
| `docs/numbers/company-data-cards.json` | bt-05 | `corpus_value` | 207907 | tCO2e | FY25 | BT Group 2025 CDP Corporate Questionnaire 2025, PDF page 166, question 7.8.2, Use of sold products; document BT Group - Carbon Reduction Plan 2025; card bt-cdp-climate-response-2025; evidence bt-166 |
| `docs/numbers/company-data-cards.json` | bt-06 | `corpus_value` | 220544 | tCO2e | FY25 | BT Group 2025 CDP Corporate Questionnaire 2025, PDF page 167, question 7.8.2, Downstream leased assets; document BT Group - Carbon Reduction Plan 2025; card bt-cdp-climate-response-2025; evidence bt-167 |
| `docs/numbers/company-data-cards.json` | bt-07 | `corpus_value` | 2691172 | tCO2e | FY25 | BT Group - Annual Report 2026, printed p. 71 (PDF page 65), worldwide energy and GHG table, "Total Scope 3" row, FY25 non-UK column; document BT Group - Annual Report 2026; card bt-ar-2026; line 46; evidence bt71-65 |
| `docs/numbers/company-data-cards.json` | bt-08 | `corpus_value` | 654765 | tCO2e | FY25 | BT Group - Annual Report 2026, printed p. 71 (PDF page 65), worldwide energy and GHG table, "Total Scopes 1 & 2 (Location-based)" row, FY25 non-UK column; document BT Group - Annual Report 2026; card bt-ar-2026; line 34; evidence bt71-65 |
| `docs/numbers/company-data-cards.json` | bt-09 | `corpus_value` | 3345937 | tCO2e | FY25 | BT Group - Annual Report 2026, printed p. 71 (PDF page 65), worldwide energy and GHG table, "Total emissions (Scopes 1,2,3)" row, FY25 total column; document BT Group - Annual Report 2026; card bt-ar-2026; line 50; evidence bt71-65 |
| `docs/numbers/company-data-cards.json` | tim-01 | `corpus_value` | 2025399.85 | tCO2e | 2024 | TIM - Annual Report 2024, printed p. 193 (PDF page 193), E1-6 table, "Gross Scope 3 GHG emissions" row, 2024 column; document TIM - Annual Report 2024; card tim-ar-2024; line 55; evidence tim193 |
| `docs/numbers/company-data-cards.json` | tim-02 | `corpus_value` | 2170925.37 | tCO2e | 2024 | TIM - Annual Report 2025, printed p. 188 (PDF page 188), E1-6 table, "Gross Scope 3 GHG emissions" row, 2024 restated column; document TIM - Annual Report 2025; card tim-ar-2025; line 51; evidence tim188 |
| `docs/numbers/company-data-cards.json` | tim-03 | `corpus_value` | 350081 | tCO2e | 2024 | TIM - Annual Report 2025, printed p. 188 (PDF page 188), E1-6 table, "Gross Scope 2 Location-Based GHG emissions" row, 2024 column; document TIM - Annual Report 2025; card tim-ar-2025; line 43; evidence tim188; source_value 350081.45; round 0 |
| `docs/numbers/company-data-cards.json` | tim-04 | `corpus_value` | 302249 | tCO2e | 2025 | TIM - Annual Report 2025, printed p. 188 (PDF page 188), E1-6 table, "Gross Scope 2 Location-Based GHG emissions" row, 2025 column; document TIM - Annual Report 2025; card tim-ar-2025; line 42; evidence tim188; source_value 302249.37; round 0 |
| `docs/numbers/company-data-cards.json` | tim-05 | `corpus_value` | 31853 | tCO2e | 2025 | TIM - Annual Report 2025, printed p. 188 (PDF page 188), E1-6 table, "Gross Scope 1 GHG emissions" row, 2025 column; document TIM - Annual Report 2025; card tim-ar-2025; line 38; evidence tim188; source_value 31853.3; round 0 |
| `docs/numbers/company-data-cards.json` | tim-06 | `corpus_value` | 408430.773 | tCO2e | 2023 | TIM - Sustainability Report 2023, printed p. 140 (PDF page 138), [305-2] table, "Location Based" row, Group 2023 column, printed in kgCO2 eq (408,430,773 kgCO2eq = 408,430.773 tCO2e); document TIM - Sustainability Report 2023; card tim-sr-2023; line 34; evidence timsr140 |
| `docs/numbers/company-data-cards.json` | tim-07 | `corpus_value` | 408430773 | kgCO2e | 2023 | TIM - Sustainability Report 2023, printed p. 140 (PDF page 138), [305-2] table, "Location Based" row, Group 2023 column, kgCO2 eq; document TIM - Sustainability Report 2023; card tim-sr-2023; line 34; evidence timsr140 |
| `docs/numbers/company-data-cards.json` | tim-08 | `corpus_value` | 408431 | tCO2e | 2023 | TIM - Sustainability Report 2023, printed p. 140 (PDF page 138), [305-2] table, "Location Based" row, Group 2023 column, printed in kgCO2 eq (408,430,773 kgCO2eq = 408,430.773 tCO2e, rounded to 408...; document TIM - Sustainability Report 2023; card tim-sr-2023; line 34; evidence timsr140; source_value 408430.773; round 0 |
| `docs/numbers/company-data-cards.json` | att-01 | `corpus_value` | 4816513 | tCO2e | 2023 | AT&T - Corporate Responsibility KPIs page, GHG table, 2023 column (live page fetched 2026-12-10; Wayback snapshot 2026-11-05); document AT&T - Corporate Responsibility KPIs; card att-crkpi-2025; PDF p. 1; line 5; evidence att-kpi-row |
| `docs/numbers/company-data-cards.json` | att-02 | `corpus_value` | 4479117 | tCO2e | 2024 | AT&T - Corporate Responsibility KPIs page, GHG table, 2024 column (live page fetched 2026-12-10; Wayback snapshot 2026-11-05); document AT&T - Corporate Responsibility KPIs; card att-crkpi-2025; PDF p. 1; line 5; evidence att-kpi-row |
| `docs/numbers/company-data-cards.json` | att-03 | `corpus_value` | 4553005 | tCO2e | 2025 | AT&T - Corporate Responsibility KPIs page, GHG table, 2025 column (live page fetched 2026-12-10; Wayback snapshot 2026-11-05); document AT&T - Corporate Responsibility KPIs; card att-crkpi-2025; PDF p. 1; line 5; evidence att-kpi-row |
| `docs/numbers/company-data-cards.json` | att-04 | `corpus_value` | 7831938 | tCO2e | 2025 | AT&T - Basis of Calculations for GHG Emissions 2025, PDF page 9, Scope 3 emissions by reporting category; document AT&T - Basis of Calculations for GHG Emissions 2025; card att-ghg-2025; evidence att-9 |
| `docs/numbers/company-data-cards.json` | vz-01 | `corpus_value` | 3511076 | tCO2e | 2023 | Verizon - 2024 Responsible Business Update, p. 18 (PDF page 18), "2024 GHG emissions breakdown" table, "Scope 2 (location-based)" row, 2023 column; document Verizon - 2024 Responsible Business Update; card verizon-2024; line 42; evidence vz18 |
| `docs/numbers/company-data-cards.json` | vz-02 | `corpus_value` | 3596917 | tCO2e | 2024 | Verizon - 2024 Responsible Business Update, p. 18 (PDF page 18), "2024 GHG emissions breakdown" table, "Scope 2 (location-based)" row, 2024 column; document Verizon - 2024 Responsible Business Update; card verizon-2024; line 43; evidence vz18 |
| `docs/numbers/company-data-cards.json` | vz-03 | `corpus_value` | 3335994 | tCO2e | 2025 | Verizon - 2025 review report, Appendix A p. 1 = PDF page 3 (the schedule numbers two pages less than the file); document Verizon - 2025 review report; card verizon-2025; evidence vz-3 |
| `docs/numbers/company-data-cards.json` | vz-04 | `corpus_value` | 18189022 | tCO2e | 2019 | Verizon - 2025 review report, Appendix A p. 4 = PDF page 6 (the schedule numbers two pages less than the file); document Verizon - 2025 review report; card verizon-2025; evidence vz-6 |
| `docs/numbers/company-data-cards.json` | vz-05 | `corpus_value` | 11999234 | tCO2e | 2025 | Verizon - 2025 review report, Appendix A p. 1 = PDF page 3 (the schedule numbers two pages less than the file); document Verizon - 2025 review report; card verizon-2025; evidence vz-3 |
| `docs/numbers/company-data-cards.json` | vz-06 | `corpus_value` | 1162229 | tCO2e | 2025 | Verizon - 2025 review report, Appendix A p. 1 = PDF page 3 (the schedule numbers two pages less than the file); document Verizon - 2025 review report; card verizon-2025; evidence vz-3 |
| `docs/numbers/company-data-cards.json` | vz-07 | `corpus_value` | 13161463 | tCO2e | 2025 | Verizon - 2025 review report, Appendix A p. 1 = PDF page 3 (the schedule numbers two pages less than the file); document Verizon - 2025 review report; card verizon-2025 |
| `docs/numbers/company-data-cards.json` | tmus-01 | `corpus_value` | 2618452 | tCO2e | 2025 | T-Mobile US - 2025 Corporate Responsibility Data Tables, p. 3 (archived copy, Wayback snapshot 2026-07-28); document T-Mobile US - 2025 Corporate Responsibility Data Tables; card tmobile-2025; PDF p. 3; line 29; evidence tmobile-p3 |
| `docs/numbers/company-data-cards.json` | tmus-02 | `corpus_value` | 6037157 | tCO2e | 2023 | T-Mobile US - 2025 Corporate Responsibility Data Tables, p. 3 (archived copy, Wayback snapshot 2026-07-28); document T-Mobile US - 2025 Corporate Responsibility Data Tables; card tmobile-2025; PDF p. 3; line 114; evidence tmobile-p3 |
| `docs/numbers/company-data-cards.json` | cx-01 | `corpus_value` | 456936 | tCO2e | 2023 | Cellnex - Integrated Annual Report 2024, p. 186; document Cellnex - Integrated Annual Report 2024; card cellnex-2024; PDF p. 186; evidence cx-186; source_value 456936.04; round 0 |
| `docs/numbers/company-data-cards.json` | cx-02 | `corpus_value` | 346207 | tCO2e | 2023 | Cellnex - Integrated Annual Report 2024, p. 186; document Cellnex - Integrated Annual Report 2024; card cellnex-2024; PDF p. 186; evidence cx-186; source_value 346206.87; round 0 |
| `docs/numbers/company-data-cards.json` | cx-03 | `corpus_value` | 414708.87 | tCO2e | 2023 | Cellnex - Integrated Annual Report 2024, p. 186; document Cellnex - Integrated Annual Report 2024; card cellnex-2024; PDF p. 186; evidence cx-186 |
| `docs/numbers/company-data-cards.json` | cx-04 | `corpus_value` | 297577.28 | tCO2e | 2024 | Cellnex - Integrated Annual Report 2024, p. 186; document Cellnex - Integrated Annual Report 2024; card cellnex-2024; PDF p. 186; evidence cx-186 |
| `docs/numbers/company-data-cards.json` | cx-05 | `corpus_value` | 331703 | tCO2e | 2024 | Cellnex - Integrated Annual Report 2025, p. 101; document Cellnex - Integrated Annual Report 2025; card cellnex-2025; PDF p. 101; evidence cx-101 |
| `docs/numbers/company-data-cards.json` | cx-06 | `corpus_value` | 803745 | tCO2e | 2024 | Cellnex - Integrated Annual Report 2025, p. 101; document Cellnex - Integrated Annual Report 2025; card cellnex-2025; PDF p. 101; evidence cx-101 |
| `docs/numbers/company-data-cards.json` | cx-07 | `corpus_value` | 824286 | tCO2e | 2024 | Cellnex - Integrated Annual Report 2025, p. 101; document Cellnex - Integrated Annual Report 2025; card cellnex-2025; PDF p. 101; evidence cx-101 |
| `docs/numbers/company-data-cards.json` | cx-08 | `corpus_value` | 288926 | tCO2e | 2025 | Cellnex - Integrated Annual Report 2025, p. 101; document Cellnex - Integrated Annual Report 2025; card cellnex-2025; PDF p. 101; evidence cx-101 |
| `docs/numbers/company-data-cards.json` | eq-01 | `corpus_value` | 2536000 | tCO2e | 2023 | Equinix - 2025 Sustainability Data Summary, p. 3, Section 1: Environment; document Equinix - 2025 Sustainability Data Summary; card equinix-2025; PDF p. 3; evidence eq-3 |
| `docs/numbers/company-data-cards.json` | eq-02 | `corpus_value` | 2482200 | tCO2e | 2024 | Equinix - 2025 Sustainability Data Summary, p. 3, Section 1: Environment; document Equinix - 2025 Sustainability Data Summary; card equinix-2025; PDF p. 3; evidence eq-3 |
| `docs/numbers/company-data-cards.json` | eq-03 | `corpus_value` | 2478700 | tCO2e | 2025 | Equinix - 2025 Sustainability Data Summary, p. 3, Section 1: Environment; document Equinix - 2025 Sustainability Data Summary; card equinix-2025; PDF p. 3; evidence eq-3 |
| `docs/numbers/company-data-cards.json` | eq-07 | `corpus_value` | 273970 | tCO2e | 2023 | Equinix - 2025 Sustainability Data Summary, p. 3, Section 1: Environment; document Equinix - 2025 Sustainability Data Summary; card equinix-2025; PDF p. 3; line 12; evidence eq-3 |
| `docs/numbers/company-data-cards.json` | eq-08 | `corpus_value` | 273263 | tCO2e | 2024 | Equinix - 2025 Sustainability Data Summary, p. 3, Section 1: Environment; document Equinix - 2025 Sustainability Data Summary; card equinix-2025; PDF p. 3; line 12; evidence eq-3 |
| `docs/numbers/company-data-cards.json` | eq-09 | `corpus_value` | 264179 | tCO2e | 2025 | Equinix - 2025 Sustainability Data Summary, p. 3, Section 1: Environment; document Equinix - 2025 Sustainability Data Summary; card equinix-2025; PDF p. 3; line 12; evidence eq-3 |
| `docs/numbers/company-data-cards.json` | eq-11 | `corpus_value` | 1715200 | tCO2e | 2024 | Equinix - 2025 Sustainability Data Summary, p. 3, Section 1: Environment; document Equinix - 2025 Sustainability Data Summary; card equinix-2025; PDF p. 3; line 15; evidence eq-3 |
| `docs/numbers/company-data-cards.json` | eq-12 | `corpus_value` | 1441900 | tCO2e | 2024 | Equinix - 2025 Sustainability Data Summary, p. 3, Section 1: Environment; document Equinix - 2025 Sustainability Data Summary; card equinix-2025; PDF p. 3; evidence eq-3 |
| `docs/numbers/company-data-cards.json` | eq-13 | `corpus_value` | 30161 | tCO2e | 2025 | Equinix - 2025 Sustainability Report, p. 14, Tracking our emissions; document Equinix - 2025 Sustainability Report; card equinix-report-2025; PDF p. 14; evidence eq-14 |
| `docs/numbers/company-data-cards.json` | eq-14 | `corpus_value` | 234018 | tCO2e | 2025 | Equinix - 2025 Sustainability Report, p. 14, Tracking our emissions; document Equinix - 2025 Sustainability Report; card equinix-report-2025; PDF p. 14; evidence eq-14 |
| `docs/numbers/company-data-cards.json` | eq-15 | `corpus_value` | 1623917 | tCO2e | 2025 | Equinix - 2025 Sustainability Report, p. 14, Tracking our emissions; document Equinix - 2025 Sustainability Report; card equinix-report-2025; PDF p. 14; evidence eq-14 |
| `docs/numbers/company-data-cards.json` | eq-16 | `corpus_value` | 1888096 | tCO2e | 2025 | Equinix - 2025 Sustainability Report, p. 14, Tracking our emissions; document Equinix - 2025 Sustainability Report; card equinix-report-2025; PDF p. 14; evidence eq-14 |
| `docs/numbers/scope3-totals.json` | s3-01 | `corpus_value` | 1097573 | tCO2e | 2025 | PDF page 94, table 'Gross indirect (scope 3) GHG emissions categories', 2025 column; card telenor-2025; evidence telenor-2025-s3-total; file sources_cache/adb41a8d66c7311c35f8a96b778ce0c65cecae6661a2a281ed625aaf69c5f1c0.pdf; source_value 1,097,573 |
| `docs/numbers/scope3-totals.json` | s3-02 | `corpus_value` | 579277 | tCO2e | 2025 | PDF page 86, table E1-6 'Gross Scopes 1, 2, 3 and total GHG emissions', 2025 column; card telia-ar-2025; evidence telia-2025-s3-total; file .verify/scope3/telia.pdf; source_value 579,277 |
| `docs/numbers/scope3-totals.json` | s3-03 | `corpus_value` | 240827 | tCO2e | 2025 | PDF page 74, table E1-6 'Gross Scopes 1, 2, 3 and Total GHG emissions', first column; card tele2-2025; evidence tele2-2025-s3-total; file .verify/scope3/tele2.pdf; source_value 240,827 |
| `docs/numbers/scope3-totals.json` | s3-04 | `corpus_value` | 5392175 | tCO2e | FY25.3 (2025) | PDF page 86, 'Scope 3 Total', Non-consolidated, FY25.3 column; card kddi-2025; evidence kddi-2025-s3-non-consolidated; file .verify/scope3/kddi.pdf; source_value 5,392,175 |
| `docs/numbers/scope3-totals.json` | s3-05 | `corpus_value` | 1706690.1409 | tCO2e | 2025 | PDF page 30, line 'Scope 3 GHG emissions'; card chunghwa-2025; evidence chunghwa-2025-s3-total; file .verify/scope3/chunghwa.pdf; source_value 1,706,690.1409 |
| `docs/numbers/scope3-totals.json` | s3-06 | `corpus_value` | 9.00687 | kgCO2e per tonne |  | Workbook 'Waste disposal', row 59, WEEE - mixed, column I (Landfill); card desnz-2026; PDF p. 59; evidence desnz-2026-i59; sheet Waste disposal; cell I59; file .verify/desnz-2026.xlsx |
| `docs/numbers/scope3-totals.json` | s3-07 | `corpus_value` | 9.00687 | kgCO2e per tonne |  | Workbook 'Waste disposal', row 59, WEEE - mixed, column I (Landfill); card desnz-2026; PDF p. 59; evidence desnz-2026-i59; sheet Waste disposal; cell I59; file .verify/desnz-2026.xlsx |
| `docs/numbers/scope3-totals.json` | s3-08 | `corpus_value` | 9.00687 | kgCO2e per tonne |  | Workbook 'Waste disposal', row 59, WEEE - mixed, column I (Landfill); card desnz-2026; PDF p. 59; evidence desnz-2026-i59; sheet Waste disposal; cell I59; file .verify/desnz-2026.xlsx |
| `docs/numbers/scope3-totals.json` | s3-09 | `corpus_value` | 0.13096 | kgCO2e per kWh |  | Workbook 'UK electricity', row 25, UK electricity, column E; card desnz-2026; PDF p. 25; evidence desnz-2026-e25; sheet UK electricity; cell E25; file .verify/desnz-2026.xlsx |
| `docs/numbers/scope3-totals.json` | s3-10 | `corpus_value` | 0.13096 | kgCO2e per kWh |  | Workbook 'UK electricity', row 25, UK electricity, column E; card desnz-2026; PDF p. 25; evidence desnz-2026-e25; sheet UK electricity; cell E25; file .verify/desnz-2026.xlsx |
| `docs/numbers/scope3-totals.json` | s3-11 | `corpus_value` | 520.58 | kgCO2e per tonne |  | Workbook 'Waste disposal', row 52, Commercial and industrial waste, column I (Landfill); card desnz-2026; PDF p. 52; evidence desnz-2026-i52; sheet Waste disposal; cell I52; file .verify/desnz-2026.xlsx; round 2 |
| `docs/numbers/scope3-totals.json` | s3-12 | `corpus_value` | 520.58 | kgCO2e per tonne |  | Workbook 'Waste disposal', row 52, Commercial and industrial waste, column I (Landfill); card desnz-2026; PDF p. 52; evidence desnz-2026-i52; sheet Waste disposal; cell I52; file .verify/desnz-2026.xlsx; round 2 |
| `docs/numbers/scope3-totals.json` | s3-13 | `corpus_value` | 0.13096 | kgCO2e per kWh |  | Workbook 'UK electricity', row 25, UK electricity, column E; card desnz-2026; PDF p. 25; evidence desnz-2026-e25; sheet UK electricity; cell E25; file .verify/desnz-2026.xlsx |
| `docs/numbers/scope3-totals.json` | s3-14 | `corpus_value` | 0.13096 | kgCO2e per kWh |  | Workbook 'UK electricity', row 25, UK electricity, column E; card desnz-2026; PDF p. 25; evidence desnz-2026-e25; sheet UK electricity; cell E25; file .verify/desnz-2026.xlsx |
| `docs/numbers/scope3-totals.json` | s3-15 | `corpus_value` | 0.13096 | kgCO2e per kWh |  | Workbook 'UK electricity', row 25, UK electricity, column E; card desnz-2026; PDF p. 25; evidence desnz-2026-e25; sheet UK electricity; cell E25; file .verify/desnz-2026.xlsx |
| `docs/numbers/scope3-totals.json` | s3-16 | `corpus_value` | 0.13096 | kgCO2e per kWh |  | Workbook 'UK electricity', row 25, UK electricity, column E; card desnz-2026; PDF p. 25; evidence desnz-2026-e25; sheet UK electricity; cell E25; file .verify/desnz-2026.xlsx |
| `docs/numbers/scope3-totals.json` | s3-17 | `corpus_value` | 0.13096 | kgCO2e per kWh |  | Workbook 'UK electricity', row 25, UK electricity, column E; card desnz-2026; PDF p. 25; evidence desnz-2026-e25; sheet UK electricity; cell E25; file .verify/desnz-2026.xlsx |
| `docs/numbers/scope3-totals.json` | s3-18 | `corpus_value` | 0.13096 | kgCO2e per kWh |  | Workbook 'UK electricity', row 25, UK electricity, column E; card desnz-2026; PDF p. 25; evidence desnz-2026-e25; sheet UK electricity; cell E25; file .verify/desnz-2026.xlsx |
| `docs/numbers/scope3-totals.json` | s3-19 | `corpus_value` | 0.07835 | kgCO2e per tonne-kilometre |  | Workbook 'Freighting goods', row 57, Articulated (>33t), column D; card desnz-2026; PDF p. 57; evidence desnz-2026-d57; sheet Freighting goods; cell D57; file .verify/desnz-2026.xlsx |
| `docs/numbers/scope3-totals.json` | s3-20 | `corpus_value` | 0.17265 | kgCO2e per vehicle-kilometre |  | Workbook 'Passenger vehicles', row 54, Average car, column D (diesel); card desnz-2026; PDF p. 54; evidence desnz-2026-d54; sheet Passenger vehicles; cell D54; file .verify/desnz-2026.xlsx |
| `docs/numbers/scope3-totals.json` | s3-21 | `corpus_value` | 0.17265 | kgCO2e per vehicle-kilometre |  | Workbook 'Passenger vehicles', row 54, Average car, column D (diesel); card desnz-2026; PDF p. 54; evidence desnz-2026-d54; sheet Passenger vehicles; cell D54; file .verify/desnz-2026.xlsx |
| `docs/numbers/scope3-totals.json` | s3-22 | `corpus_value` | 0.17265 | kgCO2e per vehicle-kilometre |  | Workbook 'Passenger vehicles', row 54, Average car, column D (diesel); card desnz-2026; PDF p. 54; evidence desnz-2026-d54; sheet Passenger vehicles; cell D54; file .verify/desnz-2026.xlsx |
| `docs/numbers/scope3-totals.json` | s3-23 | `corpus_value` | 0.15282 | kgCO2e per passenger-kilometre |  | Workbook 'Business travel- air', row 27, Long-haul, Average passenger, column E (with radiative forcing); card desnz-2026; PDF p. 27; evidence desnz-2026-e27; sheet Business travel- air; cell E27; file .verify/desnz-2026.xlsx |
| `docs/numbers/cat3.json` | c3-01 | `corpus_value` | 0.03682 | kgCO2e per kWh |  | DESNZ 2026 conversion factors, worksheet 'WTT- UK electricity', cell E19; card desnz-2026; sheet WTT- UK electricity; cell E19; file .verify/desnz-2026.xlsx; round 5 |
| `docs/numbers/cat3.json` | c3-02 | `corpus_value` | 0.01299 | kgCO2e per kWh |  | DESNZ 2026 conversion factors, worksheet 'Transmission and distribution', cell E22; card desnz-2026; sheet Transmission and distribution; cell E22; file .verify/desnz-2026.xlsx; round 5 |
| `docs/numbers/cat3.json` | c3-03 | `corpus_value` | 0.61101 | kgCO2e per litre |  | DESNZ 2026 conversion factors, worksheet 'WTT- fuels', cell D71; card desnz-2026; sheet WTT- fuels; cell D71; file .verify/desnz-2026.xlsx; round 5 |
| `docs/numbers/cat11.json` | c11-10 | `corpus_value` | 77.2 | kgCO2e | 2021 | Cordella et al. 2021, Journal of Industrial Ecology, printed p. 455 (PDF p. 8), section 3.1.1, line 44; card cordella-2021; line 44; evidence c11-10-p455 |
| `docs/numbers/emission-factors.json` | ef-01 | `corpus_value` | 0.13096 | kgCO2e per kWh | 2026 | worksheet 'UK electricity', row 25 (cell E25); card desnz-2026; sheet UK electricity; cell E25; file .verify/desnz-2026.xlsx |
| `docs/numbers/emission-factors.json` | ef-02 | `corpus_value` | 0.01299 | kgCO2e per kWh | 2026 | worksheet 'Transmission and distribution', row 22 (cell E22); card desnz-2026; sheet Transmission and distribution; cell E22; file .verify/desnz-2026.xlsx |
| `docs/numbers/emission-factors.json` | ef-03 | `corpus_value` | 0.14396 | kgCO2e per kWh | 2025 (historical row printed in the 2026 methodology paper) | DESNZ 2026 methodology paper (.verify/sources/desnz-methodology.pdf), PDF page 35, historical table, 2025 row, total under "For electricity CONSUMED (includes grid losses)"; card desnz-2026-methodology; line 220; evidence desnz-meth-35; file .verify/sources/desnz-methodology.pdf |
| `docs/numbers/emission-factors.json` | ef-04 | `corpus_value` | 0.18231 | kgCO2e per kWh | 2026 | worksheet 'Fuels', row 42 (cell D42); card desnz-2026; sheet Fuels; cell D42; file .verify/desnz-2026.xlsx |
| `docs/numbers/emission-factors.json` | ef-05 | `corpus_value` | 2.58354 | kgCO2e per litre | 2026 | worksheet 'Fuels', row 72 (cell D72); card desnz-2026; sheet Fuels; cell D72; file .verify/desnz-2026.xlsx |
| `docs/numbers/emission-factors.json` | ef-06 | `corpus_value` | 0.17265 | kgCO2e per vehicle-kilometre | 2026 | worksheet 'Passenger vehicles', row 54 (cell D54); card desnz-2026; sheet Passenger vehicles; cell D54; file .verify/desnz-2026.xlsx |
| `docs/numbers/emission-factors.json` | ef-07 | `corpus_value` | 0.03682 | kgCO2e per kWh | 2026 | worksheet 'WTT- UK electricity', row 19 (cell E19); card desnz-2026; sheet WTT- UK electricity; cell E19; file .verify/desnz-2026.xlsx |
| `docs/numbers/emission-factors.json` | ef-08 | `corpus_value` | 0.61101 | kgCO2e per litre | 2026 | worksheet 'WTT- fuels', row 71 (cell D71); card desnz-2026; sheet WTT- fuels; cell D71; file .verify/desnz-2026.xlsx |
| `docs/numbers/emission-factors.json` | ef-09 | `corpus_value` | 0.13 | kgCO2e per kWh | 2026 | worksheet 'UK electricity', row 25 (cell E25), rounded; card desnz-2026; sheet UK electricity; cell E25; file .verify/desnz-2026.xlsx; source_value 0.13096; round 2 |
| `docs/numbers/emission-factors.json` | ef-10 | `corpus_value` | 130 | kgCO2e per MWh | 2026 | arithmetic on ef-09; card desnz-2026 |
| `docs/numbers/emission-factors.json` | ef-11 | `corpus_value` | 130 | tCO2e per GWh | 2026 | arithmetic on ef-09; card desnz-2026 |
| `docs/numbers/renewables.json` | rn-01 | `corpus_value` | 54 | TWh | 2023 | PDF page 33, figure on renewable purchases in 2023; card gsma-mnz-2025; evidence gsma-33; file .verify/sources/gsma-2025.pdf |
| `docs/numbers/net12.json` | c12-01 | `corpus_value` | 300 | TWh | 2024 | PDF page 5, Executive summary; card gsma-mnz-2026; line 56; evidence g26-5 |
| `docs/numbers/net12.json` | c12-05 | `corpus_value` | 0.13 | kWh | 2021 benchmark (prose); ledger card names the 2025 fourth edition | cited: gsmai-going-green-4e-2025; the file was not read (official page requires a free account); second pass 2026-12-10: official asset HTTP 403, archived catalogue copy has no PDF, catalogue locke...; card gsmai-going-green-4e-2025 |
| `docs/numbers/data-centres.json` | dc-01 | `corpus_value` | 415 | TWh | 2024 | PDF page 63, chapter 2; card iea-energy-ai; evidence iea-63-415; file .verify/l24/energy-ai.pdf |
| `docs/numbers/data-centres.json` | dc-02 | `corpus_value` | 945 | TWh | 2030 (Base Case projection) | PDF page 63, chapter 2; card iea-energy-ai; evidence iea-63-945; file .verify/l24/energy-ai.pdf |
| `docs/numbers/data-centres.json` | dc-03 | `corpus_value` | 485 | TWh | 2025 | PDF page 10, executive summary of the 2026 update; card iea-key-ai-2026; evidence iea-10-485; file .verify/l24/key-ai.pdf |
| `docs/numbers/calculation-recipes.json` | cr-09 | `corpus_value` | 0.13096 | kgCO2e per kWh | 2026 | worksheet 'UK electricity', row 25 (cell E25); card desnz-2026; sheet UK electricity; cell E25; file .verify/desnz-2026.xlsx |
| `docs/numbers/calculation-recipes.json` | cr-10 | `corpus_value` | 2.58354 | kgCO2e per litre | 2026 | worksheet 'Fuels', row 72 (cell D72); card desnz-2026; sheet Fuels; cell D72; file .verify/desnz-2026.xlsx |
| `docs/numbers/calculation-recipes.json` | cr-11 | `corpus_value` | 0.61101 | kgCO2e per litre | 2026 | worksheet 'WTT- fuels', row 71 (cell D71); card desnz-2026; sheet WTT- fuels; cell D71; file .verify/desnz-2026.xlsx |
| `docs/numbers/calculation-recipes.json` | cr-12 | `corpus_value` | 0.03682 | kgCO2e per kWh | 2026 | worksheet 'WTT- UK electricity', row 19 (cell E19); card desnz-2026; sheet WTT- UK electricity; cell E19; file .verify/desnz-2026.xlsx |
| `docs/numbers/calculation-recipes.json` | cr-13 | `corpus_value` | 0.01299 | kgCO2e per kWh | 2026 | worksheet 'Transmission and distribution', row 22 (cell E22); card desnz-2026; sheet Transmission and distribution; cell E22; file .verify/desnz-2026.xlsx |
| `docs/numbers/calculation-recipes.json` | cr-58 | `corpus_value` | 11.0 | MWh per site | 2025 | PDF page 4, table 'Regional Property Segment Operational Energy Intensity by Communications Site', 2025 column; card american-tower-energy-ghg-data-supplement-2025; evidence at-4; file .verify/scope3/at-supplement.pdf |
| `docs/numbers/calculation-recipes.json` | cr-59 | `corpus_value` | 2.0 | MWh per site | 2025 | PDF page 4, table 'Regional Property Segment Operational Energy Intensity by Communications Site', 2025 column; card american-tower-energy-ghg-data-supplement-2025; evidence at-4; file .verify/scope3/at-supplement.pdf |
| `docs/numbers/calculation-recipes.json` | cr-60 | `corpus_value` | 1.9 | MWh per site | 2025 | PDF page 4, table 'Regional Property Segment Operational Energy Intensity by Communications Site', 2025 column; card american-tower-energy-ghg-data-supplement-2025; evidence at-4; file .verify/scope3/at-supplement.pdf |
| `docs/numbers/calculation-recipes.json` | cr-61 | `corpus_value` | 0.5 | MWh per site | 2025 | PDF page 4, table 'Regional Property Segment Operational Energy Intensity by Communications Site', 2025 column; card american-tower-energy-ghg-data-supplement-2025; evidence at-4; file .verify/scope3/at-supplement.pdf |
| `docs/numbers/calculation-recipes.json` | cr-62 | `corpus_value` | 53.1 | MWh per site | 2025 | PDF page 4, table 'Regional Property Segment Operational Energy Intensity by Communications Site', 2025 column; card american-tower-energy-ghg-data-supplement-2025; evidence at-4; file .verify/scope3/at-supplement.pdf |
| `docs/numbers/calculation-recipes.json` | cr-63 | `corpus_value` | 1421442 | MWh | 2025 | printed page 100 (PDF page 100), table 'Total energy consumption by source', 2025 column; card cellnex-2025; evidence cellnex-100; file .verify/lotto8/cellnex-iar-2025.pdf; source_value 1,421,442 |
| `docs/numbers/calculation-recipes.json` | cr-64 | `corpus_value` | 113801 | sites | 2025 | PDF page 12, 'portfolio of 113,801 sites'; card cellnex-2025; evidence cellnex-12; file .verify/lotto8/cellnex-iar-2025.pdf |
| `docs/numbers/calculation-recipes.json` | cr-66 | `corpus_value` | 3833903 | MWh | 2025 | PDF page 31, table 'Energy consumption (MWh)', 2025 column; card ihs-towers-sustainability-report-2025; evidence ihs-31; file .verify/lotto8/ihs-2025-sustainability-report.pdf; source_value 3,833,903 |
| `docs/numbers/calculation-recipes.json` | cr-67 | `corpus_value` | 37590 | towers | 2025 | PDF page 4, 'of 37,590 positions us as one of the largest'; card ihs-towers-sustainability-report-2025; evidence ihs-4; file .verify/lotto8/ihs-2025-sustainability-report.pdf |
| `docs/numbers/calculation-recipes.json` | cr-69 | `corpus_value` | 3426268 | MWh | 2025 | PDF page 31, table 'Energy consumption (MWh)', row 'Diesel (tower)', 2025 column; card ihs-towers-sustainability-report-2025; evidence ihs-31; file .verify/lotto8/ihs-2025-sustainability-report.pdf; source_value 3,426,268 |
| `docs/numbers/calculation-recipes.json` | cr-82 | `corpus_value` | 12.5 | MWh | 2025 (derived from 2025 rows) | arithmetic on cr-63 and cr-64; card cellnex-2025; round 1 |
| `docs/numbers/calculation-recipes.json` | cr-83 | `corpus_value` | 102.0 | MWh | 2025 (derived from 2025 rows) | arithmetic on cr-66 and cr-67; card ihs-towers-sustainability-report-2025; round 1 |
| `docs/numbers/calculation-recipes.json` | cr-90 | `corpus_value` | 0.07835 | kgCO2e per tonne-kilometre | 2026 | worksheet 'Freighting goods', row 57 (cell D57); card desnz-2026; sheet Freighting goods; cell D57; file .verify/desnz-2026.xlsx; round 5 |
| `docs/numbers/calculation-recipes.json` | cr-91 | `corpus_value` | 520.58 | kgCO2e per tonne | 2026 | worksheet 'Waste disposal', row 52 (cell I52); card desnz-2026; sheet Waste disposal; cell I52; file .verify/desnz-2026.xlsx; round 2 |
| `docs/numbers/calculation-recipes.json` | cr-92 | `corpus_value` | 9.00687 | kgCO2e per tonne | 2026 | worksheet 'Waste disposal', row 59 (cell I59); card desnz-2026; sheet Waste disposal; cell I59; file .verify/desnz-2026.xlsx; round 5 |
| `docs/numbers/calculation-recipes.json` | cr-93 | `corpus_value` | 0.15282 | kgCO2e per passenger-kilometre | 2026 | worksheet 'Business travel- air', row 27 (cell E27); card desnz-2026; sheet Business travel- air; cell E27; file .verify/desnz-2026.xlsx; round 5 |
| `docs/numbers/substitutions.json` | sub:ef-09 | `real.value` | 0.13096 | kgCO2e per kWh | 2026 | source desnz-2026; sheet UK electricity; cell E25; row 25, Electricity generated |
| `docs/numbers/substitutions.json` | sub:vr-09 | `real.value` | 0.17265 | kgCO2e per vehicle-kilometre | 2026 | source desnz-2026; sheet Passenger vehicles; cell D54; row 54, Average car, Diesel column |
| `docs/numbers/substitutions.json` | sub:cr-58 | `real.value` | 11.0 | MWh per site | 2025 | source american-tower-energy-ghg-data-supplement-2025; PDF p. 4; line 6; quote "Company-wide 10.9 10.6 11.0"; evidence at-4 |
| `docs/numbers/bib.json` | bib-01 | `corpus_value` | 0.13 | kWh | 2021 benchmark (prose); ledger card names the 2025 fourth edition | cited: gsmai-going-green-4e-2025; the file was not read (official page requires a free account); second pass 2026-12-10: official asset HTTP 403, archived catalogue copy has no PDF, catalogue locke...; card gsmai-going-green-4e-2025 |

### Not comparable

#### Records with no prose restatement (9)

These records exist in the 18 structured files but no prose sentence in `corpus/**/*.md` states the quantity in matching context; they are not paired and are not divergences.

| Table file | Record id | Value and unit | Year | Source reference | Why not comparable |
|---|---|---|---|---|---|
| `docs/numbers/company-data-cards.json` | vod-01 | 6.61 MtCO2e | FY25 | Vodafone CDP Climate Change Questionnaire 2025, PDF page 137 (printed page 136), section 5.11.9 engagement text; document Vodafone - Annual Report 2025; card vodafone-cdp-climate-response-2025; line 23; evidence vod-137 | Occurs in company-card tables only (summary line 41, target table line 59, card table line 122, matrix line 308); the Vodafone prose section (line 126) states only Scope 2 location values, not 6.61 MtCO2e. No prose sentence states 6.61 MtCO2e for Vodafone FY25 Scope 3. |
| `docs/numbers/company-data-cards.json` | vz-05 | 11999234 tCO2e | 2025 | Verizon - 2025 review report, Appendix A p. 1 = PDF page 3 (the schedule numbers two pages less than the file); document Verizon - 2025 review report; card verizon-2025; evidence vz-3 | Occurs in the card table line 232 and in summary/target tables as 11.999 MtCO2e (lines 47, 65, 314); no prose sentence states 11,999,234 or 11.999 MtCO2e. |
| `docs/numbers/company-data-cards.json` | vz-07 | 13161463 tCO2e | 2025 | Verizon - 2025 review report, Appendix A p. 1 = PDF page 3 (the schedule numbers two pages less than the file); document Verizon - 2025 review report; card verizon-2025 | Occurs only in the card table line 232 as 13,161,463 (D) total market footprint 2025; no prose sentence states 13,161,463 or 13.162 MtCO2e. |
| `docs/numbers/company-data-cards.json` | eq-12 | 1441900 tCO2e | 2024 | Equinix - 2025 Sustainability Data Summary, p. 3, Section 1: Environment; document Equinix - 2025 Sustainability Data Summary; card equinix-2025; PDF p. 3; evidence eq-3 | Occurs only in the card table line 287 as the 2024 Scope 3 column (1,441,900); the Equinix prose paragraph (line 294) lists 2025 values and 2024 total/subtotal but not 1,441,900. |
| `docs/numbers/scope3-totals.json` | s3-01 | 1097573 tCO2e | 2025 | PDF page 94, table 'Gross indirect (scope 3) GHG emissions categories', 2025 column; card telenor-2025; evidence telenor-2025-s3-total; file sources_cache/adb41a8d66c7311c35f8a96b778ce0c65cecae6661a2a281ed625aaf69c5f1c0.pdf; source_value 1,097,573 | No corpus sentence names Telenor or states 1,097,573 tCO2e; the value appears in docs/values.json and docs/research/operators-scope3-2025.md (outside corpus), and in scope3-totals.json. No prose pair in corpus/*.md. |
| `docs/numbers/scope3-totals.json` | s3-02 | 579277 tCO2e | 2025 | PDF page 86, table E1-6 'Gross Scopes 1, 2, 3 and total GHG emissions', 2025 column; card telia-ar-2025; evidence telia-2025-s3-total; file .verify/scope3/telia.pdf; source_value 579,277 | No corpus sentence names Telia or states 579,277 tCO2e; the value appears in docs/values.json and docs/research/operators-scope3-2025.md (outside corpus), and in scope3-totals.json. No prose pair in corpus/*.md. |
| `docs/numbers/scope3-totals.json` | s3-03 | 240827 tCO2e | 2025 | PDF page 74, table E1-6 'Gross Scopes 1, 2, 3 and Total GHG emissions', first column; card tele2-2025; evidence tele2-2025-s3-total; file .verify/scope3/tele2.pdf; source_value 240,827 | No corpus sentence names Tele2 or states 240,827 tCO2e; the value appears in docs/values.json and docs/research/operators-scope3-2025.md (outside corpus), and in scope3-totals.json. No prose pair in corpus/*.md. |
| `docs/numbers/scope3-totals.json` | s3-04 | 5392175 tCO2e | FY25.3 (2025) | PDF page 86, 'Scope 3 Total', Non-consolidated, FY25.3 column; card kddi-2025; evidence kddi-2025-s3-non-consolidated; file .verify/scope3/kddi.pdf; source_value 5,392,175 | No corpus sentence names KDDI or states 5,392,175 tCO2e; the value appears in docs/values.json and docs/research/operators-scope3-2025.md (outside corpus), and in scope3-totals.json. No prose pair in corpus/*.md. |
| `docs/numbers/scope3-totals.json` | s3-05 | 1706690.1409 tCO2e | 2025 | PDF page 30, line 'Scope 3 GHG emissions'; card chunghwa-2025; evidence chunghwa-2025-s3-total; file .verify/scope3/chunghwa.pdf; source_value 1,706,690.1409 | No corpus sentence names Chunghwa or states 1,706,690.1409 tCO2e; the value appears in docs/values.json and docs/research/operators-scope3-2025.md (outside corpus), and in scope3-totals.json. No prose pair in corpus/*.md. |

#### Near-matches rejected (18)

Number lookalikes rejected because the entity, metric, scope/category, year or vintage did not match, or because the number has no structured row in the 18 files:

| Table record(s) and value | Prose file:line and exact text | Why rejected |
|---|---|---|
| att-04: 7,831,938 tCO2e (sum of ten printed category lines, 2025) | `corpus/reference/company-data-cards.md:224` — "**Caveat.** Scope 3 fell from 11.005 MtCO2e in 2023 to 8.540 MtCO2e in 2024 and 7.832 MtCO2e in 2025, but 2024 was restated for a methodology adjustment, so the first step is not a pure reduction." | Different metric: att-04 is the sum of the ten printed category lines; 7.832 MtCO2e is the reported 2025 Scope 3 total (prose says the sum is one tonne above the reported total 7,831,937). Both round to 7.832 MtCO2e at 3 dp, but the prose explicitly distinguishes them. Rejected as a same-number pair; att-04 instead pairs with the exact 7,831,938 in the same sentence. |
| tim-01: 2,025,399.85 tCO2e (2024 first published, 5 categories) | `corpus/reference/company-data-cards.md:202` — "The 2024 report first published 2,025,399.85 tCO2e for Scope 3 with five categories [TIM-AR-2024, p. 193]; the 2025 report restates it to 2,170,925.37 tCO2e with 13 categories." | Same company/year/scope but different vintage and category boundary: tim-01 is the 2024 report's first-published five-category Scope 3, while prose 2,170,925.37 is the 2025 report restatement with 13 categories (row tim-02). Rejected cross-pair; each pairs with its own value in the same prose line. |
| cx-04: 297,577.28 tCO2e (2024 Scope 3, first published) | `corpus/reference/company-data-cards.md:276` — "**297,577.28 tCO2e**, published in 2025 in the 2024 Integrated Annual Report, is the original; **803,745 tCO2e**, published in 2026 in the 2025 Integrated Annual Report, is the restatement that follows the perimeter change described above." | Same company/year/scope but different vintage and perimeter: cx-04 is the 2024-report original 297,577.28; prose 803,745 is the 2025-report restatement for 2024 (row cx-06). Rejected cross-pair; each pairs with its own prose value. |
| cx-06: 803,745 tCO2e (2024 Scope 3, restated) | `corpus/reference/company-data-cards.md:274` — "The 2024 report first published 297,577.28 tCO2e for 2024; the 2025 report restates it to 803,745 tCO2e. [CELLNEX-2024, p. 186; CELLNEX-2025, p. 101]" | Inverse of the previous near-match: cx-06 is the 2025-report restatement, prose 297,577.28 is the 2024-report original (row cx-04). Different vintage/perimeter; rejected cross-pair. |
| cx-07: 824,286 tCO2e (2024 total GHG emissions, market-based) | `corpus/reference/company-data-cards.md:276` — "**297,577.28 tCO2e**, published in 2025 in the 2024 Integrated Annual Report, is the original; **803,745 tCO2e**, published in 2026 in the 2025 Integrated Annual Report, is the restatement that follows the perimeter change described above." | Different metric: 824,286 is total market-based footprint (Scope 1+2+3); 803,745 is Scope 3 alone. Rejected as same-number pair; cx-07 pairs with the prose line 280 statement of 824,286. |
| dt-01: 10,141,734 tCO2e (2024 Scope 3, first published) | `corpus/reference/company-data-cards.md:110` — "The 2024 figure in the 2024 report was 10,141,734 tCO2e; the 2025 report restated it to 9,733,536 tCO2e after updated factors and method changes." | Same company/year/scope but different vintage: dt-01 is the 2024 report's 10,141,734; prose 9,733,536 is the 2025 report's restatement (dt-02). Rejected cross-pair; each pairs with its own prose value in the same sentence. |
| tef-07: 2,817,939 tCO2e (gross Scope 3, 2025) | `corpus/reference/company-data-cards.md:150` — "**Caveat.** The 2025 headline excludes 17,830 tCO2e in categories 5, 12 and 14; including them gives a gross Scope 3 of 2,817,939 tCO2e and a total of 2,947,371 tCO2e (D) [TELEFONICA-AENOR-2025, p. 9]." | Different metric: 2,817,939 is gross Scope 3; 2,947,371 is the total market-based footprint (Scope 1+2+3) including those categories. Rejected cross-pair; tef-07 and tef-08 pair with their own prose values in the same sentence. |
| bt-07: 2,691,172 tCO2e (FY25 Scope 3 restated in the FY26 report) | `corpus/reference/company-data-cards.md:184` — "The GSMA figure uses market-based Scope 2, so BT's like-for-like market-based share is 85.3% (D): 2,853,536 / (2,853,536 + 489,938) [BT-ESG-2025, p. 10]." | Different vintage: 2,691,172 is the FY26 report's restatement of FY25; prose 2,853,536 is the FY25 Annual Report original (no row for 2,853,536 in the 18 files). Rejected cross-pair; bt-07 pairs with the prose line 186 restatement. |
| vz-06: 1,162,229 tCO2e (2025 Scope 1+2 market) | `corpus/reference/company-data-cards.md:242` — "Scope 1+2 fell from 2.465 MtCO2e in 2023 to 1.162 MtCO2e in 2025, so part of the rising Scope 3 share is a smaller denominator, not a rising Scope 3 total." | Different year: prose 2.465 MtCO2e is 2023 Scope 1+2; vz-06 is 2025 Scope 1+2. Rejected by year; the same sentence's 1.162 MtCO2e is paired with vz-06 at 3-decimal Mt precision. |
| tim-02, tim-03, tim-04, tim-05, tim-06, tim-07, tim-08: TIM annual-report rows (2023-2025) | `corpus/reference/company-data-cards.md:72` — "The −3.4% total is arithmetic on the plan's 2,223.5 ktCO2e 2025 total and 2,302.8 ktCO2e 2024 base; the plan rounds this to about 3%." | Different boundary and metric: 2,223.5 ktCO2e 2025 total and 2,302.8 ktCO2e 2024 base are the 2026 plan's Scopes 1-3 totals excluding Sparkle; TIM annual-report rows use the Annual Report 2025 perimeter and are Scope 1, Scope 2 or Scope 3 lines. Rejected; prose itself says do not mix the series. |
| no matching structured row: no row in the 18 files (prose quantities outside these structured files) | `corpus/reference/company-data-cards.md:222` — "AT&T is the only company in this set below the GSMA share because its Scope 1+2 is 3.835 MtCO2e, 32.9% of the footprint, reflecting fleet and purchased electricity." | AT&T 2025 Scope 1+2 market 3.835 MtCO2e is stated only in prose; company-data-cards.json row att-04 is the 2025 Scope 3 category-line sum, not this metric. No matching structured record in the 18 files. |
| no matching structured row: no row in the 18 files (prose quantities outside these structured files) | `corpus/reference/company-data-cards.md:126` — "Scope 2 is reported on both market-based and location-based bases; the table uses the market-based method and the location column is `n.d.` because the cited tables print location-based Scope 2 only for the Group including discontinued operations (1.95 MtCO2e in FY24 and 2.07 MtCO2e in FY25), while continuing operations are given only as a combined Scope 1+2 location-based figure (2.17 MtCO2e in FY25). [VODAFONE-AR-2025, p. 41] Scope 3 is calculated with a spend-based and product-specific hybrid for purchased goods and transport, and with modelled data from Vodafone's carbon accounting process." | Vodafone location-based Scope 2 (1.95 MtCO2e FY24, 2.07 FY25) and combined Scope 1+2 location-based (2.17 FY25) are different metrics from vod-01 (FY25 Scope 3 6.61 MtCO2e); no Scope 2 row exists in the 18 files. Rejected by metric. |
| no matching structured row: no row in the 18 files (prose quantities outside these structured files) | `corpus/reference/company-data-cards.md:224` — "**Caveat.** Scope 3 fell from 11.005 MtCO2e in 2023 to 8.540 MtCO2e in 2024 and 7.832 MtCO2e in 2025, but 2024 was restated for a methodology adjustment, so the first step is not a pure reduction." | AT&T 2023 Scope 3 11.005 MtCO2e and 2024 Scope 3 8.540 MtCO2e are different years from att-04 (2025 category-line sum 7,831,938); no 2023/2024 AT&T rows exist in the 18 files. Rejected by year. |
| no matching structured row: no row in the 18 files (prose quantities outside these structured files) | `corpus/reference/company-data-cards.md:182` — "The table prints location-based Scope 2 only as UK and non-UK columns (FY23 441,713 + 56,121; FY24 458,247 + 60,770; FY25 443,863 + 59,111 tCO2e), with no worldwide Scope 2 total, so the column stays `n.d.` rather than summing the two regions. [BT-AR-2025, p. 71] BT says Scope 3 is 81% of its end-to-end footprint. [BT-SCOPE3-2025, p. 3]" | BT UK Scope 2 FY25 443,863 tCO2e is a different boundary from bt-01 (BT non-UK Scope 2 FY25 59,111 tCO2e); no UK Scope 2 row exists in the 18 files. Rejected by boundary. |
| no matching structured row: no row in the 18 files (prose quantities outside these structured files) | `corpus/reference/company-data-cards.md:274` — "The 2023 source reports 5,088.03, 37,139.14 and 414,708.87 tCO2e; the table rounds them to the nearest tonne." | Cellnex 2023 source components 5,088.03 (Scope 1), 37,139.14 (Scope 2 market-based) and 414,708.87 (Scope 3) tCO2e; only 414,708.87 is a row in the 18 files (cx-03). 37,139.14 is not a structured record and is a different component from cx-03 or cx-01. |
| no matching structured row: no row in the 18 files (sector aggregate) | `corpus/reference/company-data-cards.md:32` — "- The GSMA comparison uses the aggregate in this corpus: 115 MtCO2e operational emissions and 310 MtCO2e Scope 3 for 2024, a 27%/73% split, and approximate category shares." | GSMA aggregate 115 MtCO2e operational emissions and 310 MtCO2e Scope 3 for 2024 is a sector aggregate of 116 operators, not a company row; no matching structured record exists in the 18 files. Rejected by entity/boundary. |
| ef-01, ef-02, ef-03: ef-01 0.13096 + ef-02 0.01299 = 0.14395 kgCO2e per kWh; ef-03 0.14396 kgCO2e per kWh | `corpus/04-emission-factors.md:54` — "The UK 2026 set illustrates the level of detail available: grid electricity generated 0.13096 kgCO2e per kWh; transmission and distribution losses 0.01299 kgCO2e per kWh; the published consumed figure is their sum, 0.14396 kgCO2e per kWh (rounding aside); natural gas 0.18231 kgCO2e per kWh (gross calorific value); diesel (average biofuel blend) 2.58354 kgCO2e per litre; and an average diesel car 0.17265 kgCO2e per vehicle-kilometre." | Rounding rather than a table-vs-prose value divergence: both ef-03 and prose line 54 print 0.14396; the sum of the two workbook cells ef-01+ef-02 is 0.14395 (1e-5 lower). Prose itself says 'rounding aside' and the verification register records both values. ef-03's year/vintage attribution is separately flagged in Divergences. |
| cr-12, cr-13, c3-01, c3-02, ef-02, ef-07: 0.03682 kgCO2e per kWh (WTT electricity) and 0.01299 kgCO2e per kWh (T&D losses), 2026 | `corpus/20-calculation-recipes.md:64` — "WTT 0.03682, losses 0.01299." | Near-match rejected under unit alignment: line 64 prints bare 'WTT 0.03682, losses 0.01299.' with no unit on the line; the unit is supplied only by the preceding formula and paragraph context ('UK 2026 DESNZ values'). These records pair with other prose lines that print the unit; line 64 is not counted as a unit-aligned pair. See also unit_not_on_prose_line. |

#### Unit not on the prose line (1)

| Prose file:line and exact text | Bare values | Matching records | Why not comparable |
|---|---|---|---|
| `corpus/20-calculation-recipes.md:64` — "WTT 0.03682, losses 0.01299." | 0.03682, 0.01299 | cr-12, c3-01, ef-07, cr-13, c3-02, ef-02 | Line 64 states 'WTT 0.03682, losses 0.01299.' with no unit printed on the line; the paragraph's preceding formula names WTT and T&D and the next sentence names 'UK 2026 DESNZ values'. Because the unit is not attached to the values, this line is listed as not comparable rather than counted as a pair; the same quantities have unit-bearing prose pairs elsewhere. |

Read-only statement: no citation, key, figure or sentence was changed by this census. All proposals above are marked not applied.

