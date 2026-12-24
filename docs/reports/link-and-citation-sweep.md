# Link and citation sweep

Date: 2026-12-21. This sweep lists every external URL in `sources/`, `corpus/` and
the published HTML pages under `docs/`, requests each one, and checks every
page or page-range citation in `corpus/` against the held file under `.verify/`.
Only URLs settled by a permanent redirect and page citations settled by the held
document were changed in the sweep. A follow-up on the same date repaired every
broken URL that points into this repository's own published site (see Repairs).
No prose was rewritten, no figure was changed, and no claim was added or removed.

## Summary

| Item | Count |
|---|---:|
| Unique external URLs listed (after repairs) | 1,084 |
| URL occurrences in `sources/`, `corpus/` and `docs/*.html` | 3,144 |
| Links that resolve (Table 1) | 938 |
| Links that do not resolve (Table 2) | 146 |
| — blocked (HTTP 401/403/429: bot check, login wall or rate limit) | 117 |
| — broken (HTTP error, redirect loop or error page) | 23 |
| — network error, timeout or TLS failure | 6 |
| Own-site broken links repaired (see Repairs) | 31 |
| Page citations checked in `corpus/` | 449 |
| Page citations in range | 449 |
| Page citations out of range (Table 3) | 0 |

Before the repairs, 1,085 unique URLs were requested and Table 2 had
177 rows (54 broken). The 31
repaired links moved to Table 1. Because the completed GitHub URL was already in
Table 1, the unique URL count falls by one and the resolved row count rises by
30.

Page-citation coverage: 449 page-citation checks in 26 of the 29 corpus Markdown files, covering 67 keys.

URL occurrences by surface: `sources/` 621 unique URLs in 378 Markdown files (1837 occurrences); `corpus/` 96 unique URLs in 29 files (96 occurrences); `docs/*.html` 837 unique URLs in 36 pages (1211 occurrences).

Reviewed on 2026-12-23: of the 23 broken external URLs, 0 are live again, 8 moved, 13 are archived and 2 have no replacement found. The 117 blocked and the 6 network rows were not retried.

## Table 1 — Links that resolve

938 unique URLs answered HTTP 200 (909) or HTTP 202 (29), or were the final target of a resolving redirect chain. Status, final URL after
redirects and retrieval date are recorded for each. URLs marked `refreshed` in
the JSON were replaced in the repository by their final URL (see Fixes applied);
rows marked `repaired` were broken own-site links moved here by the follow-up
repair (see Repairs).

