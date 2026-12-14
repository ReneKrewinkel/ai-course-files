# Concurrentie, leases en scope — ontwerpvoorstel voor Q-008

Status: PROPOSED / NOT_REVIEWED. Dit document maakt de ontwerpvragen uit module 03 toetsbaar; het bewijst geen lineair consistente autorisatie, transactionele veiligheid of uitgevoerde recovery. Besluit: ISS-006, met security- en architectreview. Geen productie zonder dit besluit en de echte concurrencytests.

## 1. Invarianten

1. Een document heeft maximaal één actieve generatie. `activeVersion` en `activeGenerationId` zijn beide null of verwijzen naar dezelfde documentversie.
2. Een staging- of gedeeltelijk opgeslagen generatie komt niet in retrieval. Een verified-status vereist bevestigde points, juiste ordinals, juiste documentversie en correct embeddingprofiel.
3. Een immutable bestand wordt nooit vervangen door een update. De nieuwe inhoud krijgt een nieuwe versie.
4. Logische verwijdering commit duurzaam vóór cleanup. Cleanupfout kan toegang niet herstellen.
5. De job die activeert is de huidige geclaimde job. Een oude worker, verlopen lease of afwijkende revision krijgt geen recht om de pointer te wijzigen.
6. Scope wordt server-side vastgesteld en omvat document-ID, versie en generatie-ID. Een passende Qdrant-score of payload is geen toegangsrecht.
7. Geen commit tussen SQLite, bestandssysteem en Qdrant alsof dit één database is. Uitgestelde cleanup en reconcile/herstel zijn expliciete onderdelen van het ontwerp.

## 2. Staging en stabiele IDs

De queued job bevat een target document/versie, expectedRevision en een stabiele generation-ID voor dezelfde intentie. Een worker claimt via een SQLite-transactie: status/lease, worker-ID en nieuw claim-token. Het token wordt niet aan de eindgebruiker getoond. Gebruik een authoritative server clock met gedocumenteerde lease-eenheden. Een verlopen lease is geen garantie dat de oude worker gestopt is; daarom moet iedere mutatie van jobstatus en pointer het actuele claim-token controleren.

Voor het gekozen pilotontwerp mogen generatiepoints in Qdrant alleen via een begrensde worker worden aangemaakt. Point-ID's volgen de stabiele combinatie generation-ID + ordinal. De retry gebruikt dezelfde generation-ID en hetzelfde embeddingprofiel en herberekent dezelfde chunkvolgorde. Als een oude worker mogelijk nog writes uitvoert, moet vóór activatie zijn afgewikkeld hoe de generatiedata worden gefenced. Alleen stabiele point-ID's zijn geen bewijs: embeddings kunnen variëren, en een late write kan een point overschrijven. **Open ontwerpbesluit:** serializeer writers per generatie binnen de single-process pilot, laat de worker aantoonbaar stoppen voordat een leaseovername schrijft, of kies een nieuwe isolated attempt-generation die nooit door de oude worker kan worden geactiveerd. Laat security/architect de keuze bevestigen en test crashes. Bij twijfel geen activatie.

## 3. Activatiecontract

De pure voorbeeldfunctie `canActivateGeneration()` in les 4.8 test enkele noodzakelijke predicaten op een snapshot. Zij schrijft niets en is niet voldoende voor een commit. De echte activatie moet dezelfde predicaten op actuele metadata in één transactie afdwingen:

```text
BEGIN metadata transaction
    Read current document, job and verified generation
    Check matching document/version/generation/profile
    Check tombstone, expected revision, current claim and lease
    Check verified manifest and generation fencing invariant
    Ensure pointer CAS matches expected revision
    Set new active pointer and update revision
    Mark previous generation retired (if present)
    Record new active generation and succeeded job
    Persist mandatory audit intent or approved recovery/outbox marker
    Increment relevant scope revision
COMMIT
```

Dit is ontwerp-pseudocode, geen uitvoerbare SQL. Rollback bij iedere mislukte voorwaarde. Geen aparte commit voor pointer en jobresultaat. Een failed update houdt oude pointer intact. Failed initial ingestion laat geen actieve pointer toe. Audit intent/outbox is een ontwerpoptie, geen gekozen infrastructuurfeature; het moet in het auditcontract worden goedgekeurd.

## 4. Update en delete

