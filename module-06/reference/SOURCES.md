# Bronnen en herkomst

## Interne cursusbaseline

- Cursusoverzicht, module 06: n8n Workflows & AI Orchestration, 12 uur; de onderwerp- en eindproductlijst vormt de scope.
- Module 02: bestaande JS/Python-voorbeelden, RAG-orchestrator, chunking (500/100), documentdata, evaluatieset, schema en configuratie. Opgenomen in `baseline/module-02/`.
- Module 04: `backlog.json` (50 PROPOSED issues) en `planning-waves.json` uit het eerder geleverde pakket. De fixture wordt niet gewijzigd.
- Module 05: zes MCP-tools, JSON-toolcontracten, core, stdio-server en SDK-generatie. Opgenomen in `baseline/module-05/`.

De nieuwe `m06-*` / `m06_*` bestanden in de baseline-mappen zijn aanvullende adapters uit deze module; het overige hergebruikte materiaal behoudt zijn oorspronkelijke betekenis. De fixture-index uit module 06 is onafhankelijk van de vaste MCP-fixtures. Het HLD van de toekomstige v1.0 wordt niet als gerealiseerd beschouwd.

## Officiële externe documentatie

Geraadpleegd op 11 december 2026 voor productconcepten en configuratie. De exacte runtime is in deze exportomgeving niet uitgevoerd. De docent controleert de gekozen versie vooraf.

- [n8n — Install with Docker](https://docs.n8n.io/hosting/installation/docker/): containerinstallatie, volume, versies (de pagina verwees naar de nieuwe Compose-handleiding; vermeldde stable 2.49.9).
- [n8n — Code node](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/): JavaScript/Python en verwerking in Code nodes.
- [n8n — Webhook](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.webhook/): test-/productie-URL, HTTP-verwerking.
- [n8n — Execute Sub-workflow](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.executeworkflow/): aanroepen van andere workflow, workflow-ID.
- [n8n — Error handling](https://docs.n8n.io/flow-logic/error-handling/): Error Trigger, workflowinstellingen en execution debugging.
- [n8n — Export and import](https://docs.n8n.io/workflows/export-import/): JSON-export, credentialreferenties en veiligheidscontrole.
- [n8n — Documentatie](https://docs.n8n.io/): nodecatalogus, AI, MCP, evaluatie en datamapping; gebruik de documentatie passend bij jouw versie.

De didactische voorbeelden, lokale contracten, reviewstate machine, n8n-JSON-bestanden en SVG's zijn voor deze cursus gemaakt. De officiële bronnen ondersteunen de algemene productconcepten; ze valideren niet automatisch onze specifieke workflowbestanden.
