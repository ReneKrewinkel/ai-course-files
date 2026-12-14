# S20 — Focused implementation references

Status: DRAFT. Source: module 07 Skill Catalog; source issues and requirements from the unmodified baseline. Read only the entries relevant to the task. This summary does not supersede approved requirements.

## Boundaries

- Candidate checks: Controleer diff, branch en PR-scope.
- Candidate exclusions: Geen force push, merge of externe write zonder toestemming.
- Activation: Bij diff, commits, branches, pull requests en reviewvoorstellen.
- Example: In module 08 we produce draft Skills and review reports, not remote commits or issue updates.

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

### ISS-050 — Beoordeel integrale acceptatiebaseline

- Baseline status: PROPOSED; approval: NOT_REVIEWED
- Components: CMP-015
- Functions: none
- Requirements: NFR-014, NFR-007
- Dependencies: ISS-045, ISS-046, ISS-047, ISS-048, ISS-049
- Open decisions: none on issue (check prerequisites)
- Planned tests: TC-NFR-007, TC-NFR-014
- Acceptance:
  - Review alle 42 requirement-testkoppelingen, werkelijke teststatus en open risico’s.
  - Release candidate alleen bij geldige review; module 14 verzorgt deployment en overdracht.
