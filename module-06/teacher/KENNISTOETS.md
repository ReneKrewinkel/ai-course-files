# Kennistoets — Module 06

20 meerkeuzevragen, één juist antwoord per vraag. Norm: minimaal 15/20. Tijd: 15 minuten.

## 1. Wat is een workflow?

- [ ] A. Een verzameling uitvoerbare, verbonden procesactiviteiten
- [ ] B. Een enkel LLM-antwoord
- [ ] C. Een vector in Qdrant

## 2. Wat is het verschil tussen workflow en execution?

- [ ] A. Er is geen verschil
- [ ] B. Een workflow is een definitie, een execution één uitvoering
- [ ] C. Een execution is de export-JSON

## 3. Welke node start een workflow bij een binnenkomend HTTP-verzoek?

- [ ] A. Merge
- [ ] B. Code
- [ ] C. Webhook

## 4. Waar verwijst localhost binnen de n8n-container naar?

- [ ] A. De n8n-container zelf
- [ ] B. Iedere service in Docker
- [ ] C. De hostmachine

## 5. Wat doet $input.all() in een Code node?

- [ ] A. Het genereert een API-key
- [ ] B. Het retourneert alle inputitems
- [ ] C. Het start de hele workflow opnieuw

## 6. Waarom is .first() soms ongeschikt?

- [ ] A. Het is altijd verboden
- [ ] B. Het maakt een JSON-object ongeldig
- [ ] C. Je kunt bij meerdere items per ongeluk alleen het eerste gebruiken

## 7. Wat doet een IF node?

- [ ] A. Volgt de ingestelde conditie
- [ ] B. Trainen van een LLM
- [ ] C. Automatisch goedkeuren

## 8. Wat betekent Append bij Merge?

- [ ] A. Records worden altijd op ID samengevoegd
- [ ] B. Datasets worden achter elkaar gezet
- [ ] C. Alle dubbele records worden verwijderd

## 9. Waarom gebruiken we een sub-workflow?

- [ ] A. Om alle validatie te verwijderen
- [ ] B. Om onbeperkt te herhalen
- [ ] C. Om een afgesproken proces te hergebruiken

## 10. Waarom bewaren we business rules in een service?

- [ ] A. Ze zijn onafhankelijk testbaar en herbruikbaar
- [ ] B. Dan hoeft n8n nooit getest te worden
- [ ] C. Dan is authenticatie overbodig

## 11. Is een MCP-preview via direct dispatch een protocoltest?

- [ ] A. Ja, altijd
- [ ] B. Nee, de echte MCP-sessie moet afzonderlijk getest worden
- [ ] C. Alleen in Python

## 12. Kan een stdio-server direct als URL in HTTP Request?

- [ ] A. Ja, iedere stdio-server heeft poort 8080
- [ ] B. Alleen bij JSON
- [ ] C. Nee, gebruik een clientadapter of compatibel netwerktransport

## 13. Wat bewijst een bronreferentiecontrole?

- [ ] A. Dat de gebruikte referentie behoort tot de opgehaalde bronnen
- [ ] B. Dat iedere bewering waar is
- [ ] C. Dat de embedding optimaal is

## 14. Wat betekent idempotency?

- [ ] A. Elke aanvraag is een nieuwe actie
- [ ] B. Herhaling leidt onder afgesproken voorwaarden niet tot extra wijzigingen
- [ ] C. Een model moet altijd identieke tekst maken

## 15. Wat doe je bij een timeout van een muterende operatie?

- [ ] A. Altijd onbeperkt herhalen
- [ ] B. Aannemen dat niets gebeurd is
- [ ] C. Status onderzoeken; uitkomst kan onzeker zijn

## 16. Mag een model zelf een approvalstatus instellen?

- [ ] A. Nee, een bevoegde reviewlaag moet beslissen
- [ ] B. Ja, als de prompt dat vraagt
- [ ] C. Ja, wanneer het JSON retourneert

## 17. Wat betekent DEMO_PLAN_ONLY in deze module?

- [ ] A. Het product is gereed voor productie
- [ ] B. Alleen het oefenplan mag getoond worden
- [ ] C. Alle tests zijn automatisch PASS

## 18. Waarom zijn workflows inactief geëxporteerd?

- [ ] A. Ze zijn daardoor versleuteld
- [ ] B. Ze worden dan automatisch uitgevoerd
- [ ] C. Import mag niet onbedoeld triggers of acties activeren

## 19. Wat doe je met onuitgevoerde live-tests?

- [ ] A. Registreer NOT EXECUTED of BLOCKED
- [ ] B. Markeer PASS als unit tests slagen
- [ ] C. Verwijder ze uit het rapport

## 20. Wat is Workflow as Code?

- [ ] A. Alle workflows genereren zonder ontwerp
- [ ] B. Workflowexports, contracten en tests versioneren en reviewen
- [ ] C. Credentials opnemen in de JSON-export
