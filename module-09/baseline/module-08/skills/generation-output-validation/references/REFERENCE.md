# S15 — Focused implementation references

Status: DRAFT. Source: module 07 Skill Catalog; source issues and requirements from the unmodified baseline. Read only the entries relevant to the task. This summary does not supersede approved requirements.

## Boundaries

- Candidate checks: Test refusal, incomplete en onbekende bronnen.
- Candidate exclusions: Geen feitelijke garantie afleiden uit schema.
- Activation: Bij structured outputs, refusal, antwoordstatus, bronvalidatie en response mapping.
- Example: ISS-037: S1 can be valid while the answer incorrectly states 100 rather than 28 vacation days. Membership alone does not establish truth.

## Representative baseline items

### ISS-036 — Implementeer generationadapter

- Baseline status: PROPOSED; approval: NOT_REVIEWED
- Components: CMP-013
- Functions: FN-ANS-02
- Requirements: FR-010, NFR-006, NFR-009, SEC-006, SEC-007
- Dependencies: ISS-003, ISS-007, ISS-009, ISS-012, ISS-035
- Open decisions: none on issue (check prerequisites)
- Planned tests: TC-010, TC-NFR-006, TC-NFR-009, TC-SEC-006, TC-SEC-007
- Acceptance:
  - Goedgekeurde vraag/context en instructies leveren kandidaat volgens intern schema.
  - Timeout, weigering, incomplete output en ongeldig JSON worden afgehandeld; geen code- of tooluitvoering.

### ISS-037 — Valideer kandidaatantwoord en bron-ID’s

- Baseline status: PROPOSED; approval: NOT_REVIEWED
- Components: CMP-014
- Functions: FN-ANS-03
- Requirements: FR-013, NFR-008
- Dependencies: ISS-035
- Open decisions: none on issue (check prerequisites)
- Planned tests: TC-013, TC-NFR-008
- Acceptance:
  - Schema, answered/insufficient-regels en S-ID mapping worden lokaal gecontroleerd.
  - Onbekende S-ID, ontbrekende velden en answered zonder bronnen worden geweigerd; structurele validatie bewijst geen groundedness.
