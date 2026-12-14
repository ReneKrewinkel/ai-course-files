# Module 04 — Functionele decompositie, User Stories & Issues

*Van softwarearchitectuur naar afgebakende, implementeerbare en toetsbare ontwikkeltaken.*

In module 01 maakten we een eenvoudige AI-applicatie. In module 02 breidden we deze uit met RAG en Qdrant. In module 03 brachten we de gewenste uiteindelijke software in kaart met een High Level Design (HLD). We weten nu onder andere dat de Knowledge Assistant documenten moet kunnen verwerken, dat gebruikers alleen toegestane kennis mogen terugvinden en dat een fout tijdens het indexeren nooit een oude versie onbedoeld mag vervangen.

Maar een HLD is nog geen lijst met uitvoerbare programmeeropdrachten. De instructie «bouw de Knowledge Assistant volgens het HLD» is voor een junior ontwikkelaar te groot. Voor een AI-agent is die opdracht eveneens te groot: het model moet dan te veel ontwerpbeslissingen, prioriteiten en ontbrekende details zelf invullen. Het risico is dat het delen overslaat, verantwoordelijkheden vermengt, onbedoeld bestaande functionaliteit verandert of zonder voldoende bewijs rapporteert dat het project gereed is.

In deze module brengen we daarom de software terug tot haar functionele bouwstenen. We onderzoeken de informatiebehoefte, tekenen wireframes, normaliseren gegevens en leggen de relaties tussen entiteiten vast. Daarna maken we basisflows, verdelen we functies over Application Structure Diagrams (ASD's) en werken we de interne werking van afzonderlijke functies uit in Program Structure Diagrams (PSD's). Uit dit ontwerp leiden we user stories, ontwikkelissues, dependencies en testbare acceptatiecriteria af.

**Decompose before implementation.**

## 1. Moduleprofiel

| Eigenschap | Beschrijving |
|---|---|
| Module | 04 |
| Doelgroep | Junior softwareontwikkelaars |
| Studiebelasting | 8 uur / 480 minuten, exclusief pauzes |
| Voorkennis | Module 01–03; functies, JSON, eenvoudige tests, RAG, HLD en requirements |
| Werkvorm | Theorie, visuele analyse, ontwerp, kleine codevoorbeelden en review |
| Methodieken | Informatieanalyse, normalisatie, ERD, basisflow, ASA, ASD, PSD |
| Programmeertalen | JavaScript en Python; functioneel gelijkwaardige ontwerpvoorbeelden |
| Technologie | Markdown, JSON, SVG, GitHub Issues (oefenrepository) |
| Praktijkproject | Knowledge Assistant v1.0, NovaTech (fictief) |
| Voortgangsmeting | M03 — HLD en development backlog |
| Eindproduct | Beoordeeld functioneel ontwerp en traceerbare, geprioriteerde issuebacklog |

## 2. Leerdoelen

Na succesvolle afronding kan de student:

1. Uitleggen waarom een architectuurontwerp nog niet voldoende is als programmeeropdracht.
2. Informatiebehoefte afleiden uit gebruikersrollen, schermen, rapporten, API-requests en outputs.
3. Wireframes gebruiken als analyseinstrument en iedere actie verbinden met de informatie die nodig is.
4. Herhalende gegevens herkennen en een eenvoudige dataset normaliseren naar 1NV, 2NV en 3NV.
5. Een ERD tekenen met entiteiten, attributen, primaire sleutels, vreemde sleutels en cardinaliteit.
6. Basisflows maken zonder interne programmabeslissingen en loops.
7. Functionele verantwoordelijkheden analyseren met ASA en verdelen over entiteitsgerichte ASD's.
8. Een ASD tekenen met vier verticale lanes: View, Controller, Business Logic en Model.
9. Functiecontracten schrijven met expliciete input, output, foutgedrag en eigenaarschap.
10. Cross-ASD-delegatie onderscheiden van directe toegang tot andermans opslag.
11. De interne werking van functies specificeren met Nassi–Shneiderman-diagrammen (PSD).
12. Epics, features, user stories, technische enablers en concrete issues onderscheiden.
13. Acceptatiecriteria formuleren die met positieve en negatieve tests controleerbaar zijn.
14. Dependencies structureren als een directed acyclic graph (DAG), inclusief cycle detection.
15. Het verschil tussen Definition of Ready en Definition of Done toepassen.
16. Requirements, componenten, functies, issues, tests en later PR's/bewijs aan elkaar koppelen.
17. AI laten assisteren bij analyse zonder nieuwe requirements, besluiten of resultaten te laten verzinnen.
18. Zelfstandig toelichten waarom het functionele ontwerp een bruikbare basis is voor de latere agentic ontwikkelcyclus.

## 3. Lesprogramma

| Les | Onderwerp | Minuten |
|---|---|---:|
| 4.1 | Introductie tot functionele decompositie | 20 |
| 4.2 | Informatiebehoefte en wireframes | 30 |
| 4.3 | Normalisatie en Entity Relationship Diagrams | 40 |
| 4.4 | Basisflowcharts | 25 |
| 4.5 | Application Structure Analysis (ASA) | 25 |
| 4.6 | Application Structure Diagrams (ASD) | 45 |
| 4.7 | Entiteiten, functies en onderlinge afhankelijkheden | 35 |
| 4.8 | Program Structure Diagrams (PSD) | 40 |
| 4.9 | Van functies naar epics en user stories | 25 |
| 4.10 | GitHub-issues en acceptatiecriteria | 35 |
| 4.11 | Dependencies en uitvoeringsplanning | 30 |
| 4.12 | Definition of Ready, Definition of Done en traceability | 30 |
| 4.13 | AI-assisted decomposition | 25 |
| 4.14 | Eindopdracht — Knowledge Assistant development backlog | 55 |
| 4.15 | Kennistoets en beoordeling | 20 |
| | **Totaal** | **480** |

De studiebelasting blijft acht uur. Het volledige referentieontwerp en de backlog zijn als studiemateriaal meegeleverd. Studenten maken tijdens de les een representatieve doorsnede zelf, verbeteren de overige referentieartefacten en lichten hun keuzes toe. Het is niet realistisch om alle 50 issues en alle 64 functies binnen acht uur individueel vanaf nul te ontwerpen en bovendien de volledige software te implementeren. Implementatie volgt in module 11. Bij een traject waarin studenten de volledige ontwerpbaseline zelfstandig moeten produceren, is extra projecttijd nodig.

## 4. Uitgangspunt en brongebruik

Het oorspronkelijke referentie-HLD van module 03 (versie 0.2, onderwijsreferentie, PROPOSED) is ongewijzigd opgenomen onder [baseline/reference/HLD.md](baseline/reference/HLD.md). De bijbehorende 42 requirements, 17 componenten, vijf ADR's, contracten, risico's en geplande tests zijn eveneens opgenomen. Open de baseline voordat je begint.

De ASD-methodiek sluit aan op de eerder binnen dit cursusproject afgesproken combinatie van informatiebehoefte, wireframes, normalisatie, ERD, basisflow, ASA, ASD en PSD. De vier lanes zijn View, Controller, Business Logic en Model. Eén ASD heeft één primaire entiteit. Interne selecties en iteraties horen niet thuis in het ASD. De gebruikte functie-ID's, expliciete call-lijsten, backlogcontracten, validatiescripts en extra securityregels zijn aanvullingen voor deze opleiding. De eerder besproken Educom-bronpagina (`https://e-learning.educom.nu/essentials/decomposition/intro`) was bij deze uitwerking niet rechtstreeks bereikbaar; deze module claimt daarom geen letterlijke reproductie van die bron of haar diagrammen.

De referentie uit module 03 is een ontwerpvoorstel, geen goedgekeurde productiearchitectuur. Module 04 werkt open details uit als voorstellen en geeft beslisissues aan bevoegde personen. Alle producttests blijven `NOT_EXECUTED`. Alleen de in deze module opgenomen offline oefencode is lokaal getest (zie [VALIDATION.md](VALIDATION.md)).

# Deel A — Analyse en informatiemodellering

# Les 4.1 — Introductie tot functionele decompositie

## 4.1.1 Het probleem met een grote ontwikkelopdracht

Stel dat een opdrachtgever zegt:

> Ik wil een intelligente kennisassistent waarmee onze medewerkers antwoorden kunnen vinden in onze bedrijfsdocumenten.

Deze opdracht beschrijft een behoefte. De opdracht is nog niet voldoende om zelfstandig een systeem te bouwen. We weten niet precies welke documenten moeten worden ondersteund, wie welke informatie mag lezen, wat er moet gebeuren als informatie verandert, welke kwaliteit het antwoord moet hebben en hoe we kunnen aantonen dat de software werkt.

In module 03 hebben we deze vragen vertaald naar een HLD. We hebben 18 functionele requirements, 14 non-functionele requirements en 10 securityrequirements opgesteld. Daarmee weten we beter wat de software moet doen en welke randvoorwaarden gelden. Nu moeten we deze eisen omzetten in concrete functionaliteit.

Een AI-agent die het volledige HLD tegelijk krijgt, kan een plausibele implementatie maken. Plausibel is echter niet hetzelfde als correct. Wanneer een agent een fout maakt, willen we kunnen vaststellen welke functie, welke beslissing en welk testscenario daarbij betrokken zijn. Hoe groter de taak, hoe moeilijker het is om de impact van een wijziging te begrijpen.

Functionele decompositie verkleint die problemen. We splitsen functionaliteit op basis van verantwoordelijkheden, niet op basis van het aantal regels code dat een agent kan genereren.

## 4.1.2 Een eenvoudig voorbeeld

Een bibliotheek wil boeken kunnen uitlenen. We kunnen beginnen met een functie `manageLibrary()` die alles doet. Deze functie zou boeken zoeken, leden controleren, uitleentermijnen bepalen, beschikbaarheid veranderen en berichten versturen. Als al deze verantwoordelijkheden in één functie staan, is het lastig om een deel afzonderlijk te testen.

We splitsen de taak daarom op in bijvoorbeeld `findBook`, `verifyMember`, `checkAvailability`, `registerLoan` en `presentLoanConfirmation`. Iedere functie heeft een specifiek doel. `checkAvailability` mag bijvoorbeeld niet zelfstandig een nieuw lid aanmaken of een e-mail versturen. De functionele structuur maakt duidelijk welke informatie de functies ontvangen en opleveren.

Bij de Knowledge Assistant doen we hetzelfde. De applicatie heeft onder andere functies voor vragen ontvangen, toegang controleren, tekst in chunks verdelen, embeddings genereren, brongegevens koppelen en antwoorden valideren. Een functie die tekst verdeelt, hoeft niet te weten welke database gebruikt wordt of wie de gebruiker is. Een functie die toegang controleert, mag juist niet vertrouwen op wat een taalmodel over de gebruiker beweert.

## 4.1.3 Top-down en bottom-up

Top-down betekent dat we beginnen bij een probleem of globale functionaliteit en deze verder opdelen. Bottom-up betekent dat we afzonderlijke bouwstenen combineren tot grotere functionaliteit. We gebruiken beide:

- Top-down voor het analyseren van de opdracht en het identificeren van verantwoordelijkheden.
- Bottom-up voor het ontwerpen van kleine toetsbare functies en het later integreren van die functies.

De stappen zijn iteratief. Als we tijdens een PSD ontdekken dat noodzakelijke informatie ontbreekt in het ERD, moeten we de informatieanalyse herzien en de verandering documenteren. De oplossing is niet om de ontbrekende gegevens zomaar vanuit een willekeurige API op te halen.

## 4.1.4 De ontwikkelketen

![Van HLD naar backlog](svg/01-methodiek.svg)

| Artefact | Centrale vraag | Wat hoort er niet in? |
|---|---|---|
| HLD | Welke oplossing ontwerpen we en aan welke eisen voldoet deze? | Alle interne algoritmen en concrete programmeeropdrachten |
| Wireframe | Welke informatie en acties heeft een gebruiker nodig? | Vormgeving als doel op zich, ongedocumenteerde scope-uitbreiding |
| ERD | Hoe is informatie gestructureerd en gerelateerd? | Uitvoeringsvolgorde van functies |
| Basisflow | Welke activiteiten en informatie-uitwisseling zijn nodig? | IF/ELSE, loops en interne implementatie |
| ASA | Welke entiteit en verantwoordelijkheid horen bij een activiteit? | Programmeercode |
| ASD | Welke functies en lagen vormen de functionele applicatiestructuur per entiteit? | Selecties, iteraties, assignments, returns |
| PSD | Hoe werkt één afzonderlijke functie? | Volledige applicatiearchitectuur |
| User story | Welke waarde wil een actor bereiken? | Onnodige technische keuzes |
| Issue | Welke afgebakende werkzaamheden worden uitgevoerd? | Onbegrensde opdracht om alles op te lossen |
| Test | Hoe controleren we het resultaat? | Fictieve geslaagde resultaten |

De volgorde is didactisch. Een uitwerking kan terugkoppeling naar eerdere stappen nodig hebben. Verander een geaccordeerde requirement nooit stilzwijgend; schrijf een wijzigingsvoorstel en laat de consequenties beoordelen.

## 4.1.5 Wat is een functionele verantwoordelijkheid?

Een goede functionele verantwoordelijkheid heeft een naam die een activiteit beschrijft. `getDocumentStatus` zegt iets over wat de functie doet. `doStuff` zegt dat niet. We definiëren bovendien een contract: welke gegevens zijn nodig, welk resultaat verwachten we, welke side effects zijn toegestaan en wat gebeurt er bij ongeldige invoer?

Een kleine functie is niet noodzakelijk goed wanneer haar verantwoordelijkheden onduidelijk zijn. Tien functies die ieder op willekeurige plaatsen dezelfde database aanpassen, vormen geen betrouwbare decompositie. Andersom is een functie niet slecht omdat deze meerdere samenhangende stappen coördineert. Een orchestrator heeft juist de verantwoordelijkheid om een workflow te coördineren. De afzonderlijke taken blijven bij hun eigen functionele eigenaar.

### Oefening 4.1 — Herken de verantwoordelijkheid

Classificeer onderstaande functienamen als voldoende afgebakend, te breed of onduidelijk. Schrijf bij de ongeschikte functies een beter alternatief.

| Functienaam | Jouw beoordeling | Voorgestelde verbetering |
|---|---|---|
| `chunkText` | | |
| `handleEverything` | | |
| `getJobStatus` | | |
| `updateDocumentsAndSendMailAndAnswerQuestion` | | |
| `validateQuestion` | | |
| `processData` | | |

Beschrijf vervolgens vier functies die nodig zijn om een onbevoegde documentwijziging te voorkomen. Verwijs waar mogelijk naar de HLD-componenten CMP-001, CMP-002, CMP-003 en CMP-004.

**Controlepunt:** een student kan uitleggen waarom een component, functie en issue verschillende ontwerpbegrippen zijn. Niet iedere functie is een zelfstandig deploybare service; niet ieder component is één functie.

---

# Les 4.2 — Informatiebehoefte en wireframes

## 4.2.1 Begin met het resultaat dat iemand nodig heeft

We willen niet meteen databasevelden of programmeercode bedenken. Eerst onderzoeken we welke informatie een gebruiker nodig heeft om een taak uit te voeren. Een informatieresultaat kan een scherm zijn, maar ook een print, spreadsheet, download, API-response of statusmelding.

Bij een reserveringssysteem vraagt een gebruiker bijvoorbeeld niet om «een tabel reservations». De gebruiker wil weten welke reserveringen zijn gemaakt, op welke datum ze plaatsvinden, welke personen erbij horen en of er nog plaatsen beschikbaar zijn. Die informatiebehoefte bepaalt welke gegevens het systeem moet beheren. De technische opslag volgt later.

Voor Knowledge Assistant v1.0 zijn er twee primaire actoren: medewerker en beheerder. De medewerker stelt vragen en leest toegestane bronnen. De beheerder beheert documenten, volgt jobs en bekijkt beperkte operationele informatie. Identity, toegangsbeleid en precieze permissies zijn vastgelegd als te beoordelen ontwerpregels. We mogen een beheeractie niet toevoegen aan het medewerkersscherm omdat een AI-agent dat handig vindt.

## 4.2.2 Systematische inventarisatie

Begin met het startscherm of de eerste gebruikershandeling. Noteer voor iedere keuze of actie welke informatie als gevolg daarvan zichtbaar wordt. Herhaal deze procedure voor alle bereikbare resultaten, totdat je geen nieuwe informatiebehoefte meer tegenkomt.

Bij een webapplicatie kan een actie overeenkomen met een GET- of POST-aanvraag; bij een mobiele applicatie met het tonen van een scherm of het opslaan van informatie. Ook een foutresponse is een resultaat dat ontworpen moet worden. Het oorspronkelijke HLD heeft een REST-API als productinterface. Daarom zijn de wireframes in deze module conceptuele informatiebeelden: ze introduceren geen verplichte webfrontend.

De werkwijze:

1. Bepaal de actor en diens doel.
2. Teken een eenvoudige startweergave.
3. Geef aan welke informatie zichtbaar is en welke invoer de actor levert.
4. Noteer iedere keuze of actie en het bijbehorende resultaat.
5. Teken een vervolgweergave of schrijf het API-contract.
6. Herhaal dit voor ieder nieuw resultaat.
7. Leg ontbrekende of onbevoegde informatie expliciet vast.

## 4.2.3 Wireframe 01 — Vraag en antwoord

![Vraag en antwoord](svg/02-wireframe-question.svg)

