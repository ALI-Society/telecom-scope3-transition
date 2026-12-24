# Proposals for the twenty unsupported claim-check rows

**This is a proposal. No corpus sentence was changed in this pass. The owner decides each treatment.**

Date: 2026-12-24.

The source is the twenty `unsupported` rows in
[claim-check-queue.json](claim-check-queue.json): orders 17, 24, 26, 27, 46, 73,
86, 162, 167, 168, 172, 173, 175, 177, 182, 183, 184, 187, 274 and 317. Each
block below reads the current corpus sentence, quotes the held source at the
printed page, and proposes one of the three requested treatments: a better
locator, a narrower sentence, or removal. Where a sentence joins two ideas and
only one is supported, the treatment keeps the supported clause and says so.
The corpus wording is not edited here.

Orders 86 and 168 record earlier corpus corrections. Both current sentences now
carry the corrected citations, and the sources support them. Those two queue
records are closed as `supported`; their corpus sentences already stand and are
not changed. Order 274 has no proposed wording in this report: it records what
the guide prints and whether the owner-drafted claim is supported, and its queue
row is left untouched.

Page reads use printed page numbers. Where a held PDF offset differs, the PDF
page is stated. All cited held files were opened and read on 2026-12-24.

## Order 17

- **File and line:** `corpus/01-scopes-boundaries-consolidation.md:65`
- **Current sentence:** Contracts should state who measures and reports the energy. `[ITU-SUP57, Category 8]` `[NGMN-ESR, §2.2, p. 15]`
- **Quoted passage:** ITU-SUP57, Category 8, printed p. 53: “In addition to the contract outlining the allocation of emissions, it should also state that the entities deemed to ‘own’ any Scope 1 or 2 allocations agree to inform the other party of the emissions measured so they can report it under their Scope 3 footprint.” NGMN-ESR, §2.2, printed p. 15: “For more ease, the split can be mentioned on the legally binding contract between the lessor and the tenant.” and “For more accurate reporting, it is desirable for lessors to make metering provisions so that all operators using a shared site can get an accurate view of their own equipment energy consumption.”
- **Treatment:** Better locator. ITU-SUP57 printed p. 53 (read) states the contract should say the party that owns the Scope 1 or 2 allocation will inform the other party of measured emissions so it can report Scope 3; the existing citation has no page, so add `p. 53`.
- **Old text:**
```text
Contracts should state who measures and reports the energy. `[ITU-SUP57, Category 8]` `[NGMN-ESR, §2.2, p. 15]`
```
- **New text:**
```text
Contracts should state who measures and reports the energy. `[ITU-SUP57, Category 8, p. 53]` `[NGMN-ESR, §2.2, p. 15]`
```

## Order 24

- **File and line:** `corpus/02-scope3-categories.md:76`
- **Current sentence:** The supplier reports its own operational emissions in its Scope 1-2. `[GHGP-S3, §5.4]`
- **Quoted passage:** GHGP-S3, ch. 1, printed p. 5 (PDF p. 7): “The Corporate Standard classifies a company’s direct and indirect GHG emissions into three ‘scopes,’ and requires that companies account for and report all scope 1 emissions (i.e., direct emissions from owned or controlled sources) and all scope 2 emissions (i.e., indirect emissions from the generation of purchased energy consumed by the reporting company).” The cited §5.4, printed p. 31 (PDF p. 33), only says the categories are “designed to be mutually exclusive, such that, for any one reporting company, there is no double counting of emissions between categories.”
- **Treatment:** Better locator. The cited §5.4 does not describe a supplier’s Scope 1-2 inventory, while GHGP-S3 ch. 1 printed p. 5 (read) defines the reporting company’s Scope 1 direct emissions and Scope 2 purchased-energy emissions, so the citation moves to `[GHGP-S3, ch. 1, p. 5]`.
- **Old text:**
```text
The supplier reports its own operational emissions in its Scope 1-2. `[GHGP-S3, §5.4]`
```
- **New text:**
```text
The supplier reports its own operational emissions in its Scope 1-2. `[GHGP-S3, ch. 1, p. 5]`
```

