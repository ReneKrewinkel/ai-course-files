# S04 — Focused implementation references

Status: DRAFT. Source: module 07 Skill Catalog; source issues and requirements from the unmodified baseline. Read only the entries relevant to the task. This summary does not supersede approved requirements.

## Boundaries

- Candidate checks: Bewaar werkelijk uitgevoerde commands, exitcodes en beperkingen.
- Candidate exclusions: Geen fictieve PASS.
- Activation: Bij iedere implementeerbare wijziging of claim over kwaliteit, testresultaten en regressies.
- Example: A local schema test may pass while a live MCP test is NOT_EXECUTED. Report both separately.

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

### ISS-047 — Verifieer RAG, bronveiligheid en inhoud

- Baseline status: PROPOSED; approval: NOT_REVIEWED
- Components: CMP-003, CMP-011, CMP-012, CMP-013, CMP-014, CMP-015, CMP-017
- Functions: none
- Requirements: FR-008, FR-009, FR-010, FR-011, FR-012, FR-013, NFR-006, NFR-014, SEC-003, SEC-004, SEC-006, SEC-007
- Dependencies: ISS-038, ISS-039, ISS-040, ISS-042
- Open decisions: none on issue (check prerequisites)
- Planned tests: TC-008, TC-009, TC-010, TC-011, TC-012, TC-013, TC-NFR-006, TC-NFR-014, TC-SEC-003, TC-SEC-004, TC-SEC-006, TC-SEC-007
- Acceptance:
  - Meet retrieval en generation los; onbekende vraag, verboden bron, stale versie en BANANA-proef.
  - Voer egress/publicatie concurrencytests uit onder goedgekeurde condities; rapporteer tekortkomingen en restrisico’s.
