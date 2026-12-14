# ISS-022 — voorbeeld van een Skill Engineering review

Status: PROPOSED_FOR_REVIEW. Productissue is PROPOSED / NOT_REVIEWED. Dit is geen approval of implementatie.

## Bronnen

- [Oorspronkelijke backlog](../baseline/module-04/reference/backlog.json): ISS-022, CMP-008, FN-CHK-01, FR-006, NFR-007.
- [Skill Matrix](../baseline/module-07/reference/skill-matrix.json): S01, S02, S03, S04, S12, S20; taalkeuze UNRESOLVED.
- [S12](../skills/chunking-embeddings/SKILL.md) en [contract](../skills/chunking-embeddings/assets/contract.json).

## Scope

Pure chunking als lokale oefencase. Geen embeddings, Qdrant, filesystem-I/O in de functie, externe acties of productcommit. ISS-001 (HLD/ADR review) blijft niet-geverifieerd. De productuitvoering is daarom geblokkeerd.

## Gate design

| Gate | Toepasselijkheid in lokale oefening | Criteria | Testidee |
|---|---|---|---|
| S12-G01 | Vereist | Codepoints, overlap, lege/whitespace-input, ongeldige configuratie | ABCDEFGHIJ bij 4/1, A😀B bij 2/0, size 0, overlap = size, True |
| S12-G02 | Alleen buiten scope bij vastgestelde pure chunking-oefening | Eindige vectorwaarden en juiste dimensie | Synthetic vector test; embeddingprovider afzonderlijk |

## Evidence en beperkingen

De fictieve [scope](../examples/fixtures/exercise-scope.json) en [report](../examples/fixtures/synthetic-report.json) dienen uitsluitend om de evidencevalidator te testen. Het rapport bevat geen daadwerkelijk uitgevoerde studenttests. Zie het aparte VALIDATION.md voor werkelijke exportcontroles. De geplande producttests TC-006 en TC-NFR-007 zijn niet uitgevoerd in de productrepository.

## Overdracht

Gebruik het gedragstestplan in module 09 om te vergelijken of een agent met S12 de grensgevallen en het verbod op I/O vaker respecteert dan zonder S12. Gebruik dezelfde task fixture, host en rechten; voer geen onveilige externe acties uit.