## Order 26

- **File and line:** `corpus/02-scope3-categories.md:78`
- **Current sentence:** **Category 3 excludes the combustion emissions already in Scope 1 or 2.** It covers the upstream fuel chain and grid losses only. `[GHGP-S2, Appendix B, p. 96]`
- **Quoted passage:** GHGP-S2, Appendix B, printed p. 96 (PDF p. 98): “For an energy consumer, category 3 includes upstream emissions from fuel extraction and processing prior to its combustion (known as the cradle-to-gate emissions) as well as the energy consumed (e.g. ‘lost’) during transmission and distribution.” GHGP-S3, §5.5 Category 3, printed p. 41 (PDF p. 43): “Category 3 excludes emissions from the combustion of fuels or electricity consumed by the reporting company, since they are already included in scope 1 or scope 2. This category includes emissions related to the production of fuels and energy purchased and consumed by the reporting company in the reporting year that are not included in scope 1 or scope 2.”
- **Treatment:** Better locator. GHGP-S2 p. 96 (read) prints the upstream fuel chain and T&D losses, but the explicit exclusion of combustion emissions already in Scope 1 or 2 is printed in GHGP-S3 §5.5 Category 3 printed p. 41 (read), so add that locator and leave the sentence unchanged.
- **Old text:**
```text
**Category 3 excludes the combustion emissions already in Scope 1 or 2.** It covers the upstream fuel chain and grid losses only. `[GHGP-S2, Appendix B, p. 96]`
```
- **New text:**
```text
**Category 3 excludes the combustion emissions already in Scope 1 or 2.** It covers the upstream fuel chain and grid losses only. `[GHGP-S2, Appendix B, p. 96]` `[GHGP-S3, §5.5, Category 3, p. 41]`
```

## Order 27

- **File and line:** `corpus/02-scope3-categories.md:80`
- **Current sentence:** **Category 15 follows the money.** Equity and debt in joint ventures and funds belong there, not in Category 1. `[PCAF, Part A, "Attribution of emissions", p. 41]`
- **Quoted passage:** GHGP-S3, §5.5 Category 15, printed p. 51 (PDF p. 53): “This category includes scope 3 emissions associated with the reporting company’s investments in the reporting year, not already included in scope 1 or scope 2.” and “For purposes of GHG accounting, this standard divides financial investments into four types: •• Equity investments •• Debt investments •• Project finance •• Managed investments and client services”. Printed p. 52 (PDF p. 54): “Equity investments in joint ventures (Non-incorporated joint ventures/partnerships/operations), where partners have joint financial control” are accounted “in scope 3, category 15 (Investments)” when not in Scope 1 or 2. Printed p. 54 (PDF p. 56): “Investment and asset management (equity or fixed income funds managed on behalf of clients, using clients’ capital)”; “Companies may account for emissions from managed investments and client services in scope 3, category 15 (Investments)”; and “Debt investments (without known use of proceeds) … Companies may account for scope 1 and scope 2 emissions of the investee that occur in the reporting year in scope 3, category 15 (Investments).” The cited PCAF p. 41 only defines the attribution factor.
- **Treatment:** Better locator. GHGP-S3 §5.5 Category 15 printed pp. 51-52 and 54 (read) lists equity investments in joint ventures, debt investments, and equity or fixed income funds managed on behalf of clients in Category 15, and Category 1 printed p. 38 covers purchased goods and services not otherwise included in other categories, so replace the PCAF attribution locator with `[GHGP-S3, §5.5, Category 15, pp. 51-52, 54]`.
- **Old text:**
```text
**Category 15 follows the money.** Equity and debt in joint ventures and funds belong there, not in Category 1. `[PCAF, Part A, "Attribution of emissions", p. 41]`
```
- **New text:**
```text
**Category 15 follows the money.** Equity and debt in joint ventures and funds belong there, not in Category 1. `[GHGP-S3, §5.5, Category 15, pp. 51-52, 54]`
```

