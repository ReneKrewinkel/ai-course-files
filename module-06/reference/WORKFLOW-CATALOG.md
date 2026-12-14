# Workflowcatalogus — Module 06

Alle 21 JSON-bestanden zijn inactief. De structurele controle is uitgevoerd; daadwerkelijke n8n-import en executions zijn gepland, niet uitgevoerd. Logische WF-ID’s zijn niet hetzelfde als n8n-installatie-ID’s.

## WF-00 — Eerste workflow

[Importbestand](../workflows/wf-00.json) · 3 nodes · mode: `fixture`

Manual Trigger, Code node en items zonder netwerk.

**Configuratie:** Geen; start de fixture-containers.

## WF-01 — Branching en Merge

[Importbestand](../workflows/wf-01.json) · 7 nodes · mode: `fixture`

Valideer twee vaste items, routeer ze en voeg beide takken samen.

**Configuratie:** Gebruik de twee meegeleverde items zodat beide takken data krijgen.

## WF-01B — Loop Over Items

[Importbestand](../workflows/wf-01b.json) · 5 nodes · mode: `fixture`

Batches van één: demonstratie gecontroleerde serie van read-only calls.

**Configuratie:** Laat Reset uit. Loop-uitgang 1 voert de request uit; Done-uitgang 0 levert alle resultaten.

## WF-02 — Documentindexering fixture

[Importbestand](../workflows/wf-02.json) · 3 nodes · mode: `fixture`

Vervang een fictieve documentversie via idempotente oefenservice.

**Configuratie:** Geen; start de fixture-containers.

## WF-03 — RAG fixture

[Importbestand](../workflows/wf-03.json) · 4 nodes · mode: `fixture`

Retrieval op lokale tekstwoorden en gecontroleerde bronverwijzingen.

**Configuratie:** Geen; start de fixture-containers.

## WF-04 — MCP tool preview

[Importbestand](../workflows/wf-04.json) · 3 nodes · mode: `fixture`

Gebruik rechtstreeks de module-05 toolcore; geen MCP-protocol.

**Configuratie:** Geen; start de fixture-containers.

## WF-05 — GitHub issue analyse fixture

[Importbestand](../workflows/wf-05.json) · 3 nodes · mode: `fixture`

Lees de voorgestelde issue-baseline uit module 04 zonder wijzigingen.

**Configuratie:** Geen; start de fixture-containers.

## WF-06A — Maak reviewvoorstel

[Importbestand](../workflows/wf-06a.json) · 3 nodes · mode: `fixture`

Maak een voorstel met digest en vervaltijd; geen productbesluit.

**Configuratie:** Geen; start de fixture-containers.

## WF-06B — Menselijke beslissing

[Importbestand](../workflows/wf-06b.json) · 3 nodes · mode: `fixture`

Docent kiest expliciet een bestaand voorstel en approve/reject.

**Configuratie:** Docent: vul proposalId en digest in uit WF-06A; selecteer een Header Auth credential met naam X-Review-Token en de lokale LAB_REVIEW_TOKEN. Gebruik dezelfde labservice. Pas decision bewust aan.

## WF-07 — Documentatieconcept

[Importbestand](../workflows/wf-07.json) · 3 nodes · mode: `fixture`

Genereer Markdown uit werkelijk aanwezige requirement- en test-ID’s, zonder succesclaims.

**Configuratie:** Geen; start de fixture-containers.

## WF-08 — Agentic development orchestrator

[Importbestand](../workflows/wf-08.json) · 6 nodes · mode: `fixture`

Beslis op een gecontroleerde approval gate; voer nooit codewijzigingen uit.

**Configuratie:** Vul proposalId en digest uit WF-06A in, test vóór en na WF-06B. Productissues blijven PROPOSED.

## WF-09 — Webhook REST oefening

[Importbestand](../workflows/wf-09.json) · 4 nodes · mode: `fixture`

Ontvang JSON en geef het gecontroleerde fixtureantwoord terug.

**Configuratie:** Gebruik Listen for test event; POST naar http://localhost:5678/webhook-test/m06-rag. Alleen lokaal, geen productiepublicatie.

## WF-10 — Error workflow

[Importbestand](../workflows/wf-10.json) · 2 nodes · mode: `fixture`

Maak een minimale foutmelding zonder payload of credentials.

**Configuratie:** Selecteer deze workflow als Error workflow in de instellingen van WF-11. Een handmatig gestarte fout triggert doorgaans geen Error Trigger; test met de webhooktrigger in WF-11.

## WF-11 — Gesimuleerde 503

[Importbestand](../workflows/wf-11.json) · 3 nodes · mode: `fixture`

Faal doelbewust, inspecteer executions en koppel WF-10.

**Configuratie:** Stel WF-10 als Error workflow in. Publiceer/activeer uitsluitend lokaal voor de test van een automatische execution; POST naar /webhook/m06-failure. Zet daarna weer uit. De test-URL kan gebruikt worden voor debugging.

## WF-12 — Subworkflow normalize

[Importbestand](../workflows/wf-12.json) · 2 nodes · mode: `fixture`

Normalisatie als herbruikbaar workflowcontract.

**Configuratie:** Importeer eerst; controleer trigger Input data mode: Accept all data; pas caller WF-12B aan.

## WF-12B — Subworkflow caller

[Importbestand](../workflows/wf-12b.json) · 3 nodes · mode: `fixture`

Roept de geïmporteerde WF-12 aan en wacht op het resultaat.

**Configuratie:** Selecteer WF-12 in de Execute Sub-workflow node na import; ververs de inputs; voer alle inkomende data door.

## WF-13 — GitHub read-only HTTP

[Importbestand](../workflows/wf-13.json) · 3 nodes · mode: `optional-github`

Lees maximaal vijf openbare GitHub issues; geen schrijfoperatie.

**Configuratie:** Optioneel: internet vereist; gebruik alleen openbare issues of goedgekeurde repo. Koppel een read-only credential als je een eigen private repo gebruikt.

## WF-L01 — Live Qdrant indexering

[Importbestand](../workflows/wf-l01.json) · 3 nodes · mode: `optional-live`

Indexeer zes vaste openbare NovaTech-fixtures met echte embeddings.

**Configuratie:** Start docker compose --profile live-py up -d --build. Stel OpenAI key en embeddingmodel in. Gebruik live-javascript voor de JS-variant. Geen automatische retries.

## WF-L02 — Live RAG

[Importbestand](../workflows/wf-l02.json) · 4 nodes · mode: `optional-live`

Gebruik de echte module-02 retrieval, generation en bronvalidatie.

**Configuratie:** Voer WF-L01 eerst uit op dezelfde service. Gebruik live-javascript voor JS; betaalde API-aanroepen.

## WF-L03 — Live MCP stdio bridge

[Importbestand](../workflows/wf-l03.json) · 3 nodes · mode: `optional-live`

HTTP naar de adapter; echte SDK-sessie via stdio naar module 05.

**Configuratie:** Start live-py of live-js profiel (voor MCP fixture geen OpenAI-key vereist). De bridge is een HTTP-adapter, geen MCP HTTP-server.

## WF-L04 — Begrensde AI-agent met MCP

[Importbestand](../workflows/wf-l04.json) · 6 nodes · mode: `optional-live`

Model kiest één read-only tool; n8n voert plan, policy, MCP-aanroep en generatie in vaste volgorde uit.

**Configuratie:** Start live-py of live-js profiel met OpenAI API-key. Maximaal twee modelaanroepen, één toolcall; geen retry. De toolserver bevat vaste originele module-05-fixtures.
