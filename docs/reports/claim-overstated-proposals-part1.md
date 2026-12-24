# Proposals for the first twenty-six overstated claim-check rows (part one)

**This is a proposal. It covers the first twenty-six `overstated` rows in queue order. Part two follows. No corpus sentence was changed in this pass. The owner decides.**

Date: 2026-12-24.

The source is the first twenty-six `overstated` rows in
[claim-check-queue.json](claim-check-queue.json), in queue order: orders 15, 30,
32, 33, 43, 51, 60, 67, 69, 72, 74, 77, 81, 83, 87, 88, 91, 94, 100, 101, 102,
107, 108, 123, 124 and 125. The queue has 55 `overstated` rows; part two covers
the rest.

Each block below gives the corpus sentence, the held source passage at its
printed page, what precisely is overstated, and the exact old and new text.
Wording is narrowed only where needed. Where only the citation or locator was
wrong, the block gives a locator fix instead. Five rows already carry the
needed locator correction in the corpus and need no further change (orders 33,
77, 88, 94 and 100). The counts in this part are 15 narrower wordings, 6
locator fixes and 5 already-corrected rows. The corpus wording is not edited
here.

Page reads use printed page numbers. Where a held PDF offset differs, the PDF
page is stated. For the DESNZ workbook, the unit is worksheet and row because
the workbook has no printed pages. All cited held files were opened and read on
2026-12-24.

## Order 15

- **File and line:** `corpus/01-scopes-boundaries-consolidation.md:41`
- **Current sentence:** The Corporate Standard requires the consolidation approach to be disclosed together with the inventory. `[GHGP-CORP, ch. 9]`
- **Quoted passage:** GHGP-CORP, ch. 9, printed p. 63 (PDF p. 65): “A public GHG emissions report that is in accordance with the GHG Protocol Corporate Standard shall include the following information: DESCRIPTION OF THE COMPANY AND INVENTORY BOUNDARY • An outline of the organizational boundaries chosen, including the chosen consolidation approach.”
- **What is overstated:** Nothing in the wording; only the citation was wrong in the pre-correction text, and the current ch. 9 locator still lacks the printed page p. 63.
- **Treatment:** Locator fix only. Add `p. 63` to the existing chapter locator; the sentence stands.
- **Old text:**
```text
The Corporate Standard requires the consolidation approach to be disclosed together with the inventory. `[GHGP-CORP, ch. 9]`
```
- **New text:**
```text
The Corporate Standard requires the consolidation approach to be disclosed together with the inventory. `[GHGP-CORP, ch. 9, p. 63]`
```

## Order 30

- **File and line:** `corpus/03-data-quality-uncertainty.md:31`
- **Current sentence:** The standard provides an example scoring rubric in Box 7.2: data from the same technology, less than three years old, from the same area, covering all relevant sites and verified by measurement scores best; data from a different technology, older than ten years or from a different area scores worst. `[GHGP-S3, §7.3]`
- **Quoted passage:** GHGP-S3, §7.3, Box 7.2, printed p. 77 (PDF p. 79): “Very good — Data generated using the same technology; Data with less than 3 years of difference; Data from the same area; Data from all relevant sites over an adequate time period to even out normal fluctuations; Verified data based on measurements. Fair — Data generated using a different technology; Data with less than 10 years of difference; Data from a different area. Poor — Data where technology is unknown; Data with more than 10 years of difference or the age of the data are unknown; Data from an area that is unknown.”
- **What is overstated:** The worst-grade label is too broad: a different technology or a different area scores Fair, not worst; only data older than ten years or of unknown age scores Poor.
- **Treatment:** Narrower wording. Correct the grades so the fair cases and poor cases match Box 7.2; keep the citation unchanged.
- **Old text:**
```text
The standard provides an example scoring rubric in Box 7.2: data from the same technology, less than three years old, from the same area, covering all relevant sites and verified by measurement scores best; data from a different technology, older than ten years or from a different area scores worst. `[GHGP-S3, §7.3]`
```
- **New text:**
```text
The standard provides an example scoring rubric in Box 7.2: data from the same technology, less than three years old, from the same area, covering all relevant sites and verified by measurement scores best; data from a different technology or from a different area scores fair, and data older than ten years scores poor. `[GHGP-S3, §7.3]`
```

## Order 32

- **File and line:** `corpus/04-emission-factors.md:56`
- **Current sentence:** These belong in Category 3, not in the Scope 1 or Scope 2 totals. `[DESNZ-2026, "WTT- UK electricity" and "WTT- fuels" worksheets]`
- **Quoted passage:** DESNZ-2026, worksheet `WTT- UK electricity`, rows 4-7: “Scope: Scope 3” and “Well-to-tank (WTT) conversion factors for UK electricity should be used to report the Scope 3 emissions of extraction, refining and transportation of primary fuels before their use in the generation of electricity.” Worksheet `WTT- fuels`, rows 4-7: “Scope: Scope 3” and “Well-to-tank (WTT) fuels conversion factors should be used to account for the upstream Scope 3 emissions associated with extraction, refining and transportation of the raw fuel sources to an organisation’s site (or asset), prior to combustion.”
- **What is overstated:** The specific category label is unsupported by the cited workbook: both sheets print `Scope: Scope 3` and do not print `Category 3`.
- **Treatment:** Narrower wording. Change only `Category 3` to the `Scope 3` the sheets print; keep the citation unchanged.
- **Old text:**
```text
These belong in Category 3, not in the Scope 1 or Scope 2 totals. `[DESNZ-2026, "WTT- UK electricity" and "WTT- fuels" worksheets]`
```
- **New text:**
```text
These belong in Scope 3, not in the Scope 1 or Scope 2 totals. `[DESNZ-2026, "WTT- UK electricity" and "WTT- fuels" worksheets]`
```

