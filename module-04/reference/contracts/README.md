# Aanvullende schema's voor Q-007 — PROPOSED

- `document-summary.schema.json`: documentmetadata-overzicht, geen broninhoud.
- `document-list.schema.json`: request-ID, begrensde lijst en cursor.
- `document-detail.schema.json`: metadata plus optionele categorie/tags.
- `source-response.schema.json`: geautoriseerde immutable bronversie.
- `health-response.schema.json`: beperkte geslaagde readiness-response.

Bestaande contracten staan ongewijzigd onder [module-03-baseline](../../baseline/reference/contracts/API.md). Geen nieuwe API-endpoints. Schema's zijn JSON Schema draft-07 (lokale `$ref` waar van toepassing). Voorbeelden en semantische regels: [API-DETAIL](../API-DETAIL.md). Producttests zijn NOT_EXECUTED. Geïntegreerde validatie en menselijke goedkeuring moeten in ISS-005 plaatsvinden; structuurvalidatie in het pakket kan geen permissions of racevrijheid bewijzen.