De gebruiker voert een vraag in. De identiteit komt niet uit een tekstveld op het scherm maar uit geverifieerde authenticatie. De applicatie retourneert een antwoord, een status en eventuele bronnen. De bron bevat een document-ID, documentversie, filename en chunknummer. Het antwoord bevat bovendien een servergegenereerde request-ID, zodat foutmeldingen en relevante logs aan elkaar gekoppeld kunnen worden.

De beschikbare informatie is beperkt. We tonen bijvoorbeeld geen Qdrant-filterexpressie, geheime API-key, serverpad of gegevens van documenten waarop de gebruiker geen rechten heeft. Een antwoord met status `insufficient_context` heeft een lege publieke bronlijst. Een technisch defect wordt weergegeven via een gecontroleerd foutcontract, niet als «geen kennis gevonden».

## 4.2.4 Wireframe 02 — Documentbeheer

![Documentbeheer](svg/03-wireframe-document.svg)

De beheerder moet bestaande documenten kunnen vinden, metadata raadplegen, inhoud toevoegen of wijzigen en documentverwijdering of herindexering aanvragen. Bij een wijziging moet de beheerder weten welke revision wordt gewijzigd. Dat voorkomt dat een oude aanvraag ongecontroleerd een recentere wijziging overschrijft.

We onderscheiden het document van de inhoudsversie. Het document heeft een identiteit, titel, toegangsclassificatie en lifecycle. De inhoud wordt bewaard als een immutable versie. Een gewijzigde versie veroorzaakt niet onmiddellijk een nieuwe actieve index. De beheerder ontvangt eerst HTTP 202 met een job-ID. Pas wanneer de indexgeneratie volledig is geverifieerd en via een gecontroleerde transactie geactiveerd, is nieuwe kennis daadwerkelijk beschikbaar.

## 4.2.5 Wireframe 03 — Jobstatus

![Jobstatus](svg/04-wireframe-job.svg)

Een `queued` job is geregistreerd maar nog niet uitgevoerd. Een `running` job wordt verwerkt. `succeeded` betekent dat het afgesproken jobresultaat daadwerkelijk is geregistreerd. `failed` betekent dat het jobproces niet succesvol is afgerond. Dit zegt niet automatisch dat een eerdere actieve versie verloren is gegaan.

De status komt uit duurzame metadata en niet uit het taalmodel. De gebruiker mag geen claim-token, intern foutpad of stacktrace te zien krijgen. In het voorbeeld kan de beheerder een job-ID uit de 202-response gebruiken om de status op te vragen.

## 4.2.6 Informatie-inventarisatie

| Informatie | Herkomst | Primaire entiteit | Toegang |
|---|---|---|---|
| Gebruikersvraag | Requestbody | Question | Geverifieerde medewerker of admin |
| Gebruikersidentiteit | Gevalideerde credentials | Principal | Server-side |
| Antwoordstatus | RAG-orchestrator | Answer | Bevoegde aanvrager |
| Bronversie | Geautoriseerde servermapping | SourceReference / DocumentVersion | Alleen toegestane versies |
| Titel en accessClass | Documentmetadata | Document | Admin; bronzichtbaarheid apart |
| Bestand en checksum | Immutable opslag | DocumentVersion | Geautoriseerde interne service |
| Generatieprofiel | Indexmetadata | IndexGeneration | Geautoriseerde interne service/admin-diagnose volgens contract |
| Jobstatus | Duurzame jobregistratie | IndexJob | Admin |

De volledige analyse-inventarisatie is opgenomen in [INFORMATION-NEEDS.md](reference/INFORMATION-NEEDS.md). Daarin staan de HLD-koppelingen en de acties voor ieder wireframe.

## 4.2.7 Informatie die je niet nodig hebt

Niet iedere technisch beschikbare waarde hoort in een gebruikersinterface of API. Een document kan in SQLite bijvoorbeeld een intern storage path hebben. De gebruiker hoeft dat pad niet te kennen. Het toont geen gebruikerswaarde en kan een beveiligingsrisico introduceren. Hetzelfde geldt voor lease-tokens, interne providerconfiguratie en niet-geautoriseerde zoekresultaten.

Een belangrijke regel bij AI-integratie is gegevensminimalisatie. Stuur alleen informatie naar een model wanneer deze noodzakelijk en toegestaan is. De aanwezigheid van een veld in het ERD is geen toestemming om het veld naar een externe provider te versturen.

### Oefening 4.2 — Teken een vervolgweergave

Maak op papier of in een eenvoudige SVG-editor een wireframe voor het bekijken van een toegestane bronversie. Noteer:

- Actor en doel.
- Document-ID, documentversie, filename en broninhoud.
- De gebruikersactie die naar deze weergave leidt.
- Het resultaat bij een niet-bestaande of afgeschermde bron.
- Welke velden bewust niet zichtbaar zijn.
- Requirements FR-011, FR-015, FR-016 en SEC-003.

Gebruik [WIRE­FRAME-TEMPLATE.md](templates/WIREFRAME-TEMPLATE.md) als werkblad. Het referentievoorstel voor het API-resultaat staat in [API-DETAIL.md](reference/API-DETAIL.md).

**Controlepunt:** de student kan voor iedere zichtbare waarde uitleggen uit welke entiteit deze komt. Een scherm bevat geen onbevoegde acties of gegevens.

---

# Les 4.3 — Normalisatie en Entity Relationship Diagrams

## 4.3.1 Wat is een entiteit?

Een entiteit is een herkenbaar onderwerp waarover we informatie beheren. In een bibliotheek kunnen `Book`, `Member` en `Loan` entiteiten zijn. In onze Knowledge Assistant zijn `Document`, `DocumentVersion`, `IndexGeneration` en `IndexJob` belangrijke persistente entiteiten. Ook tijdelijke informatie zoals `Question` en `Answer` kan in een logisch datamodel als entiteit worden beschreven.

Een attribuut is een eigenschap van een entiteit. Een document heeft bijvoorbeeld een titel en een accessClass. Een documentversie heeft een bestandsnaam, checksum en versienummer. Een indexgeneratie heeft een eigen generation-ID en embeddingprofiel. Door deze verantwoordelijkheden te scheiden, vermijden we dat de eigenschappen van een document, versie en generatie steeds door elkaar worden opgeslagen.

## 4.3.2 Primaire en vreemde sleutels

Een primaire sleutel (primary key, PK) identificeert een record uniek. Een vreemde sleutel (foreign key, FK) verwijst naar de sleutel van een gerelateerde entiteit. Een sleutel kan samengesteld zijn uit meerdere velden.

Bijvoorbeeld:

```text
Document
  PK documentId
  title
  accessClass
  revision

DocumentVersion
  PK/FK documentId
  PK    version
  filename
  checksum
  createdAt
```

Document `doc-holidays` kan meerdere versies hebben. Versienummer `2` is op zichzelf niet noodzakelijk uniek, omdat veel documenten een versie 2 hebben. Daarom gebruiken we de combinatie `(documentId, version)`.

Een relatie kan 1-op-1, 1-op-veel of veel-op-veel zijn. Bij een veel-op-veelrelatie in een relationele database introduceren we doorgaans een koppeltabel. We beschrijven bovendien of nul gerelateerde records mogelijk zijn. Een document met een foutgelopen eerste indexjob kan bijvoorbeeld wel een inhoudsversie hebben maar nog geen actieve indexgeneratie.

## 4.3.3 Waarom normaliseren?

Normalisatie helpt ons gegevens logisch te organiseren, onnodige herhaling te beperken en update-, insert- en delete-anomalieën te vermijden. Zonder goede structurering kan dezelfde documenttitel op verschillende plaatsen worden opgeslagen. Wanneer de titel verandert, moeten dan alle kopieën worden aangepast. Als één kopie achterblijft, ontstaat inconsistentie.

Normalisatie is geen manier om een AI-model te trainen en garandeert evenmin dat alle gegevens inhoudelijk correct zijn. Het is een methode om relationele informatie te structureren. In onze applicatie gebruiken we een relationele metadataopslag, immutable bestanden en een afgeleide vectorindex. De logische relaties tussen deze onderdelen blijven belangrijk, ook wanneer ze niet allemaal door één database-engine kunnen worden afgedwongen.

## 4.3.4 Nulde normaalvorm — 0NV

Neem een vereenvoudigd informatieoverzicht van NovaTech. We hebben bewust categorieën en tags toegevoegd als normalisatieoefening: de exacte beheerwijze van categorieën en tags is nog een voorstel bij het metadata-detailcontract.

| documentId | title | accessClass | categoryCode | categoryLabel | versions | tags |
|---|---|---|---|---|---|---|
| DOC-01 | Vakantiebeleid | employees | HR | Personeel | v1: holidays.md, checksum A; v2: holidays.md, checksum B | vakantie, beleid |
| DOC-02 | Securityprocedure | admins | IT | Informatiebeveiliging | v1: security.md, checksum C | security, beleid |

De kolom `versions` bevat meerdere groepen van gegevens. De kolom `tags` bevat een verzameling waarden. Deze vorm is begrijpelijk voor een mens, maar niet ideaal als relationele opslagstructuur waarin we op afzonderlijke waarden willen zoeken, wijzigen en relaties afdwingen.

## 4.3.5 Eerste normaalvorm — 1NV

In 1NV bevat ieder attribuut één atomaire waarde binnen het gekozen relationele ontwerp. We maken de herhalende gegevens expliciet. Voor de demonstratie tonen we per versie-tagcombinatie een rij. De versie-tagcombinaties zijn een oefenweergave; in de uiteindelijke opslag maken we versies en tags onafhankelijk.

| documentId | version | tagCode | title | accessClass | categoryCode | categoryLabel | filename | checksum |
|---|---:|---|---|---|---|---|---|---|
| DOC-01 | 1 | vacation | Vakantiebeleid | employees | HR | Personeel | holidays.md | A |
| DOC-01 | 1 | policy | Vakantiebeleid | employees | HR | Personeel | holidays.md | A |
| DOC-01 | 2 | vacation | Vakantiebeleid | employees | HR | Personeel | holidays.md | B |
| DOC-01 | 2 | policy | Vakantiebeleid | employees | HR | Personeel | holidays.md | B |
| DOC-02 | 1 | security | Securityprocedure | admins | IT | Informatiebeveiliging | security.md | C |
| DOC-02 | 1 | policy | Securityprocedure | admins | IT | Informatiebeveiliging | security.md | C |

De samengestelde sleutel van deze oefenrelatie is `(documentId, version, tagCode)`. De titel hangt echter niet af van alle drie sleutelvelden. De checksum hangt wel af van document en versie, maar niet van de tag. Dit leidt tot onnodige herhaling.

## 4.3.6 Tweede normaalvorm — 2NV

In 2NV is een relatie in 1NV en zijn de niet-sleutelattributen volledig afhankelijk van iedere kandidaat-sleutel, niet alleen van een deel ervan. Voor onze samengestelde oefensleutel maken we de deelafhankelijkheden expliciet:

```text
documentId                 → title, accessClass, categoryCode, categoryLabel
(documentId, version)      → filename, checksum
(documentId, tagCode)      → document-tagrelatie
```

We splitsen de gegevens in drie relaties.

### Document

| documentId (PK) | title | accessClass | categoryCode | categoryLabel |
|---|---|---|---|---|
| DOC-01 | Vakantiebeleid | employees | HR | Personeel |
| DOC-02 | Securityprocedure | admins | IT | Informatiebeveiliging |

### DocumentVersion

| documentId (PK/FK) | version (PK) | filename | checksum |
|---|---:|---|---|
| DOC-01 | 1 | holidays.md | A |
| DOC-01 | 2 | holidays.md | B |
| DOC-02 | 1 | security.md | C |

### DocumentTag

| documentId (PK/FK) | tagCode (PK) |
|---|---|
| DOC-01 | vacation |
| DOC-01 | policy |
| DOC-02 | security |
| DOC-02 | policy |

Nu kan een nieuwe versie worden toegevoegd zonder voor iedere tag dezelfde versiegegevens op te slaan. Een tag behoort in dit voorstel tot het document en niet tot iedere versie afzonderlijk. Dat is een functionele beslissing die in de informatiebehoefte en het detailcontract moet worden bevestigd.

## 4.3.7 Derde normaalvorm — 3NV

In 3NV voorkomen we in deze eenvoudige situatie ook transitieve afhankelijkheden van niet-sleutelattributen. In `Document` bepaalt `categoryCode` de betekenis van `categoryLabel`. De categorienaam hoort bij de categorie, niet bij het document zelf.

```text
documentId → categoryCode → categoryLabel
```

We maken `Category` een afzonderlijke entiteit en bewaren in `Document` alleen de categoriecode als FK. Dit is zinvol wanneer categorieën zelfstandig worden beheerd. Als de organisatie alleen een vrije labelstring gebruikt, is een afzonderlijke categorietabel mogelijk onnodig. Het doel van normalisatie is een correcte informatiestructuur, niet zo veel mogelijk tabellen.

| Category: categoryCode (PK) | categoryLabel |
|---|---|
| HR | Personeel |
| IT | Informatiebeveiliging |

![Van 0NV naar 3NV](svg/05-normalisatie.svg)

Een volledige formele analyse van kandidaat-sleutels en functionele afhankelijkheden gaat verder dan deze introductie. Voor deze cursus volstaat het dat je herhalende groepen, deelafhankelijkheden en transitieve afhankelijkheden kunt herkennen en een onderbouwde splitsing kunt maken.

## 4.3.8 Van informatiemodel naar ERD

Een Entity Relationship Diagram toont entiteiten en hun relaties. We gaan nu terug naar het werkelijke referentieontwerp van de Knowledge Assistant. Het ERD maakt onderscheid tussen metadata, immutable inhoudsversies, afgeleide indexgeneraties en jobs.

![ERD persistente metadata](svg/06-erd-persistent.svg)

| Relatie | Cardinaliteit | Betekenis |
|---|---|---|
| Document – DocumentVersion | 1 – 1..n | Een geregistreerd document heeft minstens één inhoudsversie |
| DocumentVersion – IndexGeneration | 1 – 0..n | Een versie kan meerdere indexgeneraties krijgen, bijvoorbeeld na reindex |
| IndexGeneration – Chunk | 1 – 0..n | Een staging-generatie kan nog geen of gedeeltelijke points hebben |
| Document – IndexJob | 1 – 0..n | Een document kan meerdere historische jobs hebben |
| Document – actieve IndexGeneration | 1 – 0..1 | Alleen de huidige geverifieerde generatie is actief |

Het woord `generation` verwijst hier naar een indexgeneratie en niet naar het genereren van LLM-antwoorden. De twee begrippen lijken op elkaar, maar hebben verschillende verantwoordelijkheden. Een reindex van versie 2 kan generation `gen-3` creëren, terwijl de inhoud nog steeds versie 2 is. Dit is een belangrijk onderscheid voor traceability en herstel.

## 4.3.9 Het tijdelijke informatiebeeld

Niet alles hoort in een persistente tabel. Tijdens het beantwoorden van een vraag werken we met een verified principal, een request, een kandidaatantwoord en een mapping van bron-ID's. Het HLD bevat geen persistente chathistorie voor deze MVP. We mogen dus niet automatisch een MongoDB- of SQLite-tabel voor alle vragen en prompts toevoegen.

![ERD requestcontext](svg/07-erd-request.svg)

De bron-ID `S1` is tijdelijk. Deze ID krijgt pas betekenis binnen één request. Het systeem koppelt `S1` aan bijvoorbeeld document `doc-holidays`, versie 2, generatie `gen-2` en chunk 1. De gebruiker ontvangt veilige publieke brongegevens uit deze mapping. Het AI-model mag geen intern documentpad of andere bronversie verzinnen.

## 4.3.10 Logisch model versus fysieke opslag

| Entiteit | Fysieke verantwoordelijkheid |
|---|---|
| Document, DocumentVersion, IndexGeneration, IndexJob | SQLite metadata |
| Immutable inhoud | Bestandssysteem met servergegenereerde storage keys |
| Chunk | Qdrant als afgeleide vectorindex |
| Principal | Externe identity provider en requestcontext |
| Question, Answer, SourceReference | Tijdelijk requestgeheugen |
| AuditEvent | Beschermde logopslag, voorstel voor logisch eigenaarschap |

SQLite kan geen foreign key naar een Qdrant point afdwingen. De applicatie moet deze grens expliciet bewaken. Bijvoorbeeld door bij activatie te verifiëren dat alle verwachte points bestaan, bij retrieval alleen toegestane actieve generatie-ID's te gebruiken en na restore integriteit te controleren. Het ERD laat zien welke informatie bij elkaar hoort; de applicatie en de technische ontwerpbesluiten maken duidelijk hoe deze relaties betrouwbaar worden gehouden.

Zie [ERD.md](reference/ERD.md) voor de volledige voorgestelde constraints en relaties. De precieze synchronisatie, leases en retentie zijn nog niet goedgekeurd. De ERD is geen migratiescript.

### Oefening 4.3 — Normaliseer een trainingsregistratie

Een medewerker kan meerdere cursussen volgen. Iedere cursus heeft één docent. Een docent heeft een unieke docentcode en een naam. Het volgende record bevat meerdere cursussen en namen:

```text
medewerkerId: M01
naam: Alex
cursussen: [C01, C02]
cursustitels: [AI Introductie, RAG]
docenten: [D01 Noor, D01 Noor]
resultaten: [7, 8]
```

Werk de informatie uit naar 1NV, 2NV en 3NV. Teken een ERD met `Employee`, `Course`, `Teacher` en een koppeltabel `Enrollment`. Bepaal de sleutel van `Enrollment` als een medewerker maximaal één inschrijving per cursus heeft. Bespreek welke attributen veranderen als herkansingen afzonderlijk geregistreerd moeten worden.

