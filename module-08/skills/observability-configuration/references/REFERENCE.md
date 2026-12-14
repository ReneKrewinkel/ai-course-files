# S16 — Focused implementation references

Status: DRAFT. Source: module 07 Skill Catalog; source issues and requirements from the unmodified baseline. Read only the entries relevant to the task. This summary does not supersede approved requirements.

## Boundaries

- Candidate checks: Controleer ontbrekende config en redactie.
- Candidate exclusions: Geen prompts, tokens of documenten loggen.
- Activation: Bij omgevingsvariabelen, configuratievalidatie, foutmapping en operationele logging.
- Example: ISS-009 covers provider configuration; ISS-013 covers minimal audit events. Do not log full request payloads.

## Representative baseline items

### ISS-009 — Configureer veilige provider- en applicatieconfiguratie

- Baseline status: PROPOSED; approval: NOT_REVIEWED
- Components: CMP-016
- Functions: FN-AUD-01
- Requirements: NFR-004, SEC-005
- Dependencies: ISS-001, ISS-003, ISS-007
- Open decisions: none on issue (check prerequisites)
- Planned tests: TC-NFR-004, TC-SEC-005
- Acceptance:
  - Secrets uitsluitend via beschermde configuratie; ontbrekende config faalt veilig.
  - Dummy-secret verschijnt niet in repo, prompts, buildoutput of normale logs; scan opgenomen.

### ISS-013 — Bouw minimale auditregistratie

- Baseline status: PROPOSED; approval: NOT_REVIEWED
- Components: CMP-016
- Functions: FN-AUD-01, FN-AUD-02
- Requirements: FR-017, SEC-005, SEC-009
- Dependencies: ISS-009, ISS-010
- Open decisions: none on issue (check prerequisites)
- Planned tests: TC-017, TC-SEC-005, TC-SEC-009
- Acceptance:
  - Event bevat alleen request-ID, actor indien beschikbaar, actie, uitkomst en tijd.
  - Verplichte auditfout blokkeert of wordt herstelbaar vastgelegd; geen volledige prompts of secrets.
