# Validatie — Module 02

## Uitgevoerd bij het samenstellen van dit pakket

| Controle | Resultaat |
|---|---|
| JavaScript offline tests (Node.js 22.16.0) | 25/25 geslaagd |
| Python offline tests (Python 3.13.5, unittest) | 25/25 geslaagd |
| JavaScript syntax (`node --check`) | Alle meegeleverde JS-bestanden geslaagd |
| Python compilecontrole (`compileall`) | Alle meegeleverde Python-bestanden geslaagd |
| JSON-bestanden en JSON/HTTP-voorbeelden | Geldig geparsed |
| JavaScript/Python outputcontract en instructies | Identiek |
| Codebestanden in het hoofdlesdocument | Volledige broncode komt overeen met meegeleverde bestanden |
| SVG XML-validatie | 24/24 geslaagd |
| SVG-rasterisatie | 24/24 geslaagd |
| Relatieve afbeeldings- en bestandsverwijzingen | Gecontroleerd |
| ZIP-integriteit | Gecontroleerd na aanmaak |

Zie [JavaScript-testuitvoer](validation/javascript-tests.txt) en [Python-testuitvoer](validation/python-tests.txt) voor de daadwerkelijke offline testresultaten. De tests voeren pure functies en gesimuleerde ketens uit; dit zijn geen live integratietests.

## Niet uitgevoerd / nog te verifiëren in de lesomgeving

- Geen live Docker/Qdrant-container gestart: Docker is niet beschikbaar in de exportomgeving. De voorgestelde Qdrant-imageversie en REST-requests zijn niet daadwerkelijk tegen een draaiende server uitgevoerd.
- Geen betaalde of externe OpenAI-aanroepen uitgevoerd; modeltoegang, SDK/API-compatibiliteit, embeddings, generation, quota en echte antwoordkwaliteit blijven te testen.
- Geen volledige npm- of pip-installatie vanaf de externe package-index. De meegeleverde dependencybestanden bevatten versiebereiken. Leg voor gebruik de exacte geïnstalleerde versies vast (npm lockfile en Python constraints/freeze).
- De scores, voorbeeldantwoorden en terminalvoorbeelden in de lesstof zijn illustratief, behalve expliciet berekende fictieve vectorscores. De live evaluatieresultaten en acceptatiedrempels zijn niet als behaald geregistreerd.
- Het project is een lokale proof-of-concept zonder authenticatie, documentniveau-autorisatie, atomaire versieactivatie of automatische verwerking van verwijderde bestanden. De export wijzigt het bestaande Docusaurus-project niet.

## Gemaakte ontwerpkeuzes

De vorige module 2 en de vernieuwde module 1 zijn als uitgangspunt genomen. De module houdt 12 uur studiebelasting, gebruikt REST zonder een extra RAG-framework, deelt dezelfde fictieve NovaTech-bronnen over beide talen, gebruikt afzonderlijke Qdrant-collections en werkt de eerdere interactieve onderdelen uit als statische werkbladen. Het cursusdocument is bijgewerkt naar 14 modules. Het vakantiebeleid begint bij 28 dagen en wordt tijdens het experiment gewijzigd naar 30. De evaluatieset is uitgebreid naar 12 vragen en de onderwijsnorm naar 8/9 Hit Rate@3; dit zijn voorgestelde, niet gemeten acceptatie-eisen. De illustraties zijn nieuw getekende SVG's zonder externe afbeeldingen of fonts.