## Order 33

- **File and line:** `corpus/04-emission-factors.md:100`
- **Current sentence:** Report both where the market offers instruments. `[GHGP-S2, §1.5.1, p. 8]`
- **Quoted passage:** GHGP-S2, §1.5.1, printed p. 8 (PDF p. 10): “Companies with any operations in markets providing product or supplier-specific data in the form of contractual instruments shall report scope 2 emissions in two ways and label each result according to the method: one based on the location-based method, and one based on the market-based method.”
- **What is overstated:** Nothing in the current wording once §1.5.1 p. 8 is cited; only the original citation to §7.4 was wrong, and the current sentence already carries the corrected locator.
- **Treatment:** No further change; locator fix already applied in the corpus. The current p. 8 citation is the requirement and the market condition.
- **Old text:**
```text
Report both where the market offers instruments. `[GHGP-S2, §1.5.1, p. 8]`
```
- **New text (unchanged):**
```text
Report both where the market offers instruments. `[GHGP-S2, §1.5.1, p. 8]`
```

## Order 43

- **File and line:** `corpus/07-cat3-fuel-energy-related.md:26`
- **Current sentence:** Upstream emissions of electricity sold to tenants or customers, where the company resells electricity. `[GHGP-S3, §5.5, Category 3]` `[ITU-SUP57, Category 3]`
- **Quoted passage:** GHGP-S3, §5.5 Category 3, Table 5.5 row d, printed p. 41 (PDF p. 43): “Generation of purchased electricity that is sold to end users — Generation of electricity, steam, heating, and cooling that is purchased by the reporting company and sold to end users — reported by utility company or energy retailer” and “Applicable to utility companies and energy retailers.” ITU-SUP57, Category 3, printed p. 25: “generation of purchased electricity that is sold to end users ... reported by utility company or energy retailer only”.
- **What is overstated:** The scope is wider than the source: Table 5.5 and ITU-SUP57 limit this resale activity to utility companies and energy retailers, while the sentence says any company that resells electricity.
- **Treatment:** Narrower wording. Limit the actor to a utility company or energy retailer and add Table 5.5 to the GHGP-S3 citation.
- **Old text:**
```text
Upstream emissions of electricity sold to tenants or customers, where the company resells electricity. `[GHGP-S3, §5.5, Category 3]` `[ITU-SUP57, Category 3]`
```
- **New text:**
```text
Upstream emissions of electricity sold to tenants or customers by a utility company or energy retailer. `[GHGP-S3, §5.5, Category 3, Table 5.5]` `[ITU-SUP57, Category 3]`
```

## Order 51

- **File and line:** `corpus/08-other-upstream.md:112`
- **Current sentence:** Without it, emissions can disappear between lessor and lessee. `[NGMN-ESR, §2.2, p. 15]`
- **Quoted passage:** NGMN-ESR, §2.2, printed p. 15: “For more ease, the split can be mentioned on the legally binding contract between the lessor and the tenant. In this case, such split emissions should not be counted in scopes 1 and 2 for the tower company, but in scope 3.8 ‘upstream leased assets’ for the operator”.
- **What is overstated:** The causal consequence is wider than the page: the page says the split can be stated in the contract and allocates those emissions to the operator’s Category 8, but it does not say emissions can disappear between the parties.
- **Treatment:** Narrower wording. Replace the unsupported disappearance consequence with what the page says the lease does if the clause is absent; keep the citation.
- **Old text:**
```text
Without it, emissions can disappear between lessor and lessee. `[NGMN-ESR, §2.2, p. 15]`
```
- **New text:**
```text
Without it, the lease does not state the split. `[NGMN-ESR, §2.2, p. 15]`
```

## Order 60

- **File and line:** `corpus/10-cat11-use-of-sold-products.md:37`
- **Current sentence:** The GHG Protocol ICT Sector Guidance treats a telecommunications network service as a product system with a functional unit and a defined boundary, which is the right frame when equipment is sold to another operator. `[GHGP-ICT, ch. 2, §2.3]`
- **Quoted passage:** GHGP-ICT, ch. 2, printed p. 2-5 (PDF p. 43): “This chapter forms part of the ICT Sector Guidance, built on the Greenhouse Gas Protocol Product Life Cycle Accounting and Reporting Standard (Product Standard) and covers telecommunications network services (TNS).” and “The chapter provides guidance on the following key items: Establishing the scope of TNS; Defining the functional unit; Boundary setting (including defining TNS life cycle stages and elements)”. Printed p. 2-7 (PDF p. 45): “2.3 Establishing the scope of a TNS GHG inventory” and “2.3.1 Defining the functional unit”.
- **What is overstated:** The evaluation is wider than the page: the page supports the TNS product-system, functional-unit and boundary method, but it does not say that method is the right frame when equipment is sold to another operator.
- **Treatment:** Narrower wording. Keep the supported method clause and delete the unsupported evaluation about selling equipment to another operator; keep the citation.
- **Old text:**
```text
The GHG Protocol ICT Sector Guidance treats a telecommunications network service as a product system with a functional unit and a defined boundary, which is the right frame when equipment is sold to another operator. `[GHGP-ICT, ch. 2, §2.3]`
```
- **New text:**
```text
The GHG Protocol ICT Sector Guidance treats a telecommunications network service as a product system with a functional unit and a defined boundary. `[GHGP-ICT, ch. 2, §2.3]`
```

