# S10 — Focused implementation references

Status: DRAFT. Source: module 07 Skill Catalog; source issues and requirements from the unmodified baseline. Read only the entries relevant to the task. This summary does not supersede approved requirements.

## Boundaries

- Candidate checks: Test onderbreking, herstart en herstel met fixtures.
- Candidate exclusions: Geen fysieke cleanup zonder besluit.
- Activation: Bij opslag, metadata, duurzame jobs, transacties of herstel.
- Example: ISS-041 requires a consistent recovery procedure; design a fixture for interrupted activation, not an actual production cleanup.

## Representative baseline items

### ISS-014 — Definieer metadata schema en transactie-API

- Baseline status: PROPOSED; approval: NOT_REVIEWED
- Components: CMP-006
- Functions: FN-DOC-09, FN-DOC-10, FN-GEN-05, FN-JOB-07
- Requirements: FR-003, FR-004, NFR-012, NFR-013
- Dependencies: ISS-005, ISS-006, ISS-009
- Open decisions: none on issue (check prerequisites)
- Planned tests: TC-003, TC-004, TC-NFR-012, TC-NFR-013
- Acceptance:
  - Document, Version, Generation en Job constraints en migraties volgen ERD.
  - Actieve pointer, revision en jobstatus zijn transactioneel te muteren; stale CAS faalt zonder gedeeltelijke commit.

### ISS-041 — Maak herstelprocedure voor consistente opslag

- Baseline status: PROPOSED; approval: NOT_REVIEWED
- Components: CMP-005, CMP-006, CMP-007, CMP-010
- Functions: FN-JOB-05, FN-GEN-04, FN-VER-05
- Requirements: NFR-013, NFR-009
- Dependencies: ISS-004, ISS-006, ISS-014, ISS-019, ISS-029, ISS-031
- Open decisions: none on issue (check prerequisites)
- Planned tests: TC-NFR-009, TC-NFR-013
- Acceptance:
  - Beschrijf backup/restore van metadata, immutable files, jobs en afgeleide index.
  - Herstelde index blijft onbeschikbaar tot consistentiecontrole; orphan en late job worden veilig behandeld.
