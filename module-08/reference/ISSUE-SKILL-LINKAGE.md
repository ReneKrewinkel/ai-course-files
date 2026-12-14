# Skill-to-issue linkage — v0.8

Read-only linkage from the unmodified M07 matrix to DRAFT artefacts. Each direct Skill and its dependency closure are included. S05/S06 are conditional; no issue is marked ready or approved.

| Issue | Draft Skills including dependencies | Conditional language skills | Prerequisites | Open decisions |
|---|---|---|---|---|
| ISS-001 — Beoordeel HLD en ADR-baseline | S01, S02, S03, S04, S13, S14, S15, S21 | — | — | — |
| ISS-002 — Leg identity provider en claims vast | S01, S02, S03, S04, S08, S21 | — | ISS-001 | Q-001 |
| ISS-003 — Leg gegevensbeleid en AI-profiel vast | S01, S02, S03, S04, S08, S12, S15, S21 | — | ISS-001 | Q-002 |
| ISS-004 — Besluit retentie en fysieke cleanup | S01, S02, S03, S04, S09, S10, S11, S21 | — | ISS-001 | Q-003 |
| ISS-005 — Specificeer API-detailcontracten | S01, S02, S03, S04, S07, S13, S14, S21 | — | ISS-001 | Q-007 |
| ISS-006 — Ontwerp leases, CAS en scopecoördinatie | S01, S02, S03, S04, S08, S09, S10, S11, S13, S14, S15, S21 | — | ISS-001, ISS-003 | Q-008 |
| ISS-007 — Stel benchmarkcondities en uitvoeringslimieten vast | S01, S02, S03, S04, S07, S13, S14, S15, S17, S21 | — | ISS-001, ISS-003 | Q-004, Q-005 |
| ISS-008 — Definieer gedeelde vraag- en foutcontracten | S01, S02, S03, S04, S07, S20 | S05, S06 | ISS-005, ISS-007 | — |
| ISS-009 — Configureer veilige provider- en applicatieconfiguratie | S01, S02, S03, S04, S16, S20 | S05, S06 | ISS-001, ISS-003, ISS-007 | — |
| ISS-010 — Implementeer correlatie-ID en foutmapping | S01, S02, S03, S04, S07, S16, S20 | S05, S06 | ISS-008, ISS-009 | — |
| ISS-011 — Verifieer identiteit via adapter | S01, S02, S03, S04, S08, S20 | S05, S06 | ISS-002, ISS-008, ISS-010 | — |
| ISS-012 — Controleer permissions en gegevensbeleid | S01, S02, S03, S04, S08, S20 | S05, S06 | ISS-003, ISS-011 | — |
| ISS-013 — Bouw minimale auditregistratie | S01, S02, S03, S04, S16, S20 | S05, S06 | ISS-009, ISS-010 | — |
| ISS-014 — Definieer metadata schema en transactie-API | S01, S02, S03, S04, S10, S11, S20 | S05, S06 | ISS-005, ISS-006, ISS-009 | — |
| ISS-015 — Sla immutable documentversies veilig op | S01, S02, S03, S04, S09, S10, S20 | S05, S06 | ISS-005, ISS-009, ISS-014 | — |
| ISS-016 — Implementeer duurzame jobregistratie en claim | S01, S02, S03, S04, S09, S10, S11, S20 | S05, S06 | ISS-006, ISS-014 | — |
| ISS-017 — Bouw Document Manager voor toevoegen | S01, S02, S03, S04, S09, S10, S11, S20 | S05, S06 | ISS-012, ISS-013, ISS-014, ISS-015, ISS-016 | — |
| ISS-018 — Bouw Document Manager voor wijzigen | S01, S02, S03, S04, S09, S10, S11, S20 | S05, S06 | ISS-017 | — |
| ISS-019 — Deactiveer document en registreer delete-job | S01, S02, S03, S04, S09, S10, S11, S20 | S05, S06 | ISS-004, ISS-006, ISS-017 | — |
| ISS-020 — Implementeer metadata-overzicht en detail | S01, S02, S03, S04, S09, S10, S11, S20 | S05, S06 | ISS-005, ISS-012, ISS-014 | — |
| ISS-021 — Bepaal toegestane actieve scope | S01, S02, S03, S04, S08, S10, S11, S20 | S05, S06 | ISS-006, ISS-012, ISS-014, ISS-019 | — |
| ISS-022 — Implementeer chunkText en contracttests | S01, S02, S03, S04, S12, S20 | S05, S06 | ISS-001 | — |
| ISS-023 — Implementeer embeddingadapter | S01, S02, S03, S04, S12, S20 | S05, S06 | ISS-003, ISS-007, ISS-009, ISS-012 | — |
| ISS-024 — Configureer vectorrepository en stabiele point-ID | S01, S02, S03, S04, S13, S20 | S05, S06 | ISS-003, ISS-007, ISS-009, ISS-014 | — |
| ISS-025 — Implementeer scoped vectorquery | S01, S02, S03, S04, S13, S20 | S05, S06 | ISS-021, ISS-024 | — |
| ISS-026 — Registreer staging-generaties | S01, S02, S03, S04, S09, S10, S11, S20 | S05, S06 | ISS-014, ISS-016, ISS-024 | — |
| ISS-027 — Verifieer generatie vóór activatie | S01, S02, S03, S04, S09, S11, S13, S20 | S05, S06 | ISS-024, ISS-026 | — |
| ISS-028 — Activeer verified generatie met CAS | S01, S02, S03, S04, S09, S10, S11, S20 | S05, S06 | ISS-006, ISS-016, ISS-021, ISS-027 | — |
| ISS-029 — Bouw ingestion worker | S01, S02, S03, S04, S09, S10, S11, S12, S20 | S05, S06 | ISS-015, ISS-016, ISS-022, ISS-023, ISS-026, ISS-027, ISS-028, ISS-013 | — |
| ISS-030 — Registreer reindex-job voor bestaande versie | S01, S02, S03, S04, S07, S09, S11, S20 | S05, S06 | ISS-018, ISS-021, ISS-029 | — |
| ISS-031 — Ruim retired en ingetrokken gegevens op | S01, S02, S03, S04, S09, S10, S11, S13, S20 | S05, S06 | ISS-004, ISS-019, ISS-024, ISS-028 | — |
| ISS-032 — Maak jobstatus raadpleegbaar | S01, S02, S03, S04, S07, S09, S10, S11, S20 | S05, S06 | ISS-005, ISS-012, ISS-016, ISS-029 | — |
| ISS-033 — Implementeer documentbeheer- en healthroutes | S01, S02, S03, S04, S07, S20 | S05, S06 | ISS-005, ISS-007, ISS-010, ISS-012, ISS-017, ISS-018, ISS-019, ISS-020, ISS-030, ISS-031, ISS-032 | — |
| ISS-034 — Bouw retrievalservice met postfilter | S01, S02, S03, S04, S13, S14, S17, S20 | S05, S06 | ISS-021, ISS-023, ISS-025 | — |
| ISS-035 — Maak begrensde context en bronmapping | S01, S02, S03, S04, S13, S14, S15, S20 | S05, S06 | ISS-007 | — |
| ISS-036 — Implementeer generationadapter | S01, S02, S03, S04, S15, S16, S20 | S05, S06 | ISS-003, ISS-007, ISS-009, ISS-012, ISS-035 | — |
| ISS-037 — Valideer kandidaatantwoord en bron-ID’s | S01, S02, S03, S04, S15, S20 | S05, S06 | ISS-035 | — |
| ISS-038 — Resolveer publieke bronnen en broninhoud | S01, S02, S03, S04, S07, S13, S14, S20 | S05, S06 | ISS-005, ISS-012, ISS-015, ISS-021, ISS-035, ISS-037 | — |
| ISS-039 — Orchestreer vraag, antwoord en scopechecks | S01, S02, S03, S04, S11, S13, S14, S15, S20 | S05, S06 | ISS-006, ISS-012, ISS-013, ISS-021, ISS-034, ISS-035, ISS-036, ISS-037, ISS-038 | — |
| ISS-040 — Publiceer vragen- en bronroutes | S01, S02, S03, S04, S07, S20 | S05, S06 | ISS-008, ISS-010, ISS-011, ISS-012, ISS-038, ISS-039 | — |
| ISS-041 — Maak herstelprocedure voor consistente opslag | S01, S02, S03, S04, S09, S10, S11, S13, S20 | S05, S06 | ISS-004, ISS-006, ISS-014, ISS-019, ISS-029, ISS-031 | — |
| ISS-042 — Realiseer retrieval- en generatie-evaluatie | S01, S02, S03, S04, S13, S14, S15, S17, S20 | S05, S06 | ISS-007, ISS-034, ISS-037, ISS-039 | — |
| ISS-043 — Bouw benchmark harness voor capaciteit en latency | S01, S02, S03, S04, S13, S14, S15, S17, S20 | S05, S06 | ISS-007, ISS-024, ISS-029, ISS-039, ISS-042 | — |
| ISS-044 — Controleer architectuur, contractpariteit en testkwaliteit | S01, S02, S03, S04, S07, S13, S14, S15, S21, S20 | S05, S06 | ISS-033, ISS-037, ISS-040, ISS-042 | — |
| ISS-045 — Verifieer API, identiteit en autorisatie | S01, S02, S03, S04, S07, S08, S20 | S05, S06 | ISS-033, ISS-040, ISS-044 | — |
| ISS-046 — Verifieer document lifecycle en capaciteit | S01, S02, S03, S04, S09, S10, S11, S12, S13, S17, S20 | S05, S06 | ISS-029, ISS-030, ISS-031, ISS-032, ISS-033, ISS-043 | — |
| ISS-047 — Verifieer RAG, bronveiligheid en inhoud | S01, S02, S03, S04, S07, S08, S13, S14, S15, S17, S20 | S05, S06 | ISS-038, ISS-039, ISS-040, ISS-042 | — |
| ISS-048 — Verifieer audit, security en operationeel herstel | S01, S02, S03, S04, S10, S11, S16, S20 | S05, S06 | ISS-013, ISS-033, ISS-039, ISS-041 | — |
| ISS-049 — Verifieer architectuur, prestaties en foutafhandeling | S01, S02, S03, S04, S13, S14, S15, S17, S20 | S05, S06 | ISS-041, ISS-042, ISS-043, ISS-044 | — |
| ISS-050 — Beoordeel integrale acceptatiebaseline | S01, S02, S03, S04, S13, S14, S15, S17, S21, S20 | S05, S06 | ISS-045, ISS-046, ISS-047, ISS-048, ISS-049 | — |
