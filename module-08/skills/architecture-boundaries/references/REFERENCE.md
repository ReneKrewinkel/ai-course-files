# S01 — Focused implementation references

Status: DRAFT. Source: module 07 Skill Catalog; source issues and requirements from the unmodified baseline. Read only the entries relevant to the task. This summary does not supersede approved requirements.

## Boundaries

- Candidate checks: Controleer gewijzigde bestanden en afhankelijkheden tegen HLD/ASD.
- Candidate exclusions: Geen nieuwe architectuur zonder besluit.
- Activation: Bij het wijzigen van componenten, afhankelijkheden, interfaces of een ontwerpbesluit.
- Example: ISS-022: keep chunkText pure in CMP-008; a Qdrant client inside the chunker violates the boundary.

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

### ISS-044 — Controleer architectuur, contractpariteit en testkwaliteit

- Baseline status: PROPOSED; approval: NOT_REVIEWED
- Components: CMP-001, CMP-014, CMP-015
- Functions: none
- Requirements: NFR-007, NFR-008, NFR-010
- Dependencies: ISS-033, ISS-037, ISS-040, ISS-042
- Open decisions: none on issue (check prerequisites)
- Planned tests: TC-NFR-007, TC-NFR-008, TC-NFR-010
- Acceptance:
  - JS en Python gebruiken gelijke externe API-contracten en businessregels; gedeelde fixtures.
  - Dependencyrichting en kritieke tests gecontroleerd; bewust ingevoerde fout laat passende test falen.
