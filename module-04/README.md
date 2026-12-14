# AI & Agentic Software Development — Module 04

**Functionele decompositie, User Stories & Issues** | 8 uur | Voortgangsmeting M03

Open [MODULE-04.md](MODULE-04.md) voor de volledige lesstof. Alle illustraties zijn lokaal opgeslagen als SVG; gebruik een Markdown-viewer die relatieve afbeeldingen ondersteunt. De referentie is zelfstandig bruikbaar en bevat een ongewijzigde kopie van de module-03-HLD-baseline.

## Inhoud
| Map | Doel |
|---|---|
| `svg/` | Illustraties, wireframes, ERD, ASD en PSD |
| `baseline/` | HLD, requirements, contracten, ADR's en geplande tests uit module 03 |
| `reference/` | ASA, functiecatalogus, informatiemodel, stories, issues, planning en traceability |
| `examples/` | Lokale JavaScript/Python-voorbeelden, tests en fixtures |
| `templates/` | Invulbare ontwerp- en reviewwerkbladen |
| `teacher/` | Handleiding, toets, antwoordmodel, rubric en DoD |
| `validation/` | Uitgevoerde lokale controles |

## Voorbeeldcode uitvoeren
Geen externe packages, API-key, Docker of Qdrant nodig voor de lokale ontwerpvoorbeelden. Gebruik Node.js 22 of hoger en Python 3.12 of hoger.

JavaScript (vanuit de hoofdmap):
```bash
cd examples/javascript
npm test
npm run validate
npm run plan
```

Python (vanuit de hoofdmap):
```bash
cd examples/python
python -m unittest discover -v
python validate_plan.py
python plan.py
```

Een succesvolle plancontrole betekent dat de structurele koppelingen in het voorstel kloppen. Het is geen bewijs dat productfunctionaliteit is geïmplementeerd of dat de voorgestelde ontwerpen zijn goedgekeurd. De voorbeeldfuncties werken met fictieve fixtures; zij vormen geen productie-implementatie. De issue-ID's zijn lokale cursus-ID's, geen geregistreerde GitHub-nummers.

## Referentie
- [HLD-baseline](baseline/reference/HLD.md)
- [Functiecatalogus](reference/FUNCTION-CATALOG.md)
- [Backlog](reference/BACKLOG.md)
- [Planning](reference/PLANNING.md)
- [Traceability](reference/TRACEABILITY.md)
- [Docentenhandleiding](teacher/DOCENTENHANDLEIDING.md)
- [Validatie](VALIDATION.md)

Status: onderwijsreferentie, PROPOSED. Open ontwerpvragen moeten worden beoordeeld door bevoegde personen. Zie de hoofdtekst voor de betekenis van ASA, ASD en PSD in deze cursus.