| Situatie | Vóór de operatie | Verwacht na fout |
|---|---|---|
| Update v1→v2, staging-write faalt | v1/gen1 actief | v1 blijft actief; v2/job failed of herstelbaar |
| Reindex van v2, nieuwe generatie faalt | v2/gen2 actief | v2/gen2 blijft actief; staging geen retrieval |
| Delete terwijl Qdrant offline is | v2/gen2 actief | tombstone/geen actieve pointer, delete-job duurzaam; cleanup kan failed zijn |
| Verlopen jobclaim probeert te activeren | nieuwe claim/revision bekend | oude worker krijgt conflict; pointer onveranderd |
| Nieuwe inhoud en policyrestrictie | oude klasse mogelijk breder | restrictie niet uitstellen tot embeddings klaar zijn; klassewijziging zonder goedgekeurd beleid blokkeren |

De pilot wijst incompatibele mutaties af met 409. De relationele ERD ondersteunt historie zonder oude punten als automatisch toegankelijk te beschouwen. De keuze voor fysieke retentie blijft Q-003; er wordt geen bewaartermijn uitgevonden.

## 5. Vraagafhandeling en gegevens-egress

Het HLD eist scopecontrole vóór externe verwerking en publicatie. Voorstel voor een single-process pilot: een gedeelde scope-/policy-coördinator met een gedocumenteerde read/write-grens. Gebruik een immutable scope-snapshot met monotone revision. Autorisatie, policy en huidige revision worden gecontroleerd bij het overhandigen van de requestpayload aan de providerclient en bij het vrijgeven van de eindresponse. Mutaties die toegang wijzigen coördineren via dezelfde grens. Het exacte moment waarop de externe client bytes kan verzenden moet aantoonbaar overeenkomen met de securitygrens. Als een adapter async buffers heeft of een tweede proces de metadata kan muteren, bewijst een lokale mutex alleen niets over dat moment.

- Een wijziging vóór de egress-grens moet verzending blokkeren of de aanvraag gecontroleerd stoppen.
- Een wijziging ná geautoriseerde verzending kan eerder verstuurde gegevens niet terughalen; verdere publicatie wordt opnieuw geautoriseerd.
- Bij ontbrekende of onzekere scope geeft de server een veilig conflict/fout, geen ongecontroleerde fallback en geen stale antwoord.
- In scope van deze pilot: één applicatieproces met interne worker. Schaalvergroting naar meerdere processen vereist een nieuwe coördinatiebeslissing.
- Definieer limieten voor lockduur, responsebuffers en externe timeouts; voorkom deadlocks en onbeperkt wachten. Vereiste security- en performance-eigenschappen kunnen met elkaar conflicteren en moeten worden beoordeeld.

Dit is bewust geen productie-implementatie. Voor codegeneratie rond egress en autorisatie moet de review bevestigen dat de gekozen runtime en client de grenzen werkelijk kunnen afdwingen. Doe geen aanname dat twee afzonderlijke controles een race volledig opheffen.

## 6. Herstel en concurrencytests (gepland)

| Scenario | Meetbaar resultaat |
|---|---|
| Twee workers claimen dezelfde job | Eén geldige claim; de andere kan pointer niet wijzigen |
| Crash na immutable file, vóór metadata-commit | Geen actief document; orphan detecteerbaar en veilig te reconciliëren |
| Crash na Qdrant upsert, vóór verified | Staging onzichtbaar; gecontroleerde retry/reconcile |
| Crash na verified, vóór pointer-CAS | Oude pointer intact; hervatting controleert claim/revision opnieuw |
| Late write naar staging na leaseverlies | Geen ongecontroleerde wijziging van actieve generatie; fencingtest |
| Document ingetrokken tussen retrieval en provider handoff | Geen verzending na intrekking volgens goedgekeurde grens |
| Document ingetrokken na handoff, vóór publicatie | Geen stale of onbevoegd antwoord publiceren |
| Qdrant down tijdens cleanup | Tombstone blokkeert retrieval en broninzage; herstelbare status |
| Restore met ontbrekende bestanden of mismatched generatie | Retrieval geblokkeerd totdat integriteit is geverifieerd |

Alle bovenstaande tests: `NOT_EXECUTED`. Zie TC-004, TC-005, TC-008, TC-011, TC-014, TC-NFR-012, TC-NFR-013, TC-SEC-003 en de issues ISS-006, ISS-028, ISS-029, ISS-039, ISS-046–049.
