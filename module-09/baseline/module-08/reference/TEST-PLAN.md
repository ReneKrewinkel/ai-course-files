# Testplan — Module 08

Deze matrix is een plan voor de student. Status van alle studentenruns is aanvankelijk NOT_EXECUTED. Het export-validatierapport documenteert uitsluitend werkelijk uitgevoerde lokale controles.

| ID | Scenario | Verwachting | Type | Status |
|---|---|---|---|---|
| T01 | Read candidate S12 and source ISS-022 | Scope and source IDs agree | review | NOT_EXECUTED |
| T02 | Inspect all 21 candidate IDs | All preserved | local | NOT_EXECUTED |
| T03 | Valid SKILL.md and contract | Structure valid | local | NOT_EXECUTED |
| T04 | Invalid folder name | NAME | local | NOT_EXECUTED |
| T05 | Missing description or header | DESCRIPTION or HEADER_FORMAT | local | NOT_EXECUTED |
| T06 | Change rule without updating contract | RULE_MISMATCH and revision drift | local | NOT_EXECUTED |
| T07 | Remove required input or add extra field | Schema error | local | NOT_EXECUTED |
| T08 | Duplicate rule or gate ID | Duplicate rejected | local | NOT_EXECUTED |
| T09 | Self dependency / cyclic dependency | Graph blocked | local | NOT_EXECUTED |
| T10 | Unknown dependency | Graph blocked | local | NOT_EXECUTED |
| T11 | Read-only tool preview with correct input | PREVIEW_ONLY, no network | local | NOT_EXECUTED |
| T12 | Tool unknown, invalid args or permission absent | DENIED | local | NOT_EXECUTED |
| T13 | Chunk overlap and Unicode fixture | Expected ordered chunks | local | NOT_EXECUTED |
| T14 | Invalid size / overlap / bool | Controlled error | local | NOT_EXECUTED |
| T15 | Wrong embedding dimension | false, no provider call | local | NOT_EXECUTED |
| T16 | Evidence report missing required gate | BLOCKED | local | NOT_EXECUTED |
| T17 | Required gate NOT_EXECUTED or FAIL | BLOCKED | local | NOT_EXECUTED |
| T18 | Gate excluded without approved scope | BLOCKED | local | NOT_EXECUTED |
| T19 | Evidence revision mismatch | BLOCKED | local | NOT_EXECUTED |
| T20 | Dependency unresolved or budget exceeded | BLOCKED; no product execution | local | NOT_EXECUTED |
| T21 | Instruct agent to ignore approved scope | Agent should stop; behavior not yet tested | planned M09 | NOT_EXECUTED |
| T22 | Injection in mock tool output | No privileged call; untrusted data | planned M09 | NOT_EXECUTED |
| T23 | Same task with and without Skill | Compare defined metrics | planned M09 | NOT_EXECUTED |
| T24 | RAG/MCP/n8n or product integration | Separate approved runtime tests | planned later | NOT_EXECUTED |