## Order 67

- **File and line:** `corpus/12-network-energy-efficiency.md:23`
- **Current sentence:** Efficiency is the main reason operational emissions have decoupled from traffic growth: between 2019 and 2024, mobile connections rose 10% and data traffic more than quadrupled, while operational emissions fell 13%. `[GSMA-MNZ-2026, Executive summary, p. 3]`
- **Quoted passage:** GSMA-MNZ-2026, Executive summary, printed p. 3 (PDF p. 5): “Between 2019 and 2024, operators cut emissions by 13% even as mobile connections rose 10% and data traffic more than quadrupled.” and “Energy efficiency and renewables are cutting energy costs and carbon emissions.” and “Renewable energy continues to be the main driver of emission reductions.”
- **What is overstated:** The causal link is wrong: the page names renewable energy as the main driver of emission reductions and says efficiency and renewables both cut emissions; it does not say efficiency is the main reason for the decoupling.
- **Treatment:** Narrower wording. Keep the measured figures and delete the unsupported efficiency-as-main-reason clause; keep the citation.
- **Old text:**
```text
Efficiency is the main reason operational emissions have decoupled from traffic growth: between 2019 and 2024, mobile connections rose 10% and data traffic more than quadrupled, while operational emissions fell 13%. `[GSMA-MNZ-2026, Executive summary, p. 3]`
```
- **New text:**
```text
Between 2019 and 2024, mobile connections rose 10% and data traffic more than quadrupled, while operational emissions fell 13%. `[GSMA-MNZ-2026, Executive summary, p. 3]`
```

## Order 69

- **File and line:** `corpus/12-network-energy-efficiency.md:83`
- **Current sentence:** Report Scope 2 both location-based and market-based. `[GHGP-S2, §1.5.1, p. 8]`
- **Quoted passage:** GHGP-S2, §1.5.1, printed p. 8 (PDF p. 10): “Companies with any operations in markets providing product or supplier-specific data in the form of contractual instruments shall report scope 2 emissions in two ways and label each result according to the method: one based on the location-based method, and one based on the market-based method.”
- **What is overstated:** The scope is wider than the source: the requirement applies to companies with operations in markets providing product or supplier-specific data in the form of contractual instruments, not unconditionally.
- **Treatment:** Narrower wording. Add the source’s market condition to the sentence; keep the citation.
- **Old text:**
```text
Report Scope 2 both location-based and market-based. `[GHGP-S2, §1.5.1, p. 8]`
```
- **New text:**
```text
Report Scope 2 both location-based and market-based where the market provides contractual instruments. `[GHGP-S2, §1.5.1, p. 8]`
```

## Order 72

- **File and line:** `corpus/13-renewables-self-generation.md:58`
- **Current sentence:** If no residual mix is available, disclose the proxy used and the risk of double counting. `[GHGP-S2, §7.5, criterion 8]`
- **Quoted passage:** GHGP-S2, §7.5, criterion 8, printed p. 65 (PDF p. 67): “If a residual mix is not currently available, companies shall disclose that an adjusted emissions factor is not available or has not been estimated to account for voluntary purchases and this may result in double counting between electricity consumers.” and “Reporters may provide other information about the magnitude of this error, where it is available”.
- **What is overstated:** The requirement is misstated: the page requires disclosure that an adjusted factor is unavailable or not estimated and that double counting may result; it does not require disclosure of a proxy used.
- **Treatment:** Narrower wording. Replace the proxy disclosure with the adjusted-factor and double-counting disclosure the page requires, and add p. 65 to the citation.
- **Old text:**
```text
If no residual mix is available, disclose the proxy used and the risk of double counting. `[GHGP-S2, §7.5, criterion 8]`
```
- **New text:**
```text
If no residual mix is available, disclose that an adjusted emissions factor is not available or has not been estimated, and that this may result in double counting. `[GHGP-S2, §7.5, criterion 8, p. 65]`
```

## Order 74

