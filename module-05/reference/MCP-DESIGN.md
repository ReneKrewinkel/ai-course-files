# MCP ontwerp — v0.5 (PROPOSED)

## Scope

Twee lokale, read-only MCP-servers met dezelfde zes toolcontracten, één catalogus-resource en één review-prompt. Eén vaste set openbare fictieve documenten uit module 02. Transport stdio; HTTP uitsluitend ontwerp- en onderzoeksoefening. Geen implementatie van de productversie v1.0, geen multi-user authenticatie, geen muterende tools. Het seed-programma is een afzonderlijke beheerdershandeling voor een geïsoleerde oefencollectie; het is geen MCP-tool.

## Componenten

| Component | Verantwoordelijkheid |
|---|---|
| Host | Gebruikersdoel, modelintegratie, toestemming, contextbudget |
| MCP client | Initialisatie, discovery, request/response, shutdown |
| SDK server adapter | MCP envelopes, tool/resource/prompt handlers |
| Core dispatch | Contractcontrole, allowlist, outputminimalisatie |
| Fixture repository | Zes openbare documenten, stabiele IDs |
| RAG adapter | Hergebruik module 02 embeddings/retrieval, begrensde collectie en postfilter |

## Beslissingen

- ADR-M05-01: één v1 SDK-generatie, geen mix met v2; docent legt de werkelijke dependencyversies vast na installatie.
- ADR-M05-02: stdio als lokale basis. Remote server vereist nieuw securityontwerp.
- ADR-M05-03: read-only tools, kleine datacontracten, geen arbitrary path, SQL, shell of URL.
- ADR-M05-04: offline fixture als standaard. Live retrieval expliciet via KA_MODE=rag-demo; geen stilzwijgende fallback bij provideruitval.
- ADR-M05-05: result JSON in text content, om protocol en applicatiedata afzonderlijk te leren. Later outputSchema en structuredContent onderzoeken.

## Aansluiting op module 04 (geen statuswijzigingen)

| Issue uit module 04 | Verband met deze module | Nog nodig voor product |
|---|---|---|
| ISS-008 | Vraag- en foutcontracten | Definitieve API-contracten |
| ISS-012 | Permissions en gegevensbeleid | Server-side identity en toegangscontrole |
| ISS-034 | Retrieval en postfilter | Actieve versie, profiel en scopecontrole |
| ISS-035 | Context en bronmapping | Server-side S-ID mapping |
| ISS-037 | Kandidaatantwoordvalidatie | Volledig status/antwoordcontract |
| ISS-038 | Publieke bronresolutie | Versie, chunk, autorisatie en tombstones |
| ISS-047 | RAG en bronveiligheid verifiëren | Producttests, representatieve data |

De nieuwe tools en resources zijn cursusprototypes. Geen bestaande HLD-requirement is door dit pakket als gerealiseerd aangemerkt. IDs zijn overgenomen uit module 04 BACKLOG en issuebestanden; geen GitHub-issues gecreëerd.

## Acceptatie

Discovery toont precies zes tools; geen mutaties. Beide cores accepteren dezelfde gedeelde fixtures en weigeren negatieve invoer. Protocoltests moeten nog daadwerkelijk worden uitgevoerd. Alle uitgaande gegevens zijn oefendata. Live RAG-modus wordt alleen geaccepteerd na geïsoleerde indexering, demonstratie en gecontroleerde foutafhandeling.