| URL | Status | Final URL | Retrieved |
|---|---:|---|---|
| http://web.archive.org/web/20241213123044/https://www.sciencedirect.com/science/article/pii/S1364032123002794 | 200 | http://web.archive.org/web/20241213123044/https://www.sciencedirect.com/science/article/pii/S1364032123002794 | 2026-12-21 |
| http://web.archive.org/web/20261206043833/https://www.iso.org/standard/30134-2 | 200 | http://web.archive.org/web/20261206043833/https://www.iso.org/standard/30134-2 | 2026-12-21 |
| https://2013.ict4s.org/wp-content/uploads/paper/Malmodin_et_al_Future_Carbon_Footprint_of_ICT_and_E%26M_Sectors.pdf | 200 | https://2013.ict4s.org/wp-content/uploads/paper/Malmodin_et_al_Future_Carbon_Footprint_of_ICT_and_E%26M_Sectors.pdf | 2026-12-21 |
| https://annualreport2025.kpn/ | 200 | https://annualreport2025.kpn/ | 2026-12-21 |
| https://annualreport2025.kpn/files/KPN-integrated-annual-report-2025.pdf | 200 | https://annualreport2025.kpn/files/KPN-integrated-annual-report-2025.pdf | 2026-12-21 |
| https://api.elsevier.com/content/article/pii/S0308596123002124 | 200 | https://api.elsevier.com/content/article/pii/S0308596123002124 | 2026-12-21 |
| https://api.elsevier.com/content/article/pii/S136403211830666X | 200 | https://api.elsevier.com/content/article/pii/S136403211830666X | 2026-12-21 |
| https://api.prod.environdec.com/api/v1/EPDLibrary/Files/EPDs/39c3a8d9-4ec1-43b1-9140-08dd73b5b5b3/Documents | 200 | https://api.prod.environdec.com/api/v1/EPDLibrary/Files/EPDs/39c3a8d9-4ec1-43b1-9140-08dd73b5b5b3/Documents | 2026-12-21 |
| https://assets.ctfassets.net/v7uy4j80khf8/1PA5hyvshsfkz0uMaqZn95/4ac11c82fdb3902b271ee9abc10c515c/Conversion_of_fuel_data_to_MWh_-_Technical_note_-_2026.pdf | 200 | https://assets.ctfassets.net/v7uy4j80khf8/1PA5hyvshsfkz0uMaqZn95/4ac11c82fdb3902b271ee9abc10c515c/Conversion_of_fuel_data_to_MWh_-_Technical_note_-_2026.pdf | 2026-12-21 |
| https://assets.ctfassets.net/v7uy4j80khf8/3hLrhDWAPMGZLanyUd9eg4/6d113562548361be495865d0dd851481/CDP_Full_Corporate_Scoring_Methodology_2025_-_Climate_change.pdf | 200 | https://assets.ctfassets.net/v7uy4j80khf8/3hLrhDWAPMGZLanyUd9eg4/6d113562548361be495865d0dd851481/CDP_Full_Corporate_Scoring_Methodology_2025_-_Climate_change.pdf | 2026-12-21 |
| https://assets.ctfassets.net/v7uy4j80khf8/7LfdkbDtB12Zb7kQV6wpEX/1c0822afb7163d5ea554bd5aed29c6ff/CDP_Water_Security_Scoring_Essential_Criteria_2026_V1.1.pdf | 200 | https://assets.ctfassets.net/v7uy4j80khf8/7LfdkbDtB12Zb7kQV6wpEX/1c0822afb7163d5ea554bd5aed29c6ff/CDP_Water_Security_Scoring_Essential_Criteria_2026_V1.1.pdf | 2026-12-21 |
| https://assets.ctfassets.net/v7uy4j80khf8/PXGUPCinXE2AvHBxnLPTT/9e1bb322cddb850e3e00cc8c855439f3/Scope_3_Relevance_by_Sector__-_Technical_note_2026.pdf | 200 | https://assets.ctfassets.net/v7uy4j80khf8/PXGUPCinXE2AvHBxnLPTT/9e1bb322cddb850e3e00cc8c855439f3/Scope_3_Relevance_by_Sector__-_Technical_note_2026.pdf | 2026-12-21 |
| https://assets.ctfassets.net/zuadwp3l2xby/5PluGTCfiDcjRMhoXgJhSW/d49eb4ce5e317418d4edd911de17ff57/KPN-climate-transition-plan-to-net-zero-emissions.pdf | 200 | https://assets.ctfassets.net/zuadwp3l2xby/5PluGTCfiDcjRMhoXgJhSW/d49eb4ce5e317418d4edd911de17ff57/KPN-climate-transition-plan-to-net-zero-emissions.pdf | 2026-12-21 |
| https://assets.new.siemens.com/siemens/assets/api/uuid:6bce53af-8865-4ca4-911f-629e3c703642/sustainability-statement-2026.pdf | 200 | https://assets.new.siemens.com/siemens/assets/api/uuid:6bce53af-8865-4ca4-911f-629e3c703642/sustainability-statement-2026.pdf | 2026-12-21 |
| https://assets.orange.com/medias/domain12751/media101611/483387-gqohn4qd8t.pdf | 200 | https://assets.orange.com/medias/domain12751/media101611/483387-gqohn4qd8t.pdf | 2026-12-21 |
| https://assets.orange.com/medias/domain12751/media101746/523989-ffp7njes6v-75.pdf | 200 | https://assets.orange.com/medias/domain12751/media101746/523989-ffp7njes6v-75.pdf | 2026-12-21 |
| https://assets.publishing.service.gov.uk/media/6a29392bade52dc0882218a8/ghg-conversion-factors-2026-full-set.xlsx | 200 | https://assets.publishing.service.gov.uk/media/6a29392bade52dc0882218a8/ghg-conversion-factors-2026-full-set.xlsx | 2026-12-21 |
| https://assets.publishing.service.gov.uk/media/6a2940543b15d05a7ce3202e/2026-GHG-conversion-factors-methodology-report.pdf | 200 | https://assets.publishing.service.gov.uk/media/6a2940543b15d05a7ce3202e/2026-GHG-conversion-factors-methodology-report.pdf | 2026-12-21 |
| https://assets.website-files.com/5d95bce2cfbd82ab2ca712a8/62bc62b96dae29593abecca6_CoreSite%20Sustainability%20Report.pdf | 200 | https://assets.website-files.com/5d95bce2cfbd82ab2ca712a8/62bc62b96dae29593abecca6_CoreSite%20Sustainability%20Report.pdf | 2026-12-21 |
| https://avvohacker.github.io/telecom-scope3-transition/ | 200 | https://avvohacker.github.io/telecom-scope3-transition/ | 2026-12-21 |
| https://avvohacker.github.io/telecom-scope3-transition/docs/about.html | 200 | https://avvohacker.github.io/telecom-scope3-transition/docs/about.html | 2026-12-21 |
| https://avvohacker.github.io/telecom-scope3-transition/docs/bibliography.html | 200 | https://avvohacker.github.io/telecom-scope3-transition/docs/bibliography.html | 2026-12-21 |
| https://avvohacker.github.io/telecom-scope3-transition/docs/cite.html | 200 | https://avvohacker.github.io/telecom-scope3-transition/docs/cite.html | 2026-12-21 |
| https://avvohacker.github.io/telecom-scope3-transition/docs/corpus.html | 200 | https://avvohacker.github.io/telecom-scope3-transition/docs/corpus.html | 2026-12-21 |
| https://avvohacker.github.io/telecom-scope3-transition/docs/data.html | 200 | https://avvohacker.github.io/telecom-scope3-transition/docs/data.html | 2026-12-21 |
| https://avvohacker.github.io/telecom-scope3-transition/docs/dist/v0.6/bibliography.json | 200 | https://avvohacker.github.io/telecom-scope3-transition/docs/dist/v0.6/bibliography.json | 2026-12-21 |
| https://avvohacker.github.io/telecom-scope3-transition/docs/dist/v0.6/checksums.sha256 | 200 | https://avvohacker.github.io/telecom-scope3-transition/docs/dist/v0.6/checksums.sha256 | 2026-12-21 |
| https://avvohacker.github.io/telecom-scope3-transition/docs/dist/v0.6/corpus.jsonl | 200 | https://avvohacker.github.io/telecom-scope3-transition/docs/dist/v0.6/corpus.jsonl | 2026-12-21 |
| https://avvohacker.github.io/telecom-scope3-transition/docs/dist/v0.6/corpus.md | 200 | https://avvohacker.github.io/telecom-scope3-transition/docs/dist/v0.6/corpus.md | 2026-12-21 |
| https://avvohacker.github.io/telecom-scope3-transition/docs/dist/v0.6/corpus.schema.json | 200 | https://avvohacker.github.io/telecom-scope3-transition/docs/dist/v0.6/corpus.schema.json | 2026-12-21 |
| https://avvohacker.github.io/telecom-scope3-transition/docs/dist/v0.6/corrections.json | 200 | https://avvohacker.github.io/telecom-scope3-transition/docs/dist/v0.6/corrections.json | 2026-12-21 |
| https://avvohacker.github.io/telecom-scope3-transition/docs/dist/v0.6/manifest.json | 200 | https://avvohacker.github.io/telecom-scope3-transition/docs/dist/v0.6/manifest.json | 2026-12-21 |
| https://avvohacker.github.io/telecom-scope3-transition/docs/dist/v0.6/routing.json | 200 | https://avvohacker.github.io/telecom-scope3-transition/docs/dist/v0.6/routing.json | 2026-12-21 |
| https://avvohacker.github.io/telecom-scope3-transition/docs/dist/v0.6/tables.csv | 200 | https://avvohacker.github.io/telecom-scope3-transition/docs/dist/v0.6/tables.csv | 2026-12-21 |
| https://avvohacker.github.io/telecom-scope3-transition/docs/dist/v0.6/tables.json | 200 | https://avvohacker.github.io/telecom-scope3-transition/docs/dist/v0.6/tables.json | 2026-12-21 |
| https://avvohacker.github.io/telecom-scope3-transition/docs/dist/v0.6/tables.schema.json | 200 | https://avvohacker.github.io/telecom-scope3-transition/docs/dist/v0.6/tables.schema.json | 2026-12-21 |
| https://avvohacker.github.io/telecom-scope3-transition/docs/dist/v0.6/tables.sha256 | 200 | https://avvohacker.github.io/telecom-scope3-transition/docs/dist/v0.6/tables.sha256 | 2026-12-21 |
| https://avvohacker.github.io/telecom-scope3-transition/docs/estimates.html | 200 | https://avvohacker.github.io/telecom-scope3-transition/docs/estimates.html | 2026-12-21 |
| https://avvohacker.github.io/telecom-scope3-transition/docs/findings.html | 200 | https://avvohacker.github.io/telecom-scope3-transition/docs/findings.html | 2026-12-21 |
| https://avvohacker.github.io/telecom-scope3-transition/docs/gaps.html | 200 | https://avvohacker.github.io/telecom-scope3-transition/docs/gaps.html | 2026-12-21 |
| https://avvohacker.github.io/telecom-scope3-transition/docs/glossary.html | 200 | https://avvohacker.github.io/telecom-scope3-transition/docs/glossary.html | 2026-12-21 |
| https://avvohacker.github.io/telecom-scope3-transition/docs/how-to-verify.html | 200 | https://avvohacker.github.io/telecom-scope3-transition/docs/how-to-verify.html | 2026-12-21 |
| https://avvohacker.github.io/telecom-scope3-transition/docs/method.html | 200 | https://avvohacker.github.io/telecom-scope3-transition/docs/method.html | 2026-12-21 |
| https://avvohacker.github.io/telecom-scope3-transition/docs/numbers-coverage.html | 200 | https://avvohacker.github.io/telecom-scope3-transition/docs/numbers-coverage.html | 2026-12-21 |
| https://avvohacker.github.io/telecom-scope3-transition/docs/numbers.html | 200 | https://avvohacker.github.io/telecom-scope3-transition/docs/numbers.html | 2026-12-21 |
| https://avvohacker.github.io/telecom-scope3-transition/docs/rows.html | 200 | https://avvohacker.github.io/telecom-scope3-transition/docs/rows.html | 2026-12-21 |
| https://avvohacker.github.io/telecom-scope3-transition/docs/search.html | 200 | https://avvohacker.github.io/telecom-scope3-transition/docs/search.html | 2026-12-21 |
| https://avvohacker.github.io/telecom-scope3-transition/docs/sources.html | 200 | https://avvohacker.github.io/telecom-scope3-transition/docs/sources.html | 2026-12-21 |
| https://avvohacker.github.io/telecom-scope3-transition/docs/substitutions.html | 200 | https://avvohacker.github.io/telecom-scope3-transition/docs/substitutions.html | 2026-12-21 |
| https://avvohacker.github.io/telecom-scope3-transition/docs/verification.html | 200 | https://avvohacker.github.io/telecom-scope3-transition/docs/verification.html | 2026-12-21 |
| https://avvohacker.github.io/telecom-scope3-transition/index.html | 200 | https://avvohacker.github.io/telecom-scope3-transition/index.html | 2026-12-21 |
| https://carbonaccountingfinancials.com/files/PCAF-PartB-Facilitated-Emissions-Standard-Dec2023.pdf | 200 | https://carbonaccountingfinancials.com/files/PCAF-PartB-Facilitated-Emissions-Standard-Dec2023.pdf | 2026-12-21 |
| https://carbonaccountingfinancials.com/files/standard-launch-2025/PCAF-PartA-2025-V3-15012026.pdf | 200 | https://carbonaccountingfinancials.com/files/standard-launch-2025/PCAF-PartA-2025-V3-15012026.pdf | 2026-12-21 |
| https://carbonaccountingfinancials.com/standard | 200 | https://carbonaccountingfinancials.com/standard | 2026-12-21 |
| https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/msc/documents/presentations/CSR/2026-Microsoft-Environmental-Sustainability-Report-PDF.pdf | 200 | https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/msc/documents/presentations/CSR/2026-Microsoft-Environmental-Sustainability-Report-PDF.pdf | 2026-12-21 |
| https://cdn.cdp.net/cdp-production/cms/guidance_docs/pdfs/000/000/415/original/CDP-Accounting-of-Scope-2-Emissions.pdf | 200 | https://cdn.cdp.net/cdp-production/cms/guidance_docs/pdfs/000/000/415/original/CDP-Accounting-of-Scope-2-Emissions.pdf | 2026-12-21 |
| https://cdn.cdp.net/cdp-production/cms/guidance_docs/pdfs/000/000/471/original/CDP-Retirement-vs-cancellation-of-instruments.pdf | 200 | https://cdn.cdp.net/cdp-production/cms/guidance_docs/pdfs/000/000/471/original/CDP-Retirement-vs-cancellation-of-instruments.pdf | 2026-12-21 |
| https://cdn.cdp.net/cdp-production/cms/guidance_docs/pdfs/000/001/561/original/CDP-technical-note-water-accounting-definitions.pdf | 200 | https://cdn.cdp.net/cdp-production/cms/guidance_docs/pdfs/000/001/561/original/CDP-technical-note-water-accounting-definitions.pdf | 2026-12-21 |
| https://cdn.cdp.net/cdp-production/cms/guidance_docs/pdfs/000/003/101/original/CDP_technical_note_-_Climate_transition_plans.pdf | 200 | https://cdn.cdp.net/cdp-production/cms/guidance_docs/pdfs/000/003/101/original/CDP_technical_note_-_Climate_transition_plans.pdf | 2026-12-21 |
| https://cdn.cdp.net/cdp-production/cms/guidance_docs/pdfs/000/004/894/original/CDP_Scope_3_Reporting_Guidance_2023.pdf | 200 | https://cdn.cdp.net/cdp-production/cms/guidance_docs/pdfs/000/004/894/original/CDP_Scope_3_Reporting_Guidance_2023.pdf | 2026-12-21 |
| https://cdn.cdp.net/cdp-production/cms/guidance_docs/pdfs/000/005/685/original/CDP_Full_Corporate_Questionnaire_Overview_2025.pdf?1749497898= | 200 | https://cdn.cdp.net/cdp-production/cms/guidance_docs/pdfs/000/005/685/original/CDP_Full_Corporate_Questionnaire_Overview_2025.pdf?1749497898= | 2026-12-21 |
| https://cdn.cdp.net/cdp-production/comfy/cms/files/files/000/008/411/original/CDP_Insight_Note_on_Renewable_energy_procurement.pdf | 200 | https://cdn.cdp.net/cdp-production/comfy/cms/files/files/000/008/411/original/CDP_Insight_Note_on_Renewable_energy_procurement.pdf | 2026-12-21 |
| https://cdn.cnbj1.fds.api.mi-img.com/staticsfile/svhc/Product%20Environmental%20Report%20%20Xiaomi15.pdf | 200 | https://cdn.cnbj1.fds.api.mi-img.com/staticsfile/svhc/Product%20Environmental%20Report%20%20Xiaomi15.pdf | 2026-12-21 |
| https://cdn.cnbj1.fds.api.mi-img.com/staticsfile/svhc/Xiaomi%202025%20AR_EN.pdf?id=0LPGv | 200 | https://cdn.cnbj1.fds.api.mi-img.com/staticsfile/svhc/Xiaomi%202025%20AR_EN.pdf?id=0LPGv | 2026-12-21 |
| https://cdn.shopify.com/s/files/1/0376/5420/0459/files/Phone_3__Sustainability_Report_2025.pdf?v=1757329196 | 200 | https://cdn.shopify.com/s/files/1/0376/5420/0459/files/Phone_3__Sustainability_Report_2025.pdf?v=1757329196 | 2026-12-21 |
| https://connecteurope.org/sites/default/files/2026-02/connectEU-Rapport-web-2026-onepage-v2.pdf | 200 | https://connecteurope.org/sites/default/files/2026-02/connectEU-Rapport-web-2026-onepage-v2.pdf | 2026-12-21 |
| https://dam.nttdata.com/api/public/content/NTT-GDC_Sustainability-Report_FY25?v=f0e0b73b | 200 | https://dam.nttdata.com/api/public/content/NTT-GDC_Sustainability-Report_FY25?v=f0e0b73b | 2026-12-21 |
| https://delivery-p112322-e1154416.adobeaemcloud.com/adobe/assets/deliver/urn:aaid:aem:116e6fc1-6217-4132-8fcf-1dc7096396df/Equinix-Inc_2025_Sustainability-Report.pdf | 200 | https://delivery-p112322-e1154416.adobeaemcloud.com/adobe/assets/deliver/urn:aaid:aem:116e6fc1-6217-4132-8fcf-1dc7096396df/Equinix-Inc_2025_Sustainability-Report.pdf | 2026-12-21 |
| https://delivery-p112322-e1154416.adobeaemcloud.com/adobe/assets/deliver/urn:aaid:aem:39ee2b33-ca04-460f-a97b-1e92ef62ec05/Equinix-Inc_2025_Data-Summary.pdf | 200 | https://delivery-p112322-e1154416.adobeaemcloud.com/adobe/assets/deliver/urn:aaid:aem:39ee2b33-ca04-460f-a97b-1e92ef62ec05/Equinix-Inc_2025_Data-Summary.pdf | 2026-12-21 |
| https://delivery-p112322-e1154416.adobeaemcloud.com/adobe/assets/deliver/urn:aaid:aem:c56cfdb2-3340-4e1e-b374-3b1c033af738/Equinix_Global-Climate-Risk-Report.pdf | 200 | https://delivery-p112322-e1154416.adobeaemcloud.com/adobe/assets/deliver/urn:aaid:aem:c56cfdb2-3340-4e1e-b374-3b1c033af738/Equinix_Global-Climate-Risk-Report.pdf | 2026-12-21 |
| https://docs.sbtiservices.com/resources/GuideTransitionCorporateNetZeroStandardV2.pdf | 200 | https://docs.sbtiservices.com/resources/GuideTransitionCorporateNetZeroStandardV2.pdf | 2026-12-21 |
| https://docs.sbtiservices.com/resources/SOPTargetValidation.pdf | 200 | https://docs.sbtiservices.com/resources/SOPTargetValidation.pdf | 2026-12-21 |
| https://docs.sbtiservices.com/resources/ValidationPortalSubmissionManual.pdf | 200 | https://docs.sbtiservices.com/resources/ValidationPortalSubmissionManual.pdf | 2026-12-21 |
| https://documents.westerndigital.com/content/dam/doc-library/en_us/assets/public/western-digital/collateral/analyst-report/life-cycle-assesment-ultrastar-dc-hc555-hdd-western-digital.pdf | 200 | https://documents.westerndigital.com/content/dam/doc-library/en_us/assets/public/western-digital/collateral/analyst-report/life-cycle-assesment-ultrastar-dc-hc555-hdd-western-digital.pdf | 2026-12-21 |
| https://documents1.worldbank.org/curated/en/099051826185087983/pdf/P502283-3ee8b1dc-6f1a-46dd-8141-e6534fd34af9.pdf | 200 | https://documents1.worldbank.org/curated/en/099051826185087983/pdf/P502283-3ee8b1dc-6f1a-46dd-8141-e6534fd34af9.pdf | 2026-12-21 |
| https://documents1.worldbank.org/curated/en/099121824172031430/pdf/P178597-4fa8526f-09b8-490f-ae9a-4d7c63fcf649.pdf | 200 | https://documents1.worldbank.org/curated/en/099121824172031430/pdf/P178597-4fa8526f-09b8-490f-ae9a-4d7c63fcf649.pdf | 2026-12-21 |
| https://doi.org/10.1016/j.jclepro.2017.12.239 | 200 | https://linkinghub.elsevier.com/retrieve/pii/S095965261733233X | 2026-12-21 |
| https://doi.org/10.1016/j.patter.2021.100340 | 200 | https://linkinghub.elsevier.com/retrieve/pii/S2666389921001884 | 2026-12-21 |
| https://doi.org/10.1016/j.rser.2018.09.018 | 200 | https://linkinghub.elsevier.com/retrieve/pii/S136403211830666X | 2026-12-21 |
| https://doi.org/10.1016/j.rser.2023.113422 | 200 | https://linkinghub.elsevier.com/retrieve/pii/S1364032123002794 | 2026-12-21 |
| https://doi.org/10.1016/j.rser.2025.116176 | 200 | https://linkinghub.elsevier.com/retrieve/pii/S1364032125008494 | 2026-12-21 |
| https://doi.org/10.1016/j.telpol.2023.102668 | 200 | https://linkinghub.elsevier.com/retrieve/pii/S0308596123001799 | 2026-12-21 |
| https://doi.org/10.1016/j.telpol.2023.102701 | 200 | https://linkinghub.elsevier.com/retrieve/pii/S0308596123002124 | 2026-12-21 |
| https://doi.org/10.1109/ICT4S58814.2023.00013 | 202 | https://ieeexplore.ieee.org/document/10292152/ | 2026-12-21 |
| https://doi.org/10.2991/ict4s-16.2016.15 | 200 | https://www.atlantis-press.com/proceedings/ict4s-16/25860375 | 2026-12-21 |
| https://doi.org/10.2991/ict4s-16.2016.25 | 200 | https://www.atlantis-press.com/proceedings/ict4s-16/25860385 | 2026-12-21 |
| https://doi.org/10.2991/ict4s-env-15.2015.5 | 200 | https://www.atlantis-press.com/proceedings/ict4s-env-15/25836149 | 2026-12-21 |
| https://doi.org/10.3390/su10093027 | 200 | https://www.mdpi.com/2071-1050/10/9/3027 | 2026-12-21 |
| https://doi.org/10.3390/su14052637 | 200 | https://www.mdpi.com/2071-1050/14/5/2637 | 2026-12-21 |
| https://download-c1.huawei.com/download/downloadCenter?downloadId=101709 | 200 | https://download-c1.huawei.com/download/downloadCenter?downloadId=101709 | 2026-12-21 |
| https://download.atlantis-press.com/article/25836149.pdf | 200 | https://download.atlantis-press.com/article/25836149.pdf | 2026-12-21 |
| https://download.microsoft.com/download/8c698bda-8725-454e-9342-6165411edb24/Ecoprofile_SurfaceLaptopforBusiness8thEdition-15in.pdf | 200 | https://download.microsoft.com/download/8c698bda-8725-454e-9342-6165411edb24/Ecoprofile_SurfaceLaptopforBusiness8thEdition-15in.pdf | 2026-12-21 |
| https://download.se.com/files?p_Doc_Ref=2025_Sustainability_Report&p_File_Name=2025+Sustainability+Report.pdf&p_enDocType=Institutional+Document | 200 | https://download.se.com/files?p_Doc_Ref=2025_Sustainability_Report&p_File_Name=2025+Sustainability+Report.pdf&p_enDocType=Institutional+Document | 2026-12-21 |
| https://downloads.frame.work/resources/Framework-Life-Cycle-Report.pdf | 200 | https://downloads.frame.work/resources/Framework-Life-Cycle-Report.pdf | 2026-12-21 |
| https://ec.europa.eu/eurostat/documents/3859598/5902521/KS-RA-07-015-EN.PDF | 200 | https://ec.europa.eu/eurostat/documents/3859598/5902521/KS-RA-07-015-EN.PDF | 2026-12-21 |
| https://ecoresponsable.numerique.gouv.fr/docs/2024/etude-ademe-impacts-environnementaux-numerique.pdf | 200 | https://ecoresponsable.numerique.gouv.fr/docs/2024/etude-ademe-impacts-environnementaux-numerique.pdf | 2026-12-21 |
| https://epa.gov/system/files/documents/2025-01/egrid2023_technical_guide.pdf | 200 | https://www.epa.gov/system/files/documents/2025-01/egrid2023_technical_guide.pdf | 2026-12-21 |
| https://epdchina.cn/EPD-CN-00029%E6%8A%A5%E5%91%8A.pdf | 200 | https://epdchina.cn/EPD-CN-00029%E6%8A%A5%E5%91%8A.pdf | 2026-12-21 |
| https://equinix.com/content/dam/eqxcorp/en_us/documents/about/sustainability/2026_equinix_cdp_corporate_questionaire.pdf | 200 | https://www.equinix.com/content/dam/eqxcorp/en_us/documents/about/sustainability/2026_equinix_cdp_corporate_questionaire.pdf | 2026-12-21 |
| https://esg.asus.com/files/carbon_footprint/Product-Carbon-Footprint-Report_UX5606S.pdf | 200 | https://esg.asus.com/files/carbon_footprint/Product-Carbon-Footprint-Report_UX5606S.pdf | 2026-12-21 |
| https://eur-lex.europa.eu/eli/Dir/2026/470/oj | 202 | https://eur-lex.europa.eu/eli/Dir/2026/470/oj | 2026-12-21 |
| https://eur-lex.europa.eu/eli/dir/2003/87/2024-03-01/eng/pdf | 202 | https://eur-lex.europa.eu/eli/dir/2003/87/2024-03-01/eng/pdf | 2026-12-21 |
| https://eur-lex.europa.eu/eli/dir/2022/2464/oj/eng | 202 | https://eur-lex.europa.eu/eli/dir/2022/2464/oj/eng | 2026-12-21 |
| https://eur-lex.europa.eu/eli/dir/2026/470/oj/eng | 202 | https://eur-lex.europa.eu/eli/dir/2026/470/oj/eng | 2026-12-21 |
| https://eur-lex.europa.eu/eli/reg/2020/852/oj | 202 | https://eur-lex.europa.eu/eli/reg/2020/852/oj | 2026-12-21 |
| https://eur-lex.europa.eu/eli/reg/2023/1542/oj/eng/pdf | 202 | https://eur-lex.europa.eu/eli/reg/2023/1542/oj/eng/pdf | 2026-12-21 |
| https://eur-lex.europa.eu/eli/reg_del/2021/2139/oj | 202 | https://eur-lex.europa.eu/eli/reg_del/2021/2139/oj | 2026-12-21 |
| https://eur-lex.europa.eu/eli/reg_del/2023/2772/oj/eng | 202 | https://eur-lex.europa.eu/eli/reg_del/2023/2772/oj/eng | 2026-12-21 |
| https://eur-lex.europa.eu/eli/reg_del/2024/1364/oj | 202 | https://eur-lex.europa.eu/eli/reg_del/2024/1364/oj | 2026-12-21 |
| https://eur-lex.europa.eu/eli/reg_del/2024/1364/oj/eng | 202 | https://eur-lex.europa.eu/eli/reg_del/2024/1364/oj/eng | 2026-12-21 |
| https://eur-lex.europa.eu/eli/reg_del/2026/1560/oj/eng | 202 | https://eur-lex.europa.eu/eli/reg_del/2026/1560/oj/eng | 2026-12-21 |
| https://eur-lex.europa.eu/eli/reg_del/2026/1563/oj | 202 | https://eur-lex.europa.eu/eli/reg_del/2026/1563/oj | 2026-12-21 |
| https://eur-lex.europa.eu/eli/reg_del/2026/1563/oj/eng | 202 | https://eur-lex.europa.eu/eli/reg_del/2026/1563/oj/eng | 2026-12-21 |
| https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:02003L0087-20240301 | 202 | https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:02003L0087-20240301 | 2026-12-21 |
| https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32004L0109 | 202 | https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32004L0109 | 2026-12-21 |
| https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32006L0043 | 202 | https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32006L0043 | 2026-12-21 |
| https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32013L0034 | 202 | https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32013L0034 | 2026-12-21 |
| https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:02003L0087-20240301 | 202 | https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:02003L0087-20240301 | 2026-12-21 |
| https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32021R2139 | 202 | https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32021R2139 | 2026-12-21 |
| https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32022L2464 | 202 | https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32022L2464 | 2026-12-21 |
| https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32023R2772 | 202 | https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32023R2772 | 2026-12-21 |
| https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32026L0470 | 202 | https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32026L0470 | 2026-12-21 |
| https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32026R1560 | 202 | https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32026R1560 | 2026-12-21 |
| https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32026R1563 | 202 | https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32026R1563 | 2026-12-21 |
| https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=OJ:L_202301542 | 202 | https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=OJ:L_202301542 | 2026-12-21 |
| https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=OJ:L_2024R1364 | 202 | https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=OJ:L_2024R1364 | 2026-12-21 |
| https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=OJ:L_202601563 | 202 | https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=OJ:L_202601563 | 2026-12-21 |
| https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=OJ:L_20260470 | 202 | https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=OJ:L_20260470 | 2026-12-21 |
| https://files.sciencebasedtargets.org/production/files/Corporate-Net-Zero-Standard-V2-Main-Changes-Document.pdf | 200 | https://files.sciencebasedtargets.org/production/files/Corporate-Net-Zero-Standard-V2-Main-Changes-Document.pdf | 2026-12-21 |
| https://files.sciencebasedtargets.org/production/files/Corporate-Net-Zero-Standard-version-2.pdf | 200 | https://files.sciencebasedtargets.org/production/files/Corporate-Net-Zero-Standard-version-2.pdf | 2026-12-21 |
| https://files.sciencebasedtargets.org/production/files/Financial-Institutions-Net-Zero-Standard.pdf | 200 | https://files.sciencebasedtargets.org/production/files/Financial-Institutions-Net-Zero-Standard.pdf | 2026-12-21 |
| https://files.sciencebasedtargets.org/production/files/From-Ambition-to-Action-Actions-and-Market-Instruments-in-the-Corporate-Net-Zero-Standard-Version-2.0.pdf | 200 | https://files.sciencebasedtargets.org/production/files/From-Ambition-to-Action-Actions-and-Market-Instruments-in-the-Corporate-Net-Zero-Standard-Version-2.0.pdf | 2026-12-21 |
| https://files.sciencebasedtargets.org/production/files/Net-Zero-Standard-Criteria.pdf | 200 | https://files.sciencebasedtargets.org/production/files/Net-Zero-Standard-Criteria.pdf | 2026-12-21 |
| https://files.sciencebasedtargets.org/production/files/Net-Zero-Standard.pdf | 200 | https://files.sciencebasedtargets.org/production/files/Net-Zero-Standard.pdf | 2026-12-21 |
| https://files.sciencebasedtargets.org/production/files/Proposed-Clarifications-CNZS-V2-Public-Consultation-ToR.pdf | 200 | https://files.sciencebasedtargets.org/production/files/Proposed-Clarifications-CNZS-V2-Public-Consultation-ToR.pdf | 2026-12-21 |
| https://files.sciencebasedtargets.org/production/files/SBTi-criteria.pdf | 200 | https://files.sciencebasedtargets.org/production/files/SBTi-criteria.pdf | 2026-12-21 |
| https://files.sciencebasedtargets.org/production/files/Supplier-Engagement-Guidance.pdf | 200 | https://files.sciencebasedtargets.org/production/files/Supplier-Engagement-Guidance.pdf | 2026-12-21 |
| https://files.sciencebasedtargets.org/production/files/Understanding-Scope-2-in-the-Updated-Corporate-Net-Zero-Standard-V2.0.pdf | 200 | https://files.sciencebasedtargets.org/production/files/Understanding-Scope-2-in-the-Updated-Corporate-Net-Zero-Standard-V2.0.pdf | 2026-12-21 |
| https://files.sciencebasedtargets.org/production/legacy/2020/04/GSMA_IP_SBT-report_WEB-SINGLE.pdf | 200 | https://files.sciencebasedtargets.org/production/legacy/2020/04/GSMA_IP_SBT-report_WEB-SINGLE.pdf | 2026-12-21 |
| https://files.wri.org/d8/s3fs-public/2023-08/aqueduct-40-technical-note.pdf | 200 | https://files.wri.org/d8/s3fs-public/2023-08/aqueduct-40-technical-note.pdf | 2026-12-21 |
| https://ghgprotocol.org/blog/ghg-protocol-announces-key-standard-development-updates | 200 | https://ghgprotocol.org/blog/ghg-protocol-announces-key-standard-development-updates | 2026-12-21 |
| https://ghgprotocol.org/corporate-standard | 200 | https://ghgprotocol.org/corporate-standard | 2026-12-21 |
| https://ghgprotocol.org/corporate-standard-phase-1-progress-update | 200 | https://ghgprotocol.org/corporate-standard-phase-1-progress-update | 2026-12-21 |
| https://ghgprotocol.org/corporate-value-chain-scope-3-standard | 200 | https://ghgprotocol.org/corporate-value-chain-scope-3-standard | 2026-12-21 |
| https://ghgprotocol.org/product-standard | 200 | https://ghgprotocol.org/product-standard | 2026-12-21 |
| https://ghgprotocol.org/scope-2-guidance | 200 | https://ghgprotocol.org/scope-2-guidance | 2026-12-21 |
| https://ghgprotocol.org/scope-3-standard-revisions-phase-1-progress-update | 200 | https://ghgprotocol.org/scope-3-standard-revisions-phase-1-progress-update | 2026-12-21 |
| https://ghgprotocol.org/scope-3-technical-calculation-guidance | 200 | https://ghgprotocol.org/scope-3-calculation-guidance-2 | 2026-12-21 |
| https://ghgprotocol.org/sites/default/files/2022-12/Scope%203%20Detailed%20FAQ.pdf | 200 | https://ghgprotocol.org/sites/default/files/2022-12/Scope%203%20Detailed%20FAQ.pdf | 2026-12-21 |
| https://ghgprotocol.org/sites/default/files/2023-03/GHGP-ICTSG%20-%20ALL%20Chapters.pdf | 200 | https://ghgprotocol.org/sites/default/files/2023-03/GHGP-ICTSG%20-%20ALL%20Chapters.pdf | 2026-12-21 |
| https://ghgprotocol.org/sites/default/files/2023-03/Scope%202%20Guidance.pdf | 200 | https://ghgprotocol.org/sites/default/files/2023-03/Scope%202%20Guidance.pdf | 2026-12-21 |
| https://ghgprotocol.org/sites/default/files/2025-12/CS-Phase1-ProgressUpdate.pdf | 200 | https://ghgprotocol.org/sites/default/files/2025-12/CS-Phase1-ProgressUpdate.pdf | 2026-12-21 |
| https://ghgprotocol.org/sites/default/files/2026-03/S3-Phase1ProgressUpdate-20260331.pdf | 200 | https://ghgprotocol.org/sites/default/files/2026-03/S3-Phase1ProgressUpdate-20260331.pdf | 2026-12-21 |
| https://ghgprotocol.org/sites/default/files/2026-07/Consolidated-StandardDevelopmentPlan%28SDP%29-2026.07.29.pdf | 200 | https://ghgprotocol.org/sites/default/files/2026-07/Consolidated-StandardDevelopmentPlan%28SDP%29-2026.07.29.pdf | 2026-12-21 |
| https://ghgprotocol.org/sites/default/files/2026-10/S3-ISOGHGPConsolidation-Meeting2-Presentation-20261008.pdf | 200 | https://ghgprotocol.org/sites/default/files/2026-10/S3-ISOGHGPConsolidation-Meeting2-Presentation-20261008.pdf | 2026-12-21 |
| https://ghgprotocol.org/sites/default/files/2026-11/Scope2-Workshop-Outcomes-Full-2026.10.30.pdf | 200 | https://ghgprotocol.org/sites/default/files/2026-11/Scope2-Workshop-Outcomes-Full-2026.10.30.pdf | 2026-12-21 |
| https://ghgprotocol.org/sites/default/files/2026-11/Scope2-Workshop-Outcomes-Overview-2026.11.10.pdf | 200 | https://ghgprotocol.org/sites/default/files/2026-11/Scope2-Workshop-Outcomes-Overview-2026.11.10.pdf | 2026-12-21 |
| https://ghgprotocol.org/sites/default/files/2026-12/ISB-Meeting25-Minutes-20261118.pdf | 200 | https://ghgprotocol.org/sites/default/files/2026-12/ISB-Meeting25-Minutes-20261118.pdf | 2026-12-21 |
| https://ghgprotocol.org/sites/default/files/standards/Corporate-Value-Chain-Accounting-Reporing-Standard_041613_2.pdf | 200 | https://ghgprotocol.org/sites/default/files/standards/Corporate-Value-Chain-Accounting-Reporing-Standard_041613_2.pdf | 2026-12-21 |
| https://ghgprotocol.org/sites/default/files/standards/Mitigation_Goal_Standard.pdf | 200 | https://ghgprotocol.org/sites/default/files/standards/Mitigation_Goal_Standard.pdf | 2026-12-21 |
| https://ghgprotocol.org/sites/default/files/standards/Policy%20and%20Action%20Standard.pdf | 200 | https://ghgprotocol.org/sites/default/files/standards/Policy%20and%20Action%20Standard.pdf | 2026-12-21 |
| https://ghgprotocol.org/sites/default/files/standards/Product-Life-Cycle-Accounting-Reporting-Standard_041613.pdf | 200 | https://ghgprotocol.org/sites/default/files/standards/Product-Life-Cycle-Accounting-Reporting-Standard_041613.pdf | 2026-12-21 |
| https://ghgprotocol.org/sites/default/files/standards/Scope3_Calculation_Guidance_0.pdf | 200 | https://ghgprotocol.org/sites/default/files/standards/Scope3_Calculation_Guidance_0.pdf | 2026-12-21 |
| https://ghgprotocol.org/sites/default/files/standards/ghg-protocol-revised.pdf | 200 | https://ghgprotocol.org/sites/default/files/standards/ghg-protocol-revised.pdf | 2026-12-21 |
| https://ghgprotocol.org/sites/default/files/standards/ghg_project_accounting.pdf | 200 | https://ghgprotocol.org/sites/default/files/standards/ghg_project_accounting.pdf | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition | 200 | https://github.com/avvohacker/telecom-scope3-transition | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/CHANGELOG.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/CHANGELOG.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/CITATION.cff | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/CITATION.cff | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/LICENSE | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/LICENSE | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/corpus/00-telecom-value-chain.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/corpus/00-telecom-value-chain.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/corpus/01-scopes-boundaries-consolidation.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/corpus/01-scopes-boundaries-consolidation.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/corpus/02-scope3-categories.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/corpus/02-scope3-categories.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/corpus/03-data-quality-uncertainty.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/corpus/03-data-quality-uncertainty.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/corpus/04-emission-factors.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/corpus/04-emission-factors.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/corpus/05-cat1-purchased-goods-services.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/corpus/05-cat1-purchased-goods-services.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/corpus/06-cat2-capital-goods.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/corpus/06-cat2-capital-goods.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/corpus/07-cat3-fuel-energy-related.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/corpus/07-cat3-fuel-energy-related.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/corpus/08-other-upstream.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/corpus/08-other-upstream.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/corpus/09-downstream-non-use.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/corpus/09-downstream-non-use.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/corpus/10-cat11-use-of-sold-products.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/corpus/10-cat11-use-of-sold-products.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/corpus/11-cat15-investments.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/corpus/11-cat15-investments.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/corpus/12-network-energy-efficiency.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/corpus/12-network-energy-efficiency.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/corpus/13-renewables-self-generation.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/corpus/13-renewables-self-generation.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/corpus/14-circular-economy.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/corpus/14-circular-economy.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/corpus/15-supplier-engagement.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/corpus/15-supplier-engagement.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/corpus/16-target-setting-sbti.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/corpus/16-target-setting-sbti.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/corpus/17-transition-plan-frameworks.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/corpus/17-transition-plan-frameworks.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/corpus/18-transition-plan-components.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/corpus/18-transition-plan-components.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/corpus/19-measurement-workflow.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/corpus/19-measurement-workflow.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/corpus/20-calculation-recipes.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/corpus/20-calculation-recipes.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/corpus/21-enablement-avoided-emissions.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/corpus/21-enablement-avoided-emissions.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/corpus/22-csrd-esrs-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/corpus/22-csrd-esrs-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/corpus/23-esrs-e1-1-transition-plan.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/corpus/23-esrs-e1-1-transition-plan.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/corpus/24-data-centres-ai-demand.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/corpus/24-data-centres-ai-demand.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/corpus/reference/bibliography.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/corpus/reference/bibliography.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/corpus/reference/company-data-cards.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/corpus/reference/company-data-cards.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/corpus/reference/glossary.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/corpus/reference/glossary.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/corpus/reference/verification.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/corpus/reference/verification.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/dist/tables.sha256 | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/dist/tables.sha256 | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/docs/numbers/verification-summary.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/docs/numbers/verification-summary.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/docs/verification-guide.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/docs/verification-guide.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/adem/adem-arcep-2025-update.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/adem/adem-arcep-2025-update.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/adem/adem-arcep.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/adem/adem-arcep.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/aib/aib-european-residual-mixes-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/aib/aib-european-residual-mixes-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/airtel/airtel-brsr-fy2025-26.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/airtel/airtel-brsr-fy2025-26.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/alphabet/alphabet-environmental-report-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/alphabet/alphabet-environmental-report-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/amazon/amazon-sustainability-report-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/amazon/amazon-sustainability-report-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/americantower/american-tower-energy-ghg-data-supplement-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/americantower/american-tower-energy-ghg-data-supplement-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/americantower/american-tower-sustainability-report-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/americantower/american-tower-sustainability-report-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/apple/apple-environmental-progress-report-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/apple/apple-environmental-progress-report-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/apple/apple-iphone-17-per-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/apple/apple-iphone-17-per-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/asus/asus-zenbook-s16-ux5606s-pcf-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/asus/asus-zenbook-s16-ux5606s-pcf-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/att/att-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/att/att-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/att/att-crkpi-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/att/att-crkpi-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/att/att-ghg-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/att/att-ghg-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/att/att-tcfd-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/att/att-tcfd-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/belkhir/belkhir-elmeligi-ict-footprint-2018.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/belkhir/belkhir-elmeligi-ict-footprint-2018.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/bergmark/bergmark-ict-effects-methodology-part2-2020.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/bergmark/bergmark-ict-effects-methodology-part2-2020.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/bieser/bieser-2024.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/bieser/bieser-2024.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/bt/bt-ar-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/bt/bt-ar-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/bt/bt-ar-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/bt/bt-ar-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/bt/bt-cdp-climate-response-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/bt/bt-cdp-climate-response-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/bt/bt-climate-transition-plan-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/bt/bt-climate-transition-plan-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/bt/bt-crp-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/bt/bt-crp-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/bt/bt-esg-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/bt/bt-esg-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/bt/bt-method-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/bt/bt-method-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/bt/bt-scope3-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/bt/bt-scope3-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cdp/cdp-accounting-scope-2-emissions-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cdp/cdp-accounting-scope-2-emissions-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cdp/cdp-climate-change-scoring-essential-criteria-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cdp/cdp-climate-change-scoring-essential-criteria-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cdp/cdp-conversion-fuel-data-mwh-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cdp/cdp-conversion-fuel-data-mwh-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cdp/cdp-full-corporate-questionnaire-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cdp/cdp-full-corporate-questionnaire-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cdp/cdp-full-corporate-scoring-methodology-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cdp/cdp-full-corporate-scoring-methodology-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cdp/cdp-instruments-retirement-cancellation-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cdp/cdp-instruments-retirement-cancellation-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cdp/cdp-renewable-electricity-procurement-insight-2023.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cdp/cdp-renewable-electricity-procurement-insight-2023.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cdp/cdp-restatements-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cdp/cdp-restatements-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cdp/cdp-science-based-targets-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cdp/cdp-science-based-targets-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cdp/cdp-scope3-categories-by-sector-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cdp/cdp-scope3-categories-by-sector-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cdp/cdp-special-conditions-scope-1-emissions-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cdp/cdp-special-conditions-scope-1-emissions-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cdp/cdp-supplier-engagement-assessment-methodology-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cdp/cdp-supplier-engagement-assessment-methodology-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cdp/cdp-supply-chain-scope3-guidance-2023.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cdp/cdp-supply-chain-scope3-guidance-2023.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cdp/cdp-transition-plans-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cdp/cdp-transition-plans-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cdp/cdp-verification-faq-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cdp/cdp-verification-faq-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cdp/cdp-water-accounting-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cdp/cdp-water-accounting-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cdp/cdp-water-security-essential-criteria-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cdp/cdp-water-security-essential-criteria-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cellnex/cellnex-2024.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cellnex/cellnex-2024.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cellnex/cellnex-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cellnex/cellnex-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cellnex/cellnex-cdp-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cellnex/cellnex-cdp-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cellnex/cellnex-climate-transition-plan-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cellnex/cellnex-climate-transition-plan-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cellnex/cellnex-integrated-annual-report-2024.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cellnex/cellnex-integrated-annual-report-2024.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cellnex/cellnex-integrated-annual-report-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cellnex/cellnex-integrated-annual-report-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/chunghwa/chunghwa-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/chunghwa/chunghwa-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/chunghwa/chunghwa-tcfd-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/chunghwa/chunghwa-tcfd-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cisco/cisco-8011-lca-2023.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cisco/cisco-8011-lca-2023.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cisco/cisco-8201-sys-lca-2024.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cisco/cisco-8201-sys-lca-2024.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cisco/cisco-c8300-1n1s-6t-lca-2024.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cisco/cisco-c8300-1n1s-6t-lca-2024.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cisco/cisco-c9300-48p-lca-2024.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cisco/cisco-c9300-48p-lca-2024.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cisco/cisco-c9500-48y4c-lca-2024.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cisco/cisco-c9500-48y4c-lca-2024.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cisco/cisco-cw9166i-lca-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cisco/cisco-cw9166i-lca-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cisco/cisco-cw9171i-lca-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cisco/cisco-cw9171i-lca-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cisco/cisco-cw9178i-lca-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cisco/cisco-cw9178i-lca-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cisco/cisco-fy25-purpose-report.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cisco/cisco-fy25-purpose-report.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cisco/cisco-ie-3105-8t2c-e-lca-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cisco/cisco-ie-3105-8t2c-e-lca-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cisco/cisco-ie-3505-8p3s-e-lca-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cisco/cisco-ie-3505-8p3s-e-lca-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cisco/cisco-ie-9310-16p8s4xe-lca-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cisco/cisco-ie-9310-16p8s4xe-lca-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cisco/cisco-ir1101-k9-lca-2024.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cisco/cisco-ir1101-k9-lca-2024.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cisco/cisco-iw9167e-lca-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cisco/cisco-iw9167e-lca-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cisco/cisco-mds-9148v-pcf-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cisco/cisco-mds-9148v-pcf-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cisco/cisco-mx67-lca-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cisco/cisco-mx67-lca-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cisco/cisco-n9324c-se1u-lca-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cisco/cisco-n9324c-se1u-lca-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ckh/ckh-cdp-2022.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ckh/ckh-cdp-2022.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ckh/ckh-ghg.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ckh/ckh-ghg.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ckh/ckh-sr-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ckh/ckh-sr-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ckh/ckh-tcfd-2022.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ckh/ckh-tcfd-2022.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/commscope/commscope-equipment-racks-epd-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/commscope/commscope-equipment-racks-epd-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/commscope/commscope-hca-emea-epd-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/commscope/commscope-hca-emea-epd-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/commscope/commscope-propel-modules-epd-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/commscope/commscope-propel-modules-epd-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/commscope/commscope-tenio-closure-epd-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/commscope/commscope-tenio-closure-epd-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/connect/connect-europe-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/connect/connect-europe-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cordella-2021.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cordella-2021.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/coresite/coresite-sustainability-report-2021.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/coresite/coresite-sustainability-report-2021.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/coroama/coroama-ict-effects-methodology-part1-2020.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/coroama/coroama-ict-effects-methodology-part1-2020.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/crowncastle/crown-castle-environmental-data-tables-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/crowncastle/crown-castle-environmental-data-tables-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/crowncastle/crown-castle-sustainability-report-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/crowncastle/crown-castle-sustainability-report-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/crowncastle/crown-castle-tcfd-index-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/crowncastle/crown-castle-tcfd-index-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cyrusone/cyrusone-sustainability-report-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/cyrusone/cyrusone-sustainability-report-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/dell/dell-fy26-impact-by-the-numbers.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/dell/dell-fy26-impact-by-the-numbers.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/desnz/desnz-2026-methodology.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/desnz/desnz-2026-methodology.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/desnz/desnz-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/desnz/desnz-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/digitalbridge/digitalbridge-esg-report-2023.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/digitalbridge/digitalbridge-esg-report-2023.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/digitalrealty/digital-realty-impact-report-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/digitalrealty/digital-realty-impact-report-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/docomo/docomo-sustainability-report-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/docomo/docomo-sustainability-report-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/dt/dt-ar-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/dt/dt-ar-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/dt/dt-cr-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/dt/dt-cr-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ecoinvent/ecoinvent-3-data-quality-guideline-2013.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ecoinvent/ecoinvent-3-data-quality-guideline-2013.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ecorating/ecorating-methodology.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ecorating/ecorating-methodology.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ecorating/ecorating-statistics-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ecorating/ecorating-statistics-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/edotco/edotco-sustainability-report-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/edotco/edotco-sustainability-report-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/edquist/edquist-mobile-broadband-co2-2024.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/edquist/edquist-mobile-broadband-co2-2024.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/epa/epa-direct-emissions-fugitive-2023.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/epa/epa-direct-emissions-fugitive-2023.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/epa/epa-direct-emissions-mobile-combustion-2023.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/epa/epa-direct-emissions-mobile-combustion-2023.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/epa/epa-direct-emissions-stationary-combustion-2023.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/epa/epa-direct-emissions-stationary-combustion-2023.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/epa/epa-egrid2023-summary-tables.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/epa/epa-egrid2023-summary-tables.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/epa/epa-egrid2023-technical-guide.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/epa/epa-egrid2023-technical-guide.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/epa/epa-ghg-emission-factors-hub-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/epa/epa-ghg-emission-factors-hub-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/epa/epa-indirect-emissions-purchased-electricity-2023.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/epa/epa-indirect-emissions-purchased-electricity-2023.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/equinix/equinix-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/equinix/equinix-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/equinix/equinix-cdp-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/equinix/equinix-cdp-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/equinix/equinix-climate-risk-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/equinix/equinix-climate-risk-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/equinix/equinix-report-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/equinix/equinix-report-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ercan/ercan-smartphone-lca-2016.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ercan/ercan-smartphone-lca-2016.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ericsson/ericsson-no-public-product-pcf.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ericsson/ericsson-no-public-product-pcf.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ericsson/ericsson-ran.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ericsson/ericsson-ran.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/esrs/esrs-vc-2026-1560.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/esrs/esrs-vc-2026-1560.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/eu/csrd-2022-2464.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/eu/csrd-2022-2464.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/eu/csrd-2026-470.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/eu/csrd-2026-470.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/eu/esrs-2023-2772.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/eu/esrs-2023-2772.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/eu/esrs-2026-1563.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/eu/esrs-2026-1563.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/eu/eu-accounting-directive-2013-34.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/eu/eu-accounting-directive-2013-34.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/eu/eu-audit-directive-2006-43.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/eu/eu-audit-directive-2006-43.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/eu/eu-dc-2024.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/eu/eu-dc-2024.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/eu/eu-ets-directive-2003-87-consolidated-2024.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/eu/eu-ets-directive-2003-87-consolidated-2024.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/eu/eu-taxonomy-climate-delegated-regulation-2021-2139.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/eu/eu-taxonomy-climate-delegated-regulation-2021-2139.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/eu/eu-taxonomy-regulation-2020-852.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/eu/eu-taxonomy-regulation-2020-852.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/eu/eu-transparency-directive-2004-109.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/eu/eu-transparency-directive-2004-109.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/eu/ifrs-s1-general-requirements-2023.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/eu/ifrs-s1-general-requirements-2023.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/eu/ifrs-s2-ibg-telecom-2023.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/eu/ifrs-s2-ibg-telecom-2023.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/eu/ifrs-s2.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/eu/ifrs-s2.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/eu/ifrs-transition-guidance.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/eu/ifrs-transition-guidance.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/eurostat/eurostat-nace-rev2-2008.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/eurostat/eurostat-nace-rev2-2008.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/everpure/everpure-flashblade-family-pcf-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/everpure/everpure-flashblade-family-pcf-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/exiobase/exiobase-3-2018.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/exiobase/exiobase-3-2018.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/fairphone/fairphone-gen6-lca-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/fairphone/fairphone-gen6-lca-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/fibercop/fibercop-sustainability-statement-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/fibercop/fibercop-sustainability-statement-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/flexential/flexential-esg-report-fy2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/flexential/flexential-esg-report-fy2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/fortinet/fortinet-fortigate-50g-40f-epd-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/fortinet/fortinet-fortigate-50g-40f-epd-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/framework/framework-laptop-2022-lca-2023.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/framework/framework-laptop-2022-lca-2023.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/freitag/freitag-ict-climate-critique-2021.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/freitag/freitag-ict-climate-critique-2021.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/frontier/frontier-sustainability-report-2023.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/frontier/frontier-sustainability-report-2023.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/furberg/furberg-ict-guidelines-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/furberg/furberg-ict-guidelines-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/gesi/gesi-digital-infrastructure-ai-2024.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/gesi/gesi-digital-infrastructure-ai-2024.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ghgp/ghgp-corp-2004.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ghgp/ghgp-corp-2004.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ghgp/ghgp-cs-p1-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ghgp/ghgp-cs-p1-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ghgp/ghgp-faq.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ghgp/ghgp-faq.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ghgp/ghgp-ict-sector-guidance-2017.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ghgp/ghgp-ict-sector-guidance-2017.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ghgp/ghgp-isb-meeting-25-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ghgp/ghgp-isb-meeting-25-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ghgp/ghgp-iso-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ghgp/ghgp-iso-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ghgp/ghgp-mitigation-goal-2014.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ghgp/ghgp-mitigation-goal-2014.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ghgp/ghgp-policy-action-2014.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ghgp/ghgp-policy-action-2014.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ghgp/ghgp-product-standard-2011.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ghgp/ghgp-product-standard-2011.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ghgp/ghgp-project-accounting-2005.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ghgp/ghgp-project-accounting-2005.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ghgp/ghgp-s3-p1-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ghgp/ghgp-s3-p1-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ghgp/ghgp-s3-twg-2026-10-08.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ghgp/ghgp-s3-twg-2026-10-08.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ghgp/ghgp-scope2-guidance-2015.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ghgp/ghgp-scope2-guidance-2015.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ghgp/ghgp-scope2-twg-workshop-summary-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ghgp/ghgp-scope2-twg-workshop-summary-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ghgp/ghgp-scope2-workshop-outcomes-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ghgp/ghgp-scope2-workshop-outcomes-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ghgp/ghgp-scope3-calculation-guidance-2013.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ghgp/ghgp-scope3-calculation-guidance-2013.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ghgp/ghgp-scope3-standard-2011.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ghgp/ghgp-scope3-standard-2011.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ghgprotocol/ghgp-isb-2026-25.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ghgprotocol/ghgp-isb-2026-25.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ghgprotocol/ghgp-s2-outcomes-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ghgprotocol/ghgp-s2-outcomes-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ghgprotocol/ghgp-s3-iso-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ghgprotocol/ghgp-s3-iso-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/google/google-pixel-11-per-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/google/google-pixel-11-per-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/gri/gri-1-foundation-2021.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/gri/gri-1-foundation-2021.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/gri/gri-103-energy-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/gri/gri-103-energy-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/gri/gri-2-general-disclosures-2021.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/gri/gri-2-general-disclosures-2021.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/gri/gri-3-material-topics-2021.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/gri/gri-3-material-topics-2021.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/gri/gri-302-energy-2016.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/gri/gri-302-energy-2016.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/gri/gri-303-water-effluents-2018.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/gri/gri-303-water-effluents-2018.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/gri/gri-305-emissions-2016.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/gri/gri-305-emissions-2016.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/gri/gri-306-waste-2020.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/gri/gri-306-waste-2020.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/gri/gri-308-supplier-environmental-assessment-2016.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/gri/gri-308-supplier-environmental-assessment-2016.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/gri/gri-climate-change-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/gri/gri-climate-change-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/gsma/gsma-achieving-climate-targets-2023.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/gsma/gsma-achieving-climate-targets-2023.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/gsma/gsma-circ.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/gsma/gsma-circ.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/gsma/gsma-climate-transition-planning-guidance-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/gsma/gsma-climate-transition-planning-guidance-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/gsma/gsma-esg-metrics-2024.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/gsma/gsma-esg-metrics-2024.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/gsma/gsma-mnz-2024.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/gsma/gsma-mnz-2024.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/gsma/gsma-mnz-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/gsma/gsma-mnz-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/gsma/gsma-mnz-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/gsma/gsma-mnz-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/gsma/gsma-mobile-economy-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/gsma/gsma-mobile-economy-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/gsma/gsma-mobile-economy-europe-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/gsma/gsma-mobile-economy-europe-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/gsma/gsma-scope3-guidance-2023.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/gsma/gsma-scope3-guidance-2023.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/gsma/gsma-setting-climate-targets-2023.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/gsma/gsma-setting-climate-targets-2023.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/gsma/gsma-water-impacts-telecom-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/gsma/gsma-water-impacts-telecom-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/gsma/gsmai-5g-energy-2020.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/gsma/gsmai-5g-energy-2020.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/gsma/gsmai-going-green-2e-2023.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/gsma/gsmai-going-green-2e-2023.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/gsma/gsmai-going-green-4e-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/gsma/gsmai-going-green-4e-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/gsma/gsmai-true-north-2024.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/gsma/gsmai-true-north-2024.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/helios/helios-towers-annual-report-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/helios/helios-towers-annual-report-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/helios/helios-towers-sustainable-business-addendum-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/helios/helios-towers-sustainable-business-addendum-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/hp/hp-probook-4-g1i-16-pcf-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/hp/hp-probook-4-g1i-16-pcf-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/hp/hp-sustainability-progress-report-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/hp/hp-sustainability-progress-report-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/hpe/hpe-aruba-networking-pcf-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/hpe/hpe-aruba-networking-pcf-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/huawei/huawei-p40-pro-plus-environmental-information-2020.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/huawei/huawei-p40-pro-plus-environmental-information-2020.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/huawei/huawei-sustainability-addendum-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/huawei/huawei-sustainability-addendum-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ibm/ibm-impact-data-summary-2024.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ibm/ibm-impact-data-summary-2024.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ibm/ibm-z16-multiframe-pcf-2023.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ibm/ibm-z16-multiframe-pcf-2023.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/iea/iea-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/iea/iea-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/iea/iea-critical-minerals-outlook-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/iea/iea-critical-minerals-outlook-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/iea/iea-electricity-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/iea/iea-electricity-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/iea/iea-energy-ai.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/iea/iea-energy-ai.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/iea/iea-energy-efficiency-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/iea/iea-energy-efficiency-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/iea/iea-energy-efficiency-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/iea/iea-energy-efficiency-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/iea/iea-key-ai-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/iea/iea-key-ai-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/iea/iea-weo-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/iea/iea-weo-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/iea/iea-weo-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/iea/iea-weo-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/iea/iea-world-energy-investment-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/iea/iea-world-energy-investment-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ihs/ihs-towers-sustainability-report-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ihs/ihs-towers-sustainability-report-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/intel/intel-corporate-responsibility-report-2025-26.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/intel/intel-corporate-responsibility-report-2025-26.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ipcc/ipcc-ar5-wg1-ch8-2013.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ipcc/ipcc-ar5-wg1-ch8-2013.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ipcc/ipcc-ar6-synthesis-report-2023.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ipcc/ipcc-ar6-synthesis-report-2023.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ipcc/ipcc-ar6-wg1-ch7-2021.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ipcc/ipcc-ar6-wg1-ch7-2021.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ipcc/ipcc-ar6-wg1-spm-2021.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ipcc/ipcc-ar6-wg1-spm-2021.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ipcc/ipcc-ar6-wg3-spm-2022.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ipcc/ipcc-ar6-wg3-spm-2022.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ipcc/ipcc-ar6-wg3-technical-summary-2022.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ipcc/ipcc-ar6-wg3-technical-summary-2022.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ipcc/ipcc-sr15-spm-2018.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ipcc/ipcc-sr15-spm-2018.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ironmountain/iron-mountain-sustainability-report-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ironmountain/iron-mountain-sustainability-report-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/iso/iso-30134-2.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/iso/iso-30134-2.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/iso/iso-iwa-42-net-zero-guidelines-2022.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/iso/iso-iwa-42-net-zero-guidelines-2022.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/itu/itu-e-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/itu/itu-e-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/itu/itu-facts-and-figures-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/itu/itu-facts-and-figures-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/itu/itu-facts-and-figures-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/itu/itu-facts-and-figures-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/itu/itu-global-e-waste-monitor-2024.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/itu/itu-global-e-waste-monitor-2024.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/itu/itu-l1024.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/itu/itu-l1024.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/itu/itu-l1037.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/itu/itu-l1037.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/itu/itu-l1390.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/itu/itu-l1390.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/itu/itu-l1400-2023.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/itu/itu-l1400-2023.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/itu/itu-l1410.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/itu/itu-l1410.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/itu/itu-l1420-2012.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/itu/itu-l1420-2012.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/itu/itu-l1450-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/itu/itu-l1450-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/itu/itu-l1450.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/itu/itu-l1450.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/itu/itu-l1470-2020.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/itu/itu-l1470-2020.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/itu/itu-l1471-2023.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/itu/itu-l1471-2023.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/itu/itu-l1480.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/itu/itu-l1480.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/itu/itu-sup57-2023.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/itu/itu-sup57-2023.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/itu/itu-sup64.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/itu/itu-sup64.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/itu/itu-wba-greening-digital-companies-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/itu/itu-wba-greening-digital-companies-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/itu/itu-wba-greening-digital-companies-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/itu/itu-wba-greening-digital-companies-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/jrc/jrc-2020.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/jrc/jrc-2020.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/kddi/kddi-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/kddi/kddi-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/kddi/kddi-tcfd-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/kddi/kddi-tcfd-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/kpn/kpn-climate-transition-plan-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/kpn/kpn-climate-transition-plan-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/kpn/kpn-integrated-annual-report-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/kpn/kpn-integrated-annual-report-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/lenovo/lenovo-esg-report-2025-26.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/lenovo/lenovo-esg-report-2025-26.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/lenovo/lenovo-thinkpad-e14-gen4-pcf-2022.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/lenovo/lenovo-thinkpad-e14-gen4-pcf-2022.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/lenovo/lenovo-thinksystem-sr665-v3-pcf-2022.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/lenovo/lenovo-thinksystem-sr665-v3-pcf-2022.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/lg/lg-electronics-sustainability-report-2025-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/lg/lg-electronics-sustainability-report-2025-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/lovehagen/lovehagen-user-devices-embodied-2023.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/lovehagen/lovehagen-user-devices-embodied-2023.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/lunden/lunden-european-telecom-operators-2022.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/lunden/lunden-european-telecom-operators-2022.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/malmodin/malmodin-future-carbon-footprint-2013.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/malmodin/malmodin-future-carbon-footprint-2013.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/malmodin/malmodin-ict-em-2010.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/malmodin/malmodin-ict-em-2010.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/malmodin/malmodin-ict-network-operators-2018.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/malmodin/malmodin-ict-network-operators-2018.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/malmodin/malmodin-ict-sector-2020-outcome.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/malmodin/malmodin-ict-sector-2020-outcome.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/malmodin/malmodin-ict-solutions-2030-2015.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/malmodin/malmodin-ict-solutions-2030-2015.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/malmodin/malmodin-just-measure-it-2023.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/malmodin/malmodin-just-measure-it-2023.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/malmodin/malmodin-lunden-ict-em-2018.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/malmodin/malmodin-lunden-ict-em-2018.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/malmodin/malmodin-sweden-ict-em-2016.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/malmodin/malmodin-sweden-ict-em-2016.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/meta/meta-sustainability-report-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/meta/meta-sustainability-report-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/microsoft/microsoft-environmental-sustainability-report-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/microsoft/microsoft-environmental-sustainability-report-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/microsoft/microsoft-surface-laptop-business-15-8th-ecoprofile-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/microsoft/microsoft-surface-laptop-business-15-8th-ecoprofile-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/mtn/mtn-fy25-climate-report.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/mtn/mtn-fy25-climate-report.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/mtn/mtn-fy25-sustainability-report.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/mtn/mtn-fy25-sustainability-report.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/mytton/mytton-network-energy-power-model-2024.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/mytton/mytton-network-energy-power-model-2024.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ngmn/ngmn-energy-efficiency-roadmap-2024.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ngmn/ngmn-energy-efficiency-roadmap-2024.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ngmn/ngmn-energy-management-flexibility-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ngmn/ngmn-energy-management-flexibility-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ngmn/ngmn-esr.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ngmn/ngmn-esr.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ngmn/ngmn-metering-ran-transport-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/ngmn/ngmn-metering-ran-transport-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/nokia/nokia-2025-sustainability-statement.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/nokia/nokia-2025-sustainability-statement.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/nokia/nokia-epd-no-public-declaration.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/nokia/nokia-epd-no-public-declaration.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/nothing/nothing-phone-3-sustainability-report-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/nothing/nothing-phone-3-sustainability-report-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/nttdata/ntt-global-data-centers-sustainability-report-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/nttdata/ntt-global-data-centers-sustainability-report-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/nvidia/nvidia-hgx-b200-pcf-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/nvidia/nvidia-hgx-b200-pcf-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/oecd/oecd-digital-economy-society-outlook-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/oecd/oecd-digital-economy-society-outlook-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/oecd/oecd-networks.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/oecd/oecd-networks.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/oracle/oracle-environmental-social-impact-datasheet-fy26.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/oracle/oracle-environmental-social-impact-datasheet-fy26.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/orange/orange-cdp-climate-response-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/orange/orange-cdp-climate-response-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/orange/orange-climate-transition-plan-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/orange/orange-climate-transition-plan-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/orange/orange-urd-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/orange/orange-urd-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/pasek/pasek-world-wide-web-carbon-2023.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/pasek/pasek-world-wide-web-carbon-2023.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/pcaf/pcaf-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/pcaf/pcaf-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/pcaf/pcaf-part-b-facilitated-emissions-2023.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/pcaf/pcaf-part-b-facilitated-emissions-2023.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/phoenix/phoenix-tower-sustainability-report-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/phoenix/phoenix-tower-sustainability-report-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/proximus/proximus-integrated-annual-report-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/proximus/proximus-integrated-annual-report-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/proximus/proximus-societal-impact-report-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/proximus/proximus-societal-impact-report-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/qts/qts-sustainability-report-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/qts/qts-sustainability-report-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/qualcomm/qualcomm-corporate-responsibility-report-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/qualcomm/qualcomm-corporate-responsibility-report-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/radonjic/radonjic-tompa-telecom-scope3-2018.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/radonjic/radonjic-tompa-telecom-scope3-2018.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/re100/re100-technical-criteria-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/re100/re100-technical-criteria-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/rittal/rittal-vx25-basic-enclosure-pcf-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/rittal/rittal-vx25-basic-enclosure-pcf-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/samsung/samsung-electronics-sustainability-report-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/samsung/samsung-electronics-sustainability-report-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/samsung/samsung-galaxy-s26-environmental-report-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/samsung/samsung-galaxy-s26-environmental-report-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/sba/sba-sustainability-report-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/sba/sba-sustainability-report-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/sbti/sbti-actions-market-instruments-v2-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/sbti/sbti-actions-market-instruments-v2-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/sbti/sbti-cnz-v2-clar-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/sbti/sbti-cnz-v2-clar-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/sbti/sbti-cnzs-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/sbti/sbti-cnzs-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/sbti/sbti-cnzs-criteria-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/sbti/sbti-cnzs-criteria-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/sbti/sbti-cnzs-v2-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/sbti/sbti-cnzs-v2-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/sbti/sbti-cnzs-v2-consultation-tor-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/sbti/sbti-cnzs-v2-consultation-tor-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/sbti/sbti-cnzs-v2-main-changes-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/sbti/sbti-cnzs-v2-main-changes-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/sbti/sbti-cnzs-v2-tor-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/sbti/sbti-cnzs-v2-tor-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/sbti/sbti-cnzs-v2-transition-guide-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/sbti/sbti-cnzs-v2-transition-guide-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/sbti/sbti-corporate-submission-manual-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/sbti/sbti-corporate-submission-manual-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/sbti/sbti-financial-institutions-net-zero-standard-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/sbti/sbti-financial-institutions-net-zero-standard-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/sbti/sbti-ict-2020.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/sbti/sbti-ict-2020.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/sbti/sbti-near-term-criteria-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/sbti/sbti-near-term-criteria-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/sbti/sbti-sop-target-validation-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/sbti/sbti-sop-target-validation-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/sbti/sbti-supplier-engagement-guidance-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/sbti/sbti-supplier-engagement-guidance-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/sbti/sbti-understanding-scope-2-v2-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/sbti/sbti-understanding-scope-2-v2-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/schneider/schneider-electric-sustainability-report-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/schneider/schneider-electric-sustainability-report-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/seagate/seagate-exos-24tb-sustainability-report-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/seagate/seagate-exos-24tb-sustainability-report-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/siemens/siemens-sustainability-statement-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/siemens/siemens-sustainability-statement-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/skt/skt-climate-report-2025-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/skt/skt-climate-report-2025-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/skt/skt-sustainability-report-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/skt/skt-sustainability-report-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/supermicro/supermicro-bigtwin-sys-621bt-dnc8r-pcf-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/supermicro/supermicro-bigtwin-sys-621bt-dnc8r-pcf-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/swisscom/swisscom-annual-report-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/swisscom/swisscom-annual-report-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/synology/synology-rackstation-rs3626xs-cfr-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/synology/synology-rackstation-rs3626xs-cfr-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/tds/tds-esg-report-2023.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/tds/tds-esg-report-2023.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/tele2/tele2-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/tele2/tele2-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/tele2/tele2-tcfd-2023.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/tele2/tele2-tcfd-2023.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/telefonica/telefonica-aenor-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/telefonica/telefonica-aenor-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/telefonica/telefonica-ar-2023.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/telefonica/telefonica-ar-2023.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/telefonica/telefonica-ar-2024.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/telefonica/telefonica-ar-2024.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/telefonica/telefonica-ar-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/telefonica/telefonica-ar-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/telefonica/telefonica-cdp-climate-response-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/telefonica/telefonica-cdp-climate-response-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/telefonica/telefonica-climate-action-plan-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/telefonica/telefonica-climate-action-plan-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/telekom/dt-ar-2024.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/telekom/dt-ar-2024.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/telekom/telekom-cdp-climate-response-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/telekom/telekom-cdp-climate-response-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/telekom/telekom-climate-transition-plan-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/telekom/telekom-climate-transition-plan-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/telenor/telenor-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/telenor/telenor-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/telenor/telenor-cdp-2020.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/telenor/telenor-cdp-2020.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/telenor/telenor-climate-transition-plan-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/telenor/telenor-climate-transition-plan-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/telia/telia-ar-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/telia/telia-ar-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/telia/telia-climate-transition-plan-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/telia/telia-climate-transition-plan-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/telstra/telstra-bigger-picture-report-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/telstra/telstra-bigger-picture-report-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/telstra/telstra-cdp-response-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/telstra/telstra-cdp-response-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/tim/tim-ar-2024.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/tim/tim-ar-2024.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/tim/tim-ar-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/tim/tim-ar-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/tim/tim-brasil-cdp-climate-response-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/tim/tim-brasil-cdp-climate-response-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/tim/tim-climate-transition-plan-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/tim/tim-climate-transition-plan-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/tim/tim-sr-2023.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/tim/tim-sr-2023.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/tmobile/tmobile-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/tmobile/tmobile-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/tmobile/tmobile-cdp-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/tmobile/tmobile-cdp-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/tmobile/tmobile-crr-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/tmobile/tmobile-crr-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/tpt/tpt-asset-managers-2024.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/tpt/tpt-asset-managers-2024.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/tpt/tpt-asset-owners-2024.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/tpt/tpt-asset-owners-2024.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/tpt/tpt-banks-2024.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/tpt/tpt-banks-2024.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/tpt/tpt-disclosure-framework-2023.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/tpt/tpt-disclosure-framework-2023.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/tpt/tpt-esrs-comparison-2023.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/tpt/tpt-esrs-comparison-2023.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/tpt/tpt-eupg-2024.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/tpt/tpt-eupg-2024.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/tpt/tpt-explore-disclosure-recommendations-2024.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/tpt/tpt-explore-disclosure-recommendations-2024.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/tpt/tpt-ifrs-s2-technical-mapping-2023.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/tpt/tpt-ifrs-s2-technical-mapping-2023.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/tpt/tpt-metals-mining-2024.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/tpt/tpt-metals-mining-2024.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/tpt/tpt-oil-gas-2024.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/tpt/tpt-oil-gas-2024.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/tpt/tpt-sector-summary-2024.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/tpt/tpt-sector-summary-2024.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/tpt/tpt-transition-planning-cycle-2024.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/tpt/tpt-transition-planning-cycle-2024.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/tsmc/tsmc-form-20-f-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/tsmc/tsmc-form-20-f-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/tuvrheinland/tuv-rheinland-cellnex-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/tuvrheinland/tuv-rheinland-cellnex-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/unctad/unctad-der-2024.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/unctad/unctad-der-2024.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/unfccc/unfccc-kyoto-protocol-1998.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/unfccc/unfccc-kyoto-protocol-1998.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/unfccc/unfccc-paris-agreement-2015.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/unfccc/unfccc-paris-agreement-2015.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/vantage/vantage-data-centers-sustainability-report-2024-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/vantage/vantage-data-centers-sustainability-report-2024-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/vantage/vantage-towers-sustainability-report-fy25.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/vantage/vantage-towers-sustainability-report-fy25.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/verizon/verizon-2024.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/verizon/verizon-2024.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/verizon/verizon-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/verizon/verizon-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/verizon/verizon-emissions.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/verizon/verizon-emissions.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/verizon/verizon-tcfd-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/verizon/verizon-tcfd-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/vertiv/vertiv-responsible-business-report-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/vertiv/vertiv-responsible-business-report-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/vodafone/vodafone-ar-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/vodafone/vodafone-ar-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/vodafone/vodafone-cdp-climate-response-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/vodafone/vodafone-cdp-climate-response-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/vodafone/vodafone-climate-transition-plan-2025-2027.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/vodafone/vodafone-climate-transition-plan-2025-2027.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/vodafone/vodafone-esg-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/vodafone/vodafone-esg-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/westerndigital/western-digital-ultrastar-dc-hc555-pcf-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/westerndigital/western-digital-ultrastar-dc-hc555-pcf-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/worldbank/world-bank-carbon-pricing-2026.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/worldbank/world-bank-carbon-pricing-2026.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/worldbank/world-bank-greentel.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/worldbank/world-bank-greentel.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/xiaomi/xiaomi-15-series-per-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/xiaomi/xiaomi-15-series-per-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/xiaomi/xiaomi-annual-report-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/xiaomi/xiaomi-annual-report-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/zte/zte-sustainability-report-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/zte/zte-sustainability-report-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/zte/zte-tim-hub-zxhn-h2740-epd-2025.md | 200 | https://github.com/avvohacker/telecom-scope3-transition/blob/main/sources/zte/zte-tim-hub-zxhn-h2740-epd-2025.md | 2026-12-21 |
| https://github.com/avvohacker/telecom-scope3-transition/issues | 200 | https://github.com/avvohacker/telecom-scope3-transition/issues | 2026-12-21 |
| https://global.download.synology.com/download/Document/Hardware/CarbonFootprintReport/RackStation/26-year/RS3626xs/enu/RS3626xs_CFR_enu.pdf | 200 | https://global.download.synology.com/download/Document/Hardware/CarbonFootprintReport/RackStation/26-year/RS3626xs/enu/RS3626xs_CFR_enu.pdf | 2026-12-21 |
| https://globalreporting.org/pdf.ashx?id=12334 | 200 | https://globalreporting.org/pdf.ashx?id=12334 | 2026-12-21 |
| https://globalreporting.org/pdf.ashx?id=12358 | 200 | https://globalreporting.org/pdf.ashx?id=12358 | 2026-12-21 |
| https://globalreporting.org/pdf.ashx?id=12453 | 200 | https://globalreporting.org/pdf.ashx?id=12453 | 2026-12-21 |
| https://globalreporting.org/pdf.ashx?id=12467 | 200 | https://globalreporting.org/pdf.ashx?id=12467 | 2026-12-21 |
| https://globalreporting.org/pdf.ashx?id=12488 | 200 | https://globalreporting.org/pdf.ashx?id=12488 | 2026-12-21 |
| https://globalreporting.org/pdf.ashx?id=12510 | 200 | https://globalreporting.org/pdf.ashx?id=12510 | 2026-12-21 |
| https://globalreporting.org/pdf.ashx?id=12521 | 200 | https://globalreporting.org/pdf.ashx?id=12521 | 2026-12-21 |
| https://globalreporting.org/pdf.ashx?id=12532 | 200 | https://globalreporting.org/pdf.ashx?id=12532 | 2026-12-21 |
| https://globalreporting.org/pdf.ashx?id=29514 | 200 | https://globalreporting.org/pdf.ashx?id=29514 | 2026-12-21 |
| https://globalreporting.org/pdf.ashx?id=29537 | 200 | https://globalreporting.org/pdf.ashx?id=29537 | 2026-12-21 |
| https://go2.digitalrealty.com/rs/087-YZJ-646/images/Report_Digital_Realty_2605_Impact_Report.pdf | 200 | https://go2.digitalrealty.com/rs/087-YZJ-646/images/Report_Digital_Realty_2605_Impact_Report.pdf | 2026-12-21 |
| https://gsma.com/solutions-and-impact/connectivity-for-good/external-affairs/climate-action/climate-action-toolkit/wp-content/uploads/2023/12/Setting-Climate-Targets-2023.pdf | 200 | https://www.gsma.com/solutions-and-impact/connectivity-for-good/external-affairs/climate-action/climate-action-toolkit/wp-content/uploads/2023/12/Setting-Climate-Targets-2023.pdf | 2026-12-21 |
| https://gsmaintelligence.com/research/research-file-download?reportId=78352&assetId=78356 | 200 | https://www.gsmaintelligence.com/research/research-file-download?reportId=78352&assetId=78356 | 2026-12-21 |
| https://iea.blob.core.windows.net/assets/1438d3a5-65ca-4a8a-9a41-48b14f2ca7ea/WorldEnergyOutlook2025.pdf | 200 | https://iea.blob.core.windows.net/assets/1438d3a5-65ca-4a8a-9a41-48b14f2ca7ea/WorldEnergyOutlook2025.pdf | 2026-12-21 |
| https://iea.blob.core.windows.net/assets/19c60aa0-ee07-4a20-a138-33c967ac5008/GlobalCriticalMineralsOutlook2026.pdf | 200 | https://iea.blob.core.windows.net/assets/19c60aa0-ee07-4a20-a138-33c967ac5008/GlobalCriticalMineralsOutlook2026.pdf | 2026-12-21 |
| https://iea.blob.core.windows.net/assets/23a80bb2-6985-4507-ab99-c1d700f6548b/EnergyEfficiency2025.pdf | 200 | https://iea.blob.core.windows.net/assets/23a80bb2-6985-4507-ab99-c1d700f6548b/EnergyEfficiency2025.pdf | 2026-12-21 |
| https://iea.blob.core.windows.net/assets/3179f7f8-01f6-4dd6-bffa-c9f7b73f1dc9/KeyQuestionsonEnergyandAI.pdf | 200 | https://iea.blob.core.windows.net/assets/3179f7f8-01f6-4dd6-bffa-c9f7b73f1dc9/KeyQuestionsonEnergyandAI.pdf | 2026-12-21 |
| https://iea.blob.core.windows.net/assets/57178a21-bab4-4bb8-9c6d-c526ebe45743/EnergyEfficiency2026.pdf | 200 | https://iea.blob.core.windows.net/assets/57178a21-bab4-4bb8-9c6d-c526ebe45743/EnergyEfficiency2026.pdf | 2026-12-21 |
| https://iea.blob.core.windows.net/assets/64594543-cf6e-4fd9-8238-d3cae35daf48/WorldEnergyInvestment2026.pdf | 200 | https://iea.blob.core.windows.net/assets/64594543-cf6e-4fd9-8238-d3cae35daf48/WorldEnergyInvestment2026.pdf | 2026-12-21 |
| https://iea.blob.core.windows.net/assets/89d1ee44-1629-4c32-bf8f-1fa02fed074c/WorldEnergyOutlook2026.pdf | 200 | https://iea.blob.core.windows.net/assets/89d1ee44-1629-4c32-bf8f-1fa02fed074c/WorldEnergyOutlook2026.pdf | 2026-12-21 |
| https://iea.blob.core.windows.net/assets/b73798cb-e452-42b9-9d8a-07542de7a041/Electricity_2026.pdf | 200 | https://iea.blob.core.windows.net/assets/b73798cb-e452-42b9-9d8a-07542de7a041/Electricity_2026.pdf | 2026-12-21 |
| https://iea.blob.core.windows.net/assets/de9dea13-b07d-42c5-a398-d1b3ae17d866/EnergyandAI.pdf | 200 | https://iea.blob.core.windows.net/assets/de9dea13-b07d-42c5-a398-d1b3ae17d866/EnergyandAI.pdf | 2026-12-21 |
| https://images.nvidia.com/aem-dam/Solutions/documents/HGX-B200-PCF-Summary.pdf | 200 | https://images.nvidia.com/aem-dam/Solutions/documents/HGX-B200-PCF-Summary.pdf | 2026-12-21 |
| https://informeanualintegrado.cellnex.com/files/2024/Informe_Anual_Integrado_2024_EN.pdf | 200 | https://informeanualintegrado.cellnex.com/files/2024/Informe_Anual_Integrado_2024_EN.pdf | 2026-12-21 |
| https://informeanualintegrado.cellnex.com/files/2025/Informe%20Anual%20Integrado%202025_EN.pdf | 200 | https://informeanualintegrado.cellnex.com/files/2025/Informe%20Anual%20Integrado%202025_EN.pdf | 2026-12-21 |
| https://investor.lenovo.com/en/sustainability/reports/FY2026-lenovo-sustainability-report.pdf | 200 | https://investor.lenovo.com/en/sustainability/reports/FY2026-lenovo-sustainability-report.pdf | 2026-12-21 |
| https://investor.lenovo.com/en/sustainability/sustainability_reports.php | 200 | https://investor.lenovo.com/en/sustainability/sustainability_reports.php | 2026-12-21 |
| https://investors.ironmountain.com/sustainability/default.aspx | 200 | https://investors.ironmountain.com/sustainability/default.aspx | 2026-12-21 |
| https://ir.mi.com/environmental-social-governance | 200 | https://ir.mi.com/environmental-social-governance | 2026-12-21 |
| https://itu.int/dms_pub/itu-d/opb/gen/D-GEN-E_WASTE.01-2024-PDF-E.pdf | 200 | https://www.itu.int/dms_pub/itu-d/opb/gen/D-GEN-E_WASTE.01-2024-PDF-E.pdf | 2026-12-21 |
| https://kth.diva-portal.org/smash/get/diva2:1177210/FULLTEXT01 | 200 | https://kth.diva-portal.org/smash/get/diva2:1177210/FULLTEXT01 | 2026-12-21 |
| https://librairie.ademe.fr/ | 200 | https://librairie.ademe.fr/ | 2026-12-21 |
| https://link.springer.com/content/pdf/10.1111/jiec.13119.pdf | 200 | https://link.springer.com/content/pdf/10.1111/jiec.13119.pdf?error=cookies_not_supported&code=e6d3bd59-eee9-4a34-8cce-472dce59a944 | 2026-12-21 |
| https://mdpi-res.com/d_attachment/sustainability/sustainability-10-03027/article_deploy/sustainability-10-03027-v2.pdf | 200 | https://mdpi-res.com/d_attachment/sustainability/sustainability-10-03027/article_deploy/sustainability-10-03027-v2.pdf | 2026-12-21 |
| https://mdpi-res.com/d_attachment/sustainability/sustainability-14-02637/article_deploy/sustainability-14-02637.pdf | 200 | https://mdpi-res.com/d_attachment/sustainability/sustainability-14-02637/article_deploy/sustainability-14-02637.pdf | 2026-12-21 |
| https://newsroom.frontier.com/sustainability | 200 | https://www.verizon.com/about/news | 2026-12-21 |
| https://newsroom.frontier.com/wp-content/uploads/2024/05/frontier-sustainability-report-final-2023.pdf | 200 | https://www.verizon.com/about/news | 2026-12-21 |
| https://nsearchives.nseindia.com/corporate/BHARTIARTL_13072026161647_BRSR1.pdf | 200 | https://nsearchives.nseindia.com/corporate/BHARTIARTL_13072026161647_BRSR1.pdf | 2026-12-21 |
| https://p4-ofp.static.pub/ShareResource/compliance/eco-declaration/pdfs/Batch8/pcf-thinksystem-sr665-v3.pdf | 200 | https://p4-ofp.static.pub/ShareResource/compliance/eco-declaration/pdfs/Batch8/pcf-thinksystem-sr665-v3.pdf | 2026-12-21 |
| https://pmc.ncbi.nlm.nih.gov/articles/PMC8441580/ | 200 | https://pmc.ncbi.nlm.nih.gov/articles/PMC8441580/ | 2026-12-21 |
| https://prod-cms.gsmaintelligence.com/research-file-download?assetId=18922&reportId=52377 | 200 | https://prod-cms.gsmaintelligence.com/research-file-download?assetId=18922&reportId=52377 | 2026-12-21 |
| https://prod-corp-website-cos-1459530570.cos.ap-singapore.myqcloud.com/prod-corp-strapi-asset/EDOTCO%20Sustainability%20Report%202025.pdf | 200 | https://prod-corp-website-cos-1459530570.cos.ap-singapore.myqcloud.com/prod-corp-strapi-asset/EDOTCO%20Sustainability%20Report%202025.pdf | 2026-12-21 |
| https://publications.europa.eu/resource/celex/02003L0087-20240301 | 200 | http://publications.europa.eu/resource/cellar/1c8a1afb-f104-11ee-8e14-01aa75ed71a1.0006.02/DOC_1 | 2026-12-21 |
| https://publications.europa.eu/resource/celex/32023R2772 | 200 | http://publications.europa.eu/resource/cellar/98029000-a070-11ee-b164-01aa75ed71a1.0006.03/DOC_1 | 2026-12-21 |
| https://publications.europa.eu/resource/celex/32024R1364 | 200 | http://publications.europa.eu/resource/cellar/fe730afc-13e7-11ef-a251-01aa75ed71a1.0006.03/DOC_1 | 2026-12-21 |
| https://publications.europa.eu/resource/cellar/1c8a1afb-f104-11ee-8e14-01aa75ed71a1.0006.03/DOC_1 | 200 | https://publications.europa.eu/resource/cellar/1c8a1afb-f104-11ee-8e14-01aa75ed71a1.0006.03/DOC_1 | 2026-12-21 |
| https://publications.europa.eu/resource/cellar/222f03e7-c991-408f-a0f1-f9b680b6433f.0005.02/DOC_1 | 200 | https://publications.europa.eu/resource/cellar/222f03e7-c991-408f-a0f1-f9b680b6433f.0005.02/DOC_1 | 2026-12-21 |
| https://publications.europa.eu/resource/cellar/a8cd02f3-13f5-4235-bb66-2be2a8d42ef5.0005.02/DOC_1 | 200 | https://publications.europa.eu/resource/cellar/a8cd02f3-13f5-4235-bb66-2be2a8d42ef5.0005.02/DOC_1 | 2026-12-21 |
| https://publications.europa.eu/resource/cellar/aef88894-e08d-11e2-9165-01aa75ed71a1.0006.01/DOC_1 | 200 | https://publications.europa.eu/resource/cellar/aef88894-e08d-11e2-9165-01aa75ed71a1.0006.01/DOC_1 | 2026-12-21 |
| https://publications.europa.eu/resource/cellar/e5ba36a8-b454-11ea-bb7a-01aa75ed71a1.0006.01/DOC_1 | 200 | https://publications.europa.eu/resource/cellar/e5ba36a8-b454-11ea-bb7a-01aa75ed71a1.0006.01/DOC_1 | 2026-12-21 |
| https://publications.jrc.ec.europa.eu/repository/bitstream/JRC116106/jrc116106_jrc_e4c_task2_smartphones_final_publ_id.pdf | 200 | https://publications.jrc.ec.europa.eu/repository/bitstream/JRC116106/jrc116106_jrc_e4c_task2_smartphones_final_publ_id.pdf | 2026-12-21 |
| https://publications.jrc.ec.europa.eu/repository/handle/JRC116106 | 200 | https://publications.jrc.ec.europa.eu/repository/handle/JRC116106 | 2026-12-21 |
| https://publications.jrc.ec.europa.eu/repository/handle/JRC124077 | 200 | https://publications.jrc.ec.europa.eu/repository/handle/JRC124077 | 2026-12-21 |
| https://qtsdatacenters.com/sustainability-reports | 200 | http://q.com/sustainability-reports/ | 2026-12-21 |
| https://qtsdatacenters.com/wp-content/uploads/2026/08/2025-QTS-Sustainability-Report.pdf | 200 | http://q.com/wp-content/uploads/2026/08/2025-QTS-Sustainability-Report.pdf | 2026-12-21 |
| https://report.telekom.com/annual-report-2024/_assets/downloads/entire-dtag-ar24.pdf | 200 | https://report.telekom.com/annual-report-2024/_assets/downloads/entire-dtag-ar24.pdf | 2026-12-21 |
| https://report.telekom.com/annual-report-2025/_assets/downloads/entire-dtag-ar25.pdf | 200 | https://report.telekom.com/annual-report-2025/_assets/downloads/entire-dtag-ar25.pdf | 2026-12-21 |
| https://report.telekom.com/cr-report/2025/ | 200 | https://report.telekom.com/cr-report/2025/ | 2026-12-21 |
| https://report.telekom.com/cr-report/2025/_assets/downloads/entire-dtag-cr25.pdf | 200 | https://report.telekom.com/cr-report/2025/_assets/downloads/entire-dtag-cr25.pdf | 2026-12-21 |
| https://report.telekom.com/cr-report/2025/_assets/downloads/env-environment-dtag-cr25.pdf | 200 | https://report.telekom.com/cr-report/2025/_assets/downloads/env-environment-dtag-cr25.pdf | 2026-12-21 |
| https://report.telekom.com/cr-report/2025/environment/circular-economy.html | 200 | https://report.telekom.com/cr-report/2025/environment/circular-economy.html | 2026-12-21 |
| https://report.telekom.com/cr-report/2025/environment/climate-protection.html | 200 | https://report.telekom.com/cr-report/2025/environment/climate-protection.html | 2026-12-21 |
| https://reports.investors.vodafone.com/view/997622618 | 200 | https://reports.investors.vodafone.com/view/997622618 | 2026-12-21 |
| https://reports.swisscom.ch/download/2025/en/swisscom_geschaeftsbericht_gesamt_2025_en.pdf | 200 | https://reports.swisscom.ch/download/2025/en/swisscom_geschaeftsbericht_gesamt_2025_en.pdf | 2026-12-21 |
| https://reports.swisscom.ch/short/2025/en/report-pdf | 200 | https://reports.swisscom.ch/download/2025/en/swisscom_geschaeftsbericht_gesamt_2025_en.pdf | 2026-12-21 |
| https://research.dial.uclouvain.be/bitstreams/d5cfdc74-8131-4501-bbcd-8147919de52d/download | 200 | https://research.dial.uclouvain.be/server/api/core/bitstreams/d5cfdc74-8131-4501-bbcd-8147919de52d/content | 2026-12-21 |
| https://s204.q4cdn.com/148941814/files/doc_downloads/2025-corporate-responsibility-report-1.pdf | 200 | https://s204.q4cdn.com/148941814/files/doc_downloads/2025-corporate-responsibility-report-1.pdf | 2026-12-21 |
| https://s24.q4cdn.com/467862975/files/doc_financials/2023/sr/tds_esg23_08-20-24_final.pdf | 200 | https://s24.q4cdn.com/467862975/files/doc_financials/2023/sr/tds_esg23_08-20-24_final.pdf | 2026-12-21 |
| https://sbanetworkservices.com/files/doc_financials/2025/sr/sbac_2025_Sustainability_Report.pdf | 200 | https://sbanetworkservices.com/files/doc_financials/2025/sr/sbac_2025_Sustainability_Report.pdf | 2026-12-21 |
| https://schema.org | 200 | https://schema.org | 2026-12-21 |
| https://sciencebasedtargets.org/blog/the-sbti-proposes-targeted-clarifications-to-the-corporate-net-zero-standard-v2-opening-public-comment | 200 | https://sciencebasedtargets.org/blog/the-sbti-proposes-targeted-clarifications-to-the-corporate-net-zero-standard-v2-opening-public-comment | 2026-12-21 |
| https://sciencebasedtargets.org/corporate-net-zero-standard-v2 | 200 | https://sciencebasedtargets.org/corporate-net-zero-standard-v2 | 2026-12-21 |
| https://sciencebasedtargets.org/sectors/financial-institutions | 200 | https://sciencebasedtargets.org/financial-institutions | 2026-12-21 |
| https://sciencebasedtargets.org/standards-and-guidance | 200 | https://sciencebasedtargets.org/standards-and-guidance | 2026-12-21 |
| https://static.digitalbridge.com/docs/2023_DBRG_ESGReport.pdf | 200 | https://static.digitalbridge.com/docs/2023_DBRG_ESGReport.pdf | 2026-12-21 |
| https://static.lenovo.com/ww/docs/regulatory/eco-declaration/pcf-thinkpad-e14_r14-gen-4-intel.pdf | 200 | https://static.lenovo.com/ww/docs/regulatory/eco-declaration/pcf-thinkpad-e14_r14-gen-4-intel.pdf | 2026-12-21 |
| https://storage.googleapis.com/gweb-mobius-cdn/sustainability/uploads/d2627e99975c425c71ba9170abc98900b54c4412/Pixel%2011%20Product%20Environmental%20Report.pdf | 200 | https://storage.googleapis.com/gweb-mobius-cdn/sustainability/uploads/d2627e99975c425c71ba9170abc98900b54c4412/Pixel%2011%20Product%20Environmental%20Report.pdf | 2026-12-21 |
| https://storage.pardot.com/25692/17828217331gZWmsT2/atc_sustainability_2025_energy_and_greenhouse_gas_emissions_data_supple.pdf | 200 | https://storage.pardot.com/25692/17828217331gZWmsT2/atc_sustainability_2025_energy_and_greenhouse_gas_emissions_data_supple.pdf | 2026-12-21 |
| https://support.ecoinvent.org/hubfs/Knowledge%20Base/Database/Fundamentals/dataqualityguideline_ecoinvent_3_20130506.pdf | 200 | https://support.ecoinvent.org/hubfs/Knowledge%20Base/Database/Fundamentals/dataqualityguideline_ecoinvent_3_20130506.pdf | 2026-12-21 |
| https://sustainability.aboutamazon.com/2025-amazon-sustainability-report.pdf | 200 | https://sustainability.aboutamazon.com/2025-amazon-sustainability-report.pdf | 2026-12-21 |
| https://sustainability.aboutamazon.com/2025-report | 200 | https://sustainability.aboutamazon.com/2025-report | 2026-12-21 |
| https://sustainability.atmeta.com/sustainability-report/ | 200 | https://sustainability.atmeta.com/sustainability-report/ | 2026-12-21 |
| https://sustainability.atmeta.com/wp-content/uploads/2026/08/Meta-2026-Sustainability-Report.pdf | 200 | https://sustainability.atmeta.com/wp-content/uploads/2026/08/Meta-2026-Sustainability-Report.pdf | 2026-12-21 |
| https://sustainability.att.com/Media/2025SustainabilityUpdate.pdf | 200 | https://sustainability.att.com/Media/2025SustainabilityUpdate.pdf | 2026-12-21 |
| https://sustainability.att.com/Media/ATT-GHG-Basis-of-Calculations-2025.pdf | 200 | https://sustainability.att.com/Media/ATT-GHG-Basis-of-Calculations-2025.pdf | 2026-12-21 |
| https://sustainability.att.com/progress/corporate-responsibility-kpis | 200 | https://sustainability.att.com/progress/corporate-responsibility-kpis | 2026-12-21 |
| https://sustainability.att.com/reports/reporting-frameworks/tcfd | 200 | https://sustainability.att.com/reports/reporting-frameworks/tcfd | 2026-12-21 |
| https://sustainability.google/files/google-2026-environmental-report.pdf | 200 | https://sustainability.google/files/google-2026-environmental-report.pdf | 2026-12-21 |
| https://sustainability.google/google-2026-environmental-report/ | 200 | https://sustainability.google/google-2026-environmental-report/ | 2026-12-21 |
| https://swisscom.ch/report2025-pdf | 200 | https://www.swisscom.ch/report2025-pdf/ | 2026-12-21 |
| https://telenor.com/wp-content/uploads/2020/12/Telenor-CDP-Programme-Response-Climate-Change-2020.pdf | 200 | https://www.telenor.com/wp-content/uploads/2020/12/Telenor-CDP-Programme-Response-Climate-Change-2020.pdf | 2026-12-21 |
| https://timbrasil.widen.net/content/xog8gyqzuq/pdf/cdp-tim-brasil-climate-change-2026.pdf | 200 | https://timbrasil.widen.net/content/xog8gyqzuq/pdf/cdp-tim-brasil-climate-change-2026.pdf | 2026-12-21 |
| https://unfccc.int/kyoto_protocol | 200 | https://unfccc.int/kyoto_protocol | 2026-12-21 |
| https://unfccc.int/resource/docs/convkp/kpeng.pdf | 200 | https://unfccc.int/resource/docs/convkp/kpeng.pdf | 2026-12-21 |
| https://unfccc.int/sites/default/files/resource/english_paris_agreement.pdf | 200 | https://unfccc.int/sites/default/files/resource/english_paris_agreement.pdf | 2026-12-21 |
| https://urn.kb.se/resolve?urn=urn:nbn:se:kth:diva-124229 | 200 | https://kth.diva-portal.org/smash/record.jsf?pid=diva2:633807 | 2026-12-21 |
| https://urn.kb.se/resolve?urn=urn:nbn:se:kth:diva-221740 | 200 | https://kth.diva-portal.org/smash/record.jsf?pid=diva2:1177210 | 2026-12-21 |
| https://vantage-dc.com/resources/reports-and-brochures | 200 | https://vantage-dc.com/resources/reports-and-brochures/ | 2026-12-21 |
| https://vantage-dc.com/wp-content/uploads/2026/11/2024-2025-Sustainability-Report_Vantage.pdf | 200 | https://vantage-dc.com/wp-content/uploads/2026/11/2024-2025-Sustainability-Report_Vantage.pdf | 2026-12-21 |
| https://vbn.aau.dk/ws/files/267560039/Stadler_et_al_282018_29_EXIOBASE_3_Developing_a_Time_Series_of_Detailed_Environmentally_Extended_Multi_Regional_Input_Output_Tables.pdf | 200 | https://vbn.aau.dk/ws/files/267560039/Stadler_et_al_282018_29_EXIOBASE_3_Developing_a_Time_Series_of_Detailed_Environmentally_Extended_Multi_Regional_Input_Output_Tables.pdf | 2026-12-21 |
| https://web.archive.org/web/20210717214941id_/https://onlinelibrary.wiley.com/doi/pdfdirect/10.1111/jiec.13119 | 200 | https://web.archive.org/web/20210717214941id_/https://onlinelibrary.wiley.com/doi/pdfdirect/10.1111/jiec.13119 | 2026-12-21 |
| https://web.archive.org/web/20250615055833id_/https://onlinelibrary.wiley.com/doi/pdf/10.1111/jiec.13512 | 200 | https://web.archive.org/web/20250615055833id_/https://onlinelibrary.wiley.com/doi/pdf/10.1111/jiec.13512 | 2026-12-21 |
| https://web.archive.org/web/20260428115744id_/https://delivery-p112322-e1154416.adobeaemcloud.com/adobe/assets/deliver/urn:aaid:aem:116e6fc1-6217-4132-8fcf-1dc7096396df/Equinix-Inc_2025_Sustainability-Report.pdf | 200 | https://web.archive.org/web/20260428115744id_/https://delivery-p112322-e1154416.adobeaemcloud.com/adobe/assets/deliver/urn:aaid:aem:116e6fc1-6217-4132-8fcf-1dc7096396df/Equinix-Inc_2025_Sustainability-Report.pdf | 2026-12-21 |
| https://web.archive.org/web/20260728172526id_/https://www.t-mobile.com/content/dam/digx/tmobile/us/en/pdf/t-mobile-2025-corporate-responsibility-data-tables.pdf | 200 | https://web.archive.org/web/20260728172526id_/https://www.t-mobile.com/content/dam/digx/tmobile/us/en/pdf/t-mobile-2025-corporate-responsibility-data-tables.pdf | 2026-12-21 |
| https://web.archive.org/web/20260810081028id_/https://www.ourwebofinconvenienttruths.com/wp-content/uploads/2015/02/ICT-Global-Emissions-Footprint-Online-version.pdf | 200 | https://web.archive.org/web/20260810081028id_/https://www.ourwebofinconvenienttruths.com/wp-content/uploads/2015/02/ICT-Global-Emissions-Footprint-Online-version.pdf | 2026-12-21 |
| https://webresources.commscope.com/download/assets/EPD-CommScope-Equipment-Racks.pdf/34b216b40beb11f1bc53eea0f0df65e0 | 200 | https://webresources.commscope.com/download/assets/EPD-CommScope-Equipment-Racks.pdf/34b216b40beb11f1bc53eea0f0df65e0 | 2026-12-21 |
| https://webresources.commscope.com/download/assets/EPD-CommScope-Fiber-Drop-Cable-Assembly-HCA-EMEA.pdf/7d94a6841baf11f1b00c5aa85a39b79c | 200 | https://webresources.commscope.com/download/assets/EPD-CommScope-Fiber-Drop-Cable-Assembly-HCA-EMEA.pdf/7d94a6841baf11f1b00c5aa85a39b79c | 2026-12-21 |
| https://webresources.commscope.com/download/assets/EPD-CommScope-TENIO-fiber-closure.pdf/1eaaf23a6fa711f1b5eb7ef3172ae1f8 | 200 | https://webresources.commscope.com/download/assets/EPD-CommScope-TENIO-fiber-closure.pdf/1eaaf23a6fa711f1b5eb7ef3172ae1f8 | 2026-12-21 |
| https://webresources.commscope.com/download/assets/EPD-for-CommScope-Propel-Modules.pdf/a7c1ba3cb66911f19f7feed953141c71 | 200 | https://webresources.commscope.com/download/assets/EPD-for-CommScope-Propel-Modules.pdf/a7c1ba3cb66911f19f7feed953141c71 | 2026-12-21 |
| https://www-api.ibm.com/adobe/assets/urn:aaid:aem:74654381-b453-4aba-b859-103ab17a05d9/original/as/ibm-z16product-carbon-footprint.pdf | 200 | https://www-api.ibm.com/adobe/assets/urn:aaid:aem:74654381-b453-4aba-b859-103ab17a05d9/original/as/ibm-z16product-carbon-footprint.pdf | 2026-12-21 |
| https://www-file.huawei.com/dam/asset/view/sustainability-addendum-huawei-annual-report-2025-en.pdf | 200 | https://www-file.huawei.com/dam/asset/view/sustainability-addendum-huawei-annual-report-2025-en.pdf | 2026-12-21 |
| https://www.aib-net.org/sites/default/files/assets/eecs/Residual%20Mix/AIB_2025_Residual_Mix_Final%20Results_%2026052026.pdf | 200 | https://www.aib-net.org/sites/default/files/assets/eecs/Residual%20Mix/AIB_2025_Residual_Mix_Final%20Results_%2026052026.pdf | 2026-12-21 |
| https://www.apple.com/environment/ | 200 | https://www.apple.com/environment/ | 2026-12-21 |
| https://www.apple.com/environment/pdf/Apple_Environmental_Progress_Report_2026.pdf | 200 | https://www.apple.com/environment/pdf/Apple_Environmental_Progress_Report_2026.pdf | 2026-12-21 |
| https://www.apple.com/environment/pdf/products/iphone/iPhone_17_PER_Sept2025.pdf | 200 | https://www.apple.com/environment/pdf/products/iphone/iPhone_17_PER_Sept2025.pdf | 2026-12-21 |
| https://www.arcep.fr/uploads/tx_gspublication/etude-prospective-2030-2050_mars2023.pdf | 200 | https://www.arcep.fr/uploads/tx_gspublication/etude-prospective-2030-2050_mars2023.pdf | 2026-12-21 |
| https://www.atlantis-press.com/article/25860375.pdf | 200 | https://www.atlantis-press.com/article/25860375.pdf | 2026-12-21 |
| https://www.atlantis-press.com/article/25860385.pdf | 200 | https://www.atlantis-press.com/article/25860385.pdf | 2026-12-21 |
| https://www.cdp.net/api/file/essential-criteria-climate-change | 200 | https://www.cdp.net/api/file/essential-criteria-climate-change | 2026-12-21 |
| https://www.cdp.net/api/media/24tojy1CCzZ5wo3XRbeGUq?locale=en | 200 | https://www.cdp.net/api/media/24tojy1CCzZ5wo3XRbeGUq?locale=en | 2026-12-21 |
| https://www.cdp.net/api/media/2ZlM3BI8bNYayVJsLjSGev?locale=en | 200 | https://www.cdp.net/api/media/2ZlM3BI8bNYayVJsLjSGev?locale=en | 2026-12-21 |
| https://www.cdp.net/api/media/3BO7tMaFrO9r64Xl2MsqKy?locale=en | 200 | https://www.cdp.net/api/media/3BO7tMaFrO9r64Xl2MsqKy?locale=en | 2026-12-21 |
| https://www.cdp.net/api/media/6sj99NzBNoQtLwcKMY08ub?locale=en | 200 | https://www.cdp.net/api/media/6sj99NzBNoQtLwcKMY08ub?locale=en | 2026-12-21 |
| https://www.cdp.net/api/media/emJi0p8PrtoLDdESHKrDc?locale=en | 200 | https://www.cdp.net/api/media/emJi0p8PrtoLDdESHKrDc?locale=en | 2026-12-21 |
| https://www.cdp.net/en/data/scores | 200 | https://www.cdp.net/en/data/scores | 2026-12-21 |
| https://www.cdp.net/en/guidance/guidance-for-companies | 200 | https://www.cdp.net/en/disclose/question-bank | 2026-12-21 |
| https://www.cellnex.com/app/uploads/2025/07/CDP-Climate-Change-Questionnaire-2025.pdf | 200 | https://www.cellnex.com/app/uploads/2025/07/CDP-Climate-Change-Questionnaire-2025.pdf | 2026-12-21 |
| https://www.cellnex.com/app/uploads/2026/02/Carbon-footprint-verification-statement-Cellnex-2025.pdf | 200 | https://www.cellnex.com/app/uploads/2026/02/Carbon-footprint-verification-statement-Cellnex-2025.pdf | 2026-12-21 |
| https://www.cellnex.com/app/uploads/2026/10/Cellnex-Climate-Transition-Plan.pdf | 200 | https://www.cellnex.com/app/uploads/2026/10/Cellnex-Climate-Transition-Plan.pdf | 2026-12-21 |
| https://www.cht.com.tw/home/cht/-/media/web/pdf/sustainability/csr-report-download/csr-report-en/2025/2025-esg-report-en.pdf?sc_lang=en | 200 | https://www.cht.com.tw/home/cht/-/media/web/pdf/sustainability/csr-report-download/csr-report-en/2025/2025-esg-report-en.pdf?sc_lang=en | 2026-12-21 |
| https://www.cht.com.tw/home/eshop/-/media/web/images/esg2026/en/7-4-1_pdf_p2_tcfd-report.pdf | 200 | https://www.cht.com.tw/home/eshop/-/media/web/images/esg2026/en/7-4-1_pdf_p2_tcfd-report.pdf | 2026-12-21 |
| https://www.ckhutchisontelecom.com/en/sustainability/reports/2022_CDP_Report.pdf | 200 | https://www.ckhutchisontelecom.com/en/sustainability/reports/2022_CDP_Report.pdf | 2026-12-21 |
| https://www.ckhutchisontelecom.com/en/sustainability/reports/Greenhouse_Gas_Reporting_Criteria_2025.pdf | 200 | https://www.ckhutchisontelecom.com/en/sustainability/reports/Greenhouse_Gas_Reporting_Criteria_2025.pdf | 2026-12-21 |
| https://www.ckhutchisontelecom.com/en/sustainability/reports/Sustainability_Report_2025.pdf | 200 | https://www.ckhutchisontelecom.com/en/sustainability/reports/Sustainability_Report_2025.pdf | 2026-12-21 |
| https://www.ckhutchisontelecom.com/en/sustainability/reports/TCFD_Report_2022.pdf | 200 | https://www.ckhutchisontelecom.com/en/sustainability/reports/TCFD_Report_2022.pdf | 2026-12-21 |
| https://www.coresite.com/hubfs/-website-documents/reports/atc_2025_sustainability_executive_report.pdf | 200 | https://www.coresite.com/hubfs/-website-documents/reports/atc_2025_sustainability_executive_report.pdf | 2026-12-21 |
| https://www.coresite.com/news/coresite-publishes-annual-sustainability-report-joins-infrastructure-masons-climate-accord | 200 | https://www.coresite.com/news/coresite-publishes-annual-sustainability-report-joins-infrastructure-masons-climate-accord | 2026-12-21 |
| https://www.cr-report.telekom.com/crwissen/categories/enviroment | 200 | https://www.cr-report.telekom.com/crwissen/categories/enviroment | 2026-12-21 |
| https://www.cr-report.telekom.com/crwissen/sites/default/files/Deutsche%20Telekom%20AG-27-03-2026-CORPORATE-10-25.pdf | 200 | https://www.cr-report.telekom.com/crwissen/sites/default/files/Deutsche%20Telekom%20AG-27-03-2026-CORPORATE-10-25.pdf | 2026-12-21 |
| https://www.crowncastle.com/sustainability | 200 | https://www.crowncastle.com/sustainability/ | 2026-12-21 |
| https://www.crowncastle.com/sustainability/resources/2025-environmental-data-tables.pdf | 200 | https://www.crowncastle.com/sustainability/resources/2025-environmental-data-tables.pdf | 2026-12-21 |
| https://www.crowncastle.com/sustainability/resources/2025-tcfd-index-v4.pdf | 200 | https://www.crowncastle.com/sustainability/resources/2025-tcfd-index-v4.pdf | 2026-12-21 |
| https://www.crowncastle.com/sustainability/resources/cc_2025-sustainabilityreport.pdf | 200 | https://www.crowncastle.com/sustainability/resources/cc_2025-sustainabilityreport.pdf | 2026-12-21 |
| https://www.cyrusone.com/commitments/sustainability?hsLang=en | 200 | https://www.cyrusone.com/commitments/sustainability | 2026-12-21 |
| https://www.cyrusone.com/hubfs/CyrusOne/2026%20Sustainability%20Report.pdf | 200 | https://www.cyrusone.com/hubfs/CyrusOne/2026%20Sustainability%20Report.pdf | 2026-12-21 |
| https://www.dell.com/en-us/lp/dt/reports-and-resources | 200 | https://www.dell.com/en-us/learn/corporate-impact/lp/reports-and-resources | 2026-12-21 |
| https://www.digitalrealty.com/resources/reports/impact-report | 200 | https://www.digitalrealty.com/resources/reports/impact-report | 2026-12-21 |
| https://www.docomo.ne.jp/english/binary/pdf/corporate/csr/about/pdf/e_csr2025w_all.pdf?ver=1766649614 | 200 | https://www.docomo.ne.jp/english/binary/pdf/corporate/csr/about/pdf/e_csr2025w_all.pdf?ver=1766649614 | 2026-12-21 |
| https://www.docomo.ne.jp/english/corporate/csr/ | 200 | https://www.docomo.ne.jp/english/corporate/csr/ | 2026-12-21 |
| https://www.ecoratingdevices.com | 200 | https://www.ecoratingdevices.com | 2026-12-21 |
| https://www.ecoratingdevices.com/Eco-Rating-2024-Methodology-R05.pdf | 200 | https://www.ecoratingdevices.com/Eco-Rating-2024-Methodology-R05.pdf | 2026-12-21 |
| https://www.ecoratingdevices.com/Eco_Rating_Statistics_report_V2_2025.pdf | 200 | https://www.ecoratingdevices.com/Eco_Rating_Statistics_report_V2_2025.pdf | 2026-12-21 |
| https://www.edotcogroup.com/ | 200 | https://www.edotcogroup.com/ | 2026-12-21 |
| https://www.environdec.com/library/epd21558 | 200 | https://www.environdec.com/library/epd21558 | 2026-12-21 |
| https://www.epa.gov/climateleadership/ghg-emission-factors-hub | 200 | https://www.epa.gov/climateleadership/ghg-emission-factors-hub | 2026-12-21 |
| https://www.epa.gov/egrid | 200 | https://www.epa.gov/egrid | 2026-12-21 |
| https://www.epa.gov/sites/default/files/2020-12/documents/electricityemissions.pdf | 200 | https://www.epa.gov/sites/default/files/2020-12/documents/electricityemissions.pdf | 2026-12-21 |
| https://www.epa.gov/sites/default/files/2020-12/documents/fugitiveemissions.pdf | 200 | https://www.epa.gov/sites/default/files/2020-12/documents/fugitiveemissions.pdf | 2026-12-21 |
| https://www.epa.gov/sites/default/files/2020-12/documents/mobileemissions.pdf | 200 | https://www.epa.gov/sites/default/files/2020-12/documents/mobileemissions.pdf | 2026-12-21 |
| https://www.epa.gov/sites/default/files/2020-12/documents/stationaryemissions.pdf | 200 | https://www.epa.gov/sites/default/files/2020-12/documents/stationaryemissions.pdf | 2026-12-21 |
| https://www.epa.gov/system/files/documents/2025-01/ghg-emission-factors-hub-2025.pdf | 200 | https://www.epa.gov/system/files/documents/2025-01/ghg-emission-factors-hub-2025.pdf | 2026-12-21 |
| https://www.epa.gov/system/files/documents/2025-06/summary_tables_rev2.pdf | 200 | https://www.epa.gov/system/files/documents/2025-06/summary_tables_rev2.pdf | 2026-12-21 |
| https://www.equinix.com/ | 200 | https://www.equinix.com/ | 2026-12-21 |
| https://www.equinix.com/about/sustainability/document-center | 200 | https://www.equinix.com/about/sustainability/document-center | 2026-12-21 |
| https://www.everpuredata.com/content/dam/pdf/en/misc/sustainability/flashblade-family-carbon-footprint-fy26-emea.pdf | 200 | https://www.everpuredata.com/content/dam/pdf/en/misc/sustainability/flashblade-family-carbon-footprint-fy26-emea.pdf | 2026-12-21 |
| https://www.fairphone.com/wp-content/uploads/2026/05/TheFairphoneGen6_LCA_Report.pdf | 200 | https://www.fairphone.com/resources/pdf/TheFairphoneGen6_LCA_Report.pdf | 2026-12-21 |
| https://www.fibercop.com/sites/default/files/2026-12/Sustainability-Report-FiberCop_0.pdf | 200 | https://www.fibercop.com/sites/default/files/2026-12/Sustainability-Report-FiberCop_0.pdf | 2026-12-21 |
| https://www.flexential.com/resources/report/flexential-esg-report-2025 | 200 | https://www.flexential.com/system/files/file/2026-07/flexential-esg-report-fy-2025-hvc.pdf?t=1797862897 | 2026-12-21 |
| https://www.flexential.com/system/files/file/2026-07/flexential-esg-report-fy-2025-hvc.pdf | 200 | https://www.flexential.com/system/files/file/2026-07/flexential-esg-report-fy-2025-hvc.pdf | 2026-12-21 |
| https://www.gesi.org/ | 200 | https://www.gesi.org/ | 2026-12-21 |
| https://www.gesi.org/wp-content/uploads/2024/12/Digital-Infrastructure-Modernization-for-an-AI-Future-GeSI-2024-December-Updated.pdf | 200 | https://www.gesi.org/wp-content/uploads/2024/12/Digital-Infrastructure-Modernization-for-an-AI-Future-GeSI-2024-December-Updated.pdf | 2026-12-21 |
| https://www.globalreporting.org/publications/documents/english/gri-302-energy-2016/ | 200 | https://www.globalreporting.org/publications/documents/english/gri-302-energy-2016/ | 2026-12-21 |
| https://www.gov.uk/government/publications/greenhouse-gas-reporting-conversion-factors-2026 | 200 | https://www.gov.uk/government/publications/greenhouse-gas-reporting-conversion-factors-2026 | 2026-12-21 |
| https://www.gruppotim.it | 200 | https://www.gruppotim.it/en.html | 2026-12-21 |
| https://www.gruppotim.it/content/dam/gt/investitori/doc---report-finanziari/2024/Annual%20report%202024.pdf | 200 | https://www.gruppotim.it/content/dam/gt/investitori/doc---report-finanziari/2024/Annual%20report%202024.pdf | 2026-12-21 |
| https://www.gruppotim.it/content/dam/gt/investitori/doc---report-finanziari/2025/Annual%20report%202025.pdf | 200 | https://www.gruppotim.it/content/dam/gt/investitori/doc---report-finanziari/2025/Annual%20report%202025.pdf | 2026-12-21 |
| https://www.gruppotim.it/content/dam/gt/sostenibilit%C3%A0/doc-bilanci/2023/TIM-Sustainability-Report-2023-ENG.pdf | 200 | https://www.gruppotim.it/content/dam/gt/sostenibilit%C3%A0/doc-bilanci/2023/TIM-Sustainability-Report-2023-ENG.pdf | 2026-12-21 |
| https://www.gruppotim.it/content/dam/gt/sostenibilit%C3%A0/piano-di-transizione-climatica/Piano%20di%20Transizione%20Climatica%20Gruppo%20TIM%202026.pdf | 200 | https://www.gruppotim.it/content/dam/gt/sostenibilit%C3%A0/piano-di-transizione-climatica/Piano%20di%20Transizione%20Climatica%20Gruppo%20TIM%202026.pdf | 2026-12-21 |
| https://www.gruppotim.it/content/dam/gt/sostenibilit%c3%a0/doc-bilanci/2023/TIM-Sustainability-Report-2023-ENG.pdf | 200 | https://www.gruppotim.it/content/dam/gt/sostenibilit%c3%a0/doc-bilanci/2023/TIM-Sustainability-Report-2023-ENG.pdf | 2026-12-21 |
| https://www.gruppotim.it/en/sustainability/Climate-Transition-Plan.html | 200 | https://www.gruppotim.it/en/sustainability/Climate-Transition-Plan.html | 2026-12-21 |
| https://www.gsma.com/get-involved/gsma-foundry/wp-content/uploads/2024/12/131224-True-North-Green-Network.pdf | 200 | https://www.gsma.com/get-involved/gsma-foundry/wp-content/uploads/2024/12/131224-True-North-Green-Network.pdf | 2026-12-21 |
| https://www.gsma.com/mobileeconomy/wp-content/uploads/2026/02/The-Mobile-Economy-2026.pdf | 200 | https://www.gsma.com/solutions-and-impact/connectivity-for-good/mobile-economy/wp-content/uploads/2026/02/The-Mobile-Economy-2026.pdf | 2026-12-21 |
| https://www.gsma.com/solutions-and-impact/connectivity-for-good/external-affairs/climate-action/mobile-net-zero-2024 | 200 | https://www.gsma.com/solutions-and-impact/connectivity-for-good/external-affairs/climate-action/mobile-net-zero-2024/ | 2026-12-21 |
| https://www.gsma.com/solutions-and-impact/connectivity-for-good/external-affairs/climate-action/mobile-net-zero-2024/annex-methodology/ | 200 | https://www.gsma.com/solutions-and-impact/connectivity-for-good/external-affairs/climate-action/mobile-net-zero-2024/annex-methodology/ | 2026-12-21 |
| https://www.gsma.com/solutions-and-impact/connectivity-for-good/external-affairs/esg-metrics-for-mobile | 200 | https://www.gsma.com/solutions-and-impact/connectivity-for-good/external-affairs/esg-metrics-for-mobile/ | 2026-12-21 |
| https://www.gsma.com/solutions-and-impact/connectivity-for-good/external-affairs/gsma_resources/mobile-net-zero-2026 | 200 | https://view.gsma.com/mobile-net-zero-2026/p/1 | 2026-12-21 |
| https://www.gsma.com/solutions-and-impact/connectivity-for-good/external-affairs/gsma_resources/scope-3-guidance | 200 | https://www.gsma.com/solutions-and-impact/connectivity-for-good/external-affairs/gsma_resources/scope-3-guidance/ | 2026-12-21 |
| https://www.gsma.com/solutions-and-impact/connectivity-for-good/external-affairs/gsma_resources/water-impacts-of-the-telecommunications-sector | 200 | https://www.gsma.com/solutions-and-impact/connectivity-for-good/external-affairs/gsma_resources/water-impacts-of-the-telecommunications-sector/ | 2026-12-21 |
| https://www.gsma.com/solutions-and-impact/connectivity-for-good/external-affairs/reuse-refurbish-recycle | 200 | https://www.gsma.com/solutions-and-impact/connectivity-for-good/external-affairs/reuse-refurbish-recycle/ | 2026-12-21 |
| https://www.gsma.com/solutions-and-impact/connectivity-for-good/external-affairs/wp-content/uploads/2023/07/Scope-3-Guidance-2023.pdf | 200 | https://www.gsma.com/solutions-and-impact/connectivity-for-good/external-affairs/wp-content/uploads/2023/07/Scope-3-Guidance-2023.pdf | 2026-12-21 |
| https://www.gsma.com/solutions-and-impact/connectivity-for-good/external-affairs/wp-content/uploads/2023/09/Achieving-Climate-Targets-Guide.pdf | 200 | https://www.gsma.com/solutions-and-impact/connectivity-for-good/external-affairs/wp-content/uploads/2023/09/Achieving-Climate-Targets-Guide.pdf | 2026-12-21 |
| https://www.gsma.com/solutions-and-impact/connectivity-for-good/external-affairs/wp-content/uploads/2024/02/Mobile-Net-Zero-2024-State-of-the-Industry-on-Climate-Action.pdf | 200 | https://www.gsma.com/solutions-and-impact/connectivity-for-good/external-affairs/wp-content/uploads/2024/02/Mobile-Net-Zero-2024-State-of-the-Industry-on-Climate-Action.pdf | 2026-12-21 |
| https://www.gsma.com/solutions-and-impact/connectivity-for-good/external-affairs/wp-content/uploads/2024/06/ESG-Metrics-for-Mobile-June-2024.pdf | 200 | https://www.gsma.com/solutions-and-impact/connectivity-for-good/external-affairs/wp-content/uploads/2024/06/ESG-Metrics-for-Mobile-June-2024.pdf | 2026-12-21 |
| https://www.gsma.com/solutions-and-impact/connectivity-for-good/external-affairs/wp-content/uploads/2025/03/GSMA-Circularity-Targets-Definitions.pdf | 200 | https://www.gsma.com/solutions-and-impact/connectivity-for-good/external-affairs/wp-content/uploads/2025/03/GSMA-Circularity-Targets-Definitions.pdf | 2026-12-21 |
| https://www.gsma.com/solutions-and-impact/connectivity-for-good/external-affairs/wp-content/uploads/2025/07/The_GSMA-Mobile-Net-Zero-2025-State-of-the-Industry-on-Climate-Action.pdf | 200 | https://www.gsma.com/solutions-and-impact/connectivity-for-good/external-affairs/wp-content/uploads/2025/07/The_GSMA-Mobile-Net-Zero-2025-State-of-the-Industry-on-Climate-Action.pdf | 2026-12-21 |
| https://www.gsma.com/solutions-and-impact/connectivity-for-good/external-affairs/wp-content/uploads/2025/10/GSMA-Climate-Transition-Planning-Guidance-for-Telecommunication-Companies.pdf | 200 | https://www.gsma.com/solutions-and-impact/connectivity-for-good/external-affairs/wp-content/uploads/2025/10/GSMA-Climate-Transition-Planning-Guidance-for-Telecommunication-Companies.pdf | 2026-12-21 |
| https://www.gsma.com/solutions-and-impact/connectivity-for-good/external-affairs/wp-content/uploads/2026/05/Water-Impacts-of-the-Telecommunications-Sector.pdf | 200 | https://www.gsma.com/solutions-and-impact/connectivity-for-good/external-affairs/wp-content/uploads/2026/05/Water-Impacts-of-the-Telecommunications-Sector.pdf | 2026-12-21 |
| https://www.gsma.com/solutions-and-impact/connectivity-for-good/external-affairs/wp-content/uploads/2026/07/MobileNetZero2026.pdf | 200 | https://www.gsma.com/solutions-and-impact/connectivity-for-good/external-affairs/wp-content/uploads/2026/07/MobileNetZero2026.pdf | 2026-12-21 |
| https://www.gsma.com/solutions-and-impact/connectivity-for-good/mobile-economy | 200 | https://www.gsma.com/solutions-and-impact/connectivity-for-good/mobile-economy/ | 2026-12-21 |
| https://www.gsma.com/solutions-and-impact/connectivity-for-good/mobile-economy/wp-content/uploads/2026/06/The-Mobile-Economy-Europe-2026.pdf | 200 | https://www.gsma.com/solutions-and-impact/connectivity-for-good/mobile-economy/wp-content/uploads/2026/06/The-Mobile-Economy-Europe-2026.pdf | 2026-12-21 |
| https://www.gsmaintelligence.com/research/5g-energy-efficiencies-green-is-the-new-black | 200 | https://www.gsmaintelligence.com/research/5g-energy-efficiencies-green-is-the-new-black | 2026-12-21 |
| https://www.gsmaintelligence.com/research/going-green-benchmarking-the-energy-efficiency-of-mobile-networks-second-edition | 200 | https://www.gsmaintelligence.com/research/going-green-benchmarking-the-energy-efficiency-of-mobile-networks-second-edition | 2026-12-21 |
| https://www.gsmaintelligence.com/research/going-green-measuring-the-energy-efficiency-of-mobile-networks-fourth-edition | 200 | https://www.gsmaintelligence.com/research/going-green-measuring-the-energy-efficiency-of-mobile-networks-fourth-edition | 2026-12-21 |
| https://www.heliostowers.com/media/xejmdrgh/helios-towers-sustainable-business-addendum-2025.pdf | 200 | https://www.heliostowers.com/media/xejmdrgh/helios-towers-sustainable-business-addendum-2025.pdf | 2026-12-21 |
| https://www.heliostowers.com/media/xsah0cdh/helios-towers-annual-report-2025-interactive.pdf | 200 | https://www.heliostowers.com/media/xsah0cdh/helios-towers-annual-report-2025-interactive.pdf | 2026-12-21 |
| https://www.hp.com/us-en/sustainability-progress/document-reports.html | 200 | https://www.hp.com/us-en/sustainability-progress/document-reports.html | 2026-12-21 |
| https://www.huawei.com/en/sustainability/sustainability-report | 200 | https://www.huawei.com/en/sustainability/sustainability-report | 2026-12-21 |
| https://www.ibm.com/downloads/documents/us-en/131cf879c0b3197d | 200 | https://www.ibm.com/downloads/documents/us-en/131cf879c0b3197d | 2026-12-21 |
| https://www.ibm.com/impact/reports-and-policies | 200 | https://www.ibm.com/responsibility/data-and-policies | 2026-12-21 |
| https://www.ifn.se/media/rz2hcasn/2023-edquist-bergmark-how-is-mobile-broadband-intensity-affecting-co2-emissions-a-macro-analysis.pdf?v=20231017122823 | 200 | https://www.ifn.se/media/rz2hcasn/2023-edquist-bergmark-how-is-mobile-broadband-intensity-affecting-co2-emissions-a-macro-analysis.pdf?v=20231017122823 | 2026-12-21 |
| https://www.ifrs.org/content/dam/ifrs/knowledge-hub/resources/tpt/asset-managers-sector-guidance-apr-2024.pdf | 200 | https://www.ifrs.org/content/dam/ifrs/knowledge-hub/resources/tpt/asset-managers-sector-guidance-apr-2024.pdf | 2026-12-21 |
| https://www.ifrs.org/content/dam/ifrs/knowledge-hub/resources/tpt/asset-owners-sector-guidance-apr-2024.pdf | 200 | https://www.ifrs.org/content/dam/ifrs/knowledge-hub/resources/tpt/asset-owners-sector-guidance-apr-2024.pdf | 2026-12-21 |
| https://www.ifrs.org/content/dam/ifrs/knowledge-hub/resources/tpt/banks-sector-guidance-apr-2024.pdf | 200 | https://www.ifrs.org/content/dam/ifrs/knowledge-hub/resources/tpt/banks-sector-guidance-apr-2024.pdf | 2026-12-21 |
| https://www.ifrs.org/content/dam/ifrs/knowledge-hub/resources/tpt/disclosure-framework-esrs-comparison-oct-2023.pdf | 200 | https://www.ifrs.org/content/dam/ifrs/knowledge-hub/resources/tpt/disclosure-framework-esrs-comparison-oct-2023.pdf | 2026-12-21 |
| https://www.ifrs.org/content/dam/ifrs/knowledge-hub/resources/tpt/disclosure-framework-oct-2023.pdf | 200 | https://www.ifrs.org/content/dam/ifrs/knowledge-hub/resources/tpt/disclosure-framework-oct-2023.pdf | 2026-12-21 |
| https://www.ifrs.org/content/dam/ifrs/knowledge-hub/resources/tpt/eupg-sector-guidance-apr-2024.pdf | 200 | https://www.ifrs.org/content/dam/ifrs/knowledge-hub/resources/tpt/eupg-sector-guidance-apr-2024.pdf | 2026-12-21 |
| https://www.ifrs.org/content/dam/ifrs/knowledge-hub/resources/tpt/explore-disclosure-recs-apr-2024.pdf | 200 | https://www.ifrs.org/content/dam/ifrs/knowledge-hub/resources/tpt/explore-disclosure-recs-apr-2024.pdf | 2026-12-21 |
| https://www.ifrs.org/content/dam/ifrs/knowledge-hub/resources/tpt/ifrs-s2-climate-disclosures-tpt-tech-map-oct-2023.pdf | 200 | https://www.ifrs.org/content/dam/ifrs/knowledge-hub/resources/tpt/ifrs-s2-climate-disclosures-tpt-tech-map-oct-2023.pdf | 2026-12-21 |
| https://www.ifrs.org/content/dam/ifrs/knowledge-hub/resources/tpt/metals-mining-sector-guidance-apr-2024.pdf | 200 | https://www.ifrs.org/content/dam/ifrs/knowledge-hub/resources/tpt/metals-mining-sector-guidance-apr-2024.pdf | 2026-12-21 |
| https://www.ifrs.org/content/dam/ifrs/knowledge-hub/resources/tpt/oil-gas-sector-guidance-apr-2024.pdf | 200 | https://www.ifrs.org/content/dam/ifrs/knowledge-hub/resources/tpt/oil-gas-sector-guidance-apr-2024.pdf | 2026-12-21 |
| https://www.ifrs.org/content/dam/ifrs/knowledge-hub/resources/tpt/sector-summary-apr-2024.pdf | 200 | https://www.ifrs.org/content/dam/ifrs/knowledge-hub/resources/tpt/sector-summary-apr-2024.pdf | 2026-12-21 |
| https://www.ifrs.org/content/dam/ifrs/publications/pdf-standards-issb/english/2023/issued/part-a/issb-2023-a-ifrs-s1-general-requirements-for-disclosure-of-sustainability-related-financial-information.pdf/_jcr_content/renditions/original | 200 | https://www.ifrs.org/content/dam/ifrs/publications/pdf-standards-issb/english/2023/issued/part-a/issb-2023-a-ifrs-s1-general-requirements-for-disclosure-of-sustainability-related-financial-information.pdf/_jcr_content/renditions/original | 2026-12-21 |
| https://www.ifrs.org/content/dam/ifrs/publications/pdf-standards-issb/english/2023/issued/part-a/issb-2023-a-ifrs-s2-climate-related-disclosures.pdf/_jcr_content/renditions/original | 200 | https://www.ifrs.org/content/dam/ifrs/publications/pdf-standards-issb/english/2023/issued/part-a/issb-2023-a-ifrs-s2-climate-related-disclosures.pdf/_jcr_content/renditions/original | 2026-12-21 |
| https://www.ifrs.org/content/dam/ifrs/publications/pdf-standards-issb/english/2023/issued/part-b/ifrs-s2-ibg-volume-59-telecommunication-services-part-b.pdf/_jcr_content/renditions/original | 200 | https://www.ifrs.org/content/dam/ifrs/publications/pdf-standards-issb/english/2023/issued/part-b/ifrs-s2-ibg-volume-59-telecommunication-services-part-b.pdf/_jcr_content/renditions/original | 2026-12-21 |
| https://www.ifrs.org/content/dam/ifrs/supporting-implementation/ifrs-s2/transition-plan-disclosure-s2.pdf | 200 | https://www.ifrs.org/content/dam/ifrs/supporting-implementation/ifrs-s2/transition-plan-disclosure-s2.pdf | 2026-12-21 |
| https://www.ifrs.org/issued-standards/ifrs-sustainability-standards-navigator/ifrs-s2-climate-related-disclosures/ | 200 | https://www.ifrs.org/issued-standards/ifrs-sustainability-standards-navigator/ifrs-s2-climate-related-disclosures/ | 2026-12-21 |
| https://www.ifrs.org/projects/completed-projects/2023/general-sustainability-related-disclosures | 200 | https://www.ifrs.org/projects/completed-projects/2023/general-sustainability-related-disclosures/ | 2026-12-21 |
| https://www.ifrs.org/sustainability/knowledge-hub/transition-plan-taskforce-resources | 200 | https://www.ifrs.org/sustainability/knowledge-hub/transition-plan-taskforce-resources/ | 2026-12-21 |
| https://www.ipcc.ch/report/ar6/syr/downloads/report/IPCC_AR6_SYR_FullVolume.pdf | 200 | https://www.ipcc.ch/report/ar6/syr/downloads/report/IPCC_AR6_SYR_FullVolume.pdf | 2026-12-21 |
| https://www.ipcc.ch/report/ar6/wg1/downloads/report/IPCC_AR6_WGI_Chapter07.pdf | 200 | https://www.ipcc.ch/report/ar6/wg1/downloads/report/IPCC_AR6_WGI_Chapter07.pdf | 2026-12-21 |
| https://www.ipcc.ch/report/ar6/wg1/downloads/report/IPCC_AR6_WGI_SPM.pdf | 200 | https://www.ipcc.ch/report/ar6/wg1/downloads/report/IPCC_AR6_WGI_SPM.pdf | 2026-12-21 |
| https://www.ipcc.ch/report/ar6/wg3/downloads/report/IPCC_AR6_WGIII_SummaryForPolicymakers.pdf | 200 | https://www.ipcc.ch/report/ar6/wg3/downloads/report/IPCC_AR6_WGIII_SummaryForPolicymakers.pdf | 2026-12-21 |
| https://www.ipcc.ch/report/ar6/wg3/downloads/report/IPCC_AR6_WGIII_TechnicalSummary.pdf | 200 | https://www.ipcc.ch/report/ar6/wg3/downloads/report/IPCC_AR6_WGIII_TechnicalSummary.pdf | 2026-12-21 |
| https://www.ipcc.ch/site/assets/uploads/2018/02/WG1AR5_Chapter08_FINAL.pdf | 200 | https://www.ipcc.ch/site/assets/uploads/2018/02/WG1AR5_Chapter08_FINAL.pdf | 2026-12-21 |
| https://www.ipcc.ch/site/assets/uploads/2018/11/SR1.5_SPM_Low_Res.pdf | 200 | https://www.ipcc.ch/site/assets/uploads/2018/11/SR1.5_SPM_Low_Res.pdf | 2026-12-21 |
| https://www.itu.int/dms_pub/itu-d/opb/gen/D-GEN-E_WASTE.06-2025-PDF-E.pdf | 200 | https://www.itu.int/dms_pub/itu-d/opb/gen/D-GEN-E_WASTE.06-2025-PDF-E.pdf | 2026-12-21 |
| https://www.itu.int/dms_pub/itu-d/opb/ind/D-IND-ICT_MDD-2025-3-PDF-E.pdf | 200 | https://www.itu.int/dms_pub/itu-d/opb/ind/D-IND-ICT_MDD-2025-3-PDF-E.pdf | 2026-12-21 |
| https://www.itu.int/en/ITU-D/Environment/Documents/Publications/2025/ITU-WBA-Greening-Digital-Companies-2025.pdf | 200 | https://www.itu.int/en/ITU-D/Environment/Documents/Publications/2025/ITU-WBA-Greening-Digital-Companies-2025.pdf | 2026-12-21 |
| https://www.itu.int/en/ITU-D/Environment/Documents/Publications/2026/Greening%20Digital%20Companies%202026_vf.pdf | 200 | https://www.itu.int/en/ITU-D/Environment/Documents/Publications/2026/Greening%20Digital%20Companies%202026_vf.pdf | 2026-12-21 |
| https://www.itu.int/en/ITU-D/Environment/Pages/Publications/GDC-25.aspx | 200 | https://www.itu.int/en/ITU-D/Environment/Pages/Publications/GDC-25.aspx | 2026-12-21 |
| https://www.itu.int/en/ITU-D/Environment/Pages/Publications/GDC-26.aspx | 200 | https://www.itu.int/en/ITU-D/Environment/Pages/Publications/GDC-26.aspx | 2026-12-21 |
| https://www.itu.int/epublications/publication/itu-t-l-suppl-64-2026-06-itu-t-l-1420-supplement-on-carbon-emission-accounting-and-allocation-methods-for-shared-infrastructure-base-station-sites | 200 | https://www.itu.int/epublications/publication/itu-t-l-suppl-64-2026-06-itu-t-l-1420-supplement-on-carbon-emission-accounting-and-allocation-methods-for-shared-infrastructure-base-station-sites | 2026-12-21 |
| https://www.itu.int/hub/publication/d-ind-ict_mdd-2026-2 | 200 | https://www.itu.int/hub/publication/d-ind-ict_mdd-2026-2/ | 2026-12-21 |
| https://www.itu.int/itu-d/reports/statistics/facts-figures-2026/ | 200 | https://www.itu.int/itu-d/reports/statistics/facts-figures-2026/ | 2026-12-21 |
| https://www.itu.int/itu-d/reports/statistics/wp-content/uploads/sites/5/2026/11/ITUFactsAndFigures2026.pdf | 200 | https://www.itu.int/itu-d/reports/statistics/wp-content/uploads/sites/5/2026/11/ITUFactsAndFigures2026.pdf | 2026-12-21 |
| https://www.itu.int/pub/D-GEN-E_WASTE.01-2024 | 200 | https://www.itu.int/pub/D-GEN-E_WASTE.01-2024 | 2026-12-21 |
| https://www.itu.int/pub/D-IND-ICT_MDD-2025-3 | 200 | https://www.itu.int/pub/D-IND-ICT_MDD-2025-3 | 2026-12-21 |
| https://www.itu.int/rec/T-REC-L.1024 | 200 | https://www.itu.int/rec/T-REC-L.1024 | 2026-12-21 |
| https://www.itu.int/rec/T-REC-L.1024-202101-I/en | 200 | https://www.itu.int/rec/T-REC-L.1024-202101-I/en | 2026-12-21 |
| https://www.itu.int/rec/T-REC-L.1037 | 200 | https://www.itu.int/rec/T-REC-L.1037 | 2026-12-21 |
| https://www.itu.int/rec/T-REC-L.1037-202509-I/en | 200 | https://www.itu.int/rec/T-REC-L.1037-202509-I/en | 2026-12-21 |
| https://www.itu.int/rec/T-REC-L.1390 | 200 | https://www.itu.int/rec/T-REC-L.1390 | 2026-12-21 |
| https://www.itu.int/rec/T-REC-L.1390-202208-I/en | 200 | https://www.itu.int/rec/T-REC-L.1390-202208-I/en | 2026-12-21 |
| https://www.itu.int/rec/T-REC-L.1400-202303-I | 200 | https://www.itu.int/rec/T-REC-L.1400-202303-I | 2026-12-21 |
| https://www.itu.int/rec/T-REC-L.1410 | 200 | https://www.itu.int/rec/T-REC-L.1410 | 2026-12-21 |
| https://www.itu.int/rec/T-REC-L.1410-202411-I/en | 200 | https://www.itu.int/rec/T-REC-L.1410-202411-I/en | 2026-12-21 |
| https://www.itu.int/rec/T-REC-L.1420 | 200 | https://www.itu.int/rec/T-REC-L.1420 | 2026-12-21 |
| https://www.itu.int/rec/T-REC-L.1420-201202-I/en | 200 | https://www.itu.int/rec/T-REC-L.1420-201202-I/en | 2026-12-21 |
| https://www.itu.int/rec/T-REC-L.1450 | 200 | https://www.itu.int/rec/T-REC-L.1450 | 2026-12-21 |
| https://www.itu.int/rec/T-REC-L.1470 | 200 | https://www.itu.int/rec/T-REC-L.1470 | 2026-12-21 |
| https://www.itu.int/rec/T-REC-L.1471-202308-I | 200 | https://www.itu.int/rec/T-REC-L.1471-202308-I | 2026-12-21 |
| https://www.itu.int/rec/T-REC-L.1480 | 200 | https://www.itu.int/rec/T-REC-L.1480 | 2026-12-21 |
| https://www.itu.int/rec/T-REC-L.Sup57-202306-I | 200 | https://www.itu.int/rec/T-REC-L.Sup57-202306-I | 2026-12-21 |
| https://www.itu.int/rec/dologin_pub.asp?id=T-REC-L.1420-201202-I!!PDF-E&lang=e&type=items | 200 | https://www.itu.int/rec/dologin_pub.asp?id=T-REC-L.1420-201202-I!!PDF-E&lang=e&type=items | 2026-12-21 |
| https://www.itu.int/rec/dologin_pub.asp?id=T-REC-L.1450-202512-I!!PDF-E&lang=e | 200 | https://www.itu.int/rec/dologin_pub.asp?id=T-REC-L.1450-202512-I!!PDF-E&lang=e | 2026-12-21 |
| https://www.itu.int/rec/dologin_pub.asp?id=T-REC-L.1450-202512-I!!PDF-E&lang=e&type=items | 200 | https://www.itu.int/rec/dologin_pub.asp?id=T-REC-L.1450-202512-I!!PDF-E&lang=e&type=items | 2026-12-21 |
| https://www.itu.int/rec/dologin_pub.asp?id=T-REC-L.1470-202001-I!!PDF-E&lang=e&type=items | 200 | https://www.itu.int/rec/dologin_pub.asp?id=T-REC-L.1470-202001-I!!PDF-E&lang=e&type=items | 2026-12-21 |
| https://www.itu.int/rec/dologin_pub.asp?id=T-REC-L.Sup57-202306-I!!PDF-E&lang=e&type=items | 200 | https://www.itu.int/rec/dologin_pub.asp?id=T-REC-L.Sup57-202306-I!!PDF-E&lang=e&type=items | 2026-12-21 |
| https://www.itu.int/rec/dologin_pub.asp?lang=e&id=T-REC-L.1024-202101-I!!PDF-E&type=items | 200 | https://www.itu.int/rec/dologin_pub.asp?lang=e&id=T-REC-L.1024-202101-I!!PDF-E&type=items | 2026-12-21 |
| https://www.itu.int/rec/dologin_pub.asp?lang=e&id=T-REC-L.1037-202509-I!!PDF-E&type=items | 200 | https://www.itu.int/rec/dologin_pub.asp?lang=e&id=T-REC-L.1037-202509-I!!PDF-E&type=items | 2026-12-21 |
| https://www.itu.int/rec/dologin_pub.asp?lang=e&id=T-REC-L.1390-202208-I!!PDF-E&type=items | 200 | https://www.itu.int/rec/dologin_pub.asp?lang=e&id=T-REC-L.1390-202208-I!!PDF-E&type=items | 2026-12-21 |
| https://www.itu.int/rec/dologin_pub.asp?lang=e&id=T-REC-L.1400-202303-I!!PDF-E&type=items | 200 | https://www.itu.int/rec/dologin_pub.asp?lang=e&id=T-REC-L.1400-202303-I!!PDF-E&type=items | 2026-12-21 |
| https://www.itu.int/rec/dologin_pub.asp?lang=e&id=T-REC-L.1410-202411-I!!PDF-E&type=items | 200 | https://www.itu.int/rec/dologin_pub.asp?lang=e&id=T-REC-L.1410-202411-I!!PDF-E&type=items | 2026-12-21 |
| https://www.itu.int/rec/dologin_pub.asp?lang=e&id=T-REC-L.1471-202308-I!!PDF-E&type=items | 200 | https://www.itu.int/rec/dologin_pub.asp?lang=e&id=T-REC-L.1471-202308-I!!PDF-E&type=items | 2026-12-21 |
| https://www.itu.int/rec/dologin_pub.asp?lang=e&id=T-REC-L.1480-202507-I!!PDF-E&type=items | 200 | https://www.itu.int/rec/dologin_pub.asp?lang=e&id=T-REC-L.1480-202507-I!!PDF-E&type=items | 2026-12-21 |
| https://www.itu.int/rec/dologin_pub.asp?lang=e&id=T-REC-L.Sup64-202606-I!!PDF-E&type=items | 200 | https://www.itu.int/rec/dologin_pub.asp?lang=e&id=T-REC-L.Sup64-202606-I!!PDF-E&type=items | 2026-12-21 |
| https://www.kddi.com/english/corporate/sustainability/efforts-environment/tcfd | 200 | https://www.kddi.com/english/corporate/sustainability/efforts-environment/tcfd | 2026-12-21 |
| https://www.kddi.com/extlib/files/english/corporate/ir/ir-library/sustainability-integrated-report/pdf/kddi_sir2025_e_yme7th.pdf | 200 | https://www.kddi.com/content/dam/kddi-com/extlib/files/english/corporate/ir/ir-library/sustainability-integrated-report/pdf/kddi_sir2025_e_yme7th.pdf | 2026-12-21 |
| https://www.lg.com/content/dam/lge/global/sustainability/pdf/2025-2026_LGE_Sustainability_Report_EN.pdf | 200 | https://www.lg.com/content/dam/lge/global/sustainability/pdf/2025-2026_LGE_Sustainability_Report_EN.pdf | 2026-12-21 |
| https://www.lg.com/global/sustainability/policies-reports | 200 | https://www.lg.com/global/sustainability/policies-reports/ | 2026-12-21 |
| https://www.mdpi.com/2071-1050/10/9/3027 | 200 | https://www.mdpi.com/2071-1050/10/9/3027 | 2026-12-21 |
| https://www.mdpi.com/2071-1050/14/5/2637 | 200 | https://www.mdpi.com/2071-1050/14/5/2637 | 2026-12-21 |
| https://www.microsoft.com/en-us/corporate-responsibility/topics/sustainability/report | 200 | https://www.microsoft.com/en-us/corporate-responsibility/topics/sustainability/report/ | 2026-12-21 |
| https://www.mtn.com/sustainability/ | 200 | https://www.mtn.com/sustainability-home/ | 2026-12-21 |
| https://www.mtn.com/wp-content/uploads/2026/06/MTN-FY25-Climate-Report.pdf | 200 | https://www.mtn.com/wp-content/uploads/2026/06/MTN-FY25-Climate-Report.pdf | 2026-12-21 |
| https://www.mtn.com/wp-content/uploads/2026/06/MTN-FY25-Sustainability-Report.pdf | 200 | https://www.mtn.com/wp-content/uploads/2026/06/MTN-FY25-Sustainability-Report.pdf | 2026-12-21 |
| https://www.ngmn.org/publications/green-future-networks-a-roadmap-to-energy-efficient-mobile-networks-2.html | 200 | https://www.ngmn.org/publications/green-future-networks-a-roadmap-to-energy-efficient-mobile-networks-2.html | 2026-12-21 |
| https://www.ngmn.org/wp-content/uploads/2507_NGMN_GFN_Energy-Management-and-Flexibility-in-Mobile-Networks_v1.0.pdf | 200 | https://www.ngmn.org/wp-content/uploads/2507_NGMN_GFN_Energy-Management-and-Flexibility-in-Mobile-Networks_v1.0.pdf | 2026-12-21 |
| https://www.ngmn.org/wp-content/uploads/2512_Metering-in-RAN-Transport-Networks_v1.0.pdf | 200 | https://www.ngmn.org/wp-content/uploads/2512_Metering-in-RAN-Transport-Networks_v1.0.pdf | 2026-12-21 |
| https://www.ngmn.org/wp-content/uploads/Environmental-sustainability-and-reporting_V1.0.pdf | 200 | https://www.ngmn.org/wp-content/uploads/Environmental-sustainability-and-reporting_V1.0.pdf | 2026-12-21 |
| https://www.ngmn.org/wp-content/uploads/GFN_Energy_Efficiency_Roadmap_V1.0.pdf | 200 | https://www.ngmn.org/wp-content/uploads/GFN_Energy_Efficiency_Roadmap_V1.0.pdf | 2026-12-21 |
| https://www.nokia.com/about-us/sustainability/decarbonization-circular-transition/circularity-and-geodiversity | 200 | https://www.nokia.com/about-us/sustainability/decarbonization-circular-transition/circularity-and-geodiversity/ | 2026-12-21 |
| https://www.nokia.com/about-us/sustainability/sustainability-downloads | 200 | https://www.nokia.com/about-us/sustainability/sustainability-downloads/ | 2026-12-21 |
| https://www.nokia.com/sites/default/files/2024-03/nokia_people_and_planet-2023.pdf | 200 | https://www.nokia.com/sites/default/files/2024-03/nokia_people_and_planet-2023.pdf | 2026-12-21 |
| https://www.nokia.com/system/files/2026-03/nokia-2025-sustainability-report.pdf | 200 | https://www.nokia.com/system/files/2026-03/nokia-2025-sustainability-report.pdf | 2026-12-21 |
| https://www.nttdata.com/en-us/global-data-centers-2026-sustainability-report | 200 | https://www.nttdata.com/en-us/global-data-centers-2026-sustainability-report | 2026-12-21 |
| https://www.oecd.org/content/dam/oecd/en/publications/reports/2026/11/oecd-digital-economy-and-society-outlook-2026_457d074d/022ed474-en.pdf | 200 | https://www.oecd.org/content/dam/oecd/en/publications/reports/2026/11/oecd-digital-economy-and-society-outlook-2026_457d074d/022ed474-en.pdf | 2026-12-21 |
| https://www.oracle.com/a/ocom/docs/social-impact-datasheet.pdf | 200 | https://www.oracle.com/a/ocom/docs/social-impact-datasheet.pdf | 2026-12-21 |
| https://www.oracle.com/social-impact/practices | 200 | https://www.oracle.com/social-impact/practices/ | 2026-12-21 |
| https://www.orange.com | 200 | https://www.orange.com/en | 2026-12-21 |
| https://www.overons.kpn/en/kpn-in-the-netherlands/sustainability/vision-on-sustainability-1 | 200 | https://www.kpn.com:443/overons/en/kpn-in-the-netherlands/sustainability/vision-on-sustainability-1 | 2026-12-21 |
| https://www.phoenixintnl.com/hubfs/PTI-ESG%20REPORT%202026-JUL21-V7.pdf?hsLang=en | 200 | https://www.phoenixintnl.com/hubfs/PTI-ESG%20REPORT%202026-JUL21-V7.pdf?hsLang=en | 2026-12-21 |
| https://www.phoenixintnl.com/pti-sustainability-reports?hsLang=en | 200 | https://www.phoenixintnl.com/pti-sustainability-reports | 2026-12-21 |
| https://www.proximus-cdn.com/dam/jcr:44041fd1-b790-497d-b397-cb03869fab27/proximus-integrated-annual-report-2025-v1.1_en.pdf | 200 | https://www.proximus-cdn.com/dam/jcr:44041fd1-b790-497d-b397-cb03869fab27/proximus-integrated-annual-report-2025-v1.1_en.pdf | 2026-12-21 |
| https://www.proximus-cdn.com/dam/jcr:d00f53a4-d740-4dc1-8aa7-e97c26e31dd8/proximus-group-societal-impact-report_en.pdf | 200 | https://www.proximus-cdn.com/dam/jcr:d00f53a4-d740-4dc1-8aa7-e97c26e31dd8/proximus-group-societal-impact-report_en.pdf | 2026-12-21 |
| https://www.proximus.com/ | 200 | https://www.proximus.com/ | 2026-12-21 |
| https://www.qualcomm.com/company/corporate-responsibility | 200 | https://www.qualcomm.com/company/corporate-responsibility | 2026-12-21 |
| https://www.qualcomm.com/content/dam/qcomm-martech/dm-assets/documents/qualcomm-2025-corporate-responsibility-report.pdf | 200 | https://www.qualcomm.com/content/dam/qcomm-martech/dm-assets/documents/qualcomm-2025-corporate-responsibility-report.pdf | 2026-12-21 |
| https://www.rittal.com/imf/none/20_2811/8006000_PCF_declaration_EN | 200 | https://www.rittal.com/imf3/none/20_2811/8006000_PCF_declaration_EN/ | 2026-12-21 |
| https://www.samsung.com/global/sustainability/digital-library/sustainability-report | 200 | https://www.samsung.com/global/sustainability/digital-library/sustainability-report/ | 2026-12-21 |
| https://www.samsung.com/global/sustainability/landing_hub-file/AZzQUdPqFI0ALYOH/Galaxy_S26_Environmental_Report_EN.pdf | 200 | https://www.samsung.com/global/sustainability/landing_hub-file/AZzQUdPqFI0ALYOH/Galaxy_S26_Environmental_Report_EN.pdf | 2026-12-21 |
| https://www.samsung.com/global/sustainability/main/ | 200 | https://www.samsung.com/global/sustainability/main/ | 2026-12-21 |
| https://www.samsung.com/global/sustainability/media/pdf/Samsung_Electronics_Sustainability_Report_2026_ENG.pdf | 200 | https://www.samsung.com/global/sustainability/media/pdf/Samsung_Electronics_Sustainability_Report_2026_ENG.pdf | 2026-12-21 |
| https://www.seagate.com/content/dam/seagate/assets/sustainability/files/exos-24tb-sustainability-report.pdf | 200 | https://www.seagate.com/content/dam/seagate/assets/sustainability/files/exos-24tb-sustainability-report.pdf | 2026-12-21 |
| https://www.siemens.com/global/en/company/sustainability/reports-figures.html | 200 | https://www.siemens.com/en-us/company/sustainability/reports-figures/ | 2026-12-21 |
| https://www.sktelecom.com/img/eng/persist_report/2026/SK_Telecom_Sustainability_Report_2025_Eng_FF.pdf | 200 | https://www.sktelecom.com/img/eng/persist_report/2026/SK_Telecom_Sustainability_Report_2025_Eng_FF.pdf | 2026-12-21 |
| https://www.sktelecom.com/img/eng/tcfd_report/2026/SKT_Climate_Report_EN2025-2026.pdf | 200 | https://www.sktelecom.com/img/eng/tcfd_report/2026/SKT_Climate_Report_EN2025-2026.pdf | 2026-12-21 |
| https://www.swisscom.ch/report2025 | 200 | https://www.swisscom.ch/report2025/ | 2026-12-21 |
| https://www.tele2.com/files/Main/3372/4327560/tele2-annual-and-sustainability-report-2025.pdf | 200 | https://www.tele2.com/files/Main/3372/4327560/tele2-annual-and-sustainability-report-2025.pdf | 2026-12-21 |
| https://www.tele2.com/files/globalassets/documents/sustainability/Tele2_TCFD_report_2023.pdf | 200 | https://www.tele2.com/files/globalassets/documents/sustainability/Tele2_TCFD_report_2023.pdf | 2026-12-21 |
| https://www.telefonica.com/en/communication-room/reports/cdp-climate-change-telefonica-responses | 200 | https://www.telefonica.com/en/communication-room/reports/cdp-climate-change-telefonica-responses/ | 2026-12-21 |
| https://www.telefonica.com/en/communication-room/reports/climate-action-plan | 200 | https://www.telefonica.com/en/communication-room/reports/climate-action-plan/ | 2026-12-21 |
| https://www.telefonica.com/en/wp-content/uploads/sites/5/2022/03/telefonica-cdp-climate-change-questionnaire.pdf | 200 | https://www.telefonica.com/en/wp-content/uploads/sites/5/2022/03/telefonica-cdp-climate-change-questionnaire.pdf | 2026-12-21 |
| https://www.telefonica.com/en/wp-content/uploads/sites/5/2024/03/management-sustainability-report-2023.pdf | 200 | https://www.telefonica.com/en/wp-content/uploads/sites/5/2024/03/management-sustainability-report-2023.pdf | 2026-12-21 |
| https://www.telefonica.com/en/wp-content/uploads/sites/5/2025/02/Consolidated-Annual-Accounts-2024.pdf | 200 | https://www.telefonica.com/en/wp-content/uploads/sites/5/2025/02/Consolidated-Annual-Accounts-2024.pdf | 2026-12-21 |
| https://www.telefonica.com/en/wp-content/uploads/sites/5/2025/03/consolidated-management-report.pdf | 200 | https://www.telefonica.com/en/wp-content/uploads/sites/5/2025/03/consolidated-management-report.pdf | 2026-12-21 |
| https://www.telefonica.com/en/wp-content/uploads/sites/5/2026/03/AENOR-verification-statement-2025.pdf | 200 | https://www.telefonica.com/en/wp-content/uploads/sites/5/2026/03/AENOR-verification-statement-2025.pdf | 2026-12-21 |
| https://www.telefonica.com/en/wp-content/uploads/sites/5/2026/08/climate-action-plan-2026.pdf | 200 | https://www.telefonica.com/en/wp-content/uploads/sites/5/2026/08/climate-action-plan-2026.pdf | 2026-12-21 |
| https://www.telenor.com/binaries/esg/environment/climate-mitigation-and-energy-use/13091-Telenor-Telenor-Grop-Climate-Transaction-plan.pdf | 200 | https://www.telenor.com/binaries/esg/environment/climate-mitigation-and-energy-use/13091-Telenor-Telenor-Grop-Climate-Transaction-plan.pdf | 2026-12-21 |
| https://www.telenor.com/binaries/investors/reports-and-information/annual/annual-report-2025/Annual-Report-2025-English.pdf | 200 | https://www.telenor.com/binaries/investors/reports-and-information/annual/annual-report-2025/Annual-Report-2025-English.pdf | 2026-12-21 |
| https://www.teliacompany.com/assets/u5c1v3pt22v8/rfbTTHL14eswLdpbHyLVH/d1d133d09b48a2da633a5ee1ac16039d/Transition_Plan_2025.pdf | 200 | https://www.teliacompany.com/assets/u5c1v3pt22v8/rfbTTHL14eswLdpbHyLVH/d1d133d09b48a2da633a5ee1ac16039d/Transition_Plan_2025.pdf | 2026-12-21 |
| https://www.teliacompany.com/downloads/u5c1v3pt22v8/5rdR72LuLgRQ5Ge4bOprhJ/1d446df8ad766c19090613b162b24952/Telia_Annual_report_2025.pdf | 200 | https://www.teliacompany.com/downloads/u5c1v3pt22v8/5rdR72LuLgRQ5Ge4bOprhJ/1d446df8ad766c19090613b162b24952/Telia_Annual_report_2025.pdf | 2026-12-21 |
| https://www.telstra.com.au/about-us/community-environment | 200 | https://www.telstra.com.au/aboutus | 2026-12-21 |
| https://www.telstra.com.au/content/dam/tcom/about-us/community-environment/pdf/2025-telstra-cdp-questionnaire-response.pdf | 200 | https://www.telstra.com.au/content/dam/tcom/about-us/community-environment/pdf/2025-telstra-cdp-questionnaire-response.pdf | 2026-12-21 |
| https://www.telstra.com.au/content/dam/tcom/about-us/community-environment/pdf/2026-bigger-picture-report.pdf | 200 | https://www.telstra.com.au/content/dam/tcom/about-us/community-environment/pdf/2026-bigger-picture-report.pdf | 2026-12-21 |
| https://www.theclimategroup.org/hubfs/RE100/PDFs/RE100%20technical%20criteria%20+%20appendices%20(15%20April%202025).pdf | 200 | https://www.theclimategroup.org/hubfs/RE100/PDFs/RE100%20technical%20criteria%20+%20appendices%20(15%20April%202025).pdf | 2026-12-21 |
| https://www.tim.com.br/sobre-a-tim/sustentabilidade/ambiental | 200 | https://www.tim.com.br/sobre-a-tim/sustentabilidade/ambiental | 2026-12-21 |
| https://www.vantagetowers.com/sites/tower-co-v2/files/home/vantage-towers/homepage/VT-sustainability-report-fy25.pdf | 200 | https://www.vantagetowers.com/sites/tower-co-v2/files/home/vantage-towers/homepage/VT-sustainability-report-fy25.pdf | 2026-12-21 |
| https://www.verizon.com/ | 200 | https://www.verizon.com/ | 2026-12-21 |
| https://www.verizon.com/about/investors/feed/verizon-emissions-and-energy-data | 200 | https://www.verizon.com/about/investors/feed/verizon-emissions-and-energy-data | 2026-12-21 |
| https://www.verizon.com/about/investors/verizon-emissions-and-energy-data | 200 | https://www.verizon.com/about/investors/feed/verizon-emissions-and-energy-data | 2026-12-21 |
| https://www.verizon.com/about/news | 200 | https://www.verizon.com/about/news | 2026-12-21 |
| https://www.verizon.com/about/responsibility/externally-assured-responsible-business-data | 200 | https://www.verizon.com/about/responsibility/externally-assured-responsible-business-data | 2026-12-21 |
| https://www.verizon.com/about/sites/default/files/2024-Responsible-Business-Report.pdf | 200 | https://www.verizon.com/about/sites/default/files/2024-Responsible-Business-Report.pdf | 2026-12-21 |
| https://www.verizon.com/about/sites/default/files/Verizon-2025-TCFD-Report.pdf | 200 | https://www.verizon.com/about/sites/default/files/Verizon-2025-TCFD-Report.pdf | 2026-12-21 |
| https://www.verizon.com/about/sites/default/files/Verizon-EY-independent-Accountants-Report-2025.pdf | 200 | https://www.verizon.com/about/sites/default/files/Verizon-EY-independent-Accountants-Report-2025.pdf | 2026-12-21 |
| https://www.vertiv.com/en-us/about/one-vertiv-one-world | 200 | https://www.vertiv.com/en-us/about/one-vertiv-one-world/ | 2026-12-21 |
| https://www.vertiv.com/globalassets/documents/reports/vertiv-responsible-business-report-2025_corporate-information_global-english.pdf | 200 | https://www.vertiv.com/globalassets/documents/reports/vertiv-responsible-business-report-2025_corporate-information_global-english.pdf | 2026-12-21 |
| https://www.vodafone.com/investors/esg-for-investors/esg-disclosures | 200 | https://www.vodafone.com/investors/esg-for-investors/esg-disclosures | 2026-12-21 |
| https://www.vodafone.com/our-impact/esg-reporting-centre | 200 | https://www.vodafone.com/our-impact/esg-reporting-centre | 2026-12-21 |
| https://www.vodafone.com/our-impact/planet/energy-and-climate | 200 | https://www.vodafone.com/our-impact/planet/energy-and-climate | 2026-12-21 |
| https://www.vodafone.com/~/media/Files/V/vodafone/corp/documents/esg/esg-addendum-methodology-fy26.pdf | 200 | https://www.vodafone.com/~/media/Files/V/vodafone/corp/documents/esg/esg-addendum-methodology-fy26.pdf | 2026-12-21 |
| https://www.vodafone.com/~/media/Files/V/vodafone/corp/documents/esg/vodafone-esg-addendum-2025.pdf | 200 | https://www.vodafone.com/~/media/Files/V/vodafone/corp/documents/esg/vodafone-esg-addendum-2025.pdf | 2026-12-21 |
| https://www.vodafone.com/~/media/Files/V/vodafone/corp/documents/performance/financial-results/2025/form-20-f-2025.pdf | 200 | https://www.vodafone.com/~/media/Files/V/vodafone/corp/documents/performance/financial-results/2025/form-20-f-2025.pdf | 2026-12-21 |
| https://www.vodafone.com/~/media/Files/V/vodafone/corp/documents/sustainable-business/esg-reporting-center/vodafone-group-climate-transition-plan-2025-2027.pdf | 200 | https://www.vodafone.com/~/media/Files/V/vodafone/corp/documents/sustainable-business/esg-reporting-center/vodafone-group-climate-transition-plan-2025-2027.pdf | 2026-12-21 |
| https://www.vodafone.com/~/media/Files/V/vodafone/corp/vodafone-group-cdp-climate-change-questionnaire-2025.pdf | 200 | https://www.vodafone.com/~/media/Files/V/vodafone/corp/vodafone-group-cdp-climate-change-questionnaire-2025.pdf | 2026-12-21 |
| https://www.worldbank.org/en/publication/state-and-trends-of-carbon-pricing | 200 | https://www.worldbank.org/en/publication/state-and-trends-of-carbon-pricing | 2026-12-21 |
| https://www.zte.com.cn/content/dam/zte-site/investorrelations/en_announcement/ZTE_Sustainability_Report_2025_en0519.pdf | 200 | https://www.zte.com.cn/content/dam/zte-site/investorrelations/en_announcement/ZTE_Sustainability_Report_2025_en0519.pdf | 2026-12-21 |
| https://www.zte.com.cn/global/about/corporate_information/csr_reports.html | 200 | https://www.zte.com.cn/global/about/corporate_information/csr_reports.html | 2026-12-21 |

