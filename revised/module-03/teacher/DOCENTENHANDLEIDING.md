# Docentenhandleiding — Module 03

## Doel van de module

De student leert eerst ontwerpen en pas daarna implementeren. De belangrijkste vaardigheid is samenhang: een requirement heeft betekenis, wordt door één of meerdere componenten gerealiseerd, heeft een toetsbaar contract en moet later met bewijs gevalideerd kunnen worden. Gebruik de RAG proof-of-concept uit module 2 als technisch uitgangspunt, maar laat studenten expliciet aangeven welke tekortkomingen een productiegericht ontwerp moet oplossen.

## Lesindeling — vier dagdelen van drie uur

| Dagdeel | Lessen/activiteiten | Minuten |
|---|---|---:|
| 1 — Analyse | 3.1 (30), 3.2 (35), 3.3 (35), 3.4 (35), 3.5 (45) | 180 |
| 2 — Architectuur | 3.6 (45), 3.7 (45), 3.8 (50), eerste 40 min 3.9 | 180 |
| 3 — Data en security | resterende 15 min 3.9, 3.10 (60), 3.11 (35), 3.12 (50), eerste 20 min 3.13 | 180 |
| 4 — Review en afronding | resterende 25 min 3.13, 3.14 (50), 3.15 (80), 3.16 (25) | 180 |
| **Totaal** | | **720** |

De 80 minuten voor de eindopdracht zijn bedoeld om tijdens eerdere lessen ontwikkelde artefacten samen te voegen en te reviewen. De docent kan bij beginnende studenten extra projecttijd reserveren. Plan pauzes buiten de opgegeven 12 uur. Mondelinge demonstraties kunnen parallel of aansluitend plaatsvinden, afhankelijk van groepsgrootte.

## Voorbereiding

- Zorg dat de studenten module 1 en 2 hebben afgerond. Herhaal de verschillen tussen chunking, retrieval, generation en bronvalidatie.
- Open de referentie-HLD, requirementregister, componenttabel en diagrammen. Laat zien dat alle producttests nog NOT_EXECUTED zijn.
- Installeer Node.js en Python volgens module 1. De kernvoorbeelden werken zonder API-key of Qdrant. Voor Ajv en de optionele live review installeer de aangegeven dependencies. Gebruik alleen een door de organisatie goedgekeurd model en synthetische data.
- Maak kopieën van het referentieontwerp voor de oefeningen. Bewaar een onveranderde baseline. Laat studenten zelf een ontwerpversie en reviewlog bijhouden.
- Test de voorbeeldscripts in beide programmeertalen vóór de les. De tests in dit pakket hebben uitsluitend betrekking op onderwijsvoorbeelden.

## Demonstraties

| Demonstratie | Doel | Waarneming |
|---|---|---|
| Vage opdracht 'bouw een chatbot' | Probleemanalyse leren | Technische oplossing is niet hetzelfde als behoefte |
| p95-voorbeeld | Meetbare NFR's | Maximum verandert terwijl p95 gelijk kan blijven |
| Contract met spaties | Schema versus businessregel | Schema alleen kan geldig zijn |
| Lifecycle-overgang | Status versus daadwerkelijk effect | uploaded → indexed is niet toegestaan zonder verwerking |
| Staged generation | Versie-invariant | Oude versie blijft actief tot verificatie |
| Employee-role | Autorisatie | Geldige vraag is geen toegang tot admin-data |
| Traceabilityfixture | Dekking versus bewijs | 75%, daarna 100% geplande dekking |
| Ontbrekende HLD-sectie | Structurele validatie | Validator faalt; inhoudelijke review blijft nodig |
| Reviewfixture | Menselijke beoordeling | AI-bevinding is geen formele beslissing |

## Groepsreview

Verdeel studenten in groepen van vier. Wijs de rollen product owner, architect, security reviewer en QA toe. Laat de architect een ontwerp toelichten. Product owner controleert doel en scope, security controleert trust boundaries en toegangsregels, QA controleert criteria en traceability. Registreer minimaal vijf bevindingen met ernst, concrete verwijzing, advies en eigenaar. Wissel daarna rollen.

