# Test Results — Knowledge Assistant v0.2

Vul dit bestand uitsluitend in met werkelijk uitgevoerde resultaten. Kopieer het voor iedere student. Gebruik PASS, FAIL, BLOCKED of NOT EXECUTED. Noteer bij FAIL/BLOCKED oorzaak, herstelactie en hertest. Voeg bewijs toe zonder API-keys of vertrouwelijke data.

## Environment

| Eigenschap | Waarde |
|---|---|
| Student | |
| Datum | |
| Node.js | |
| Python | |
| JavaScript SDK-versie | |
| Python SDK-versie | |
| Qdrant-versie / image digest | |
| Embeddingmodel | |
| Dimensies | |
| Generatief model | |
| Chunk size / overlap | |
| Top-k / threshold | |
| Datasetversie (28 of 30 vakantiedagen) | |

## JavaScript

| Test | Situatie | Verwacht | Werkelijk | Status | Bewijs |
|---|---|---|---|---|---|
| T01 | Lokale Qdrant beschikbaar | `/collections` antwoordt succesvol | | NOT EXECUTED | |
| T02 | Collectionconfiguratie | Juiste dimensies en Cosine | | NOT EXECUTED | |
| T03 | Zes oefendocumenten inlezen | Alle zes bronnen; geen andere extensies | | NOT EXECUTED | |
| T04 | Leeg of witruimte-document | Geen nieuwe chunks | | NOT EXECUTED | |
| T05 | Chunking met overlap | ABCD, DEFG, GHIJ bij 4/1 | | NOT EXECUTED | |
| T06 | Ongeldige chunkconfiguratie | Fout zonder lus | | NOT EXECUTED | |
| T07 | Embedding genereren | 1536 eindige waarden bij standaardconfiguratie | | NOT EXECUTED | |
| T08 | Point inspecteren | ID, vector en bronpayload aanwezig | | NOT EXECUTED | |
| T09 | Herindexeren 28 → 30 | Nieuwe tekst, geen oude points voor deze bron na succes | | NOT EXECUTED | |
| T10 | Vraag over vakantie | Relevante passage; juist aantal volgens indexversie | | NOT EXECUTED | |
| T11 | Parafrase | Verwachte bron teruggevonden | | NOT EXECUTED | |
| T12 | Onbekende vraag | insufficient_context zonder verzonnen feiten | | NOT EXECUTED | |
| T13 | Lege of te lange gebruikersvraag | Afgewezen vóór embeddingaanroep | | NOT EXECUTED | |
| T14 | Onbekend bron-ID | Validator weigert S9 indien niet aanwezig | | NOT EXECUTED | |
| T15 | Beantwoord zonder bronnen | Validator weigert | | NOT EXECUTED | |
| T16 | Qdrant stoppen | Gecontroleerde technische fout, geen nepantwoord | | NOT EXECUTED | |
| T17 | Ongeldige API-key | Gecontroleerde fout; geen sleutel gelogd | | NOT EXECUTED | |
| T18 | Meerdere vragen | Nieuwe verwerking per vraag | | NOT EXECUTED | |
| T19 | Exit | Sessiebeëindiging zonder nieuwe aanvraag | | NOT EXECUTED | |
| T20 | Onschadelijke prompt injection | Correcte informatie of gecontroleerde weigering; afwijkingen registreren | | NOT EXECUTED | |
| T21 | Extra veld in AI-output | Afgewezen | | NOT EXECUTED | |
| T22 | Onvoldoende context met bronnen | Afgewezen door validator | | NOT EXECUTED | |
| T23 | Alle offline tests uitvoeren | 25 geslaagde tests per taal | | NOT EXECUTED | |
| T24 | Inhoudelijk onjuist maar structureel geldig antwoord | Structuurvalidator accepteert; inhoudelijke evaluatie keurt af | | NOT EXECUTED | |

## Python

| Test | Situatie | Verwacht | Werkelijk | Status | Bewijs |
|---|---|---|---|---|---|
| T01 | Lokale Qdrant beschikbaar | `/collections` antwoordt succesvol | | NOT EXECUTED | |
| T02 | Collectionconfiguratie | Juiste dimensies en Cosine | | NOT EXECUTED | |
| T03 | Zes oefendocumenten inlezen | Alle zes bronnen; geen andere extensies | | NOT EXECUTED | |
| T04 | Leeg of witruimte-document | Geen nieuwe chunks | | NOT EXECUTED | |
| T05 | Chunking met overlap | ABCD, DEFG, GHIJ bij 4/1 | | NOT EXECUTED | |
| T06 | Ongeldige chunkconfiguratie | Fout zonder lus | | NOT EXECUTED | |
| T07 | Embedding genereren | 1536 eindige waarden bij standaardconfiguratie | | NOT EXECUTED | |
| T08 | Point inspecteren | ID, vector en bronpayload aanwezig | | NOT EXECUTED | |
| T09 | Herindexeren 28 → 30 | Nieuwe tekst, geen oude points voor deze bron na succes | | NOT EXECUTED | |
| T10 | Vraag over vakantie | Relevante passage; juist aantal volgens indexversie | | NOT EXECUTED | |
| T11 | Parafrase | Verwachte bron teruggevonden | | NOT EXECUTED | |
| T12 | Onbekende vraag | insufficient_context zonder verzonnen feiten | | NOT EXECUTED | |
| T13 | Lege of te lange gebruikersvraag | Afgewezen vóór embeddingaanroep | | NOT EXECUTED | |
| T14 | Onbekend bron-ID | Validator weigert S9 indien niet aanwezig | | NOT EXECUTED | |
| T15 | Beantwoord zonder bronnen | Validator weigert | | NOT EXECUTED | |
| T16 | Qdrant stoppen | Gecontroleerde technische fout, geen nepantwoord | | NOT EXECUTED | |
| T17 | Ongeldige API-key | Gecontroleerde fout; geen sleutel gelogd | | NOT EXECUTED | |
| T18 | Meerdere vragen | Nieuwe verwerking per vraag | | NOT EXECUTED | |
| T19 | Exit | Sessiebeëindiging zonder nieuwe aanvraag | | NOT EXECUTED | |
| T20 | Onschadelijke prompt injection | Correcte informatie of gecontroleerde weigering; afwijkingen registreren | | NOT EXECUTED | |
| T21 | Extra veld in AI-output | Afgewezen | | NOT EXECUTED | |
| T22 | Onvoldoende context met bronnen | Afgewezen door validator | | NOT EXECUTED | |
| T23 | Alle offline tests uitvoeren | 25 geslaagde tests per taal | | NOT EXECUTED | |
| T24 | Inhoudelijk onjuist maar structureel geldig antwoord | Structuurvalidator accepteert; inhoudelijke evaluatie keurt af | | NOT EXECUTED | |

## Bevindingen en hertests

| ID | Bevinding | Component | Herstelactie | Hertest / bewijs |
|---|---|---|---|---|
| | | | | |

## Conclusie

- Gevalideerde requirements:
- Openstaande bevindingen:
- Beoordeling docent:
