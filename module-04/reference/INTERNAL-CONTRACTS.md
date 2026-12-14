# Interne functiecontracten — PROPOSED

De functies in de ASD's beschrijven logische verantwoordelijkheden. Deze contractvoorbeelden worden door beide implementaties gedeeld. Ze schrijven geen specifieke framework- of bestandsstructuur voor. De primary-component-ID uit het HLD blijft leidend. Ontwerpcontracten zijn niet automatisch productie-inputtypes; beoordeel de aanvullende invarianten en statuscodes vóór implementatie.

## VerifiedPrincipal

```json
{"subject":"test-user-1","role":"employee"}
```

Vertrouwd resultaat van de authenticatieadapter. Het type alleen bewijst niets; constructie uitsluitend na succesvolle verificatie. Niet door de client of LLM over te nemen. `authorizeAction` accepteert daarnaast een permission en, indien relevant, documentklasse/scope. De gegevensklasse en providerpolicy worden door de eigenaar gecontroleerd. Deny by default.

## ScopeSnapshot

```json
{
  "scopeRevision": 42,
  "allowed": [
    {"documentId":"doc-holidays","documentVersion":2,"generationId":"gen-2"}
  ]
}
```

De server vormt deze snapshot uit authoritative metadata en autorisatiebeleid. Een lege lijst is een geldig toegangsresultaat. Een opslagfout levert geen lege lijst op maar een fout. Het scopecontract heeft geen standalone autorisatiekracht; hercontrole aan de securitygrenzen volgens Q-008.

## RetrievedHit

```json
{
  "documentId":"doc-holidays",
  "documentVersion":2,
  "generationId":"gen-2",
  "chunk":1,
  "text":"Voltijdmedewerkers ontvangen 30 vakantiedagen per jaar.",
  "filename":"02-holidays.md",
  "profileId":"profile-test",
  "score":0.91
}
```

De score is fictief en geen waarschijnlijkheid op waarheid. Retrieval combineert vectorfilter met actuele metadata en postfilter. `chunk` is een positieve ordinal binnen de generatie. `filename` komt uit servermetadata of wordt daarop gecontroleerd. De caller garandeert geautoriseerde, geverifieerde hits; de Context Builder mag onbekende velden niet als instructies interpreteren.

## ContextBundle

```json
{
  "context":[{"id":"S1","text":"Voltijdmedewerkers ontvangen 30 vakantiedagen per jaar."}],
  "sourceMap":{
    "S1":{"documentId":"doc-holidays","documentVersion":2,"generationId":"gen-2","chunk":1,"filename":"02-holidays.md"}
  },
  "scopeRevision":42
}
```

De Context Builder ontvangt een reeds geautoriseerde scope en een begrensd contextbudget. Hij genereert unieke tijdelijke ID's en houdt tekst en bronmapping consistent. Budget wordt gemeten met een overeengekomen tokenizer of aantoonbaar conservatieve limiet; model, K en limieten zijn open Q-005. Stuur geen serverinterne paden, secrets of volledige metadata als context. Als het budget geen relevante fragmenten toelaat, rapporteer dat volgens overeengekomen policy; onderscheid technische onbeschikbaarheid van onvoldoende context.

## CandidateAnswer

```json
{"status":"answered","answer":"Je ontvangt bij voltijd 30 vakantiedagen per jaar.","sources":["S1"]}
```

Interne statuswaarden `answered`, `insufficient_context`; antwoord is niet leeg. `answered` vereist minstens één bestaande S-ID; `insufficient_context` vereist lege bronnen. De validator controleert schema en mapping, maar geen algemene feitelijke juistheid. De Source Resolver maakt pas daarna publieke bronrecords via servermetadata. De LLM kan niet zelfstandig een filename, documentversie, permission of databasewijziging autoriseren.

## JobClaim en GenerationManifest

Zie de gedeelde [activation fixture](../examples/fixtures/activation.json) en [concurrency design](CONCURRENCY-DESIGN.md). De fixture is synthetisch; `claimToken` is een oefenwaarde. Een echte claim wordt beschermd en niet publiek gemaakt. Een `verifiedChunkCount` alleen is geen volledige manifestverificatie: controleer werkelijke ordinals, profiel en stabiele point-ID's. De pure guard controleert uitsluitend de lokale voorwaarden in de fixture, niet de transactionele fencing.

## Foutcontract

Adapters retourneren een gecontroleerd foutresultaat of werpen een getypeerde interne fout; de Controller vertaalt deze naar het bestaande HTTP-foutcontract met request-ID. Geen provider-stacktrace, geheim of interne raw SQL. Codevoorbeelden uit les 4.8 gebruiken `INVALID_QUESTION`, `INVALID_TEXT` en `INVALID_CHUNK_CONFIG` voor lokale oefenfouten; pas de controller bepaalt het publieke foutcontract. Een dependency outage wordt nooit als `insufficient_context` getoond.
