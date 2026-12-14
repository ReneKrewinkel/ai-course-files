# Antwoordmodel — Module 06

| Nr. | Antwoord | Toelichting |
|---:|:---:|---|
| 1 | A | Een workflow beschrijft de activiteiten en verbindingen; executions voeren ze uit. |
| 2 | B | Een workflow kan meerdere afzonderlijke executions hebben. |
| 3 | C | Webhook is een trigger voor HTTP-requests. |
| 4 | A | Gebruik in Docker de andere servicenaam, niet localhost. |
| 5 | B | Gebruik deze methode voor expliciete itemmapping. |
| 6 | C | Gebruik first alleen bij een bewust single-item-contract. |
| 7 | A | Een IF node gebruikt een door de ontwikkelaar bepaalde regel. |
| 8 | B | Append is geen join op sleutel. |
| 9 | C | Caller en callee gebruiken een expliciet contract. |
| 10 | A | De workflow orkestreert; de service valideert zijn eigen boundary. |
| 11 | B | Een directe aanroep omzeilt het MCP-protocol. |
| 12 | C | Stdio is procescommunicatie, niet een HTTP-endpoint. |
| 13 | A | Structurele bronvalidatie is geen inhoudelijke controle. |
| 14 | B | Een key + payloadbinding voorkomt ongewenste dubbele verwerking. |
| 15 | C | Een clienttimeout bewijst niet dat de actie niet heeft plaatsgevonden. |
| 16 | A | Een approval hoort aan scope, inhoud en reviewer gebonden te zijn. |
| 17 | B | Het echte issue blijft PROPOSED en productReady is false. |
| 18 | C | Inspecteer en configureer vóór publicatie. |
| 19 | A | Offline en live bewijs moeten gescheiden blijven. |
| 20 | B | Gebruik Git voor gecontroleerde wijzigingen, zonder secrets. |

## Praktijkopdrachten

- 6.1: ophalen en structureren zijn deterministisch; modelgeneratie is AI; feitelijke beoordeling en approval zijn menselijke verantwoordelijkheden.
- 6.2: hostpoort en service-DNS onderscheiden; persistent n8n-volume en vluchtige fixture-state.
- 6.3–6.5: geldige default 3; ongeldige 7 afgekeurd; beide IF-takken; eindige batchloop.
- 6.6–6.8: webhook mapping verwijdert headers; HTTP-contract gelijkwaardig in beide talen; caller verwijst naar de werkelijk geïmporteerde sub-workflow.
- 6.9: alleen get_document en search_knowledge; ontbrekende/ongeldige output stopt.
- 6.10–6.11: 28 → 30 in lokale fixtureindex; replay true; conflict 409; onbekende bron levert insufficient_context; S99 afgekeurd.
- 6.12: preview is geen MCP; echte stdio bridge gebruikt SDK-sessie. MCP-fixture blijft oorspronkelijk 28 dagen.
- 6.13: ISS-002 toont dependency ISS-001, Q-001 en PROPOSED; geen wijziging.
- 6.14: pending/rejected/expired blokkeren; juiste token en digest; approved geeft alleen demo-plan.
- 6.15: timeout kan een onbekende uitkomst hebben; herhaling alleen volgens contract; error workflow is een aparte execution.
- 6.16–6.17: bewijs per laag, geen producttestclaim; exports zonder secrets, geldige handover naar Skill Analysis.