## Table 2 — Links that do not resolve

146 unique URLs: 117 blocked, 23 broken and 6 network errors. `blocked` means the server answered HTTP 401, 403 or
429 (bot check, login wall or rate limit); these are recorded as blocked, not
broken, and were left unchanged. Error text is the message recorded by the
request: the HTTP reason and page marker for blocked links, the HTTP reason or
redirect-loop message for broken links, and the network exception for errors.
The 31 repaired own-site links are no longer in this table; they are
in Table 1 and in the Repairs section. Every remaining broken link is external.

| URL | Status | Kind | Error text | Final URL | Retrieved |
|---|---:|---|---|---|---|
| http://web.archive.org/web/20200228053201/https://www.sciencedirect.com/science/article/pii/S095965261733233X | 429 | blocked | HTTP 429 Too Many Requests | http://web.archive.org/web/20200228053201/https://www.sciencedirect.com/science/article/pii/S095965261733233X | 2026-12-21 |
| http://web.archive.org/web/20240620033605/https://www.ericsson.com/en/ran/accelerate-5g-everywhere | 429 | blocked | HTTP 429 Too Many Requests | http://web.archive.org/web/20240620033605/https://www.ericsson.com/en/ran/accelerate-5g-everywhere | 2026-12-21 |
| http://web.archive.org/web/20261208142047/https://www.iea.org/data-and-statistics/data-product/emissions-factors-2025 | 429 | blocked | HTTP 429 Too Many Requests | http://web.archive.org/web/20261208142047/https://www.iea.org/data-and-statistics/data-product/emissions-factors-2025 | 2026-12-21 |
| https://dl.acm.org/doi/pdf/10.1145/3401335.3401711 | 403 | blocked | HTTP 403 Forbidden (page marker: 'just a moment') | https://dl.acm.org/doi/pdf/10.1145/3401335.3401711 | 2026-12-21 |
| https://dl.acm.org/doi/pdf/10.1145/3401335.3401716 | 403 | blocked | HTTP 403 Forbidden (page marker: 'just a moment') | https://dl.acm.org/doi/pdf/10.1145/3401335.3401716 | 2026-12-21 |
| https://doi.org/10.1111/j.1530-9290.2010.00278.x | 403 | blocked | HTTP 403 Forbidden (page marker: 'just a moment') | https://onlinelibrary.wiley.com/doi/10.1111/j.1530-9290.2010.00278.x | 2026-12-21 |
| https://doi.org/10.1111/jiec.12715 | 403 | blocked | HTTP 403 Forbidden (page marker: 'just a moment') | https://onlinelibrary.wiley.com/doi/10.1111/jiec.12715 | 2026-12-21 |
| https://doi.org/10.1111/jiec.13119 | 403 | blocked | HTTP 403 Forbidden (page marker: 'just a moment') | https://onlinelibrary.wiley.com/doi/10.1111/jiec.13119 | 2026-12-21 |
| https://doi.org/10.1111/jiec.13512 | 403 | blocked | HTTP 403 Forbidden (page marker: 'just a moment') | https://onlinelibrary.wiley.com/doi/10.1111/jiec.13512 | 2026-12-21 |
| https://doi.org/10.1111/jiec.13524 | 403 | blocked | HTTP 403 Forbidden (page marker: 'just a moment') | https://onlinelibrary.wiley.com/doi/10.1111/jiec.13524 | 2026-12-21 |
| https://doi.org/10.1145/3401335.3401711 | 403 | blocked | HTTP 403 Forbidden (page marker: 'just a moment') | https://dl.acm.org/doi/10.1145/3401335.3401711 | 2026-12-21 |
| https://doi.org/10.1145/3401335.3401716 | 403 | blocked | HTTP 403 Forbidden (page marker: 'just a moment') | https://dl.acm.org/doi/10.1145/3401335.3401716 | 2026-12-21 |
| https://doi.org/10.1177/20539517231158994 | 403 | blocked | HTTP 403 Forbidden (page marker: 'just a moment') | https://journals.sagepub.com/doi/10.1177/20539517231158994 | 2026-12-21 |
| https://doi.org/10.1787/022ed474-en | 403 | blocked | HTTP 403 Forbidden (page marker: 'just a moment') | https://www.oecd.org/en/publications/oecd-digital-economy-and-society-outlook-2026_022ed474-en.html | 2026-12-21 |
| https://doi.org/10.1787/d1cb2210-en | 403 | blocked | HTTP 403 Forbidden (page marker: 'just a moment') | https://www.oecd.org/en/publications/the-environmental-sustainability-of-communication-networks_d1cb2210-en.html | 2026-12-21 |
| https://doi.org/10.2139/ssrn.4424264 | 403 | blocked | HTTP 403 Forbidden (page marker: 'just a moment') | https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4424264 | 2026-12-21 |
| https://evs.ee/en/StandardDownload/DownloadPdf?productId=148300&language=EnglishLanguage | 403 | blocked | HTTP 403 Access Forbidden (page marker: 'forbidden') | https://www.evs.ee:443/en/StandardDownload/DownloadPdf?productId=148300&language=EnglishLanguage | 2026-12-21 |
| https://hdl.handle.net/10986/44787 | 403 | blocked | HTTP 403 Forbidden (page marker: 'forbidden') | https://openknowledge.worldbank.org/handle/10986/44787 | 2026-12-21 |
| https://hpe.com/psnow/downloadDoc/HPE%20Aruba%20Networking%20product%20carbon%20footprint-a00141989enw.pdf?id=a00141989enw&isFutureVersion=true&ver=&form=false&preview=false&print=&hf=regular&r=&section= | 403 | blocked | HTTP 403 Forbidden (page marker: 'access denied') | https://www.hpe.com/psnow/downloadDoc/HPE%20Aruba%20Networking%20product%20carbon%20footprint-a00141989enw.pdf?id=a00141989enw&isFutureVersion=true&ver=&form=false&preview=false&print=&hf=regular&r=&section= | 2026-12-21 |
| https://journals.sagepub.com/doi/pdf/10.1177/20539517231158994 | 403 | blocked | HTTP 403 Forbidden (page marker: 'just a moment') | https://journals.sagepub.com/doi/pdf/10.1177/20539517231158994 | 2026-12-21 |
| https://media-assets-prod.gsmaintelligence.com/private/040325%20Going%20Green.pdf | 403 | blocked | HTTP 403 Forbidden (page marker: 'access denied') | https://media-assets-prod.gsmaintelligence.com/private/040325%20Going%20Green.pdf | 2026-12-21 |
| https://onlinelibrary.wiley.com/doi/10.1111/j.1530-9290.2010.00278.x | 403 | blocked | HTTP 403 Forbidden (page marker: 'just a moment') | https://onlinelibrary.wiley.com/doi/10.1111/j.1530-9290.2010.00278.x | 2026-12-21 |
| https://onlinelibrary.wiley.com/doi/10.1111/jiec.13119 | 403 | blocked | HTTP 403 Forbidden (page marker: 'just a moment') | https://onlinelibrary.wiley.com/doi/10.1111/jiec.13119 | 2026-12-21 |
| https://onlinelibrary.wiley.com/doi/10.1111/jiec.13512 | 403 | blocked | HTTP 403 Forbidden (page marker: 'just a moment') | https://onlinelibrary.wiley.com/doi/10.1111/jiec.13512 | 2026-12-21 |
| https://onlinelibrary.wiley.com/doi/10.1111/jiec.13524 | 403 | blocked | HTTP 403 Forbidden (page marker: 'just a moment') | https://onlinelibrary.wiley.com/doi/10.1111/jiec.13524 | 2026-12-21 |
| https://onlinelibrary.wiley.com/doi/epdf/10.1111/jiec.13119 | 403 | blocked | HTTP 403 Forbidden (page marker: 'just a moment') | https://onlinelibrary.wiley.com/doi/epdf/10.1111/jiec.13119 | 2026-12-21 |
| https://onlinelibrary.wiley.com/doi/pdf/10.1111/j.1530-9290.2010.00278.x | 403 | blocked | HTTP 403 Forbidden (page marker: 'just a moment') | https://onlinelibrary.wiley.com/doi/pdf/10.1111/j.1530-9290.2010.00278.x | 2026-12-21 |
| https://onlinelibrary.wiley.com/doi/pdf/10.1111/jiec.13119 | 403 | blocked | HTTP 403 Forbidden (page marker: 'just a moment') | https://onlinelibrary.wiley.com/doi/pdf/10.1111/jiec.13119 | 2026-12-21 |
| https://onlinelibrary.wiley.com/doi/pdf/10.1111/jiec.13512 | 403 | blocked | HTTP 403 Forbidden (page marker: 'just a moment') | https://onlinelibrary.wiley.com/doi/pdf/10.1111/jiec.13512 | 2026-12-21 |
| https://onlinelibrary.wiley.com/doi/pdf/10.1111/jiec.13524 | 403 | blocked | HTTP 403 Forbidden (page marker: 'just a moment') | https://onlinelibrary.wiley.com/doi/pdf/10.1111/jiec.13524 | 2026-12-21 |
| https://onlinelibrary.wiley.com/doi/pdfdirect/10.1111/jiec.13119 | 403 | blocked | HTTP 403 Forbidden (page marker: 'just a moment') | https://onlinelibrary.wiley.com/doi/pdfdirect/10.1111/jiec.13119 | 2026-12-21 |
| https://op.europa.eu/o/opportal-service/download-handler?identifier=1b3b61f0-0869-11f0-b1a3-01aa75ed71a1&format=pdf&language=en&productionSystem=cellar | 403 | blocked | HTTP 403 Forbidden | https://op.europa.eu/o/opportal-service/download-handler?identifier=1b3b61f0-0869-11f0-b1a3-01aa75ed71a1&format=pdf&language=en&productionSystem=cellar | 2026-12-21 |
| https://scienceportal.tecnalia.com/files/66982359/jiec.13119.pdf | 403 | blocked | HTTP 403 Forbidden (page marker: 'just a moment') | https://scienceportal.tecnalia.com/files/66982359/jiec.13119.pdf | 2026-12-21 |
| https://unctad.org/publication/digital-economy-report-2024 | 403 | blocked | HTTP 403 Forbidden (page marker: 'just a moment') | https://unctad.org/publication/digital-economy-report-2024 | 2026-12-21 |
| https://unctad.org/system/files/official-document/der2024_en.pdf | 403 | blocked | HTTP 403 Forbidden (page marker: 'just a moment') | https://unctad.org/system/files/official-document/der2024_en.pdf | 2026-12-21 |
| https://unctad.org/system/files/official-document/dtlecdeinf2026d1_en.pdf | 403 | blocked | HTTP 403 Forbidden (page marker: 'just a moment') | https://unctad.org/system/files/official-document/dtlecdeinf2026d1_en.pdf | 2026-12-21 |
| https://unctad.org/system/files/official-document/tir2025_en.pdf | 403 | blocked | HTTP 403 Forbidden (page marker: 'just a moment') | https://unctad.org/system/files/official-document/tir2025_en.pdf | 2026-12-21 |
| https://unctad.org/system/files/official-document/wir2025_en.pdf | 403 | blocked | HTTP 403 Forbidden (page marker: 'just a moment') | https://unctad.org/system/files/official-document/wir2025_en.pdf | 2026-12-21 |
| https://web.archive.org/web/20240713200054id_/https://onlinelibrary.wiley.com/doi/pdf/10.1111/jiec.13524 | 429 | blocked | HTTP 429 Too Many Requests | https://web.archive.org/web/20240713200054id_/https://onlinelibrary.wiley.com/doi/pdf/10.1111/jiec.13524 | 2026-12-21 |
| https://web.archive.org/web/20240906190327id_/https://newsroom.frontier.com/wp-content/uploads/2024/05/frontier-sustainability-report-final-2023.pdf | 429 | blocked | HTTP 429 Too Many Requests | https://web.archive.org/web/20240906190327id_/https://newsroom.frontier.com/wp-content/uploads/2024/05/frontier-sustainability-report-final-2023.pdf | 2026-12-21 |
| https://web.archive.org/web/20250213075443id_/https://onlinelibrary.wiley.com/doi/pdf/10.1111/jiec.13512 | 429 | blocked | HTTP 429 Too Many Requests | https://web.archive.org/web/20250213075443id_/https://onlinelibrary.wiley.com/doi/pdf/10.1111/jiec.13512 | 2026-12-21 |
| https://web.archive.org/web/20250323043559id_/https://www.gsmaintelligence.com/research/going-green-measuring-the-energy-efficiency-of-mobile-networks-fourth-edition | 429 | blocked | HTTP 429 Too Many Requests | https://web.archive.org/web/20250323043559id_/https://www.gsmaintelligence.com/research/going-green-measuring-the-energy-efficiency-of-mobile-networks-fourth-edition | 2026-12-21 |
| https://web.archive.org/web/20261015072502/https://www.telefonica.com/en/wp-content/uploads/sites/5/2025/03/consolidated-management-report.pdf | 429 | blocked | HTTP 429 Too Many Requests | https://web.archive.org/web/20261015072502/https://www.telefonica.com/en/wp-content/uploads/sites/5/2025/03/consolidated-management-report.pdf | 2026-12-21 |
| https://web.archive.org/web/20261105011145/https://sustainability.att.com/progress/corporate-responsibility-kpis | 429 | blocked | HTTP 429 Too Many Requests | https://web.archive.org/web/20261105011145/https://sustainability.att.com/progress/corporate-responsibility-kpis | 2026-12-21 |
| https://www.airtel.in/sustainability-file/sustainability-report-archives | 403 | blocked | HTTP 403 Forbidden (page marker: 'access denied') | https://www.airtel.in/sustainability-file/sustainability-report-archives | 2026-12-21 |
| https://www.americantower.com/sustainability/reporting-hub/supplemental-data | 403 | blocked | HTTP 403 Forbidden (page marker: 'just a moment') | https://www.americantower.com/sustainability/reporting-hub/supplemental-data | 2026-12-21 |
| https://www.bt.com/carbonreductionplan | 403 | blocked | HTTP 403 Forbidden (page marker: 'incapsula incident') | https://www.bt.com/carbonreductionplan | 2026-12-21 |
| https://www.cell.com/patterns/fulltext/S2666-3899(21)00188-4 | 403 | blocked | HTTP 403 Forbidden (page marker: 'just a moment') | https://www.cell.com/patterns/fulltext/S2666-3899(21)00188-4 | 2026-12-21 |
| https://www.cisco.com/c/dam/en_us/about/csr/environmental-sustainability/c9300-48p-switch-iso-aligned-lca-report-full-report.pdf | 403 | blocked | HTTP 403 Forbidden (page marker: 'access denied') | https://www.cisco.com/c/dam/en_us/about/csr/environmental-sustainability/c9300-48p-switch-iso-aligned-lca-report-full-report.pdf | 2026-12-21 |
| https://www.cisco.com/c/dam/en_us/about/csr/environmental-sustainability/c9500-48y4c-iso-aligned-lca-report.pdf | 403 | blocked | HTTP 403 Forbidden (page marker: 'access denied') | https://www.cisco.com/c/dam/en_us/about/csr/environmental-sustainability/c9500-48y4c-iso-aligned-lca-report.pdf | 2026-12-21 |
| https://www.cisco.com/c/dam/en_us/about/csr/environmental-sustainability/cisco-iso-aligned-lca-report-8201-sys-public.pdf | 403 | blocked | HTTP 403 Forbidden (page marker: 'access denied') | https://www.cisco.com/c/dam/en_us/about/csr/environmental-sustainability/cisco-iso-aligned-lca-report-8201-sys-public.pdf | 2026-12-21 |
| https://www.cisco.com/c/dam/en_us/about/csr/environmental-sustainability/cisco-iso-aligned-lca-report-c8300-1n1s-6t-public.pdf | 403 | blocked | HTTP 403 Forbidden (page marker: 'access denied') | https://www.cisco.com/c/dam/en_us/about/csr/environmental-sustainability/cisco-iso-aligned-lca-report-c8300-1n1s-6t-public.pdf | 2026-12-21 |
| https://www.cisco.com/c/dam/en_us/about/csr/environmental-sustainability/cisco-iso-aligned-lca-report-comparative-8011-public.pdf | 403 | blocked | HTTP 403 Forbidden (page marker: 'access denied') | https://www.cisco.com/c/dam/en_us/about/csr/environmental-sustainability/cisco-iso-aligned-lca-report-comparative-8011-public.pdf | 2026-12-21 |
| https://www.cisco.com/c/dam/en_us/about/csr/environmental-sustainability/cisco-iso-aligned-lca-report-cw9166i-public.pdf | 403 | blocked | HTTP 403 Forbidden (page marker: 'access denied') | https://www.cisco.com/c/dam/en_us/about/csr/environmental-sustainability/cisco-iso-aligned-lca-report-cw9166i-public.pdf | 2026-12-21 |
| https://www.cisco.com/c/dam/en_us/about/csr/environmental-sustainability/cisco-iso-aligned-lca-report-cw9171i-public.pdf | 403 | blocked | HTTP 403 Forbidden (page marker: 'access denied') | https://www.cisco.com/c/dam/en_us/about/csr/environmental-sustainability/cisco-iso-aligned-lca-report-cw9171i-public.pdf | 2026-12-21 |
| https://www.cisco.com/c/dam/en_us/about/csr/environmental-sustainability/cisco-iso-aligned-lca-report-cw9178i-public.pdf | 403 | blocked | HTTP 403 Forbidden (page marker: 'access denied') | https://www.cisco.com/c/dam/en_us/about/csr/environmental-sustainability/cisco-iso-aligned-lca-report-cw9178i-public.pdf | 2026-12-21 |
| https://www.cisco.com/c/dam/en_us/about/csr/environmental-sustainability/cisco-iso-aligned-lca-report-ie-3505-8p3s-e-public.pdf | 403 | blocked | HTTP 403 Forbidden (page marker: 'access denied') | https://www.cisco.com/c/dam/en_us/about/csr/environmental-sustainability/cisco-iso-aligned-lca-report-ie-3505-8p3s-e-public.pdf | 2026-12-21 |
| https://www.cisco.com/c/dam/en_us/about/csr/environmental-sustainability/cisco-iso-aligned-lca-report-ie-9310-16p8s4xe-public.pdf | 403 | blocked | HTTP 403 Forbidden (page marker: 'access denied') | https://www.cisco.com/c/dam/en_us/about/csr/environmental-sustainability/cisco-iso-aligned-lca-report-ie-9310-16p8s4xe-public.pdf | 2026-12-21 |
| https://www.cisco.com/c/dam/en_us/about/csr/environmental-sustainability/cisco-iso-aligned-lca-report-ie3105-8t2c-e-public.pdf | 403 | blocked | HTTP 403 Forbidden (page marker: 'access denied') | https://www.cisco.com/c/dam/en_us/about/csr/environmental-sustainability/cisco-iso-aligned-lca-report-ie3105-8t2c-e-public.pdf | 2026-12-21 |
| https://www.cisco.com/c/dam/en_us/about/csr/environmental-sustainability/cisco-iso-aligned-lca-report-ir1101-k9-public.pdf | 403 | blocked | HTTP 403 Forbidden (page marker: 'access denied') | https://www.cisco.com/c/dam/en_us/about/csr/environmental-sustainability/cisco-iso-aligned-lca-report-ir1101-k9-public.pdf | 2026-12-21 |
| https://www.cisco.com/c/dam/en_us/about/csr/environmental-sustainability/cisco-iso-aligned-lca-report-iw9167e-ap-public-updated.pdf | 403 | blocked | HTTP 403 Forbidden (page marker: 'access denied') | https://www.cisco.com/c/dam/en_us/about/csr/environmental-sustainability/cisco-iso-aligned-lca-report-iw9167e-ap-public-updated.pdf | 2026-12-21 |
| https://www.cisco.com/c/dam/en_us/about/csr/environmental-sustainability/cisco-iso-aligned-lca-report-mx67-public.pdf | 403 | blocked | HTTP 403 Forbidden (page marker: 'access denied') | https://www.cisco.com/c/dam/en_us/about/csr/environmental-sustainability/cisco-iso-aligned-lca-report-mx67-public.pdf | 2026-12-21 |
| https://www.cisco.com/c/dam/en_us/about/csr/environmental-sustainability/cisco-iso-aligned-lca-report-n9324c-se1u-public.pdf | 403 | blocked | HTTP 403 Forbidden (page marker: 'access denied') | https://www.cisco.com/c/dam/en_us/about/csr/environmental-sustainability/cisco-iso-aligned-lca-report-n9324c-se1u-public.pdf | 2026-12-21 |
| https://www.cisco.com/c/dam/en_us/about/csr/environmental-sustainability/paia-report-cisco-mds-9148v-switch.pdf | 403 | blocked | HTTP 403 Forbidden (page marker: 'access denied') | https://www.cisco.com/c/dam/en_us/about/csr/environmental-sustainability/paia-report-cisco-mds-9148v-switch.pdf | 2026-12-21 |
| https://www.cisco.com/c/dam/m/en_us/about/purpose/reporting-hub/_pdf/purpose-report-2025.pdf | 403 | blocked | HTTP 403 Forbidden (page marker: 'access denied') | https://www.cisco.com/c/dam/m/en_us/about/purpose/reporting-hub/_pdf/purpose-report-2025.pdf | 2026-12-21 |
| https://www.cisco.com/c/m/en_us/about/csr/esg-hub.html | 403 | blocked | HTTP 403 Forbidden (page marker: 'access denied') | https://www.cisco.com/c/m/en_us/about/csr/esg-hub.html | 2026-12-21 |
| https://www.cisco.com/site/us/en/about/purpose/environmental-sustainability/environmental-impact-reports.html | 403 | blocked | HTTP 403 Forbidden (page marker: 'access denied') | https://www.cisco.com/site/us/en/about/purpose/environmental-sustainability/environmental-impact-reports.html | 2026-12-21 |
| https://www.delltechnologies.com/assetlink/doc/en-us/fy26-impact-by-the-numbers-dl117nmn-original.pdf | 403 | blocked | HTTP 403 Forbidden (page marker: 'access denied') | https://www.delltechnologies.com/assetlink/doc/en-us/fy26-impact-by-the-numbers-dl117nmn-original.pdf | 2026-12-21 |
| https://www.ericsson.com/49cbbd/assets/local/reports-papers/ericsson-technology-review/docs/2026/breaking-the-energy-curve-in-ran.pdf | 403 | blocked | HTTP 403 Forbidden (page marker: 'just a moment') | https://www.ericsson.com/49cbbd/assets/local/reports-papers/ericsson-technology-review/docs/2026/breaking-the-energy-curve-in-ran.pdf | 2026-12-21 |
| https://www.ericsson.com/4ac286/assets/local/about-ericsson/sustainability-and-corporate-responsibility/documents/2023/malmodin2023-just-measure-it.pdf | 403 | blocked | HTTP 403 Forbidden (page marker: 'just a moment') | https://www.ericsson.com/4ac286/assets/local/about-ericsson/sustainability-and-corporate-responsibility/documents/2023/malmodin2023-just-measure-it.pdf | 2026-12-21 |
| https://www.ericsson.com/en | 403 | blocked | HTTP 403 Forbidden (page marker: 'just a moment') | https://www.ericsson.com/en | 2026-12-21 |
| https://www.ericsson.com/en/ran/accelerate-5g-everywhere | 403 | blocked | HTTP 403 Forbidden (page marker: 'just a moment') | https://www.ericsson.com/en/ran/accelerate-5g-everywhere | 2026-12-21 |
| https://www.ericsson.com/en/reports-and-papers/ericsson-technology-review/articles/breaking-the-energy-curve-in-ran | 403 | blocked | HTTP 403 Forbidden (page marker: 'just a moment') | https://www.ericsson.com/en/reports-and-papers/ericsson-technology-review/articles/breaking-the-energy-curve-in-ran | 2026-12-21 |
| https://www.gsmaintelligence.com/api/v1/media-assets/63350/download | 403 | blocked | HTTP 403 Forbidden (page marker: 'access denied') | https://www.gsmaintelligence.com/api/v1/media-assets/63350/download | 2026-12-21 |
| https://www.hpe.com/psnow/doc/a00141989enw | 403 | blocked | HTTP 403 Forbidden (page marker: 'access denied') | https://www.hpe.com/psnow/doc/a00141989enw | 2026-12-21 |
| https://www.iea.org/ | 403 | blocked | HTTP 403 Forbidden (page marker: 'just a moment') | https://www.iea.org/ | 2026-12-21 |
| https://www.iea.org/data-and-statistics/data-product/emissions-factors-2025 | 403 | blocked | HTTP 403 Forbidden (page marker: 'just a moment') | https://www.iea.org/data-and-statistics/data-product/emissions-factors-2025 | 2026-12-21 |
| https://www.iea.org/files/23a80bb2-6985-4507-ab99-c1d700f6548b/EnergyEfficiency2025.pdf | 403 | blocked | HTTP 403 Forbidden (page marker: 'just a moment') | https://www.iea.org/files/23a80bb2-6985-4507-ab99-c1d700f6548b/EnergyEfficiency2025.pdf | 2026-12-21 |
| https://www.iea.org/files/3179f7f8-01f6-4dd6-bffa-c9f7b73f1dc9/KeyQuestionsonEnergyandAI.pdf | 403 | blocked | HTTP 403 Forbidden (page marker: 'just a moment') | https://www.iea.org/files/3179f7f8-01f6-4dd6-bffa-c9f7b73f1dc9/KeyQuestionsonEnergyandAI.pdf | 2026-12-21 |
| https://www.iea.org/files/57178a21-bab4-4bb8-9c6d-c526ebe45743/EnergyEfficiency2026.pdf | 403 | blocked | HTTP 403 Forbidden (page marker: 'just a moment') | https://www.iea.org/files/57178a21-bab4-4bb8-9c6d-c526ebe45743/EnergyEfficiency2026.pdf | 2026-12-21 |
| https://www.iea.org/files/9753df19-0a71-422a-b725-012c555763b3/WorldEnergyOutlook2025.pdf | 403 | blocked | HTTP 403 Forbidden (page marker: 'just a moment') | https://www.iea.org/files/9753df19-0a71-422a-b725-012c555763b3/WorldEnergyOutlook2025.pdf | 2026-12-21 |
| https://www.iea.org/reports/electricity-2026 | 403 | blocked | HTTP 403 Forbidden (page marker: 'just a moment') | https://www.iea.org/reports/electricity-2026 | 2026-12-21 |
| https://www.iea.org/reports/energy-and-ai | 403 | blocked | HTTP 403 Forbidden (page marker: 'just a moment') | https://www.iea.org/reports/energy-and-ai | 2026-12-21 |
| https://www.iea.org/reports/energy-efficiency-2025 | 403 | blocked | HTTP 403 Forbidden (page marker: 'just a moment') | https://www.iea.org/reports/energy-efficiency-2025 | 2026-12-21 |
| https://www.iea.org/reports/energy-efficiency-2026 | 403 | blocked | HTTP 403 Forbidden (page marker: 'just a moment') | https://www.iea.org/reports/energy-efficiency-2026 | 2026-12-21 |
| https://www.iea.org/reports/global-critical-minerals-outlook-2026 | 403 | blocked | HTTP 403 Forbidden (page marker: 'just a moment') | https://www.iea.org/reports/global-critical-minerals-outlook-2026 | 2026-12-21 |
| https://www.iea.org/reports/key-questions-on-energy-and-ai | 403 | blocked | HTTP 403 Forbidden (page marker: 'just a moment') | https://www.iea.org/reports/key-questions-on-energy-and-ai | 2026-12-21 |
| https://www.iea.org/reports/world-energy-investment-2026 | 403 | blocked | HTTP 403 Forbidden (page marker: 'just a moment') | https://www.iea.org/reports/world-energy-investment-2026 | 2026-12-21 |
| https://www.iea.org/reports/world-energy-outlook-2025 | 403 | blocked | HTTP 403 Forbidden (page marker: 'just a moment') | https://www.iea.org/reports/world-energy-outlook-2025 | 2026-12-21 |
| https://www.iea.org/reports/world-energy-outlook-2026 | 403 | blocked | HTTP 403 Forbidden (page marker: 'just a moment') | https://www.iea.org/reports/world-energy-outlook-2026 | 2026-12-21 |
| https://www.ihstowers.com/content/dam/ihs/corporate/documents/sustainability/Sustainability-reports/2025-Sustainability-Report.pdf | 403 | blocked | HTTP 403 Forbidden (page marker: 'access denied') | https://www.ihstowers.com/content/dam/ihs/corporate/documents/sustainability/Sustainability-reports/2025-Sustainability-Report.pdf | 2026-12-21 |
| https://www.ihstowers.com/sustainability/our-reports | 403 | blocked | HTTP 403 Forbidden (page marker: 'access denied') | https://www.ihstowers.com/sustainability/our-reports | 2026-12-21 |
| https://www.intel.com/content/dam/www/central-libraries/us/en/documents/2026-08/csr-2025-26-full-report.pdf | 403 | blocked | HTTP 403 Forbidden (page marker: 'access denied') | https://www.intel.com/content/dam/www/central-libraries/us/en/documents/2026-08/csr-2025-26-full-report.pdf | 2026-12-21 |
| https://www.intel.com/content/www/us/en/corporate-responsibility/csr-report.html | 403 | blocked | HTTP 403 Forbidden (page marker: 'access denied') | https://www.intel.com/content/www/us/en/corporate-responsibility/csr-report.html | 2026-12-21 |
| https://www.ipcc.ch/report/ar5/wg1/ | 403 | blocked | HTTP 403 Forbidden (page marker: 'just a moment') | https://www.ipcc.ch/report/ar5/wg1/ | 2026-12-21 |
| https://www.ipcc.ch/report/ar6/syr/ | 403 | blocked | HTTP 403 Forbidden (page marker: 'just a moment') | https://www.ipcc.ch/report/ar6/syr/ | 2026-12-21 |
| https://www.ipcc.ch/report/ar6/wg1/ | 403 | blocked | HTTP 403 Forbidden (page marker: 'just a moment') | https://www.ipcc.ch/report/ar6/wg1/ | 2026-12-21 |
| https://www.ipcc.ch/report/ar6/wg3/ | 403 | blocked | HTTP 403 Forbidden (page marker: 'just a moment') | https://www.ipcc.ch/report/ar6/wg3/ | 2026-12-21 |
| https://www.ipcc.ch/sr15/ | 403 | blocked | HTTP 403 Forbidden (page marker: 'just a moment') | https://www.ipcc.ch/sr15/ | 2026-12-21 |
| https://www.iso.org/netzero | 403 | blocked | HTTP 403 Forbidden (page marker: 'just a moment') | https://www.iso.org/netzero | 2026-12-21 |
| https://www.iso.org/obp/ui#iso:std:iso-iec:30134:-2:ed-2:v1:en | 403 | blocked | HTTP 403 Forbidden (page marker: 'just a moment') | https://www.iso.org/obp/ui | 2026-12-21 |
| https://www.iso.org/standard/30134-2 | 403 | blocked | HTTP 403 Forbidden (page marker: 'just a moment') | https://www.iso.org/standard/30134-2 | 2026-12-21 |
| https://www.iso.org/standard/66453.html | 403 | blocked | HTTP 403 Forbidden (page marker: 'just a moment') | https://www.iso.org/standard/66453.html | 2026-12-21 |
| https://www.iso.org/standard/66455.html | 403 | blocked | HTTP 403 Forbidden (page marker: 'just a moment') | https://www.iso.org/standard/66455.html | 2026-12-21 |
| https://www.iso.org/standard/85172.html | 403 | blocked | HTTP 403 Forbidden (page marker: 'just a moment') | https://www.iso.org/standard/85172.html | 2026-12-21 |
| https://www.sciencedirect.com/ | 403 | blocked | HTTP 403 Forbidden | https://www.sciencedirect.com/ | 2026-12-21 |
| https://www.sciencedirect.com/science/article/pii/S0308596123002124 | 403 | blocked | HTTP 403 Forbidden | https://www.sciencedirect.com/science/article/pii/S0308596123002124 | 2026-12-21 |
| https://www.sciencedirect.com/science/article/pii/S095965261733233X | 403 | blocked | HTTP 403 Forbidden | https://www.sciencedirect.com/science/article/pii/S095965261733233X | 2026-12-21 |
| https://www.sciencedirect.com/science/article/pii/S136403211830666X | 403 | blocked | HTTP 403 Forbidden | https://www.sciencedirect.com/science/article/pii/S136403211830666X | 2026-12-21 |
| https://www.sciencedirect.com/science/article/pii/S136403211830666X/pdf | 403 | blocked | HTTP 403 Forbidden | https://www.sciencedirect.com/science/article/pii/S136403211830666X/pdf | 2026-12-21 |
| https://www.sciencedirect.com/science/article/pii/S1364032123002794 | 403 | blocked | HTTP 403 Forbidden | https://www.sciencedirect.com/science/article/pii/S1364032123002794 | 2026-12-21 |
| https://www.se.com/ww/en/about-us/sustainability/sustainability-reports/ | 403 | blocked | HTTP 403 Forbidden (page marker: 'access denied') | https://www.se.com/ww/en/about-us/sustainability/sustainability-reports/ | 2026-12-21 |
| https://www.sec.gov/Archives/edgar/data/1046179/000162828026025362/tsm-20251231.htm | 403 | blocked | HTTP 403 Forbidden | https://www.sec.gov/Archives/edgar/data/1046179/000162828026025362/tsm-20251231.htm | 2026-12-21 |
| https://www.supermicro.com/datasheet/datasheet_SYS-621BT-DNC8R_PCF.pdf | 403 | blocked | HTTP 403 Forbidden (page marker: 'access denied') | https://www.supermicro.com/datasheet/datasheet_SYS-621BT-DNC8R_PCF.pdf | 2026-12-21 |
| https://www.t-mobile.com/content/dam/digx/tmobile/us/en/non-dynamic-media/pdf/annual-report/t-mobile-2025-cdp-response.pdf | 403 | blocked | HTTP 403 Forbidden (page marker: 'access denied') | https://www.t-mobile.com/content/dam/digx/tmobile/us/en/non-dynamic-media/pdf/annual-report/t-mobile-2025-cdp-response.pdf | 2026-12-21 |
| https://www.t-mobile.com/content/dam/digx/tmobile/us/en/pdf/T-Mobile_2025_Corporate_Responsibility_Report.pdf | 403 | blocked | HTTP 403 Forbidden (page marker: 'access denied') | https://www.t-mobile.com/content/dam/digx/tmobile/us/en/pdf/T-Mobile_2025_Corporate_Responsibility_Report.pdf | 2026-12-21 |
| https://www.t-mobile.com/content/dam/digx/tmobile/us/en/pdf/t-mobile-2025-corporate-responsibility-data-tables.pdf | 403 | blocked | HTTP 403 Forbidden (page marker: 'access denied') | https://www.t-mobile.com/content/dam/digx/tmobile/us/en/pdf/t-mobile-2025-corporate-responsibility-data-tables.pdf | 2026-12-21 |
| https://ghgprotocol.org/blog/ghg-protocol-announces-key-standard-developments-updates | moved | broken | HTTP 404 Not Found | https://ghgprotocol.org/blog/ghg-protocol-announces-key-standard-development-updates-faq-resource | 2026-12-23 |
| https://globalreporting.org/pdf.ashx?id=12512 | moved | broken | HTTP 200 served by the site's 500 error page (/500.html) after a 302 redirect | https://globalreporting.org/pdf.ashx?id=12467 | 2026-12-23 |
| https://informeanualintegrado.cellnex.com | moved | broken | HTTP 400 Value for one of the query parameters specified in the request URI is invalid. | https://www.cellnex.com/investor-relations/reports-and-presentations/ | 2026-12-23 |
| https://publications.jrc.ec.europa.eu/repository/bitstream/JRC124077/jiec.13119.pdf | no replacement found | broken | HTTP 404 Not Found | https://joint-research-centre.ec.europa.eu/temporary-unavailability-services_en | 2026-12-23 |
| https://www.arcep.fr/la-regulation/grands-dossiers-thematiques-transverses/observatoire-impacts-environmentaux-numerique-arcep-ademe.html | moved | broken | HTTP 404 Not Found | https://www.arcep.fr/la-regulation/grands-dossiers-thematiques-transverses/observatoire-impacts-environnementaux-numerique-arcep-ademe.html | 2026-12-23 |
| https://www.bt.com/about/digital-impact-and-sustainability/our-approach | archived | broken | HTTP 302 The HTTP server returned a redirect error that would lead to an infinite loop. The last 30x error message was: Found | https://web.archive.org/web/20261205095921/https://www.bt.com/about/digital-impact-and-sustainability/our-approach | 2026-12-23 |
| https://www.bt.com/about/digital-impact-and-sustainability/our-approach/our-policies-and-report/climate-transition-plan | archived | broken | HTTP 302 The HTTP server returned a redirect error that would lead to an infinite loop. The last 30x error message was: Found | https://web.archive.org/web/20261030071950/https://www.bt.com/about/digital-impact-and-sustainability/our-approach/our-policies-and-report/climate-transition-plan | 2026-12-23 |
| https://www.bt.com/bt-plc/assets/documents/digital-impact-and-sustainability/our-report/report-archive/2025/2025-our-social-and-environmental-reporting-methodology.pdf | archived | broken | HTTP 302 The HTTP server returned a redirect error that would lead to an infinite loop. The last 30x error message was: Found | https://web.archive.org/web/20251006170147/https://www.bt.com/bt-plc/assets/documents/digital-impact-and-sustainability/our-report/report-archive/2025/2025-our-social-and-environmental-reporting-methodology.pdf | 2026-12-23 |
| https://www.bt.com/content/dam/bt-plc/assets/documents/digital-impact-and-sustainability/our-approach/our-policies-and-reports/bt-cdp-response-2025.pdf | archived | broken | HTTP 302 The HTTP server returned a redirect error that would lead to an infinite loop. The last 30x error message was: Found | https://web.archive.org/web/20261205095925/https://www.bt.com/content/dam/bt-plc/assets/documents/digital-impact-and-sustainability/our-approach/our-policies-and-reports/bt-cdp-response-2025.pdf | 2026-12-23 |
| https://www.bt.com/content/dam/bt-plc/assets/documents/digital-impact-and-sustainability/our-approach/our-policies-and-reports/bt-group-climate-transition-plan.pdf | archived | broken | HTTP 302 The HTTP server returned a redirect error that would lead to an infinite loop. The last 30x error message was: Found | https://web.archive.org/web/20261030071951/https://www.bt.com/content/dam/bt-plc/assets/documents/digital-impact-and-sustainability/our-approach/our-policies-and-reports/bt-group-climate-transition-plan.pdf | 2026-12-23 |
| https://www.bt.com/content/dam/bt-plc/assets/documents/digital-impact-and-sustainability/our-approach/our-policies-and-reports/bt-group-responsible-business-esg-2025.pdf | archived | broken | HTTP 302 The HTTP server returned a redirect error that would lead to an infinite loop. The last 30x error message was: Found | https://web.archive.org/web/20261210154601/https://www.bt.com/content/dam/bt-plc/assets/documents/digital-impact-and-sustainability/our-approach/our-policies-and-reports/bt-group-responsible-business-esg-2025.pdf | 2026-12-23 |
| https://www.bt.com/content/dam/bt-plc/assets/documents/digital-impact-and-sustainability/our-report/report-archive/2025/2025-bt-group-plc-esg-addendum.pdf | archived | broken | HTTP 302 The HTTP server returned a redirect error that would lead to an infinite loop. The last 30x error message was: Found | https://web.archive.org/web/20260508220453/https://www.bt.com/content/dam/bt-plc/assets/documents/digital-impact-and-sustainability/our-report/report-archive/2025/2025-bt-group-plc-esg-addendum.pdf | 2026-12-23 |
| https://www.bt.com/content/dam/bt-plc/assets/documents/digital-impact-and-sustainability/our-report/report-archive/2025/2025-bt-group-value-chain-scope3.pdf | archived | broken | HTTP 302 The HTTP server returned a redirect error that would lead to an infinite loop. The last 30x error message was: Found | https://web.archive.org/web/20260508220453/https://www.bt.com/content/dam/bt-plc/assets/documents/digital-impact-and-sustainability/our-report/report-archive/2025/2025-bt-group-value-chain-scope3.pdf | 2026-12-23 |
| https://www.bt.com/content/dam/bt-plc/assets/documents/investors/financial-reporting-and-news/annual-reports/2025/2025-bt-group-plc-annual-report.pdf | archived | broken | HTTP 302 The HTTP server returned a redirect error that would lead to an infinite loop. The last 30x error message was: Found | https://web.archive.org/web/20261207063002/https://www.bt.com/content/dam/bt-plc/assets/documents/investors/financial-reporting-and-news/annual-reports/2025/2025-bt-group-plc-annual-report.pdf | 2026-12-23 |
| https://www.bt.com/content/dam/bt-plc/assets/documents/investors/financial-reporting-and-news/annual-reports/2026/2026-bt-group-annual-report.pdf | archived | broken | HTTP 302 The HTTP server returned a redirect error that would lead to an infinite loop. The last 30x error message was: Found | https://web.archive.org/web/20261202132637/https://www.bt.com/content/dam/bt-plc/assets/documents/investors/financial-reporting-and-news/annual-reports/2026/2026-bt-group-annual-report.pdf | 2026-12-23 |
| https://www.cdp.net/en/responses | archived | broken | HTTP 404 Not Found | https://web.archive.org/web/20250113043711/https://www.cdp.net/en/responses | 2026-12-23 |
| https://www.fibercop.com/en/about-us/sustainability | archived | broken | HTTP 404 Not Found | https://web.archive.org/web/20260813234359/https://www.fibercop.com/en/about-us/sustainability/ | 2026-12-23 |
| https://www.gsma.com/solutions-and-impact/connectivity-for-good/external-affairs/climate-action/mobile-net-zero-2025 | moved | broken | HTTP 404 Not Found | https://www.gsma.com/solutions-and-impact/connectivity-for-good/external-affairs/wp-content/uploads/2025/07/The_GSMA-Mobile-Net-Zero-2025-State-of-the-Industry-on-Climate-Action.pdf | 2026-12-23 |
| https://www.gsmaintelligence.com/research/going-green-measuring-the-energy-efficiency-of-mobile-networks-fourth-edition/download | no replacement found | broken | HTTP 404 Not Found | https://www.gsmaintelligence.com/research/going-green-measuring-the-energy-efficiency-of-mobile-networks-fourth-edition/download | 2026-12-23 |
| https://www.heliostowers.com/investors/reports-and-presentations | moved | broken | HTTP 404 Not Found | https://www.heliostowers.com/investors/annual-report/ | 2026-12-23 |
| https://www.orange.com/en/commitments/to-the-environment/net-zero-carbon-by-2040 | archived | broken | HTTP 404 Not Found | https://web.archive.org/web/20251209021124/https://www.orange.com/en/commitments/to-the-environment/net-zero-carbon-by-2040 | 2026-12-23 |
| https://www.sktelecom.com/eng/sustainability/ | moved | broken | HTTP 404 The requested content does not exist. | https://www.sktelecom.com/en/esg/lib/persist.do | 2026-12-23 |
| https://www.telefonica.com/aenor-report-2025 | moved | broken | HTTP 404 Not Found | https://www.telefonica.com/en/wp-content/uploads/sites/5/2026/03/AENOR-verification-statement-2025.pdf | 2026-12-23 |
| https://h20195.www2.hp.com/v2/GetDocument.aspx?docname=c09282379 | — | error | URL error: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get local issuer certificate (_ssl.c:1001) |  | 2026-12-21 |
| https://h20195.www2.hp.com/v2/getpdf.aspx/c09266318.pdf | — | error | URL error: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get local issuer certificate (_ssl.c:1001) |  | 2026-12-21 |
| https://itpn.global/tpt-transition-planning-cycle | — | error | RemoteDisconnected: Remote end closed connection without response |  | 2026-12-21 |
| https://itpn.global/wp-content/uploads/2024/12/TransitionPlanning-Cycle.pdf | — | error | RemoteDisconnected: Remote end closed connection without response |  | 2026-12-21 |
| https://revisionelegale.rgs.mef.gov.it/area-pubblica/export/mef/resources/PDF/decreti/Decreto-Legislativo-6-setttembre-2024-n.-125.pdf | — | error | RemoteDisconnected: Remote end closed connection without response |  | 2026-12-21 |
| https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8441580/fullTextXML | — | error | timed out after 12.0s |  | 2026-12-21 |

