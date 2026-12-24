# Source-freshness register

Reference date: **2026-12-22**. Base `main`: `c0404159d2a3e38953c1990e2fd1a8f7f5442245`. 18-month cutoff: **2025-06-22** (an anchor before this date is flagged as older than 18 months). Read-only register of source cards and bibliography entries that a published number depends on. No source was refreshed, deleted or marked unusable, and no figure, key or citation was changed.

## Summary

| Measure | Entries |
|---|---:|
| Listed entries with at least one downstream value | 99 |
| Older than 18 months (anchor before 2025-06-22) | 43 |
| Fiscal period ambiguous | 34 |
| In both lists | 5 |
| In at least one list | 72 |
| Dependency-bearing identities before zero-value exclusion | 106 |
| Excluded because no numeric dependency was found | 7 |
| Source cards represented by the listed entries | 107 |

Downstream values: **743** = 161 numeric ledger rows + 266 company-card cell attachments (256 distinct sourced cells; a cell citing two keys counts once for each key) + 316 prose passages. A prose passage is a unique `(file, line, key)` citation on an active non-table corpus line that has at least one non-year numeric token outside citations and URLs.

Excluded zero-dependency identities (bibliography keys with no numeric ledger row, sourced company cell or prose passage): `IEA`, `IFRS-TRANSITION-GUIDANCE`, `ITU-L1037`, `ITU-L1390`, `ITU-L1450`, `SBTI-CNZS-V2-TOR-2026`, `WORLD-BANK-GREENTEL`.

## Method

- **Scope.** Every bibliography key, every card-only corpus key and every keyless card referenced by a numeric ledger row or company table cell is checked. The 99 listed entries cover 107 source cards; keyless cards are shown as `card:<card-id>` because they have no corpus key.
- **Date anchor.** A stated publication, filing, issue or export day is used when present; otherwise a stated month midpoint (day 15); otherwise a stated fiscal period end when the publication year has no month and the end is explicit; otherwise 1 July of the stated publication year. The `anchor_basis` field in the JSON records each choice.
- **Age.** Age in months = `(2026-12-22 - anchor date)` in days / 30.4375, rounded to one decimal. An entry is older than 18 months when its anchor date is before 2025-06-22. Age is a re-check flag, not a verdict.
- **Ambiguity.** A fiscal-report entry is flagged when a principal figure reference year differs from the document year, a fiscal-year label gives no end date or calendar-year basis, no fiscal period or basis is stated, or publication and fiscal-period metadata conflict. Standards, guidance and studies are not tested for a fiscal period.
- **Ordering.** Both lists are ordered by downstream total descending, then entry id ascending. Entries in both lists keep their place in both, and the overlap is counted.

## List 1: sources older than 18 months

Anchors before 2025-06-22, ordered by downstream values (largest first).

