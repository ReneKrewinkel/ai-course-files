# Test Strategy — PROPOSED

Unit: pure chunker, requestregels, bronmapping, statusovergangen en scope-selectie. Integration: files/SQLite/Qdrant/provideradapter; gebruik fake provider voor deterministische foutscenario’s. Contract: dezelfde black-box HTTP fixtures voor JS en Python. E2E: toevoegen, indexeren, vragen stellen, wijzigen, herindexeren en verwijderen. Security: negatieve toegangstests, prompt-injectionvarianten, geheimen, logging, rate limiting en scopewijziging tijdens generatie. Recovery: onvolledige writes, worker-crash, dubbele job, stale revision, delete-fout en back-up restore. Performance: nearest-rank p95 bij 10.000 actieve chunks, vijf gelijktijdige gebruikers, minimaal 100 representatieve pogingen, afgesproken hardware, model, timeouts en netwerk. Rapporteer ook foutpercentage en maximale latency. RAG: vaste representatieve dataset, Hit Rate@3 ≥85%, insufficient-context ≥95%, menselijke groundedness en correctheid apart. De kleine PoC-dataset uit module 2 is oefendata, geen voldoende productiebenchmark.

## Acceptance gates

- Alle verplichte tests geslaagd; 100% baseline-eisen gekoppeld aan geplande tests én bij release aan bewijs.
- Geen bekende kritieke security-issues, ongeautoriseerde disclosures of onbekende bron-ID’s in acceptatietests.
- Performance- en RAG-targets eerst goedkeuren onder expliciete testcondities; niet claimen vóór uitvoering.
- Geen productieacceptatie zolang blokkerende open vragen onbeantwoord zijn.

Zie test-cases.json voor 42 geplande scenario’s. Alle statusvelden zijn NOT_EXECUTED. Testdata, fixtureversies, uitvoeringsstappen, werkelijke uitkomsten en bewijs worden per implementatie ingevuld in modules 4 en 11–14. De unit tests in dit pakket valideren alleen de onderwijsvoorbeelden, niet de toekomstige v1.0-applicatie.
