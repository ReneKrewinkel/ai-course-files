# S02 — Focused implementation references

Status: DRAFT. Source: module 07 Skill Catalog; source issues and requirements from the unmodified baseline. Read only the entries relevant to the task. This summary does not supersede approved requirements.

## Boundaries

- Candidate checks: Koppel wijziging aan issue, criteria en geplande tests.
- Candidate exclusions: Geen statuswijziging of merge zonder bevoegdheid.
- Activation: Bij het voorbereiden of uitvoeren van één development issue met acceptatiecriteria.
- Example: ISS-022 references FR-006 and NFR-007; TC-006 and TC-NFR-007 remain planned product tests until actual execution.

## Representative baseline items

### ISS-001 — Beoordeel HLD en ADR-baseline

- Baseline status: PROPOSED; approval: NOT_REVIEWED
- Components: CMP-015
- Functions: none
- Requirements: NFR-007
- Dependencies: none
- Open decisions: none on issue (check prerequisites)
- Planned tests: TC-NFR-007
- Acceptance:
  - Beoordeel scope, alle 42 eisen, vijf ADR’s en risico’s; versie en beslissers staan vast.
  - Leg goedgekeurde keuzes, afwijzingen en expliciet uitgestelde punten vast; wijzig geen ID stilzwijgend.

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
