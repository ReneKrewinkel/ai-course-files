# Dependencyplanning — PROPOSED

Deze lagen zijn een topologische ordening: elke dependency staat in een eerdere laag. Dit is geen kalender, geen garantie van parallelle uitvoering en geen bewijs van gereedheid. Capaciteit, open vragen, review, shared files en externe services kunnen extra blokkades veroorzaken.

| Laag | Issues |
| --- | --- |
| 1 | ISS-001 |
| 2 | ISS-002, ISS-003, ISS-004, ISS-005, ISS-022 |
| 3 | ISS-006, ISS-007 |
| 4 | ISS-008, ISS-009, ISS-035 |
| 5 | ISS-010, ISS-014, ISS-037 |
| 6 | ISS-011, ISS-013, ISS-015, ISS-016, ISS-024 |
| 7 | ISS-012, ISS-026 |
| 8 | ISS-017, ISS-020, ISS-023, ISS-027, ISS-036 |
| 9 | ISS-018, ISS-019 |
| 10 | ISS-021 |
| 11 | ISS-025, ISS-028, ISS-038 |
| 12 | ISS-029, ISS-031, ISS-034 |
| 13 | ISS-030, ISS-032, ISS-039, ISS-041 |
| 14 | ISS-033, ISS-040, ISS-042 |
| 15 | ISS-043, ISS-044, ISS-047, ISS-048 |
| 16 | ISS-045, ISS-046, ISS-049 |
| 17 | ISS-050 |


## Besluitgates

ISS-001 beoordeelt de HLD-baseline. ISS-002…007 werken Q-001…005, Q-007 en Q-008 uit; Q-006 (talen na Nederlands) is buiten MVP. Een designissue is pas afgerond bij aantoonbaar besluit; een open vraag mag niet via een AI-aanname worden gesloten.

## Stapsgewijze uitvoering

1. Review en besluitvorming.
2. Definieer contracten, veilige configuratie en pure logica.
3. Bouw adapters, repositories en beheerfunctionaliteit.
4. Verifieer staging en activatie, maak retrieval, generation en orchestratie.
5. Publiceer routes; toets veiligheid, capaciteit en kwaliteit.
6. Formele review; deployment en overdracht in module 14.

## Punten

Totaal voorgestelde relatieve effort: 152 punten. Een punt is geen uur. Studenten schatten opnieuw na goedkeuring en splitsen issues die te groot of risicovol blijken.