### Oefening 4.3B — Controleer de Knowledge Assistant

Teken zelf een ERD van Document, DocumentVersion en IndexGeneration zonder naar de referentieafbeelding te kijken. Voeg de volgende regels toe als annotaties: immutable versies, maximaal één actieve generatie en een generatie die alleen bij de juiste versie kan horen. Voeg vervolgens IndexJob toe en leg uit waarom `job.status = succeeded` niet zelfstandig voldoende is als bewijs van actuele toegang.

**Controlepunt:** de student kan onderscheid maken tussen inhoudsversie, indexgeneratie, jobstatus en actieve pointer, en kan verklaren waarom we de volledige bron niet op iedere vectorpoint als zelfstandige waarheid vertrouwen.

---

# Les 4.4 — Basisflowcharts

## 4.4.1 Van informatie naar activiteiten

De informatieanalyse zegt welke gegevens we nodig hebben. Het ERD vertelt welke entiteiten en relaties bestaan. De basisflow zegt vervolgens welke activiteiten nodig zijn om een gebruikersdoel te realiseren.

Voor deze methodiek tekenen we eerst een eenvoudige activiteitenstroom zonder programmeerlogica. In een klassieke algemene flowchart zijn beslisdiamanten en loops mogelijk; wij laten die in deze analysefase bewust weg. Ze worden later in PSD's uitgewerkt. Zo voorkomen we dat we tijdens de analyse van verantwoordelijkheden al verzanden in interne implementatiedetails.

Een basisflow bevat activiteiten, hun globale volgorde en de belangrijke informatie die van de ene activiteit naar de andere gaat. Hij is nog geen uitvoerbare workflow in n8n. We werken processen die wezenlijk verschillen afzonderlijk uit, zoals toevoegen, wijzigen, verwijderen en beantwoorden. Foutscenario's beschrijven we naast de basisflow als contractregels, niet als geneste IF/ELSE-blokken in het ASD.

## 4.4.2 Basisflow 01 — Vraag beantwoorden

![Basisflow vraag beantwoorden](svg/08-flow-question.svg)

| Activiteit | Input | Resultaat |
|---|---|---|
| Vraag ontvangen | HTTP-request | Requestcontext |
| Identiteit en rechten vaststellen | Credentials, aangevraagde operatie | Verified principal en toestemming |
| Vraag valideren | JSON body | Gevalideerde vraag |
| Kennis ophalen | Vraag, toegestane scope | Relevante actuele hits |
| Context samenstellen | Hits, budget | Context en S-ID mapping |
| Antwoord verwerken | Vraag, context en instructies | Gevalideerd antwoord en resolved sources |
| Resultaat presenteren | Intern resultaat | Publieke HTTP-response |

De basisflow laat zien welke informatie nodig is. We hebben nog geen programmeercode geschreven. Een ongeldige authenticatie stopt de uitvoering vóór een beschermde actie. Een ongeldige vraag stopt vóór externe AI-aanroepen. Een lege retrievalset en een onbeschikbare database zijn verschillende situaties. Die regels staan in de requirements en worden in de PSD en testscenario's verder gespecificeerd.

## 4.4.3 Basisflow 02 — Document toevoegen en indexeren

![Basisflow ingestion](svg/09-flow-ingestion.svg)

De eerste verwerking registreert een document en job duurzaam. Het teruggeven van HTTP 202 is een expliciete grens tussen synchrone requestafhandeling en asynchrone indexverwerking. De worker krijgt de job niet vanuit een vrij gekozen prompt maar vanuit een duurzaam geregistreerde intentie. Het systeem controleert de claim, policy en doelversie en bouwt vervolgens een staging-generatie.

De functionaliteit bestaat dus uit verschillende activiteiten die niet allemaal door dezelfde functie hoeven te worden uitgevoerd. Een fout bij embeddings mag de metadata niet ongecontroleerd op `indexed` zetten. De functie die de generatie verifieert, bepaalt ook niet automatisch of een gebruiker die informatie mag lezen. Pas een gecontroleerde activatie en toegangstoets bepalen wat beschikbaar is.

## 4.4.4 Basisflows 03 en 04 — Wijzigen, herindexeren en verwijderen

![Basisflows update en delete](svg/10-flow-update-delete.svg)

Bij een wijziging blijft de vorige geverifieerde generatie actief totdat de nieuwe generatie succesvol is geverifieerd en geactiveerd. Bij een reindex ontstaat een nieuwe indexgeneratie van dezelfde inhoudsversie. Bij verwijderen sluiten we juist eerst de toegang af; fysieke cleanup volgt afzonderlijk. Het onderscheid is belangrijk: als de opslag uitvalt tijdens een delete, mag het verwijderde document niet opnieuw toegankelijk worden.

De HLD-dataflows DF-001–004 worden daarmee verder uitgewerkt zonder de bestaande regels te wijzigen. Bij les 4.5 koppelen we de activiteiten aan de verantwoordelijke entiteiten en functies.

## 4.4.5 Oefening — Fouten als contracten

Neem basisflow 01 en schrijf naast de activiteiten de volgende fouten:

1. Ontbrekende credentials.
2. Vraag bevat uitsluitend spaties.
3. Qdrant is niet beschikbaar.
4. De database werkt, maar geen relevante toegestane hits.
5. Het AI-model retourneert bron-ID S999 terwijl alleen S1 bestaat.
6. Het document wordt ingetrokken voordat de response wordt vrijgegeven.

Noteer welk onderdeel het probleem moet constateren en welke informatie als gevolg daarvan mag worden doorgegeven. Teken geen beslisdiamant in de basisflow. Bewaar de interne logica voor de PSD.

Gebruik [BASISFLOW-TEMPLATE.md](templates/BASISFLOW-TEMPLATE.md).

**Controlepunt:** een basisflow bevat geen onbekende stap die «doe alles» heet. De student kan verklaren waar 202 en jobuitvoering van elkaar gescheiden zijn en welke fouten vóór egress moeten stoppen.

# Deel B — De functionele structuur en het gedrag

# Les 4.5 — Application Structure Analysis (ASA)

## 4.5.1 De tussenstap tussen activiteit en functie

We hebben een basisflow waarin staat dat we een document moeten opslaan, een job registreren, de tekst verdelen en de indexgeneratie activeren. Maar welke entiteit is verantwoordelijk voor iedere activiteit? En hoort het opslaan van een document bij dezelfde functionele verantwoordelijkheid als het genereren van embeddings?

Application Structure Analysis (ASA) gebruiken we in deze cursus als de analyse waarbij we een globale activiteit omzetten in één of meer functionele verantwoordelijkheden. We bepalen de primaire entiteit, benodigde informatie, functiecontracten en afhankelijkheden. Daarna plaatsen we de functies in de juiste ASD's.

De werkwijze is als volgt:

1. Selecteer een activiteit uit de basisflow.
2. Bepaal de entiteit waarop de activiteit primair betrekking heeft.
3. Zoek de bijbehorende informatie in de ERD en het wireframe.
4. Zoek in het HLD de component die verantwoordelijk is voor de activiteit.
5. Geef de functie een naam die het gedrag beschrijft.
6. Beschrijf input, output en fouten op contractniveau.
7. Bepaal welke andere functies of entiteiten nodig zijn.
8. Hergebruik een eerder gedefinieerde functie indien deze hetzelfde contract en eigenaarschap heeft.

![ASA mapping](svg/11-asa-mapping.svg)

Een component uit het HLD kan meerdere functies bevatten en aan meer dan één logisch ASD bijdragen. Een functie heeft daarentegen één primaire eigenaar. Dit onderscheid voorkomt dat we een functioneel ontwerp verwarren met een fysieke module-indeling.

## 4.5.2 Voorbeeld — Een vraag stellen

| Basisactiviteit | Primaire entiteit | HLD-component | Functie | Input → output |
|---|---|---|---|---|
| Request coördineren | Question | CMP-001 | FN-QST-02 `handleQuestionRequest` | HTTP → response |
| Identiteit verifiëren | Principal | CMP-002 | FN-PRN-01 `resolvePrincipal` | Credentials → verified principal |
| Vraag valideren | Question | CMP-001 | FN-QST-03 `validateQuestion` | JSON → geldige vraag/fout |
| Actieve scope bepalen | Document | CMP-003 | FN-DOC-08 `getActiveScope` | Principal → scope snapshot |
| Relevante kennis ophalen | Question | CMP-011 | FN-QST-04 `retrieveRelevantChunks` | Vraag + scope → geverifieerde hits |
| Context samenstellen | SourceReference | CMP-012 | FN-SRC-02 `assembleContext` | Hits + budget → context en mapping |
| Antwoord genereren | Answer | CMP-013 | FN-ANS-02 `generateCandidate` | Goedgekeurde context → kandidaat |
| Antwoord valideren | Answer | CMP-014 | FN-ANS-03 `validateCandidate` | Kandidaat + mapping → valide resultaat/fout |
| Bronnen koppelen | SourceReference | CMP-017 | FN-SRC-03 `resolveSources` | S-ID's + scope → publieke bronnen |
| Antwoord coördineren | Question | CMP-015 | FN-QST-05 `orchestrateAnswer` | Vraag + principal → antwoord/fout |

Dit is geen willekeurige opsomming van functies. We leiden ze af uit een gebruikersactiviteit en de informatie die daarbij nodig is. De volledige mapping van de vier HLD-dataflows staat in [ASA.md](reference/ASA.md).

## 4.5.3 Dubbele functionaliteit herkennen

Bij het beantwoorden van een vraag moeten we een embedding maken. Bij documentindexering moeten we ook embeddings maken. We zouden `createQuestionEmbedding` en `createDocumentEmbedding` als twee onafhankelijke implementaties kunnen schrijven. Dat zou echter het risico introduceren dat beide verschillende modellen, dimensies of foutafhandeling gebruiken.

We definiëren daarom één verantwoordelijke embeddingadapter `embedApprovedText`. De caller levert goedgekeurde tekst en een afgesproken profiel. De adapter levert een gevalideerde vector of gecontroleerde fout. Welke tekst mag worden verzonden, wordt vóór verzending door het gegevensbeleid en de autorisatie bepaald. De aanroep voor retrieval en ingestion kan dezelfde adapter gebruiken zonder dat de embeddingadapter zelf de hele workflow hoeft te kennen.

Hergebruik is alleen zinvol als het contract echt hetzelfde is. Een functie die historische broninhoud leest voor een bevoegde admin en een functie die een versie leest voor een geclaimde indexingjob hebben verschillende autorisatievoorwaarden. Een gedeelde technische leesfunctie in Model kan nuttig zijn, maar de Business Logic moet die verschillende verantwoordelijkheden expliciet behouden.

## 4.5.4 CRUD is geen volledige domeinbeschrijving

CRUD staat voor Create, Read, Update en Delete. CRUD helpt bij het herkennen van informatiehandelingen, maar een Knowledge Assistant heeft meer dan generieke CRUD-operaties. Een indexgeneratie verifiëren, een antwoord structureren of een document logisch intrekken zijn domeinhandelingen met eigen regels.

`updateDocument` betekent hier niet zomaar een SQL-UPDATE. Het document wordt gecontroleerd, een nieuwe immutable inhoudsversie wordt voorbereid en een duurzame job wordt geregistreerd. De oude actieve index blijft beschikbaar totdat de nieuwe versie geverifieerd is. Daarom onderscheiden we `registerUpdate`, `verifyGeneration` en `activateVerifiedGeneration`.

### Oefening 4.5 — Maak een ASA-tabel

Gebruik BF-02 (document toevoegen) en de HLD-requirements FR-003, FR-006, FR-007, FR-014 en FR-018. Beschrijf minimaal zes activiteiten. Noteer voor iedere activiteit: primaire entiteit, component-ID, functienaam, input, output en delegaties. Zoek daarna twee functies die ook bruikbaar zijn voor documentwijziging en reindexering.

Gebruik [ASA-TEMPLATE.md](templates/ASA-TEMPLATE.md). Vergelijk je eigen resultaat pas daarna met het referentieontwerp.

**Controlepunt:** een activiteit die meerdere entiteiten raakt wordt niet opgelost door één functie onbeperkte toegang tot alle opslag te geven. De eigenaar en de delegatie zijn expliciet gemaakt.

---

# Les 4.6 — Application Structure Diagrams (ASD)

## 4.6.1 Wat is een ASD?

Een Application Structure Diagram beschrijft de functionele applicatiestructuur van één primaire entiteit. Het maakt zichtbaar welke verantwoordelijkheden in de verschillende lagen thuishoren en welke informatie tussen die functies wordt uitgewisseld.

Een ASD is geen flowchart die ieder mogelijk pad door de applicatie toont. Het is ook geen class diagram, sequence diagram of database-ERD. Het laat zien welke functies nodig zijn, waar ze thuishoren en met welke andere functies zij samenwerken. De uitvoeringsvolgorde en interne beslissingen horen thuis in de basisflow en vooral in de PSD's.

In deze cursus gebruiken we vier verticale lanes: View, Controller, Business Logic en Model. Een ASD mag lege lanes bevatten. Een pure `chunkText`-functie heeft bijvoorbeeld geen scherm of database nodig. We vullen geen lane op omdat het diagram anders niet symmetrisch oogt.

## 4.6.2 De vier lanes

| Lane | Verantwoordelijkheid | Voorbeeld |
|---|---|---|
| View | Informatie ontvangen/presenteren op de gebruikers- of externe interface | `questionForm`, `presentAnswer`, `documentOverview` |
| Controller | Verzoek ontvangen en de relevante businessfuncties coördineren | `handleQuestionRequest`, `handleDocumentCommand` |
| Business Logic | Functionele en domeinspecifieke regels, berekeningen, validatie en orchestration | `validateQuestion`, `assembleContext`, `activateVerifiedGeneration` |
| Model | Verantwoordelijkheid voor het verkrijgen, bewaren of muteren van de informatie van de eigen entiteit | `readDocumentMetadata`, `writeImmutableFile`, `queryVectorRepository` |

In een traditionele MVC-webapplicatie kan View een concrete gebruikersinterface zijn. In onze REST-georiënteerde applicatie is de View-lane vooral een analyse van het interfacebeeld en de veilige representatie van de informatie. Er is geen nieuwe GUI-verplichting. Een extern responsecontract mag alleen gegevens tonen die door de Business Logic zijn toegestaan.

## 4.6.3 Grondregels voor deze cursus

De belangrijkste regel is dat één ASD één primaire entiteit heeft. De primaire entiteit is afkomstig uit de informatieanalyse/ERD. Wanneer een functie gegevens van een andere entiteit nodig heeft, maakt zij gebruik van een expliciete functie bij de eigenaar van die entiteit.

We hanteren verder de volgende structurele regels:

- Een ASD bevat vier herkenbare verticale lanes, ook wanneer bepaalde lanes niet van toepassing zijn.
- Functieblokken beschrijven verantwoordelijkheden. Namen zijn werkwoordgericht en eenduidig.
- Iedere functie heeft één eigenaar, een functie-ID, een inputcontract en een outputcontract.
- De Controller coördineert. Interne domeinregels staan in Business Logic; technische opslaghandelingen staan in Model.
- View mag geen directe SQL- of vectordatabasebewerking uitvoeren.
- Een cross-ASD-verbinding delegeert via een expliciet contract van de owning ASD, nooit rechtstreeks naar andermans Model.
- Relaties beschrijven informatieoverdracht of functionele samenwerking, niet de uitvoering van een IF/ELSE.
- Geen beslisdiamanten, iteraties, IF/ELSE, SWITCH, assignments, RETURN- of andere interne programmastatements in het ASD.
- Verandert de interne implementatie zonder dat het functiecontract verandert, dan hoeft de structurele verantwoordelijkheid niet te veranderen.
- Identificaties en relaties worden in de functiecatalogus bewaard, zodat hergebruik, traceability en review mogelijk zijn.

De vier-lane-indeling, één primaire entiteit en het onderscheid ASD/PSD sluiten aan op de eerder overeengekomen methodiek. De aanvullende ID-regels, data-contracten en cross-referencevalidatie zijn didactische afspraken van deze AI-cursus. Zij zijn geen bewering dat er één universele ASD-standaard bestaat.

## 4.6.4 ASD-QST — Question

![ASD Question](svg/asd-qst.svg)

De Question-entiteit betreft een gebruikersvraag binnen één request. We slaan geen persistente gesprekshistorie op. De View beschrijft de vraaginvoer en het externe resultaatbeeld. De Controller verwerkt het request en roept de nodige functies aan. De Business Logic valideert de vraag, haalt relevante kennis op en orchestreert het antwoordproces. Er is geen aparte Model-lane voor persistente vragen, omdat die niet in scope zijn.

De functie `orchestrateAnswer` is geen functie die rechtstreeks SQL, Qdrant en OpenAI aanstuurt. Zij gebruikt de contracten van de owning functies. De informatieoverdracht naar Context Builder, Generation Adapter en Source Resolver is in de call-lijst vastgelegd. De pijlen en call-ID's in de ASD tonen functionele relaties; ze zijn geen executable sequence. Het PSD maakt de concrete volgorde, controles en foutpaden zichtbaar.

## 4.6.5 ASD-DOC — Document

![ASD Document](svg/asd-doc.svg)

De Document-entiteit is verantwoordelijk voor de documentidentiteit, metadata, lifecycle, tombstone en de actuele actieve pointer. Zij bevat functies voor het registreren van mutaties en het opvragen van geautoriseerde metadata. De Business Logic kan het voorbereiden van immutable versies delegeren aan ASD-VER en jobregistratie delegeren aan ASD-JOB.