Gebruik optioneel een live AI-review van dezelfde fictieve kopie. Vergelijk de resultaten met de menselijke review. Bespreek gemiste bevindingen, onterechte suggesties en tegenstrijdige adviezen. De docent beslist samen met de student welke wijzigingen terecht zijn.

## Veelvoorkomende misverstanden

| Misverstand | Correctie |
|---|---|
| De PoC draait, dus de architectuur is klaar. | Een PoC bewijst haalbaarheid, niet beheerbaarheid of veiligheid. |
| HLD betekent een lijst frameworks. | Hoofdverantwoordelijkheden, contracten en grenzen zijn belangrijker. |
| Iedere component is een microservice. | Logische modulariteit en deployment zijn verschillende perspectieven. |
| Het model bepaalt of een gebruiker admin is. | Identiteit en rechten komen uit geverifieerde servercontext. |
| De actieve vectorpunten worden bepaald door het model. | Metadata en autorisatie bepalen de actieve scope. |
| 202 betekent indexering is afgerond. | 202 is geaccepteerd werk; status volgt via job. |
| Een versie is hetzelfde als een generatie. | Inhoud kan onveranderd blijven terwijl index opnieuw wordt opgebouwd. |
| De update mag eerst alle oude points verwijderen. | Staging + gecontroleerde activatie voorkomt verlies van actieve versie. |
| JSON is geldig, dus het antwoord klopt. | Structurele en inhoudelijke validatie zijn verschillend. |
| 100% traceability betekent alle tests geslaagd. | Het betekent in dit voorbeeld alleen dat alle eisen aan geplande tests gekoppeld zijn. |
| De AI-review heeft geen blockers, dus ontwerp is approved. | Alleen een bevoegde menselijke reviewer mag formeel goedkeuren. |

## Mondelinge beoordeling

Laat de student gedurende minstens vijf minuten zelfstandig uitleggen hoe het ontwerp werkt. Kies daarna vragen uit de volgende lijst:

1. Waarom maakt de PoC uit module 2 een volledig HLD niet overbodig?
2. Wat is het verschil tussen een stakeholder en een gebruikersrol?
3. Welke functionaliteit valt bewust buiten scope?
4. Wat is het verschil tussen FR-008 en CMP-011?
5. Welke meetcondities zijn nodig bij NFR-001?
6. Waarom is een modular monolith passend als eerste ontwerpvoorstel?
7. Wat is het verschil tussen HTTP 200 en HTTP 202?
8. Waarom bewaren we een actieve generation-ID in metadata?
9. Wat gebeurt er wanneer een worker gedeeltelijk heeft geüpsert en crasht?
10. Waarom moet toegang dicht blijven bij delete_failed?
11. Waarom is egressbeleid ook bij embeddings van toepassing?
12. Wat kan JSON Schema niet controleren?
13. Wat bewijst 100% geplande traceabilitydekking?
14. Waarom mag AI een ADR niet automatisch goedkeuren?
15. Welke informatie heeft een agent nodig voor het implementeren van één chunker-issue?

## Beoordelingsbeleid

Gebruik de afzonderlijke rubric en het beoordelingsformulier in BEOORDELING.md. Kennistoets: 20 vragen, 15 correct vereist. Gewogen eindcijfer: voorgesteld minimum 5,5, plus verplichte voorwaarden. Een student kan geen voldoende krijgen voor een onveilig ontwerp dat kritieke toegangscontrole weglaat, testbewijs verzint of niet zelfstandig kan worden toegelicht.

De voortgangsmeting M03 wordt pas na module 4 formeel afgenomen. Module 3 is een ontwerpmijlpaal. Productieacceptatie is niet het doel van deze les. Open productievragen zijn aanvaardbaar wanneer ze expliciet zijn beschreven en de betreffende implementatie of release blokkeren.
