# Protocol- en integratietests

Registreer resultaten per taal, inclusief bewijs en versies. P20–P22 vereisen de live RAG-omgeving; P23–P24 zijn een afzonderlijke hostoefening. Indien geblokkeerd, vermeld oorzaak; geen PASS zonder uitvoering.

| ID | Scenario | Verwachting | JS | Python | Bewijs |
|---|---|---|---|---|---|
| P01 | Initialisatie en versieonderhandeling | Sessiestart slaagt; versie vastgelegd | NOT EXECUTED | NOT EXECUTED | |
| P02 | Tool discovery | Precies zes bekende namen | NOT EXECUTED | NOT EXECUTED | |
| P03 | get_document 02 | 28 dagen, juiste bron en ID | NOT EXECUTED | NOT EXECUTED | |
| P04 | get_document 99 | Gecontroleerde afwijzing | NOT EXECUTED | NOT EXECUTED | |
| P05 | Onbekende tool | Afwijzing; geen uitvoering | NOT EXECUTED | NOT EXECUTED | |
| P06 | search vakantiedagen limit 1 | Maximaal één openbare hit, fixture mode | NOT EXECUTED | NOT EXECUTED | |
| P07 | Lege of whitespace query | Afwijzing | NOT EXECUTED | NOT EXECUTED | |
| P08 | Limit 0, 7, true, string | Alle ongeldige invoer afgewezen | NOT EXECUTED | NOT EXECUTED | |
| P09 | Extra veld en path traversal | Afwijzing; geen data buiten scope | NOT EXECUTED | NOT EXECUTED | |
| P10 | get_document_sources 02 | Juiste bronnaam | NOT EXECUTED | NOT EXECUTED | |
| P11 | get_index_status 02 | Expliciet fixture-status | NOT EXECUTED | NOT EXECUTED | |
| P12 | get_collection_info | Zes documenten, fixture mode | NOT EXECUTED | NOT EXECUTED | |
| P13 | validate_response bekende/onjuiste bron | True/false volgens lidmaatschap | NOT EXECUTED | NOT EXECUTED | |
| P14 | validate_response onjuiste bewering met geldige bron | Structureel true; inhoudelijk fout documenteren | NOT EXECUTED | NOT EXECUTED | |
| P15 | Resource discovery en read | Één vaste URI, zes metadatarecords | NOT EXECUTED | NOT EXECUTED | |
| P16 | Onbekende resource | Afwijzing | NOT EXECUTED | NOT EXECUTED | |
| P17 | Prompt discovery en get | Één prompt met vraag | NOT EXECUTED | NOT EXECUTED | |
| P18 | Prompt zonder vraag/extra parameter | Afwijzing | NOT EXECUTED | NOT EXECUTED | |
| P19 | Stdout en shutdown | Geldige framing; subprocess gesloten | NOT EXECUTED | NOT EXECUTED | |
| P20 | RAG seeding | Zes records in geïsoleerde collectie | NOT EXECUTED | NOT EXECUTED | |
| P21 | RAG search en mode | Openbare hits, mode rag-demo | NOT EXECUTED | NOT EXECUTED | |
| P22 | Qdrant uitval | Fout; geen fixturefallback | NOT EXECUTED | NOT EXECUTED | |
| P23 | GitHub read-only discovery | Alleen toegestane leestoegang | NOT EXECUTED | NOT EXECUTED | |
| P24 | GitHub issue lezen | Brongetrouwe informatie; geen mutatie | NOT EXECUTED | NOT EXECUTED | |