## Table 3 — Page citations out of range

Citations whose page number is zero, above the last page, or in a range that
runs past the end. Page count and page labels are read from the held PDF itself
with PyMuPDF (`page_count` and `get_page_labels()`/`get_label()`); where a PDF
has its own page labels, the last numbered label is the limit, so a printed page
citation is compared with printed page labels. A text-only held extract uses the
total stated in its header, its contiguous page markers, or the card `pages` field.

0 of 449 citations are out of range.

| Corpus file | Line | Citation as written | Held file | Page count | Cited page or range | Reason |
|---|---:|---|---|---:|---|---|
| *(none)* | — | — | — | — | — | No citation out of range in 449 checked citations |

## Repairs

Follow-up on 2026-12-21. From Table 2, 31 broken URLs point into this
repository's own published site: 30 are site paths written without the `docs/`
prefix that the live deployment serves (`.../telecom-scope3-transition/docs/...`
answers 200), and 1 is the incomplete literal
`https://github.com/.../corpus/23-esrs-e1-1-transition-plan.md` at
`docs/data.html:111`. Every broken link was located on the deployed page that
contains it, the link was read exactly as written, and one candidate URL was
requested with HTTP GET. All 31 candidates answered HTTP 200; the first request
to `docs/substitutions.html` answered 503 during a Pages deployment and one
re-check answered 200.

