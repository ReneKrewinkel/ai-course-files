# Validatie — Module 08

## Daadwerkelijk uitgevoerde lokale controles

Omgeving: Node.js v22.16.0, Python 3.13.5. De oefeningen vereisen geen netwerkverbinding. De onderstaande resultaten zijn uitsluitend van toepassing op de exportversie van deze cursusartefacten.

| Controle | Resultaat |
|---|---|
| JavaScript unit tests | 82/82 PASS |
| Python unit tests | 82/82 PASS |
| Gedeelde cases — resultaatpariteit | 61/61 identiek |
| Standalone S12 scripts | 6/6 JS en 6/6 Python |
| Libraryvalidatie | 21/21 Skills; 50/50 issuekoppelingen, beide talen |
| Negatieve CLI-mutatie | 2/2 BLOCKED (regel- en digestmismatch) |
| Full YAML parse (PyYAML) + naam/metadata-controle | 21/21 |
| Volledige JSON Schema-validatie (jsonschema, Draft 2020-12) | 21/21 cursuscontracten |
| Baseline-bestanden byte-identiek met module 07 | 64/64 |
| Hergebruikte selectorbestanden byte-identiek | 2/2 |
| Mapping-ID's behouden | 42 requirements, 17 componenten, 64 functies, 50 issues, 6 tools, 21 workflows |
| JavaScript syntax | 8/8 |
| Python compile | 8/8 |
| JSON parse | 70/70 |
| SVG XML en rasterisatie | 43/43, inclusief 17 nieuwe |
| Nieuwe SVG's visueel gecontroleerd | 17/17 via gerenderd overzicht |
| Relatieve Markdown-links (exclusief externe links en codefences) | 246/246 op controlepunt |

## Werkelijke bewijsbestanden

- [JavaScript tests](validation/javascript-tests.txt)
- [Python tests](validation/python-tests.txt)
- [JavaScript library](validation/javascript-library.json) en [Python library](validation/python-library.json)
- [JavaScript parity](validation/javascript-parity.json) en [Python parity](validation/python-parity.json)
- [CLI mutation test](validation/mutation-test.json)
- [S12 JavaScript script](validation/javascript-skill-script.json) en [S12 Python script](validation/python-skill-script.json)
- [Samenvatting](validation/summary.json)

De unit tests omvatten de 61 gedeelde testgevallen plus 21 controles van de referentie-Skills per taal. De standalone scriptchecks en negatieve CLI-mutaties zijn afzonderlijke controles. De `synthetic-report.json` fixture is niet echt testbewijs. De libraryvalidators verifiëren structuur en gemelde evidencevorm, niet authenticiteit, inhoudelijke kwaliteit of agentgedrag. De course-frontmatterparser en schemahelper ondersteunen alleen een beperkte subset van de standaarden; de volledige contracten zijn in de exportomgeving aanvullend met PyYAML/jsonschema gecontroleerd. De officiële skills-ref CLI is niet uitgevoerd.

## Niet uitgevoerd / open

- Geen live modelcalls of vergelijking van gedrag met/zonder Skill. Dit hoort bij module 09.
- Geen officiële host-specifieke discovery-, permissie- of Skill-runtime-integratietests.
- Geen live MCP-, Qdrant-, GitHub- of n8n-integratie.
- Geen producttests TC-006, TC-NFR-007 of andere producttestresultaten. Productstatus blijft ongewijzigd.
- De afzonderlijke Docusaurus-uitbreiding heeft een eigen validatierapport. Structurele controles zijn niet hetzelfde als een browser- of productiebuild.

Alle 21 Skills blijven DRAFT. Deze status wordt niet door de validators gewijzigd.
