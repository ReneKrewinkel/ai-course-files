# Bronnen en versiebeleid

Geraadpleegd op 11 december 2026:

- [MCP TypeScript SDK v1 — Server](https://ts.sdk.modelcontextprotocol.io/server)
- [MCP TypeScript SDK v1 — Client](https://ts.sdk.modelcontextprotocol.io/client)
- [MCP Python SDK v1](https://py.sdk.modelcontextprotocol.io/v1/)
- [MCP-specificatie en revisies](https://modelcontextprotocol.io/specification/)
- [MCP Inspector](https://github.com/modelcontextprotocol/inspector)
- [GitHub MCP server en serverconfiguratie](https://github.com/github/github-mcp-server/blob/main/docs/server-configuration.md)
- [GitHub MCP server](https://github.com/github/github-mcp-server)

De officiële SDK-documentatie onderscheidt v1 en v2. Voor deze cursus is de v1-reeks gekozen omdat deze aansluit bij bestaande voorbeelden. Dit is een bewuste keuze, niet de bewering dat v1 de nieuwste generatie is. De SDK-dependencies zijn versiebegrensd, niet gelockt: download was in de exportomgeving niet mogelijk. De docent installeert, verifieert en legt exacte versies vast (package-lock.json en requirements.lock.txt). De handmatig uitgewerkte JSON-RPC-voorbeelden illustreren de v1-compatibele levenscyclus; de geïnstalleerde client en server onderhandelen de daadwerkelijk ondersteunde protocolversie. Raadpleeg de bij die versie horende specificatie. Voor nieuwe productieprojecten moet de onderhoudsstatus van SDK en protocol worden heroverwogen.

Cursusbronnen: de fictieve NovaTech-documenten zijn letterlijk uit module 02 overgenomen. De RAG-servicebestanden in `examples/*/module02/` zijn overgenomen uit de module 02 ZIP (Python-imports zijn aangepast naar package-relative imports); de seed- en adapterbestanden zijn nieuw. De issueverwijzingen komen uit module 04 `reference/BACKLOG.md` en de individuele issuebestanden. Alle illustraties en oefeningen zijn voor module 05 geschreven.
