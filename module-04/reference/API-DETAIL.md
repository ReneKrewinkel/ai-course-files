# API-detailcontracten — voorstel voor Q-007

Status: **PROPOSED / NOT_REVIEWED**. Deze bijlage vult de open contractvraag uit module 03 in op ontwerpniveau; ze wijzigt de oorspronkelijke HLD-baseline niet. Besluit en review via ISS-005. De onderstaande JSON is fictieve ontwerpdata, niet een werkelijke API-response. De HLD blijft bron van bestaande endpoints, permissions en statuscodes: [API](../baseline/reference/contracts/API.md).

## Autorisatie

De server verifieert de identity provider en stelt een `VerifiedPrincipal` vast. Voor het oefenvoorstel mag een medewerker vragen stellen en toegestane actieve bronnen lezen. Een admin heeft daarnaast documentbeheer, metadata-inzage, jobstatus en beperkte health-status. Admins mogen alleen bewaarde historische versies lezen voor zover het goedgekeurde retentie- en toegangsbeleid dit toelaat. Een tombstone sluit ook directe broninzage af. Een client mag geen rol meesturen als autorisatiebewijs.

| Permission | employee | admin | Aanvullende controle |
|---|---|---|---|
| `questions:create` | ja | ja | Policy, limieten en toegestane scope |
| `sources:read` | ja | ja | Documentklasse, versie, actieve status of toegestane bewaarde historie, tombstone |
| `documents:read` | nee (voorstel) | ja | Toegestane metadata |
| `documents:create` / `update` / `delete` | nee | ja | AccessClass, revision, geldige invoer, audit |
| `indexing:manage` | nee | ja | Job/documentrechten en conflictcontrole |
| `system:read` | nee | ja | Beperkte health-status zonder interne gegevens |

Dit concretiseert `documents:read` als beheerpermission. De exacte identity provider, claimmapping en externe gegevensverwerking zijn nog open (Q-001/Q-002).

## Metadata-object

Een `DocumentSummary` bevat `documentId`, `title`, `accessClass`, `revision`, `lifecycle`, `activeVersion` en `activeGenerationId`. De laatste twee zijn samen gevuld of samen `null`. `revision` is een niet-negatief geheel getal binnen het afgesproken veilige integerbereik. Een `DocumentDetail` bevat daarnaast optionele `category` en `tags`. Bestandsnaam en checksum horen bij een specifieke versie, niet bij een willekeurig actuele pointer. Geen SQL, storage key, lease-token, intern bestandspad, prompt, API-key of volledige inhoud in metadataresponses. Het teruggeven van een generatie-ID aan admins is een voorstel voor diagnose; nooit gebruiken als autorisatiebewijs.

De lifecyclewaarden volgen het eerdere ontwerp: `uploaded`, `indexing`, `indexed`, `failed`, `updating`, `update_failed`, `deleting`, `deleted`, `delete_failed`. Lifecycle is niet de enige veiligheidscontrole; tombstone en actuele pointer zijn beslissend. De API toont een verwijderde entiteit niet als gewone actieve metadata. Een eventueel beheer-/auditarchief valt buiten dit voorstel.

```json
{
  "requestId": "req-201",
  "document": {
    "documentId": "doc-holidays",
    "title": "Vakantiebeleid",
    "accessClass": "employees",
    "revision": 7,
    "lifecycle": "indexed",
    "activeVersion": 2,
    "activeGenerationId": "gen-2",
    "category": "HR",
    "tags": ["vakantie"]
  }
}
```

## GET /api/v1/documents

Voorgestelde queryparameters `limit` (standaard 20, bereik 1–50) en optionele opaque `cursor`. Geen vrije SQL-filter of sorteerexpressie. Sorteer stabiel op document-ID. De cursor is server-gecontroleerd en gebonden aan de actor, scope, sortering en geldige limieten. Een gewijzigde scope maakt de cursor ongeldig; retourneer gecontroleerd conflict en laat de client vanaf de eerste pagina herbeginnen. Een verlopen/ongeldige cursor geeft 400; onbekende queryvelden geven 400. Autorisatie wordt bij iedere aanvraag opnieuw gecontroleerd. De lijst geeft geen totaal dat het bestaan van niet-toegestane documenten kan verraden.

```json
{
  "requestId": "req-202",
  "documents": [
    {
      "documentId": "doc-holidays",
      "title": "Vakantiebeleid",
      "accessClass": "employees",
      "revision": 7,
      "lifecycle": "indexed",
      "activeVersion": 2,
      "activeGenerationId": "gen-2"
    }
  ],
  "nextCursor": null
}
```

## GET /api/v1/documents/:id