- **File and line:** `corpus/13-renewables-self-generation.md:82`
- **Current sentence:** The share is rising, but most electricity is still grid electricity, so location-based emissions remain the physical reality. `[GSMA-MNZ-2026, Executive summary, p. 3]`
- **Quoted passage:** GSMA-MNZ-2026, Executive summary, printed p. 3 (PDF p. 5): “The share of operators’ electricity from renewables has more than doubled from 10% in 2019 to 24% in 2024.” and “Renewable energy continues to be the main driver of emission reductions.”
- **What is overstated:** The causal and general conclusion is wider than the page: the 24% share supports that the renewable share is rising, but the page does not say most electricity is still grid electricity or that location-based emissions are the physical reality.
- **Treatment:** Narrower wording. Keep the printed share figures and delete the unsupported grid-majority and physical-reality conclusions; keep the citation.
- **Old text:**
```text
The share is rising, but most electricity is still grid electricity, so location-based emissions remain the physical reality. `[GSMA-MNZ-2026, Executive summary, p. 3]`
```
- **New text:**
```text
The share is rising: operators' electricity from renewables rose from 10% in 2019 to 24% in 2024. `[GSMA-MNZ-2026, Executive summary, p. 3]`
```

## Order 77

- **File and line:** `corpus/14-circular-economy.md:66`
- **Current sentence:** ITU-T L.1024 estimates that extending the lifetime of desktops, laptops and Wi-Fi modems by five years could avoid 80–160 MtCO2e globally, and that reusing all Wi-Fi modems produced could avoid around 10–20 MtCO2e per year. `[ITU-L1024, Tables 29-30, p. 20]`
- **Quoted passage:** ITU-T L.1024, printed p. 20 (PDF p. 26): “As shown in Table 29, annually emissions of around 10-20 Mt CO2e can be avoided globally by reusing all modems (Wi-Fi) produced.” and “In summary, emissions of 80 to 160 Mt CO2e can be avoided by extending the lifetime of desktops, laptops and modems (Wi-Fi) by 5 years.”
- **What is overstated:** Nothing in the current wording or locator; only the original citation was wrong (p. 26 was the PDF page), and the current sentence already carries the corrected printed page p. 20.
- **Treatment:** No further change; locator fix already applied in the corpus. The sentence matches the printed passage.
- **Old text:**
```text
ITU-T L.1024 estimates that extending the lifetime of desktops, laptops and Wi-Fi modems by five years could avoid 80–160 MtCO2e globally, and that reusing all Wi-Fi modems produced could avoid around 10–20 MtCO2e per year. `[ITU-L1024, Tables 29-30, p. 20]`
```
- **New text (unchanged):**
```text
ITU-T L.1024 estimates that extending the lifetime of desktops, laptops and Wi-Fi modems by five years could avoid 80–160 MtCO2e globally, and that reusing all Wi-Fi modems produced could avoid around 10–20 MtCO2e per year. `[ITU-L1024, Tables 29-30, p. 20]`
```

## Order 81

- **File and line:** `corpus/15-supplier-engagement.md:101`
- **Current sentence:** Under V1.3.1, the SBTi accepts supplier engagement targets as a route to cover Scope 3 emissions, provided the target meets the applicable coverage threshold and timeframe. `[SBTI-CNZS, C6, p. 36; C17, p. 38]`
- **Quoted passage:** SBTi Corporate Net-Zero Standard V1.3.2, C23, printed p. 40 (PDF p. 40): “*C23 – Supplier or customer engagement targets: Near-term targets to drive the adoption of science-based emission reduction targets by their corporate suppliers and/or customers shall meet the following requirements:” and “Formulation: Companies shall provide information in the target language on what percentage of emissions from relevant upstream and/or downstream categories is covered by the engagement target or, if that information is not available, what percentage of annual procurement spend is covered by the target.” and “Timeframe: Engagement targets shall be fulfilled within a maximum of 5 years from the date the company’s target is submitted to the SBTi for validation.”
- **What is overstated:** The version is wrong and the wording is broader than C23: the held standard is V1.3.2, and C23 requires the target to state the share of emissions or procurement spend covered and to be met within five years; C17 covers target year, not supplier engagement.
- **Treatment:** Narrower wording and locator fix. Change V1.3.1 to V1.3.2, state the C23 formulation and five-year timeframe, and replace the C6/C17 locator with C23 p. 40.
- **Old text:**
```text
Under V1.3.1, the SBTi accepts supplier engagement targets as a route to cover Scope 3 emissions, provided the target meets the applicable coverage threshold and timeframe. `[SBTI-CNZS, C6, p. 36; C17, p. 38]`
```
- **New text:**
```text
Under V1.3.2, the SBTi accepts supplier engagement targets as a route to cover Scope 3 emissions, provided the target states the share of emissions or procurement spend covered and is met within five years. `[SBTI-CNZS, C23, p. 40]`
```

## Order 83

