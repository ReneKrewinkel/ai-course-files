# REST API — v1 — PROPOSED

Alle endpoints zijn beschermd. Authenticatie gaat vooraf aan autorisatie en verwerking. Gebruik HTTPS buiten de lokale ontwikkelomgeving; de uiteindelijke identity provider wordt vóór productie vastgesteld. Content-Type bij JSON: application/json. Een servergegenereerde request-ID komt terug in respons en log. Voor POST van een document is de accessClass expliciet verplicht. Een bestandsnaam is metadata, nooit een opslagpad.

| Methode | Endpoint | Permission | Input | Succes |
| --- | --- | --- | --- | --- |
| POST | /api/v1/questions | questions:create | question-request | 200 question-response |
| POST | /api/v1/documents | documents:create | document | 202 job-accepted |
| GET | /api/v1/documents | documents:read | geen body | 200 overzicht toegestane metadata |
| GET | /api/v1/documents/:id | documents:read | pad-ID | 200 toegestane metadata |
| GET | /api/v1/documents/:id/versions/:version | sources:read | pad-ID en versienummer | 200 toegestane bron; employee alleen actief |
| PUT | /api/v1/documents/:id | documents:update | document; verwachte revision via If-Match | 202 job-accepted |
| DELETE | /api/v1/documents/:id | documents:delete | pad-ID; If-Match | 202 job-accepted |
| POST | /api/v1/documents/:id/reindex | indexing:manage | pad-ID; If-Match | 202 job-accepted |
| GET | /api/v1/indexing/:id | indexing:manage | job-ID | 200 job-status |
| GET | /api/v1/health | system:read | geen body | 200 beperkte status / 503 |

## HTTP-status

| Status | Betekenis |
|---|---|
| 200 | Verwerking voltooid; ook een inhoudelijke insufficient_context-response is 200. |
| 202 | Bestand en job duurzaam geregistreerd; verwerking nog niet voltooid. |
| 400 | Ongeldige syntax, velden, vraag of bestandsmetadata. |
| 401 | Ontbrekende of ongeldige identiteit. |
| 403 | Geauthenticeerd maar geen permission. |
| 404 | Niet gevonden of afgeschermde documentbron; geen bestaanslek. |
| 409 | Er loopt een incompatibele mutatie/job. |
| 412 | Verwachte revision wijkt af. |
| 413 | Request te groot. |
| 429 | Gebruiks- of rate-limit bereikt. |
| 500 | Interne fout; veilige boodschap. |
| 503 | Benodigde externe afhankelijkheid niet beschikbaar. |

## Voorbeeld

```json
{"question":"Hoeveel vakantiedagen krijg ik?"}
```

```json
{"requestId":"req-123","status":"answered","answer":"Een voltijdmedewerker ontvangt 30 vakantiedagen per kalenderjaar.","sources":[{"documentId":"doc-holidays","documentVersion":2,"filename":"02-holidays.md","chunk":1}]}
```

Dit is een fictieve respons na de wijziging in module 2. Het model bepaalt niet de publieke brongegevens; de Source Resolver koppelt S1 aan servermetadata. De bron-ID en request-ID zijn voorbeelden, geen werkelijk uitgevoerde aanvraag.

```json
{"requestId":"req-124","status":"insufficient_context","answer":"Onvoldoende informatie beschikbaar.","sources":[]}
```

```json
{"requestId":"req-125","error":{"code":"DEPENDENCY_UNAVAILABLE","message":"De aanvraag kan momenteel niet worden verwerkt."}}
```

```json
{"requestId":"req-126","jobId":"job-321"}
```

Bij `answered` is de bronlijst niet leeg; bij `insufficient_context` is die leeg. Een schema alleen controleert niet of een bron geautoriseerd of actueel is. De response mag niet als waarheid worden geïnterpreteerd als het schema geldig is. De toegestane documentmetadata, overzichtspaginering, If-Match-representatie en eventuele broninhoud worden tijdens module 4 verder gespecificeerd voordat implementatie start. Voor die endpoints zijn nog geen volledige JSON-schema’s opgenomen; dit is een expliciet open LLD-punt, geen stilzwijgende implementatievrijheid.
