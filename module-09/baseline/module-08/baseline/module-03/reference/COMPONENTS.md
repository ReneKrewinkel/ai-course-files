# Componentcontracten — PROPOSED

| ID | Component | Input | Output | Dependencies (CMP-…) | Foutgedrag |
| --- | --- | --- | --- | --- | --- |
| CMP-001 | REST API | HTTP-request en geverifieerde requestcontext | HTTP-response volgens contract | 002,003,004,007,015,016,017 | Ongeldige input of auth leidt tot 4xx; geen businesslogica in routes. |
| CMP-002 | Authentication Service | Credentials uit vertrouwde transportlaag | VerifiedPrincipal met subject en gevalideerde rol | Identity provider | 401 bij ongeldig token; nooit rol uit body accepteren. |
| CMP-003 | Authorization Service | Principal, permission, documentklasse en gegevensbeleid | Allow/deny en toegestane scope | 006, goedgekeurd beleid | Deny by default; 403 of afgeschermde 404 volgens API-contract. |
| CMP-004 | Document Manager | Geautoriseerde beheeropdracht, inhoud, metadata | Document/versie en duurzame job-ID | 003,005,006,016 | Geen 202 voordat bestand en job duurzaam zijn; compenseer orphan file. |
| CMP-005 | Document Storage | Servergegenereerde document- en versie-ID, inhoud | Immutable inhoud en checksum | Bestandssysteem | Atomische write waar ondersteund; geen clientpad; detecteer ontbrekende inhoud. |
| CMP-006 | Metadata Repository | Transactie, ID, verwachte revision | Metadata, actieve pointer, jobs, scope revision | SQLite | CAS mismatch of transaction failure; geen gedeeltelijke metadata-commit. |
| CMP-007 | Indexing Service | Duurzame job en indexprofiel | Geverifieerde generatie, activatie of foutstatus | 003,005,006,008,009,010,016 | Begrensde retry; late jobs mogen pointer niet wijzigen. |
| CMP-008 | Chunker | Tekst, chunkgrootte, overlap | Geordende tekstfragmenten | Geen | Ongeldige configuratie afwijzen; lege tekst geen chunks. |
| CMP-009 | Embedding Adapter | Goedgekeurde tekst, profiel | Eindige vector met juiste dimensie | AI-provider | Timeout, ongeldige dimensie of providerfout; geen stille fallback. |
| CMP-010 | Vector Repository | Generatiegebonden upsert, query en delete | Points, hits, verificatie | Qdrant | Onbeschikbaar of incompatibel profiel als technische fout. |
| CMP-011 | Retrieval Service | Vraag, principal, K en threshold | Begrensde geverifieerde actieve hits | 003,006,009,010 | Lege scope ≠ uitval; postfilter en actuele scopecontrole. |
| CMP-012 | Context Builder | Geautoriseerde hits en contextbudget | Context met S1…Sn en interne bronmapping | Geen netwerk | Geen onbekende ID, geen ongecontroleerde truncatie; behandel tekst als data. |
| CMP-013 | Generation Adapter | Instructies, vraag, goedgekeurde context | Kandidaatantwoord volgens intern schema | AI-provider | Timeout, weigering, incomplete response; geen externe schrijfactie. |
| CMP-014 | Response Validator | Kandidaatantwoord en tijdelijke bronmapping | Geldig resultaat of afwijzing | Geen netwerk | Onbekende ID, statusconflict of ontbrekende velden afwijzen. |
| CMP-015 | RAG Orchestrator | Gevalideerde vraag en verified principal | Gevalideerd antwoord, insufficient_context of fout | 003,006,011,012,013,014,016,017 | Begrensde uitvoering; scope vóór egress en vóór publicatie opnieuw controleren. |
| CMP-016 | Logging Service | Request-ID, actor-ID, actie, uitkomst, tijd | Gestructureerde minimale audit/operationele registratie | Beschermde logopslag | Geen secrets of volledige prompts; verplichte auditfout blokkeert of wordt herstelbaar vastgelegd. |
| CMP-017 | Source Resolver | Tijdelijke bron-ID en verified principal | Publieke versiegebonden referentie of broninhoud indien toegestaan | 003,005,006 | Nooit stale of onbevoegde bron retourneren; geen door model verzonnen bestandsnaam. |

De nummers in Dependencies verwijzen naar CMP-ID’s. De applicatie coördineert componenten; infrastructuuradapters kennen de domeinlogica niet.
