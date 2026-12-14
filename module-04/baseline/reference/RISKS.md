# Risk Register (proposed)

| ID | Risk | Kans | Impact | Score | Maatregel | Eigenaar |
|---|---|---|---|---|---|---|
| R-001 | Hallucinatie | 4 | 4 | 16 | Groundedness | Ontwikkelaar |
| R-002 | Onbevoegde toegang | 3 | 5 | 15 | Autorisatie | Security |
| R-003 | Prompt injection | 4 | 4 | 16 | Onvertrouwde context | Security |
| R-004 | API-key lek | 3 | 5 | 15 | Secret scanning | Ontwikkelaar |
| R-005 | Qdrant uitval | 3 | 4 | 12 | Timeout en herstel | Beheerder |
| R-006 | Onvolledige index | 3 | 4 | 12 | Versieactivatie | Ontwikkelaar |
| R-007 | Kosten | 3 | 3 | 9 | Limieten | Management |
| R-008 | Incompatibele vectors | 2 | 4 | 8 | Herindexeren | Ontwikkelaar |
| R-009 | Verouderde inhoud | 4 | 3 | 12 | Eigenaarschap | Documenteigenaar |
| R-010 | Gevoelige logs | 3 | 5 | 15 | Minimalisatie | Security |

Alle restrisico’s en status nog beoordelen.


Aanvullende behandeling: R-002: scopecontrole bij query, egress en publicatie; R-006: staging/CAS en hersteltests; R-008: één profiel per collectie en migratieplan; R-010: minimale logs, beperkte toegang en bewaartermijn. Kans/impact zijn fictieve voorstellen, geen empirische metingen. Alle restrisico’s zijn open.
