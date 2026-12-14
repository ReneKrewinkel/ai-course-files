# API v1

| Methode | Endpoint | Doel |
|---|---|---|
| POST | `/api/v1/questions` | Vraag beantwoorden |
| POST | `/api/v1/documents` | Document toevoegen |
| GET | `/api/v1/documents` | Documenten bekijken |
| GET | `/api/v1/documents/:id` | Metadata |
| GET | `/api/v1/documents/:id/versions/:version` | Versie bekijken |
| PUT | `/api/v1/documents/:id` | Nieuwe versie |
| DELETE | `/api/v1/documents/:id` | Verwijderen |
| POST | `/api/v1/documents/:id/reindex` | Herindexeren |
| GET | `/api/v1/indexing/:id` | Taakstatus |
| GET | `/api/v1/health` | Beperkte systeemstatus |

200: succesvol; 202: geaccepteerd maar niet voltooid; 400: ongeldige input; 401: niet geauthenticeerd; 403: niet toegestaan; 404: niet gevonden; 503: afhankelijkheid niet beschikbaar. Foutcontract: requestId, error.code, error.message.


200 response: requestId, status (answered / insufficient_context), answer, sources (documentId, documentVersion, filename, chunk). 202: job ID. 400/401/403/404/503: requestId and error object (code, message).
