# Knowledge Assistant — development backlog

Ontwerpstatus: **PROPOSED**. Alle issue-ID’s zijn cursus-ID’s, geen echte GitHub-issuenummers. Designbesluiten moeten door bevoegde personen worden beoordeeld; dit pakket maakt geen issues aan. Story points zijn relatieve oefeninschattingen, geen uren.

| Issue | Type | Titel | Afhankelijk van | Punten |
| --- | --- | --- | --- | --- |
| [ISS-001](issues/ISS-001.md) | design | Beoordeel HLD en ADR-baseline | — | 3 |
| [ISS-002](issues/ISS-002.md) | design | Leg identity provider en claims vast | ISS-001 | 2 |
| [ISS-003](issues/ISS-003.md) | design | Leg gegevensbeleid en AI-profiel vast | ISS-001 | 3 |
| [ISS-004](issues/ISS-004.md) | design | Besluit retentie en fysieke cleanup | ISS-001 | 2 |
| [ISS-005](issues/ISS-005.md) | design | Specificeer API-detailcontracten | ISS-001 | 3 |
| [ISS-006](issues/ISS-006.md) | design | Ontwerp leases, CAS en scopecoördinatie | ISS-001, ISS-003 | 5 |
| [ISS-007](issues/ISS-007.md) | design | Stel benchmarkcondities en uitvoeringslimieten vast | ISS-001, ISS-003 | 3 |
| [ISS-008](issues/ISS-008.md) | implementation | Definieer gedeelde vraag- en foutcontracten | ISS-005, ISS-007 | 2 |
| [ISS-009](issues/ISS-009.md) | implementation | Configureer veilige provider- en applicatieconfiguratie | ISS-001, ISS-003, ISS-007 | 2 |
| [ISS-010](issues/ISS-010.md) | implementation | Implementeer correlatie-ID en foutmapping | ISS-008, ISS-009 | 2 |
| [ISS-011](issues/ISS-011.md) | implementation | Verifieer identiteit via adapter | ISS-002, ISS-008, ISS-010 | 3 |
| [ISS-012](issues/ISS-012.md) | implementation | Controleer permissions en gegevensbeleid | ISS-003, ISS-011 | 3 |
| [ISS-013](issues/ISS-013.md) | implementation | Bouw minimale auditregistratie | ISS-009, ISS-010 | 3 |
| [ISS-014](issues/ISS-014.md) | implementation | Definieer metadata schema en transactie-API | ISS-005, ISS-006, ISS-009 | 5 |
| [ISS-015](issues/ISS-015.md) | implementation | Sla immutable documentversies veilig op | ISS-005, ISS-009, ISS-014 | 3 |
| [ISS-016](issues/ISS-016.md) | implementation | Implementeer duurzame jobregistratie en claim | ISS-006, ISS-014 | 3 |
| [ISS-017](issues/ISS-017.md) | implementation | Bouw Document Manager voor toevoegen | ISS-012, ISS-013, ISS-014, ISS-015, ISS-016 | 3 |
| [ISS-018](issues/ISS-018.md) | implementation | Bouw Document Manager voor wijzigen | ISS-017 | 3 |
| [ISS-019](issues/ISS-019.md) | implementation | Deactiveer document en registreer delete-job | ISS-004, ISS-006, ISS-017 | 3 |
| [ISS-020](issues/ISS-020.md) | implementation | Implementeer metadata-overzicht en detail | ISS-005, ISS-012, ISS-014 | 2 |
| [ISS-021](issues/ISS-021.md) | implementation | Bepaal toegestane actieve scope | ISS-006, ISS-012, ISS-014, ISS-019 | 3 |
| [ISS-022](issues/ISS-022.md) | implementation | Implementeer chunkText en contracttests | ISS-001 | 2 |
| [ISS-023](issues/ISS-023.md) | implementation | Implementeer embeddingadapter | ISS-003, ISS-007, ISS-009, ISS-012 | 3 |
| [ISS-024](issues/ISS-024.md) | implementation | Configureer vectorrepository en stabiele point-ID | ISS-003, ISS-007, ISS-009, ISS-014 | 3 |
| [ISS-025](issues/ISS-025.md) | implementation | Implementeer scoped vectorquery | ISS-021, ISS-024 | 2 |
| [ISS-026](issues/ISS-026.md) | implementation | Registreer staging-generaties | ISS-014, ISS-016, ISS-024 | 2 |
| [ISS-027](issues/ISS-027.md) | implementation | Verifieer generatie vóór activatie | ISS-024, ISS-026 | 3 |
| [ISS-028](issues/ISS-028.md) | implementation | Activeer verified generatie met CAS | ISS-006, ISS-016, ISS-021, ISS-027 | 5 |
| [ISS-029](issues/ISS-029.md) | implementation | Bouw ingestion worker | ISS-015, ISS-016, ISS-022, ISS-023, ISS-026, ISS-027, ISS-028, ISS-013 | 5 |
| [ISS-030](issues/ISS-030.md) | implementation | Registreer reindex-job voor bestaande versie | ISS-018, ISS-021, ISS-029 | 3 |
| [ISS-031](issues/ISS-031.md) | implementation | Ruim retired en ingetrokken gegevens op | ISS-004, ISS-019, ISS-024, ISS-028 | 3 |
| [ISS-032](issues/ISS-032.md) | implementation | Maak jobstatus raadpleegbaar | ISS-005, ISS-012, ISS-016, ISS-029 | 2 |
| [ISS-033](issues/ISS-033.md) | implementation | Implementeer documentbeheer- en healthroutes | ISS-005, ISS-007, ISS-010, ISS-012, ISS-017, ISS-018, ISS-019, ISS-020, ISS-030, ISS-031, ISS-032 | 5 |
| [ISS-034](issues/ISS-034.md) | implementation | Bouw retrievalservice met postfilter | ISS-021, ISS-023, ISS-025 | 3 |
| [ISS-035](issues/ISS-035.md) | implementation | Maak begrensde context en bronmapping | ISS-007 | 3 |
| [ISS-036](issues/ISS-036.md) | implementation | Implementeer generationadapter | ISS-003, ISS-007, ISS-009, ISS-012, ISS-035 | 3 |
| [ISS-037](issues/ISS-037.md) | implementation | Valideer kandidaatantwoord en bron-ID’s | ISS-035 | 2 |
| [ISS-038](issues/ISS-038.md) | implementation | Resolveer publieke bronnen en broninhoud | ISS-005, ISS-012, ISS-015, ISS-021, ISS-035, ISS-037 | 3 |
| [ISS-039](issues/ISS-039.md) | implementation | Orchestreer vraag, antwoord en scopechecks | ISS-006, ISS-012, ISS-013, ISS-021, ISS-034, ISS-035, ISS-036, ISS-037, ISS-038 | 5 |
| [ISS-040](issues/ISS-040.md) | implementation | Publiceer vragen- en bronroutes | ISS-008, ISS-010, ISS-011, ISS-012, ISS-038, ISS-039 | 3 |
| [ISS-041](issues/ISS-041.md) | implementation | Maak herstelprocedure voor consistente opslag | ISS-004, ISS-006, ISS-014, ISS-019, ISS-029, ISS-031 | 3 |
| [ISS-042](issues/ISS-042.md) | implementation | Realiseer retrieval- en generatie-evaluatie | ISS-007, ISS-034, ISS-037, ISS-039 | 3 |
| [ISS-043](issues/ISS-043.md) | implementation | Bouw benchmark harness voor capaciteit en latency | ISS-007, ISS-024, ISS-029, ISS-039, ISS-042 | 3 |
| [ISS-044](issues/ISS-044.md) | implementation | Controleer architectuur, contractpariteit en testkwaliteit | ISS-033, ISS-037, ISS-040, ISS-042 | 3 |
| [ISS-045](issues/ISS-045.md) | verification | Verifieer API, identiteit en autorisatie | ISS-033, ISS-040, ISS-044 | 3 |
| [ISS-046](issues/ISS-046.md) | verification | Verifieer document lifecycle en capaciteit | ISS-029, ISS-030, ISS-031, ISS-032, ISS-033, ISS-043 | 3 |
| [ISS-047](issues/ISS-047.md) | verification | Verifieer RAG, bronveiligheid en inhoud | ISS-038, ISS-039, ISS-040, ISS-042 | 5 |
| [ISS-048](issues/ISS-048.md) | verification | Verifieer audit, security en operationeel herstel | ISS-013, ISS-033, ISS-039, ISS-041 | 3 |
| [ISS-049](issues/ISS-049.md) | verification | Verifieer architectuur, prestaties en foutafhandeling | ISS-041, ISS-042, ISS-043, ISS-044 | 3 |
| [ISS-050](issues/ISS-050.md) | verification | Beoordeel integrale acceptatiebaseline | ISS-045, ISS-046, ISS-047, ISS-048, ISS-049 | 2 |
