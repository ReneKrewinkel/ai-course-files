# Validatierapport — Module 06

## Uitgevoerde controles

| Controle | Werkelijk resultaat | Evidence |
|---|---|---|
| JavaScript fixture-core unit tests | 47/47 PASS | [javascript-tests.txt](validation/javascript-tests.txt) |
| Python fixture-core unit tests | 47/47 PASS | [python-tests.txt](validation/python-tests.txt) |
| Lokale HTTP-service scenario's | 29 per taal, 58 checks PASS; outputpariteit behalve `expiresAt` | [http-tests.txt](validation/http-tests.txt) |
| Workflowstructurele en Code-node tests | 40/40 PASS: 21 workflowgraphs + 19 transformatietests | [workflow-tests.txt](validation/workflow-tests.txt) |
| JavaScript syntax | Alle .js en .mjs bestanden gecontroleerd | `node --check` |
| Python syntax | Alle .py bestanden gecontroleerd | `ast.parse` |
| JSON | 35 bestanden geparsed | Python json |
| YAML | YAML syntax gecontroleerd met PyYAML (geen Docker Compose-runtime). | `compose.yaml` |
| SVG | 26/26 XML-validatie en rasterisatie geslaagd | ElementTree + CairoSVG |
| Baseline | 97 hergebruikte bestanden/kopieën byte-identiek aan de eerdere ZIP-bronnen | Vergelijking ZIP-inhoud |
| Relatieve Markdown-links | 120/120 lokale verwijzingen aanwezig | Bestandspaden |
| ZIP | Integriteit gecontroleerd | `ZipFile.testzip()` |

## Reproduceren

Zie de testcommando's in [README.md](README.md). De workflowtestharnas voert gewone Code-node JavaScript uit met een lokale `$input`-adapter. Dit test geen echte n8n-runtime, item linking of credentialbeheer. De HTTP-scenariotest is één geautomatiseerde integratietest die 58 verzoeken controleert (29 per taal), geen 58 afzonderlijke unit tests.

## Niet uitgevoerd / open

- Docker en n8n waren niet beschikbaar in de exportomgeving. Import, nodeversiecompatibiliteit, sub-workflowbinding, daadwerkelijke execution van IF/Merge/Loop/Webhook/Error Trigger, Header Auth en live workflow-run zijn **NOT EXECUTED**. De 21 JSON-bestanden zijn importvoorstellen; de docent controleert en corrigeert eventuele versieverschillen.
- Optionele Dockerfiles zijn niet gebouwd; exacte SDK-resolutie en runtime-image-tags zijn nog te bevestigen.
- Echte MCP-protocolsessie, live OpenAI- en Qdrant-API, live GitHub-read en native AI Agent node zijn **NOT EXECUTED**.
- Alle 36 verplichte runtime-scenario's en acht optionele live-scenario's in [TEST-CASES.md](templates/TEST-CASES.md) staan open. Offline tests vervangen die niet.
- Geen producttests uit het HLD van module 03 zijn door deze oefening geslaagd verklaard.

## Bekende beperkingen en keuzes

De 12 uur studiebelasting veronderstelt het gebruik van referentiemateriaal en voorbereidende downloads. Workflowexports worden inactief aangeboden. Live-workflows gebruiken standaard de Python-adapter; wijzig expliciet de servicenaam voor JavaScript. Beide labservices hebben eigen vluchtige state. De fixture-zoeker gebruikt woordoverlap, niet embeddings. De MCP-preview is directe core-dispatch; de optionele live bridge maakt een echte stdio-sessie. Het reviewtoken demonstreert scopecontrole, geen productie-identiteit of volledige RBAC. Approval geldt uitsluitend voor het oefenplan. De live indexering is beperkt tot een vast openbaar corpus en stabiele point-ID's, niet de transactionele lifecycle van het toekomstige product. De lokale HTTP-services zijn didactische voorbeelden, niet bedoeld voor publieke toegang. De workflow as code methode gebruikt handmatige JSON-export en Git; er wordt geen betaalde source-controlfunctie vereist. Model- en SDK-instellingen volgen de eerdere cursusbaseline; daadwerkelijke toegang en kosten verschillen per API-project.