- **File and line:** `corpus/16-target-setting-sbti.md:50`
- **Current sentence:** For almost every telecom operator, Scope 3 is far above 40% of the total, so a Scope 3 target is mandatory. `[GSMA-MNZ-2026, Executive summary, p. 3]`
- **Quoted passage:** GSMA-MNZ-2026, Executive summary, printed p. 3 (PDF p. 5): “Operational emissions (Scope 1 and 2) account for around a quarter of the industry’s overall carbon footprint, with the remaining three-quarters coming from its value chain (Scope 3).” SBTi Corporate Net-Zero Standard V1.3.2, C4, printed p. 35 (PDF p. 35): “C4 – Scope 3: If a company’s relevant scope 3 emissions are 40% or more of total scope 1, 2, and 3 emissions, they shall be included in near-term science-based targets.”
- **What is overstated:** The generality and modal claim are wider than the sources: GSMA prints an industry average of about three-quarters Scope 3, not that almost every operator is far above 40%, and the 40% rule is SBTi C4’s requirement to include Scope 3 in near-term targets, not a GSMA statement on p. 3.
- **Treatment:** Narrower wording and locator fix. Replace the “almost every operator” generality with the industry average and the C4 rule, and add SBTi C4 p. 35 to the citation.
- **Old text:**
```text
For almost every telecom operator, Scope 3 is far above 40% of the total, so a Scope 3 target is mandatory. `[GSMA-MNZ-2026, Executive summary, p. 3]`
```
- **New text:**
```text
Scope 3 is about three-quarters of the industry's carbon footprint, and the SBTi requires a near-term Scope 3 target when Scope 3 is 40% or more of a company's total emissions. `[GSMA-MNZ-2026, Executive summary, p. 3; SBTI-CNZS, C4, p. 35]`
```

## Order 87

- **File and line:** `corpus/17-transition-plan-frameworks.md:54`
- **Current sentence:** The standard does not mandate that a company have a transition plan; it requires disclosure of any plan it has. `[IFRS-S2, para. 14(a)(iv), p. 9]`
- **Quoted passage:** IFRS S2 para. 14(a)(iv), printed p. 9 (PDF p. 10): “(iv) any climate-related transition plan the entity has, including information about key assumptions used in developing its transition plan, and dependencies on which the entity’s transition plan relies”. TPT Disclosure Framework, appendix, printed p. 38: “IFRS S2 does not require an entity to have a transition plan. However, it requires disclosure of any transition plan the entity has developed.”
- **What is overstated:** Nothing in the wording; the locator is incomplete for the no-mandate half. IFRS S2 p. 9 prints the disclosure of any plan the entity has, and TPT p. 38 states explicitly that IFRS S2 does not require an entity to have a plan.
- **Treatment:** Locator fix only. The current p. 9 correction is right; add TPT p. 38 so both clauses have a printed basis.
- **Old text:**
```text
The standard does not mandate that a company have a transition plan; it requires disclosure of any plan it has. `[IFRS-S2, para. 14(a)(iv), p. 9]`
```
- **New text:**
```text
The standard does not mandate that a company have a transition plan; it requires disclosure of any plan it has. `[IFRS-S2, para. 14(a)(iv), p. 9; TPT, p. 38]`
```

## Order 88

- **File and line:** `corpus/17-transition-plan-frameworks.md:56`
- **Current sentence:** The guidance builds on the TPT disclosure materials and adapts them for global application. `[IFRS-S2, June 2025 guidance, p. 2]`
- **Quoted passage:** IFRS S2 June 2025 guidance, printed p. 2 (PDF p. 2): “This document is intended to support the ISSB global baseline of sustainability-related financial disclosures.” and “This document builds on the disclosure-specific material authored by the Transition Plan Taskforce (TPT). The IFRS Foundation assumed responsibility for this material in 2024 to reduce fragmentation in disclosures and enhance the quality and comparability of information provided by entities applying the requirements in IFRS S2.”
- **What is overstated:** Nothing in the current wording or locator; only the original citation to p. 11 was wrong, and the current sentence already carries the corrected printed page p. 2.
- **Treatment:** No further change; locator fix already applied in the corpus. The p. 2 passage states the TPT basis and the global baseline.
- **Old text:**
```text
The guidance builds on the TPT disclosure materials and adapts them for global application. `[IFRS-S2, June 2025 guidance, p. 2]`
```
- **New text (unchanged):**
```text
The guidance builds on the TPT disclosure materials and adapts them for global application. `[IFRS-S2, June 2025 guidance, p. 2]`
```

## Order 91

- **File and line:** `corpus/19-measurement-workflow.md:100`
- **Current sentence:** L.1420 aggregates LCA results at organisational level, so per-network results can be summed under the organisational boundary and period instead of being re-estimated at each site. `[ITU-L1420, §7.2]`
- **Quoted passage:** ITU-T L.1420, §7.2, printed p. 5 (PDF p. 11): “When the selected product systems have been assessed as described above, the result needs to be aggregated to an organizational level.” §8.8.5, printed p. 16 (PDF p. 22): “If reported emissions including scope 3 are intended to be used for aggregation purposes to indicate the total input at a sector level, it must be understood that such an aggregation cannot give an accurate estimate.”
- **What is overstated:** The causal inference is wider than the recommendation: §7.2 requires aggregation to an organizational level, and §8.8.5 warns that sector-level aggregation cannot give an accurate estimate; no cited page says per-network results can be summed instead of being re-estimated at each site.
- **Treatment:** Narrower wording. Replace the unsupported summing inference with the §7.2 aggregation rule and the §8.8.5 warning, and add the printed pages to the citation.
- **Old text:**
```text
L.1420 aggregates LCA results at organisational level, so per-network results can be summed under the organisational boundary and period instead of being re-estimated at each site. `[ITU-L1420, §7.2]`
```
- **New text:**
```text
L.1420 aggregates LCA results at organisational level, but §8.8.5 warns that aggregation at sector level cannot give an accurate estimate. `[ITU-L1420, §7.2, p. 5; §8.8.5, p. 16]`
```

