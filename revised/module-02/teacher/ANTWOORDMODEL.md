# Antwoordmodel — Module 02

## Kennistoets

| Vraag | Correct antwoord | Toelichting |
|---:|:---:|---|
| 1 | B | Eerst relevante informatie ophalen en toevoegen aan de generatie-aanvraag. |
| 2 | A | RAG gebruikt context; het traint het generatieve model niet opnieuw. |
| 3 | C | Het embeddingmodel retourneert een vector. |
| 4 | A | De dimensie is het aantal waarden in de vector. |
| 5 | B | De cosinus van de hoek meet richtingsovereenkomst. |
| 6 | C | De score is geen kans op feitelijke juistheid. |
| 7 | A | De collectie bevat de records die we doorzoeken. |
| 8 | B | Payload bevat de gegevens die een gevonden vector betekenis geven. |
| 9 | C | Kleinere stukken kunnen gerichter doorzoekbaar zijn. |
| 10 | A | Overlap kan de samenhang aan de grens behouden. |
| 11 | B | Top-k begrenst het aantal resultaten, niet de inhoudelijke kwaliteit. |
| 12 | C | Een threshold werkt samen met de gekozen afstandsmaat. |
| 13 | A | Ingestion bereidt de kennisbank voor. |
| 14 | B | Een gelijk aantal dimensies alleen garandeert geen compatibiliteit. |
| 15 | C | Dit is het afgesproken functionele gedrag van onze orchestrator. |
| 16 | A | Een geldig JSON-object kan een onjuist feit bevatten. |
| 17 | B | Hit Rate meet retrieval, niet antwoordkwaliteit. |
| 18 | C | Een betere versie beheert de activatie van nieuwe documentversies. |
| 19 | A | Externe tekst kan indirecte prompt injection bevatten. |
| 20 | B | Unit tests en stubs bewijzen geen externe integratie of groundedness. |

## Werkbladen en controlepunten

### 2.1 — Documentprobleem

Ingestion: handleiding lezen, chunken, embedden, metadata opslaan. Vraag: embedding, zoeken op code en/of betekenis, relevante context, generatie en validatie. Metadata: bronnaam, versie, productcode, chunk, tekst. Wijzigingen: bron opnieuw indexeren, oude index gecontroleerd verwijderen. Zonder relevante informatie: geen verzonnen resetinstructie geven.

### 2.2 — Vectoren

De drie gewijzigde vectors hebben respectievelijk 5, 2 en 3 dimensies. Geen van drie is dezelfde vector als het origineel. Dimensie is aantal waarden; norm is wiskundige lengte.

### 2.3 — Semantic search

Bij query [0,1,0] staan Gitaar en Piano bovenaan (cosine circa 0,9950 en 0,9705). Exacte productcodes zijn juist geschikt voor keyword search. Hybride zoeken kan de twee signalen combineren.

### 2.4 — Cosine

| A | B | Verwacht |
|---|---|---|
| [1,2] | [2,4] | 1 |
| [1,0] | [1,1] | 0,70710678 |
| [1,0] | [0,1] | 0 |
| [1,0] | [-1,0] | -1 |
| [0,0] | [1,0] | Fout: nulvector |
| [1,2,3] | [1,2] | Fout: dimensies |

Strings als vectorwaarden worden afgekeurd. Accepteer kleine floating-pointverschillen.

### 2.5 — Payload

Een passende payload bevat productcode, filename, documentTitle, chapter, language, chunk, text en documentVersion. Filter op language en productcode. Een filter is op zichzelf geen autorisatie.

### 2.7 — Playground

- Query [1,0,0], top-k 3: JavaScript, Python, Piano.
- Threshold 0,7: JavaScript en Python.
- Query [0,1,0], top-k 2: Gitaar, Piano.
- Query [0,0,1], threshold 0,7: Voetbal.
- Query [1,0,0] met filter music, zonder threshold: Piano, Gitaar.

### 2.8 — Echt embeddingmodel

Geen vooraf vastgelegde exacte scores. Verwacht in het algemeen een betere overeenkomst bij verwante teksten. Laat de student waargenomen afwijkingen onderzoeken en verklaren; niet corrigeren naar een verzonnen meetresultaat.

### 2.9 — Chunking

| Tekst | Size | Overlap | Verwacht |
|---|---:|---:|---|
| ABCDEFGHIJ | 5 | 0 | ABCDE, FGHIJ |
| ABCDEFGHIJ | 4 | 2 | ABCD, CDEF, EFGH, GHIJ |
| ABC | 8 | 2 | ABC |
| Lege string | 4 | 1 | Lege lijst |
| ABCDEFGHIJ | 4 | 4 | Fout |

### 2.10 — Indexering

Oorspronkelijk zes korte bestanden, normaal zes points per collection. Voor de vakantiebron eerst 28 dagen, na wijziging 30. Eén point voor die korte bron, geen dubbele oude bronpoints na succesvolle update. De index kan tijdelijk onvolledig zijn bij fouten. Verwijderde bronbestanden worden niet automatisch uit de index verwijderd.

### 2.11 — Retrieval

Beoordeel de daadwerkelijke teruggegeven bron. Een onbekende vraag kan nog steeds vectors met overeenkomst opleveren. De threshold is geen inhoudelijke zekerheid. Een hogere top-k is niet automatisch beter.

### 2.12 — Generation

Een geldige beantwoorde vraag verwijst naar werkelijk beschikbare ID's. Onvoldoende context: status insufficient_context, niet-lege melding, lege bronnenlijst. Bij onopgeloste tegenstrijdige broninformatie moet het conflict worden benoemd zonder zelfstandig een geldige regel te verzinnen.

### 2.13 — Validatie

| Rij | Contract geldig? | Inhoud ondersteund? |
|---:|---|---|
| 1 | Ja | Ja |
| 2 | Ja | Nee |
| 3 | Nee | Nee: genoemde referentie is niet beschikbaar |
| 4 | Nee | Het kernfeit staat in de context, maar het antwoord is niet geldig onderbouwd |
| 5 | Ja | Nee voor een bekende budgetvraag; ja voor een onbekende vraag |
| 6 | Nee | Afhankelijk van vraag; bronlijst is in elk geval ongeldig |
| 7 | Nee | Niet te beoordelen zonder geldig contract |

### 2.15 — Evaluatie

Gebruik daadwerkelijk gemeten resultaten; geen vaste modeloutput of score voorschrijven. Hit Rate@3 minimaal 8/9 per taal op de afgesproken dataset, bekende kernfeiten juist met ondersteunende bronnen en de drie onbekende vragen correct afgehandeld. Registreer afwijkingen. De norm is een onderwijsacceptatiecriterium, geen productiebetrouwbaarheidsmeting.
