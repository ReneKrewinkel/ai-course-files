# Antwoordmodel — module 04

## Kennistoets

| Vraag | Antwoord | Toelichting |
|---:|:---:|---|
| 1 | A | Een HLD beschrijft het systeem; decompositie maakt afzonderlijke werkzaamheden uitvoerbaar. |
| 2 | B | Begin bij doel, invoer en zichtbaar resultaat; opslag volgt later. |
| 3 | C | De wireframes voegen geen verplichte frontend toe aan het HLD. |
| 4 | A | Velden worden atomair gemaakt; herhalende gegevens krijgen afzonderlijke rijen. |
| 5 | B | Niet-sleutelattributen moeten volledig afhankelijk zijn van de sleutel. |
| 6 | C | De categorienaam hoort bij de categorie, niet bij elk document. |
| 7 | A | Het ERD toont entiteiten, sleutels en relaties. |
| 8 | B | Interne programmeerlogica wordt pas in PSD uitgewerkt. |
| 9 | C | ASA vormt de brug tussen basisflow en functionele structuur. |
| 10 | A | Eén primaire entiteit maakt eigenaarschap duidelijk. |
| 11 | B | De lanes ordenen functionele verantwoordelijkheden. |
| 12 | C | Het ASD toont relaties, niet interne programmastatements. |
| 13 | A | Delegatie behoudt eigenaarschap en voorkomt ongecontroleerde toegang. |
| 14 | B | Een contract maakt het gedrag controleerbaar zonder de implementatie vast te leggen. |
| 15 | C | Technische issues ondersteunen de gebruikerswaarde, maar zijn geen vervanging voor de story. |
| 16 | A | Het resultaat moet controleerbaar zijn met passend bewijs. |
| 17 | B | Een DAG mag geen gerichte cycles bevatten. |
| 18 | C | DoR controleert onder meer context, scope, besluiten en dependencies. |
| 19 | A | Geplande coverage en uitvoeringsbewijs moeten gescheiden blijven. |
| 20 | B | De menselijke reviewer beslist en verifieert de bevindingen. |

## Praktijkoefeningen

De oplossingen zijn richtlijnen, geen exclusieve uitwerkingen. Een onderbouwd alternatief dat binnen de HLD-baseline past is toegestaan.

### 4.1 — Verantwoordelijkheid
`chunkText`, `getJobStatus` en `validateQuestion` zijn herkenbare afgebakende verantwoordelijkheden. `handleEverything` en `processData` zijn onduidelijk; vraag welk object en resultaat bedoeld zijn. `updateDocumentsAndSendMailAndAnswerQuestion` vermengt minstens drie verantwoordelijkheden en introduceert mogelijk een niet-goedgekeurde mailfunctie. Verifieer identiteit (CMP-002), autoriseer wijziging (CMP-003), valideer request (CMP-001) en registreer de mutatie (CMP-004).

### 4.2 — Informatiebehoefte
Actor: bevoegde medewerker. Selecteert een bronreferentie uit het antwoord. Ontvangt toegestane documentversie, filename en inhoud volgens contract. Afgeschermde of ontbrekende bron: gecontroleerd foutresultaat zonder informatielek. Geen interne storage paths, lease-tokens of providerconfiguratie. Raadpleeg de informatie-inventarisatie en API-DETAIL.

### 4.3 — Normalisatie
Herhalende trainingsregistraties worden afzonderlijke rijen; definieer een kandidaat-sleutel en bepaal functionele afhankelijkheden. Scheid deelnemer- en traininggegevens van de inschrijving; gegevens die afhankelijk zijn van een niet-sleutelattribuut horen bij een afzonderlijke entiteit indien dat attribuut zelfstandig beheerd wordt. Beoordeel cardinaliteiten, unieke sleutels en het doel van iedere tabel. Voor Knowledge Assistant: Document, DocumentVersion, IndexGeneration en IndexJob zijn afzonderlijke verantwoordelijkheden. Een reindex hoeft geen nieuwe inhoudsversie te creëren. Chunks zijn afgeleid en worden niet als primaire bron behandeld.