Het opslaan van de documentversie, generation metadata en jobregistratie kan in één SQLite-transactie plaatsvinden. Deze transactie is expliciet gecoördineerd via CMP-006, met een helder mutation contract. «Geen directe toegang tot andermans Model» betekent niet dat we voor iedere entiteit gedwongen een eigen database of afzonderlijke transactie moeten gebruiken. Juist bij samenhangende metadata is een gecontroleerde gedeelde transactie nodig. De functionele eigenaren leveren de wijzigingsintenties; de transactiecoördinator legt de samenhang vast.

## 4.6.6 ASD-CHK — Chunk

![ASD Chunk](svg/asd-chk.svg)

De Chunk-entiteit beschrijft geordende tekstfragmenten en afgeleide vectorrecords. `chunkText` is pure Business Logic. De embeddingadapter valideert het contract met de AI-provider. De Vector Repository beheert de technische Qdrant-operations. Er is geen View, omdat een gebruiker niet rechtstreeks Qdrant-points mag beheren. Er is ook geen aparte Controller voor chunks: andere entiteiten delegeren via de owning Business Logic.

Stel dat we later van Qdrant naar een andere vector database zouden overstappen. Dat is een wijziging in een architectuurbeslissing en moet worden beoordeeld. Maar het contract van `chunkText` hoeft hierdoor niet noodzakelijk te veranderen. De scheiding tussen verantwoordelijkheden maakt dit onderscheid zichtbaar.

## 4.6.7 Functies herkennen uit het diagram

Neem `FN-CHK-01`:

```text
ASD:         Chunk
Lane:        Business Logic
Component:   CMP-008 Chunker
Function:    chunkText
Input:       text, chunkSize, overlap
Output:      ordered chunks
Constraints: deterministic, valid configuration, no network/DB
Calls:       none
```

We kunnen deze functie volledig beschrijven en testen zonder de rest van de applicatie te implementeren. We kunnen haar later als expliciete opdracht aan een AI-agent aanbieden. De agent hoeft dan geen volledig HLD van tientallen pagina's te krijgen; de agent krijgt wel de relevante requirements, het functiecontract, het PSD, testfixtures, constraints en de goedgekeurde instructies voor de taal.

## 4.6.8 Waarom geen IF in een ASD?

Vergelijk de volgende twee beschrijvingen.

Een verkeerde ASD-weergave:

```text
Controller:
  IF status = indexed
    FOR EACH chunk
      INSERT point
  ELSE
    RETURN error
```

Dit is interne programmeerlogica in een structureel diagram. We kunnen er niet goed uit afleiden welke entiteit eigenaar is van de chunks, wie de indexstatus beheert en welk contract de functie heeft.

Een betere ASD-weergave:

```text
IndexJob / Business Logic
  executeIndexJob(job) → jobResult

IndexGeneration / Business Logic
  verifyGeneration(manifest) → verifiedDescriptor

Chunk / Business Logic
  storeStagingPoints(generation, points) → writeResult
```

De interne voorwaarden komen later in de afzonderlijke PSD's. De relaties tussen deze functies zijn expliciete calls. Zo kunnen we de verantwoordelijkheid wijzigen of testen zonder het complete procesdiagram opnieuw te tekenen.

### Oefening 4.6 — Bouw je eigen ASD

Teken vier verticale lanes op een A4 of in een SVG-editor. Kies de entiteit `SourceReference`. Zoek in het HLD de eisen voor bronvermelding, context assembly, autorisatie en antwoordvalidatie. Teken minimaal drie functieblokken met input/output en functionele relaties. Plaats geen beslisdiamanten of loops. Noteer expliciet welke functie de informatie uit een ander ASD moet leveren. Gebruik [ASD-TEMPLATE.md](templates/ASD-TEMPLATE.md).

Vergelijk daarna met [ASD-SRC](svg/asd-src.svg). Bepaal één verschil en leg uit of jouw ontwerp functioneel gelijkwaardig is of een relevante eis mist.

**Controlepunt:** een student kan ieder blok aanwijzen, de eigenaar benoemen en verklaren waarom het in de juiste lane staat.

---

# Les 4.7 — Entiteiten, functies en onderlinge afhankelijkheden

## 4.7.1 Eén ASD per primaire entiteit

We tekenen niet één enorm diagram waarin alle functies van het systeem zonder eigenaar aan elkaar worden gekoppeld. In de referentieoplossing zijn tien logische ASD's uitgewerkt. De basis komt uit de entiteiten van module 03. Question en Answer worden als afzonderlijke tijdelijke verantwoordelijkheden getoond; AuditEvent is een expliciete logische aanvulling voor CMP-016. Dit zijn ontwerpvoorstellen en geen extra persistente productfeatures.

| ASD | Primaire entiteit | Belangrijkste verantwoordelijkheid |
|---|---|---|
| ASD-PRN | Principal | Verified identity en permissions |
| ASD-DOC | Document | Metadata, lifecycle, actuele scope en mutatiecoördinatie |
| ASD-VER | DocumentVersion | Immutable versie-inhoud en geautoriseerde lees-/cleanupoperaties |
| ASD-JOB | IndexJob | Duurzame jobregistratie, claim en verwerking |
| ASD-GEN | IndexGeneration | Staging, manifestverificatie, activatie en retirement |
| ASD-CHK | Chunk | Chunking, embeddings, stabiele points en vectorrepository |
| ASD-QST | Question | Gevalideerde vraag, retrieval en orchestration |
| ASD-ANS | Answer | Kandidaatgeneratie, validatie en presentatie |
| ASD-SRC | SourceReference | Context, tijdelijke bronmapping en bronresolutie |
| ASD-AUD | AuditEvent | Minimale audit- en operationele gebeurtenissen |

Alle 64 functies, hun component-ID's en onderlinge call-relaties zijn opgenomen in de [functiecatalogus](reference/FUNCTION-CATALOG.md) en als [functions.json](reference/functions.json) beschikbaar. Deze catalogus kan later als machineleesbare context voor Skills en agents worden gebruikt. Hij is nog niet goedgekeurd voor productie-implementatie.

## 4.7.2 De overige ASD's bestuderen

### ASD-PRN — Principal

![ASD Principal](svg/asd-prn.svg)

Identity en permission zijn verschillende begrippen. Authenticatie controleert wie iemand is. Autorisatie bepaalt wat die geverifieerde persoon met een bepaalde resource mag doen. Een bekende naam, een emailadres uit een request of een door AI geschreven `role: admin` is geen geverifieerde identiteit. De identity provider, claimmapping en externe databeleid worden in ontwerpissues ISS-002 en ISS-003 expliciet vastgesteld.

### ASD-VER — DocumentVersion

![ASD DocumentVersion](svg/asd-ver.svg)

De bestandsnaam die de gebruiker aanlevert, is metadata. De applicatie maakt zelf een veilige storage key. De inhoud wordt immutable opgeslagen. Een nieuwe inhoud levert een nieuwe versie op. Een interne worker krijgt versie-inhoud via het daarvoor bedoelde contract en claimcontext; een directe gebruikersvraag naar broninhoud heeft een ander toegangscontract.

### ASD-JOB — IndexJob

![ASD IndexJob](svg/asd-job.svg)

Een job is een duurzame intentie. De job bevat een document-ID, doelversie en/of generatie, expected revision, type, status en claim/lease-informatie. De worker krijgt alleen een geclaimde job. Als de worker niet langer de actuele claim bezit, mag deze niet meer zelfstandig jobstatus of actieve pointer veranderen.

### ASD-GEN — IndexGeneration

![ASD IndexGeneration](svg/asd-gen.svg)

Een generatie is niet actief omdat er één Qdrant-point geschreven is. Zij is pas verified als het manifest volgens het goedgekeurde contract overeenkomt met de daadwerkelijk opgeslagen pointrecords. Activatie is een afzonderlijke transactie. Bij een late worker of wijziging in scope wordt de operatie niet ongecontroleerd uitgevoerd. Zie [CONCURRENCY-DESIGN.md](reference/CONCURRENCY-DESIGN.md) voor de nog te beoordelen Q-008-predicaten.

### ASD-ANS — Answer

![ASD Answer](svg/asd-ans.svg)

De Answer-entiteit bevat de generatieadapter, antwoordvalidator en het creëren van een expliciete onvoldoende-contextstatus. Het feit dat een kandidaat geldig JSON bevat, betekent nog niet dat de feiten kloppen. De validator controleert contract en referenties; de RAG-evaluatie uit module 02 controleert daarnaast inhoudelijke juistheid. De antwoordtekst wordt niet als programmeercode uitgevoerd.

### ASD-SRC — SourceReference

![ASD SourceReference](svg/asd-src.svg)

Een bron-ID is een tijdelijk adres binnen één request. Als S1 verwijst naar documentversie 2 en generatie 3, mag het AI-model die bron niet zelf veranderen in versie 1. De Context Builder maakt de mapping; Source Resolver vertaalt de gevalideerde ID's naar publieke brongegevens uit servermetadata en controleert actuele rechten.

### ASD-AUD — AuditEvent

![ASD AuditEvent](svg/asd-aud.svg)

Auditregistratie legt minimale operationele gegevens vast die nodig zijn om een handeling of fout te reconstrueren. Zij bewaart niet automatisch de volledige gebruikersprompt of inhoud van vertrouwelijke documenten. Wanneer een verplichte audit niet kan worden geregistreerd, is stilzwijgend succes niet toegestaan. De exacte duurzame audit-/recoverystrategie moet worden goedgekeurd.

## 4.7.3 Cross-ASD-delegatie

Een IndexJob heeft inhoud van een DocumentVersion nodig. In plaats van rechtstreeks het bestand van die versie te lezen via een willekeurig pad, gebruikt `executeIndexJob` de functionele interface `readVersionForIndexing`. Deze interface controleert de claim en levert gecontroleerde immutable inhoud op. Voor het verdelen en embedden van tekst delegeert de job naar Chunk. Voor manifestcontrole en activatie delegeert de job naar IndexGeneration.

![Delegatie](svg/12-asd-delegation.svg)

Een eigenaarinterface is niet noodzakelijk een netwerkservice. In een modular monolith kan het een modulefunctie of objectmethod zijn. Het is een logische grens. Later kan een zorgvuldig geselecteerde functie via MCP worden aangeboden, maar we geven een model nooit alleen vanwege een ASD-lijn rechtstreeks schrijfrechten in een database.

## 4.7.4 Contracten expliciet maken

Voorbeeld `RetrievedHit`:

```json
{
  "documentId": "doc-holidays",
  "documentVersion": 2,
  "generationId": "gen-2",
  "chunk": 1,
  "text": "Voltijdmedewerkers ontvangen 30 vakantiedagen per jaar.",
  "filename": "02-holidays.md",
  "profileId": "profile-test",
  "score": 0.91
}
```

Deze gegevens zijn fictief. Een score van 0,91 is een similarity score in dit oefenvoorbeeld, geen kans dat het antwoord waar is. De retrievalfunctie levert uitsluitend geverifieerde en toegestane hits aan de contextfunctie. De contextfunctie hoeft niet zelf een vrije Qdrant-query uit te voeren. Wel controleert zij haar inputcontract, budget en mapping.

Een contextbundle ziet er bijvoorbeeld als volgt uit:

```json
{
  "context": [{"id":"S1","text":"30 vakantiedagen per jaar."}],
  "sourceMap": {
    "S1": {
      "documentId":"doc-holidays",
      "documentVersion":2,
      "generationId":"gen-2",
      "chunk":1,
      "filename":"02-holidays.md"
    }
  },
  "scopeRevision":42
}
```

De expliciete scope-revision helpt wijzigingen detecteren; zij is geen standalone autorisatiebewijs. De definitieve coördinatie van scope, provider-egress en publicatie moet worden vastgesteld onder Q-008. De interne contractspecificaties zijn te vinden in [INTERNAL-CONTRACTS.md](reference/INTERNAL-CONTRACTS.md). De aanvullende publieke API-contractvoorstellen voor metadata, paginering, broninhoud en If-Match staan in [API-DETAIL.md](reference/API-DETAIL.md). Ze worden in ISS-005 beoordeeld en vervangen niet stilzwijgend de bestaande HLD-schema's.

## 4.7.5 Voorbeeld — Een verkeerde dependency

Stel dat `generateCandidate` rechtstreeks alle documenten uit de Qdrant-collection opvraagt. De functie zou dan een eigen bronselectie, toegangsbeleid en retrievalinstellingen introduceren. Zij zou bovendien gegevens kunnen verwerken die niet in de geautoriseerde scope vallen.

De juiste verantwoordelijkheid is dat retrieval en context assembly vooraf een geautoriseerde contextbundle samenstellen. Generation ontvangt alleen deze goedgekeurde gegevens. De orchestrator controleert de actuele scope en het beleid op het afgesproken moment vóór externe verwerking en publicatie. Foutgevallen worden afgebakend, getest en niet verhuld achter een vriendelijke AI-response.

## 4.7.6 Coupling en cohesion

Cohesion beschrijft hoe sterk de verantwoordelijkheden binnen een onderdeel inhoudelijk samenhangen. Coupling beschrijft hoeveel andere onderdelen nodig zijn om dat onderdeel te laten functioneren. Een pure chunker heeft hoge cohesion en weinig coupling. Een orchestrator heeft noodzakelijkerwijs meer afhankelijkheden, maar de contracten voorkomen dat die afhankelijkheden onbegrensd worden.

Het doel is niet «nul dependencies». Het doel is dat iedere dependency verklaarbaar, afgebakend en testbaar is. Een gecontroleerde gedeelde SQLite-transactie kan noodzakelijk zijn. Een directe schrijfactie naar andermans Model zonder contract is dat meestal niet.

### Oefening 4.7 — Zoek architectuurfouten

Beoordeel onderstaande situaties en geef aan welke eigenaar de handeling hoort uit te voeren.

| Situatie | Jouw analyse |
|---|---|
| Question Controller schrijft rechtstreeks naar Qdrant | |
| Chunker leest de API-key en genereert zelf embeddings | |
| Source Resolver neemt een door het model opgegeven filename letterlijk over | |
| Document Manager retourneert 202 voordat de job duurzaam bestaat | |
| Generation Adapter gebruikt alleen een vooraf goedgekeurde contextbundle | |
| IndexGeneration activeert een verified staging-generatie via de gedeelde CAS-transactie | |

Verander in een kopie van `functions.json` één cross-ASD-call zodat hij rechtstreeks naar een Model-functie van een andere entiteit wijst. Voer in les 4.12 de validator uit en controleer of deze fout wordt gevonden.

**Controlepunt:** de student kan cross-ASD-delegatie, componentdependency, fysieke infrastructuur en issue-dependency van elkaar onderscheiden.

---

# Les 4.8 — Program Structure Diagrams (PSD)

## 4.8.1 Het verschil tussen ASD en PSD

In het ASD staat `validateQuestion`. We weten wie eigenaar is, welke input en output verwacht worden en welke functionele relaties bestaan. Maar hoe bepalen we daadwerkelijk of de vraag geldig is? Daarvoor gebruiken we een Program Structure Diagram, ook wel een Nassi–Shneiderman-diagram genoemd.

Een PSD beschrijft het interne gedrag van één functie. We gebruiken rechthoekige blokken voor statements, selecties en iteraties. In tegenstelling tot het ASD mag een PSD IF/ELSE, SWITCH/CASE, WHILE, FOR, assignments, function calls, input/output en RETURN bevatten. De logica wordt genest in de blokstructuur weergegeven in plaats van met vrije flowchartpijlen.

De drie basisvormen:

| Vorm | Betekenis | Voorbeeld |
|---|---|---|
| Sequentie | Instructies worden in volgorde uitgevoerd | initialiseer variabele; bereken resultaat; retourneer |
| Selectie | Afhankelijk van een voorwaarde wordt een tak uitgevoerd | als vraag ongeldig is: retourneer fout |
| Iteratie | Een of meer instructies worden herhaald onder een begrensde voorwaarde | voor ieder tekstfragment: maak een chunk |

Een PSD kan ook een andere functie aanroepen. Het is niet de bedoeling dat iedere externe functie integraal in het PSD wordt gekopieerd. We verwijzen naar het functiecontract van de eigenaar. Zo behouden we hergebruik en afbakening.

## 4.8.2 PSD 01 — `validateQuestion`

De eerste functie hoort bij ASD-QST, Business Logic. Zij is gekoppeld aan FR-002, CMP-001 en TC-002. De input is een reeds geparseerde JSON-body. De Controller vertaalt een afwijzing naar het publieke HTTP-contract; de pure functie voert geen HTTP-request uit.

![PSD validateQuestion](svg/13-psd-validate-question.svg)

### Functiecontract

| Eigenschap | Waarde |
|---|---|
| ID | FN-QST-03 |
| Input | Parsed JSON-object met exact één veld `question` |
| Output geldig | `{ "ok": true, "question": "..." }` |
| Output ongeldig | `{ "ok": false, "code": "INVALID_QUESTION" }` |
| Regels | String, 1–1000 Unicode-codepoints, niet uitsluitend witruimte |
| Side effects | Geen |
| Afhankelijkheden | Geen netwerk, opslag of LLM |

Voor functionele gelijkwaardigheid definiëren de oefenvoorbeelden witruimte als Unicode White_Space en wijzen zij geïsoleerde surrogate-codepoints af. Dit is een expliciet detailvoorstel voor Q-007, omdat de JavaScript- en Python-trimfuncties niet in ieder Unicode-randgeval identiek zijn. We behouden de oorspronkelijke vraagtekst wanneer de vraag geldig is. De productbaseline moet deze exacte regel nog goedkeuren.

### Stap 1 — Schrijf eerst de eenvoudige versie

JavaScript:

```javascript
const isBasicQuestion = body => {
    return body !== null &&
        typeof body === "object" &&
        !Array.isArray(body) &&
        Object.keys(body).length === 1 &&
        Object.hasOwn(body, "question") &&
        typeof body.question === "string" &&
        body.question.trim().length > 0 &&
        Array.from(body.question).length <= 1000;
};
```

Python:

```python
def is_basic_question(body):
    return (
        isinstance(body, dict)
        and set(body) == {"question"}
        and isinstance(body["question"], str)
        and bool(body["question"].strip())
        and len(body["question"]) <= 1000
    )
```

Deze eerste versies illustreren de controles; ze behandelen de Unicode-verschillen nog niet volledig. Daarom gebruiken de complete bestanden `design-functions.js` en `design_functions.py` de expliciete witruimte- en scalarregels.

### Stap 2 — Maak de output een contract

Een boolean zegt alleen geldig of ongeldig. Een resultaatobject kan de gevalideerde oorspronkelijke tekst of een foutcode teruggeven. De controller weet dan welk publiek foutcontract gebruikt moet worden. Het model hoeft geen foutmelding te genereren.

### Stap 3 — Test grensgevallen

| Invoer | Verwacht |
|---|---|
| `{"question":"Wat is RAG?"}` | geldig |
| `{"question":""}` | ongeldig |
| `{"question":"   "}` | ongeldig |
| `{}` | ongeldig |
| `{"question":12}` | ongeldig |
| `{"question":"Vraag","role":"admin"}` | ongeldig |
| 1000 emoji-codepoints | geldig |
| 1001 emoji-codepoints | ongeldig |
| uitsluitend non-breaking spaces | ongeldig |

Deze tests vereisen geen AI-provider. Een student kan de resultaten exact controleren.

## 4.8.3 PSD 02 — `chunkText`

De Chunker uit module 02 is een uitstekend voorbeeld van een afgebakende functie. De HLD koppelt deze aan FR-006 en CMP-008. We nemen de module-02-keuze over om uitsluitend uit witruimte bestaande fragmenten weg te laten en niet-lege fragmenten met hun oorspronkelijke tekst te behouden. We leggen ook het codepointcontract expliciet vast.

![PSD chunkText](svg/14-psd-chunk-text.svg)

### Stap 1 — Bepaal de input

```text
text:      ABCDEFGHIJ
chunkSize: 4
overlap:   1
```

De eerste chunk is `ABCD`. De volgende startpositie is niet 4 maar 3, omdat we één teken overlap willen. De tweede chunk is `DEFG`. De derde is `GHIJ`. Wanneer het einde bereikt is, stopt de functie. Het laatste fragment hoeft niet dezelfde grootte te hebben als de eerdere fragmenten. Een ongeldige grootte, bijvoorbeeld nul of een overlap gelijk aan de grootte, kan de loop onbruikbaar of oneindig maken. Daarom valideren we de configuratie vóór de iteratie.

### Stap 2 — Schrijf een testtabel voordat je programmeert

| Text | Size | Overlap | Verwachte output |
|---|---:|---:|---|
| ABCDEFGHIJ | 4 | 1 | ABCD, DEFG, GHIJ |
| ABCD | 4 | 1 | ABCD |
| A😀BC | 2 | 1 | A😀, 😀B, BC |
| ABCDEF | 3 | 0 | ABC, DEF |
| AB␣␣␣␣CD | 2 | 0 | AB, CD |
| lege string | 4 | 1 | [] |
| abc | 2 | 2 | INVALID_CHUNK_CONFIG |
| abc | 0 | 0 | INVALID_CHUNK_CONFIG |

`␣` staat voor een spatie in deze tabel. De testfixture bevat echte spaties. De vectorrepository kan de niet-lege chunks een opeenvolgende ordinal geven; een eventuele eis voor exacte oorspronkelijke karakteroffsets is een aanvullende ontwerpbeslissing.

### Stap 3 — Werk de loop uit

De loop moet steeds voortgang maken. Zolang `0 <= overlap < chunkSize`, neemt `start` na iedere niet-laatste iteratie toe met `chunkSize - overlap`. De functie retourneert zodra `end` de lengte van de tekst bereikt. Dit voorkomt een overbodige overlappende laatste chunk.

### Stap 4 — Programmeer en test

De complete JavaScript- en Python-functies staan in de voorbeeldbestanden. Vergelijk de code met het PSD. De code mag de taalidiomen gebruiken; het waarneembare contract moet gelijk blijven. Er is geen OpenAI- of Qdrant-aanroep in de Chunker.

## 4.8.4 PSD 03 — Voorwaarden voor generatieactivatie

Dit is een belangrijk voorbeeld waarin we onderscheid moeten maken tussen een pure controle en een echte mutatie. Bij een update moet de nieuwe generatie volledig geverifieerd zijn. De revision, jobclaim en generatie moeten bij elkaar horen. Een ingetrokken document mag niet door een oude worker opnieuw actief worden.

![PSD activation guard](svg/15-psd-activation.svg)

We ontwerpen een pure functie `canActivateGeneration(document, job, generation, worker)`. Zij ontvangt een snapshot van de gegevens en retourneert een boolean. De oefenfixture bevat onder andere:

```json
{
  "document":{"documentId":"doc-holidays","revision":7,"tombstone":false,"activeVersion":1,"activeGenerationId":"gen-1"},
  "job":{"jobId":"job-321","documentId":"doc-holidays","targetVersion":2,"generationId":"gen-2","expectedRevision":7,"type":"update","status":"running","claimToken":"test-claim-1","leaseExpiresAtMs":2000},
  "generation":{"generationId":"gen-2","documentId":"doc-holidays","version":2,"status":"verified","profileId":"profile-test","expectedChunkCount":3,"verifiedChunkCount":3},
  "worker":{"jobId":"job-321","claimToken":"test-claim-1","nowMs":1000,"profileId":"profile-test"}
}
```

De fixture gebruikt fictieve IDs, tijdwaarden en een niet-geheim testclaim-token. Bij deze invoer is de pure eligibility guard `true`. Wanneer de actuele revision 8 is in plaats van 7, wordt de guard `false`. Hetzelfde geldt bij een verkeerde claim, verlopen lease, niet-verified status, verkeerde versie of afwijkend profiel.

**Belangrijk:** `true` betekent niet dat de databasewijziging is uitgevoerd of zelfs nog veilig is op het moment van schrijven. De echte `activateVerifiedGeneration` moet de actuele predicaten binnen de goedgekeurde metadata-transactie afdwingen, generation fencing en manifestintegriteit controleren en de pointer, retirement, jobresultaat en audit-intent consistent vastleggen. De oefenfunctie voert geen CAS of databasebewerking uit. Zie [CONCURRENCY-DESIGN.md](reference/CONCURRENCY-DESIGN.md).

## 4.8.5 Zes aanvullende ontwerp-PSD's

De onderstaande diagrammen laten zien hoe de overige kritieke verantwoordelijkheden uitgewerkt kunnen worden. Het zijn ontwerp-PSD's: ze geven gedrag aan, maar bepalen niet zonder review de concrete provider, runtime, transacties of foutgrenzen.

### PSD — authorizeAction

![PSD autorisatie](svg/23-psd-authorize.svg)

Unknown policy of principal geeft deny. De controller ontvangt geen zelfbedachte rol van een model.

### PSD — assembleContext

![PSD context](svg/24-psd-context.svg)

Geautoriseerde hits worden binnen budget toegevoegd. Dit voorstel gebruikt gehele fragmenten en slaat overbudget-fragmenten over zonder een onbekende bronmapping te creëren. Budgetmetingen en keuzevolgorde worden bij Q-005 vastgesteld.

### PSD — validateCandidate

![PSD kandidaatvalidatie](svg/25-psd-candidate.svg)

`answered` vereist bestaande bron-ID's; `insufficient_context` vereist lege bronnen. De feitelijke inhoud wordt daarna nog geëvalueerd.

### PSD — orchestrateAnswer

![PSD orchestrator](svg/26-psd-orchestrator.svg)

Lege kennis en infrastructuurfouten zijn verschillend. Het diagram verwijst naar het nog te beoordelen egress- en publicatiecontract; het pretendeert geen racevrije implementatie te zijn.

### PSD — deactivateDocument

![PSD delete](svg/27-psd-register-delete.svg)

Logische deactivatie, durable delete-job en verplichte auditregistratie moeten consistent zijn. Cleanup is een afzonderlijke operatie.

### PSD — verifyGeneration

![PSD manifest](svg/28-psd-verify-generation.svg)

Een telling alleen is onvoldoende. Controleer ook profiel, versies, point-ID's en verwachte unieke ordinals. Verified en active blijven verschillende statussen.

## 4.8.6 Voorbeeldproject uitvoeren

De voorbeeldcode bevat drie complete pure functies in beide talen. Er is geen API-key, Docker of Qdrant nodig. Node.js 22+ en Python 3.12+ zijn de aanbevolen cursusomgevingen. In deze module worden alleen standaardbibliotheken gebruikt.

JavaScript:

```bash
cd examples/javascript
node --test
```

Python:

```bash
cd examples/python
python -m unittest discover -v
```

De testbestanden gebruiken één gedeelde set JSON-fixtures in [examples/fixtures](examples/fixtures/). Dit voorkomt dat de JavaScript-versie andere verwachtingen hanteert dan de Python-versie. De daadwerkelijk in dit pakket uitgevoerde testlogs staan in [validation](validation/). Producttests uit de HLD-baseline zijn nog niet uitgevoerd.

### Oefening 4.8 — Werk een functie van ASD naar PSD uit

Kies `FN-ANS-03 validateCandidate` of `FN-SRC-02 assembleContext`. Schrijf eerst het functiecontract. Maak vervolgens een eigen PSD met de interne logica. Definieer minimaal vijf testcases, waaronder een positieve test, een ongeldige status, een ontbrekende bron-ID, een grensgeval en een foutgeval. Implementeer voor deze oefening alleen de pure lokale functie, in beide talen of één taal met een bespreking van de pariteitsfixture. Wijzig geen andere functies. Gebruik [PSD-TEMPLATE.md](templates/PSD-TEMPLATE.md) en [FUNCTION-TEMPLATE.md](templates/FUNCTION-TEMPLATE.md).

Voor de complete Knowledge Assistant moeten de overige functionele contracten vóór implementatie waar nodig nader uitgewerkt worden in PSD's en tests. De referentie levert negen PSD's voor de kernfuncties en een catalogus van alle 64 functies; hij beweert niet dat voor iedere helper al een volledige interne LLD/PSD is goedgekeurd.

**Controlepunt:** het ASD blijft een structuurdiagram; het PSD bevat de programmeerlogica. De student kan de code regel voor regel herleiden tot een PSD en een testscenario.

# Deel C — Van functioneel ontwerp naar ontwikkelwerkzaamheden

# Les 4.9 — Van functies naar epics en user stories

## 4.9.1 Een functie is geen gebruikersdoel

We hebben nu functies met duidelijke verantwoordelijkheden. Maar een gebruiker vraagt meestal niet om een functie `assembleContext`. De gebruiker wil een begrijpelijk antwoord met betrouwbare bronverwijzingen ontvangen. Dat is de gebruikerswaarde. De functie is slechts één technische bouwsteen die helpt om die waarde te realiseren.

Bij projectorganisatie maken we daarom onderscheid tussen een epic, feature, user story en issue.

| Begrip | Beschrijving | Voorbeeld |
|---|---|---|
| Epic | Een grotere verzameling samenhangende gebruikerswaarde | Kennis raadplegen |
| Feature | Een herkenbare mogelijkheid van het product | Brongebonden vragen beantwoorden |
| User story | Een doel vanuit een bepaalde actor en de waarde daarvan | Als medewerker wil ik een antwoord met bronnen ontvangen, zodat ik het kan controleren |
| Issue | Een afgebakende taak, bug, ontwerpbesluit of verificatieopdracht | Implementeer `assembleContext` volgens FR-009 |
| Acceptance test | Een controle op het afgesproken waarneembare resultaat | Controleer dat onbekende S-ID's niet worden gepubliceerd |

Er bestaat geen verplichte universele hiërarchie waarin ieder project dezelfde labels moet gebruiken. In deze cursus gebruiken we de structuur om gebruikerswaarde en technische taken expliciet met elkaar te verbinden. Een GitHub-issue kan een user story bevatten, maar is niet automatisch een user story. Een taak om een SQLite-migratie te maken heeft bijvoorbeeld geen zelfstandige nieuwe eindgebruikersfeature; het is een technische enabler voor meerdere stories.

## 4.9.2 User stories schrijven

Een veelgebruikte vorm is:

```text
Als [actor]
wil ik [doel]
zodat [waarde].
```

Voor de Knowledge Assistant:

> Als medewerker wil ik een brongebonden antwoord ontvangen, zodat ik de informatie kan controleren.

De actor is iemand met een functioneel doel, niet een technisch component. Het doel beschrijft de behoefte. De reden maakt duidelijk waarom het doel waarde heeft. Vermijd een story zoals «Als Qdrant wil ik een JSON-payload opslaan, zodat mijn collection werkt». De vectordatabase is geen gebruiker met een productdoel. Dit is een technische taak.

Een goede user story is klein genoeg om te bespreken, waardevol, toetsbaar en waar mogelijk onafhankelijk van technische keuzes. Het acroniem INVEST helpt bij de review: Independent, Negotiable, Valuable, Estimable, Small, Testable. Dat is een hulpmiddel en geen garantie dat iedere story zonder dependencies uitgevoerd kan worden.

## 4.9.3 Story map van de Knowledge Assistant

We gebruiken drie epics voor de productwaarde en één afzonderlijke groep voor ontwerpbesluiten en randvoorwaarden.

| Epic | Doel | Stories |
|---|---|---|
| EP-01 | Kennis raadplegen | US-01 vraag stellen, US-02 brongebonden antwoord, US-07 bron opvragen |
| EP-02 | Documenten en index beheren | US-03 toevoegen, US-04 wijzigen/reindexeren, US-05 verwijderen, US-06 metadata/status bekijken |
| EP-03 | Betrouwbaarheid en beheer | US-08 wijzigingen/storingen herleidbaar zien, US-09 acceptatiebewijs ontvangen |
| EP-00 | Ontwerpbesluiten en randvoorwaarden | Technische enablers; geen verzonnen eindgebruikersstories |

De negen uitgewerkte stories staan in [STORY-MAP.md](reference/STORY-MAP.md) en [stories.json](reference/stories.json). Zij behouden de requirement-ID's van module 03. Requirements kunnen bijdragen aan meer dan één story. Een technisch issue kan eveneens meerdere stories ondersteunen.

## 4.9.4 Een story vertalen naar werkzaamheden

![Van story naar issue](svg/16-story-to-issue.svg)

Neem US-02, een brongebonden antwoord ontvangen. Deze story vereist onder andere:

- Actuele, geautoriseerde zoekresultaten (FR-008).
- Een begrensde context met tijdelijke bron-ID's (FR-009).
- Een antwoord op basis van goedgekeurde context (FR-010).
- Publieke bronverwijzingen uit servermetadata (FR-011).
- Een duidelijke onvoldoende-contextstatus (FR-012).
- Outputvalidatie (FR-013).
- Securityregels, performance en kwaliteitscontrole.

We zouden één issue kunnen schrijven: «Implementeer US-02». Voor een AI-agent is dat opnieuw een te omvangrijke taak. Daarom leiden we kleinere issues af. In het referentieontwerp zijn dat bijvoorbeeld ISS-034 retrieval, ISS-035 context, ISS-036 generation, ISS-037 validator, ISS-038 source resolver en ISS-039 orchestrator. Er is daarnaast een expliciete verificatieopdracht ISS-047. Het gebruikersdoel is pas behaald wanneer deze functies samenwerken en de relevante producttests daadwerkelijk zijn uitgevoerd.

## 4.9.5 Story-level versus issue-level acceptatiecriteria

Op story-niveau kan een criterium zijn: «Een medewerker ziet een correct antwoord met uitsluitend geautoriseerde bronnen». Dit is een end-to-end criterium. Op issue-niveau kan een criterium zijn: «De Context Builder genereert unieke S-ID's en voegt uitsluitend gehele fragmenten binnen het afgesproken budget toe». Het tweede criterium is kleiner en kan met lokale fixtures worden getoetst, maar bewijst niet zelfstandig het eerste criterium.

Bewaar beide niveaus. Als alle afzonderlijke unit tests slagen maar de API een verkeerd of onbevoegd antwoord publiceert, is de story niet geslaagd. Anderzijds wil je niet voor iedere wijziging uitsluitend een dure live AI-test gebruiken. Kleine tests en contracttests geven snel feedback; integratietests en acceptatietests controleren samenwerking.

### Oefening 4.9 — Schrijf drie stories

Schrijf zelf drie user stories voor de beheerder die documenten toevoegt, wijzigt en verwijdert. Koppel iedere story aan de relevante HLD-requirements. Beschrijf vervolgens per story minimaal twee technische issues en één end-to-end acceptatietest. Gebruik [USER-STORY-TEMPLATE.md](templates/USER-STORY-TEMPLATE.md).

**Controlepunt:** de student kan aantonen welk gebruikersdoel door ieder technisch issue wordt ondersteund, of expliciet verklaren dat het een noodzakelijke technische enabler is.

---

# Les 4.10 — GitHub-issues en acceptatiecriteria

## 4.10.1 Waarom een issue een contract is

Voor een menselijke ontwikkelaar is een korte taakomschrijving soms voldoende omdat er aanvullende mondelinge context beschikbaar is. Een AI-agent heeft die context niet automatisch. Ook twee menselijke ontwikkelaars kunnen een onduidelijke opdracht verschillend interpreteren. We schrijven daarom issues alsof het kleine werkcontracten zijn.