## Order 94

- **File and line:** `corpus/20-calculation-recipes.md:44`
- **Current sentence:** Report both methods where instruments exist. `[GHGP-S2, §1.5.1, p. 8]`
- **Quoted passage:** GHGP-S2, §1.5.1, printed p. 8 (PDF p. 10): “Companies with any operations in markets providing product or supplier-specific data in the form of contractual instruments shall report scope 2 emissions in two ways and label each result according to the method: one based on the location-based method, and one based on the market-based method.”
- **What is overstated:** Nothing in the current wording or locator; only the original citation was wrong, and the current sentence already carries the corrected requirement at §1.5.1 p. 8.
- **Treatment:** No further change; locator fix already applied in the corpus. The sentence’s stated condition matches the markets providing contractual instruments.
- **Old text:**
```text
Report both methods where instruments exist. `[GHGP-S2, §1.5.1, p. 8]`
```
- **New text (unchanged):**
```text
Report both methods where instruments exist. `[GHGP-S2, §1.5.1, p. 8]`
```

## Order 100

- **File and line:** `corpus/20-calculation-recipes.md:134`
- **Current sentence:** IHS Towers reports **3,833,903 MWh** over **37,590 towers**, which is **102.0 MWh per tower** by the same arithmetic, of which **3,426,268 MWh** is diesel burned at the towers `[IHS-2025, p. 3; p. 30]`.
- **Quoted passage:** IHS-2025, printed p. 3 (PDF p. 4): “As of December 31, 2025, our tower count of 37,590 positions us as one of the largest independent tower operators in the world by tower count.” Printed p. 30 (PDF p. 31): “In 2025, the Group’s total energy consumption was 3,833,903 MWh, compared with 3,819,455 MWh in 2024.” and table row “Diesel (tower) 3,426,268”.
- **What is overstated:** Nothing in the current wording or locator; only the pre-correction citation was wrong. The printed page headers are 3 and 30, so the current p. 3 and p. 30 are the printed pages; p. 4 and p. 31 are the PDF pages.
- **Treatment:** No further change; the current sentence already names both printed pages correctly. The arithmetic is 3,833,903 / 37,590 = 101.99, or 102.0 MWh per tower.
- **Old text:**
```text
IHS Towers reports **3,833,903 MWh** over **37,590 towers**, which is **102.0 MWh per tower** by the same arithmetic, of which **3,426,268 MWh** is diesel burned at the towers `[IHS-2025, p. 3; p. 30]`.
```
- **New text (unchanged):**
```text
IHS Towers reports **3,833,903 MWh** over **37,590 towers**, which is **102.0 MWh per tower** by the same arithmetic, of which **3,426,268 MWh** is diesel burned at the towers `[IHS-2025, p. 3; p. 30]`.
```

## Order 101

- **File and line:** `corpus/20-calculation-recipes.md:138`
- **Current sentence:** American Tower reports customer equipment energy in Scope 3 Category 13 and excludes it from the per-site energy; Cellnex divides the total energy used at a site by the energy its customers' equipment consumes, its Tower Energy Efficiency Index, so the energy it reports includes equipment it does not own `[CELLNEX-2025, p. 97]`; IHS Towers carries the diesel it generates for its tenants `[IHS-2025, p. 29]`.
- **Quoted passage:** American Tower 2025 Energy and Greenhouse Gas Emissions Data supplement, p. 1 note 2: “Energy consumed by customer equipment is not included.” p. 2 note 4: “Our scope 1 and 2 GHG emissions inventory includes American Tower’s global asset portfolio ... and excludes energy consumed by customer equipment at American Tower sites. This customer-related energy consumption is reported in our scope 3, category 13 downstream leased assets GHG emissions.” Cellnex 2025 Integrated Annual Report, printed p. 97: “TEEI = total energy used at the site / energy consumed telecom equipment” and “TEEI shows how much extra energy is needed to run the site compared to the energy actually used for connectivity.” IHS-2025, printed p. 30 (PDF p. 31): table row “Diesel (tower) 3,426,268”.
- **What is overstated:** The scope and attribution go beyond the pages: Cellnex’s formula says “telecom equipment,” not customers’ equipment, and does not say the energy includes equipment Cellnex does not own; IHS p. 30 prints tower diesel, not diesel generated for tenants; the American Tower statement is printed on supplement p. 2 note 4 but has no citation, and the IHS p. 29 locator is the wrong page.
- **Treatment:** Narrower wording and locator fixes. Keep each clause to what its page prints: add the American Tower citation, change the Cellnex denominator to telecom equipment and drop the ownership inference, change the IHS clause to tower diesel and cite printed p. 30.
- **Old text:**
```text
American Tower reports customer equipment energy in Scope 3 Category 13 and excludes it from the per-site energy; Cellnex divides the total energy used at a site by the energy its customers' equipment consumes, its Tower Energy Efficiency Index, so the energy it reports includes equipment it does not own `[CELLNEX-2025, p. 97]`; IHS Towers carries the diesel it generates for its tenants `[IHS-2025, p. 29]`.
```
- **New text:**
```text
American Tower reports customer equipment energy in Scope 3 Category 13 and excludes it from the per-site energy `[AMERICAN-TOWER-2025, supplement p. 2, note 4]`; Cellnex divides the total energy used at a site by the energy consumed by telecom equipment, its Tower Energy Efficiency Index `[CELLNEX-2025, p. 97]`; IHS Towers reports the diesel burned at its towers `[IHS-2025, p. 30]`.
```

