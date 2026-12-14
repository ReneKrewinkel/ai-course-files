# Functiecatalogus — PROPOSED

Functie-ID’s zijn ontwerpidentiteiten, geen verplichte bestandsnamen. Namen en contracten moeten vóór uitvoering worden beoordeeld. Een cross-ASD-call loopt via Business Logic of Controller van de eigenaar, nooit rechtstreeks naar Model. Pure functies zonder I/O hebben bewust geen Model-blok.

## ASD-PRN — Principal

Geverifieerde identiteit en toegestane acties. Opslag: Identity provider; vertrouwd requestobject (geen lokale gebruikersdatabase).

| Functie-ID | Lane | Naam | Component | Input | Output | Constraint | Calls |
| --- | --- | --- | --- | --- | --- | --- | --- |
| FN-PRN-01 | Controller | resolvePrincipal | CMP-002 | Credentials uit HTTP-laag | VerifiedPrincipal of 401 | Nooit rol uit requestbody gebruiken. | FN-PRN-04 |
| FN-PRN-02 | Business Logic | authorizeAction | CMP-003 | VerifiedPrincipal, permission, scope | Allow/deny | Deny by default; 403 of afgeschermde 404. | — |
| FN-PRN-03 | Business Logic | authorizeExternalProcessing | CMP-003 | VerifiedPrincipal/service actor, gegevensklasse, providerprofiel, policy | Goedgekeurde egress of deny | Onbekend of niet-goedgekeurd beleid blokkeert verzending. | — |
| FN-PRN-04 | Model | verifyCredentials | CMP-002 | Credentials | Geverifieerde claims | Goedgekeurde identity provider; geen zelf verzonnen claims. | — |

## ASD-DOC — Document

Documentmetadata, zichtbaarheid en actieve pointer. Opslag: SQLite Document; authoritative scope.

| Functie-ID | Lane | Naam | Component | Input | Output | Constraint | Calls |
| --- | --- | --- | --- | --- | --- | --- | --- |
| FN-DOC-01 | View | documentOverview | CMP-001 | Geautoriseerde metadata | Representatie overzicht/detail | Alleen velden uit goedgekeurd contract; wireframe is analyse, geen UI-verplichting. | — |
| FN-DOC-02 | Controller | handleDocumentCommand | CMP-001 | Request, principal, If-Match indien nodig | 202/4xx/5xx | Route coördineert; geen database- of providerlogica. | FN-PRN-01, FN-PRN-02, FN-DOC-04, FN-DOC-05, FN-DOC-06, FN-AUD-01 |
| FN-DOC-03 | Controller | handleDocumentRead | CMP-001 | Request, principal, query/pad | 200 of veilige fout | Autorisatie vóór lezen; paginering begrensd. | FN-PRN-01, FN-PRN-02, FN-DOC-07, FN-DOC-01 |
| FN-DOC-04 | Business Logic | registerDocument | CMP-004 | Geautoriseerde invoer, version en job intent | Duurzaam document en job-ID | Geen 202 voordat bestand én metadata/job duurzaam zijn; orphan herstel. | FN-VER-01, FN-JOB-04, FN-DOC-09 |
| FN-DOC-05 | Business Logic | registerUpdate | CMP-004 | Document-ID, nieuwe inhoud, revision | Nieuwe immutable versie en queued job | Actieve pointer blijft behouden; stale revision 412, conflict 409. | FN-VER-01, FN-JOB-04, FN-DOC-09 |
| FN-DOC-06 | Business Logic | deactivateDocument | CMP-004 | Document-ID, expected revision | Tombstone en duurzame delete-job | Logische deactivatie en job in dezelfde transactie; cleanup kan later falen. | FN-JOB-04, FN-DOC-09 |
| FN-DOC-07 | Business Logic | getAuthorizedMetadata | CMP-004 | Principal, filters/pad | Toegestane metadata | Geen bestaanslek; scope en rechten gelden per item. | FN-DOC-10 |
| FN-DOC-08 | Business Logic | getActiveScope | CMP-003 | Principal | Toegestane actieve document/versie/generatie tuples en revision | Metadata is authoritative; nooit alleen Qdrant payload vertrouwen. | FN-PRN-02, FN-DOC-10 |
| FN-DOC-09 | Model | commitDocumentTransaction | CMP-006 | Transactievoorstel, expected revision | Commit of conflict | SQLite-transactie; geen verborgen cross-database transactie; gezamenlijke metadata-commit expliciet toegestaan via coördinatie. | — |
| FN-DOC-10 | Model | readDocumentMetadata | CMP-006 | Document-ID/filter | Metadata of afgeschermde fout | Geen directe SQL vanuit andere ASD’s; scope via eigenaar. | — |
| FN-DOC-11 | Business Logic | commitCoordinatedMutation | CMP-006 | Mutation proposal incl. version/job/generation intents | Commit or conflict | Coordinates one SQLite transaction with entity-owned metadata operations; no independent nested commits. | FN-DOC-09 |
| FN-DOC-12 | Business Logic | readInternalMetadata | CMP-004 | Trusted service context, document-ID | Internal descriptor | Internal access only, explicit permission and current scope checked by caller; no direct public response. | FN-DOC-10 |

