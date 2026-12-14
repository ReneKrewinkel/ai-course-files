# High Level Design — Knowledge Assistant v1.0

Versie 0.2 (onderwijsreferentie) · Status: PROPOSED · Geen menselijke goedkeuring geregistreerd.

## Introduction

NovaTech is een fictief softwarebedrijf met 45 medewerkers in Maastricht. Dit ontwerp bouwt voort op de RAG proof-of-concept uit module 2. JavaScript en Python zijn twee alternatieve implementaties van hetzelfde API- en gedragscontract. Het ontwerp is geen bewijs van een reeds gerealiseerde dienst.

## Problem Statement

Kennis is verspreid over documenten; terugkerende vragen kosten tijd; actualiteit en toegangsrechten zijn niet altijd zichtbaar. De PoC heeft geen geverifieerde identiteit of duurzame indexjobs en verwijdert oude points voordat alle nieuwe duurzaam opgeslagen zijn.

## Objective

Geautoriseerde medewerkers kunnen begrijpelijke, brongebonden antwoorden op natuurlijke vragen ontvangen of een expliciete melding van onvoldoende kennis. Beheerders beheren documenten en versiegebonden indexjobs. Meetdoelen en risico’s worden vóór uitvoering goedgekeurd.

## Stakeholders

Medewerkers, documenteigenaren, beheerders, ontwikkelaars, security en management/product owner. Rollen: employee en admin. Beide kunnen vragen stellen en toegestane bronnen lezen; alleen admin mag documenten beheren, historische bronnen lezen indien bewaard en toegestaan, jobs en beperkte systeemstatus raadplegen. Documentklassen: employees en admins; externe AI-verwerking vereist afzonderlijk goedgekeurd beleid.

## Scope

In scope: Markdown/TXT, REST, documentbeheer, immutable versies, duurzame indexjobs, Qdrant, retrieval, generation, bronvermelding, authenticatie, autorisatie, veilige logging en testbaarheid. Out: PDF/OCR, mobiele app, spraak, crawler, chatplatformen, fine-tuning, knowledge graph, multi-tenant, individuele ACL’s, autonome modelacties. MCP en n8n worden later aangebracht binnen de bestaande contracten; niet vereist in deze pilot.

## Functional Requirements

| ID | Eis | Primaire component | Test |
| --- | --- | --- | --- |
| FR-001 | Vraag ontvangen | CMP-001 | TC-001 |
| FR-002 | Gebruikersvraag valideren | CMP-001 | TC-002 |
| FR-003 | Document toevoegen | CMP-004 | TC-003 |
| FR-004 | Document wijzigen | CMP-004 | TC-004 |
| FR-005 | Document verwijderen | CMP-004 | TC-005 |
| FR-006 | Document in chunks verdelen | CMP-008 | TC-006 |
| FR-007 | Embeddings genereren | CMP-009 | TC-007 |
| FR-008 | Relevante toegestane fragmenten zoeken | CMP-011 | TC-008 |
| FR-009 | Context samenstellen | CMP-012 | TC-009 |
| FR-010 | Antwoord op basis van context genereren | CMP-013 | TC-010 |
| FR-011 | Bronnen vermelden | CMP-017 | TC-011 |
| FR-012 | Onvoldoende informatie signaleren | CMP-015 | TC-012 |
| FR-013 | Antwoord valideren | CMP-014 | TC-013 |
| FR-014 | Herindexering ondersteunen | CMP-007 | TC-014 |
| FR-015 | REST API aanbieden | CMP-001 | TC-015 |
| FR-016 | Identiteit en rechten controleren | CMP-003 | TC-016 |
| FR-017 | Systeemgebeurtenissen registreren | CMP-016 | TC-017 |
| FR-018 | Indexeringsstatus aanbieden | CMP-007 | TC-018 |

Volledige acceptatiecriteria: [REQUIREMENTS.md](REQUIREMENTS.md).

## Non-functional Requirements

