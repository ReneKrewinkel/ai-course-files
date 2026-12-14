# S12 — Focused implementation references

Status: DRAFT. Source: module 07 Skill Catalog; source issues and requirements from the unmodified baseline. Read only the entries relevant to the task. This summary does not supersede approved requirements.

## Boundaries

- Candidate checks: Test Unicode, lege tekst en dimensies.
- Candidate exclusions: Geen echte klantdata gebruiken.
- Activation: Bij chunkText, chunk overlap, vectorisatie, embeddingprofiel en dimension checks.
- Example: ISS-022 concerns only pure chunking; ISS-023 concerns the provider adapter. Do not combine them in a single issue.

## Representative baseline items

### ISS-022 — Implementeer chunkText en contracttests

- Baseline status: PROPOSED; approval: NOT_REVIEWED
- Components: CMP-008
- Functions: FN-CHK-01
- Requirements: FR-006, NFR-007
- Dependencies: ISS-001
- Open decisions: none on issue (check prerequisites)
- Planned tests: TC-006, TC-NFR-007
- Acceptance:
  - Chunking is deterministisch met codepoints en overlap; ABCDEFGHIJ bij 4/1 levert ABCD, DEFG, GHIJ.
  - Lege/whitespace tekst [] en ongeldige configuratie fout; geen I/O of provider in deze functie.

### ISS-023 — Implementeer embeddingadapter

- Baseline status: PROPOSED; approval: NOT_REVIEWED
- Components: CMP-009
- Functions: FN-CHK-02
- Requirements: FR-007, NFR-006, NFR-009, SEC-007
- Dependencies: ISS-003, ISS-007, ISS-009, ISS-012
- Open decisions: none on issue (check prerequisites)
- Planned tests: TC-007, TC-NFR-006, TC-NFR-009, TC-SEC-007
- Acceptance:
  - Alleen policy-goedgekeurde tekst; dezelfde embeddingprofiel/dimensies voor vraag en index.
  - Verkeerde dimensie, NaN, timeout en providerfout leiden tot gecontroleerde fout.