## ASD-VER — DocumentVersion

Immutable inhoudsversies en opslag. Opslag: SQLite DocumentVersion + server-side bestanden.

| Functie-ID | Lane | Naam | Component | Input | Output | Constraint | Calls |
| --- | --- | --- | --- | --- | --- | --- | --- |
| FN-VER-01 | Business Logic | prepareImmutableVersion | CMP-005 | Server-ID, inhoud, filename | Version descriptor en checksum | Valideer filename/inhoud, genereer opslagpad server-side; bestaande inhoud niet overschrijven. | FN-VER-03 |
| FN-VER-02 | Business Logic | readAuthorizedVersion | CMP-017 | Principal, document-ID, version | Toegestane versie-inhoud of fout | Employee alleen actieve versie, admin alleen toegestane bewaarde bron; tombstone blokkeert toegang. | FN-PRN-02, FN-DOC-08, FN-VER-04 |
| FN-VER-03 | Model | writeImmutableFile | CMP-005 | Interne storage key, bytes | Duurzaam bestand/checksum | Atomische write waar ondersteund; geen clientpad. | — |
| FN-VER-04 | Model | readVersionFile | CMP-005 | Interne storage key | Bytes of gecontroleerde fout | Check integriteit; geen raw pad in publieke response. | — |
| FN-VER-05 | Model | deleteEligibleVersionFile | CMP-005 | Goedgekeurde cleanup-selectie | Verwijderd/al afwezig of fout | Alleen volgens goedgekeurde retentie en na logische deactivatie. | — |
| FN-VER-06 | Business Logic | readVersionForIndexing | CMP-005 | Claimed authorized job, version-ID | Verified contents | Data policy before provider; no direct client read. | FN-VER-04 |
| FN-VER-07 | Business Logic | cleanupEligibleVersion | CMP-005 | Approved cleanup intent | Result or safe retry | Recheck tombstone/retention; never restore access. | FN-VER-05 |

## ASD-JOB — IndexJob

Duurzame jobstatus, claims en herstart. Opslag: SQLite IndexJob.

