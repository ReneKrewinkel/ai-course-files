# ERD — informatieontwerp

Status PROPOSED. Dit is een nadere uitwerking van het conceptuele datamodel in module 03, niet een migratiescript. Zie [HLD](../baseline/reference/HLD.md). ERD toont logische informatie en relaties; niet ieder object wordt een SQL-tabel.

![Persistent ERD](../svg/06-erd-persistent.svg)

![Request-scoped ERD](../svg/07-erd-request.svg)

| Entiteit | Sleutel | Verantwoordelijkheid | Opslag |
|---|---|---|---|
| Document | documentId | title, accessClass, lifecycle, revision, tombstone, actieve versie/generatie | SQLite |
| DocumentVersion | documentId + version | immutable broninhoud, filename, checksum, createdAt, server storageKey | SQLite metadata en filesystem |
| IndexGeneration | generationId | documentId/version, profileId, expectedChunkCount, status | SQLite |
| Chunk | generationId + ordinal | pointId, vector, tekst, document/versie/profiel | Qdrant (afgeleid) |
| IndexJob | jobId | document, targetVersion/generation optioneel, type, status, expectedRevision, claim/lease en foutcode | SQLite |
| Principal | subject | verified role uit IdP | Requestgeheugen / externe IdP |
| Question | requestId | tekst en geautoriseerde context | Requestgeheugen |
| Answer | requestId | status en gevalideerd antwoord | Requestgeheugen |
| SourceReference | requestId + S-ID | documentversie, generatie, ordinal en tijdelijke mapping | Requestgeheugen |
| AuditEvent | event-identiteit (nog vaststellen) | request-ID, actor indien beschikbaar, actie, uitkomst en tijd | Beschermde logopslag, ontwerpuitbreiding |

De HLD noemt Question/Answer samen als tijdelijke verwerking; voor het ASD worden twee logische verantwoordelijkheden onderscheiden. `AuditEvent` is een logische ontwerpentiteit voor CMP-016 en geen verplichting om extra SQLite-tabellen aan te maken. De vier persistente metadata-entiteiten plus de vectorindex behouden hun eigenaarschap. Extra categorie- en tagtabellen zijn normalisatieoefeningen; beslis vóór implementatie of categorieën zelfstandig worden beheerd of slechts strings zijn.

## Relaties en kardinaliteit

- Document heeft 1..n geregistreerde immutable versies. Nieuwe documentregistratie en eerste versie zijn samen duurzaam vóór 202. Het exacte fysieke behoud van tombstones/historie hangt af van retentiebeleid.
- DocumentVersion heeft 0..n indexgeneraties. Reindex verandert de inhoudsversie niet. Een incomplete generatie kan nul chunks hebben. Alleen een geverifieerde, volledig opgebouwde generatie mag actief worden.
- Een document heeft 0..1 actieve generatie; deze verwijst naar de actieve versie van datzelfde document. De cardinaliteit alleen dwingt deze samengestelde invariant niet af.
- IndexJob hoort bij één Document. Add/update/reindex heeft een doelversie en doelgeneratie volgens het jobtype; delete mag geen nieuwe doelgeneratie vereisen. Een doc kan meerdere historische jobs hebben maar conflicterende actieve jobs zijn in de pilot begrensd.
- Een Qdrant point is één afgeleid Chunk record met stabiele point-ID. Een relationele FK bestaat niet tussen SQLite en Qdrant: de applicatie en verificatieprocedures bewaken consistentie.
- Eén request heeft één verified principal, een Question, eventueel één Answer en nul of meerdere SourceReferences. Een antwoord kan alleen een subset van de intern gemapte bronnen citeren. Bij `insufficient_context` zijn publieke sources leeg. Requestgeheugen is tijdelijk.

## Constraints en ontwerpvragen

| Regel | Waar afdwingen? | Waarom |
|---|---|---|
| Unieke `(documentId,version)` | SQLite PK | Versie-inhoud blijft onderscheidbaar |
| Generation behoort tot bekende versie | SQLite FK (samengesteld) | Geen verweesde metadata |
| Active pointer klopt met doc/version | Transactie en relationele constraints | Geen stale of vreemde versie activeren |
| Ordinal uniek binnen generatie | Stabiele point-ID en verificatie | Geen onbedoelde dubbele points |
| Revision-monotoniciteit | SQLite CAS | Oude update/worker kan niet overschrijven |
| Job lease/claim | Transactionele voorwaarden | Verlopen worker kan niet activeren |
| Retentie en klasse | Policy, eigenaar, review | Opslag alleen is geen autorisatie |
| Immutable file | Server-key, checksum en storagecontract | Geen clientpad of stille overschrijving |
| Tombstone | Scopecheck en durable metadata | Cleanupfout opent toegang niet |

Zie [concurrency design](CONCURRENCY-DESIGN.md) voor de nog te beoordelen coördinatie. De ontwerpbeslissingen zijn geen bewezen DB-constraints.
