# S08 — Focused implementation references

Status: DRAFT. Source: module 07 Skill Catalog; source issues and requirements from the unmodified baseline. Read only the entries relevant to the task. This summary does not supersede approved requirements.

## Boundaries

- Candidate checks: Ontbrekende, vervalste en verlopen claims weigeren.
- Candidate exclusions: Geen identity provider kiezen zolang Q-001 openstaat.
- Activation: Bij authenticatie, principal resolution, documentpermissions of server-side scope checks.
- Example: ISS-002 is a design decision about provider and claims; no Skill may choose a provider implicitly.

## Representative baseline items

### ISS-002 — Leg identity provider en claims vast

- Baseline status: PROPOSED; approval: NOT_REVIEWED
- Components: CMP-002, CMP-003
- Functions: FN-PRN-01, FN-PRN-04, FN-PRN-02
- Requirements: FR-016, SEC-001, SEC-002
- Dependencies: ISS-001
- Open decisions: Q-001
- Planned tests: TC-016, TC-SEC-001, TC-SEC-002
- Acceptance:
  - Besluit over provider, token/claims, expiry en server-side rolmapping vastgelegd.
  - Negatieve contractfixtures voor ontbrekende, verlopen en vervalste credentials opgesteld.

### ISS-011 — Verifieer identiteit via adapter

- Baseline status: PROPOSED; approval: NOT_REVIEWED
- Components: CMP-002
- Functions: FN-PRN-01, FN-PRN-04
- Requirements: FR-016, SEC-001
- Dependencies: ISS-002, ISS-008, ISS-010
- Open decisions: none on issue (check prerequisites)
- Planned tests: TC-016, TC-SEC-001
- Acceptance:
  - Gevalideerde principal komt uitsluitend uit goedgekeurde authenticatieadapter.
  - Ontbrekende, verlopen en ongeldige credentials geven 401 zonder beschermde actie.