| Key | Document type | Stated period | Age (months) | Downstream values: total (ledger + cells + passages) | Also ambiguous |
|---|---|---|---:|---:|---|
| `GHGP-S3` | Standard | September 2011 (first edition) | 183.2 | 34 (0 + 0 + 34) | no |
| `BT-AR-2025` | Annual report | Fiscal year ended 31 March 2025; published 9 June 2025 | 18.4 | 26 (1 + 21 + 4) | no |
| `VODAFONE-AR-2025` | Annual report | Fiscal year ended 31 March 2025; published 2025 (year only) | 20.7 | 24 (0 + 21 + 3) | no |
| `GHGP-S2` | Guidance | January 2015 (2015 edition) | 143.2 | 18 (0 + 0 + 18) | no |
| `ITU-SUP57` | Technical supplement | Approved June 2023 (L Suppl. 57, 06/2023) | 42.3 | 11 (0 + 0 + 11) | no |
| `TIM-SR-2023` | Sustainability report | 2023 report (no fiscal end date or calendar basis stated); published 26 March 2024 | 32.9 | 11 (3 + 5 + 3) | yes |
| `TELEFONICA-AR-2023` | Annual report | 2023 report (no fiscal end date or calendar basis stated); published 2024 (year only) | 29.7 | 10 (3 + 5 + 2) | yes |
| `IEA-ENERGY-AI` | Sector report | Published 10 April 2025 | 20.4 | 8 (4 + 0 + 4) | no |
| `DT-AR-2024` | Annual report | Financial year ended 31 December 2024; published 2025 (year only) | 23.7 | 7 (1 + 5 + 1) | yes |
| `GHGP-CORP` | Standard | March 2004 (revised edition) | 273.2 | 6 (0 + 0 + 6) | no |
| `GSMA-MNZ-2025` | Sector report | Published June 2025 | 18.2 | 4 (3 + 0 + 1) | no |
| `IFRS-S2` | Standard | Standard June 2023; transition guidance June 2025; card year 2026 | 42.3 | 4 (0 + 0 + 4) | no |
| `BT-ESG-2025` | ESG addendum | Period 1 April 2024 to 31 March 2025; published 5 June 2025 | 18.6 | 3 (0 + 0 + 3) | no |
| `CORDELLA-2021` | Journal article | Published 2021 (year only) | 65.7 | 3 (2 + 0 + 1) | no |
| `GHGP-ICT` | Sector guidance | Published July 2017 | 113.2 | 3 (0 + 0 + 3) | no |
| `TPT` | Disclosure framework | October 2023 disclosure framework; sector guidance April 2024 | 38.2 | 3 (0 + 0 + 3) | no |
| `card:gsmai-going-green-4e-2025` | Benchmark report | Published March 2025 | 21.3 | 3 (3 + 0 + 0) | no |
| `EU-DC-2024` | Regulation | OJ publication 14 March 2024 | 33.3 | 2 (0 + 0 + 2) | no |
| `GHGP-FAQ` | FAQ guidance | Published June 2022 | 54.2 | 2 (0 + 0 + 2) | no |
| `GHGP-PRODUCT` | Standard | Published September 2011 | 183.2 | 2 (0 + 0 + 2) | no |
| `GHGP-S3-GUIDE` | Technical guidance | 2013 edition | 161.7 | 2 (0 + 0 + 2) | no |
| `NGMN-ESR` | Industry guidance | Published 20 May 2025 | 19.1 | 2 (0 + 0 + 2) | no |
| `TIM-AR-2024` | Annual report | 2024 report (no fiscal end date or calendar basis stated); approved 5 March 2025; published 2025 | 21.6 | 2 (1 + 0 + 1) | yes |
| `VODAFONE-ESG-2025` | ESG addendum | Vodafone fiscal year 2025 (no end date stated; file name carries fy26); published 3 June 2025 | 18.6 | 2 (0 + 0 + 2) | yes |
| `ADEME-ARCEP` | Government study | January 2025 update; companion earlier 2023 card | 23.2 | 1 (0 + 0 + 1) | no |
| `BIESER-2024` | Journal article | Published 2024 (year only) | 29.7 | 1 (0 + 0 + 1) | no |
| `BT-CRP-2025` | Carbon reduction plan | Fiscal year ended 31 March 2025; published June 2025 | 18.2 | 1 (0 + 0 + 1) | no |
| `BT-METHOD-2025` | Methodology | Published 23 May 2025 | 19.0 | 1 (0 + 0 + 1) | no |
| `BT-SCOPE3-2025` | Methodology | Published June 2025 | 18.2 | 1 (0 + 0 + 1) | no |
| `CSRD-2022-2464` | Regulation | Directive of 14 December 2022; OJ 16 December 2022 | 48.2 | 1 (0 + 0 + 1) | no |
| `ESRS-2023-2772` | Regulation | Regulation of 31 July 2023; OJ 22 December 2023 | 36.0 | 1 (0 + 0 + 1) | no |
| `GSMA-CIRC` | Sector guidance | Published 14 March 2025 | 21.3 | 1 (0 + 0 + 1) | no |
| `GSMA-MNZ-2024` | Sector report | Published 2024 (year only) | 29.7 | 1 (0 + 0 + 1) | no |
| `GSMAI-EE` | Benchmark report | Published February 2023 | 46.2 | 1 (0 + 0 + 1) | no |
| `ITU-L1024` | Recommendation | January 2021 (ITU-T L.1024 01/2021) | 71.2 | 1 (0 + 0 + 1) | no |
| `ITU-L1410` | Recommendation | Approved November 2024 (ITU-T L.1410 11/2024) | 25.2 | 1 (0 + 0 + 1) | no |
| `ITU-L1420` | Recommendation | Approved February 2012 (ITU-T L.1420 02/2012) | 178.2 | 1 (0 + 0 + 1) | no |
| `ITU-L1470` | Recommendation | January 2020 (ITU-T L.1470 01/2020) | 83.2 | 1 (0 + 0 + 1) | no |
| `ITU-L1480` | Recommendation | December 2022; revised July 2025 (card year 2025) | 48.2 | 1 (0 + 0 + 1) | no |
| `JRC-2020` | Guidance report | Published 2020 (year only) | 77.7 | 1 (0 + 0 + 1) | no |
| `OECD-NETWORKS` | Sector report | Published 28 February 2025 | 21.7 | 1 (0 + 0 + 1) | no |
| `SBTI-ICT` | Guidance | Published 2020 (year only) | 77.7 | 1 (0 + 0 + 1) | no |
| `UNCTAD-DER-2024` | Sector report | Published 2024 (year only) | 29.7 | 1 (0 + 0 + 1) | no |

