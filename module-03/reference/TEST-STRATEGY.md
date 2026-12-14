# Test Strategy — Proposed

Unit: chunker, input validation, statusovergangen en permissions. Integration: documentopslag, SQLite, Qdrant en provideradapter. Contract: alle HTTP request- en responseschema’s. E2E: document toevoegen, indexeren, vragen stellen, wijzigen en verwijderen. Security: 401/403, documentfilters, prompt injection, geheimen en logminimalisatie. Recovery: mislukte update behoudt oude versie; mislukte delete blijft ontoegankelijk. Performance: meet p95 bij 10.000 chunks en vijf gelijktijdige gebruikers; hardware en netwerk eerst goedkeuren. RAG: vaste representatieve dataset, Hit Rate@3 ≥85%, ontbrekende kennis ≥95%; menselijke groundedness-beoordeling. Geen norm is al gemeten.

## Voorbeeld TC-012

Preconditie: NovaTech-documenten zijn geïndexeerd; geen vliegticketprijzen aanwezig. Input: Wat kost een vliegticket naar Japan? Procedure: stel vraag, inspecteer response en bronnen. Verwacht: insufficient_context, geen prijs, lege bronlijst. Status: NOT_EXECUTED. Evidence: nog geen.

De overige testdoelen staan in test-cases.json. Werk ze vóór implementatie uit tot concrete scenario’s met precondities, stappen en verwachte uitkomst.
