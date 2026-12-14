# S13 — Focused implementation references

Status: DRAFT. Source: module 07 Skill Catalog; source issues and requirements from the unmodified baseline. Read only the entries relevant to the task. This summary does not supersede approved requirements.

## Boundaries

- Candidate checks: Test stabiele IDs, filtering en generatieisolatie.
- Candidate exclusions: Geen productiecollectie wijzigen.
- Activation: Bij vector points, collecties, payloadfilters, query en generatieisolatie in Qdrant.
- Example: ISS-024 defines vector repository and stable point IDs. ISS-025 queries scoped points; no collection reset is needed.

## Representative baseline items

### ISS-024 — Configureer vectorrepository en stabiele point-ID

- Baseline status: PROPOSED; approval: NOT_REVIEWED
- Components: CMP-010
- Functions: FN-CHK-03, FN-CHK-05, FN-CHK-08
- Requirements: FR-014, NFR-003, NFR-012
- Dependencies: ISS-003, ISS-007, ISS-009, ISS-014
- Open decisions: none on issue (check prerequisites)
- Planned tests: TC-014, TC-NFR-003, TC-NFR-012
- Acceptance:
  - Collection gebruikt afgesproken profiel; point-ID stabiel per generation-ID + ordinal.
  - Idempotent upsert en bevestigde writes; mismatch geeft fout, geen stille reset van collection.

### ISS-025 — Implementeer scoped vectorquery

- Baseline status: PROPOSED; approval: NOT_REVIEWED
- Components: CMP-010
- Functions: FN-CHK-04, FN-CHK-06
- Requirements: FR-008, SEC-003
- Dependencies: ISS-021, ISS-024
- Open decisions: none on issue (check prerequisites)
- Planned tests: TC-008, TC-SEC-003
- Acceptance:
  - Query bevat uitsluitend toegestane actieve generation-ID’s, limit en threshold.
  - Lege scope slaat query over; infrastructuurfout blijft fout; geen onbegrensde fallback.