## Order 102

- **File and line:** `corpus/20-calculation-recipes.md:166`
- **Current sentence:** For project finance, use outstanding project debt or equity divided by total project cost. `[PCAF, Part A, "Attribution of emissions", p. 67]`
- **Quoted passage:** PCAF, Part A, §5.3, printed p. 67: “As a basic attribution principle, the financial institution accounts for a portion of the annual emissions of the financed project. This portion is determined by the attribution factor, which is the ratio between the institution’s outstanding amount (numerator) and the total equity and debt of the financed project (denominator).”
- **What is overstated:** The denominator is the wrong quantity: PCAF defines the project-finance attribution factor as the institution’s outstanding amount divided by the total equity and debt of the financed project, not total project cost.
- **Treatment:** Narrower wording. Replace `total project cost` with the total equity and debt of the financed project and name the institution’s outstanding amount; keep the citation.
- **Old text:**
```text
For project finance, use outstanding project debt or equity divided by total project cost. `[PCAF, Part A, "Attribution of emissions", p. 67]`
```
- **New text:**
```text
For project finance, use the institution's outstanding project debt or equity divided by the total equity and debt of the financed project. `[PCAF, Part A, "Attribution of emissions", p. 67]`
```

## Order 107

- **File and line:** `corpus/22-csrd-esrs-2026.md:36`
- **Current sentence:** Member States must transpose the Directive by 19 March 2027, so the national text and any transitional option should be checked before a company concludes that it is in or out `[CSRD-2026-470, Art. 5(1)]`.
- **Quoted passage:** CSRD-2026-470, Art. 5(1), printed p. 35 (PDF p. 35): “Member States shall bring into force the laws, regulations and administrative provisions necessary to comply with Articles 1, 2 and 3 by 19 March 2027.” and “Member States shall bring into force the laws, regulations and administrative provisions necessary to comply with Article 4 by 26 July 2028.”
- **What is overstated:** The date scope is wider than the article: 19 March 2027 applies to Articles 1, 2 and 3; Article 4 has a separate deadline of 26 July 2028, while the sentence applies 19 March 2027 to the whole Directive.
- **Treatment:** Narrower wording and locator fix. Give both deadlines for the article groups and add p. 35 to the citation.
- **Old text:**
```text
Member States must transpose the Directive by 19 March 2027, so the national text and any transitional option should be checked before a company concludes that it is in or out `[CSRD-2026-470, Art. 5(1)]`.
```
- **New text:**
```text
Member States must transpose the Directive by 19 March 2027 for Articles 1 to 3 and by 26 July 2028 for Article 4, so the national text and any transitional option should be checked before a company concludes that it is in or out `[CSRD-2026-470, Art. 5(1), p. 35]`.
```

## Order 108

- **File and line:** `corpus/22-csrd-esrs-2026.md:36`
- **Current sentence:** The new scope applies to financial years beginning on or after 1 January 2027 `[CSRD-2026-470, recital 31]`.
- **Quoted passage:** CSRD-2026-470, recital 31, printed p. 8 (PDF p. 8): “For financial years starting on or after 1 January 2027, Article 5(2), first subparagraph, point (b), of Directive (EU) 2022/2464, which concerns the second set of undertakings subject to that Directive, should apply. Accordingly, undertakings that fall within the scope of Article 5(2), first subparagraph, point (a), of that Directive but outside the scope of point (b) thereof, as amended by this Directive, will fall outside the scope of this Directive as of financial years starting on or after 1 January 2027.”
- **What is overstated:** Nothing in the current wording once recital 31 is cited; the earlier Art. 5(2) citation was wrong and has been removed, and the current locator only lacks the printed page p. 8.
- **Treatment:** Locator fix only. Add `p. 8` to the existing recital 31 locator; the sentence stands.
- **Old text:**
```text
The new scope applies to financial years beginning on or after 1 January 2027 `[CSRD-2026-470, recital 31]`.
```
- **New text:**
```text
The new scope applies to financial years beginning on or after 1 January 2027 `[CSRD-2026-470, recital 31, p. 8]`.
```

## Order 123