| Functie-ID | Lane | Naam | Component | Input | Output | Constraint | Calls |
| --- | --- | --- | --- | --- | --- | --- | --- |
| FN-JOB-01 | View | presentJobStatus | CMP-001 | Geautoriseerde jobstatus | Publieke job-status response | Geen interne stack trace, lease token of secret. | — |
| FN-JOB-02 | Controller | handleStatusRequest | CMP-001 | Principal, job-ID | 200 of veilige fout | Alleen indexing:manage. | FN-PRN-01, FN-PRN-02, FN-JOB-06, FN-JOB-01 |
| FN-JOB-03 | Controller | handleReindexRequest | CMP-001 | Principal, document-ID, expected revision | 202 of conflict/fout | Geen nieuwe inhoudsversie; alleen nieuwe generatie. | FN-PRN-01, FN-PRN-02, FN-DOC-12, FN-JOB-04, FN-DOC-11 |
| FN-JOB-04 | Business Logic | enqueueIndexJob | CMP-007 | Job intent en transaction context | Duurzame jobdescriptor | Document mutatie en job registratie in één metadata-transactie waar vereist. | — |
| FN-JOB-05 | Business Logic | executeIndexJob | CMP-007 | Geclaimde job | Succeeded/failed of begrensde retry | Policy, lease, expected revision; delegateer generatie en cleanup; nooit pointer wijzigen na verlies claim. | FN-VER-06, FN-PRN-03, FN-GEN-01, FN-CHK-01, FN-CHK-02, FN-CHK-03, FN-CHK-08, FN-GEN-02, FN-GEN-03, FN-GEN-04, FN-VER-07, FN-JOB-07, FN-AUD-01, FN-CHK-10 |
| FN-JOB-06 | Business Logic | getJobStatus | CMP-007 | Principal, job-ID | Queued/running/succeeded/failed | Onbekende ID 404; employee 403. | FN-JOB-08 |
| FN-JOB-07 | Model | claimOrRecordJob | CMP-006 | Job-ID, claim token, lease, verwacht status/revision | Duurzame toestand of conflict | CAS en transactionele status; geen onbeperkte retry. | — |
| FN-JOB-08 | Model | readJobRecord | CMP-006 | Job-ID | Job record or not found | Read-only; no claim or mutation. | — |
| FN-JOB-09 | Business Logic | transitionJobState | CMP-007 | Job intent, token, lease, expected state | Updated job or conflict | Only valid state/lease transitions; shared transaction where needed. | FN-JOB-07 |

## ASD-GEN — IndexGeneration

Staging, verificatie, activatie en retired index. Opslag: SQLite IndexGeneration; pointer in Document.

| Functie-ID | Lane | Naam | Component | Input | Output | Constraint | Calls |
| --- | --- | --- | --- | --- | --- | --- | --- |
| FN-GEN-01 | Business Logic | prepareGeneration | CMP-007 | Version, embeddingprofiel, stabiele generation-ID | Staging descriptor | Retry hergebruikt generatie; geen actieve pointer. | FN-GEN-05 |
| FN-GEN-02 | Business Logic | verifyGeneration | CMP-007 | Verwacht profiel, aantal, persistente points | Verified descriptor of fout | Volledigheid en profiel controleren; gedeeltelijke write is niet verified. | FN-CHK-09, FN-GEN-05 |
| FN-GEN-03 | Business Logic | activateVerifiedGeneration | CMP-007 | Verified descriptor, documentrevision, geldig claim token | Activatievoorstel of conflict | CAS op document en job; oude generatie pas retired in succesvolle transactie. | FN-DOC-11, FN-GEN-05, FN-JOB-09 |
| FN-GEN-04 | Business Logic | retireEligibleGeneration | CMP-007 | Niet-actieve generatie, cleanup policy | Cleanup-selectie | Actieve generatie nooit verwijderen; beleid en scope opnieuw controleren. | FN-DOC-08, FN-CHK-10, FN-GEN-05 |
| FN-GEN-05 | Model | recordGenerationMetadata | CMP-006 | Generation-ID, status, profiel, versie | Staging/verified/active/retired metadata | Mutatie via transactiecoördinatie van metadatarepository. | — |
| FN-GEN-06 | Business Logic | commitGenerationMetadata | CMP-007 | Generation intent, transaction context | Updated metadata or conflict | Shared SQLite transaction for activation; no separate partial commit. | FN-GEN-05 |

## ASD-CHK — Chunk

Geordende fragmenten en afgeleide vectoren. Opslag: Qdrant; geen tweede SQL-opslag voor tekstfragmenten.

