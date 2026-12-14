# Beoordeling — Module 03

## Weging

| Onderdeel | Weging |
|---|---:|
| Probleem, scope en stakeholders | 15% |
| Requirements en acceptatiecriteria | 20% |
| Architectuur, componenten, contracten en dataflows | 25% |
| Security en risicoanalyse | 15% |
| Teststrategie, traceability en review | 15% |
| Mondelinge toelichting | 10% |
| **Totaal** | **100%** |

Bereken het eindcijfer als de gewogen som van de deelcijfers (1–10). Voorbeeld: 7, 7, 8, 6, 7, 7 geeft 7,10. Voorgestelde cesuur: minimaal 5,5 vóór afronding, minimaal 15/20 op kennistoets, en alle verplichte acceptatievoorwaarden. De docent bepaalt het uiteindelijke beoordelingsbeleid.

## Rubric

| Onderdeel | Onvoldoende | Voldoende | Goed |
|---|---|---|---|
| Probleem/scope | Oplossing zonder analyse; scope onduidelijk | Probleem, doel, stakeholders, grenzen en aannames expliciet | Toetsbare waarde; onderbouwde prioriteiten en open vragen |
| Requirements | Vage of ontbrekende eisen; IDs niet consistent | Stabiele IDs en toetsbare criteria; positief en negatief | Sterke afbakening, foutscenario's, meetcondities, wijzigingen traceerbaar |
| Architectuur | Onlogische componenten, onduidelijke gegevensgrenzen | Samenhangend context-, logisch en deploymentontwerp | Duidelijke afhankelijkheden, failure modes, afgewogen alternatieven |
| Contracten/dataflows | Tegenstrijdige of ontbrekende contracten | Geldige schemas, businessregels, consistente lifecycle | Invarianten, concurrency, retries en herstel overtuigend uitgewerkt |
| Security | Geen betrouwbare autorisatie of gegevensbeleid | Auth, permissions, scope en egress expliciet | Negatieve cases, audit, racevensters en restrisico's verantwoord |
| Teststrategie | Tests niet herleidbaar of verzonnen PASS | Requirement-koppelingen compleet; teststatus eerlijk | Representatieve metrics, recovery- en securitytests met concrete fixtures |
| Review | AI-uitvoer blind geaccepteerd | Structurele checks en menselijke review; open punten | Bevindingen onderbouwd en gecontroleerd verwerkt |
| Mondeling | Kan eigen ontwerp niet uitleggen | Begrijpt kernkeuzes en datastromen | Kan alternatieven en foutscenario's zelfstandig verdedigen |

De onderdelen Architectuur en Contracten/dataflows vormen samen één gewogen categorie; Teststrategie en Review vormen eveneens één categorie.

## Verplichte acceptatievoorwaarden

- [ ] Alle twintig HLD-secties zijn aanwezig en inhoudelijk behandeld.
- [ ] De 42 baseline-requirements zijn traceerbaar of wijzigingen expliciet verantwoord.
- [ ] Geen onopgeloste kritieke ontwerpfouten of ongecontroleerde securitytegenstrijdigheden.
- [ ] Productie- en implementatieblokkerende open vragen zijn expliciet geregistreerd; geen onterecht groen licht.
- [ ] Ontwerpchecks en offline oefentests uitgevoerd en resultaten vastgelegd.
- [ ] Geen verzonnen goedkeuring, benchmark of producttestbewijs.
- [ ] Kennistoets ≥ 15/20.
- [ ] Student kan eigen ontwerp uitleggen; menselijke review uitgevoerd.

## Beoordelingsformulier

Student: ....................................  Datum: ..................

Ontwerpversie / commit: ................................................

| Categorie | Cijfer | Gewicht | Gewogen bijdrage | Opmerking |
|---|---:|---:|---:|---|
| Probleem, scope en stakeholders | | 0,15 | | |
| Requirements | | 0,20 | | |
| Architectuur en contracten | | 0,25 | | |
| Security en risico | | 0,15 | | |
| Validatie en review | | 0,15 | | |
| Mondeling | | 0,10 | | |
| Eindcijfer | | 1,00 | | |

Kennistoets: .... / 20. Verplichte voorwaarden: voldaan / niet voldaan.

Besluit: voldoende voor module 3 / herstel vereist. Dit is geen productieacceptatie.