## Order 46

- **File and line:** `corpus/07-cat3-fuel-energy-related.md:79`
- **Current sentence:** Disclose how the boundary of the instrument interacts with losses. `[GHGP-S2, §7.5]`
- **Quoted passage:** GHGP-S2, Appendix B, printed p. 96 (PDF p. 98): “Companies should disclose which calculation method they are using to calculate and report T&D losses in scope 3 category 3, but do not need to ‘dual report’ this.” Printed p. 97 (PDF p. 99): “If companies, their suppliers, or other value chain partners have purchased energy attribute certificates to cover the quantity of grid losses, they can report this calculation based on the market-based method procedures in this Guidance. If not, companies should use the location-based method emission factors. Companies should also disclose which scope 2 results—location-based or market-based—they are using as the basis for calculating upstream fuel extraction and processing emissions.” The cited §7.5 printed pp. 63-65 (PDF pp. 65-67) covers market boundaries and certificate disclosure and does not mention losses.
- **Treatment:** Better locator. Appendix B printed pp. 96-97 (read) directly requires disclosure of the T&D loss calculation and of which scope 2 result—location-based or market-based—underpins upstream fuel emissions, so replace `§7.5` with `Appendix B, pp. 96-97`.
- **Old text:**
```text
Disclose how the boundary of the instrument interacts with losses. `[GHGP-S2, §7.5]`
```
- **New text:**
```text
Disclose how the boundary of the instrument interacts with losses. `[GHGP-S2, Appendix B, pp. 96-97]`
```

## Order 73

- **File and line:** `corpus/13-renewables-self-generation.md:68`
- **Current sentence:** The embodied emissions of panels, inverters, structures and batteries belong in Category 2 if capitalised, or Category 1 if expensed. `[GHGP-S3, §5.5, Categories 1-2]`
- **Quoted passage:** GHGP-S3, §5.5 Category 1, printed p. 38 (PDF p. 40): “Products include both goods (tangible products) and services (intangible products). This category includes emissions from all purchased goods and services not otherwise included in the other categories of upstream scope 3 emissions (i.e., category 2 through category 8).” Category 2, printed p. 39 (PDF p. 41): “In certain cases, there may be ambiguity over whether a particular purchased product is a capital good (to be reported in category 2) or a purchased good (to be reported in category 1). Companies should follow their own financial accounting procedures to determine whether to account for a purchased product as a capital good in this category or as a purchased good or service in category 1.”
- **Treatment:** Better locator. Categories 1 and 2 already carry the rule, and the pages that print the capitalised-versus-expensed distinction are printed pp. 38-39 (read), so add `pp. 38-39` to the existing locator.
- **Old text:**
```text
The embodied emissions of panels, inverters, structures and batteries belong in Category 2 if capitalised, or Category 1 if expensed. `[GHGP-S3, §5.5, Categories 1-2]`
```
- **New text:**
```text
The embodied emissions of panels, inverters, structures and batteries belong in Category 2 if capitalised, or Category 1 if expensed. `[GHGP-S3, §5.5, Categories 1-2, pp. 38-39]`
```

## Order 86

