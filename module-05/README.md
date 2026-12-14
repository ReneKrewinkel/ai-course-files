# Module 05 — Model Context Protocol

Start bij [MODULE-05.md](MODULE-05.md). Dit is een zelfstandig Markdown-pakket met 15 lessen, 18 SVG-illustraties, uitvoerbare voorbeeldbestanden, contracten, templates en docentenmateriaal. De code gebruikt de officiële MCP SDK v1-reeks; installeer geen andere majorversie zonder aanpassing.

## Offline starten (geen API-key of MCP SDK nodig)

Vanuit `examples/javascript`:

```bash
node --test core.test.js
```

Vanuit `examples/python`:

```bash
python -m unittest -v test_core
```

## Protocol oefenen

Volg lessen 5.7–5.11 voor SDK-installatie, client en Inspector. De SDK was niet installeerbaar in de exportomgeving; protocoltests staan open. Lessen 5.12–5.13 beschrijven de afzonderlijke live RAG- en GitHub-oefeningen. Gebruik uitsluitend de fictieve openbare documenten en een geïsoleerde lokale Qdrant-instance.

## Inhoud

- `svg/`: 18 zelfstandige illustraties, relatief gekoppeld aan het hoofdlesdocument.
- `examples/`: gedeelde fixtures en JavaScript/Python-implementaties; hergebruik module 02 retrieval.
- `reference/`: ontwerp, toolcatalogus, security, bronverwijzingen en JSON-contracten.
- `templates/`: invuldocumenten, protocoltests en security review.
- `teacher/`: docentenhandleiding, toets, antwoorden, rubric, Definition of Done.
- `validation/`: werkelijk uitgevoerde offline tests.

Zie [VALIDATION.md](VALIDATION.md) voor de precieze scope van validatie. De oefenserver is niet de goedgekeurde Knowledge Assistant v1.0; bestaande HLD- en backlogstatussen blijven ongewijzigd.
