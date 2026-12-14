# S18 — Focused implementation references

Status: DRAFT. Source: module 07 Skill Catalog; source issues and requirements from the unmodified baseline. Read only the entries relevant to the task. This summary does not supersede approved requirements.

## Boundaries

- Candidate checks: Test discovery, schema en deny-cases.
- Candidate exclusions: Geen impliciete write-permission.
- Activation: Bij discovery, MCP-toolcalls, inputschema’s, resources en gecontroleerde transportintegratie.
- Example: search_knowledge accepts a query and optional limit 1–6 in module 05; a fictional delete tool must be denied.

## Representative baseline items

## Module 05 tool contracts (through M06 snapshot)

- `search_knowledge` — Zoek openbare oefendocumenten; geen feitelijke garantie.
- `get_document` — Lees uitsluitend een bekend openbaar document.
- `get_document_sources` — Geef de bronidentificatie van een openbaar document.
- `get_index_status` — Geef de fixture-indexstatus, niet de productjobstatus.
- `validate_response` — Controleer vorm en bronlidmaatschap; geen waarheidscontrole.
- `get_collection_info` — Geef openbare metadata van de oefencollectie.

The full tool schemas are included in [tool-contracts.json](tool-contracts.json).