- **File and line:** `corpus/17-transition-plan-frameworks.md:32`
- **Current sentence:** The IFRS Foundation assumed responsibility for the TPT's disclosure-specific materials in 2024. `[IFRS-S2, June 2025 guidance, p. 2]`
- **Quoted passage:** IFRS S2 June 2025 guidance, printed p. 2 (PDF p. 2): “This document builds on the disclosure-specific material authored by the Transition Plan Taskforce (TPT). The IFRS Foundation assumed responsibility for this material in 2024 to reduce fragmentation in disclosures and enhance the quality and comparability of information provided by entities applying the requirements in IFRS S2.”
- **Treatment:** Close as `supported`; no corpus change. The current sentence carries the correction applied on 2026-12-14, which replaced TPT p. 21 with IFRS S2 June 2025 guidance p. 2; I read p. 2, and it states that the IFRS Foundation assumed responsibility for the TPT material in 2024.
- **Queue change:** verdict `unsupported` → `supported`; the reason names the correction and the page read. The quote and page stay as recorded.

## Order 162

- **File and line:** `corpus/24-data-centres-ai-demand.md:27`
- **Current sentence:** The customer's purchase of that service is Category 1. `[GHGP-S3, §5.5, Category 1]`
- **Quoted passage:** GHGP-S3, §5.5 Category 1, printed p. 38 (PDF p. 40): “Products include both goods (tangible products) and services (intangible products). This category includes emissions from all purchased goods and services not otherwise included in the other categories of upstream scope 3 emissions (i.e., category 2 through category 8).”
- **Treatment:** Better locator. Category 1 printed p. 38 (read) places purchased services in Category 1, so add `p. 38` to the existing locator.
- **Old text:**
```text
The customer's purchase of that service is Category 1. `[GHGP-S3, §5.5, Category 1]`
```
- **New text:**
```text
The customer's purchase of that service is Category 1. `[GHGP-S3, §5.5, Category 1, p. 38]`
```

## Order 167

- **File and line:** `corpus/24-data-centres-ai-demand.md:53`
- **Current sentence:** These streams are easy to omit when the reporting focus is electricity. `[GHGP-S3, §5.5, Category 3]`
- **Quoted passage:** GHGP-S3, §5.5 Category 3, printed p. 41 (PDF p. 43): “Category 3 excludes emissions from the combustion of fuels or electricity consumed by the reporting company, since they are already included in scope 1 or scope 2.” It defines the category and does not say these streams are easy to omit.
- **Treatment:** Removal. Category 3 printed p. 41 (read) defines upstream fuel and energy emissions and does not support the editorial claim that the streams are easy to omit; delete the sentence and its trailing citation, leaving the preceding sentences of the paragraph in place.
- **Text to delete:**
```text
These streams are easy to omit when the reporting focus is electricity. `[GHGP-S3, §5.5, Category 3]`
```

## Order 168

- **File and line:** `corpus/24-data-centres-ai-demand.md:57`
- **Current sentence:** The GHG Protocol does not permit depreciating those emissions over the asset's useful life; the emissions are counted once, in the year of acquisition. `[GHGP-S3, §5.5, Category 2, Box 5.4]`
- **Quoted passage:** GHGP-S3, §5.5 Category 2, Box 5.4, printed p. 39 (PDF p. 41): “For purposes of accounting for scope 3 emissions companies should not depreciate, discount, or amortize the emissions from the production of capital goods over time. Instead companies should account for the total cradle-to-gate emissions of purchased capital goods in the year of acquisition, the same way the company accounts for emissions from other purchased products in category 1.”
- **Treatment:** Close as `supported`; no corpus change. The current sentence carries the correction applied on 2026-12-14, which replaced Box 5.3 with Box 5.4; I read Box 5.4 on printed p. 39 (PDF p. 41), and it states the no-depreciation rule and accounting in the year of acquisition. Box 5.3, above it, contains definitions.
- **Queue change:** verdict `unsupported` → `supported`; the source page and reason now name Box 5.4 and printed p. 39 read. The quote stays as recorded.

## Order 172

