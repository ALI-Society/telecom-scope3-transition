# Quote fidelity report

Method: for every citation whose locator contains a quoted phrase, the quoted phrase is searched in the held archive text of its source (`.verify/text/<key>.txt`), with normalisation (lower case, apostrophes and hyphens unified, whitespace collapsed). Each citation is classified into one of four groups.

## Counts

| Group | Count | Meaning |
|---|---|---|
| G1 | 52 | identical to the archive text after normalisation |
| G2 | 0 | identical except punctuation or spacing |
| G3 | 0 | differs in one or more words |
| G4 | 0 | not found in the archive text |
| (not available) | 5 | source has no held archive text |

Checkable citations: 52; not available: 5; total quoted citations: 57.

## Not available (no held archive text)

- `corpus/01-scopes-boundaries-consolidation.md:96` - source `GHGP-ISB-2026-25` - quote: `Corporate Standard Update`
- `corpus/12-network-energy-efficiency.md:18` - source `ERICSSON-RAN` - quote: `Breaking the energy curve in RAN`
- `corpus/12-network-energy-efficiency.md:18` - source `ERICSSON-RAN` - quote: `Breaking the energy curve in RAN`
- `corpus/13-renewables-self-generation.md:24` - source `GHGP-S2-OUTCOMES-2026` - quote: `2) Market-based method`
- `corpus/13-renewables-self-generation.md:24` - source `GHGP-S2-OUTCOMES-2026` - quote: `Overview`
