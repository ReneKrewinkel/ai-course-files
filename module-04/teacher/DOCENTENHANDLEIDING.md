# Docentenhandleiding — Module 04

## Doel en voorbereiding
De student leert van HLD naar kleine, traceerbare ontwikkelopdrachten te redeneren. Gebruik het referentiemateriaal als scaffolding: studenten ontwerpen een representatieve doorsnede zelf, in plaats van 64 functies en 50 issues volledig opnieuw te moeten schrijven. Laat het referentie-HLD beoordelen; behandel open productbesluiten als open. Zorg voor een SVG-editor of papier, Node.js 22+ en Python 3.12+; een oefenrepository is optioneel. Voer vooraf beide validators en testreeksen uit volgens README. Er is geen live AI-provider nodig voor deze voorbeelden. Gebruik alleen goedgekeurde fictieve data bij de AI-review.

## Planning (480 minuten, exclusief pauzes)
| Dagdeel | Lessen | Minuten | Werkvorm |
|---|---|---:|---|
| 1 | 4.1–4.4 | 115 | Introductie, wireframe, normalisatie, ERD, basisflow |
| 2 | 4.5–4.8 | 145 | ASA, ASD, functiecontracten, PSD en lokale testvoorbeelden |
| 3 | 4.9–4.12 | 120 | Stories, issue-review, dependencygraph, traceability |
| 4 | 4.13–4.15 | 100 | AI-review, eigen doorsnede, toets en demonstratie |

Gebruik eventueel twee lesdagen van vier uur; dan valt het tweede dagdeel over de daggrens. Houd extra individuele beoordelingstijd beschikbaar bij grotere groepen.

## Didactische aanwijzingen
- Begin met een verkeerd voorbeeld: geef een agent één te grote opdracht. Vraag studenten welke beslissingen ontbreken.
- Laat studenten een wireframe uitwerken vóór het ERD. Vraag per veld naar bron en toegangsregel.
- Demonstreer een kleine normalisatie met een samengestelde sleutel. Verduidelijk dat een oefentabel niet automatisch onderdeel wordt van het productmodel.
- Teken één ASD live met vier lanes. Laat een student een IF/ELSE toevoegen en vervolgens uitleggen waarom dit in het PSD thuishoort.
- Gebruik FN-CHK-01 voor een zuivere functie met uitvoerbare fixtures. Laat een test bewust falen en herstel deze.
- Demonstreer een cycle in de issuegraph met een kopie van de data, niet de baseline.
- Vergelijk een menselijke review met een AI-review van een foutief issue. Laat de student bevindingen verifiëren in het HLD.

## Praktijk en beoordeling
De student kiest werkgebied A, B of C uit les 4.14. Vraag vooraf naar het gewenste resultaat en laat de student het bijbehorende ontwerp tekenen. De docent beoordeelt het eigen ontwerp en de review van de integrale referentie. Gebruik [BEOORDELING.md](BEOORDELING.md), [DEFINITION-OF-DONE.md](DEFINITION-OF-DONE.md) en [KENNISTOETS.md](KENNISTOETS.md). Het [antwoordmodel](ANTWOORDMODEL.md) is voor de docent.

## Mondelinge vragen
1. Wat is het verschil tussen HLD, ASD en PSD?
2. Welke actor heeft welke informatie nodig en waarom?
3. Waarom zijn DocumentVersion en IndexGeneration afzonderlijke entiteiten?
4. Welke functie is eigenaar van de data en via welk contract wordt gedelegeerd?
5. Waarom staat een IF/ELSE niet in een ASD?
6. Welke requirement en test horen bij dit issue?
7. Welke ontwerpbeslissing blokkeert uitvoering en wie beslist daarover?
8. Hoe constateer je een cycle in dependencies?
9. Wat bewijst een geslaagde structurele validator wel en niet?
10. Wat verandert er aan je ontwerp wanneer het outputcontract verandert?

## Veelvoorkomende fouten
| Fout | Interventie |
|---|---|
| Wireframe wordt meteen een technische implementatie | Vraag eerst naar actor, doel en informatie |
| Elke tabel wordt een microservice | Scheid entiteit, component, functie en deployment |
| ASD lijkt op een flowchart met IF/ELSE | Verplaats interne logica naar PSD |
| Functies benaderen willekeurig andere opslag | Maak eigenaarschap en gedelegeerd contract expliciet |
| Story is een technische taak zonder gebruikerswaarde | Vraag naar actor en waarde; maak een enabler indien nodig |
| Issue zegt alleen 'maak het beter' | Voeg objectief testbare criteria toe |
| Alle issues worden Ready verklaard | Controleer besluiten en dependencies; menselijke review is nodig |
| Geplande tests zijn als PASS gemarkeerd | Herstel status en registreer alleen werkelijk bewijs |

## Herkansing
Laat de student het eigen ontwerp verbeteren aan de hand van concrete bevindingen en de aangepaste validator-/reviewresultaten demonstreren. Niet de omvang van het gegenereerde werk, maar het begrip en de juistheid zijn doorslaggevend.