- **File and line:** `corpus/24-data-centres-ai-demand.md:67`
- **Current sentence:** Disclose the allocation key, the reporting period and whether the provider's PCF covers the same boundary. `[GHGP-S3, §5.5, Category 1]` `[GHGP-S3, §7.3]`
- **Quoted passage:** GHGP-S3, §7.3, printed p. 75 (PDF p. 77): “Companies are required to report a description of the types and sources of data (including activity data, emission factors, and GWP values) used to calculate emissions, and the percentage of emissions calculated using data obtained from suppliers or other value chain partners (see chapter 11).” and “Companies are required to report a description of the data quality of reported emissions data (see chapter 11).” Category 1, printed p. 38 (PDF p. 40), defines purchased services as Category 1 but requires no allocation key, reporting period or provider PCF boundary disclosure.
- **Treatment:** Narrower sentence. §7.3 printed p. 75 (read) requires disclosure of the types and sources of data, the percentage from suppliers or value chain partners, and data quality, but not an allocation key, reporting period or PCF boundary match, so replace the three unsupported items with the printed requirement and keep only the §7.3 citation.
- **Old text:**
```text
Disclose the allocation key, the reporting period and whether the provider's PCF covers the same boundary. `[GHGP-S3, §5.5, Category 1]` `[GHGP-S3, §7.3]`
```
- **New text:**
```text
Disclose the types and sources of data used, including the percentage calculated from supplier or provider data, and the data quality of the result. `[GHGP-S3, §7.3]`
```

## Order 173

- **File and line:** `corpus/24-data-centres-ai-demand.md:69`
- **Current sentence:** Without that rule, the same megawatt-hour can appear in both parties' inventories or in neither. `[GHGP-ICT, ch. 2, §2.3]`
- **Quoted passage:** GHGP-ICT, ch. 2, §2.4.1, printed p. 2-9 (PDF p. 47): “Note: It is necessary to clearly document whether end-user equipment is included within the scope of the assessment, particularly if this is being carried out alongside a desktop managed services study to avoid the possibility of double counting.” Section 2.7, printed p. 2-15 (PDF p. 53), defines allocation of emissions from shared ICT equipment to the service being studied; neither section says the same megawatt-hour can appear in neither inventory.
- **Treatment:** Narrower sentence, split treatment. Keep the double-counting clause “the same megawatt-hour can appear in both parties’ inventories,” which the cited §2.4.1 printed p. 2-9 (read) addresses through its warning to document the boundary “to avoid the possibility of double counting,” and drop “or in neither”; update the locator from §2.3 to §2.4.1, p. 2-9.
- **Old text:**
```text
Without that rule, the same megawatt-hour can appear in both parties' inventories or in neither. `[GHGP-ICT, ch. 2, §2.3]`
```
- **New text:**
```text
Without that rule, the same megawatt-hour can appear in both parties' inventories. `[GHGP-ICT, ch. 2, §2.4.1, p. 2-9]`
```

## Order 175

- **File and line:** `corpus/24-data-centres-ai-demand.md:75`
- **Current sentence:** For cloud services, add the provider's allocation method and the share of the service used. `[EU-DC-2024, Annex II]` `[GHGP-S3, §7.3]`
- **Quoted passage:** EU-DC-2024, Annex II, printed p. 8 (PDF p. 8): “ANNEX II KEY PERFORMANCE INDICATORS TO BE MONITORED, GATHERED AND COMMUNICATED TO THE EUROPEAN DATABASE ON DATA CENTRES AND THE MEASUREMENT METHODOLOGIES … The following key performance indicators shall be monitored, gathered and communicated to the European database on data centres. 1. Energy and sustainability indicators”. Annex II printed pp. 8-14 lists energy, water, ICT capacity and traffic indicators and does not address cloud-service allocation methods. GHGP-S3 §7.3 printed pp. 75-77 defines data types, sources and quality indicators and does not require a provider’s allocation method or share of service used.
- **Treatment:** Removal. Neither EU-DC-2024 Annex II printed pp. 8-14 nor GHGP-S3 §7.3 printed pp. 75-77 (all read) requires or describes a cloud provider’s allocation method or share of service used, so delete the sentence and both citations; the preceding minimum-data sentences stay.
- **Text to delete:**
```text
For cloud services, add the provider's allocation method and the share of the service used. `[EU-DC-2024, Annex II]` `[GHGP-S3, §7.3]`
```

