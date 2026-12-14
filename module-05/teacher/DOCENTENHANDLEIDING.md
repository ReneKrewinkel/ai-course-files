# Docentenhandleiding — Module 05

## Doel

De student moet het protocol en verantwoordelijkheden begrijpen, niet alleen een bestaande server installeren. Leg de nadruk op het verschil tussen modelvoorstel, toestemming, protocoltransport en domeinactie. Gebruik uitsluitend de openbare fictieve NovaTech-data.

## Voorbereiding

1. Installeer Node.js LTS, Python 3.12+, officiële SDK v1 en een gecontroleerde Inspector-versie op de lesmachines.
2. Leg exacte dependencyversies vast. Draai beide unit suites en voer protocoltests vooraf uit; pas SDK-compatibiliteitsproblemen in een geregistreerde wijziging aan.
3. Bereid een tijdelijke lokale Qdrant-instance met loopbackbinding voor en controleer de gekozen API-versie. Gebruik een toegestaan API-project met kostenlimieten.
4. Bereid een read-only GitHub-oefenrepository voor. Controleer tokenrechten buiten MCP.
5. Bij netwerkblokkade: voer coretests uit, laat protocolberichten op papier analyseren, maar markeer live tests BLOCKED.

## Tijdsplanning

| Blok | Lessen | Minuten | Werkvorm |
|---|---|---:|---|
| 1 | 5.1–5.6 | 155 | Theorie, diagrammen, kleine oefeningen |
| 2 | 5.7–5.8 | 45 | Installatie, discovery, debugging |
| 3 | 5.9–5.11 | 130 | JS/Python en resources/prompts |
| 4 | 5.12–5.14 | 125 | RAG, GitHub en beveiliging |
| 5 | 5.15 | 25 | Kennistoets en demo |
| | Totaal | 480 | Exclusief pauzes |

Voor grotere groepen organiseert de docent demo's parallel of tijdens blok 4. Extra tijd voor individuele beoordeling kan nodig zijn. De acht uur veronderstellen dat voorbeeldbestanden worden hergebruikt en dependencies vooraf zijn voorbereid.

## Demonstraties

- Laat eerst een corecall zonder SDK zien, daarna dezelfde call via Inspector.
- Laat `get_document(99)` afwijzen; bespreek verschil tussen protocolfout en domeinfout.
- Toon een vaste resource-URI en vraag waarom die geen bestandspad is.
- Laat een prompt ophalen zonder modelaanroep.
- Vergelijk fixture en RAG. Toon het mode-veld. Stop de demo-Qdrant en controleer de fout.
- Laat 100 vakantiedagen met geldige bron structureel door de validator komen; controleer de inhoud handmatig.
- Laat zien dat een read-only hint geen securitygrens is.

## Mondelinge vragen

1. Waar zit de MCP-client? Wat doet de host?
2. Waarom is een function call niet hetzelfde als MCP?
3. Waarom is stdout gereserveerd?
4. Hoe komt de toolcatalogus in beide servers terecht?
5. Waarom worden resultaten na retrieval nog gecontroleerd?
6. Waarom is een geldige bron geen bewijs van waarheid?
7. Wat is het verschil tussen fixture-status en productjobstatus?
8. Wat moet worden toegevoegd vóór remote deployment?
9. Welke HLD-issues zijn door deze oefening nog niet gerealiseerd?
10. Hoe weet je dat een test echt is uitgevoerd?

## Beoordeling

Zie BEOORDELING.md en DEFINITION-OF-DONE.md. Beoordeel bewijs, niet alleen de zichtbare demo. Geen protocol- of productclaim op basis van unit tests. Een geblokkeerde verplichte test wordt ingehaald voordat M04 definitief wordt afgetekend.