- **Links repaired: 31** (30 site paths moved under `/docs/`; 1 GitHub URL built from the existing repository prefix and `doc_path`). None is unresolved.
- **Occurrences changed: 86** URL strings in **35** `docs/*.html` pages. Only the URL string changed at each occurrence; no other text changed. None of the 31 broken URLs is an `<a href>` anchor: 35 are `link rel="canonical"`, 34 are `meta og:url`, 12 are JSON-LD `contentUrl`, 1 is the JSON-LD `url`, 3 are visible URL text in `docs/cite.html` (the cited URLs themselves), and 1 is the `canonical_url` code example in `docs/data.html`.
- **Sources changed:** 11 static HTML pages directly (`docs/about.html`, `docs/cite.html`, `docs/corpus.html`, `docs/data.html`, `docs/estimates.html`, `docs/findings.html`, `docs/gaps.html`, `docs/method.html`, `docs/search.html`, `docs/sources.html`, `docs/verification.html`); the generator tools `tools/build_reference_pages.py`, `tools/build_rows_page.py`, `tools/build_verify_page.py`, `tools/check_numbers.py` were changed and the other 24 pages regenerated; `tools/build_sources.py` regenerated `docs/sources.html`.
  The `docs/data.html:111` line old and new:

  ```text
  old:   "canonical_url": "https://github.com/.../corpus/23-esrs-e1-1-transition-plan.md",
  new:   "canonical_url": "https://github.com/avvohacker/telecom-scope3-transition/blob/main/corpus/23-esrs-e1-1-transition-plan.md",
  ```