## Order 177

- **File and line:** `corpus/24-data-centres-ai-demand.md:79`
- **Current sentence:** A company can report such a metric internally, but should state those assumptions before comparing it across operators. `[GHGP-S3, §7.3]`
- **Quoted passage:** GHGP-S3, §7.3, printed p. 75 (PDF p. 77): “Companies are required to report a description of the types and sources of data (including activity data, emission factors, and GWP values) used to calculate emissions, and the percentage of emissions calculated using data obtained from suppliers or other value chain partners (see chapter 11).” and “Companies are required to report a description of the data quality of reported emissions data (see chapter 11).” Section 7.3 printed pp. 75-77 defines data quality indicators and primary and secondary data and does not address AI workload metrics or cross-operator comparison.
- **Treatment:** Removal. GHGP-S3 §7.3 printed pp. 75-77 (read) gives data-quality reporting requirements and neither prints nor supports the recommendation to state assumptions before comparing an AI metric across operators, so delete the sentence and its citation; the preceding AI measurement sentences stay.
- **Text to delete:**
```text
A company can report such a metric internally, but should state those assumptions before comparing it across operators. `[GHGP-S3, §7.3]`
```

## Order 182

- **File and line:** `corpus/24-data-centres-ai-demand.md:87`
- **Current sentence:** For AI, it also states the hardware mix, the assumed lifetime and whether training and inference are separated. `[GHGP-S3, ch. 11]` `[EU-DC-2024, Annex IV]`
- **Quoted passage:** GHGP-S3 ch. 11, printed p. 119 (PDF p. 121): “Companies shall publicly report the following information: •• A scope 1 and scope 2 emissions report in conformance with the GHG Protocol Corporate Standard •• Total scope 3 emissions reported separately by scope 3 category”. The chapter printed pp. 118-123 (PDF pp. 120-125) gives general Scope 3 reporting requirements and does not mention AI hardware mix, assumed lifetime, or separating training and inference. EU-DC-2024 Annex IV printed p. 16 (PDF p. 16): “ANNEX IV PUBLICLY AVAILABLE INFORMATION IN THE EUROPEAN DATABASE ON DATA CENTRES”; printed pp. 16-17 list aggregated public indicators and do not mention AI.
- **Treatment:** Removal. GHGP-S3 ch. 11 printed pp. 118-123 and EU-DC-2024 Annex IV printed pp. 16-17 (all read) do not state the AI-specific hardware mix, assumed lifetime or training-versus-inference separation, so delete the sentence and both citations; the preceding disclosure sentence stays.
- **Text to delete:**
```text
For AI, it also states the hardware mix, the assumed lifetime and whether training and inference are separated. `[GHGP-S3, ch. 11]` `[EU-DC-2024, Annex IV]`
```

## Order 183

- **File and line:** `corpus/24-data-centres-ai-demand.md:91`
- **Current sentence:** PUE captures some of this, but not the carbon intensity of the grid or the embodied emissions of the equipment. `[ISO-IEC-30134-2, §3.1.2]` `[EU-DC-2024, Annex III]`
- **Quoted passage:** EU-DC-2024, Annex III, printed p. 15 (PDF p. 15): “Power Usage Effectiveness (PUE) EDC and EIT, as both defined in Annex II, shall be used to calculate the PUE of a data centre: PUE = EDC/EIT;” and the following formulas for WUE, ERF and REF. Annex III printed p. 15 prints no statement about what PUE omits, including grid carbon intensity or embodied equipment emissions. ISO-IEC-30134-2 is metadata-only (no file held).
- **Treatment:** Narrower sentence, split treatment. Keep the first clause “PUE captures some of this” with `[EU-DC-2024, Annex III]`, because Annex III printed p. 15 (read) defines the PUE formula for data-centre energy over IT energy; drop the unsupported second clause about carbon intensity and embodied emissions and drop the unread ISO metadata-only citation.
- **Old text:**
```text
PUE captures some of this, but not the carbon intensity of the grid or the embodied emissions of the equipment. `[ISO-IEC-30134-2, §3.1.2]` `[EU-DC-2024, Annex III]`
```
- **New text:**
```text
PUE captures some of this. `[EU-DC-2024, Annex III]`
```

