#!/usr/bin/env python3
"""Build and guard the read-only source-freshness register.

For every source identity that carries a published number (a bibliography key,
a card-only key, or a keyless ledger card), the register lists the document
type, the stated publication date or fiscal period, the age in months against
the fixed reference date, and the number of downstream values that rest on it.
It writes only the two report files; no source, corpus or ledger file is read
for writing, and no figure, key or citation is changed.

Usage:
    python3 tools/check_source_freshness.py           # write the report pair
    python3 tools/check_source_freshness.py --check   # fail if they are stale
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_numbers_inventory as bni  # noqa: E402
import check_source_coverage as csc  # noqa: E402
import lint_citations as lc  # noqa: E402

BASE_SHA = "c0404159d2a3e38953c1990e2fd1a8f7f5442245"
REFERENCE_DATE = "2026-12-22"
CUTOFF_DATE = "2025-06-22"
REPORT_MD = ROOT / "docs/reports/source-freshness.md"
REPORT_JSON = ROOT / "docs/reports/source-freshness.json"
FRONT_RE = re.compile(r"\A---\r?\n(.*?)\r?\n---\r?\n", re.S)
URL_RE = re.compile(r"<https?://[^>]+>|\(https?://[^)]+\)|https?://\S+")
BIB_ENTRY_RE = re.compile(r"^### ([A-Za-z0-9-]+)\s*$\n(.*?)(?=^### |\Z)", re.M | re.S)
MONTHS = (
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December",
)
AGE_DIVISOR = 30.4375

# Document type labels.  The keys are entry ids: a citation key, or
# "card:<card-id>" for a ledger card that has no corpus key.
DOCUMENT_TYPES = {
    "DESNZ-2026": "Conversion factors and methodology",
    "ESRS-2026-1563": "Regulation",
    "GHGP-S3": "Standard",
    "CELLNEX-2025": "Integrated annual report",
    "EQUINIX-2025": "Sustainability data summary",
    "ORANGE-URD-2025": "Universal registration document",
    "ATT-2025": "Sustainability update",
    "GSMA-MNZ-2026": "Sector report",
    "TMOBILE-2025": "Sustainability data tables",
    "BT-AR-2025": "Annual report",
    "DT-AR-2025": "Annual report",
    "VODAFONE-AR-2025": "Annual report",
    "TELEFONICA-AR-2025": "Annual report",
    "VERIZON-2025": "Assurance report",
    "TIM-AR-2025": "Annual report",
    "GHGP-S2": "Guidance",
    "VERIZON-2024": "Responsible business update",
    "EQUINIX-REPORT-2025": "Sustainability report",
    "CELLNEX-2024": "Integrated annual report",
    "ITU-SUP57": "Technical supplement",
    "TIM-SR-2023": "Sustainability report",
    "SBTI-CNZS-V2": "Standard and change note",
    "TELEFONICA-AR-2023": "Annual report",
    "BT-CDP-2025": "CDP questionnaire",
    "GHGP-S3-P1-2026": "Draft progress update",
    "IEA-ENERGY-AI": "Sector report",
    "CSRD-2026-470": "Regulation",
    "DT-AR-2024": "Annual report",
    "AMERICAN-TOWER-2025": "Sustainability report and data supplement",
    "GHGP-CORP": "Standard",
    "IHS-2025": "Sustainability report",
    "SBTI-CNZ-V2-CLAR-2026": "Consultation announcement",
    "GHGP-CS-P1-2025": "Draft progress update",
    "TIM-CTP-2026": "Climate transition plan",
    "TMOBILE-CRR-2025": "Sustainability report",
    "VERIZON-EMISSIONS": "Emissions reporting web page",
    "BT-AR-2026": "Annual report",
    "GSMA-MNZ-2025": "Sector report",
    "IFRS-S2": "Standard",
    "TELEFONICA-AENOR-2025": "Verification statement",
    "ATT-GHG-2025": "Methodology",
    "BT-ESG-2025": "ESG addendum",
    "CORDELLA-2021": "Journal article",
    "GHGP-ICT": "Sector guidance",
    "GHGP-ISO-2026": "Announcement",
    "IEA-KEY-AI-2026": "Sector report",
    "ITU-SUP64": "Technical supplement",
    "TPT": "Disclosure framework",
    "card:gsmai-going-green-4e-2025": "Benchmark report",
    "ECO-RATING": "Methodology and statistics",
    "ESRS-VC-2026-1560": "Regulation",
    "EU-DC-2024": "Regulation",
    "EU-DC-RATING-2026": "Regulation",
    "EU-ACCT-2013-34-2026": "Directive",
    "GHGP-FAQ": "FAQ guidance",
    "GHGP-PRODUCT": "Standard",
    "GHGP-S3-GUIDE": "Technical guidance",
    "ISO-IEC-30134-2": "Standard",
    "NGMN-ESR": "Industry guidance",
    "PCAF": "Standard",
    "SBTI-CNZS": "Standard",
    "TIM-AR-2024": "Annual report",
    "VODAFONE-ESG-2025": "ESG addendum",
    "card:telefonica-cdp-climate-response-2026": "CDP questionnaire",
    "card:telekom-climate-transition-plan-2025": "Climate transition plan chapter",
    "ADEME-ARCEP": "Government study",
    "BIESER-2024": "Journal article",
    "BT-CRP-2025": "Carbon reduction plan",
    "BT-METHOD-2025": "Methodology",
    "BT-SCOPE3-2025": "Methodology",
    "CHUNGHWA-2025": "Sustainability report",
    "CKH-GHG": "Reporting criteria",
    "CONNECT-EUROPE-2026": "Sector report",
    "CSRD-2022-2464": "Regulation",
    "DT-CR-2025": "Sustainability report",
    "ERICSSON-RAN": "Industry report",
    "ESRS-2023-2772": "Regulation",
    "GHGP-ISB-2026-25": "Meeting summary",
    "GHGP-S2-OUTCOMES-2026": "Workshop outcomes",
    "GHGP-S3-ISO-2026": "Meeting presentation",
    "GSMA-CIRC": "Sector guidance",
    "GSMA-MNZ-2024": "Sector report",
    "GSMAI-EE": "Benchmark report",
    "ITU-EWASTE-2025": "Policy report",
    "ITU-L1024": "Recommendation",
    "ITU-L1410": "Recommendation",
    "ITU-L1420": "Recommendation",
    "ITU-L1470": "Recommendation",
    "ITU-L1480": "Recommendation",
    "JRC-2020": "Guidance report",
    "KDDI-2025": "Integrated annual report",
    "OECD-NETWORKS": "Sector report",
    "SBTI-ICT": "Guidance",
    "TELE2-2025": "Annual and sustainability report",
    "TELENOR-2025": "Annual report",
    "TELIA-AR-2025": "Annual report",
    "UNCTAD-DER-2024": "Sector report",
    "card:telekom-cdp-climate-response-2025": "CDP questionnaire",
    "card:vodafone-cdp-climate-response-2025": "CDP questionnaire",
}

# Publication anchors where a day, month or fiscal period end is stated.
# entry id -> (ISO date, precision, evidence note)
ANCHOR_OVERRIDES = {
    "DESNZ-2026": ("2026-06-11", "day", "published 11 June 2026; updated 31 July 2026"),
    "ESRS-2026-1563": ("2026-09-21", "day", "OJ L, 2026/1563, 21.9.2026; regulation dated 3 July 2026"),
    "GHGP-S3": ("2011-09-15", "month_midpoint", "September 2011 edition"),
    "ORANGE-URD-2025": ("2026-04-02", "day", "filed 2 April 2026"),
    "ATT-2025": ("2026-07-15", "month_midpoint", "July 2026 edition"),
    "GSMA-MNZ-2026": ("2026-07-15", "month_midpoint", "sixth annual assessment, July 2026"),
    "BT-AR-2025": ("2025-06-09", "day", "published 9 June 2025"),
    "VODAFONE-AR-2025": ("2025-03-31", "fiscal_period_end",
                          "fiscal year ended 31 March 2025; publication year 2025 only"),
    "VERIZON-2025": ("2026-06-23", "day", "review report dated 23 June 2026"),
    "TIM-AR-2025": ("2026-03-11", "day", "approved 11 March 2026"),
    "GHGP-S2": ("2015-01-15", "month_midpoint", "January 2015 edition"),
    "ITU-SUP57": ("2023-06-15", "month_midpoint", "approved June 2023"),
    "TIM-SR-2023": ("2024-03-26", "day", "published 26 March 2024"),
    "SBTI-CNZS-V2": ("2026-06-11", "day", "version history dated 11 June 2026"),
    "BT-CDP-2025": ("2025-09-05", "day", "export dated 5 September 2025"),
    "GHGP-S3-P1-2026": ("2026-03-15", "month_midpoint", "March 2026 progress update"),
    "IEA-ENERGY-AI": ("2025-04-10", "day", "10 April 2025"),
    "CSRD-2026-470": ("2026-02-26", "day", "OJ L, 2026/470, 26.2.2026; directive dated 24 February 2026"),
    "DT-AR-2024": ("2024-12-31", "fiscal_period_end",
                   "financial year ended 31 December 2024; publication year 2025 only"),
    "AMERICAN-TOWER-2025": ("2025-12-31", "fiscal_period_end",
                            "fiscal year ended 31 December 2025; publication year 2025 only"),
    "GHGP-CORP": ("2004-03-15", "month_midpoint", "revised edition, March 2004"),
    "IHS-2025": ("2026-05-15", "month_midpoint", "card says published May 2026; bibliography says 2025"),
    "SBTI-CNZ-V2-CLAR-2026": ("2026-12-10", "day", "blog post dated 10 December 2026"),
    "GHGP-CS-P1-2025": ("2025-12-15", "month_midpoint", "December 2025 draft progress update"),
    "TIM-CTP-2026": ("2026-07-15", "month_midpoint", "July 2026 edition"),
    "BT-AR-2026": ("2026-06-04", "day", "published 4 June 2026"),
    "GSMA-MNZ-2025": ("2025-06-15", "month_midpoint", "fifth annual assessment, June 2025"),
    "IFRS-S2": ("2023-06-15", "month_midpoint", "standard dated June 2023"),
    "TELEFONICA-AENOR-2025": ("2026-03-04", "day", "verification statement dated 4 March 2026"),
    "BT-ESG-2025": ("2025-06-05", "day", "published 5 June 2025"),
    "GHGP-ICT": ("2017-07-15", "month_midpoint", "July 2017 edition"),
    "GHGP-ISO-2026": ("2026-07-29", "day", "announcement dated 29 July 2026"),
    "IEA-KEY-AI-2026": ("2026-04-16", "day", "16 April 2026"),
    "ITU-SUP64": ("2026-06-15", "month_midpoint", "June 2026 supplement"),
    "TPT": ("2023-10-15", "month_midpoint", "October 2023 disclosure framework"),
    "card:gsmai-going-green-4e-2025": ("2025-03-15", "month_midpoint", "fourth edition, March 2025"),
    "ECO-RATING": ("2025-11-20", "day", "statistics report V2 dated 20 November 2025"),
    "ESRS-VC-2026-1560": ("2026-09-21", "day",
                          "OJ L, 2026/1560, 21.9.2026; regulation dated 3 July 2026"),
    "EU-DC-2024": ("2024-03-14", "day", "OJ publication date 14 March 2024"),
    "EU-DC-RATING-2026": ("2026-09-21", "day",
                          "adopted 21 September 2026; not yet published in OJ"),
    "EU-ACCT-2013-34-2026": ("2026-03-18", "day",
                              "consolidated text of 18 March 2026; directive dated 26 June 2013"),
    "GHGP-FAQ": ("2022-06-15", "month_midpoint", "June 2022 edition"),
    "GHGP-PRODUCT": ("2011-09-15", "month_midpoint", "September 2011 edition"),
    "NGMN-ESR": ("2025-05-20", "day", "version 1.0, 20 May 2025"),
    "PCAF": ("2025-12-15", "month_midpoint", "third edition dated December 2025 on its cover"),
    "SBTI-CNZS": ("2026-11-15", "month_midpoint", "version 1.3.2, November 2026"),
    "TIM-AR-2024": ("2025-03-05", "day", "approved 5 March 2025"),
    "VODAFONE-ESG-2025": ("2025-06-03", "day", "published 3 June 2025"),
    "ADEME-ARCEP": ("2025-01-15", "month_midpoint", "January 2025 update"),
    "BT-CRP-2025": ("2025-06-15", "month_midpoint", "June 2025"),
    "BT-METHOD-2025": ("2025-05-23", "day", "published 23 May 2025"),
    "BT-SCOPE3-2025": ("2025-06-15", "month_midpoint", "June 2025"),
    "CONNECT-EUROPE-2026": ("2026-02-15", "month_midpoint", "February 2026"),
    "CSRD-2022-2464": ("2022-12-16", "day", "OJ L 322, 16.12.2022; directive dated 14 December 2022"),
    "ERICSSON-RAN": ("2026-06-15", "month_midpoint", "June 2026"),
    "ESRS-2023-2772": ("2023-12-22", "day", "OJ L, 2023/2772, 22.12.2023; regulation dated 31 July 2023"),
    "GHGP-ISB-2026-25": ("2026-12-17", "day", "published 17 December 2026 (meeting 18 November 2026)"),
    "GHGP-S2-OUTCOMES-2026": ("2026-11-10", "day", "10 November 2026"),
    "GHGP-S3-ISO-2026": ("2026-10-08", "day", "8 October 2026"),
    "GSMA-CIRC": ("2025-03-14", "day", "last updated 14 March 2025"),
    "GSMAI-EE": ("2023-02-15", "month_midpoint", "second edition, February 2023"),
    "ITU-L1024": ("2021-01-15", "month_midpoint", "ITU-T L.1024 (01/2021)"),
    "ITU-L1410": ("2024-11-15", "month_midpoint", "approved November 2024"),
    "ITU-L1420": ("2012-02-15", "month_midpoint", "approved February 2012"),
    "ITU-L1470": ("2020-01-15", "month_midpoint", "ITU-T L.1470 (01/2020)"),
    "ITU-L1480": ("2022-12-15", "month_midpoint", "December 2022; revised July 2025"),
    "OECD-NETWORKS": ("2025-02-28", "day", "28 February 2025"),
    "card:telekom-cdp-climate-response-2025": ("2026-03-27", "day", "export dated 27 March 2026"),
    "card:vodafone-cdp-climate-response-2025": ("2025-12-14", "day", "export dated 14 December 2025"),
}

# Non-report stated-period wording where the date has an edition or update note.
PERIOD_TEXT_OVERRIDES = {
    "DESNZ-2026": "Published 11 June 2026; updated 31 July 2026",
    "GHGP-S3": "September 2011 (first edition)",
    "GHGP-S2": "January 2015 (2015 edition)",
    "GHGP-CORP": "March 2004 (revised edition)",
    "GHGP-S3-GUIDE": "2013 edition",
    "GHGP-ISO-2026": "29 July 2026 (announcement with Standard Development Plan v2.0)",
    "GHGP-ISB-2026-25": "Meeting 18 November 2026; published 17 December 2026",
    "SBTI-CNZS": "Version 1.3.2, November 2026",
    "SBTI-CNZS-V2": "Version history dated 11 June 2026; main changes document released 11 June 2026",
    "IFRS-S2": "Standard June 2023; transition guidance June 2025; card year 2026",
    "ITU-SUP57": "Approved June 2023 (L Suppl. 57, 06/2023)",
    "ITU-SUP64": "June 2026 (L Suppl. 64, 06/2026)",
    "ITU-L1410": "Approved November 2024 (ITU-T L.1410 11/2024)",
    "ITU-L1420": "Approved February 2012 (ITU-T L.1420 02/2012)",
    "ITU-L1470": "January 2020 (ITU-T L.1470 01/2020)",
    "ITU-L1024": "January 2021 (ITU-T L.1024 01/2021)",
    "ITU-L1480": "December 2022; revised July 2025 (card year 2025)",
    "ITU-EWASTE-2025": "Second edition, 2025 (year only)",
    "ECO-RATING": "Statistics report V2 dated 20 November 2025; companion methodology card Release 05 published 20 December 2023 (updated 2024)",
    "ADEME-ARCEP": "January 2025 update; companion earlier 2023 card",
    "TPT": "October 2023 disclosure framework; sector guidance April 2024",
    "PCAF": "Third edition, December 2025 (posted January 2026)",
    "CSRD-2022-2464": "Directive of 14 December 2022; OJ 16 December 2022",
    "ESRS-2023-2772": "Regulation of 31 July 2023; OJ 22 December 2023",
    "CSRD-2026-470": "Directive of 24 February 2026; OJ 26 February 2026",
    "ESRS-2026-1563": "Regulation of 3 July 2026; OJ 21 September 2026",
    "ESRS-VC-2026-1560": "Regulation of 3 July 2026; OJ 21 September 2026",
    "EU-DC-2024": "OJ publication 14 March 2024",
    "EU-DC-RATING-2026": "Adopted 21 September 2026; not yet published in OJ",
    "EU-ACCT-2013-34-2026": "Consolidated text of 18 March 2026 (directive of 26 June 2013)",
}

# Fiscal-report metadata.  Each entry gives the stated period, the reference
# year(s) of its principal figures, the document year, and an explicit period
# defect when the source text has one.  Every other entry is a non-fiscal
# standard, guidance, study or similar document and is not tested for a fiscal
# period.
REPORT_PERIODS = {
    "BT-AR-2025": {
        "period": "Fiscal year ended 31 March 2025; published 9 June 2025",
        "reference_years": [2025], "document_year": 2025,
    },
    "VODAFONE-AR-2025": {
        "period": "Fiscal year ended 31 March 2025; published 2025 (year only)",
        "reference_years": [2025], "document_year": 2025,
    },
    "BT-ESG-2025": {
        "period": "Period 1 April 2024 to 31 March 2025; published 5 June 2025",
        "reference_years": [2025], "document_year": 2025,
    },
    "BT-CRP-2025": {
        "period": "Fiscal year ended 31 March 2025; published June 2025",
        "reference_years": [2025], "document_year": 2025,
    },
    "BT-CDP-2025": {
        "period": "Reporting year ended 30 March 2025; CDP 2025 cycle; export dated 5 September 2025",
        "reference_years": [2025], "document_year": 2025,
    },
    "DT-AR-2024": {
        "period": "Financial year ended 31 December 2024; published 2025 (year only)",
        "reference_years": [2024], "document_year": 2025,
    },
    "DT-AR-2025": {
        "period": "Financial year 2025 (no end date stated); published 2026 (year only)",
        "reference_years": [2025], "document_year": 2026,
        "period_issue": "fiscal year label 'financial year 2025' gives no end date or calendar-year basis",
    },
    "DT-CR-2025": {
        "period": "2025 report (no fiscal period stated); published 2025 (year only)",
        "reference_years": [2025], "document_year": 2025,
        "period_issue": "no fiscal end date or calendar-year basis stated",
    },
    "TELEFONICA-AR-2023": {
        "period": "2023 report (no fiscal end date or calendar basis stated); published 2024 (year only)",
        "reference_years": [2023], "document_year": 2024,
        "period_issue": "no fiscal end date or calendar-year basis stated",
    },
    "TELEFONICA-AR-2025": {
        "period": "2025 report (no fiscal end date or calendar basis stated); published 2026 (year only)",
        "reference_years": [2025], "document_year": 2026,
        "period_issue": "no fiscal end date or calendar-year basis stated",
    },
    "TELEFONICA-AENOR-2025": {
        "period": "Verification of 2025 GHG inventory (no period end stated); statement dated 4 March 2026",
        "reference_years": [2025], "document_year": 2026,
        "period_issue": "verification statement names a 2025 inventory without a fiscal end date or calendar basis",
    },
    "ORANGE-URD-2025": {
        "period": "2025 registration document (no period end stated); filed 2 April 2026",
        "reference_years": [2025], "document_year": 2026,
        "period_issue": "no fiscal end date or calendar-year basis stated",
    },
    "TIM-SR-2023": {
        "period": "2023 report (no fiscal end date or calendar basis stated); published 26 March 2024",
        "reference_years": [2023], "document_year": 2024,
        "period_issue": "no fiscal end date or calendar-year basis stated",
    },
    "TIM-AR-2024": {
        "period": "2024 report (no fiscal end date or calendar basis stated); approved 5 March 2025; published 2025",
        "reference_years": [2024], "document_year": 2025,
        "period_issue": "no fiscal end date or calendar-year basis stated",
    },
    "TIM-AR-2025": {
        "period": "2025 report (no fiscal end date or calendar basis stated); approved 11 March 2026; published 2026",
        "reference_years": [2025], "document_year": 2026,
        "period_issue": "no fiscal end date or calendar-year basis stated",
    },
    "TIM-CTP-2026": {
        "period": "2026 climate transition plan; 2024 base year and 2025 plan-perimeter inventory; no reporting period end stated",
        "reference_years": [2024, 2025], "document_year": 2026,
        "period_issue": "no reporting period end stated; plan cites a 2024 base and 2025 inventory",
    },
    "CELLNEX-2024": {
        "period": "Financial year 2024 (no end date stated); published 2025 (year only)",
        "reference_years": [2024], "document_year": 2025,
        "period_issue": "fiscal year label 'financial year 2024' gives no end date or calendar-year basis",
    },
    "CELLNEX-2025": {
        "period": "Financial year 2025 (no end date stated); published 2026 (year only)",
        "reference_years": [2025], "document_year": 2026,
        "period_issue": "fiscal year label 'financial year 2025' gives no end date or calendar-year basis",
    },
    "ATT-2025": {
        "period": "2025 report (no fiscal end date or calendar basis stated); July 2026 update; KPI page fetched 10 December 2026",
        "reference_years": [2025], "document_year": 2026,
        "period_issue": "no fiscal end date or calendar-year basis stated",
    },
    "ATT-GHG-2025": {
        "period": "Reporting year 2025 (calendar year); published 2026 (year only)",
        "reference_years": [2025], "document_year": 2026,
    },
    "TMOBILE-2025": {
        "period": "2025 data tables (no fiscal end date or calendar basis stated); 2026 edition; published 2026 (year only)",
        "reference_years": [2025], "document_year": 2026,
        "period_issue": "no fiscal end date or calendar-year basis stated",
    },
    "TMOBILE-CRR-2025": {
        "period": "2025 report (no fiscal end date or calendar basis stated); published 2026 (year only); accessed 5 December 2026",
        "reference_years": [2025], "document_year": 2026,
        "period_issue": "no fiscal end date or calendar-year basis stated",
    },
    "VERIZON-2024": {
        "period": "2024 update (no fiscal period stated); published 2025 (year only)",
        "reference_years": [2024], "document_year": 2025,
        "period_issue": "no fiscal end date or calendar-year basis stated",
    },
    "VERIZON-2025": {
        "period": "Review report dated 23 June 2026 on 2025 environmental metrics (no reporting period end or basis stated)",
        "reference_years": [2025], "document_year": 2026,
        "period_issue": "no reporting period end or calendar basis stated",
    },
    "VERIZON-EMISSIONS": {
        "period": "Live reporting page (no fixed fiscal period stated); reports 2025 progress; accessed 5 December 2026",
        "reference_years": [2025], "document_year": 2026,
        "period_issue": "live page gives no fixed reporting period end or calendar basis",
    },
    "EQUINIX-2025": {
        "period": "2025 data summary (no fiscal end date or calendar basis stated); published 2026 (year only)",
        "reference_years": [2025], "document_year": 2026,
        "period_issue": "no fiscal end date or calendar-year basis stated",
    },
    "EQUINIX-REPORT-2025": {
        "period": "2025 report (no fiscal end date or calendar basis stated); published 2026 (year only)",
        "reference_years": [2025], "document_year": 2026,
        "period_issue": "no fiscal end date or calendar-year basis stated",
    },
    "AMERICAN-TOWER-2025": {
        "period": "Fiscal year ended 31 December 2025; published 2025 (year only)",
        "reference_years": [2025], "document_year": 2025,
        "period_issue": "publication year 2025 conflicts with fiscal year ended 31 December 2025",
    },
    "IHS-2025": {
        "period": "Reporting period 1 January to 31 December 2025; published May 2026 (bibliography says 2025)",
        "reference_years": [2025], "document_year": 2026,
        "period_issue": "publication year conflict: bibliography says 2025, card says published May 2026",
    },
    "VODAFONE-ESG-2025": {
        "period": "Vodafone fiscal year 2025 (no end date stated; file name carries fy26); published 3 June 2025",
        "reference_years": [2025], "document_year": 2025,
        "period_issue": "fiscal year 2025 gives no end date; source file name carries fy26",
    },
    "BT-AR-2026": {
        "period": "FY26 report restating FY25 (no fiscal year end date stated); published 4 June 2026",
        "reference_years": [2025, 2026], "document_year": 2026,
        "period_issue": "fiscal year labels FY26 and FY25 give no end date or calendar basis",
    },
    "CHUNGHWA-2025": {
        "period": "Covering 2025 (no fiscal end date or calendar basis stated); published 2026 (year only)",
        "reference_years": [2025], "document_year": 2026,
        "period_issue": "no fiscal end date or calendar-year basis stated",
    },
    "KDDI-2025": {
        "period": "Fiscal year ended 31 March 2025 (FY25.3); published 2026 (year only)",
        "reference_years": [2025], "document_year": 2026,
    },
    "TELE2-2025": {
        "period": "Report for 2025 (no fiscal end date or calendar basis stated); published 2026 (year only)",
        "reference_years": [2025], "document_year": 2026,
        "period_issue": "no fiscal end date or calendar-year basis stated",
    },
    "TELENOR-2025": {
        "period": "Report for 2025 (no fiscal end date or calendar basis stated); published 2026 (year only)",
        "reference_years": [2025], "document_year": 2026,
        "period_issue": "no fiscal end date or calendar-year basis stated",
    },
    "TELIA-AR-2025": {
        "period": "Report for 2025 (no fiscal end date or calendar basis stated); published 2026 (year only)",
        "reference_years": [2025], "document_year": 2026,
        "period_issue": "no fiscal end date or calendar-year basis stated",
    },
    "card:telefonica-cdp-climate-response-2026": {
        "period": "Reporting year ended 31 December 2025; CDP 2026 cycle; published 2026 (year only)",
        "reference_years": [2025], "document_year": 2026,
    },
    "card:telekom-cdp-climate-response-2025": {
        "period": "Reporting year ended 30 December 2024 as printed; CDP 2025 cycle; export dated 27 March 2026",
        "reference_years": [2024], "document_year": 2025,
    },
    "card:vodafone-cdp-climate-response-2025": {
        "period": "Reporting year ended 30 March 2025; CDP 2025 cycle; export dated 14 December 2025",
        "reference_years": [2025], "document_year": 2025,
    },
    "card:telekom-climate-transition-plan-2025": {
        "period": "CR Report 2025 climate chapter (no reporting period end stated); cites 2023 and 2025 figures; published 2025 (year only)",
        "reference_years": [2023, 2025], "document_year": 2025,
        "period_issue": "no reporting period end or calendar basis stated; chapter carries 2023 and 2025 figures",
    },
}


def parse_iso(value):
    return date.fromisoformat(value)


def age_months(anchor_date, reference_date=REFERENCE_DATE):
    """Return months between two ISO dates, rounded to one decimal."""

    days = (parse_iso(reference_date) - parse_iso(anchor_date)).days
    return round(days / AGE_DIVISOR, 1)


def month_label(iso_date):
    day = parse_iso(iso_date)
    return "%s %d" % (MONTHS[day.month - 1], day.year)


def day_label(iso_date):
    day = parse_iso(iso_date)
    return "%d %s %d" % (day.day, MONTHS[day.month - 1], day.year)


def line_has_numeric_outside_citations(line):
    """True when a prose line has a non-year number outside citations and URLs."""

    masked = URL_RE.sub(" ", line)
    masked = lc.CITATION_PATTERN.sub(lambda match: " ", masked)
    for match in bni.TOKEN_RE.finditer(masked):
        unit = (match.group("unit") or "").strip()
        currency = match.group("currency") or ""
        if bni.classify(match.group("number"), unit, currency) != "year":
            return True
    return False


def load_source_cards(base):
    """Return card metadata and key-to-card mapping from sources/**/*.md."""

    cards = {}
    key_cards = defaultdict(list)
    card_keys = {}
    for path in sorted((base / "sources").rglob("*.md")):
        text = path.read_text(encoding="utf-8")
        match = FRONT_RE.match(text)
        if not match:
            continue
        front = match.group(1)

        def field(name):
            found = re.search(r"^" + re.escape(name) + r":\s*(.*)$", front, re.M)
            return found.group(1).strip().strip('"') if found else ""

        card_id = field("id") or path.stem
        raw_keys = field("corpus_keys")
        keys = [
            part.strip().strip('"')
            for part in re.findall(r"[^,\[\]\s]+", raw_keys)
        ]
        title = field("title") or ""
        cards[card_id] = {
            "card_id": card_id,
            "key": field("key") or None,
            "corpus_keys": keys,
            "title": title,
            "year": int(field("year")) if field("year").isdigit() else None,
            "version": field("version"),
            "path": path.relative_to(base).as_posix(),
        }
        card_keys[card_id] = keys
        for key in keys:
            key_cards[key].append(card_id)
    return cards, key_cards, card_keys


def load_bibliography(base):
    """Return bibliography keys in register order and their Published year."""

    text = (base / "corpus/reference/bibliography.md").read_text(encoding="utf-8")
    keys = []
    years = {}
    for match in BIB_ENTRY_RE.finditer(text):
        key = match.group(1)
        keys.append(key)
        published = re.search(r"^Published:\s*(\d{4})", match.group(2), re.M)
        years[key] = int(published.group(1)) if published else None
    return keys, years


def dependency_counts(base, cards, key_cards, card_keys):
    """Count downstream ledger rows, company cells and prose passages."""

    ledger = Counter()
    for path in sorted((base / "docs/numbers").glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            continue
        for row in data.get("rows", []):
            card_id = row.get("card")
            if not card_id:
                continue
            keys = card_keys.get(card_id, [])
            entry_id = keys[0] if keys else "card:" + card_id
            ledger[entry_id] += 1

    company = Counter()
    coverage = csc.build(base)
    for cell in coverage["cells"]:
        if cell["state"] == "sourced":
            for key in cell["resolved_keys"]:
                company[key] += 1

    passages = Counter()
    for path in sorted((base / "corpus").rglob("*.md")):
        masked = lc.mask_non_prose(path.read_text(encoding="utf-8"))
        for line in masked.splitlines():
            if line.lstrip().startswith("|"):
                continue
            if not line_has_numeric_outside_citations(line):
                continue
            seen = set()
            for reference, _line_no, _column in lc.iter_citations(line):
                match = re.match(r"\[([A-Z][A-Z0-9-]+)", reference)
                if match:
                    seen.add(match.group(1))
            for key in seen:
                passages[key] += 1
    return ledger, company, passages, coverage


def period_reasons(meta):
    """Return ambiguity reasons for one fiscal-report entry."""

    reasons = []
    if not meta:
        return reasons
    document_year = meta["document_year"]
    different = sorted(y for y in meta["reference_years"] if y != document_year)
    if len(different) == 1:
        reasons.append(
            "figure reference year %d differs from document year %d"
            % (different[0], document_year)
        )
    elif different:
        reasons.append(
            "figure reference years %s differ from document year %d"
            % (", ".join(str(y) for y in different), document_year)
        )
    if meta.get("period_issue"):
        reasons.append(meta["period_issue"])
    return reasons


def build(root=None):
    """Read the committed sources and return the freshness register dictionary."""

    base = Path(root) if root is not None else ROOT
    cards, key_cards, card_keys = load_source_cards(base)
    bib_keys, bib_years = load_bibliography(base)
    ledger, company, passages, coverage = dependency_counts(
        base, cards, key_cards, card_keys
    )

    # The identity universe: all bibliography keys, all card-only corpus keys,
    # and the keyless cards that carry ledger rows or company table cells.
    keyed = set(bib_keys) | set(key_cards)
    keyless = set()
    for entry_id, count in list(ledger.items()) + list(company.items()) + list(passages.items()):
        if entry_id.startswith("card:") and count:
            keyless.add(entry_id)
    all_ids = keyed | keyless

    entries = []
    zero_dependency = []
    for entry_id in sorted(all_ids):
        ledger_count = ledger.get(entry_id, 0)
        company_count = company.get(entry_id, 0)
        passage_count = passages.get(entry_id, 0)
        total = ledger_count + company_count + passage_count
        if total == 0:
            zero_dependency.append(entry_id)
            continue
        if entry_id.startswith("card:"):
            card_id = entry_id[len("card:"):]
            card_ids = [card_id]
            key = None
        else:
            key = entry_id
            card_ids = key_cards.get(entry_id, [])
        primary_card = cards.get(card_ids[0]) if card_ids else None
        publication_year = (
            bib_years.get(entry_id)
            if entry_id in bib_years
            else (primary_card["year"] if primary_card else None)
        )
        if entry_id in ANCHOR_OVERRIDES:
            anchor_date, precision, basis = ANCHOR_OVERRIDES[entry_id]
        else:
            if publication_year is None:
                raise ValueError("no publication year for %s" % entry_id)
            anchor_date = "%04d-07-01" % publication_year
            precision = "year_midpoint"
            basis = "publication year %d only; midpoint 1 July" % publication_year

        report = REPORT_PERIODS.get(entry_id)
        if report:
            stated_period = report["period"]
            reasons = period_reasons(report)
        elif entry_id in PERIOD_TEXT_OVERRIDES:
            stated_period = PERIOD_TEXT_OVERRIDES[entry_id]
            reasons = []
        else:
            if precision == "day":
                stated_period = "Published %s" % day_label(anchor_date)
            elif precision == "month_midpoint":
                stated_period = "Published %s" % month_label(anchor_date)
            elif precision == "fiscal_period_end":
                stated_period = "Fiscal period ended %s (publication year only)" % day_label(anchor_date)
            else:
                stated_period = "Published %s (year only)" % anchor_date[:4]
            reasons = []
        document_type = DOCUMENT_TYPES.get(entry_id)
        if document_type is None:
            raise ValueError("no document type for %s" % entry_id)
        entries.append({
            "id": entry_id,
            "key": key,
            "cards": card_ids,
            "document_type": document_type,
            "stated_period": stated_period,
            "anchor_date": anchor_date,
            "anchor_precision": precision,
            "anchor_basis": basis,
            "age_months": age_months(anchor_date),
            "older_than_18_months": parse_iso(anchor_date) < parse_iso(CUTOFF_DATE),
            "period_ambiguous": bool(reasons),
            "ambiguity_reasons": reasons,
            "downstream": {
                "ledger_rows": ledger_count,
                "company_cells": company_count,
                "prose_passages": passage_count,
                "total": total,
            },
        })

    entries.sort(key=lambda item: (-item["downstream"]["total"], item["id"]))
    older = [item["id"] for item in entries if item["older_than_18_months"]]
    ambiguous = [item["id"] for item in entries if item["period_ambiguous"]]
    both = [key for key in older if key in set(ambiguous)]
    covered_cards = sorted({card for item in entries for card in item["cards"]})
    totals = {
        "ledger_rows": sum(item["downstream"]["ledger_rows"] for item in entries),
        "company_cells": sum(item["downstream"]["company_cells"] for item in entries),
        "prose_passages": sum(item["downstream"]["prose_passages"] for item in entries),
    }
    totals["total"] = sum(totals.values())
    data = {
        "report": "source-freshness",
        "schema_version": 1,
        "reference_date": REFERENCE_DATE,
        "cutoff_date": CUTOFF_DATE,
        "base_main_sha": BASE_SHA,
        "scope": {
            "read_only": "No corpus, ledger, source card, bibliography or claim-check-queue file was edited; no source was refreshed, deleted or marked unusable; no figure was changed and no replacement is proposed.",
            "identities": "All bibliography keys, all card-only corpus keys and every keyless card referenced by a numeric ledger row or company table cell.",
            "excluded": "Identities with zero numeric ledger rows, company cells and prose passages are listed separately and are not entries in the two freshness lists.",
        },
        "rules": {
            "age": "Age in months = (2026-12-22 - anchor date) in days / 30.4375, rounded to one decimal. Older than 18 months means the anchor date is before 2025-06-22.",
            "anchor": "Use a stated publication, filing, issue or export day when given; otherwise a stated month midpoint (day 15); otherwise a stated fiscal period end when the publication year has no month and the period end is explicit; otherwise 1 July of the stated publication year. The anchor_basis field records the choice.",
            "stated_period": "The stated publication date or fiscal period printed in the source card or bibliography; year-only entries say so.",
            "ambiguity": "A fiscal-report entry is flagged when (a) a principal figure reference year differs from the document year, (b) a fiscal-year label gives no end date or calendar-year basis, (c) no fiscal period or basis is stated, or (d) publication and fiscal-period metadata conflict. Standards, guidance and studies are not tested for a fiscal period.",
            "downstream": "Ledger rows are rows in docs/numbers/*.json mapped through row.card to its corpus key or card:<id>. Company cells are sourced cells in docs/reports/source-coverage.json counted once per resolved key (256 distinct sourced cells, 266 key-cell attachments). Prose passages are unique (file, line, key) citations on active non-table corpus lines that carry at least one non-year numeric token outside citations and URLs.",
            "ordering": "Both lists and the entry array are ordered by downstream total descending, then entry id ascending.",
            "flag_not_verdict": "Age and ambiguity are flags for re-checking; they do not delete a source, change a figure or mark a source unusable.",
        },
        "summary": {
            "listed_entries": len(entries),
            "dependency_identities_total": len(all_ids),
            "zero_dependency_identities": len(zero_dependency),
            "source_cards_covered": len(covered_cards),
            "older_than_18_months": len(older),
            "ambiguous_fiscal_period": len(ambiguous),
            "in_both_lists": len(both),
            "in_at_least_one_list": len(set(older) | set(ambiguous)),
            "distinct_sourced_company_cells": sum(1 for cell in coverage["cells"] if cell["state"] == "sourced"),
            "downstream": totals,
        },
        "zero_dependency_omitted": zero_dependency,
        "lists": {
            "older_than_18_months": older,
            "ambiguous_fiscal_period": ambiguous,
        },
        "entries": entries,
    }
    validate(data)
    return data


def validate(data):
    """Raise ValueError if any total, list or flag is inconsistent."""

    entries = data["entries"]
    summary = data["summary"]
    ref = data["reference_date"]
    cutoff = data["cutoff_date"]
    if len(entries) != summary["listed_entries"]:
        raise ValueError("listed_entries does not match entries")
    if len({item["id"] for item in entries}) != len(entries):
        raise ValueError("duplicate entry id")
    if set(data["zero_dependency_omitted"]) & {item["id"] for item in entries}:
        raise ValueError("a zero-dependency identity is also an entry")
    expected_order = sorted(entries, key=lambda item: (-item["downstream"]["total"], item["id"]))
    if entries != expected_order:
        raise ValueError("entries are not ordered by downstream total descending, id ascending")
    for item in entries:
        down = item["downstream"]
        if down["total"] != down["ledger_rows"] + down["company_cells"] + down["prose_passages"]:
            raise ValueError("downstream breakdown does not sum for %s" % item["id"])
        if down["total"] <= 0:
            raise ValueError("entry has no downstream values: %s" % item["id"])
        if item["age_months"] != age_months(item["anchor_date"], ref):
            raise ValueError("age does not recompute for %s" % item["id"])
        if item["older_than_18_months"] != (parse_iso(item["anchor_date"]) < parse_iso(cutoff)):
            raise ValueError("older flag does not match anchor for %s" % item["id"])
        if item["period_ambiguous"] != bool(item["ambiguity_reasons"]):
            raise ValueError("ambiguity flag does not match reasons for %s" % item["id"])
        if not item["ambiguity_reasons"] and item["id"] in REPORT_PERIODS:
            report = REPORT_PERIODS[item["id"]]
            if report["reference_years"] != [report["document_year"]] and not report.get("period_issue"):
                raise ValueError("reference-year mismatch has no reason for %s" % item["id"])
    older = [item["id"] for item in entries if item["older_than_18_months"]]
    ambiguous = [item["id"] for item in entries if item["period_ambiguous"]]
    if data["lists"]["older_than_18_months"] != older:
        raise ValueError("older list does not match flags")
    if data["lists"]["ambiguous_fiscal_period"] != ambiguous:
        raise ValueError("ambiguous list does not match flags")
    if summary["older_than_18_months"] != len(older):
        raise ValueError("older count does not match list")
    if summary["ambiguous_fiscal_period"] != len(ambiguous):
        raise ValueError("ambiguous count does not match list")
    if summary["in_both_lists"] != len(set(older) & set(ambiguous)):
        raise ValueError("overlap count does not match lists")
    totals = summary["downstream"]
    if totals["total"] != totals["ledger_rows"] + totals["company_cells"] + totals["prose_passages"]:
        raise ValueError("summary downstream breakdown does not sum")
    for field in ("ledger_rows", "company_cells", "prose_passages"):
        if totals[field] != sum(item["downstream"][field] for item in entries):
            raise ValueError("summary downstream %s does not match entries" % field)
    if totals["total"] != sum(item["downstream"]["total"] for item in entries):
        raise ValueError("summary downstream total does not match entries")
    if len(data["zero_dependency_omitted"]) != summary["zero_dependency_identities"]:
        raise ValueError("zero_dependency_identities count does not match list")


def _cell(value):
    return str(value).replace("|", "\\|").replace("\n", " ").strip()


def _downstream_text(down):
    return "%d (%d + %d + %d)" % (
        down["total"], down["ledger_rows"], down["company_cells"], down["prose_passages"]
    )


def render_markdown(data):
    summary = data["summary"]
    totals = summary["downstream"]
    by_id = {item["id"]: item for item in data["entries"]}
    lines = []
    lines.append("# Source-freshness register")
    lines.append("")
    lines.append(
        "Reference date: **%s**. Base `main`: `%s`. 18-month cutoff: **%s** "
        "(an anchor before this date is flagged as older than 18 months). "
        "Read-only register of source cards and bibliography entries that a "
        "published number depends on. No source was refreshed, deleted or marked "
        "unusable, and no figure, key or citation was changed."
        % (data["reference_date"], data["base_main_sha"], data["cutoff_date"])
    )
    lines.append("")
    lines.append("## Summary")
    lines.append("")
    lines.append("| Measure | Entries |")
    lines.append("|---|---:|")
    lines.append("| Listed entries with at least one downstream value | %d |" % summary["listed_entries"])
    lines.append("| Older than 18 months (anchor before %s) | %d |" % (data["cutoff_date"], summary["older_than_18_months"]))
    lines.append("| Fiscal period ambiguous | %d |" % summary["ambiguous_fiscal_period"])
    lines.append("| In both lists | %d |" % summary["in_both_lists"])
    lines.append("| In at least one list | %d |" % summary["in_at_least_one_list"])
    lines.append("| Dependency-bearing identities before zero-value exclusion | %d |" % summary["dependency_identities_total"])
    lines.append("| Excluded because no numeric dependency was found | %d |" % summary["zero_dependency_identities"])
    lines.append("| Source cards represented by the listed entries | %d |" % summary["source_cards_covered"])
    lines.append("")
    lines.append(
        "Downstream values: **%d** = %d numeric ledger rows + %d company-card "
        "cell attachments (%d distinct sourced cells; a cell citing two keys counts "
        "once for each key) + %d prose passages. A prose passage is a unique "
        "`(file, line, key)` citation on an active non-table corpus line that has "
        "at least one non-year numeric token outside citations and URLs."
        % (totals["total"], totals["ledger_rows"], totals["company_cells"],
           summary["distinct_sourced_company_cells"], totals["prose_passages"])
    )
    lines.append("")
    if data["zero_dependency_omitted"]:
        lines.append(
            "Excluded zero-dependency identities (bibliography keys with no numeric "
            "ledger row, sourced company cell or prose passage): %s."
            % ", ".join("`%s`" % key for key in data["zero_dependency_omitted"])
        )
        lines.append("")
    lines.append("## Method")
    lines.append("")
    lines.append(
        "- **Scope.** Every bibliography key, every card-only corpus key and every "
        "keyless card referenced by a numeric ledger row or company table cell is "
        "checked. The %d listed entries cover %d source cards; keyless cards are "
        "shown as `card:<card-id>` because they have no corpus key."
        % (summary["listed_entries"], summary["source_cards_covered"])
    )
    lines.append(
        "- **Date anchor.** A stated publication, filing, issue or export day is used "
        "when present; otherwise a stated month midpoint (day 15); otherwise a stated "
        "fiscal period end when the publication year has no month and the end is "
        "explicit; otherwise 1 July of the stated publication year. The `anchor_basis` "
        "field in the JSON records each choice."
    )
    lines.append(
        "- **Age.** Age in months = `(2026-12-22 - anchor date)` in days / 30.4375, "
        "rounded to one decimal. An entry is older than 18 months when its anchor "
        "date is before 2025-06-22. Age is a re-check flag, not a verdict."
    )
    lines.append(
        "- **Ambiguity.** A fiscal-report entry is flagged when a principal figure "
        "reference year differs from the document year, a fiscal-year label gives no "
        "end date or calendar-year basis, no fiscal period or basis is stated, or "
        "publication and fiscal-period metadata conflict. Standards, guidance and "
        "studies are not tested for a fiscal period."
    )
    lines.append(
        "- **Ordering.** Both lists are ordered by downstream total descending, then "
        "entry id ascending. Entries in both lists keep their place in both, and the "
        "overlap is counted."
    )
    lines.append("")
    lines.append("## List 1: sources older than 18 months")
    lines.append("")
    lines.append(
        "Anchors before %s, ordered by downstream values (largest first)."
        % data["cutoff_date"]
    )
    lines.append("")
    lines.append(
        "| Key | Document type | Stated period | Age (months) | Downstream values: total (ledger + cells + passages) | Also ambiguous |"
    )
    lines.append("|---|---|---|---:|---:|---|")
    for entry_id in data["lists"]["older_than_18_months"]:
        item = by_id[entry_id]
        lines.append("| `%s` | %s | %s | %.1f | %s | %s |" % (
            _cell(entry_id), _cell(item["document_type"]), _cell(item["stated_period"]),
            item["age_months"], _downstream_text(item["downstream"]),
            "yes" if item["period_ambiguous"] else "no",
        ))
    lines.append("")
    lines.append("## List 2: sources with an ambiguous fiscal period")
    lines.append("")
    lines.append(
        "Fiscal-period ambiguity flags, ordered by downstream values (largest first). "
        "The stated period and the reason are both shown so the reader can re-check "
        "the source top-down."
    )
    lines.append("")
    lines.append(
        "| Key | Document type | Stated period | Age (months) | Downstream values: total (ledger + cells + passages) | Ambiguity | Also older than 18 months |"
    )
    lines.append("|---|---|---|---:|---:|---|---|")
    for entry_id in data["lists"]["ambiguous_fiscal_period"]:
        item = by_id[entry_id]
        lines.append("| `%s` | %s | %s | %.1f | %s | %s | %s |" % (
            _cell(entry_id), _cell(item["document_type"]), _cell(item["stated_period"]),
            item["age_months"], _downstream_text(item["downstream"]),
            _cell("; ".join(item["ambiguity_reasons"])),
            "yes" if item["older_than_18_months"] else "no",
        ))
    lines.append("")
    lines.append("## Notes")
    lines.append("")
    lines.append(
        "- The two lists overlap: %d entries are both older than 18 months and "
        "fiscally ambiguous. They are kept in both lists because the two flags ask "
        "different questions."
        % summary["in_both_lists"]
    )
    lines.append(
        "- A year-only publication date uses 1 July as the midpoint; month-only dates "
        "use day 15. A stated fiscal period end takes precedence over a year-only "
        "publication date when no month is given."
    )
    lines.append(
        "- This register proposes no refresh, replacement, deletion or new citation. "
        "It changes no corpus, ledger, source-card, bibliography or queue file."
    )
    return "\n".join(lines) + "\n"


def render_json(data):
    return json.dumps(data, ensure_ascii=False, indent=2) + "\n"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true",
                        help="fail when the committed report pair differs from generated output")
    args = parser.parse_args(argv)
    data = build()
    md_text = render_markdown(data)
    json_text = render_json(data)
    if args.check:
        problems = []
        if not REPORT_MD.exists() or REPORT_MD.read_text(encoding="utf-8") != md_text:
            problems.append("%s is stale" % REPORT_MD.relative_to(ROOT))
        if not REPORT_JSON.exists() or REPORT_JSON.read_text(encoding="utf-8") != json_text:
            problems.append("%s is stale" % REPORT_JSON.relative_to(ROOT))
        if problems:
            print("\n".join(problems))
            return 1
        print("OK: source-freshness reports match the generated register.")
        return 0
    REPORT_MD.parent.mkdir(parents=True, exist_ok=True)
    REPORT_MD.write_text(md_text, encoding="utf-8")
    REPORT_JSON.write_text(json_text, encoding="utf-8")
    print(
        "Wrote %s and %s: %d entries, %d older than 18 months, %d ambiguous, "
        "%d in both, %d downstream values."
        % (
            REPORT_MD.relative_to(ROOT), REPORT_JSON.relative_to(ROOT),
            data["summary"]["listed_entries"],
            data["summary"]["older_than_18_months"],
            data["summary"]["ambiguous_fiscal_period"],
            data["summary"]["in_both_lists"],
            data["summary"]["downstream"]["total"],
        )
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
