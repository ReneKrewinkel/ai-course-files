# Docentenhandleiding — Module 02

## 2.18 — Didactische doelstelling

In module 1 leerden studenten een bestaand taalmodel vanuit een eigen applicatie gebruiken. In module 2 ligt het zwaartepunt op de kennisvoorziening en de kwaliteit van de informatie die naar een model wordt verstuurd. De docent moet voorkomen dat studenten uitsluitend een kant-en-klare RAG-library installeren zonder te begrijpen hoe vectoren, chunking, retrieval en context assembly werken.

Begin daarom met fictieve vectors en een echte Qdrant-query zonder AI-provider. Laat studenten eerst de score voorspellen en daarna meten. Pas wanneer dit principe duidelijk is, introduceren we embeddings van een echt model. Laat retrieval afzonderlijk testen voordat generation wordt toegevoegd. Gebruik daarbij altijd voorbeelden van zwakke of ontbrekende informatie.

Een student die het codevoorbeeld kan uitvoeren maar niet kan uitleggen waarom een geldig bron-ID onvoldoende is, heeft het belangrijkste leerdoel nog niet bereikt.

## 2.19 — Voorgestelde lesplanning

| Dagdeel | Inhoud | Minuten |
|---|---|---:|
| 1 — Understand | Lessen 2.1–2.5: RAG, vectoren, embeddings, similarity, database | 180 |
| 2 — Experiment | Lessen 2.6–2.9: Qdrant installeren, API-playground, embeddings en chunking | 160 |
| 3 — Implement | Lessen 2.10–2.12: ingestion, retrieval, context en generation | 180 |
| 4 — Validate & explain | Lessen 2.13–2.16: security, eindopdracht, evaluatie en toets | 200 |
| | **Totaal** | **720** |

Dit is twaalf uur actieve studietijd. De dagdelen zijn bewust niet allemaal even lang. Plan pauzes en aanvullende individuele uitleg apart. Bij een groep die Docker of de API nog niet werkend heeft, is extra voorbereidingstijd verstandig. De student schrijft de documentatie tijdens de eindopdracht en testregistratie.

## 2.20 — Docentvoorbereiding

Controleer vóór de les de actuele modeltoegang van het API-project, facturering, gebruikslimieten, SDK-compatibiliteit, Qdrant-image, lokale port mapping en het functioneren van beide talen. Laat studenten geen echte bedrijfsdata gebruiken. Installeer de dependencies op een schone oefenomgeving en registreer de exacte versies. Controleer ook de SVG-illustraties in de gebruikte Markdown-viewer.

Voer vooraf in beide talen de volgende handelingen uit: offline tests, playground, embeddingdemo, volledige ingestion, zoekapplicatie, volledige RAG-applicatie, wijziging 28 naar 30, herstel na een technische fout en evaluatie. Gebruik het model en de versie die de studenten ook gaan gebruiken. De export bevat geen claim dat deze live controles al zijn geslaagd.

Voor studenten zonder API-toegang kunnen de vectorberekeningen, playground, chunking, document reader, bronvalidatie en tests met fictieve services worden uitgevoerd. De echte embedding- en generatie-integratie blijft dan BLOCKED. Voor de volledige voortgangsmeting M02 moet uiteindelijk een werkende integratie worden gedemonstreerd.

## 2.21 — Klassikale demonstraties

| Demonstratie | Doel |
|---|---|
| Fictieve 3D-vectoren vergelijken | Dimensies en cosine similarity begrijpen |
| Qdrant playground met top-k 3 | Top-k betekent maximaal aantal, niet gegarandeerd relevant |
| Threshold verhogen naar 0,7 | Zwakke resultaten uitsluiten |
| Payloadfilter toevoegen | Vector search combineren met gewone selectie |
| Dezelfde zoekvraag parafraseren | Semantic search zichtbaar maken |
| Chunking ABCDEFGHIJ met overlap | Functiecontract en stapgrootte begrijpen |
| Herindexeren 28 → 30 | Verschil tussen bronbestand en index zichtbaar maken |
| Retrieval zonder generatie uitvoeren | Zoekfouten isoleren |
| S1 laten verwijzen naar 1500 euro, antwoord 2500 | Contractvalidatie is geen groundedness |
| Database stoppen | Technische fout onderscheiden van ontbrekende kennis |
| Een unit test laten mislukken | Objectieve validatie demonstreren |

### Live demonstratie — Een nieuwe beleidsregel

Maak tijdens de les `07-remote-working.md`:

```markdown
# Thuiswerken

Iedere medewerker mag volgens de fictieve regeling maximaal
3 dagen per week thuiswerken. Dit wordt vooraf afgestemd
met de teamleider. Iedere medewerker heeft een bedrijfslaptop.
```