- **Table update:** the 31 rows left Table 2; the 30 new URLs were added to Table 1 with HTTP 200 and the malformed GitHub URL now points to the full GitHub URL already in Table 1. Unique URLs: 1,085 → 1,084; resolve 908 → 938; do not resolve 177 → 146; broken 54 → 23.
- **The 30 site paths:** 18 page URLs (`about.html`, `bibliography.html`, `cite.html`, `corpus.html`, `data.html`, `estimates.html`, `findings.html`, `gaps.html`, `glossary.html`, `how-to-verify.html`, `method.html`, `numbers-coverage.html`, `numbers.html`, `rows.html`, `search.html`, `sources.html`, `substitutions.html`, `verification.html`) and 12 `dist/v0.6/` export URLs (`dist/v0.6/bibliography.json`, `dist/v0.6/checksums.sha256`, `dist/v0.6/corpus.jsonl`, `dist/v0.6/corpus.md`, `dist/v0.6/corpus.schema.json`, `dist/v0.6/corrections.json`, `dist/v0.6/manifest.json`, `dist/v0.6/routing.json`, `dist/v0.6/tables.csv`, `dist/v0.6/tables.json`, `dist/v0.6/tables.schema.json`, `dist/v0.6/tables.sha256`), each with `/docs/` inserted before its path. The full old → new mapping, pre-repair and post-repair line, element and request status for every repair are in the `repairs.items` list of the JSON report.
- **Derived files regenerated:** the 24 generated pages were rebuilt from their fixed templates, `docs/sources.html` and the source index were rebuilt by `tools/build_sources.py`, and the site-number reports (`docs/reports/site-numbers.md` and `.json`) were regenerated; their counts are unchanged. `claim-check-queue.*` was not touched.

