# Application Structure Analysis — referentie

Status: PROPOSED. Dit document verbindt de basisactiviteiten met primaire entiteiten en functiecontracten. De volledige call-relaties staan in [FUNCTION-CATALOG](FUNCTION-CATALOG.md); de diagrammen zijn opgesplitst per entiteit. ASA wordt in dit pakket gebruikt als analysetussenstap tussen basisflow en ASD. De exacte kolommen en ID's zijn cursusconventies, geen letterlijke externe standaard.

## BF-01 — DF-004 vraag beantwoorden

| Activiteit | Primaire entiteit | Functie(s) | Belangrijkste informatieoverdracht | Requirement |
|---|---|---|---|---|
| Request ontvangen | Question | FN-QST-02 | Requestbody + request-ID | FR-001, FR-015 |
| Identiteit verifiëren | Principal | FN-PRN-01, FN-PRN-04 | Credentials → verified principal | FR-016, SEC-001 |
| Toegang / policy bepalen | Principal | FN-PRN-02, FN-PRN-03 | Principal + permission/policy → allow/deny | SEC-002, SEC-007 |
| Vraag valideren | Question | FN-QST-03 | Parsed JSON → vraag of fout | FR-002 |
| Actieve scope bepalen | Document | FN-DOC-08 | Principal → scope snapshot | FR-008, SEC-003 |
| Relevante hits ophalen | Question | FN-QST-04 | Vraag + scope → geverifieerde hits; delegateer Chunk | FR-007, FR-008 |
| Context en S-ID's maken | SourceReference | FN-SRC-02 | Hits + budget → ContextBundle | FR-009, SEC-004 |
| Kandidaat genereren | Answer | FN-ANS-02 | Vraag + goedgekeurde context → kandidaat | FR-010 |
| Kandidaat valideren | Answer | FN-ANS-03 | Kandidaat + S-ID mapping → geldig resultaat | FR-013 |
| Ontbrekende context melden | Answer | FN-ANS-04 | Werkelijk geen bruikbare context → status | FR-012 |
| Bronnen oplossen | SourceReference | FN-SRC-03 | S-ID's + actuele scope → bronrecords | FR-011 |
| Coördinatie | Question | FN-QST-05 | Geverifieerde requestcontext → resultaat; egress/publicatiecheck | NFR-007, NFR-009, SEC-003, SEC-006 |
| Presentatie | Answer | FN-ANS-01 | Intern antwoord → extern responsecontract | FR-001, FR-015 |
| Gebeurtenis registreren | AuditEvent | FN-AUD-01, FN-AUD-02 | Request-ID, actor, actie, uitkomst, tijd | FR-017, SEC-009 |

## BF-02 — DF-001 document toevoegen en indexeren

| Activiteit | Primaire entiteit | Functie(s) | Informatieoverdracht | Requirement |
|---|---|---|---|---|
| Beheeropdracht coördineren | Document | FN-DOC-02 | Request → geautoriseerde mutatie | FR-003, FR-016 |
| Immutable versie voorbereiden | DocumentVersion | FN-VER-01, FN-VER-03 | Inhoud → durable version descriptor | FR-003 |
| Document/job registreren | Document | FN-DOC-04, FN-DOC-11 | Transactievoorstel → document + job-ID | FR-003 |
| Job registreren/claimen | IndexJob | FN-JOB-04, FN-JOB-07, FN-JOB-09 | Job intent → queued/geclaimde toestand | FR-018, NFR-012 |
| Indexverwerking coördineren | IndexJob | FN-JOB-05 | Geclaimde job → status / result | FR-003, NFR-009 |
| Versie lezen | DocumentVersion | FN-VER-06 | Job + versie → gecontroleerde inhoud | FR-003, SEC-007 |
| Staging-generatie registreren | IndexGeneration | FN-GEN-01 | Version + profiel → generation-ID | FR-014, NFR-012 |
| Tekst verdelen | Chunk | FN-CHK-01 | Tekst + chunkconfig → geordende chunks | FR-006 |
| Embedding maken | Chunk | FN-CHK-02 | Goedgekeurde tekst + profiel → vector | FR-007, SEC-007 |
| Stabiele points bewaren | Chunk | FN-CHK-03, FN-CHK-08 | Chunks/vectoren + generation-ID → bevestigde points | NFR-003, NFR-012 |
| Manifest verifiëren | IndexGeneration | FN-GEN-02 | Verwacht manifest + pointinspectie → verified | FR-004, FR-014 |
| Activeren | IndexGeneration | FN-GEN-03 | Verified + claim + revision → atomisch resultaat | FR-004, FR-014, SEC-003 |
| Jobstatus presenteren | IndexJob | FN-JOB-01, FN-JOB-02, FN-JOB-06, FN-JOB-08 | Status → veilig publiek resultaat | FR-018 |