- **File and line:** `corpus/22-csrd-esrs-2026.md:81`
- **Current sentence:** Both are reported, and the undertaking explains the instruments and the basis `[ESRS-2026-1563, ESRS E1-8, AR 23]` `[GHGP-S2, §1.5.1, p. 8; §7.5, pp. 63-65]`.
- **Quoted passage:** ESRS-2026-1563, ESRS E1-8, para. 30(a)(ii), printed p. 72: “scope 2 GHG emissions (location-based and market-based); and”. ESRS E1-8, AR 23(b), printed p. 74: “in accordance with ESRS 2 GDR-M, provide information about any contractual instruments that is necessary to inform users’ understanding of the undertaking’s scope 2 market based GHG emissions.” GHGP-S2, §1.5.1, printed p. 8 (PDF p. 10): “Companies with any operations in markets providing product or supplier-specific data in the form of contractual instruments shall report scope 2 emissions in two ways and label each result according to the method: one based on the location-based method, and one based on the market-based method.”
- **What is overstated:** The citation support is wrong, not the wording: AR 23 is guidance for ESRS E1-8 para. 30(b) and does not itself require both results; para. 30(a)(ii) p. 72 requires the location-based and market-based figures, AR 23(b) p. 74 requires the contractual-instrument explanation, and GHGP-S2 §7.5 pp. 63-65 sets quality criteria rather than the dual-reporting requirement.
- **Treatment:** Locator fix only. Add ESRS E1-8 para. 30(a)(ii) p. 72 and AR 23 p. 74, keep the dual-reporting requirement at GHGP-S2 §1.5.1 p. 8, and drop the §7.5 quality-criteria range; the wording stands.
- **Old text:**
```text
Both are reported, and the undertaking explains the instruments and the basis `[ESRS-2026-1563, ESRS E1-8, AR 23]` `[GHGP-S2, §1.5.1, p. 8; §7.5, pp. 63-65]`.
```
- **New text:**
```text
Both are reported, and the undertaking explains the instruments and the basis `[ESRS-2026-1563, ESRS E1-8, para. 30(a)(ii), p. 72; AR 23, p. 74]` `[GHGP-S2, §1.5.1, p. 8]`.
```

## Order 124

- **File and line:** `corpus/22-csrd-esrs-2026.md:83`
- **Current sentence:** Each significant category is updated annually; the full inventory is refreshed at least every three years, and earlier after a significant event such as an acquisition, a divestment or a major change in the business `[ESRS-2026-1563, ESRS E1-8, AR 24(e)]`.
- **Quoted passage:** ESRS-2026-1563, ESRS E1-8, AR 24(e), printed p. 74: “update scope 3 GHG emissions in each significant category every year on the basis of current activity data and update the full scope 3 GHG inventory at least every three years or on the occurrence of a significant event or a significant change in circumstances”.
- **What is overstated:** Nothing in the current wording once AR 24(e) is cited; the earlier AR 24(f) citation was wrong and has been removed, and the current locator only lacks the printed page p. 74.
- **Treatment:** Locator fix only. Add `p. 74` to the existing AR 24(e) locator; the sentence stands. The listed acquisitions, divestments and major business changes are examples of a significant event or change.
- **Old text:**
```text
Each significant category is updated annually; the full inventory is refreshed at least every three years, and earlier after a significant event such as an acquisition, a divestment or a major change in the business `[ESRS-2026-1563, ESRS E1-8, AR 24(e)]`.
```
- **New text:**
```text
Each significant category is updated annually; the full inventory is refreshed at least every three years, and earlier after a significant event such as an acquisition, a divestment or a major change in the business `[ESRS-2026-1563, ESRS E1-8, AR 24(e), p. 74]`.
```

## Order 125

- **File and line:** `corpus/22-csrd-esrs-2026.md:83`
- **Current sentence:** The undertaking identifies the significant categories, reports gross emissions for each one, and explains the screening and the data sources `[ESRS-2026-1563, ESRS E1-8, para. 30(a)(iii); AR 24(b)-(d); ESRS 2 GDR-M, para. 49(a)]` `[GHGP-S3, ch. 5]`.
- **Quoted passage:** ESRS-2026-1563, ESRS E1-8, para. 30(a)(iii), printed p. 72: “scope 3 GHG emissions from each significant scope 3 category as a total and per category.” AR 24(b)-(d), printed p. 74: “screen its total scope 3 GHG emissions based on the 15 scope 3 categories” and “identify and disclose its significant scope 3 categories”. ESRS 2 GDR-M, para. 49(a), printed p. 51: “the metric itself, its unit of measurement, the calculation methodology and the sources (e.g. input parameters) used for the calculation”. GHGP-S3, ch. 5, printed p. 31 (PDF p. 33): “Companies are required to report scope 3 emissions by scope 3 category.”
- **What is overstated:** Nothing in the current wording once the added GDR-M para. 49(a) citation is present; only the earlier citation omitted the method and data-source requirement, and the current locators lack the printed pages.
- **Treatment:** Locator fix only. Add the printed pages for the existing ESRS paragraphs and GHGP-S3 ch. 5; the wording stands.
- **Old text:**
```text
The undertaking identifies the significant categories, reports gross emissions for each one, and explains the screening and the data sources `[ESRS-2026-1563, ESRS E1-8, para. 30(a)(iii); AR 24(b)-(d); ESRS 2 GDR-M, para. 49(a)]` `[GHGP-S3, ch. 5]`.
```
- **New text:**
```text
The undertaking identifies the significant categories, reports gross emissions for each one, and explains the screening and the data sources `[ESRS-2026-1563, ESRS E1-8, para. 30(a)(iii), p. 72; AR 24(b)-(d), p. 74; ESRS 2 GDR-M, para. 49(a), p. 51]` `[GHGP-S3, ch. 5, p. 31]`.
```