### 4.4 — Basisflow
Een goede flow beschrijft de gebruikersactiviteit van begin tot resultaat met input/output per stap. Ongeldige input, afwezige kennis, technische storing en onbevoegde toegang krijgen verschillende contractuitkomsten; interne beslissingen horen in het PSD.

### 4.5 — ASA
Koppel de activiteiten aan primaire entiteiten en functies uit de catalogus. Voor de vraagflow zijn validatie, scopebepaling, retrieval, context assembly, generatie en antwoordvalidatie onderscheiden. Leg component en HLD-ID per activiteit vast. Gebruik de referentie ASA als vergelijkingsmateriaal.

### 4.6 — ASD
SourceReference heeft één primaire entiteit. Bronmapping, context assembly en bronresolutie kunnen als afzonderlijke functies worden weergegeven; geen IF/ELSE of loops. Raadpleeg het referentie-ASD-SRC en functiecatalogus. Een autorisatiecontrole wordt gedelegeerd via het owning contract.

### 4.7 — Architectuurfouten
Directe toegang tot Qdrant vanuit een View, een Model van een andere entiteit benaderen, een functie in de verkeerde lane plaatsen en een scopewijziging door de LLM laten beslissen zijn ongeschikt. Controleer het precieze contract en verwijs naar de verantwoordelijke component. Een gedeelde metadatatransactie is toegestaan als de owning verantwoordelijkheden expliciet zijn.

### 4.8 — PSD
Voor validateCandidate: valideer status en datastructuur, verifieer bron-ID's tegen de bijbehorende mapping, eis minimaal één bron bij answered en geen bronnen bij insufficient_context, accepteer alleen geldige uitvoer. Zie het referentie-PSD en de tests. Geldige referenties bewijzen geen groundedness. Voor assembleContext: gebruik toegestane chunks, begrens de context, bouw tijdelijke bron-ID's en bewaar een mapping. Test lege invoer, limieten en ongeldige gegevens.

### 4.9 — Stories
Voorbeelden: Als beheerder wil ik een document toevoegen zodat medewerkers de informatie kunnen vinden; als beheerder wil ik een versie wijzigen zodat actuele kennis beschikbaar komt; als beheerder wil ik een document verwijderen zodat ingetrokken kennis niet meer wordt gebruikt. Koppel aan FR-003/004/005 en de aanvullende lifecycle- en securityeisen. Voorzie elke story van technische taken en een eindtest.

### 4.10 — Issue-review
Een validateCandidate-issue verwijst naar FN-ANS-03, CMP-014, FR-013 en het antwoordcontract. Criteria: ongeldige status, onbekende bron-ID, ontbrekende bron bij answered en bron bij insufficient_context afkeuren; geldig antwoord accepteren. Geen externe actie uitvoeren. Positieve en negatieve fixtures, contracttests en review zijn vereist. Vergelijk met ISS-037.

### 4.11 — Dependencies
Een harde cyclus verhindert een topologische sortering; maak de onderliggende contracten onafhankelijk of splits een ontwerpissue uit. Verwijder niet zomaar een noodzakelijke dependency. Een uitvoeringsgolf is geen garantie dat taken met dezelfde resources parallel uitvoerbaar zijn.

### 4.12 — Traceability
Controleer bestaande requirement-ID's, componenten, functies, implementatie- en verificatieissues, oorspronkelijke test-ID en inhoud van de criteria. Een onbekende ID of ontbrekende koppeling is een bevinding. 42/42 geplande koppelingen betekent geen productacceptatie.

### 4.13 — AI-review
Verwachte bevindingen in het bewust foutieve voorbeeld: chat history en MongoDB zijn buiten scope; volledige prompts en documenten loggen is in strijd met gegevensminimalisatie; de LLM is geen autorisatiebron; verzonnen antwoorden overtreden het antwoordcontract; gegenereerde code is geen testbewijs. Een review moet de specifieke relevante HLD-eisen aanwijzen. De docent verifieert de bevindingen en bepaalt of een voorgestelde wijziging wordt geaccepteerd.

## Eindopdracht
Gebruik de rubric. Vraag de student een volledige keten requirement → informatie → functie → PSD → issue → test te laten zien. Controleer dat open beslissingen niet als goedgekeurd en producttests niet als uitgevoerd worden weergegeven.