Geeft het detailobject terug. Als header geeft het voorstel een sterke ETag voor de actuele revision terug: `ETag: "rev-7"`. Onbekende of afgeschermde resource: 404. Geen metadata via dit endpoint voor een employee zonder `documents:read`.

## PUT / DELETE / POST reindex met If-Match

```http
PUT /api/v1/documents/doc-holidays HTTP/1.1
Content-Type: application/json
If-Match: "rev-7"

{"title":"Vakantiebeleid","filename":"02-holidays.md","content":"30 vakantiedagen per jaar.","accessClass":"employees"}
```

- De client gebruikt de ETag uit het bevoegde detailendpoint; een document-ID en revision in een body zijn geen bewijs van eigendom.
- Voorstel: accepteer exact één sterke tag met formaat `"rev-<integer>"` binnen het overeengekomen integerbereik. Ontbrekend of onjuist formaat: 400 (conform de bestaande HLD-statusset). Geen wildcard of zwakke tag in dit pilotcontract.
- Geverifieerde identiteit en permission gaan vóór het onthullen van bestaan/revision.
- Geldige maar afwijkende revision: 412. Incompatibele job bij passende revision: 409. Anders mag duurzame registratie volgen. Het definitieve conflictprioriteitsbeleid wordt in ISS-005 bevestigd.
- Wijzigen creëert een immutable nieuwe versie. Herindexeren maakt een nieuwe generatie van dezelfde inhoudsversie. Delete deactiveert toegang duurzaam en registreert de cleanup-job. `202` betekent geaccepteerd, niet geïndexeerd/verwijderd.
- Titel, categorie en tags zijn in dit voorstel documentmetadata. De behandeling van een wijziging van `accessClass` is expliciet onderdeel van Q-008/Q-002: beperk toegang onmiddellijk bij restrictie; publiceer een verruiming nooit vóór goedgekeurde scopeovergang. Zonder goedgekeurd beleid voor klassewijziging wordt die mutatie afgewezen (voorstel 409) en als open ontwerpvraag geregistreerd. Geen stilzwijgende overerving van oude rechten.

## GET /api/v1/documents/:id/versions/:version

Retourneert uitsluitend een toegestane versie met veilige velden. Employee mag alleen actieve versie lezen; admin alleen volgens beleid. Tombstone en afgeschermde bron leveren geen bestaanslek. De inhoud wordt als onbetrouwbare tekst behandeld, nooit als uitvoerbare HTML of code. Toegangscontrole wordt vlak vóór publiceren herhaald volgens het later goedgekeurde coördinatiecontract.

```json
{
  "requestId":"req-203",
  "source":{
    "documentId":"doc-holidays",
    "documentVersion":2,
    "filename":"02-holidays.md",
    "content":"30 vakantiedagen per kalenderjaar."
  }
}
```

De `chunk`-referentie van het antwoord duidt een specifieke chunk in de gebruikte indexgeneratie aan. Dit endpoint retourneert de immutable bronversie, niet noodzakelijk dezelfde chunkweergave na een latere reindex. Voor volledige reproduceerbaarheid is de interne generation-ID in de requestmapping vastgelegd; een latere uitbreidingsvraag kan een expliciet publiek chunkendpoint vragen. Geen nieuw endpoint zonder scopebesluit.

## GET /api/v1/health

Geauthenticeerd `system:read`. Voorstel: 200 met `{"requestId":"req-204","status":"ok"}` indien de overeengekomen readiness-condities zijn behaald. Bij vereiste afhankelijkheid onbeschikbaar: 503 met het bestaande foutcontract. Geen credentials, hosts, databaseversies of stack traces. De precieze probes en externe budgetten volgen later uit module 14 en Q-004/Q-005.

## Machineleesbare schema's

De bestaande module-03-schema’s blijven ongewijzigd. De nieuwe voorstellen staan in [contracts](contracts/README.md). De aanvullende semantische regels (pointerpaar, tombstone, ETag, toegangsbeleid, cursorvalidatie, versienummer, veilige foutmapping) vereisen programmeerlogica en tests; JSON Schema alleen volstaat niet.

## Reviewvragen

- Is `documents:read` admin-only correct voor de doelgroep?
- Is de cursorstrategie uitvoerbaar onder scopewijziging?
- Welke klassewijzigingen zijn toegestaan, en vanaf welk moment?
- Welke grootte-, filename- en metadata-limieten worden goedgekeurd?
- Hoe voorkomt bronpublicatie een race met intrekking? Zie [CONCURRENCY-DESIGN](CONCURRENCY-DESIGN.md).
- Zijn de voorgestelde responses in beide talen structureel gelijk?
