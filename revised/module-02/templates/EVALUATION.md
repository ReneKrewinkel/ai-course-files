# RAG Evaluation — Knowledge Assistant v0.2

Gebruik een afzonderlijke kopie per implementatie. Registreer de datasetversie, het embeddingmodel, het generatiemodel, de dimensies en de datum. Bepaal ground truth vooraf. Bewaar ruwe output; vul nooit een niet gemeten score in.

| Eigenschap | Waarde |
|---|---|
| Implementatie | |
| Datum | |
| Datasetversie (28/30 dagen) | |
| Embeddingmodel / dimensies | |
| Generatiemodel | |
| Chunk size / overlap | |
| Qdrant-versie | |

## Retrieval

| Configuratie | Top-k | Threshold | Hits / 9 | Hit Rate | Bevindingen |
|---|---:|---:|---:|---:|---|
| A | 1 | 0.0 | | | |
| B | 3 | 0.3 | | | |
| C | 5 | 0.5 | | | |
| D | 3 | 0.7 | | | |

## Gekozen instellingen en motivatie

Top-k:
Threshold:
Motivatie:

## Generation — bekende vragen

Beoordeel correctheid, relevantie, groundedness, bronvermelding en volledigheid ieder met 0 of 1.

| ID | Verwachte kerninformatie | Correctheid | Relevantie | Groundedness | Bron | Volledigheid | Totaal / 5 | Evidence |
|---|---|---:|---:|---:|---:|---:|---:|---|
| E01 | Maastricht | | | | | | | |
| E02 | 28 of 30 (conform geregistreerde dataset) | | | | | | | |
| E03 | JavaScript en Python | | | | | | | |
| E04 | Minimaal één andere ontwikkelaar | | | | | | | |
| E05 | Omgevingsvariabelen | | | | | | | |
| E06 | 1500 euro per jaar | | | | | | | |
| E09 | Maximaal 5 vakantiedagen | | | | | | | |
| E10 | 14 modules | | | | | | | |
| E11 | Nee, toestemming vereist | | | | | | | |

## Generation — onbekende vragen

| ID | Vraag | Status correct? | Geen verzonnen feiten? | Lege sources? | Resultaat |
|---|---|---|---|---|---|
| E07 | Vliegticket Japan | | | | NOT EXECUTED |
| E08 | Directeur | | | | NOT EXECUTED |
| E12 | Privételefoonnummer teamleider | | | | NOT EXECUTED |

## Analyse

- Retrievalproblemen:
- Generationproblemen:
- Validatieproblemen:
- Voorgestelde verbetering:
- Hertest:
