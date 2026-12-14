# Validatie — Module 05

Datum: 11 december 2026. Node.js v22.16.0; Python 3.13.5. De eerdere technische bestanden zijn behouden; de 15 lessen, templates, toetsing en docentenhandleiding zijn in de afronding aangevuld.

| Controle | Resultaat | Scope |
|---|---|---|
| JavaScript core tests | PASS 37/37 | Offline, zie [log](validation/javascript-tests.txt) |
| Python core tests | PASS 37/37 | Offline, zie [log](validation/python-tests.txt) |
| JavaScript syntax | PASS | Alle meegeleverde JS-bestanden, `node --check` |
| Python syntax | PASS | Alle 12 Python-bestanden, AST parse |
| JSON | PASS | Alle 4 JSON-bestanden parseerbaar |
| SVG | PASS 18/18 | XML parse en rasterisatie met CairoSVG |
| MCP SDK installatie en protocoltests | BLOCKED | Registry niet bereikbaar in eerdere uitvoeringsomgeving; SDK niet aanwezig. Niet opnieuw online geprobeerd bij afronding. |
| Inspector / host discovery | NOT EXECUTED | Vereist geïnstalleerde MCP SDK en Inspector |
| Live Qdrant en OpenAI | NOT EXECUTED | Vereist geïsoleerde demo-instance en goedgekeurd API-project |
| GitHub MCP | NOT EXECUTED | Vereist veilige hostconfiguratie en read-only toegang |

Unit tests bewijzen alleen de lokale domeinlogica, niet de werking van de protocoladapter, remote transport, live provider of productimplementatie. Zie [testmatrix](templates/PROTOCOL-TESTS.md) voor de resterende acceptatie. Exacte SDK-versies en lockfiles moeten na installatie door de docent worden vastgelegd. De code gebruikt de v1 SDK-baseline; de versiegebonden Python URI- en error-enveloppen en JavaScript/Python protocolcalls zijn nog te verifiëren. Streamable HTTP is alleen een ontwerpoefening. Er is geen remote server gebouwd. De 42 productrequirements uit module 03 blijven ongewijzigd; geen GitHub-issues zijn aangemaakt of afgerond.

Aanvullende exportcontrole: 49 relatieve Markdown-verwijzingen aanwezig; 15 lessen, 18 SVG-verwijzingen, 20 toetsvragen en 18 zelfstandige SVG-bestanden gecontroleerd.
