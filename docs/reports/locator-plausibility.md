# Locator plausibility report

Method: for every citation whose locator declares a page or a section, the locator is compared with the held archive text of its source (`.verify/text/<key>.txt`). The page count is the number of distinct page markers in the archive text; a page is "covered" when a marker exists for that page number. A cited section or quoted name is checked against the archive text.

## Counts

| Group | Count | Meaning |
|---|---|---|
| plausible | 51 | page within the document and covered by extracted text; cited section present |
| out of range | 1 | cited page higher than the number of pages in the document |
| implausible | 0 | page exists but has no extracted text, or cited section not found |
| (not available) | 5 | source has no held archive text |

Checkable citations: 52; not available: 5.

## Out of range (cited page higher than real pages)

- `corpus/04-emission-factors.md:39` - source `DESNZ-2026` - cited page 35 vs 6 real pages - quoted `UK electricity`

## Not available (no held archive text)

- `corpus/01-scopes-boundaries-consolidation.md:96` - source `GHGP-ISB-2026-25`
- `corpus/12-network-energy-efficiency.md:18` - source `ERICSSON-RAN`
- `corpus/12-network-energy-efficiency.md:18` - source `ERICSSON-RAN`
- `corpus/13-renewables-self-generation.md:24` - source `GHGP-S2-OUTCOMES-2026`
- `corpus/13-renewables-self-generation.md:24` - source `GHGP-S2-OUTCOMES-2026`