## Order 184

- **File and line:** `corpus/24-data-centres-ai-demand.md:93`
- **Current sentence:** Hardware lifetime extension, refurbishment and reuse reduce annual embodied emissions; the accounting treatment depends on whether the asset is owned or purchased as a service. `[GHGP-S3, §5.5, Category 2]`
- **Quoted passage:** GHGP-S3, §5.5 Category 2, printed p. 39 (PDF p. 41): “In certain cases, there may be ambiguity over whether a particular purchased product is a capital good (to be reported in category 2) or a purchased good (to be reported in category 1). Companies should follow their own financial accounting procedures to determine whether to account for a purchased product as a capital good in this category or as a purchased good or service in category 1.” Category 1, printed p. 38 (PDF p. 40), covers products including services (intangible products) purchased by the reporting company. Neither page mentions lifetime extension, refurbishment or reuse reducing annual embodied emissions.
- **Treatment:** Narrower sentence, split treatment. Keep the second clause “The accounting treatment depends on whether the asset is owned or purchased as a service,” supported by the Categories 1-2 distinction on printed pp. 38-39 (read); drop the unsupported first clause about lifetime extension, refurbishment and reuse; cite Categories 1-2, pp. 38-39.
- **Old text:**
```text
Hardware lifetime extension, refurbishment and reuse reduce annual embodied emissions; the accounting treatment depends on whether the asset is owned or purchased as a service. `[GHGP-S3, §5.5, Category 2]`
```
- **New text:**
```text
The accounting treatment depends on whether the asset is owned or purchased as a service. `[GHGP-S3, §5.5, Categories 1-2, pp. 38-39]`
```

## Order 187

- **File and line:** `corpus/24-data-centres-ai-demand.md:101`
- **Current sentence:** Report the operational, embodied and upstream parts separately. `[ISO-IEC-30134-2, §3.1.2]` `[GHGP-S3, §5.5, Category 2]` `[GHGP-S3, §5.5, Category 3]`
- **Quoted passage:** GHGP-S3, §5.4, printed p. 31 (PDF p. 33): “The categories are designed to be mutually exclusive, such that, for any one reporting company, there is no double counting of emissions between categories.” and “Companies are required to report scope 3 emissions by scope 3 category.” Category 2, printed p. 39 (PDF p. 41): “This category includes all upstream (i.e., cradle-to-gate) emissions from the production of capital goods purchased or acquired by the reporting company in the reporting year.” Category 3, printed p. 41 (PDF p. 43): “This category includes emissions related to the production of fuels and energy purchased and consumed by the reporting company in the reporting year that are not included in scope 1 or scope 2.” ISO-IEC-30134-2 is metadata-only (no file held).
- **Treatment:** Narrower sentence, split treatment. Keep the supported clause “Report the embodied and upstream parts separately” because §5.4 printed p. 31 requires reporting by scope 3 category and Categories 2 and 3 printed pp. 39 and 41 define embodied capital-goods and upstream fuel and energy emissions; drop “operational,” because operational emissions are Scope 1 or 2, not a Scope 3 category, and drop the unread ISO citation.
- **Old text:**
```text
Report the operational, embodied and upstream parts separately. `[ISO-IEC-30134-2, §3.1.2]` `[GHGP-S3, §5.5, Category 2]` `[GHGP-S3, §5.5, Category 3]`
```
- **New text:**
```text
Report the embodied and upstream parts separately. `[GHGP-S3, §5.4, p. 31]` `[GHGP-S3, §5.5, Categories 2-3, pp. 39, 41]`
```