## List 2: sources with an ambiguous fiscal period

Fiscal-period ambiguity flags, ordered by downstream values (largest first). The stated period and the reason are both shown so the reader can re-check the source top-down.

| Key | Document type | Stated period | Age (months) | Downstream values: total (ledger + cells + passages) | Ambiguity | Also older than 18 months |
|---|---|---|---:|---:|---|---|
| `CELLNEX-2025` | Integrated annual report | Financial year 2025 (no end date stated); published 2026 (year only) | 5.7 | 32 (7 + 19 + 6) | figure reference year 2025 differs from document year 2026; fiscal year label 'financial year 2025' gives no end date or calendar-year basis | no |
| `EQUINIX-2025` | Sustainability data summary | 2025 data summary (no fiscal end date or calendar basis stated); published 2026 (year only) | 5.7 | 32 (11 + 19 + 2) | figure reference year 2025 differs from document year 2026; no fiscal end date or calendar-year basis stated | no |
| `ORANGE-URD-2025` | Universal registration document | 2025 registration document (no period end stated); filed 2 April 2026 | 8.7 | 30 (3 + 24 + 3) | figure reference year 2025 differs from document year 2026; no fiscal end date or calendar-year basis stated | no |
| `ATT-2025` | Sustainability update | 2025 report (no fiscal end date or calendar basis stated); July 2026 update; KPI page fetched 10 December 2026 | 5.3 | 29 (3 + 24 + 2) | figure reference year 2025 differs from document year 2026; no fiscal end date or calendar-year basis stated | no |
| `TMOBILE-2025` | Sustainability data tables | 2025 data tables (no fiscal end date or calendar basis stated); 2026 edition; published 2026 (year only) | 5.7 | 29 (2 + 22 + 5) | figure reference year 2025 differs from document year 2026; no fiscal end date or calendar-year basis stated | no |
| `DT-AR-2025` | Annual report | Financial year 2025 (no end date stated); published 2026 (year only) | 5.7 | 24 (1 + 19 + 4) | figure reference year 2025 differs from document year 2026; fiscal year label 'financial year 2025' gives no end date or calendar-year basis | no |
| `TELEFONICA-AR-2025` | Annual report | 2025 report (no fiscal end date or calendar basis stated); published 2026 (year only) | 5.7 | 23 (1 + 19 + 3) | figure reference year 2025 differs from document year 2026; no fiscal end date or calendar-year basis stated | no |
| `VERIZON-2025` | Assurance report | Review report dated 23 June 2026 on 2025 environmental metrics (no reporting period end or basis stated) | 6.0 | 23 (5 + 14 + 4) | figure reference year 2025 differs from document year 2026; no reporting period end or calendar basis stated | no |
| `TIM-AR-2025` | Annual report | 2025 report (no fiscal end date or calendar basis stated); approved 11 March 2026; published 2026 | 9.4 | 22 (4 + 14 + 4) | figure reference year 2025 differs from document year 2026; no fiscal end date or calendar-year basis stated | no |
| `VERIZON-2024` | Responsible business update | 2024 update (no fiscal period stated); published 2025 (year only) | 17.7 | 13 (2 + 10 + 1) | figure reference year 2024 differs from document year 2025; no fiscal end date or calendar-year basis stated | no |
| `EQUINIX-REPORT-2025` | Sustainability report | 2025 report (no fiscal end date or calendar basis stated); published 2026 (year only) | 5.7 | 12 (4 + 5 + 3) | figure reference year 2025 differs from document year 2026; no fiscal end date or calendar-year basis stated | no |
| `CELLNEX-2024` | Integrated annual report | Financial year 2024 (no end date stated); published 2025 (year only) | 17.7 | 11 (4 + 5 + 2) | figure reference year 2024 differs from document year 2025; fiscal year label 'financial year 2024' gives no end date or calendar-year basis | no |
| `TIM-SR-2023` | Sustainability report | 2023 report (no fiscal end date or calendar basis stated); published 26 March 2024 | 32.9 | 11 (3 + 5 + 3) | figure reference year 2023 differs from document year 2024; no fiscal end date or calendar-year basis stated | yes |
| `TELEFONICA-AR-2023` | Annual report | 2023 report (no fiscal end date or calendar basis stated); published 2024 (year only) | 29.7 | 10 (3 + 5 + 2) | figure reference year 2023 differs from document year 2024; no fiscal end date or calendar-year basis stated | yes |
| `DT-AR-2024` | Annual report | Financial year ended 31 December 2024; published 2025 (year only) | 23.7 | 7 (1 + 5 + 1) | figure reference year 2024 differs from document year 2025 | yes |
| `AMERICAN-TOWER-2025` | Sustainability report and data supplement | Fiscal year ended 31 December 2025; published 2025 (year only) | 11.7 | 6 (5 + 0 + 1) | publication year 2025 conflicts with fiscal year ended 31 December 2025 | no |
| `IHS-2025` | Sustainability report | Reporting period 1 January to 31 December 2025; published May 2026 (bibliography says 2025) | 7.3 | 6 (4 + 0 + 2) | figure reference year 2025 differs from document year 2026; publication year conflict: bibliography says 2025, card says published May 2026 | no |
| `TIM-CTP-2026` | Climate transition plan | 2026 climate transition plan; 2024 base year and 2025 plan-perimeter inventory; no reporting period end stated | 5.3 | 5 (0 + 5 + 0) | figure reference years 2024, 2025 differ from document year 2026; no reporting period end stated; plan cites a 2024 base and 2025 inventory | no |
| `TMOBILE-CRR-2025` | Sustainability report | 2025 report (no fiscal end date or calendar basis stated); published 2026 (year only); accessed 5 December 2026 | 5.7 | 5 (0 + 5 + 0) | figure reference year 2025 differs from document year 2026; no fiscal end date or calendar-year basis stated | no |
| `VERIZON-EMISSIONS` | Emissions reporting web page | Live reporting page (no fixed fiscal period stated); reports 2025 progress; accessed 5 December 2026 | 5.7 | 5 (0 + 5 + 0) | figure reference year 2025 differs from document year 2026; live page gives no fixed reporting period end or calendar basis | no |
| `BT-AR-2026` | Annual report | FY26 report restating FY25 (no fiscal year end date stated); published 4 June 2026 | 6.6 | 4 (3 + 0 + 1) | figure reference year 2025 differs from document year 2026; fiscal year labels FY26 and FY25 give no end date or calendar basis | no |
| `TELEFONICA-AENOR-2025` | Verification statement | Verification of 2025 GHG inventory (no period end stated); statement dated 4 March 2026 | 9.6 | 4 (2 + 0 + 2) | figure reference year 2025 differs from document year 2026; verification statement names a 2025 inventory without a fiscal end date or calendar basis | no |
| `ATT-GHG-2025` | Methodology | Reporting year 2025 (calendar year); published 2026 (year only) | 5.7 | 3 (1 + 0 + 2) | figure reference year 2025 differs from document year 2026 | no |
| `TIM-AR-2024` | Annual report | 2024 report (no fiscal end date or calendar basis stated); approved 5 March 2025; published 2025 | 21.6 | 2 (1 + 0 + 1) | figure reference year 2024 differs from document year 2025; no fiscal end date or calendar-year basis stated | yes |
| `VODAFONE-ESG-2025` | ESG addendum | Vodafone fiscal year 2025 (no end date stated; file name carries fy26); published 3 June 2025 | 18.6 | 2 (0 + 0 + 2) | fiscal year 2025 gives no end date; source file name carries fy26 | yes |
| `card:telefonica-cdp-climate-response-2026` | CDP questionnaire | Reporting year ended 31 December 2025; CDP 2026 cycle; published 2026 (year only) | 5.7 | 2 (2 + 0 + 0) | figure reference year 2025 differs from document year 2026 | no |
| `card:telekom-climate-transition-plan-2025` | Climate transition plan chapter | CR Report 2025 climate chapter (no reporting period end stated); cites 2023 and 2025 figures; published 2025 (year only) | 17.7 | 2 (2 + 0 + 0) | figure reference year 2023 differs from document year 2025; no reporting period end or calendar basis stated; chapter carries 2023 and 2025 figures | no |
| `CHUNGHWA-2025` | Sustainability report | Covering 2025 (no fiscal end date or calendar basis stated); published 2026 (year only) | 5.7 | 1 (1 + 0 + 0) | figure reference year 2025 differs from document year 2026; no fiscal end date or calendar-year basis stated | no |
| `DT-CR-2025` | Sustainability report | 2025 report (no fiscal period stated); published 2025 (year only) | 17.7 | 1 (0 + 0 + 1) | no fiscal end date or calendar-year basis stated | no |
| `KDDI-2025` | Integrated annual report | Fiscal year ended 31 March 2025 (FY25.3); published 2026 (year only) | 5.7 | 1 (1 + 0 + 0) | figure reference year 2025 differs from document year 2026 | no |
| `TELE2-2025` | Annual and sustainability report | Report for 2025 (no fiscal end date or calendar basis stated); published 2026 (year only) | 5.7 | 1 (1 + 0 + 0) | figure reference year 2025 differs from document year 2026; no fiscal end date or calendar-year basis stated | no |
| `TELENOR-2025` | Annual report | Report for 2025 (no fiscal end date or calendar basis stated); published 2026 (year only) | 5.7 | 1 (1 + 0 + 0) | figure reference year 2025 differs from document year 2026; no fiscal end date or calendar-year basis stated | no |
| `TELIA-AR-2025` | Annual report | Report for 2025 (no fiscal end date or calendar basis stated); published 2026 (year only) | 5.7 | 1 (1 + 0 + 0) | figure reference year 2025 differs from document year 2026; no fiscal end date or calendar-year basis stated | no |
| `card:telekom-cdp-climate-response-2025` | CDP questionnaire | Reporting year ended 30 December 2024 as printed; CDP 2025 cycle; export dated 27 March 2026 | 8.9 | 1 (1 + 0 + 0) | figure reference year 2024 differs from document year 2025 | no |

## Notes

- The two lists overlap: 5 entries are both older than 18 months and fiscally ambiguous. They are kept in both lists because the two flags ask different questions.
- A year-only publication date uses 1 July as the midpoint; month-only dates use day 15. A stated fiscal period end takes precedence over a year-only publication date when no month is given.
- This register proposes no refresh, replacement, deletion or new citation. It changes no corpus, ledger, source-card, bibliography or queue file.
