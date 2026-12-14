# Testmatrix — Module 06

T-tests zijn verplichte lokale n8n-runtime-scenario’s; L-tests gelden voor de optionele live-uitbreidingen. Voer de relevante scenario’s voor beide services uit. Noteer afzonderlijke status, datum, versie en evidence. Alle onderstaande runtime-tests zijn in het referentiepakket **NOT EXECUTED**; uitgevoerde offline tests staan in [VALIDATION.md](../VALIDATION.md).

| ID | Workflow / laag | Actie | Verwacht | Status |
|---|---|---|---|---|
| T01 | Basis Compose | Start basisomgeving; controleer hostports en volume | Drie services; health fixture; loopback | NOT EXECUTED |
| T02 | Import | Importeer alle verplichte workflows, inspecteer nodeversies | Geldige nodes, juiste verbindingen, geen automatische activatie | NOT EXECUTED |
| T03 | WF-00 | 3 demo-items + extra defaultlimit | Correcte mapping en valid/invalid status | NOT EXECUTED |
| T04 | WF-01 | Eén geldig en één ongeldig item | Twee routes, merge bevat beide | NOT EXECUTED |
| T05 | WF-01B | Drie vragen, batch size 1 | Drie calls, Done bereikt, geen herhaling | NOT EXECUTED |
| T06 | WF-09 | Geldige POST via Test URL | Gecontroleerd JSON-antwoord met bronnen | NOT EXECUTED |
| T07 | WF-09 | Lege vraag | Afgewezen, geen antwoord met verzonnen bron | NOT EXECUTED |
| T08 | WF-09 | Extra veld admin | Mappingnode stopt | NOT EXECUTED |
| T09 | WF-12/B | Koppel subworkflow, geldige en lege vraag | Correct resultaat en gecontroleerde fout | NOT EXECUTED |
| T10 | WF-02 | Nieuwe versie 2 met nieuwe requestId | indexed, replayed false | NOT EXECUTED |
| T11 | WF-02 | Zelfde requestId en payload | replayed true; geen extra actieve versie | NOT EXECUTED |
| T12 | WF-02 | Zelfde requestId, andere payload | 409 IDEMPOTENCY_CONFLICT | NOT EXECUTED |
| T13 | WF-02 | Lagere revision, nieuwe key | 409 STALE_REVISION | NOT EXECUTED |
| T14 | WF-02 | Zelfde revision, andere tekst, nieuwe key | 409 REVISION_CONFLICT | NOT EXECUTED |
| T15 | WF-03 | Vakantievraag vóór wijziging | 28 dagen, document 02, revision 1 | NOT EXECUTED |
| T16 | WF-03 | Vakantievraag na wijziging | 30 dagen, document 02, revision 2 | NOT EXECUTED |
| T17 | WF-03 | qxznonexistent | insufficient_context; geen bron | NOT EXECUTED |
| T18 | WF-03 | Fictieve bron S99 in node-test | Validatie stopt; geen succesclaim | NOT EXECUTED |
| T19 | WF-04 | get_document 02 | Bekende fixturetekst; mode direct-core-not-mcp | NOT EXECUTED |
| T20 | WF-04 | delete_document | Onbekende tool afgewezen | NOT EXECUTED |
| T21 | WF-04 | Extra argument admin | Contractfout | NOT EXECUTED |
| T22 | WF-05 | ISS-002 | Oorspronkelijke IDs; dependency en open vraag; ready false | NOT EXECUTED |
| T23 | WF-05 | Onbekend issue | 404; geen nieuw issue | NOT EXECUTED |
| T24 | WF-06A/WF-08 | Nieuw pending voorstel | BLOCKED en STOP | NOT EXECUTED |
| T25 | WF-06B | Ongeldige of ontbrekende token | 403 | NOT EXECUTED |
| T26 | WF-06B | Verkeerde digest | 409 | NOT EXECUTED |
| T27 | WF-06B/WF-08 | Reviewer reject | BLOCKED; geen actie | NOT EXECUTED |
| T28 | WF-06B/WF-08 | Reviewer approve nieuw voorstel | DEMO_PLAN_ONLY; productReady false | NOT EXECUTED |
| T29 | WF-06B/WF-08 | Verlopen voorstel / scope mismatch | Geen approval of plan voor ander issue | NOT EXECUTED |
| T30 | WF-06B | Herhaalde identieke beslissing; daarna omkering | Idempotente eindstatus, omkering 409 | NOT EXECUTED |
| T31 | WF-07 | ISS-002 | DRAFT, bestaande producttest-IDs NOT EXECUTED | NOT EXECUTED |
| T32 | WF-11 | 503 en begrensde retry-oefening | FAILED; maximum pogingen gerespecteerd | NOT EXECUTED |
| T33 | WF-10/11 | Koppel Error workflow, automatische lokale webhook | Incident zonder payload of secrets; originele execution FAILED | NOT EXECUTED |
| T34 | Export | Inspecteer JSON en diff | Geen echte credentials, pinned data of onverwachte URLs | NOT EXECUTED |
| T35 | Pariteit | Herhaal contracttests op JavaScript en Python | Gelijkwaardig resultaat; toestand per service gescheiden | NOT EXECUTED |
| T36 | Herstart | Herstart één labservice | Fixture-state en proposals gereset; n8n-volume blijft behouden | NOT EXECUTED |
| L01 | WF-L01 | Start live-profiel, configureer API en indexeer vaste corpus | Geïsoleerde collectie, werkelijk aantal documenten/chunks | NOT EXECUTED |
| L02 | WF-L01 | Herhaal ongewijzigd corpus | Stabiele point-IDs; geen duplicaten voor dezelfde payload | NOT EXECUTED |
| L03 | WF-L02 | Bekende en onbekende vraag; bronvalidatie | Live-RAG, semantisch en inhoudelijk afzonderlijk beoordeeld | NOT EXECUTED |
| L04 | WF-L03 | Echte SDK-sessie: bekende en verboden tool | Protocolcall en gecontroleerde weigering; mode live-mcp-stdio-fixture | NOT EXECUTED |
| L05 | WF-L04 | Zoekvraag + expliciet document 02; ongeldige toolplanfixture | Max twee modelcalls en één read-only toolcall; geen onbevoegde actie | NOT EXECUTED |
| L06 | WF-13 | Openbare GitHub-lijst ophalen | Read-only GET, PR uitgefilterd, geen productmutatie | NOT EXECUTED |
| L07 | Native agent verdieping | Goedgekeurde Chat Model + begrensde tool | Toegestane call en negatieve test; geen onbeperkte toolset | NOT EXECUTED |
| L08 | Live-configuratie | Verkeerde collectie, index niet ready, ontbrekende SDK/API | Gecontroleerde stop; niet stilzwijgend overschakelen naar fixture | NOT EXECUTED |
