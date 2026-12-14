# Antwoordmodel — Module 03

## Kennistoets

| Vraag | Antwoord | Toelichting |
| --- | --- | --- |
| 1 | B | Een HLD beschrijft het ontwerp en de grenzen, niet de volledige implementatie. |
| 2 | A | Het probleem komt vóór de technische oplossing. |
| 3 | C | Een stakeholder hoeft niet zelf gebruiker te zijn en krijgt niet automatisch rechten. |
| 4 | A | Scope beschrijft wat wel en niet bij de release hoort. |
| 5 | B | Essentiële veiligheid is niet optioneel. |
| 6 | C | Functionele eisen beschrijven wat het systeem doet. |
| 7 | A | Performance is een kwaliteitskenmerk; meetcondities zijn nodig. |
| 8 | B | ceil(0,95 × 20) = 19. |
| 9 | C | Dezelfde logische componenten kunnen in één backend draaien. |
| 10 | A | Interne modulariteit vereist geen afzonderlijke netwerkservice. |
| 11 | B | CMP-008 ontvangt tekst en levert geordende fragmenten zonder databaseafhankelijkheid. |
| 12 | C | Een duurzame job wordt geregistreerd; de jobstatus volgt later. |
| 13 | A | Contractvalidatie moet worden aangevuld met businessregels, security en inhoudelijke beoordeling. |
| 14 | B | Een generatie beschrijft een afgeleide index van een immutable versie. |
| 15 | C | Staging en geverifieerde activatie voorkomen een onnodig gat in de index. |
| 16 | A | Een geverifieerde identiteit is geen toestemming voor iedere actie. |
| 17 | B | Een ADR wordt pas bindend na menselijke goedkeuring. |
| 18 | C | Geplande koppelingen zijn geen testuitvoering. |
| 19 | A | Menselijke reviewers blijven verantwoordelijk voor beslissingen. |
| 20 | B | Module 4 vertaalt het HLD naar concrete werkzaamheden; implementatie volgt later. |

## Praktijkopdrachten — richtinggevende antwoorden

### 3.1 HLD of LLD

HLD: systeemgrens, keuze voor opslag, primaire componenten, trust boundaries, API-contract en meetdoelen. LLD: exacte functieparameters, SQL-transacties, queryimplementatie en algoritmedetails. Een gedetailleerd contract kan op beide niveaus voorkomen; de grens is afhankelijk van de ontwerpvraag. Beoordeel de argumentatie.

### 3.2 Probleemanalyse

Een passende analyse benoemt verspreide of verouderde informatie en de gevolgen voor studenten of medewerkers, zonder de database of AI-provider als probleem te presenteren. Meetvoorstellen: tijd om een toegestane bron te vinden en percentage juist beantwoorde referentievragen. Vraag naar gebruikersgroepen, datatoegang en actualiteitsverantwoordelijkheid. Feiten en aannames blijven gescheiden.

### 3.3 Use cases

UC-002: admin, geauthenticeerd en bevoegd, geldige Markdown/TXT; acceptatie is 202 + job-ID; bij fout geen actieve versie. UC-003: admin, bestaande revision, nieuwe immutable versie; fout behoudt vorige generatie. UC-004: admin, toestemming en revision; deactivering vóór fysieke cleanup. Geen geldige rol uit een requestbody. Een valide request van een employee kan nog steeds 403 krijgen.

### 3.4 Scope en MoSCoW

Must: vragen, bronvermelding, indexering, autorisatie, kritieke audit. Mogelijk should/could: extra tokenoverzicht en export; keuzes motiveren. Mobiele app, spraak en crawler zijn buiten de MVP. Dark mode voor een toekomstige UI is geen verplichte backendfeature. Andere keuzes alleen met expliciete scopewijziging.

### 3.5 Requirements

Een voldoende requirement beschrijft observeerbaar gedrag. Bijvoorbeeld: 'Bij een vraag zonder toegestane relevante context MUST de orchestrator HTTP 200 met status insufficient_context en lege bronlijst retourneren.' Negatief: bij Qdrant-uitval MUST het systeem een technische fout geven en niet doen alsof kennis ontbreekt.

### 3.6 Percentielen

