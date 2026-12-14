# S11 — Focused implementation references

Status: DRAFT. Source: module 07 Skill Catalog; source issues and requirements from the unmodified baseline. Read only the entries relevant to the task. This summary does not supersede approved requirements.

## Boundaries

- Candidate checks: Test concurrerende claims, replay en stale updates.
- Candidate exclusions: Geen lock/lease-details verzinnen.
- Activation: Bij jobs, retries, locks, compare-and-swap, duplicate requests of parallelle workers.
- Example: ISS-006 defines leases and CAS. Do not invent expiry duration or lock granularity.

## Representative baseline items

### ISS-006 — Ontwerp leases, CAS en scopecoördinatie

- Baseline status: PROPOSED; approval: NOT_REVIEWED
- Components: CMP-003, CMP-006, CMP-007, CMP-011, CMP-015
- Functions: FN-DOC-08, FN-DOC-09, FN-JOB-07, FN-GEN-03, FN-QST-05
- Requirements: FR-004, FR-005, FR-008, FR-014, NFR-012, SEC-003
- Dependencies: ISS-001, ISS-003
- Open decisions: Q-008
- Planned tests: TC-004, TC-005, TC-008, TC-014, TC-NFR-012, TC-SEC-003
- Acceptance:
  - Leg lease-token, CAS-predicaten, crash-vensters en transactiegrenzen vast.
  - Definieer security linearization boundaries, conflictgedrag en concurrencytests; productie blokkeert zonder security-goedkeuring.

### ISS-016 — Implementeer duurzame jobregistratie en claim

- Baseline status: PROPOSED; approval: NOT_REVIEWED
- Components: CMP-006, CMP-007
- Functions: FN-JOB-04, FN-JOB-07, FN-JOB-09
- Requirements: FR-018, FR-014, NFR-012
- Dependencies: ISS-006, ISS-014
- Open decisions: none on issue (check prerequisites)
- Planned tests: TC-014, TC-018, TC-NFR-012
- Acceptance:
  - Queued job kan atomisch worden geregistreerd en geclaimd met lease/claim token.
  - Verlopen claim en late worker kunnen geen nieuwere jobstatus wijzigen.