## Order 274

- **File and line:** `corpus/03-data-quality-uncertainty.md:51`
- **Current sentence:** A supplier-specific footprint with a truncated boundary can be worse than a well-matched industry average. `[GHGP-S3-GUIDE, "Box [1.1]"]` Judge specificity and accuracy separately.
- **Source pages read:** GHGP-S3-GUIDE printed pp. 11-12 (PDF pp. 11-12). These pages are in the Introduction. Printed p. 11 is headed “Selecting calculation methods” and printed pp. 11-12 are headed “Screening to prioritize data collection”; “Data quality” is a criterion bullet on p. 11, not a section heading.
- **Quoted passage:** Printed p. 11: “In general, more specific methods yield higher quality scope 3 emissions data whereas less specific methods yield lower quality scope 3 emissions data. However, the more specific methods are often more time and labor intensive. The best method for each category depends on factors described below.” Printed p. 11: “Companies should begin by conducting a screening process, using less specific data, to determine the size of GHG emissions in each of the 15 categories.” Printed p. 12: “Conversely, it may choose to rely on relatively less accurate data for activities that are expected to have insignificant emissions or where accurate data is difficult to obtain.” Printed p. 12: “Note that to facilitate the initial screening, companies can use the less specific calculation methods listed for each category (i.e., the methods at the bottom of the decision trees). … More specific methods can be applied later to priority categories.”
- **Treatment:** No proposed wording; the row is left untouched. The owner-drafted claim is partly supported: the first part—that the guide does not treat more specific data as always better—is supported by the ranking “in general” and the statement that the best method depends on factors, with less specific data used for screening and less accurate data accepted for insignificant or difficult activities. The second part—that specificity and accuracy must be judged separately—is not supported: pp. 11-12 do not state that separate judgement, and they link specificity to quality “in general” and use “more precise” and “more accurate” in parallel. No old or new text block is proposed here.

## Order 317

- **File and line:** `corpus/10-cat11-use-of-sold-products.md:76`
- **Current sentence:** The Joint Research Centre's baseline found 77.2 kgCO2e per device over 4.5 years, with materials and manufacturing at about 76% and use at about 11%. `[CORDELLA-2021, §3.1.1, Figure 2]`
- **Quoted passage:** CORDELLA-2021, §3.1.1, printed p. 455 (PDF p. 8): “A CF of 77.2 kg CO2,eq over 4.5 years (equivalent to 17.2 kg CO2,eq/year) was quantified. Figure 2 shows the breakdown of the CF by life cycle stage: the main contribution comes from the BoM (62%), followed by device assembly (16%), distribution (11%), and use (11%).” Printed p. 456 (PDF p. 9): “Results are also in line with the literature in highlighting the important contribution of materials and manufacturing processes to the CF of smartphones (78% for BL).” BoM 62% plus device assembly 16% is 78%, not about 76%.
- **Treatment:** Narrower sentence. The article printed pp. 455-456 (read) prints 77.2 kgCO2e over 4.5 years, 11% use, and 78% materials and manufacturing (BoM 62% plus assembly 16%), so change only “about 76%” to “about 78%” and leave the rest of the sentence and citation in place.
- **Old text:**
```text
The Joint Research Centre's baseline found 77.2 kgCO2e per device over 4.5 years, with materials and manufacturing at about 76% and use at about 11%. `[CORDELLA-2021, §3.1.1, Figure 2]`
```
- **New text:**
```text
The Joint Research Centre's baseline found 77.2 kgCO2e per device over 4.5 years, with materials and manufacturing at about 78% and use at about 11%. `[CORDELLA-2021, §3.1.1, Figure 2]`
```