## BF-03 — DF-002 update en reindex

| Activiteit | Entiteit | Functie(s) | Informatieoverdracht | Requirement |
|---|---|---|---|---|
| Nieuwe inhoud registreren | Document | FN-DOC-05 | Nieuwe inhoud + revision → nieuwe versie/job | FR-004 |
| Herindex aanvragen | IndexJob | FN-JOB-03, FN-JOB-04 | Bestaande versie + revision → nieuwe job/generatie | FR-014 |
| Nieuwe generatie verwerken | IndexJob | FN-JOB-05 | Job → staging/verified/failed | FR-004, FR-014 |
| Actieve pointer omschakelen | IndexGeneration | FN-GEN-03 | Verified descriptor + claim → transactie | NFR-012 |
| Afgeleide oude points opruimen | IndexGeneration | FN-GEN-04 | Retired generation → cleanup-intent | FR-014, NFR-013 |

## BF-04 — DF-003 verwijderen

| Activiteit | Entiteit | Functie(s) | Informatieoverdracht | Requirement |
|---|---|---|---|---|
| Delete-opdracht coördineren | Document | FN-DOC-02 | Geautoriseerde request + revision → mutatie | FR-005, SEC-002 |
| Logisch deactiveren | Document | FN-DOC-06, FN-DOC-11 | Tombstone + delete-job → duurzame commit | FR-005, SEC-003 |
| Cleanup coördineren | IndexJob | FN-JOB-05 | Geclaimde job → cleanupresultaat | FR-005 |
| Generatiegegevens verwijderen | IndexGeneration | FN-GEN-04 | Toegestane cleanup-intent → Chunk delegatie | FR-005, SEC-003 |
| Bestanden opruimen | DocumentVersion | FN-VER-07, FN-VER-05 | Retentie-goedgekeurde selectie → resultaat | FR-005, NFR-013 |
| Audit en status registreren | AuditEvent / IndexJob | FN-AUD-01, FN-JOB-09 | Resultaat → gecontroleerde status en minimale audit | FR-017, FR-018 |

## Overige beheer-/bronflows

| Activiteit | Entiteit | Functie(s) | Informatieoverdracht |
|---|---|---|---|
| Metadata-overzicht/detail | Document | FN-DOC-01, FN-DOC-03, FN-DOC-07 | Toegestane metadata → publiek resultaat |
| Directe bronopvraging | SourceReference | FN-SRC-01 | Principal + version-ID → delegateer DocumentVersion |
| Geautoriseerde versie-inhoud lezen | DocumentVersion | FN-VER-02 | Actuele toegang → immutable bron of veilige fout |
| Operationele audit | AuditEvent | FN-AUD-01, FN-AUD-02 | Minimale eventdata → beschermde opslag |

Niet iedere helper uit de functiecatalogus is als afzonderlijke hoofdactiviteit opgenomen. Helpers zoals `getMappedReference`, transactiecoördinatie en pointinspectie zijn gedelegeerde functies binnen bovenstaande verantwoordelijkheden. De ASA is geen uitvoeringsvolgorde van individuele functieaanroepen. De PSD geeft die interne logica aan.