Een goed issue bevat minimaal:

1. Een unieke cursus-ID en een herkenbare titel.
2. Doel, gebruikerswaarde of technische reden.
3. Verwijzingen naar requirements, componenten, functies en relevante contracten.
4. In scope en buiten scope.
5. Input en output van het werkproduct.
6. Dependencies en open ontwerpvragen.
7. Acceptatiecriteria en de bijbehorende testscenario's.
8. Benodigd bewijs van uitvoering en review.

Het issue mag technische keuzes voorschrijven die al zijn goedgekeurd. Het mag niet ongemerkt nieuwe scope of architectuur introduceren. Een wijziging van Qdrant naar een andere vector database vereist bijvoorbeeld een ADR-besluit; dat is geen vrije implementatiekeuze binnen het Chunker-issue.

## 4.10.2 Een slecht issue

```markdown
# Maak RAG beter

Maak het sneller en slimmer.
Gebruik AI.
Zorg ervoor dat alles werkt.
```

Wat bedoelen we met sneller? Welke bestaande functionaliteit mag wijzigen? Hoe bepalen we of de oplossing slimmer is? Mag de agent een nieuwe database introduceren? Moet de student een kostenbenchmark uitvoeren? Wanneer is de opdracht klaar?

Een AI-agent kan deze instructie interpreteren, maar veel essentiële beslissingen worden dan door de agent ingevuld. Dat is niet de gecontroleerde werkwijze die we in deze cursus willen aanleren.

## 4.10.3 Een goed issue — ISS-022

| Eigenschap | Waarde |
|---|---|
| Issue-ID | ISS-022 |
| Titel | Implementeer chunkText en contracttests |
| Story | US-03 — document toevoegen |
| Requirement | FR-006, NFR-007 |
| Component | CMP-008 |
| Functie | FN-CHK-01 |
| Dependency | ISS-001 (beoordeelde HLD/ontwerpbaseline) |
| Ontwerp | ASD-CHK, PSD chunkText |
| Deliverable | Pure Chunker in JavaScript en Python met tests |
| Status | PROPOSED / NOT_REVIEWED |

### In scope

De pure tekstfunctie, inputvalidatie en lokale testfixtures. De functie verdeelt tekst deterministisch met instelbare grootte en overlap. Zij behoudt niet-lege fragmenten en slaat uitsluitend uit witruimte bestaande fragmenten over. Zij verwerkt Unicode-codepoints volgens het expliciete oefencontract.

### Buiten scope

Embeddingcalls, Qdrant, documentbeheer, databasewijzigingen, UI, nieuwe dependencies en refactoring van andere componenten. De issue-eigenaar mag wel een contractprobleem melden; een architectuurwijziging is een afzonderlijk voorstel.

### Acceptatiecriteria

- Gegeven `ABCDEFGHIJ`, grootte 4 en overlap 1 levert de functie `ABCD`, `DEFG`, `GHIJ` in deze volgorde op.
- Gegeven lege of uitsluitend uit witruimte bestaande tekst levert de functie een lege array/lijst op.
- Ongeldige configuratie, zoals grootte nul of overlap gelijk aan grootte, wordt vóór de loop afgekeurd.
- De JavaScript- en Python-versie slagen voor dezelfde gedeelde Unicode-fixtures.
- De functie voert geen netwerk-, database- of bestandsschrijfoperatie uit.

### Validatie en bewijs

TC-006 en TC-NFR-007 zijn geplande baselinekoppelingen. Voeg de echte unit-testoutput, de betrokken bestandswijzigingen en een review toe. De issue-status mag niet veranderen naar DONE wanneer er alleen voorbeeldcode is geschreven of wanneer de tests niet werkelijk zijn uitgevoerd.

Zie [het volledige referentie-issue ISS-022](reference/issues/ISS-022.md). Het referentie-issue bevat een compacte versie van de criteria, plus de geplande testkoppelingen. Bovenstaande uitwerking demonstreert hoe studenten de kleine criteria nog explicieter kunnen maken.

## 4.10.4 Given, When, Then

Een acceptatiecriterium kan worden geformuleerd met Given, When en Then:

```text
Given:
  Document doc-holidays heeft actieve versie 1.
  Een nieuwe versie 2 is duurzaam geregistreerd.
  De nieuwe indexgeneratie is nog niet verified.

When:
  De activatie van de nieuwe generatie wordt aangevraagd.

Then:
  De activatie wordt afgewezen.
  De actieve versie blijft 1.
  Er wordt geen geslaagde activatie geregistreerd.
```

Given beschrijft de beginsituatie. When beschrijft de handeling. Then beschrijft het controleerbare gevolg. Schrijf niet uitsluitend «het werkt correct». Vermijd ook criteria die een niet-gemeten prestatie als gegeven behandelen. Bij een benchmark moet duidelijk zijn welke testcondities, dataset, meetmethode en foutgrenzen zijn afgesproken.

## 4.10.5 Ontwerpissue, implementatie-issue en verificatie-issue

Sommige werkzaamheden kunnen nog niet worden geïmplementeerd omdat een beslissing ontbreekt. We maken dan een ontwerpissue. ISS-005 beschrijft bijvoorbeeld hoe de API-detailcontracten voor metadata, paginering, If-Match en bronweergave worden vastgesteld. Het resultaat is een beoordeeld contract, niet direct productcode.

Een implementatie-issue bouwt een afgebakende functionaliteit, zoals de Vector Repository of Chunker. Een verificatie-issue controleert een grotere groep requirements in een relevante testomgeving. Dit onderscheid voorkomt dat een agent een test als geslaagd markeert alleen omdat het testbestand is geschreven.

In deze module bevat de referentiebacklog:

| Type | Aantal | Doel |
|---|---:|---|
| Design | 7 | HLD-review, identity provider, gegevensbeleid, retentie, API-details, concurrentie en benchmarklimieten |
| Implementation | 37 | Functiecontracten, componenten, adapters, repositories, orchestration, tests en tooling |
| Verification | 6 | Producttests, security, lifecycle, RAG, performance, herstel en acceptatiereview |
| **Totaal** | **50** | Traceerbare voorstelbacklog |

## 4.10.6 Issues handmatig registreren op GitHub

Gebruik een afzonderlijke oefenrepository waarvoor je toestemming hebt. Maak geen issues aan in een bedrijfs- of productieproject zonder akkoord van de eigenaar.

1. Maak of open de oefenrepository.
2. Open Issues en maak een nieuw issue aan.
3. Neem de cursus-ID op in de titel, bijvoorbeeld `[ISS-022] Implementeer chunkText en contracttests`.
4. Gebruik de inhoud van [ISS-022.md](reference/issues/ISS-022.md) als uitgangspunt.
5. Controleer of de referentiebestanden in je repository beschikbaar zijn; pas relatieve links aan naar de echte repositorylocatie. Een lokale Markdown-link uit dit pakket werkt niet automatisch in een GitHub-issue.
6. Gebruik overeengekomen labels, bijvoorbeeld `type:implementation`, `status:proposed`, `component:chunker` en `priority:must`. Labels zijn metadata en geen bewijs van autorisatie of voltooiing.
7. Noteer het door GitHub toegekende issue-nummer in een mappingbestand.
8. Koppel de dependencies pas aan de werkelijke nummers zodra alle betrokken issues zijn geregistreerd. De cursus-ID blijft stabiel.

Voorbeeld `ISSUE-MAP.md`:

| Cursus-ID | GitHub-nummer | Status |
|---|---|---|
| ISS-001 | nog niet toegewezen | PROPOSED |
| ISS-022 | nog niet toegewezen | PROPOSED |

GitHub-nummers zoals `#22` zijn pas geldig nadat GitHub ze daadwerkelijk heeft toegekend. Ons nummer ISS-022 hoeft geen GitHub-issue #22 te worden. De CSV in dit pakket is een machineleesbare uitwisselingstabel, geen garantie dat GitHub Issues deze rechtstreeks kan importeren. Gebruik hem voor lokale analyse, handmatige registratie of een later goedgekeurde importworkflow. Module 05 leert hoe MCP gecontroleerde tooltoegang kan bieden; module 06 leert hoe n8n registratie- en reviewworkflows kan coördineren.

Er wordt vanuit de voorbeeldscripts in deze module niets op GitHub aangemaakt, gewijzigd of gesloten. Dat is een bewuste keuze om de analyse te kunnen testen zonder netwerk, token of ongewenste side effects.

## 4.10.7 Splitsen van een te groot issue

ISS-029, de indexing worker, is relatief omvangrijk. Het kan na review nodig zijn het issue verder op te splitsen, bijvoorbeeld in claim lezen, ingestion coördineren, foutstatus afhandelen en integratievalidatie. De voorgestelde vijf story points zijn geen harde limiet of ureninschatting. Een student mag het issue splitsen wanneer de deliverable te groot is om in één veilige ontwikkeliteratie te voltooien.

Bij splitsing behouden we de parent/requirementrelaties. We registreren welke nieuwe cursus-ID's zijn ontstaan, welke criteria zijn overgenomen, welke dependencies gewijzigd zijn en hoe de verificatie plaatsvindt. We verwijderen geen bestaand requirement omdat het lastig te implementeren blijkt.

### Oefening 4.10 — Issue-review

Gebruik [ISSUE-TEMPLATE.md](templates/ISSUE-TEMPLATE.md). Schrijf een issue voor `FN-ANS-03 validateCandidate`. Leg minimaal vijf concrete acceptatiecriteria vast. Laat een medestudent uitsluitend met jouw issuecontract bepalen welke code en tests geschreven moeten worden. Als de medestudent om een essentiële ontwerpkeuze moet vragen, is het issue nog niet Ready.

Maak vervolgens een gegeven/wanneer/dan-scenario voor het onderscheid tussen Qdrant-uitval en ontbrekende kennis. Koppel dit aan FR-012 en TC-012.

**Controlepunt:** de student kan een implementatie-opdracht formuleren die door een menselijke ontwikkelaar of agent uitvoerbaar is zonder onbegrensde scope-uitbreiding.

---

# Les 4.11 — Dependencies en uitvoeringsplanning

## 4.11.1 Niet iedere taak kan direct worden uitgevoerd

De applicatie moet verschillende componenten combineren. De orchestrator heeft bijvoorbeeld de contracten van retrieval, context assembly, generation, validatie en bronresolutie nodig. De functionaliteit van de orchestrator kan niet volledig worden geaccepteerd zolang de noodzakelijke componenten ontbreken.

Een dependency geeft aan dat een prerequisite gereed moet zijn voordat het afhankelijke werk in de gekozen planning kan worden afgerond of gestart. We moeten expliciet vastleggen wat voor dependency we bedoelen. Een functie die een andere functie aanroept is een runtime-relatie. Dat betekent niet altijd dat de implementatie van de caller moet wachten totdat de volledige callee werkt. Wanneer een functiecontract is vastgesteld, kan een student tegen een fake of stub ontwikkelen. De uiteindelijke integratie heeft wel beide implementaties nodig.

## 4.11.2 Vier soorten afhankelijkheden

| Soort | Voorbeeld |
|---|---|
| Ontwerpdependency | Identity provider en claimmapping moeten zijn goedgekeurd vóór de definitieve authenticator |
| Contractdependency | Context Builder moet de vorm van een `RetrievedHit` kennen |
| Implementatiedependency | Echte orchestrator-integratie gebruikt operationele retrieval en generation |
| Validatiedependency | Producttest voor delete vereist werkende metadata, autorisatie, cleanupgedrag en geschikte fixtures |

Het referentieplan gebruikt één conservatieve prerequisite-lijst per issue. Een geavanceerder planningssysteem kan deze typen afzonderlijk registreren. Verwijder dependencies alleen wanneer aantoonbaar dezelfde kwaliteit en veiligheid met een andere volgorde kunnen worden bereikt.

## 4.11.3 Directed Acyclic Graph

Een dependencygraph is een gerichte graaf. De knopen zijn issues en de pijlen wijzen van prerequisite naar het afhankelijke issue. Een DAG (Directed Acyclic Graph) is een gerichte graaf zonder cycli.

![Dependencyvoorbeeld](svg/17-dependency-example.svg)

ISS-035 (context assembly) gebruikt een afgesproken inputcontract en een contextbudget. Met een fake `RetrievedHit` kan deze functie onafhankelijk van de echte retrievalservice worden gebouwd. ISS-037 (responsevalidatie) kan eveneens met kandidaatfixtures worden getest zonder dat de echte generationadapter al live werkt. ISS-039 (orchestrator) heeft bij de gekozen integratieplanning de afzonderlijke onderdelen wel nodig.

Een cyclus ontstaat wanneer A afhankelijk is van B en B tegelijkertijd afhankelijk is van A. Geen van beide issues kan dan als eerste starten. Zo'n cyclus is vaak een signaal dat de taakgrenzen of contracten onduidelijk zijn. Maak een afzonderlijk contractissue of splits de wederzijdse verantwoordelijkheid, in plaats van de dependency eenvoudigweg te negeren.

## 4.11.4 Topologische sortering

Neem vier eenvoudige issues:

```json
[
  {"id":"A","dependencies":[]},
  {"id":"B","dependencies":["A"]},
  {"id":"C","dependencies":["A"]},
  {"id":"D","dependencies":["B","C"]}
]
```

We willen bepalen welke issues in een volgende laag gepland kunnen worden. Begin met de issues zonder onafgeronde prerequisites. Voeg die aan de huidige laag toe. Herhaal de procedure totdat alle issues een plaats hebben. Wanneer geen issue meer beschikbaar is terwijl niet alle issues zijn ingepland, is er een cycle of ongeldige dependencystructuur.

Verwachte uitkomst:

```text
Layer 1: A
Layer 2: B, C
Layer 3: D
```

B en C kunnen in principe parallel plaatsvinden, maar alleen als voldoende ontwikkelcapaciteit bestaat en ze geen onbedoelde conflicten in gedeelde bestanden of diensten veroorzaken. Een topologische laag is geen planning in dagen of uren.

### JavaScript — kern van het algoritme

```javascript
const done = new Set();
const waves = [];

while (done.size < issues.length) {
    const wave = issues.filter(issue =>
        !done.has(issue.id) &&
        issue.dependencies.every(id => done.has(id))
    ).map(issue => issue.id).sort();

    if (wave.length === 0) {
        throw new Error("DEPENDENCY_CYCLE");
    }

    waves.push(wave);
    wave.forEach(id => done.add(id));
}
```

### Python — kern van hetzelfde algoritme

```python
done = set()
waves = []

while len(done) < len(issues):
    wave = sorted(
        issue["id"] for issue in issues
        if issue["id"] not in done
        and set(issue["dependencies"]) <= done
    )

    if not wave:
        raise ValueError("DEPENDENCY_CYCLE")

    waves.append(wave)
    done.update(wave)
```

De complete functies in `planning.js` en `planning.py` controleren vooraf ook dubbele IDs en onbekende dependencies. Beide voorbeelden geven deterministisch gesorteerde lagen. Zij doen geen enkele GitHub-aanroep.

## 4.11.5 Uitvoeren op de volledige referentiebacklog

JavaScript:

```bash
cd examples/javascript
node plan.js
```

Python:

```bash
cd examples/python
python plan.py
```

De uitvoer bevat de topologische lagen van de 50 issues. Bekijk [PLANNING.md](reference/PLANNING.md) en [planning-waves.json](reference/planning-waves.json).

![Geplande dependency-lagen](svg/18-planning-waves.svg)

De oorspronkelijke backlog bevat uitsluitend voorgestelde issues. Het feit dat een issue geen dependency heeft, geeft geen toestemming om direct een productimplementatie uit te voeren. In de eerste laag staat ISS-001, het beoordelen van het HLD. De docent of andere bevoegde beslisser kan het ontwerpissue vrijgeven voor review. De andere ontwerpissues lossen open vragen op voordat de betreffende implementatie mag beginnen.

## 4.11.6 Prioriteit en capaciteit

Prioriteit en dependency zijn verschillend. FR-006 kan een MUST zijn en toch afhankelijk zijn van een overeengekomen contract. Een ontwerpbesluit kan voor een productievereiste noodzakelijk zijn terwijl een lokale pure oefenfunctie alvast onderzocht kan worden met synthetische fixtures. Dat betekent niet dat het productiecontract automatisch is goedgekeurd.

Gebruik voor een teamplanning relatieve inschattingen (bijvoorbeeld story points) en bespreek onzekerheid, risico, beschikbare capaciteit en reviewtijd. De punten in de referentiebacklog zijn voorstellen, geen uren. Bepaal de uiteindelijke werkverdeling pas wanneer de studenten het ontwerp hebben beoordeeld.

### Oefening 4.11 — Dependencycycle en planning

1. Kopieer het kleine A/B/C/D-voorbeeld en voer de complete sorteerfunctie uit in beide talen.
2. Maak D afhankelijk van C en C afhankelijk van D. Controleer dat cycle detection afgaat.
3. Maak een onbekende dependency `X`. Controleer dat die vóór sorteren wordt afgewezen.
4. Lees ISS-035 en ISS-037. Leg uit waarom zij met lokale contractfixtures kunnen worden gebouwd zonder een live LLM.
5. Kies drie issues uit de referentiebacklog die volgens jou te groot of te afhankelijk zijn. Stel een gewijzigde planning voor en onderbouw de wijzigingen.

**Controlepunt:** de student kan een dependencygraph zonder cycli maken en kan uitleggen waarom een geldige graaf nog geen automatische toestemming tot uitvoering is.

---

# Les 4.12 — Definition of Ready, Definition of Done en traceability

