# S06 — Focused implementation references

Status: DRAFT. Source: module 07 Skill Catalog; source issues and requirements from the unmodified baseline. Read only the entries relevant to the task. This summary does not supersede approved requirements.

## Boundaries

- Candidate checks: Compile, lint en passende unit tests.
- Candidate exclusions: Geen JavaScript-code vertalen tenzij expliciet gevraagd.
- Activation: Bij de gekozen Python-implementatie van een afgebakend issue.
- Example: For ISS-022, slicing a Python str works on codepoints; True is a bool and must not be accepted as chunkSize.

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
