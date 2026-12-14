# Docentenhandleiding — Module 06

## Didactisch doel

De student leert orkestratie te ontwerpen vóór het bouwen van nodes. Behandel n8n als een uitvoerbare proceslaag, niet als vervanging voor het HLD, de ASD’s, PSD’s of business rules. Laat steeds uitleggen waarom een stap deterministisch, AI-gestuurd of menselijk is.

## Voorbereiding

1. Controleer Docker Compose en de vastgelegde n8n-image. Start de omgeving met unieke lokale secrets. Controleer beide health-endpoints en het n8n-account.
2. Importeer de 21 workflows op de werkelijk gekozen n8n-versie en controleer eventuele wijzigingen in nodeparameters. Bind WF-12B aan WF-12, WF-11 aan WF-10 en configureer de reviewercredential in WF-06B.
3. Gebruik de fixture-mode als gemeenschappelijke basis voor iedere student. Gebruik een afzonderlijke omgeving per student of groep zodat mutable state niet door andere groepen verandert.
4. Test de optionele live-profielen vooraf met een goedgekeurde API-key, budget, Qdrant en MCP SDK. Verifieer exacte dependencies. Zet live-scenario’s op BLOCKED wanneer een externe afhankelijkheid niet beschikbaar is.
5. Houd de echte reviewercredential binnen een vertrouwde lokale omgeving. Leg uit dat de lokale token geen echte persoonsidentiteit of multi-user authorization biedt.
6. Gebruik alleen fictieve openbare documenten. Reset de lokale labservice vóór de demonstratie van 28 → 30 dagen; de module-05 MCP-fixture blijft 28 dagen.

## Lesrooster — vier blokken van drie uur

| Blok | Inhoud | Minuten |
|---|---|---:|
| 1 | 6.1 (20), 6.2 (40), 6.3 (35), 6.4 (45), eerste deel 6.5 (40) | 180 |
| 2 | afronding 6.5 (5), 6.6 (45), 6.7 (40), 6.8 (30), 6.9 (40), start 6.10 (20) | 180 |
| 3 | afronding 6.10 (30), 6.11 (55), 6.12 (40), 6.13 (25), start 6.14 (30) | 180 |
| 4 | afronding 6.14 (15), 6.15 (45), 6.16 (45), 6.17 (50), 6.18 (25) | 180 |

Gebruik de meegeleverde referentiecode en imports; in 12 uur schrijft een junior niet alle 21 workflows en beide servers volledig vanaf nul. Laat studenten enkele workflows handmatig bouwen, andere importeren en gericht aanpassen. De lesuren zijn exclusief pauzes en voorbereidende downloads. Live-tests kunnen buiten de lesuren een apart practicum vereisen.

## Kernmomenten

- Laat de eerste workflow met drie items handmatig bouwen en pas daarna het referentiebestand importeren.
- Vraag bij elke mapping welk veld wel of niet doorgegeven wordt.
- Toon een negatieve test vóór de positieve approval. Laat nooit een model of studentrequest de token of status zelf kiezen.
- Toon een bron-ID die bestaat maar een onjuist bedrag ondersteunt; laat de student het verschil met inhoudelijke validatie toelichten.
- Vergelijk een module-05 fixturepreview met echte protocolcommunicatie. Laat niet alleen de tekst `mode` als bewijs gelden: registreer een echte execution en protocolresultaat wanneer beschikbaar.
- Toon dat indexstate verdwijnt na serviceherstart terwijl n8n-volume blijft bestaan.
- Sluit af met een lijst vaardigheden voor module 07.

## Blokkades en troubleshooting

| Probleem | Eerste controle |
|---|---|
| Poort in gebruik | Stop de dubbele container/hostservice of pas lokale poort aan |
| Container-URL niet bereikbaar | Gebruik de Docker-servicenaam, niet localhost |
| Webhook 404 | Controleer Test URL / Listen for test event versus actieve URL |
| WF-12B geeft fout | Selecteer de daadwerkelijk geïmporteerde WF-12 en refresh inputs |
| WF-06B geeft 403 | Controleer lokaal Header Auth credential, scope en juiste service |
| WF-06B geeft 409 | Vergelijk echte digest, voorstelstatus, expiry en issue-ID |
| WF-L02 index not ready | Indexeer dezelfde live-service eerst; herstart reset ready |
| SDK of registry niet bereikbaar | Markeer live als BLOCKED; fixture-tests zijn geen protocolbewijs |
| Error workflow start niet | Gebruik automatische lokale webhookexecution en koppel WF-10 in instellingen |
| n8n nodeversie wijkt af | Controleer de editor; sla gecorrigeerde export en diff op |

## Beoordeling

Gebruik [KENNISTOETS.md](KENNISTOETS.md), [ANTWOORDMODEL.md](ANTWOORDMODEL.md), [BEOORDELING.md](BEOORDELING.md) en [DEFINITION-OF-DONE.md](DEFINITION-OF-DONE.md). De student levert eigen evidence aan en gebruikt de [testmatrix](../templates/TEST-CASES.md). Beoordeel producttests uit module 03 niet als geslaagd op basis van deze oefeningen.