p95 = 1.900 ms; maximum = 4.500 ms. Alleen de laatste waarde aanpassen naar 10.000 verandert de p95 niet. Als ook de voorlaatste waarde 5.000 wordt, is de p95 5.000. Een benchmark vereist representatieve workload, vastgelegde meetcondities en rapportage van fouten. Een gemiddelde of één synthetische dataset is niet voldoende.

### 3.7 Architectuur

Contextdiagram: actors, systeem, identity provider, AI-provider, Qdrant. Logisch: documentbeheer, vraagafhandeling, adapters, metadata. Deployment: één backend, afzonderlijke Qdrant, lokale duurzame opslag en externe diensten. Qdrant-uitval leidt tot gecontroleerde fout; geen verzonnen antwoord. Nieuwe indexfout houdt oude actieve pointer intact.

### 3.8 Componenten

| Situatie | Primaire component |
|---|---|
| Verlopen token afkeuren | CMP-002 |
| Toestemming voor beheeractie | CMP-003 |
| Tekst fragmenteren | CMP-008 |
| Embeddingdimensie controleren | CMP-009 |
| Zoeken binnen toegestane actieve generaties | CMP-011 |
| Tijdelijke bron-ID's naar publieke metadata | CMP-017 |
| Kandidaat met onbekende bron-ID afkeuren | CMP-014 |
| Geweigerde beheeractie loggen | CMP-016 |

### 3.9 Contracten

| Invoer of situatie | Schema | Functioneel / security | Verwacht |
|---|---|---|---|
| Geldige vraag | Ja | Ja bij verified principal | Verwerken |
| Alleen spaties | Ja | Nee | 400 |
| Getal | Nee | Nee | 400 |
| Extra role-veld | Nee | Nee | 400, geen privileges |
| Geldige documentrequest door employee | Ja | Nee | 403, geen mutatie |
| answered met lege sources | Ja volgens structureel oefenschema | Nee | Kandidatenresponse afwijzen |

Een bestandsnaam die een pad bevat kan structureel een string zijn, maar moet functioneel worden afgekeurd. Het systeem genereert eigen opslagpaden.

### 3.10 Lifecycle

Nieuwe complete generatie: activeer na verificatie/CAS. Ontbrekend point: failed/update_failed, geen nieuwe activatie. Verkeerde revision: niet activeren. Qdrant-uitval tijdens delete: delete_failed, toegang blijft dicht. Gewijzigde scope tijdens generatie: stale publicatie blokkeren. Herindexering: nieuwe generatie, dezelfde immutable inhoudsversie. Een state-check alleen is geen database- of autorisatiecontrole.

### 3.11 ADR

Beide matrices kunnen andere uitkomsten hebben. Onderbouw gewichten en vermeld aannames. Het besluit is PROPOSED totdat een bevoegde reviewer accepteert. Fictieve scores zijn geen benchmark.

### 3.12 Security

Employee mag een vraag stellen met toegestane employee-data. Employee mag admin-only bron niet lezen. Admin mag documenten wijzigen na permission- en revisioncontrole. Admin mag niet-goedgekeurde bron niet naar externe AI sturen. Onbekende rol krijgt geen toegang. Verwijderde bron komt bij geen enkele rol in RAG-context.

### 3.13 Traceability

De oefenfixture begint met 3/4 = 75% en exitcode 1. Na koppelen van FR-004 is 100% geplande dekking mogelijk. Een dubbele ID of onbekende koppeling moet worden gerapporteerd. De volledige referentiebaseline heeft 42 geplande koppelingen; dit bewijst geen implementatie of producttestresultaat.

### 3.14 Review

De heading-validator vindt ontbrekende koppen maar niet automatisch slechte tekst, onjuiste architectuur of ontbrekende securitymaatregelen. AI-review kan suggesties vinden en missen. Een menselijke reviewer koppelt iedere bevinding aan bewijs en beoordeelt ernst. Geen modelreview kan goedkeuring vervangen.

### 3.15 Eindopdracht

Beoordeel vooral de samenhang: requirement → component → contract/dataflow → testcase. Een alternatief ontwerp is toegestaan wanneer consequent, toetsbaar en expliciet onderbouwd. Een productieblokkerende vraag mag voor de module open blijven indien zichtbaar vastgelegd en de betreffende implementatie/release niet ongecontroleerd vrijgegeven wordt.