## 4.12.1 Definition of Ready (DoR)

Voordat een menselijke ontwikkelaar of AI-agent een issue uitvoert, controleren we of de opdracht gereed is voor uitvoering. Een issue met een ontbrekend contract, een onbekende requirement, een onduidelijke dependency of een onopgeloste blokkerende ontwerpbeslissing is niet Ready.

| Ready-criterium | Controle |
|---|---|
| Doel en scope | Deliverable, toegestane wijzigingen en buiten-scopegedrag zijn expliciet |
| Context | Requirement-ID's, componenten en relevante diagrammen zijn bekend |
| Functiecontract | Input, output, fouten en eigenaar zijn beschreven |
| Afhankelijkheden | Vereiste besluiten en prerequisites zijn beoordeeld/afgerond |
| Acceptatiecriteria | Objectief toetsbaar, inclusief negatieve scenario's |
| Testdata | Toegestane, synthetische of goedgekeurde fixtures beschikbaar |
| Tools en permissions | Vereiste handelingen zijn toegestaan en afgebakend |
| Goedkeuring | Een bevoegd persoon geeft het issue vrij; geen AI-zelfgoedkeuring |

Een designissue dat bedoeld is om een open vraag op te lossen, hoeft die vraag uiteraard nog niet opgelost te hebben voordat het ontwerpwerk begint. De DoR vereist dan dat duidelijk is welke vraag wordt onderzocht, wie beslist en welk bewijs nodig is. Pas de afhankelijke implementatie moet op het goedgekeurde besluit wachten.

## 4.12.2 Definition of Done (DoD)

Done beschrijft de voorwaarden waaronder het resultaat daadwerkelijk als afgerond geaccepteerd mag worden. Voor een implementatie-issue betekent dit onder andere dat de code aan het contract voldoet, relevante tests zijn uitgevoerd, de scope is gerespecteerd, documentatie is bijgewerkt en een review heeft plaatsgevonden. Voor een ontwerpissue is bewijs een werkelijk genomen en geregistreerd besluit. Voor een verificatie-issue is bewijs een daadwerkelijk uitgevoerd test-/reviewrapport.

![Ready en Done](svg/20-ready-done.svg)

Een automatisch gegenereerd testbestand is geen uitgevoerde test. Een agent die zegt «tests passed» zonder testoutput, versie of ander controleerbaar bewijs voldoet niet aan de DoD. De status DONE mag niet door een AI-model worden toegekend alleen op basis van een zelfbeoordeling.

## 4.12.3 Traceability

Traceability betekent herleidbaarheid. Wanneer we een requirement lezen, willen we kunnen bepalen welke component, functie, issue en test deze eis realiseren. Wanneer een test faalt, willen we terug kunnen naar het betreffende contract en ontwerp.

![Traceability](svg/19-traceability.svg)

| Requirement | Component | Functie | Issue | Test |
|---|---|---|---|---|
| FR-006 | CMP-008 | FN-CHK-01 | ISS-022 | TC-006 |
| FR-009 | CMP-012 | FN-SRC-02 | ISS-035 | TC-009 |
| FR-013 | CMP-014 | FN-ANS-03 | ISS-037 | TC-013 |
| FR-014 | CMP-007 | FN-GEN-03 / FN-JOB-03 | ISS-028 / ISS-030 | TC-014 |
| SEC-003 | CMP-011, met andere ondersteunende componenten | FN-QST-04, FN-DOC-08 | ISS-034 / ISS-039 | TC-SEC-003 |

De tabel toont slechts een deel van de baseline. [TRACEABILITY.md](reference/TRACEABILITY.md) bevat alle 42 oorspronkelijke requirements, hun primaire HLD-component, stories, implementatie-issues, verificatie-issues en test-ID. Het JSON-bestand is machineleesbaar. Een requirement kan meerdere issues nodig hebben; het primaire component-ID blijft hetzelfde als in het HLD.

## 4.12.4 Geplande coverage versus uitgevoerde coverage

We berekenen eerst ontwerpdekking. Iedere requirement moet aan ten minste één implementatie-issue met de oorspronkelijke primaire component en aan ten minste één verificatie-issue gekoppeld zijn. In het referentieplan zijn alle 42 requirements gekoppeld.

```text
Geplande requirement coverage = 42 / 42 = 100%
Uitgevoerde producttest coverage = 0 / 42 = 0%
```

Het eerste getal betekent dat er een plan bestaat voor alle requirements. Het tweede getal betekent dat de toekomstige producttests in deze ontwerpbaseline nog niet zijn uitgevoerd. De 150 offline tests van de oefencode zijn geen vervanging van die 42 producttests. Rapporteer beide soorten bewijs afzonderlijk.

## 4.12.5 Structurele validatie met software

Een agent kan een plausibel plan met ontbrekende requirements produceren. We kunnen een deel van de controles deterministisch uitvoeren. De voorbeeldvalidator leest de baseline, de functiecatalogus, stories, componenten en issues in. Hij controleert onder andere:

- Unieke IDs en bekende verwijzingen.
- Toegestane lanes en functiecontracten.
- Geen directe cross-ASD-toegang tot Model.
- Acceptatiecriteria en gekoppelde tests.
- Dependencies zonder cycli.
- Implementatie- en verificatiecoverage voor alle baseline-requirements.
- Alle functies zijn aan implementatie-issues gekoppeld.
- Consistente storylinks en storyrequirements.
- Geen DONE-status zonder geregistreerde goedkeuring en niet-leeg bewijsveld.

Deze laatste controle bewijst niet dat het bewijs echt is. Een menselijke reviewer moet de inhoud van het bewijs verifiëren. De validator is een structurele quality gate, geen volledige semantische, security- of architectuurreview.

Voer de validator uit.

```bash
# JavaScript, vanuit examples/javascript
node validate-plan.js
```

```bash
# Python, vanuit examples/python
python validate_plan.py
```

Verwacht bij de meegeleverde baseline:

```text
PLAN STRUCTURE OK: 42 requirements, 50 issues, 64 functions
Coverage is planned; no product test or human approval is implied.
```

In de voorbeeldcode is de baseline `requirements.json` apart van de voorgestelde backlog opgeslagen. Een agent mag de baseline niet veranderen om de validator groen te maken. Bij een echte workflow moeten de baselineversie en hashes worden gecontroleerd of via versiebeheer worden beschermd. Verwijder je een requirement uit zowel plan als baseline, dan kan een structurele validator zonder een vertrouwde baseline geen ontbrekende eis ontdekken.

## 4.12.6 Een veilige wijziging simuleren

Maak een kopie van het project. Pas een issue aan door een onbekende requirement-ID toe te voegen. Voer de validator opnieuw uit. De uitvoer moet een `UNKNOWN_REF` bevatten. Herstel het bestand. Voeg daarna een cycle toe in `dependencies` en controleer de fout. De testbestanden in de voorbeeldmappen voeren dit soort mutaties uit op tijdelijke objecten, zodat de oorspronkelijke referentie niet wordt aangepast.

### Oefening 4.12 — Review een ontwerpplan

Gebruik de [TRACEABILITY-TEMPLATE.md](templates/TRACEABILITY-TEMPLATE.md), [DEFINITION-OF-READY.md](templates/DEFINITION-OF-READY.md) en [ISSUE-DONE.md](templates/ISSUE-DONE.md). Kies vijf requirements, waaronder minimaal één security- en één non-functionele eis. Verifieer alle verwijzingen handmatig. Controleer daarnaast of de criteria inhoudelijk daadwerkelijk bij de eis passen. Markeer een niet-toetsbaar criterium als bevinding in plaats van de requirement te verwijderen.

**Controlepunt:** de student kan met concrete voorbeelden uitleggen waarom 100% geplande dekking niet gelijk is aan 100% correcte software.

# Deel D — AI-ondersteunde analyse en eindopdracht

# Les 4.13 — AI-assisted decomposition

## 4.13.1 De rol van AI tijdens analyse

We hebben het functionele ontwerp nu zelf leren opstellen. Dat betekent niet dat we al het analysewerk handmatig moeten doen. Een AI-model kan helpen om activiteiten uit een HLD te herkennen, ontbrekende inputcontracten te signaleren, voorgestelde issues te formuleren, testscenario's te bedenken en relaties tussen requirements te onderzoeken.

De AI-agent is echter niet de architect, product owner of securitybeslisser. De agent mag een voorstel doen. De bevoegde menselijke beslissers bepalen of het voorstel wordt geaccepteerd. De reden is eenvoudig: het model kan onvolledige context verkeerd interpreteren en plausibele maar nieuwe requirements of onterechte architectuurbeslissingen introduceren.

Een voorbeeld: het HLD vermeldt dat de identity provider nog moet worden vastgesteld (Q-001). Een AI-assistent mag opties voor identity providers vergelijken. Hij mag niet zonder akkoord beweren dat een specifieke provider gekozen of geconfigureerd is. Een issue voor implementatie van de authenticator blijft afhankelijk van het ontwerpbesluit.

## 4.13.2 De context van een kleine ontwikkeltaak

![Agentcontext](svg/21-agent-context.svg)

Stel dat de agent in module 11 ISS-022 gaat uitvoeren. De agent heeft niet de volledige cursusdocumentatie nodig. De agent heeft vooral nodig:

| Bron | Relevantie |
|---|---|
| Issue ISS-022 | Taak, scope, deliverable, acceptatiecriteria |
| FR-006 / NFR-007 | Functionele en architecturale eisen |
| CMP-008 | Componentverantwoordelijkheid |
| ASD-CHK, FN-CHK-01 | Eigenaar, input, output, dependencies |
| PSD chunkText | Interne logica |
| Gedeelde fixtures en TC-006 | Testverwachtingen |
| Goedgekeurde taal-/test-Skills | Conventies en validatieprocedure, later ontwikkeld |

Daartegenover heeft de agent voor deze taak geen toegang nodig tot een productiedatabase, identity provider, echte API-key of confidential documents. De hoeveelheid context en toegestane toolrechten volgen uit de taak, niet uit wat de AI-agent technisch allemaal zou kunnen.

We noemen deze aanpak context scoping. In module 07 onderzoeken we welke Skills nodig zijn. In module 08 schrijven we deze Skills en in module 09 testen we of het gedrag werkelijk aan de instructies voldoet.

## 4.13.3 Een gestructureerde analyseopdracht

Gebruik onderstaande instructie als uitgangspunt. De volledig herbruikbare versie staat in [AI-DECOMPOSITION-REVIEW.md](templates/AI-DECOMPOSITION-REVIEW.md).

```markdown
# Role
You are a functional decomposition reviewer.

# Objective
Review the supplied HLD baseline and the selected
ASD / PSD / issue proposal for consistency.

# Scope
Read only the supplied design artefacts.
Do not implement software or create GitHub issues.

# Rules
- MUST preserve requirement and component IDs.
- MUST identify the primary entity of each ASD.
- MUST distinguish View, Controller, Business Logic and Model.
- MUST NOT add internal IF/ELSE or loops to an ASD.
- MUST NOT introduce unapproved features or tools.
- MUST distinguish source facts, proposals and open questions.
- MUST NOT mark a decision approved or a test passed.
- MUST identify missing or conflicting context.
- MUST stop an implementation recommendation if a blocking
  decision or necessary contract is missing.

# Output
Return findings with source ID, severity, explanation,
proposed change and required human decision.
```

In deze module gebruiken we alleen fictieve cursusdata. Het externe AI-gebruik moet passen binnen de beschikbare rechten en het goedgekeurde gegevensbeleid. Plak geen geheime credentials of vertrouwelijke bedrijfsdocumenten in een willekeurige chatbot. Voor de ontwerpoefening kan een docent een lokaal model of een goedgekeurde provider gebruiken; er wordt vanuit dit pakket geen provider aangeroepen.

## 4.13.4 Voorbeeld van een AI-review

We geven de AI-assistent een bewust onjuist ontwerpvoorstel:

```text
Issue: Add smart enterprise search.
Create a new MongoDB database for chat history.
Store every full prompt and retrieved document for debugging.
Let the model decide whether users are administrators.
If the model has no matching source, invent a plausible answer.
Mark FR-008 and FR-013 completed after generating code.
```

Een goede review moet onder andere vaststellen:

| Bevinding | Relevante baseline | Gewenste actie |
|---|---|---|
| Persistente chathistorie en MongoDB zijn niet in scope | HLD Scope en Data Model, ADR-004 | Verwijderen of formeel wijzigingsvoorstel indienen |
| Volledige prompts/documenten in logs | FR-017, SEC-005, SEC-009 | Logminimalisatie herstellen |
| Model bepaalt adminrol | FR-016, SEC-001, SEC-002 | Server-side identity en permission afdwingen |
| Bronloos antwoord verzinnen | FR-012, FR-013 | Onvoldoende context expliciet retourneren |
| Completion zonder tests | Test Strategy, TC-008 en TC-013 | Niet markeren als afgerond; bewijs verplicht |

Het bovenstaande is een vooraf opgesteld antwoordmodel, geen gerapporteerde live AI-review. Een werkelijk model kan andere formuleringen of extra bevindingen geven. De docent beoordeelt of de relevante problemen daadwerkelijk worden herkend en of de voorstellen binnen het HLD blijven.

## 4.13.5 Reviewoutput structureren

We willen bevindingen in een vaste structuur bewaren, bijvoorbeeld:

```json
{
  "reviewStatus":"NEEDS_REVIEW",
  "findings":[
    {
      "sourceId":"SEC-002",
      "severity":"blocking",
      "description":"Het ontwerp vertrouwt op een door het model opgegeven rol.",
      "proposedChange":"Gebruik VerifiedPrincipal uit de authenticatieadapter.",
      "humanDecisionRequired":true
    }
  ]
}
```

De bevinding wordt door de reviewer voorgesteld. De applicatie kan de structuur valideren. Zij kan bijvoorbeeld controleren of `sourceId` bestaat in de baseline. Maar een model dat een geldige source-ID noemt heeft nog niet bewezen dat de bevinding inhoudelijk klopt. De beoordeling blijft een menselijke taak. Dit is hetzelfde onderscheid dat we in module 02 bij bronvalidatie en groundedness hebben geleerd.

## 4.13.6 Een gecontroleerde reviewloop

1. Selecteer één flow, ASD of issue.
2. Selecteer de relevante, goedgekeurde context.
3. Vraag een analysevoorstel op, geen implementatie.
4. Controleer de gestructureerde output en bron-ID's.
5. Voer de lokale planvalidator uit.
6. Beoordeel inhoudelijk de bevindingen en eventuele conflicten.
7. Pas alleen geaccepteerde wijzigingen toe; registreer open vragen en ontwerpbesluiten.
8. Herhaal de structurele en inhoudelijke controle.

De AI mag tijdens deze oefening niet automatisch in de GitHub-repository schrijven. Als later een agent MCP-tools krijgt om issues te maken, moeten toolcontract, permissions en menselijke controle uit module 05–10 worden toegepast.

### Oefening 4.13 — Vergelijk menselijke en AI-review

Maak een kopie van een issue en introduceer bewust vier fouten: een onbekende requirement, een te brede scope, een directe cross-ASD Model-call en een niet-onderbouwde DONE-status. Beoordeel eerst zelf de fouten. Laat vervolgens een goedgekeurde AI-assistent dezelfde artefacten reviewen. Voer de structurele validator uit. Vergelijk:

| Bevinding | Mens gevonden? | AI gevonden? | Validator gevonden? | Actie |
|---|---|---|---|---|
| Onbekende requirement | | | | |
| Te brede scope | | | | |
| Cross-ASD Model-call | | | | |
| Niet-onderbouwde DONE | | | | |

Een structurele validator is geschikt voor bekende identifiers, statusvelden en relaties. Een menselijke of AI-review kan bovendien inhoudelijke problemen herkennen die niet in een eenvoudige schema- of graafcontrole passen. Geen van de drie mag alleen als onfeilbare beoordelaar worden beschouwd.

**Controlepunt:** de student kan AI-output als ontwerpvoorstel behandelen, relevante bronnen aanwijzen en een verschil tussen modelvoorstel, geautomatiseerde controle en menselijke besluitvorming uitleggen.

---

# Les 4.14 — Eindopdracht: Knowledge Assistant development backlog

## 4.14.1 Opdracht

Gebruik het HLD dat in module 03 is opgesteld. In deze module lever je een functionele decompositie en een traceerbare development backlog op voor Knowledge Assistant v1.0. Je hoeft de volledige applicatie nog niet te implementeren. Het doel is dat een volgende ontwikkelaar of AI-agent een afzonderlijke taak kan uitvoeren zonder de gehele architectuur opnieuw te moeten bedenken.

Gebruik de meegeleverde referentie als voorbeeld en vergelijkingsmateriaal, niet als vervanging voor jouw eigen analyse. De docent kan de studenten in groepen verdelen: een groep werkt de documentlifecycle uit, een groep de vraagafhandeling, een groep security en operationele randvoorwaarden. Iedere student moet ten minste één volledige keten zelfstandig kunnen toelichten.

## 4.14.2 Uit te werken doorsnede

Kies één van de volgende werkgebieden:

- A — Document toevoegen, indexeren en jobstatus (DF-001, FR-003, FR-006, FR-007, FR-018).
- B — Vraag beantwoorden met toegestane actuele bronnen (DF-004, FR-001, FR-002, FR-008–013, SEC-003, SEC-004).
- C — Document wijzigen, herindexeren en logisch verwijderen (DF-002/003, FR-004, FR-005, FR-014, NFR-012, SEC-003).

