# Docentenhandleiding — Module 08

## Doel

De student moet begrijpen dat de kwaliteit van een agentic ontwikkelproces begint bij het expliciet maken van de juiste expertise. De student hoeft niet alle 21 referentie-Skills uit het hoofd te kennen. Hij moet één Skill zelf kunnen ontwerpen, de relatie met het ontwerp begrijpen, regels kunnen toetsen en weten welke beslissingen bij de mens blijven. Module 08 gaat over het ontwerp van instructies; de feitelijke effectiviteit van instructies wordt pas in module 09 geëvalueerd.

## Voorbereiding

1. Controleer Node.js 20+ en Python 3.12+ op alle werkstations. Python kan als python3 beschikbaar zijn. Er zijn geen externe dependencies vereist voor de referentievalidators.
2. Pak het ZIP-bestand uit op een lokale oefenlocatie. Laat iedere student een kopie van de referentiebibliotheek gebruiken. Neem desgewenst de module-07 Skill Matrix en module-04 backlog door.
3. Draai `node examples/javascript/validate-library.mjs` en `python examples/python/validate_library.py`. Beide moeten 21 Skills en 50 issues herkennen.
4. Draai de unit tests volgens les 8.13. Bewaar daadwerkelijke output. De meegeleverde logs zijn bewijs van de exportomgeving, niet van de studentomgeving.
5. Open een van de SVG's en de S12-documenten. Gebruik de volledige brontekst of Docusaurus; de interactieve labs zijn simulaties en doen geen externe calls.
6. Maak het verschil tussen een studentkopie, de originele baseline en een werkelijk productproject zichtbaar. Stel geen echte credentials beschikbaar voor de lokale opdrachten.

## Tijdschema (8 uur netto)

| Blok | Lessen | Minuten | Werkvorm en resultaat |
|---|---|---:|---|
| 1 — Specificeren | 8.1–8.4 | 115 | Demonstratie S12; student maakt metadata, scope en vier normatieve regels. |
| 2 — Contract en proces | 8.5–8.8 | 125 | Contracten ontwerpen; stopgevallen; contextselectie; JS/Python Unicode-demo. |
| 3 — Integratie en security | 8.9–8.12 | 130 | RAG-gates, MCP-preview, n8n-review en conflictregister. |
| 4 — Validatie en overdracht | 8.13–8.16 | 110 | Lokale validators, negatieve test, bewijs, handoff en kennistoets. |
| | Totaal | 480 | Pauzes niet inbegrepen. |

Verdeel de blokken desgewenst over twee dagdelen of twee lesdagen. De student maakt de Skill tijdens de lessen en rondt die in les 8.15 af. De 30 minuten van de eindopdracht zijn niet bedoeld om vanaf nul een volledige library te schrijven. Plan mondelinge beoordeling tijdens het werken; de laatste vijftien minuten zijn voor toets en afronding. Grotere groepen kunnen de individuele mondelinge beoordeling verspreiden over de lesblokken of een later regulier beoordelingsmoment gebruiken.

## Demonstraties

| Moment | Demonstratie | Vraag aan student |
|---|---|---|
| 8.1 | Vergelijk kandidaat S12 met SKILL.md. | Wat is nieuw ontwerpwerk? |
| 8.2 | Ongeldige metadata in een kopie. | Welke standaardregel wordt overtreden? |
| 8.4 | Herschrijf "write secure code" naar een concreet verbod. | Hoe toon je naleving aan? |
| 8.6 | ISS-002: open Q-001. | Waarom is BLOCKED juist gedrag? |
| 8.7 | Selectiebudget verlagen. | Welke context is noodzakelijk? |
| 8.8 | Unicode-test bewust laten mislukken. | Welke eigenschap van de taal speelt hier een rol? |
| 8.10 | Geldige en ongeldige toolrequest. | Preview of echte protocoltest? |
| 8.12 | Onvertrouwde instructie in context. | Waar ligt de vertrouwensgrens? |
| 8.13 | Wijzig een normatieve regel zonder contractwijziging. | Welke structurele checks zien het verschil? |
| 8.14 | Evidence met verkeerde revisie. | Waarom mag de agent niet zelf de scope wijzigen? |

## Differentiatie

Een beginnende student kiest S12 en gebruikt de pure chunker. Een gevorderde student kiest S14 of S15 en ontwerpt aparte scope- en bronfixtures. Voor studenten die eerder MCP/n8n hebben uitgevoerd: laat S18 of S19 extra uitwerken met read-only testdata en aparte protocol-/runtimeplannen, zonder live externe actie te eisen. Een student zonder werkende AI-provider kan alle verplichte opdrachten uitvoeren; voor optionele modeldemonstraties gebruikt de docent een geïsoleerde read-only omgeving.

## Beoordelingsaanpak

Controleer een echte bron-ID, de juiste metadata, concrete normatieve regels, scope, procedures en gates. Laat de student een negatieve test zelf uitvoeren. Vraag om de werkelijke command output, niet alleen een afbeelding van een groene badge. Gebruik het antwoordmodel en de rubric. Houd de conceptstatus in stand. Behandel een geslaagde structurele validator niet als bewijs dat een agent de regels volgt. Bij een beveiligingsafwijking moet de student het probleem herstellen voordat de module wordt afgerond.

## Veelvoorkomende problemen

| Probleem | Uitleg en aanpak |
|---|---|
| Skill-parser geeft HEADER_FORMAT | Controleer de beperkte cursusfrontmatter. Andere geldige YAML kan door de cursusparser worden geweigerd. Gebruik voor algemene validatie een volledige parser. |
| RULE_MISMATCH | Markdown en JSON hebben niet dezelfde normatieve regel. Vergelijk exact en review de wijziging. |
| REVISION_DIGEST | De vaste referentie is gewijzigd. Werk in studentkopie of gebruik de losse Skill-validator; wijzig geen hashes om een ongecontroleerde verandering te verbergen. |
| DEPENDENCY_CYCLE / CYCLE | Een dependency verwijst direct of indirect terug. Ontwerp de verantwoordelijkheden opnieuw. |
| BLOCKED | Dit kan een correct resultaat zijn; lees redenen. Verwijder geen vereiste gate om groen te krijgen. |
| Geen MCP-SDK beschikbaar | De oefeningen zijn lokaal en hebben geen SDK nodig. Echte protocoltests blijven gepland. |
| npm install Docusaurus mislukt | Gebruik de standalone Markdown- of offline HTML-versie en voer de lokale code uit. |

## Volgende module

Module 09 valideert effectiviteit van Skills via baseline- en Skill-runs, positieve en negatieve gevallen, herhaling, variatie en regressies. De student levert hiervoor een testplan aan. Module 10 organiseert de library als professioneel GitHub-framework. Module 11 gebruikt het framework voor gecontroleerde issue-uitvoering. In module 08 worden die fases niet vooruitgelopen.