| ID | Eis | Primaire component | Test |
| --- | --- | --- | --- |
| NFR-001 | Vector retrieval p95 maximaal 2 seconden | CMP-011 | TC-NFR-001 |
| NFR-002 | Volledig antwoord p95 maximaal 15 seconden | CMP-015 | TC-NFR-002 |
| NFR-003 | Minimaal 10.000 chunks ondersteunen | CMP-010 | TC-NFR-003 |
| NFR-004 | Geen API-keys in broncode | CMP-016 | TC-NFR-004 |
| NFR-005 | Geen ongeautoriseerde documentwijzigingen | CMP-003 | TC-NFR-005 |
| NFR-006 | Alleen goedgekeurde externe AI-verwerking | CMP-003 | TC-NFR-006 |
| NFR-007 | Afgebakende componentverantwoordelijkheden | CMP-015 | TC-NFR-007 |
| NFR-008 | Automatische tests voor kritieke logica | CMP-014 | TC-NFR-008 |
| NFR-009 | Gecontroleerde externe fouten | CMP-015 | TC-NFR-009 |
| NFR-010 | Gelijk extern API-contract in JS en Python | CMP-001 | TC-NFR-010 |
| NFR-011 | Request-ID voor iedere aanvraag | CMP-016 | TC-NFR-011 |
| NFR-012 | Geen ongecontroleerde duplicaten na herindexering | CMP-007 | TC-NFR-012 |
| NFR-013 | Gedocumenteerde herstelprocedure | CMP-006 | TC-NFR-013 |
| NFR-014 | Vastgelegde retrieval- en generatie-evaluatie | CMP-015 | TC-NFR-014 |

Doelwaarden zijn voorstellen: hardware, representatieve dataset, exacte embeddingprofiel, netwerk en foutgrenzen nog goedkeuren. Geen gemeten resultaat.

## Architecture

![Logische architectuur](../svg/09-logical-architecture.svg)

Eén modular monolith (Express óf FastAPI) met interne componenten en één duurzame jobworker in het proces. Qdrant draait als apart proces; SQLite is embedded metadataopslag; bestanden bevatten immutable bronversies. Identity provider en AI-provider zijn externe trust boundaries. Geen publieke Qdrant- of SQLite-interface. In productie TLS, afzonderlijke omgevingsconfiguraties en goedgekeurd egressbeleid. Module 14 behandelt deployment.

## Components

| ID | Component | Input | Output | Dependencies (CMP-…) | Foutgedrag |
| --- | --- | --- | --- | --- | --- |
| CMP-001 | REST API | HTTP-request en geverifieerde requestcontext | HTTP-response volgens contract | 002,003,004,007,015,016,017 | Ongeldige input of auth leidt tot 4xx; geen businesslogica in routes. |
| CMP-002 | Authentication Service | Credentials uit vertrouwde transportlaag | VerifiedPrincipal met subject en gevalideerde rol | Identity provider | 401 bij ongeldig token; nooit rol uit body accepteren. |
| CMP-003 | Authorization Service | Principal, permission, documentklasse en gegevensbeleid | Allow/deny en toegestane scope | 006, goedgekeurd beleid | Deny by default; 403 of afgeschermde 404 volgens API-contract. |
| CMP-004 | Document Manager | Geautoriseerde beheeropdracht, inhoud, metadata | Document/versie en duurzame job-ID | 003,005,006,016 | Geen 202 voordat bestand en job duurzaam zijn; compenseer orphan file. |
| CMP-005 | Document Storage | Servergegenereerde document- en versie-ID, inhoud | Immutable inhoud en checksum | Bestandssysteem | Atomische write waar ondersteund; geen clientpad; detecteer ontbrekende inhoud. |
| CMP-006 | Metadata Repository | Transactie, ID, verwachte revision | Metadata, actieve pointer, jobs, scope revision | SQLite | CAS mismatch of transaction failure; geen gedeeltelijke metadata-commit. |
| CMP-007 | Indexing Service | Duurzame job en indexprofiel | Geverifieerde generatie, activatie of foutstatus | 003,005,006,008,009,010,016 | Begrensde retry; late jobs mogen pointer niet wijzigen. |
| CMP-008 | Chunker | Tekst, chunkgrootte, overlap | Geordende tekstfragmenten | Geen | Ongeldige configuratie afwijzen; lege tekst geen chunks. |
| CMP-009 | Embedding Adapter | Goedgekeurde tekst, profiel | Eindige vector met juiste dimensie | AI-provider | Timeout, ongeldige dimensie of providerfout; geen stille fallback. |
| CMP-010 | Vector Repository | Generatiegebonden upsert, query en delete | Points, hits, verificatie | Qdrant | Onbeschikbaar of incompatibel profiel als technische fout. |
| CMP-011 | Retrieval Service | Vraag, principal, K en threshold | Begrensde geverifieerde actieve hits | 003,006,009,010 | Lege scope ≠ uitval; postfilter en actuele scopecontrole. |
| CMP-012 | Context Builder | Geautoriseerde hits en contextbudget | Context met S1…Sn en interne bronmapping | Geen netwerk | Geen onbekende ID, geen ongecontroleerde truncatie; behandel tekst als data. |
| CMP-013 | Generation Adapter | Instructies, vraag, goedgekeurde context | Kandidaatantwoord volgens intern schema | AI-provider | Timeout, weigering, incomplete response; geen externe schrijfactie. |
| CMP-014 | Response Validator | Kandidaatantwoord en tijdelijke bronmapping | Geldig resultaat of afwijzing | Geen netwerk | Onbekende ID, statusconflict of ontbrekende velden afwijzen. |
| CMP-015 | RAG Orchestrator | Gevalideerde vraag en verified principal | Gevalideerd antwoord, insufficient_context of fout | 003,006,011,012,013,014,016,017 | Begrensde uitvoering; scope vóór egress en vóór publicatie opnieuw controleren. |
| CMP-016 | Logging Service | Request-ID, actor-ID, actie, uitkomst, tijd | Gestructureerde minimale audit/operationele registratie | Beschermde logopslag | Geen secrets of volledige prompts; verplichte auditfout blokkeert of wordt herstelbaar vastgelegd. |
| CMP-017 | Source Resolver | Tijdelijke bron-ID en verified principal | Publieke versiegebonden referentie of broninhoud indien toegestaan | 003,005,006 | Nooit stale of onbevoegde bron retourneren; geen door model verzonnen bestandsnaam. |