## Tools and method

Commands run from the repository root on 2026-12-21:

```bash
python3 .verify/sweep/extract_urls.py
nohup python3 .verify/sweep/fetch_links.py --timeout 12 --workers 12 > .verify/sweep/fetch.log 2>&1 &
python3 .verify/sweep/sweep_citations.py
python3 .verify/sweep/apply_fixes.py
python3 .verify/sweep/verify_own_links.py
python3 tools/build_reference_pages.py
python3 tools/build_verify_page.py
python3 tools/build_rows_page.py
python3 tools/build_sources.py
python3 tools/check_numbers.py   # default page, 17 ledger pages, --coverage, --substitutions
python3 tools/check_site_numbers.py
python3 .verify/sweep/make_report.py
```

- **URL scope.** `extract_urls.py` read all Markdown files under `sources/` and
  `corpus/`, and all 36 HTML pages matching `docs/*.html`. It decoded HTML
  entities first, balanced parentheses inside URLs, kept fragments (1 URL has a fragment) and stripped trailing sentence punctuation. Result: 1,085 unique
  URLs and 3,144 occurrences before the repairs, and 1,084 unique URLs after them
  (one malformed URL merged into an existing resolved URL). Query strings and
  fragments are part of the URL; the request drops only the fragment.
- **Requests.** `fetch_links.py` made exactly one HTTP GET per unique URL (GET,
  not HEAD, because many servers reject HEAD), with a browser User-Agent, a
  12-second timeout, 12 worker threads and at most a 0.15-second gap between
  requests to the same host. It followed redirects and recorded every hop
  (301/302/303/307/308), the final status, final URL and content type. It read
  the first 8 KB of each error body to find a bot-check marker and title. The
  run took 115.7 s (`.verify/sweep/fetch.log`); the retrieval date is
  2026-12-21. Results are in `.verify/sweep/links-results.json`.