Vraag eerst naar thuiswerken voordat het document is geïndexeerd. Indexeer het document in beide collecties. Stel een letterlijke vraag en een parafrase. Verander vervolgens 3 naar 2 dagen. Voer de herindexering opnieuw uit. Controleer of de Knowledge Assistant de nieuwe informatie gebruikt en de juiste bron vermeldt.

Bespreek wat er gebeurt wanneer de database na de verwijderstap maar vóór de upsert uitvalt. Laat studenten een veilige ontwerpverbetering voorstellen zonder al een productieversie te bouwen. Herstel na afloop de oorspronkelijke dataset, bijvoorbeeld door eerst de tijdelijke bron leeg te maken, beide oefencollecties opnieuw te indexeren en dan het bestand te verwijderen.

## 2.22 — Veelvoorkomende problemen

| Probleem | Onderzoek of oplossing |
|---|---|
| Docker-daemon niet bereikbaar | Start Docker en controleer `docker info` |
| Poort 6333 bezet | Controleer bestaande containers of kies een andere lokale poort en pas de configuratie aan |
| Qdrant-URL werkt niet | Controleer port mapping en containerstatus |
| Collectionconfiguratie wijkt af | Controleer model en dimensies; maak een nieuwe oefencollectie in plaats van gegevens ongecontroleerd te wissen |
| Qdrant meldt verkeerde vectorlengte | Controleer `EMBEDDING_DIMENSIONS` en het model |
| OpenAI geeft 401 | Controleer key en projecttoegang zonder sleutel te tonen |
| OpenAI geeft 429 | Controleer quota, facturering en aanvraaglimieten |
| Model niet beschikbaar | Kies een ondersteund model dat in je API-project beschikbaar is |
| Python kan package niet vinden | Activeer juiste virtual environment, installeer requirements |
| JavaScript kan package niet vinden | Voer `npm install` uit in de juiste directory |
| Er komen nul resultaten terug | Inspecteer collection, embeddingmodelfilter, threshold en zoekvraag |
| Oude tekst blijft terugkomen | Controleer het bronbestand, beide collections, de laatste ingestion en payload |
| Niet-relevante bronnen komen terug | Onderzoek threshold, top-k, chunking en model; beoordeel de werkelijke context |
| Geldige JSON met fout antwoord | Voer groundedness- en correctheidsbeoordeling uit |
| Bron-ID afgekeurd | Controleer context en responsecontract; verzin geen vervangende bron |
| Herindexering mislukt halverwege | Registreer fout; herstel de volledige oefenindex vanuit originele documenten |

## 2.23 — Beoordelingscriteria

| Categorie | Weging |
|---|---:|
| Theoretische kennis | 20% |
| Ingestion en Qdrant | 20% |
| Retrieval en generation | 25% |
| Validatie, security en evaluatie | 20% |
| Codebegrip en architecturale toelichting | 15% |

De docent beoordeelt iedere categorie op een schaal van 1 tot 10. De eindbeoordeling is het gewogen gemiddelde:

```text
eindcijfer = 0,20 × theorie
           + 0,20 × ingestion
           + 0,25 × retrieval/generation
           + 0,20 × validatie/evaluatie
           + 0,15 × codebegrip
```

Bij een cijfer van 5,5 of hoger is het cijfer voldoende, maar alleen wanneer ook alle harde acceptatievoorwaarden zijn behaald. De kennistoets moet afzonderlijk zijn behaald. De docent kan fouten laten herstellen en de student een gerichte hertoets laten uitvoeren.

## 2.24 — Beoordelingsrubric

| Onderdeel | Onvoldoende | Voldoende | Goed |
|---|---|---|---|
| RAG-begrip | Verwisselt retrieval en generation | Kan beide processen uitleggen | Kan gevolgen van fouten in de keten analyseren |
| Vectoren en embeddings | Kent begrippen niet | Begrijpt dimensies en overeenkomst | Kan modelcompatibiliteit en numerieke vergelijking uitleggen |
| Qdrant | Database en points werken niet | Collection en payload correct | Kan query, filter en configuratie onderbouwen |
| Chunking | Onjuiste grenzen of oneindige lus | Correcte size, overlap en tests | Vergelijkt strategieën en verklaart gevolgen |
| Ingestion | Bronnen ontbreken of dupliceren | Zes documenten correct geïndexeerd | Begrijpt update- en herstelbeperkingen |
| Retrieval | Geen bruikbare zoekfunctie | Verwachte bronnen worden gevonden | Onderbouwt instellingen met meetresultaten |
| Generation | Vrije of onbruikbare output | Geldig gestructureerd antwoord | Kan ontbrekende of tegenstrijdige context analyseren |
| Bronvalidatie | Verzinbare of niet-gecontroleerde bronnen | Alleen geldige bron-ID's | Onderscheidt bronreferentie en feitelijke onderbouwing |
| Testen | Geen aantoonbare tests | Offline en verplichte live tests uitgevoerd | Analyseert fouten met duidelijke evidence |
| Security | Geheimen of vertrouwelijke data onbeschermd | Fictieve data, lokale Qdrant en veilige configuratie | Kan trust boundaries en aanvullende maatregelen uitleggen |
| Documentatie | Niet installeerbaar zonder hulp | Werking en installatie beschreven | Andere ontwikkelaar kan installatie en tests herhalen |
| Mondeling | Kan eigen code niet uitleggen | Begrijpt hoofdverantwoordelijkheden | Kan keuzes, alternatieven en beperkingen onderbouwen |