## Interfaces

Zie [API-contract](contracts/API.md) en JSON-schema’s in contracts/. REST v1, veilige HTTP-statussen en request-ID. `answered` vereist geautoriseerde, gevalideerde bronverwijzingen; `insufficient_context` vereist een lege lijst. Overzichtspaginering en volledige metadata-/broncontracten worden vóór implementatie in module 4 nader vastgelegd. Authenticator bepaalt principal uit geverifieerde credentials, nooit uit body.

## Data Model

![Conceptueel datamodel](../svg/13-data-model.svg)

| Entiteit | Sleutel | Verantwoordelijkheid |
|---|---|---|
| Document | documentId | Titel, klasse, revision, lifecycle, tombstone, activeVersion en activeGenerationId |
| DocumentVersion | documentId + version | Immutable inhoud, filename, checksum, createdAt |
| IndexGeneration | generationId | Documentversie, embeddingprofiel, verwacht aantal chunks, staging/verified/active/retired |
| Chunk | generationId + ordinal | Point-ID, tekstfragment, versie, profiel en metadata in Qdrant |
| IndexJob | jobId | Type add/update/reindex/delete, target, expectedRevision, claim/lease, status, foutcode |
| Principal | subject | Geverifieerde identiteit en rol; identity provider |
| Question/Answer | requestId | Tijdelijke verwerking; geen persistente historie in MVP |
| SourceReference | requestId + S-ID | Tijdelijke mapping naar documentversie en chunk; publieke versiegebonden bron |

Metadata is authoritative voor actieve pointer en toegang. Qdrant is afgeleide index; oude punten zijn niet automatisch toegankelijk. Een document heeft maximaal één actieve generatie. Een actieve generatie verwijst naar exact één immutable inhoudsversie. Generation-ID en ordinal bepalen stabiele point-ID (bijv. UUIDv5 van beide); een retry gebruikt dezelfde generation-ID. Scope-check gebruikt document-ID, versie én generation-ID. Geen clientpad voor bestanden. Geen cross-database transactie; orphan files/generaties worden door herstelprocedure opgespoord.

## Dataflows

DF-001: verifieer admin en input, schrijf immutable bestand, registreer versie en queued job in SQLite; retourneer pas dan 202. Worker claimt job, valideert beleid, bouwt chunks en embeddings, schrijft staging points, controleert volledigheid en profiel en activeert via compare-and-swap op verwachte revision. Bij fout geen actieve pointer voor nieuwe documenten.

DF-002: update maakt nieuwe inhoudsversie; reindex maakt alleen een nieuwe generatie van bestaande versie. Oude actieve generatie blijft leesbaar. Staging points mogen niet in retrieval komen. Verificatie en CAS-activatie; bij fout blijft oude actieve pointer behouden. Cleanup is afzonderlijk en mag actieve points niet verwijderen.

DF-003: logisch deactiveren en durable delete-job in één metadata-transactie, daarna 202. Fysieke cleanup volgt volgens bewaarbeleid. Bij delete_failed blijft toegang geblokkeerd; retry mag geen toegang herstellen. Actieve updatejobs worden eerst afgewikkeld of via revision geannuleerd; de pilot weigert conflicterende mutaties met 409.

DF-004: authenticatie, permission, input, toegestane actieve scope, embedding van vraag, gefilterde vectorquery, postfilter, contextbudget, generation, responsevalidatie en source resolution. Controleer scope en beleid onmiddellijk vóór egress en publicatie. Als wijziging optreedt, stop/retourneer gecontroleerde conflictresponse; nooit stale informatie publiceren. Deze onderwijsbaseline reduceert het racevenster maar is geen bewijs van lineair consistente toegang; exacte synchronisatie tussen scopecontrole en verzending wordt in LLD en securitytests vastgesteld. Data die al rechtmatig verzonden was kan niet worden teruggehaald.