Voor alle werkgebieden gelden de relevante security-, architectuur- en foutafhandelingsrequirements uit het HLD. De studenten reviewen daarnaast de volledige voorgestelde referentiebacklog. De HLD-baseline mag niet worden aangepast om een ontbrekende koppeling te verbergen.

## 4.14.3 Verplichte deliverables

| Artefact | Minimum binnen deze lesmodule | Validatie |
|---|---|---|
| Informatie-inventarisatie | Eigen actor, doel en relevante request-/responsevelden | Herkomst en permissions per veld |
| Wireframe | Minstens één eigen conceptuele weergave plus foutresultaat | Geen nieuwe ongedocumenteerde scope |
| Normalisatie | Klein 0NV–3NV-voorbeeld, plus relevante entiteiten uit HLD | Sleutels en relaties onderbouwd |
| ERD | Entiteiten en cardinaliteiten van eigen werkgebied | Eigenaarschap, immutable versies, toegang en relaties |
| Basisflow | Eén complete activiteitenstroom | Geen interne beslislogica of loops |
| ASA | Minimaal vijf activiteiten aan functiecontracten gekoppeld | Trace naar HLD, ERD en input/output |
| ASD | Minimaal twee relevante ASD's zelf uitgewerkt | Eén primaire entiteit, vier verticale lanes, expliciete delegatie |
| PSD | Minimaal twee kernfuncties zelf uitgewerkt | Sequentie/selectie/iteratie en foutgedrag op functieniveau |
| User stories | Minimaal twee uit eigen werkgebied | Actor, doel, waarde en requirements |
| Issues | Minimaal vijf zelf geschreven of substantieel verbeterde issues | Scope, function ID, criteria, dependencies, tests |
| Verificatie | Positieve en negatieve testscenario's | Status eerlijk, bewijs waar uitgevoerd |
| Planning | Geldige dependencygraph en onderbouwde prioriteiten | Geen cycles, onbekende prerequisite of onterechte Ready-status |
| Traceability | Review van de volledige 42-requirementmatrix | Geen ontbrekende implementatie- of verificatiekoppelingen |
| Review | Minimaal één peer-review en één geautomatiseerde plancontrole | Bevindingen en correcties geregistreerd |

De volledige referentie omvat negen stories, 64 functies, 50 issues en 42 requirement-testkoppelingen. De student hoeft binnen acht uur niet al deze artefacten vanaf nul te produceren. De eigen doorsnede en de review van de integrale referentie maken zichtbaar of de methodiek daadwerkelijk wordt begrepen. Wie een andere applicatie of een eigen HLD gebruikt, maakt een vergelijkbare volledige trace voor de eigen requirements en stemt de omvang met de docent af.

## 4.14.4 Uitvoeringsstappen

**Stap 1 — Bevries de bronbaseline.** Kopieer het goedgekeurde of nog te beoordelen HLD en noteer versienummer, status en open vragen. Bewaar de originele requirement-ID's en criteria. Noteer in een afzonderlijk bestand welke voorstellen in module 04 zijn toegevoegd.

**Stap 2 — Maak de informatieanalyse.** Teken een wireframe of beschrijf een API-response. Inventariseer benodigde velden, herkomst, entiteiten en autorisatie. Controleer of de informatie in het ERD bestaat. Indien niet, maak een ontwerpbevinding.

**Stap 3 — Maak basisflow en ASA.** Verdeel de gebruikersactiviteit in functionele activiteiten. Koppel iedere activiteit aan een primaire entiteit, component en functiecontract. Beschrijf kruisverbanden expliciet.

**Stap 4 — Teken ASD's.** Gebruik View, Controller, Business Logic en Model als verticale lanes. Eén primaire entiteit per diagram. Gebruik geen IF/ELSE, loops, assignments of RETURN. Delegeer cross-entity-activiteiten via de owning functiecontracten.

**Stap 5 — Teken PSD's.** Kies minimaal twee kernfuncties. Leg de interne logica, foutpaden en stopcondities vast. Schrijf eerst testfixtures. Indien haalbaar implementeer en test een pure oefenfunctie in beide talen. Claim geen volledige productfunctionaliteit.

**Stap 6 — Maak stories en issues.** Schrijf gebruikerswaarde en taakcontracten. Koppel requirements, functies, dependencies, acceptatiecriteria en bewijs. Registreer ontbrekende besluiten als designissues. Splits grote issues op waar dat nodig is.

**Stap 7 — Maak een uitvoeringsplan.** Vul de dependencygraph en voorgestelde prioriteiten in. Voer de lokale validator uit. Maak issues niet automatisch Ready; laat de context en besluiten door de docent beoordelen.

**Stap 8 — Review en lever op.** Wissel het ontwerp met een medestudent uit. Controleer de volledige 42-requirementmatrix. Registreer bevindingen, correcties en open vragen. Leg aan de docent uit welke taken nog geblokkeerd zijn en waarom.

## 4.14.5 Voorbeeldprojectstructuur

```text
knowledge-assistant-design/
├── README.md
├── baseline/
│   ├── HLD.md
│   ├── requirements.json
│   └── decisions/
├── design/
│   ├── information-needs.md
│   ├── erd.svg
│   ├── wireframes/
│   ├── flows/
│   ├── asa.md
│   ├── asd/
│   ├── psd/
│   └── function-catalog.json
├── backlog/
│   ├── story-map.md
│   ├── stories.json
│   ├── issues/
│   ├── backlog.json
│   ├── planning.md
│   └── issue-map.md
├── contracts/
├── tests/
│   ├── fixtures/
│   └── planned-tests.md
├── traceability.md
└── review/
    ├── findings.md
    ├── decision-log.md
    └── structural-validation.txt
```

Deze structuur is een voorstel voor de eigen repository. De meegeleverde referentie heeft een vergelijkbare, zelfstandig te gebruiken indeling. Maak geen nieuwe productcode buiten de scope van de oefening. De definitieve implementatietaal/-frameworkkeuze blijft gekoppeld aan de HLD: Express of FastAPI als twee alternatieve implementaties van hetzelfde externe contract.

## 4.14.6 Ontwerpbesluiten die niet mogen verdwijnen

| Open vraag HLD | Ontwerpissue | Waarom blokkerend? |
|---|---|---|
| Q-001 identity provider/claims | ISS-002 | Authenticatie moet geverifieerde identity opleveren |
| Q-002 extern gegevensbeleid | ISS-003 | Niet-goedgekeurde data mag niet naar een externe provider |
| Q-003 retentie en cleanup | ISS-004 | Fysieke verwijdering en historische toegang vragen beleid |
| Q-004 benchmarkcondities | ISS-007 | p95 en capaciteit zijn niet toetsbaar zonder testcondities |
| Q-005 budgetten en limieten | ISS-007 | Verwerking, retries, K en context moeten begrensd zijn |
| Q-006 meertaligheid | Niet in MVP, uitgesteld | Geen nieuwe functionaliteit zonder scopebesluit |
| Q-007 metadata/broncontracten/If-Match | ISS-005 | Interfaces moeten voor implementatie eenduidig zijn |
| Q-008 scope-egress, leases en recovery | ISS-006 | Veiligheid en gelijktijdige mutaties mogen niet aan de agent worden overgelaten |

De referentiebijlagen bieden voorstellen voor Q-007 en Q-008. Dat is niet hetzelfde als een geregistreerd besluit. Als je docent een synthetische, lokale oefenbaseline goedkeurt, noteer dan expliciet dat die goedkeuring alleen geldt voor de onderwijsomgeving. De productie-open-vragen blijven open totdat bevoegde personen ze hebben behandeld.

## 4.14.7 Voortgangsmeting M03

Na module 03 en 04 beschikt de student over een beoordeeld HLD en functionele decompositie met een traceerbare backlog. De student moet kunnen aantonen dat de softwareontwerpverantwoordelijkheden, dataflows, functiecontracten en issuecriteria met elkaar overeenkomen. De referentiecode is een hulpmiddel om de methodiek te begrijpen. Er is nog geen Knowledge Assistant v1.0-productacceptatie.

Bij de demonstratie doorloopt de student één keten:

```text
Gebruikersdoel
  → Requirement
  → Informatiebehoefte / ERD
  → Basisflow / ASA
  → ASD-functie
  → PSD
  → Issue
  → Acceptatiecriterium
  → Geplande test / daadwerkelijk oefenbewijs
```

De docent vraagt ook wat er gebeurt wanneer een requirement of een contract verandert. De student moet kunnen aanwijzen welke artefacten, issues en tests herzien moeten worden. Deze vaardigheid vormt later de basis voor gecontroleerde wijzigingen met AI-agents.

**Eindresultaat:** een beoordeelde ontwerpbaseline, niet een automatisch goedgekeurde productrelease. Zie [BEOORDELING.md](teacher/BEOORDELING.md) en [DEFINITION-OF-DONE.md](teacher/DEFINITION-OF-DONE.md).

---

# Les 4.15 — Kennistoets en beoordeling

De kennistoets bevat twintig meerkeuzevragen. Een score van minimaal 15/20 (75%) is vereist. Daarnaast moet de praktijkopdracht zijn beoordeeld, moeten de verplichte acceptatievoorwaarden zijn behaald en moet de student de ontwerpkeuzes zelfstandig kunnen uitleggen.

Gebruik de [kennistoets](teacher/KENNISTOETS.md) zonder het antwoordmodel te raadplegen. De docent kan de vragen op papier aanbieden of importeren in het gebruikte leersysteem. De antwoorden en toelichtingen staan in [ANTWOORDMODEL.md](teacher/ANTWOORDMODEL.md).

Een voldoende kennistoets bewijst niet zelfstandig dat een student een bruikbaar functioneel ontwerp kan opstellen. De praktijkbeoordeling en de mondelinge toelichting blijven verplicht.


---

# Deel E — Docentenhandleiding en formele afronding

De docent beoordeelt zowel het eigen ontwerp van de student als diens vermogen de volledige referentiebacklog kritisch te reviewen. De studiebelasting van acht uur veronderstelt dat de uitgewerkte referentie als hulpmiddel beschikbaar is. Er wordt nog geen volledige productimplementatie verwacht.

## 4.16 — Lesplanning

| Dagdeel | Onderwerp | Minuten |
|---|---|---:|
| 1 | Informatieanalyse, normalisatie, ERD en basisflow | 115 |
| 2 | ASA, ASD, functiecontracten en PSD | 145 |
| 3 | Stories, issues, dependencies en traceability | 120 |
| 4 | AI-review, eindopdracht, kennistoets | 100 |
| | **Totaal** | **480** |

De volledige [docentenhandleiding](teacher/DOCENTENHANDLEIDING.md) bevat instructies, demonstraties, mondelinge vragen en veelvoorkomende fouten.

## 4.17 — Beoordelingsrubric

| Categorie | Weging |
|---|---:|
| Informatieanalyse, normalisatie en ERD | 20% |
| Basisflow en ASA | 15% |
| ASD, PSD en functiecontracten | 25% |
| Stories, issues en planning | 20% |
| Traceability, validatie en review | 15% |
| Mondelinge toelichting | 5% |

De student behaalt minimaal 5,5 voor het gewogen resultaat, minimaal 15/20 voor de kennistoets en voldoet aan de verplichte acceptatievoorwaarden. Een open productbesluit mag niet als opgelost worden geregistreerd; het ontwerp moet wel expliciet vastleggen waarom implementatie geblokkeerd is. Gebruik het [beoordelingsformulier](teacher/BEOORDELING.md).

## 4.18 — Definition of Done

De student levert de eigen ontwerpdoorsnede en de review van het referentieontwerp op. Controleer de 31 criteria in het [afrondingswerkblad](teacher/DEFINITION-OF-DONE.md). De checklist is geen automatisch bewijs: de docent controleert de aangeleverde resultaten.

## 4.19 — Begrippenlijst

| Begrip | Betekenis |
|---|---|
| Informatiebehoefte | Gegevens die een actor nodig heeft om een doel te bereiken |
| Wireframe | Conceptuele schets van informatie en interactie |
| Normalisatie | Ordenen van relationele gegevens op basis van afhankelijkheden |
| PK / FK | Primaire sleutel / vreemde sleutel |
| Cardinaliteit | Aantal mogelijke relaties tussen entiteiten |
| ERD | Entity Relationship Diagram |
| Basisflow | Functionele activiteitenstroom zonder interne programmastatements |
| ASA | Application Structure Analysis; analyse van activiteiten en verantwoordelijkheden |
| ASD | Application Structure Diagram; functionele structuur per primaire entiteit |
| View | Weergave of conceptueel extern informatiebeeld |
| Controller | Ontvangst en coördinatie van een actie of request |
| Business Logic | Functionele regels en verwerking |
| Model | Verantwoordelijkheid voor toegang tot gegevens of infrastructuuradapter volgens contract |
| Cross-ASD-delegatie | Aanroep van een expliciet contract van de owning entiteit |
| PSD | Program Structure Diagram; interne werking van één functie |
| Functiecontract | Afspraak over verantwoordelijkheid, input, output en foutgedrag |
| Epic | Groepering van samenhangende gebruikersdoelen |
| User story | Actor, doel en gebruikerswaarde |
| Enabler | Technische of ontwerpwerkzaamheid die andere functionaliteit mogelijk maakt |
| Issue | Afgebakende, toetsbare ontwikkelopdracht |
| Acceptance criterion | Objectieve voorwaarde voor acceptatie |
| Dependency | Voorwaarde die een andere taak of beslissing eerst vereist |
| DAG | Directed Acyclic Graph; gerichte graaf zonder cycles |
| Topologische sortering | Volgorde waarin harde prerequisites voorafgaan aan afhankelijke taken |
| DoR | Definition of Ready |
| DoD | Definition of Done |
| Traceability | Herleidbaarheid van eis naar ontwerp, uitvoering en bewijs |
| Planned coverage | Aandeel eisen met geplande koppelingen |
| Completion evidence | Werkelijk bewijs van uitgevoerde en gevalideerde werkzaamheden |
| CAS | Compare-and-swap; voorwaardelijke wijziging op basis van verwachte toestand |
| Lease | Tijdelijk recht om een specifieke job te verwerken |
| Tombstone | Registratie dat gegevens logisch zijn ingetrokken/verwijderd |
| Idempotency | Herhaling van dezelfde operatie veroorzaakt geen ongewenst dubbel effect |

---

# Deel F — Vooruitblik: Module 05 — Model Context Protocol

![Van taak naar toolcontract](svg/22-module-05.svg)

We beschikken nu over een softwareontwerp, functiecontracten, testcriteria en een development backlog. De agent moet in de volgende fase ook op gecontroleerde wijze toegang krijgen tot hulpmiddelen zoals repositories en kennisservices. Module 05 introduceert daarvoor MCP. In module 06 leren we processen orkestreren met n8n. Pas daarna ontwikkelen en testen we de Skills die het gebruik van deze hulpmiddelen instrueren.

Een functie in het ASD is niet automatisch een MCP-tool. Alleen functies die expliciet als externe capability nodig zijn en waarvoor een goedgekeurd contract en rechtenmodel bestaat, kunnen worden blootgesteld. De ontwikkelaar blijft verantwoordelijk voor die keuze.

**Decompose before implementation. Connect before orchestration.**

---

# Bijlagen — integraal lespakket

De onderstaande bestanden maken deel uit van de module. Open ze vanuit deze map; zij zijn niet afhankelijk van het eerdere cursusproject.

- [HLD-baseline](baseline/reference/HLD.md)
- [Requirements](baseline/reference/REQUIREMENTS.md)
- [Informatie-inventarisatie](reference/INFORMATION-NEEDS.md)
- [ERD](reference/ERD.md)
- [ASA](reference/ASA.md)
- [Functiecatalogus](reference/FUNCTION-CATALOG.md)
- [Interne contracten](reference/INTERNAL-CONTRACTS.md)
- [API-detailvoorstel](reference/API-DETAIL.md)
- [Concurrency-ontwerpvoorstel](reference/CONCURRENCY-DESIGN.md)
- [Story map](reference/STORY-MAP.md)
- [Backlog](reference/BACKLOG.md)
- [Planning](reference/PLANNING.md)
- [Traceability](reference/TRACEABILITY.md)
- [Kennistoets](teacher/KENNISTOETS.md)
- [Antwoordmodel (docent)](teacher/ANTWOORDMODEL.md)
- [Beoordelingsformulier](teacher/BEOORDELING.md)
- [Docentenhandleiding](teacher/DOCENTENHANDLEIDING.md)
- [Definition of Done](teacher/DEFINITION-OF-DONE.md)
- [Installatie- en uitvoeringsinstructies](README.md)
- [Validatieverslag](VALIDATION.md)

## Herbruikbare werkbladen

- [WIREFRAME-TEMPLATE](templates/WIREFRAME-TEMPLATE.md)
- [BASISFLOW-TEMPLATE](templates/BASISFLOW-TEMPLATE.md)
- [ASA-TEMPLATE](templates/ASA-TEMPLATE.md)
- [ASD-TEMPLATE](templates/ASD-TEMPLATE.md)
- [FUNCTION-TEMPLATE](templates/FUNCTION-TEMPLATE.md)
- [PSD-TEMPLATE](templates/PSD-TEMPLATE.md)
- [USER-STORY-TEMPLATE](templates/USER-STORY-TEMPLATE.md)
- [ISSUE-TEMPLATE](templates/ISSUE-TEMPLATE.md)
- [DEFINITION-OF-READY](templates/DEFINITION-OF-READY.md)
- [ISSUE-DONE](templates/ISSUE-DONE.md)
- [TRACEABILITY-TEMPLATE](templates/TRACEABILITY-TEMPLATE.md)
- [AI-DECOMPOSITION-REVIEW](templates/AI-DECOMPOSITION-REVIEW.md)
