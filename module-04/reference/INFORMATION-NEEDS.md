# Informatiebehoefte en wireframes — PROPOSED

Deze wireframes zijn analyseartefacten. De bestaande REST API is het productcontract; de cursus verplicht hier geen nieuwe grafische frontend. Gebruikershandelingen kunnen ook via een terminal of API-client worden getest.

## Inventarisatie

| ID | Actor | Moment / output | Informatie nodig | Bron / eigenaar | Niet tonen | Requirement |
|---|---|---|---|---|---|---|
| INF-01 | Employee | Vraag invoeren | question, geverifieerde actor | Question, Principal | Rol als bewerkbaar veld, API-key | FR-001, FR-002, FR-016 |
| INF-02 | Employee | Antwoord lezen | answer, status, requestId, sources | Answer, SourceReference | Onbevoegde hits, interne mapping, generation secrets | FR-010–013, SEC-003 |
| INF-03 | Employee/admin | Bron opvragen | documentId, documentVersion, filename, content | DocumentVersion, SourceReference | Intern storage path, ingetrokken inhoud | FR-011, FR-015, SEC-003 |
| INF-04 | Admin | Documentoverzicht/detail | documentId, title, accessClass, revision, lifecycle, actieve pointer | Document | Content zonder broncontrole, secret | FR-015, FR-016 |
| INF-05 | Admin | Toevoegen/wijzigen | title, filename, content, accessClass, optionele tags/category, revision bij update | Document, DocumentVersion | Client-opgegeven opslagpad | FR-003, FR-004 |
| INF-06 | Admin | Delete/reindex | document-ID, revision, status van registratie | Document, IndexJob | Vrije point-ID/SQL-opdracht | FR-005, FR-014 |
| INF-07 | Admin | Jobstatus | requestId, jobId, status | IndexJob | Claim-token, stacktrace | FR-018 |
| INF-08 | Admin | Health | Beperkte status, request-ID | Audit/operationele status | Hosts, tokens, configuratie | FR-015, FR-017 |
| INF-09 | QA | Evaluatieverslag | model/profiel, datasetversie, hit rate, groundedness, p95, fouten | Testregistratie, fixtures | Productiedata, prompts met secrets | NFR-001–003, NFR-014 |

## Wireframes

### WF-01 — Vraag en antwoord

![Vraag](../svg/02-wireframe-question.svg)

Actie: POST /api/v1/questions. Resultaat 200 (answered of insufficient_context) of veilig foutcontract. Verwijzing naar bronversie via de gecontroleerde source-route.

### WF-02 — Documentbeheer

![Document](../svg/03-wireframe-document.svg)

Acties: GET lijst/detail, POST document, PUT document, DELETE document, POST reindex. Een 202 bevat een job-ID. De gebruiker mag uit 202 niet concluderen dat de wijziging actief is. Een nieuwe revision wordt na herladen van toegestane metadata gebruikt.

### WF-03 — Indexeringsstatus

![Job](../svg/04-wireframe-job.svg)

Actie: GET /api/v1/indexing/:id. Het bestaande job-statuscontract bevat requestId, jobId en status. Document-ID en targetversie op het wireframe zijn bekende context van de beheeractie en hoeven niet uit de jobstatus-API te komen. Extra velden zijn geen stilzwijgende contractuitbreiding.

## Navigatie en afbakening

Begin met WF-01 voor employee; beheerder krijgt daarnaast toegang tot WF-02/WF-03. Iedere knop of actie moet een bekende API-operatie en response hebben; modeloutput mag geen actie uitvoeren. Authentication is een noodzakelijke toegangsstap, maar keuze van login-interface/identity provider is Q-001 en nog niet vastgesteld. De gebruiker mag niet via een admin-wireframe onbevoegde rechten verkrijgen. Bij review worden de informatievelden en acties gekoppeld aan de ERD en het bestaande API-contract.
