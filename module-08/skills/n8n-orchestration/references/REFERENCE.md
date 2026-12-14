# S19 — Focused implementation references

Status: DRAFT. Source: module 07 Skill Catalog; source issues and requirements from the unmodified baseline. Read only the entries relevant to the task. This summary does not supersede approved requirements.

## Boundaries

- Candidate checks: Test branching, retries, limieten en approval.
- Candidate exclusions: Geen onbeperkte agent-loop of productieactivatie.
- Activation: Bij n8n workflow-ontwerp, nodes, error flows, approval gates en deploymentvoorstellen.
- Example: WF-08 is a proposed orchestrator. Offline simulations do not prove n8n execution or grant production permission.

## Representative baseline items

## Module 06 workflow contracts

- `WF-00` — Manual Trigger; PROPOSED_STATIC_VALIDATED
- `WF-01` — Manual Trigger; PROPOSED_STATIC_VALIDATED
- `WF-01B` — Manual Trigger; PROPOSED_STATIC_VALIDATED
- `WF-02` — Manual Trigger; PROPOSED_STATIC_VALIDATED
- `WF-03` — Manual Trigger; PROPOSED_STATIC_VALIDATED
- `WF-04` — Manual Trigger; PROPOSED_STATIC_VALIDATED
- `WF-05` — Manual Trigger; PROPOSED_STATIC_VALIDATED
- `WF-06A` — Manual Trigger; PROPOSED_STATIC_VALIDATED
- `WF-06B` — Manual Trigger (reviewer); PROPOSED_STATIC_VALIDATED
- `WF-07` — Manual Trigger; PROPOSED_STATIC_VALIDATED
- `WF-08` — Manual Trigger; PROPOSED_STATIC_VALIDATED
- `WF-09` — Webhook POST (test); PROPOSED_STATIC_VALIDATED
- `WF-10` — Error Trigger; PROPOSED_STATIC_VALIDATED
- `WF-11` — Webhook POST (lokale test); PROPOSED_STATIC_VALIDATED
- `WF-12` — Sub-workflow trigger; PROPOSED_STATIC_VALIDATED
- `WF-12B` — Manual Trigger; PROPOSED_STATIC_VALIDATED
- `WF-13` — Manual Trigger (optioneel); PROPOSED_STATIC_VALIDATED
- `WF-L01` — Manual Trigger (optioneel); PROPOSED_STATIC_VALIDATED
- `WF-L02` — Manual Trigger (optioneel); PROPOSED_STATIC_VALIDATED
- `WF-L03` — Manual Trigger (optioneel); PROPOSED_STATIC_VALIDATED
- `WF-L04` — Manual Trigger (optioneel); PROPOSED_STATIC_VALIDATED

See [workflow-contracts.json](workflow-contracts.json). Runtime test status remains unexecuted where stated.
