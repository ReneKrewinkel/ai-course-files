# S17 — Focused implementation references

Status: DRAFT. Source: module 07 Skill Catalog; source issues and requirements from the unmodified baseline. Read only the entries relevant to the task. This summary does not supersede approved requirements.

## Boundaries

- Candidate checks: Leg dataset, condities, meetmethode en ruwe resultaten vast.
- Candidate exclusions: Geen onbewezen benchmarkclaims.
- Activation: Bij retrievalmetingen, groundedness, latency, throughput of capaciteit.
- Example: ISS-042 evaluates retrieval and generation; ISS-043 benchmarks latency and capacity. Neither follows from one passing answer.

## Representative baseline items

### ISS-042 — Realiseer retrieval- en generatie-evaluatie

- Baseline status: PROPOSED; approval: NOT_REVIEWED
- Components: CMP-011, CMP-014, CMP-015
- Functions: FN-QST-04, FN-ANS-03
- Requirements: NFR-014, NFR-008
- Dependencies: ISS-007, ISS-034, ISS-037, ISS-039
- Open decisions: none on issue (check prerequisites)
- Planned tests: TC-NFR-008, TC-NFR-014
- Acceptance:
  - Vaste dataset met bekende, onbekende, stale en verboden vragen; retrieval en generation apart meten.
  - Feitelijk fout antwoord met geldige bron telt niet als correct; versie, model en instellingen vastgelegd.

### ISS-043 — Bouw benchmark harness voor capaciteit en latency

- Baseline status: PROPOSED; approval: NOT_REVIEWED
- Components: CMP-010, CMP-011, CMP-015
- Functions: FN-QST-04, FN-QST-05
- Requirements: NFR-001, NFR-002, NFR-003
- Dependencies: ISS-007, ISS-024, ISS-029, ISS-039, ISS-042
- Open decisions: none on issue (check prerequisites)
- Planned tests: TC-NFR-001, TC-NFR-002, TC-NFR-003
- Acceptance:
  - Harness kan een pilotdataset van minstens 10.000 actieve chunks met één afgesproken profiel voorbereiden; benchmarkcondities vastgelegd.
  - Rapporteer p95 retrieval ≤2s en E2E ≤15s als doel; fouten, timeouts, max en afwijkingen apart, geen fictieve PASS.
