# S07 — Focused implementation references

Status: DRAFT. Source: module 07 Skill Catalog; source issues and requirements from the unmodified baseline. Read only the entries relevant to the task. This summary does not supersede approved requirements.

## Boundaries

- Candidate checks: Schema-, grens- en negatieve HTTP-tests.
- Candidate exclusions: Geen nieuwe API-velden buiten goedgekeurd contract.
- Activation: Bij een REST-endpoint, JSON Schema, payloadvalidatie of mapping van externe foutcodes.
- Example: For ISS-008 or ISS-040, distinguish invalid question (400), denied access and provider failure using the approved contract, not guesses.

## Representative baseline items

### ISS-008 — Definieer gedeelde vraag- en foutcontracten

- Baseline status: PROPOSED; approval: NOT_REVIEWED
- Components: CMP-001
- Functions: FN-QST-03
- Requirements: FR-002, FR-015, NFR-010, SEC-010
- Dependencies: ISS-005, ISS-007
- Open decisions: none on issue (check prerequisites)
- Planned tests: TC-002, TC-015, TC-NFR-010, TC-SEC-010
- Acceptance:
  - Schema wordt uit dezelfde versie in beide talen gelezen; exact één question-veld.
  - 1–1000 Unicode-codepoints, niet leeg/whitespace; fout heeft request-ID en veilige code/boodschap.

### ISS-040 — Publiceer vragen- en bronroutes

- Baseline status: PROPOSED; approval: NOT_REVIEWED
- Components: CMP-001
- Functions: FN-QST-01, FN-QST-02, FN-QST-03, FN-ANS-01, FN-SRC-01
- Requirements: FR-001, FR-002, FR-011, FR-015, FR-016, SEC-001, SEC-002, SEC-008, SEC-010
- Dependencies: ISS-008, ISS-010, ISS-011, ISS-012, ISS-038, ISS-039
- Open decisions: none on issue (check prerequisites)
- Planned tests: TC-001, TC-002, TC-011, TC-015, TC-016, TC-SEC-001, TC-SEC-002, TC-SEC-008, TC-SEC-010
- Acceptance:
  - POST questions en GET source gebruiken goedgekeurd contract, auth, limieten en foutmapping.
  - Ongeldige of onbevoegde input leidt niet tot AI-call; alleen gevalideerde bronnen in response.