## 2.25 — Harde acceptatievoorwaarden

De volgende voorwaarden gelden voor het basiscurriculum. Ze worden door de docent gecontroleerd. De normen zijn bewust beperkt tot de kleine fictieve dataset en betekenen niet dat het systeem productierijp is.

- [ ] De kennistoets is behaald met minimaal 15/20.
- [ ] De JavaScript- en Python-applicaties werken in de lokale oefenomgeving.
- [ ] Alle 25 meegeleverde offline tests slagen per implementatie.
- [ ] De zes oefendocumenten zijn volledig geïndexeerd in beide collections.
- [ ] Herindexering van de vakantiedagen is succesvol aangetoond.
- [ ] Alle 24 verplichte testscenario's zijn uitgevoerd en geregistreerd per taal; mislukte vereiste controles zijn opgelost of opnieuw getest volgens de docent.
- [ ] Bij de standaard of gedocumenteerde gekozen instellingen is Hit Rate@3 minimaal 8/9 voor de negen bekende vragen, per taal.
- [ ] Alle negen bekende vragen bevatten bij eindacceptatie het juiste kernfeit en een ondersteunende bron, per taal.
- [ ] Alle drie onbekende evaluatievragen worden correct als onvoldoende context afgehandeld, per taal.
- [ ] Ongeldige referenties worden nooit geaccepteerd in de verplichte negatieve tests.
- [ ] Geen API-keys of ongeautoriseerde gegevens zijn gepubliceerd.
- [ ] De README, testregistratie en evaluatie zijn beschikbaar.
- [ ] De student kan de eigen applicatie zelfstandig toelichten.

De drempel van 8/9 vervangt de eerdere norm van 5/6 uit de oorspronkelijke module. De grotere evaluatieset bevat extra vragen over opleiding, security en ontbrekende persoonlijke gegevens. Wanneer de vereiste score met de standaardinstelling niet wordt bereikt, analyseert de student het probleem. De gekozen instellingen moeten in beide implementaties consistent zijn en worden gedocumenteerd. Bij een hardnekkige provider- of retrievalbeperking bepaalt de docent of aanvullende analyse, herontwerp of hertoets nodig is; er wordt geen fictief geslaagd resultaat geregistreerd.

## 2.26 — Mondelinge beoordeling

De student demonstreert de applicatie en legt gedurende minimaal vijf minuten zelfstandig uit hoe deze werkt. De docent kiest minimaal zes vragen uit de onderstaande lijst en vraagt door op de gemaakte keuzes.

1. Wat is het verschil tussen RAG en fine-tuning?
2. Waarom gebruiken we twee verschillende soorten AI-modellen?
3. Waarom moeten de vraag- en documentembeddings hetzelfde model gebruiken?
4. Wat is het verschil tussen een dimensie en de lengte van een vector?
5. Waarom is een similarity-score geen betrouwbaarheidspercentage?
6. Wat is een point en welke informatie staat in de payload?
7. Waarom maken we chunks en wat is overlap?
8. Wat gebeurt er wanneer de chunk size kleiner wordt?
9. Waarom indexeren we documenten vóór een gebruiker een vraag stelt?
10. Wat gebeurt er bij herindexering van een gewijzigd document?
11. Wat gebeurt er wanneer een bronbestand uit de directory wordt verwijderd?
12. Wat is het verschil tussen top-k, threshold en filter?
13. Waarom genereren we geen antwoord als retrieval geen resultaten heeft?
14. Waarom kan een geldige bronreferentie nog steeds bij een foutief antwoord staan?
15. Waarom is een technische fout niet hetzelfde als ontbrekende kennis?
16. Wat meet Hit Rate@K en wat meet deze metric niet?
17. Waarom zijn de offline tests onafhankelijk van de AI-provider?
18. Waarom is de lokale Qdrant-configuratie niet geschikt voor productie?
19. Wat gebeurt er wanneer we het embeddingmodel vervangen?
20. Welke onderdelen van deze applicatie moeten in module 3 explicieter worden ontworpen?

De docent mag de student een kleine wijziging in één functie laten uitvoeren of een testscenario laten toevoegen. De student hoeft niet alle code uit het hoofd te kennen. Begrip van verantwoordelijkheden, gedrag en validatie is doorslaggevend.
