# Toolcatalogus — Knowledge Assistant MCP v0.5

Status: PROPOSED / COURSE DEMO. Alle zes tools zijn read-only. Dit is geen goedkeuring van de productbacklog uit module 04. De formele inputcontracten staan in [tools.json](contracts/tools.json). Resultaten zijn JSON in één MCP text content item, niet een MCP outputSchema-contract. De host moet `isError` controleren voordat hij de tekst parseert.

| Tool | Doel | Invoer |
|---|---|---|
| `search_knowledge` | Zoek openbare oefendocumenten; geen feitelijke garantie. | `query`, `limit` |
| `get_document` | Lees uitsluitend een bekend openbaar document. | `documentId` |
| `get_document_sources` | Geef de bronidentificatie van een openbaar document. | `documentId` |
| `get_index_status` | Geef de fixture-indexstatus, niet de productjobstatus. | `documentId` |
| `validate_response` | Controleer vorm en bronlidmaatschap; geen waarheidscontrole. | `answer`, `sources`, `allowedSources` |
| `get_collection_info` | Geef openbare metadata van de oefencollectie. |  |

## Uitvoercontracten

| Tool | Succesvolle JSON-output | Fout / beperking |
|---|---|---|
| search_knowledge | `{hits:[{documentId,source,text,score}],mode}` | Lege lijst is geldig; score fixture is woordoverlap, RAG is cosine; niet vergelijken. |
| get_document | `{documentId,source,text}` | Alleen de zes openbare IDs; geen pad. |
| get_document_sources | `{documentId,sources:[source]}` | Bronnaam is fixture-metadata, geen productversie of S-ID. |
| get_index_status | `{documentId,status,mode}` | Fixture-status; niet de echte Qdrant/jobstatus. |
| validate_response | `{valid,scope}` | Lidmaatschap in caller-supplied allowedSources; host moet werkelijke zoekcontext gebruiken. Geen inhoudelijke garantie. |
| get_collection_info | `{name,documents,mode}` | Openbare fixture-metadata; niet werkelijke live collectiegegevens. |

## Grenzen

Query maximaal 1000 Unicode codepunten; answer maximaal 3000; limit standaard 3, minimaal 1 en maximaal 6; documentId exact 01–06; geen extra properties; maximaal zes unieke bronnen. De core controleert ook lege/whitespace input. MCP-libraries kunnen protocol- of schemafouten al vóór dispatch afwijzen. Python en JavaScript kunnen in detail verschillende fout-enveloppen produceren; de acceptatie-eis is gecontroleerde afwijzing, niet identieke bytevolgorde.

`allowedSources` is een oefenargument en geen vertrouwde autorisatiebron. Een echte host berekent die lijst uit de daadwerkelijk opgehaalde hits. In productie bewaart de server een onvervalsbare request-context met documentversie, chunk en rechten; module 04 bevat daarvoor ISS-034, ISS-035, ISS-037 en ISS-038.