- **Classification.** 2xx answers are `resolves`; 401, 403 and 429 are
  `blocked` (login wall, bot check or rate limit); any other HTTP status and a
  redirect loop are `broken`; timeouts, TLS failures and dropped connections are
  network `error`. One extra case was moved from `resolves` to `broken`:
  `https://globalreporting.org/pdf.ashx?id=12512` answers 302 and lands on
  `https://globalreporting.org/500.html` with HTTP 200, the site's error page.
  A blocked request is never recorded as broken.
- **Login walls and bot checks.** Yes, some requests were blocked. Of the 117
  blocked URLs, 108 answered HTTP 403 and 9 answered HTTP 429. The 403 bodies
  carried these markers: `just a moment` (Cloudflare challenge) 63, `access denied` 34, `forbidden` 2, `incapsula incident` 1 and no marker 8. All 9 HTTP 429 answers were `Too Many Requests` from `web.archive.org`. No URL
  answered HTTP 401. These 117 remain in the repository unchanged.
- **Own-site link repairs.** `verify_own_links.py` opened the 35 deployed pages
  that contain the 86 occurrences with HTTP GET (browser User-Agent, 20-second
  timeout) and requested each of the 31 candidate replacement URLs. Candidate
  page URLs are the deployed pages themselves, so no URL was requested twice.
  It recorded the link as written, its element and line, and the candidate's
  status code, final URL and retrieval date in
  `.verify/sweep/own-links-results.json`. All 31 candidates answered HTTP 200
  on 2026-12-21; the first request to `docs/substitutions.html` answered 503
  during a Pages deployment and one re-check answered 200. The repair touched
  no blocked link, no external broken link and no page citation.
- **Page-citation scope.** `sweep_citations.py` read all 29 Markdown files under
  `corpus/` and found every page token (`p. N`, `pp. N-M`, `pp. N, M`, with
  numeric or roman numerals) attached to a bibliography key: inside bracketed
  citations, in table locator cells, in bibliography notes under `### KEY`, and
  in prose notes. It found 449 page-citation checks in 26 corpus files covering 67 keys: bracket 298, bibliography-note 59, prose-note 15, table-cell 58, table-cell-section 19. A page token already recorded in a table cell is not recorded a second time by the loose-token pass.
  148 of the 449 rows were checked against a PDF that provides page
  labels; 12 rows had only a text extract held.
- **Held files.** For each key the script looked under `.verify/` in this order:
  a PDF (including `.bin`) whose SHA-256 equals the source card's `sha256`; a
  `.txt` extract under `.verify/text/` or `.verify/sources/` whose stem matches
  the key, the card `id`, or a recorded card-id alias; a PDF under
  `.verify/sources/` or `.verify/text/` with that stem; recorded key aliases and
  extra held paths where the file stem differs from the key. This resolves every
  one of the 67 keys to at least one held file (0 `no held file`). Two cases
  differ from their card: `ITU-SUP57` is checked against the held 77-page
  `.verify/sources/itu-sup57.pdf` (the card's 60-page file with a different
  SHA-256 is not held), and `IFRS-S2` is checked against the held standard
  `.verify/lotto10/ifrs-test.bin` (46 pages, page labels 48 then 1-45) and the
  June 2025 guidance `.verify/sources/ifrs-transition.pdf` (66 pages).
- **Range rule.** For a PDF with page labels, the limit is the highest numeric
  page label (for example BT-AR-2025: 234 pages, last label 229; CORDELLA-2021:
  17 pages, labels 448-464; BT-AR-2026: 222 pages, spread labels 2-3 to 228).
  Without labels the limit is the PDF page count. A text-only extract uses the
  total in its header (`not all N`, `(N pages)`), contiguous page markers 1..N,
  or the card `pages` field. A citation is out of range when a page is 0, a
  range is reversed, or its end is above the limit. Result: 449 in range, 0 out of range, 0 page 0.

## Fixes applied

- **URL refreshes: 44 URLs, 151 occurrences in 55 source and corpus files.**
  Each URL's first response was 301 or 308 and its redirect chain ended at 200
  or 202. Every occurrence in `sources/` and `corpus/` was replaced with the
  exact final URL; a URL that was only a string prefix of a longer URL was left
  alone. The two QTS URLs redirected to `http://q.com/...`; the `https://q.com/...`
  forms were requested and answered 200 (HTML for the page, PDF for the PDF), and
  the source-card contract requires https, so the https forms were written.
  Refreshed URLs:

  - `https://epa.gov/system/files/documents/2025-01/egrid2023_technical_guide.pdf` → `https://www.epa.gov/system/files/documents/2025-01/egrid2023_technical_guide.pdf` (first hop 301, 4 occurrence(s))
  - `https://equinix.com/content/dam/eqxcorp/en_us/documents/about/sustainability/2026_equinix_cdp_corporate_questionaire.pdf` → `https://www.equinix.com/content/dam/eqxcorp/en_us/documents/about/sustainability/2026_equinix_cdp_corporate_questionaire.pdf` (first hop 301, 4 occurrence(s))
  - `https://ghgprotocol.org/scope-3-technical-calculation-guidance` → `https://ghgprotocol.org/scope-3-calculation-guidance-2` (first hop 301, 4 occurrence(s))
  - `https://gsma.com/solutions-and-impact/connectivity-for-good/external-affairs/climate-action/climate-action-toolkit/wp-content/uploads/2023/12/Setting-Climate-Targets-2023.pdf` → `https://www.gsma.com/solutions-and-impact/connectivity-for-good/external-affairs/climate-action/climate-action-toolkit/wp-content/uploads/2023/12/Setting-Climate-Targets-2023.pdf` (first hop 301, 4 occurrence(s))
  - `https://gsmaintelligence.com/research/research-file-download?reportId=78352&assetId=78356` → `https://www.gsmaintelligence.com/research/research-file-download?reportId=78352&assetId=78356` (first hop 308, 1 occurrence(s))
  - `https://itu.int/dms_pub/itu-d/opb/gen/D-GEN-E_WASTE.01-2024-PDF-E.pdf` → `https://www.itu.int/dms_pub/itu-d/opb/gen/D-GEN-E_WASTE.01-2024-PDF-E.pdf` (first hop 301, 4 occurrence(s))
  - `https://qtsdatacenters.com/sustainability-reports` → `https://q.com/sustainability-reports/` (first hop 301, 3 occurrence(s))
  - `https://qtsdatacenters.com/wp-content/uploads/2026/08/2025-QTS-Sustainability-Report.pdf` → `https://q.com/wp-content/uploads/2026/08/2025-QTS-Sustainability-Report.pdf` (first hop 301, 3 occurrence(s))
  - `https://sciencebasedtargets.org/sectors/financial-institutions` → `https://sciencebasedtargets.org/financial-institutions` (first hop 301, 3 occurrence(s))
  - `https://telenor.com/wp-content/uploads/2020/12/Telenor-CDP-Programme-Response-Climate-Change-2020.pdf` → `https://www.telenor.com/wp-content/uploads/2020/12/Telenor-CDP-Programme-Response-Climate-Change-2020.pdf` (first hop 301, 4 occurrence(s))
  - `https://vantage-dc.com/resources/reports-and-brochures` → `https://vantage-dc.com/resources/reports-and-brochures/` (first hop 301, 3 occurrence(s))
  - `https://www.cdp.net/en/guidance/guidance-for-companies` → `https://www.cdp.net/en/disclose/question-bank` (first hop 301, 9 occurrence(s))
  - `https://www.crowncastle.com/sustainability` → `https://www.crowncastle.com/sustainability/` (first hop 301, 1 occurrence(s))
  - `https://www.dell.com/en-us/lp/dt/reports-and-resources` → `https://www.dell.com/en-us/learn/corporate-impact/lp/reports-and-resources` (first hop 301, 3 occurrence(s))
  - `https://www.fairphone.com/wp-content/uploads/2026/05/TheFairphoneGen6_LCA_Report.pdf` → `https://www.fairphone.com/resources/pdf/TheFairphoneGen6_LCA_Report.pdf` (first hop 301, 4 occurrence(s))
  - `https://www.gruppotim.it` → `https://www.gruppotim.it/en.html` (first hop 301, 1 occurrence(s))
  - `https://www.gsma.com/solutions-and-impact/connectivity-for-good/external-affairs/climate-action/mobile-net-zero-2024` → `https://www.gsma.com/solutions-and-impact/connectivity-for-good/external-affairs/climate-action/mobile-net-zero-2024/` (first hop 301, 4 occurrence(s))
  - `https://www.gsma.com/solutions-and-impact/connectivity-for-good/external-affairs/esg-metrics-for-mobile` → `https://www.gsma.com/solutions-and-impact/connectivity-for-good/external-affairs/esg-metrics-for-mobile/` (first hop 301, 3 occurrence(s))
  - `https://www.gsma.com/solutions-and-impact/connectivity-for-good/external-affairs/gsma_resources/mobile-net-zero-2026` → `https://view.gsma.com/mobile-net-zero-2026/p/1` (first hop 301, 4 occurrence(s))
  - `https://www.gsma.com/solutions-and-impact/connectivity-for-good/external-affairs/gsma_resources/scope-3-guidance` → `https://www.gsma.com/solutions-and-impact/connectivity-for-good/external-affairs/gsma_resources/scope-3-guidance/` (first hop 301, 3 occurrence(s))
  - `https://www.gsma.com/solutions-and-impact/connectivity-for-good/external-affairs/gsma_resources/water-impacts-of-the-telecommunications-sector` → `https://www.gsma.com/solutions-and-impact/connectivity-for-good/external-affairs/gsma_resources/water-impacts-of-the-telecommunications-sector/` (first hop 301, 3 occurrence(s))
  - `https://www.gsma.com/solutions-and-impact/connectivity-for-good/external-affairs/reuse-refurbish-recycle` → `https://www.gsma.com/solutions-and-impact/connectivity-for-good/external-affairs/reuse-refurbish-recycle/` (first hop 301, 4 occurrence(s))
  - `https://www.gsma.com/solutions-and-impact/connectivity-for-good/mobile-economy` → `https://www.gsma.com/solutions-and-impact/connectivity-for-good/mobile-economy/` (first hop 301, 3 occurrence(s))
  - `https://www.ibm.com/impact/reports-and-policies` → `https://www.ibm.com/responsibility/data-and-policies` (first hop 301, 3 occurrence(s))
  - `https://www.ifrs.org/projects/completed-projects/2023/general-sustainability-related-disclosures` → `https://www.ifrs.org/projects/completed-projects/2023/general-sustainability-related-disclosures/` (first hop 301, 1 occurrence(s))
  - `https://www.ifrs.org/sustainability/knowledge-hub/transition-plan-taskforce-resources` → `https://www.ifrs.org/sustainability/knowledge-hub/transition-plan-taskforce-resources/` (first hop 301, 23 occurrence(s))
  - `https://www.itu.int/hub/publication/d-ind-ict_mdd-2026-2` → `https://www.itu.int/hub/publication/d-ind-ict_mdd-2026-2/` (first hop 301, 1 occurrence(s))
  - `https://www.kddi.com/extlib/files/english/corporate/ir/ir-library/sustainability-integrated-report/pdf/kddi_sir2025_e_yme7th.pdf` → `https://www.kddi.com/content/dam/kddi-com/extlib/files/english/corporate/ir/ir-library/sustainability-integrated-report/pdf/kddi_sir2025_e_yme7th.pdf` (first hop 301, 3 occurrence(s))
  - `https://www.lg.com/global/sustainability/policies-reports` → `https://www.lg.com/global/sustainability/policies-reports/` (first hop 301, 3 occurrence(s))
  - `https://www.microsoft.com/en-us/corporate-responsibility/topics/sustainability/report` → `https://www.microsoft.com/en-us/corporate-responsibility/topics/sustainability/report/` (first hop 301, 3 occurrence(s))
  - `https://www.mtn.com/sustainability/` → `https://www.mtn.com/sustainability-home/` (first hop 301, 2 occurrence(s))
  - `https://www.nokia.com/about-us/sustainability/decarbonization-circular-transition/circularity-and-geodiversity` → `https://www.nokia.com/about-us/sustainability/decarbonization-circular-transition/circularity-and-geodiversity/` (first hop 308, 3 occurrence(s))
  - `https://www.nokia.com/about-us/sustainability/sustainability-downloads` → `https://www.nokia.com/about-us/sustainability/sustainability-downloads/` (first hop 308, 3 occurrence(s))
  - `https://www.oracle.com/social-impact/practices` → `https://www.oracle.com/social-impact/practices/` (first hop 301, 3 occurrence(s))
  - `https://www.orange.com` → `https://www.orange.com/en` (first hop 301, 1 occurrence(s))
  - `https://www.overons.kpn/en/kpn-in-the-netherlands/sustainability/vision-on-sustainability-1` → `https://www.kpn.com:443/overons/en/kpn-in-the-netherlands/sustainability/vision-on-sustainability-1` (first hop 301, 1 occurrence(s))
  - `https://www.rittal.com/imf/none/20_2811/8006000_PCF_declaration_EN` → `https://www.rittal.com/imf3/none/20_2811/8006000_PCF_declaration_EN/` (first hop 301, 4 occurrence(s))
  - `https://www.samsung.com/global/sustainability/digital-library/sustainability-report` → `https://www.samsung.com/global/sustainability/digital-library/sustainability-report/` (first hop 301, 3 occurrence(s))
  - `https://www.siemens.com/global/en/company/sustainability/reports-figures.html` → `https://www.siemens.com/en-us/company/sustainability/reports-figures/` (first hop 301, 3 occurrence(s))
  - `https://www.swisscom.ch/report2025` → `https://www.swisscom.ch/report2025/` (first hop 301, 1 occurrence(s))
  - `https://www.telefonica.com/en/communication-room/reports/cdp-climate-change-telefonica-responses` → `https://www.telefonica.com/en/communication-room/reports/cdp-climate-change-telefonica-responses/` (first hop 301, 3 occurrence(s))
  - `https://www.telefonica.com/en/communication-room/reports/climate-action-plan` → `https://www.telefonica.com/en/communication-room/reports/climate-action-plan/` (first hop 301, 3 occurrence(s))
  - `https://www.telstra.com.au/about-us/community-environment` → `https://www.telstra.com.au/aboutus` (first hop 301, 2 occurrence(s))
  - `https://www.vertiv.com/en-us/about/one-vertiv-one-world` → `https://www.vertiv.com/en-us/about/one-vertiv-one-world/` (first hop 301, 3 occurrence(s))

- **Permanent redirects left unchanged: 2.** The two Frontier URLs
  (`https://newsroom.frontier.com/sustainability` and the 2023 PDF address) answer
  301 to `https://www.verizon.com/about/news`, the generic Verizon news index, not
  to a new location of the report. The Frontier card already records that 301 and
  the archived PDF it was read from, and its labels ('now redirects to Verizon')
  apply to the original URLs, so replacing them would falsify the note.
- **Page citations corrected: 3**, each in `corpus/reference/verification.md`, each
  in range but shown by the held PDF to name the wrong page:
  - `corpus/reference/verification.md`: `IFRS-S2, para. 14(a)(ii)-(v), p. 11` → `IFRS-S2, para. 14(a)(ii)-(v), p. 9`. IFRS-S2 held PDF (.verify/lotto10/ifrs-test.bin, SHA-256 a9b07bef...): paragraphs 14(a)(ii)-(v) print on page label 9 (14(a)(iv) 'any climate-related transition plan the entity has, including information about key assumptions...')
  - `corpus/reference/verification.md`: `IFRS-S2, para. 14(a)(iv), p. 11` → `IFRS-S2, para. 14(a)(iv), p. 9`. IFRS-S2 held PDF (.verify/lotto10/ifrs-test.bin): paragraph 14(a)(iv) prints on page label 9
  - `corpus/reference/verification.md`: `IEA-KEY-AI-2026, Executive summary, p. 10` → `IEA-KEY-AI-2026, Executive summary, p. 9`. IEA-KEY-AI-2026 held PDF (.verify/sources/iea-key-ai-2026.pdf): page 9 (PDF page 9) prints 'consumption from AI-focused data centres grew even faster, surging 50% in 2025'
- **Derived files regenerated** for the changed URLs and pages:
  `sources/index.json`, `docs/sources/index.json`, `docs/sources.html`,
  `dist/corpus.jsonl`, `dist/corpus.md`, `dist/manifest.json`, `dist/routing.json`,
  `dist/bibliography.json`, `dist/corrections.json`, `dist/tables.csv`,
  `dist/tables.json`, `dist/tables.sha256`, the current snapshot
  `docs/dist/v0.6/*` with its `checksums.sha256`, `docs/llms-full.txt`,
  `docs/bibliography.html`, `docs/glossary.html`, `docs/how-to-verify.html`,
  `docs/rows.html`, the 18 number pages, `docs/numbers-coverage.html`,
  `docs/substitutions.html`, and this report's row in `docs/reports/INDEX.md`.
  Versioned snapshots `docs/dist/v0.2` to `docs/dist/v0.5` and dated audit
  reports were not rewritten; they keep the URLs their records cite.

## Left unfixed

- **117 blocked URLs** (108 HTTP 403, 9 HTTP 429): bot checks, login
  walls and rate limits. Left unchanged as instructed and recorded as blocked in
  Table 2, not as broken.
- **23 broken URLs.** 11 HTTP 404, 10 HTTP 302 redirect loops at
  `www.bt.com`, 1 HTTP 400 at `informeanualintegrado.cellnex.com`, and 1 HTTP 200
  error page at `https://globalreporting.org/500.html` (reached from
  `https://globalreporting.org/pdf.ashx?id=12512`), all external. The 30 site-path
  404s and the one malformed GitHub URL were repaired (see Repairs). Four
  permanent first-hop redirects end at a failure and were not refreshed: `evs.ee`
  and `hpe.com` end at 403, and `www.heliostowers.com/investors/reports-and-presentations`
  and `www.telefonica.com/aenor-report-2025` end at 404.
- **6 network errors:** two HP certificate-verification failures
  (`h20195.www2.hp.com`), two dropped connections at `itpn.global`, one dropped
  connection at `revisionelegale.rgs.mef.gov.it`, and one 12-second timeout at
  `www.ebi.ac.uk`. The URL is left unchanged.
- **Non-permanent redirects** (302, 303, 307) were not refreshed, because only a
  permanent redirect settles a new location; the resolving ones keep their
  original URL and show the final URL in Table 1.
- **No out-of-range page citation was found**, so Table 3 has 0 rows; the three
  page corrections above were in-range citations that prior audits had flagged as
  wrong pages and left in the register. This sweep checks page range, not whether
  every page prints the passage; other in-range page-content corrections that
  earlier citation audits recorded in the register (for example SBTI-CNZS-V2 rows)
  are outside this sweep and remain open.

Machine-readable data: [link-and-citation-sweep.json](link-and-citation-sweep.json).