| Functie-ID | Lane | Naam | Component | Input | Output | Constraint | Calls |
| --- | --- | --- | --- | --- | --- | --- | --- |
| FN-CHK-01 | Business Logic | chunkText | CMP-008 | Tekst, chunkSize, overlap | Geordende chunks | Unicode-codepoints; lege input []; ongeldige grootte/overlap afwijzen. | — |
| FN-CHK-02 | Business Logic | embedApprovedText | CMP-009 | Goedgekeurde tekst, profiel | Eindige vector | Egress vooraf geautoriseerd; timeout, dimensie/profielcheck. | FN-PRN-03 |
| FN-CHK-03 | Business Logic | buildStablePoints | CMP-010 | Generation-ID, ordinal, vector, metadata | Deterministische point records | Generation-ID + ordinal stabiele sleutel; immutable metadata. | — |
| FN-CHK-04 | Business Logic | searchAllowedPoints | CMP-010 | Vector, toegestane generation-ID’s, K, threshold | Gefilterde hits | Lege scope zonder provider/query; fout ≠ lege resultaten; postfilter door retrieval. | FN-CHK-06 |
| FN-CHK-05 | Model | upsertGenerationPoints | CMP-010 | Staging points | Bevestigde write of fout | Idempotent per point-ID, geen ongecontroleerde duplicaten. | — |
| FN-CHK-06 | Model | queryVectorRepository | CMP-010 | Vector, filter, limit | Hits of infrastructuurfout | Filter vóór query, geen onbeperkte query. | — |
| FN-CHK-07 | Model | inspectOrDeletePoints | CMP-010 | Generation-ID en toegestane operatie | Inspectie of cleanup-resultaat | Nooit actieve generatie verwijderen; geen query zonder scope. | — |
| FN-CHK-08 | Business Logic | storeStagingPoints | CMP-010 | Staging descriptor, point records | Verified acknowledgement or fault | Only staging target; point IDs stable. | FN-CHK-05 |
| FN-CHK-09 | Business Logic | inspectGenerationPoints | CMP-010 | Generation-ID | Count/profile/ordinals | Read-only; distinguish partial from absent. | FN-CHK-07 |
| FN-CHK-10 | Business Logic | cleanupGenerationPoints | CMP-010 | Authorized retired/staging cleanup intent | Cleanup result | Reject active generation; scope recheck via owner. | FN-CHK-07 |

## ASD-QST — Question

Vraag, retrieval en coördinatie van vraagafhandeling. Opslag: Request-scoped object; geen persistente historie.

| Functie-ID | Lane | Naam | Component | Input | Output | Constraint | Calls |
| --- | --- | --- | --- | --- | --- | --- | --- |
| FN-QST-01 | View | questionForm | CMP-001 | Vraag en geautoriseerde antwoordrepresentatie | Request/response-weergave | Conceptueel wireframe; geen nieuwe frontend-scope. | — |
| FN-QST-02 | Controller | handleQuestionRequest | CMP-001 | HTTP request | 200 of foutcontract | Authenticatie, permission, request-ID, limieten vóór RAG. | FN-PRN-01, FN-PRN-02, FN-QST-03, FN-QST-05, FN-ANS-01, FN-AUD-01 |
| FN-QST-03 | Business Logic | validateQuestion | CMP-001 | JSON body | Gevalideerde vraag of 400 | Exact één question-veld, 1–1000 codepoints en niet alleen witruimte. | — |
| FN-QST-04 | Business Logic | retrieveRelevantChunks | CMP-011 | Vraag, principal, scope, K, threshold | Toegestane actuele hits | Embed vraag alleen na policy; filter en postfilter op tuple; K begrensd. | FN-DOC-08, FN-CHK-02, FN-CHK-04 |
| FN-QST-05 | Business Logic | orchestrateAnswer | CMP-015 | Gevalideerde vraag, principal, request-ID | Answer + resolved sources of fout | Geen context ≠ infrastructuurfout; hercontrole vóór egress en publicatie; geen write-tools. | FN-QST-04, FN-SRC-02, FN-PRN-03, FN-ANS-02, FN-ANS-03, FN-ANS-04, FN-SRC-03, FN-DOC-08 |

