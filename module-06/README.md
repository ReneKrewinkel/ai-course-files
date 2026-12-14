# Module 06 — n8n Workflows & AI Orchestration

**12 uur • 18 lessen • JavaScript en Python • Knowledge Assistant Workflow Library v0.6**

Start met [MODULE-06.md](MODULE-06.md). Het lesdocument bevat theorie, oefeningen, stapsgewijze nodeconfiguratie, beoordelingscriteria en volledige broncodebijlagen. Alle illustraties zijn lokale SVG-bestanden.

## Starten

1. Installeer Docker met Compose. Maak `.env` vanuit `.env.example` en genereer afzonderlijke willekeurige waarden voor `N8N_ENCRYPTION_KEY` en `LAB_REVIEW_TOKEN`.
2. Start vanuit deze map: `docker compose config --quiet` en `docker compose up -d`.
3. Open `http://127.0.0.1:5678` en maak een lokaal owner-account.
4. Importeer eerst `workflows/wf-00.json`. De [workflowcatalogus](reference/WORKFLOW-CATALOG.md) geeft alle configuratievoorwaarden en links.
5. Begin in fixture-mode. Voor de optionele live-profielen: volg lessen 6.10–6.12. Gebruik uitsluitend openbare fictieve data. De live-modus kan API-kosten veroorzaken.

## Offline validatie zonder Docker

```bash
node --test examples/javascript/service-core.test.mjs
(cd examples/python && python -B -m unittest -v test_service_core)
python -B validation/test_http.py
node --test validation/test_workflows.mjs
```

Op Windows voer je de Python-test vanuit de map `examples/python` uit en ga je daarna terug naar de hoofdmap. In de exportomgeving zijn deze offline controles uitgevoerd. Docker en n8n zijn daar niet aanwezig; de workflowimport en echte MCP/RAG/GitHub-uitvoering moeten nog worden getest. Zie [VALIDATION.md](VALIDATION.md).

## Inhoud

- `svg/`: 26 zelfstandige technische illustraties.
- `workflows/`: 21 n8n-JSON-importbestanden; inactief, sommige vereisen configuratie na import.
- `examples/`: twee offline HTTP-services, unit tests en cursusfixtures.
- `baseline/`: hergebruikte voorbeelden uit module 02/05 plus optionele live-adapters.
- `reference/`: catalogus, contracten, security en bronvermelding.
- `templates/`: review-, test- en workflowformulieren.
- `teacher/`: lesrooster, kennistoets, antwoordmodel, beoordeling en Definition of Done.
- `validation/`: testharnassen en werkelijke testuitvoer.

De lokale services hebben afzonderlijke in-memory state. De module-04 backlog blijft `PROPOSED`. De echte MCP-server, fixturepreview en Qdrant-modus zijn expliciet onderscheiden. Dit is geen productieomgeving en geen implementatie van Knowledge Assistant v1.0.
