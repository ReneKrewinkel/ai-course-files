# Validatieverslag — module 04

## Uitgevoerde controles

| Controle | Resultaat |
|---|---|
| JavaScript Node.js 22.16.0 unit tests | 75/75 geslaagd |
| Python 3.13.5 unit tests | 75/75 geslaagd |
| JavaScript syntax / Python compile | Geslaagd |
| Structurele planvalidator JavaScript | 42 requirements, 50 issues, 64 functies; geslaagd |
| Structurele planvalidator Python | 42 requirements, 50 issues, 64 functies; geslaagd |
| Topologische planning | 17 uitvoeringsgolven, geen harde dependencycycle |
| JSON parsing | 23/23 bestanden geslaagd |
| SVG XML parsing en rasterisatie | 44/44 geslaagd (waarvan 38 module-04-illustraties) |
| Relatieve Markdown-links buiten codeblokken | 449/449 gevonden |
| Baseline vergelijking met module-03-bron | 32/32 bestanden byte-identiek |
| Lesstructuur | 15/15 lessen aanwezig |
| ZIP-integriteit | Gecontroleerd bij export |

## Bewijs
- [JavaScript tests](validation/javascript-tests.txt)
- [Python tests](validation/python-tests.txt)
- [JavaScript planvalidatie](validation/javascript-plan-validation.txt)
- [Python planvalidatie](validation/python-plan-validation.txt)
- [JavaScript planning](validation/javascript-planning.txt)
- [Python planning](validation/python-planning.txt)

## Grenzen

De 150 uitgevoerde tests betreffen lokale oefencode, functiecontracten en structurele planvalidatie; het zijn geen producttests van Knowledge Assistant v1.0. Alle 42 oorspronkelijke producttests blijven `NOT_EXECUTED`. Alle issues zijn voorstellen. De structurele koppelingen bewijzen niet automatisch dat elk ontwerp inhoudelijk correct is. Open HLD-vragen en nieuwe API- en concurrencyvoorstellen vereisen menselijke beoordeling. Er zijn geen echte GitHub-issues aangemaakt en geen externe AI-, Qdrant- of authenticatieservices aangeroepen. SVG-rasterisatie controleert technische leesbaarheid, niet de semantische juistheid van elk diagram. De lesplanning van acht uur veronderstelt gebruik van de meegeleverde referentie en uitvoering van een representatieve doorsnede. De oorspronkelijke Educom-bronpagina kon niet opnieuw rechtstreeks worden geverifieerd; de ASD-regels volgen de eerder afgesproken methodiek en de cursusconventies zoals uitgelegd in de hoofdtekst. Geen Docusaurus-build of live AI-review uitgevoerd.