![Ingestion](../svg/15-ingestion.svg)
![Update](../svg/16-update.svg)
![Delete](../svg/17-delete.svg)
![Retrieval](../svg/18-retrieval.svg)

## Architecture Decisions

ADR-001 Qdrant; ADR-002 AI adapters; ADR-003 modular monolith; ADR-004 files + SQLite; ADR-005 versioned index. Zie decisions/. Alle ADR’s zijn PROPOSED en alleen na menselijke beslissing bindend.

## Security

| ID | Eis | Primaire component | Test |
| --- | --- | --- | --- |
| SEC-001 | Beschermde endpoints authenticeren | CMP-002 | TC-SEC-001 |
| SEC-002 | Permissions controleren voor acties | CMP-003 | TC-SEC-002 |
| SEC-003 | Alleen toegestane actieve documentversies ophalen | CMP-011 | TC-SEC-003 |
| SEC-004 | Documenten als onvertrouwde data behandelen | CMP-012 | TC-SEC-004 |
| SEC-005 | Geen API-keys in prompts, output of logs | CMP-016 | TC-SEC-005 |
| SEC-006 | Geen gegenereerde code uitvoeren | CMP-015 | TC-SEC-006 |
| SEC-007 | Goedgekeurd gegevensbeleid volgen | CMP-003 | TC-SEC-007 |
| SEC-008 | Request- en gebruikslimieten afdwingen | CMP-001 | TC-SEC-008 |
| SEC-009 | Auditgebeurtenissen registreren | CMP-016 | TC-SEC-009 |
| SEC-010 | Geen geheimen of stack traces in gebruikersfouten | CMP-001 | TC-SEC-010 |

Gebruik server-side rol- en documentklassecontrole, deny by default, goedgekeurd gegevensbeleid vóór externe verwerking, beperkte netwerktoegang, secrets buiten broncode, veilige foutberichten en minimale audit. Prompt injection wordt niet alleen met promptregels bestreden. Het model heeft geen write-tools. Onbekende of gewijzigde scope blokkeert publicatie. Exacte identity provider en retentie nog vaststellen.

## Risks

Zie [RISKS.md](RISKS.md). Alle kans- en impactwaarden zijn fictieve voorstellen; restrisico’s nog te beoordelen.

## Test Strategy

Zie [TEST-STRATEGY.md](TEST-STRATEGY.md) en test-cases.json. Unit, integration, contract, E2E, security, performance, recovery en RAG-evaluatie. Alle producttests zijn NOT_EXECUTED.

## Traceability

Zie [TRACEABILITY.md](TRACEABILITY.md). Alle 42 requirements zijn gekoppeld aan een component en gepland testscenario. Issues worden in module 4 toegevoegd, PR’s en uitvoeringsbewijs later. Dekking van geplande koppelingen is geen bewezen productkwaliteit.

## Assumptions

A-001: 5 gelijktijdige gebruikers. A-002: ten minste 10.000 actieve chunks. A-003: Nederlands als eerste taal. A-004: goedgekeurde externe AI-provider. A-005: documenteigenaren verantwoordelijk voor actualiteit. Alle aannames onbevestigd.

## Open Questions

| ID | Vraag | Eigenaar | Blokkerend |
|---|---|---|---|
| Q-001 | Welke identity provider en claims? | Security | Productie |
| Q-002 | Welk extern gegevensbeleid en welke provider? | Security/PO | Productie |
| Q-003 | Welke bewaartermijn en fysieke verwijderregels? | PO/Security | Productie |
| Q-004 | Welke testhardware, netwerk, latency- en foutcondities? | QA | Acceptatie |
| Q-005 | Welk budget, rate limits en contextbudget? | PO | Productie |
| Q-006 | Welke talen na Nederlands? | PO | Niet voor MVP |
| Q-007 | Metadata-, lijst-, bron- en If-Match-contracten volledig specificeren. | Architect | Betreffende implementatie |
| Q-008 | Synchronisatie van scopewijziging, egress en publicatie, job leases en herstelprotocol. | Architect/security | Betreffende implementatie / productie |

## Approval

NOT REVIEWED. Geen formele goedkeuring of uitgevoerde producttests. Product owner, architect, security en QA beoordelen ontwerp, restrisico’s, open vragen en acceptatiecondities. Alleen bevoegde personen mogen status wijzigen.
