# S09 — Focused implementation references

Status: DRAFT. Source: module 07 Skill Catalog; source issues and requirements from the unmodified baseline. Read only the entries relevant to the task. This summary does not supersede approved requirements.

## Boundaries

- Candidate checks: Test staging, activatie, intrekking en scope.
- Candidate exclusions: Geen onbevestigde retentiepolicy.
- Activation: Bij document toevoegen, wijzigen, activeren, intrekken of herindexeren.
- Example: ISS-028 activates only a verified generation using the approved compare-and-swap behavior; failure preserves the previous active generation.

## Representative baseline items

### ISS-017 — Bouw Document Manager voor toevoegen

- Baseline status: PROPOSED; approval: NOT_REVIEWED
- Components: CMP-004, CMP-006
- Functions: FN-DOC-04, FN-DOC-11
- Requirements: FR-003, NFR-005
- Dependencies: ISS-012, ISS-013, ISS-014, ISS-015, ISS-016
- Open decisions: none on issue (check prerequisites)
- Planned tests: TC-003, TC-NFR-005
- Acceptance:
  - Admin en geldige Markdown/TXT leiden tot bestand, versie en queued job vóór 202.
  - Onbevoegde/ongeldige input of opslagfout maakt geen actieve versie en geen onbedoelde side effects.

### ISS-028 — Activeer verified generatie met CAS

- Baseline status: PROPOSED; approval: NOT_REVIEWED
- Components: CMP-006, CMP-007
- Functions: FN-GEN-03, FN-DOC-11
- Requirements: FR-004, FR-014, NFR-012, SEC-003
- Dependencies: ISS-006, ISS-016, ISS-021, ISS-027
- Open decisions: none on issue (check prerequisites)
- Planned tests: TC-004, TC-014, TC-NFR-012, TC-SEC-003
- Acceptance:
  - Controleer actuele revision, tombstone, job claim en verified profiel in goedgekeurde transactie.
  - Pointer, retirement en jobresultaat worden consistent vastgelegd; stale of late job behoudt oude pointer.