## ASD-ANS — Answer

Kandidaatantwoord, status en presentatie. Opslag: Request-scoped object; geen persistente historie.

| Functie-ID | Lane | Naam | Component | Input | Output | Constraint | Calls |
| --- | --- | --- | --- | --- | --- | --- | --- |
| FN-ANS-01 | View | presentAnswer | CMP-001 | Gevalideerd antwoord en bronlijst | Publieke response | Geen model-gegenereerde bronmetadata; tekst als data, niet als code. | — |
| FN-ANS-02 | Business Logic | generateCandidate | CMP-013 | Vraag, instructies, goedgekeurde context | Kandidaat-JSON of gecontroleerde fout | Timeout, incomplete output en weigering niet als succes behandelen. | FN-PRN-03 |
| FN-ANS-03 | Business Logic | validateCandidate | CMP-014 | Kandidaat, tijdelijke bronmapping | Gevalideerd resultaat of afwijzing | Statusregels, schema en geldige S-ID’s; geen inhoudelijke waarheidclaim. | FN-SRC-05 |
| FN-ANS-04 | Business Logic | createInsufficientAnswer | CMP-015 | Reden: daadwerkelijk onvoldoende context | Insufficient_context met lege bronlijst | Nooit gebruiken om Qdrant- of provideruitval te verbergen. | — |

## ASD-SRC — SourceReference

Tijdelijke S-ID mapping en publieke brongegevens. Opslag: Request-scoped mapping; versie-inhoud via DocumentVersion.

| Functie-ID | Lane | Naam | Component | Input | Output | Constraint | Calls |
| --- | --- | --- | --- | --- | --- | --- | --- |
| FN-SRC-01 | Controller | handleSourceRead | CMP-001 | Principal, document-ID, version | 200 of 404/403 | Toegang opnieuw controleren, geen interne paden. | FN-PRN-01, FN-VER-02 |
| FN-SRC-02 | Business Logic | assembleContext | CMP-012 | Geautoriseerde hits, budget | Context en tijdelijke S-ID mapping | Onvertrouwde fragmenten als data; geen stille overschrijding of bronverlies. | — |
| FN-SRC-03 | Business Logic | resolveSources | CMP-017 | S-ID’s, mapping, actuele scope | Publieke bronrecords | Documentversie en chunk uit servermapping, niet uit model; hercontrole vóór publicatie. | FN-SRC-04, FN-DOC-08, FN-PRN-02 |
| FN-SRC-04 | Model | readRequestMapping | CMP-012 | Request-ID, S-ID | Interne bronmapping | Alleen in requestgeheugen; geen persistente chat. | — |
| FN-SRC-05 | Business Logic | getMappedReference | CMP-012 | Request-ID, S-ID | Mapped reference or not found | Only request-local mapping. | FN-SRC-04 |

## ASD-AUD — AuditEvent

Minimale audit- en operationele gebeurtenissen. Opslag: Beschermde logopslag; voorgestelde aanvullende logische entiteit.

| Functie-ID | Lane | Naam | Component | Input | Output | Constraint | Calls |
| --- | --- | --- | --- | --- | --- | --- | --- |
| FN-AUD-01 | Business Logic | createAuditEvent | CMP-016 | Request-ID, actor indien beschikbaar, actie, uitkomst, tijd | Geminimaliseerd event | Geen prompts, secrets, interne paden of vertrouwelijke inhoud. | FN-AUD-02 |
| FN-AUD-02 | Model | persistAuditEvent | CMP-016 | Geminimaliseerd event | Bevestigde of herstelbaar geregistreerde audit | Verplichte auditfout mag niet ongemerkt actie laten slagen. | — |
