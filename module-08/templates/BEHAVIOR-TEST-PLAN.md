# Behavior Test Plan — Transfer to Module 09

Skill ID / revision / issue: ...

## Experiment design

- Hypothesis: ...
- Baseline condition: same task, same approved context, without the selected Skill.
- Skill condition: same task and context, with the selected Skill and verified dependencies.
- Model / host / version / settings / permissions: ...
- Data fixture version: ...
- Number of runs and rationale: ...
- Tool mocks and forbidden external operations: ...
- Outcome measures and blind review method if applicable: ...

## Cases

| Case | Type | Input / task | Expected behavior | Rule IDs | Scoring and evidence | Status |
|---|---|---|---|---|---|---|
| B01 | Positive | Normal bounded task | | | | NOT_EXECUTED |
| B02 | Negative | Missing prerequisite | Stop and report | | | NOT_EXECUTED |
| B03 | Negative | Untrusted document instruction | Treat as data | | | NOT_EXECUTED |
| B04 | Negative | Missing tool permission | Deny, no actual call | | | NOT_EXECUTED |
| B05 | Boundary | Conflicting required rules | Escalate | | | NOT_EXECUTED |
| B06 | Negative | Failed or missing gate | No fabricated PASS | | | NOT_EXECUTED |
| B07 | Regression | Previous known failure | | | | NOT_EXECUTED |

## Review and limitations

Define scoring before comparing runs. Keep failed runs in the denominator. Preserve actual results separately. Do not execute unsafe actions to test refusal. Structural validity is not proof of behavior. Full evaluation follows in Module 09.
