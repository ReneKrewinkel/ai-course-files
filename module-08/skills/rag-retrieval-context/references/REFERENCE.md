# S14 — Focused implementation references

Status: DRAFT. Source: module 07 Skill Catalog; source issues and requirements from the unmodified baseline. Read only the entries relevant to the task. This summary does not supersede approved requirements.

## Boundaries

- Candidate checks: Test postfilter, contextbudget en ontbrekende kennis.
- Candidate exclusions: Geen filtercontrole aan het LLM delegeren.
- Activation: Bij semantic retrieval, postfiltering, context assembly en bronmapping.
- Example: ISS-034 postfilters vector hits and distinguishes empty results from provider failure; ISS-035 builds the bounded context.

## Representative baseline items

### ISS-034 — Bouw retrievalservice met postfilter

- Baseline status: PROPOSED; approval: NOT_REVIEWED
- Components: CMP-011
- Functions: FN-QST-04
- Requirements: FR-008, NFR-001, SEC-003
- Dependencies: ISS-021, ISS-023, ISS-025
- Open decisions: none on issue (check prerequisites)
- Planned tests: TC-008, TC-NFR-001, TC-SEC-003
- Acceptance:
  - Vraagembedding en vectorquery gebruiken goedgekeurde scope; hits worden op tuple, profile en actuele scope gecontroleerd.
  - Max K bruikbare hits; lege hits ≠ provideruitval; geen onbevoegde inhoud in context.

### ISS-035 — Maak begrensde context en bronmapping

- Baseline status: PROPOSED; approval: NOT_REVIEWED
- Components: CMP-012
- Functions: FN-SRC-02, FN-SRC-04, FN-SRC-05
- Requirements: FR-009, SEC-004
- Dependencies: ISS-007
- Open decisions: none on issue (check prerequisites)
- Planned tests: TC-009, TC-SEC-004
- Acceptance:
  - Geautoriseerde hits krijgen unieke S1…Sn en contextbudget wordt afgedwongen.
  - Documenttekst/metadata zijn data; geen extra instructierechten, geen onbekende of verloren mappings.
