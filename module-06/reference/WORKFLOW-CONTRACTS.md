# Workflowcontracten

Gebruik het logische ID en versie 0.6.0. Iedere runtime-acceptatie is nog open. Zie [testmatrix](../templates/TEST-CASES.md) en [security](SECURITY.md). Onderstaande contracten zijn voorstel voor de lesbibliotheek, geen productiecontracten uit het HLD.

## WF-00

| Veld | Waarde |
|---|---|
| Versie | 0.6.0 |
| Trigger | Manual Trigger |
| Input | 3 demo-items met question, limit |
| Output | 3 genormaliseerde items met valid |
| Services / limieten | Geen netwerk |
| Policy / stopcondities | Geen |
| Cursuseisen | M06-FR-001,002 |
| Tests | T03 |
| Evidence | Offline test evidence in validation/; n8n runtime NOT EXECUTED |

## WF-01

| Veld | Waarde |
|---|---|
| Versie | 0.6.0 |
| Trigger | Manual Trigger |
| Input | 2 items, geldig en ongeldig |
| Output | Items met ACCEPTED / REJECTED |
| Services / limieten | Geen netwerk |
| Policy / stopcondities | IF strikt boolean; append; stop bij contractfout |
| Cursuseisen | M06-FR-003 |
| Tests | T04 |
| Evidence | Offline test evidence in validation/; n8n runtime NOT EXECUTED |

## WF-01B

| Veld | Waarde |
|---|---|
| Versie | 0.6.0 |
| Trigger | Manual Trigger |
| Input | 3 vaste vragen |
| Output | 3 statussamenvattingen |
| Services / limieten | 3 read-only /rag-calls; 10 s per call |
| Policy / stopcondities | Batch size 1; Reset uit; geen retry |
| Cursuseisen | M06-FR-003,008 |
| Tests | T05 |
| Evidence | Offline test evidence in validation/; n8n runtime NOT EXECUTED |

## WF-02

| Veld | Waarde |
|---|---|
| Versie | 0.6.0 |
| Trigger | Manual Trigger |
| Input | documentId, revision, text, requestId |
| Output | Indexreceipt met replayed |
| Services / limieten | 1 muterende /index-call; 10 s |
| Policy / stopcondities | Idempotency key + digest; versieconflict 409; geen retry |
| Cursuseisen | M06-FR-007 |
| Tests | T10–T14 |
| Evidence | Offline test evidence in validation/; n8n runtime NOT EXECUTED |

## WF-03

| Veld | Waarde |
|---|---|
| Versie | 0.6.0 |
| Trigger | Manual Trigger |
| Input | question, limit? |
| Output | Status, answer, bronreferenties, mode, factualReview |
| Services / limieten | 1 read-only /rag-call; 10 s |
| Policy / stopcondities | Stop bij ongeldige referentie; geen retry |
| Cursuseisen | M06-FR-008 |
| Tests | T15–T18 |
| Evidence | Offline test evidence in validation/; n8n runtime NOT EXECUTED |

## WF-04

| Veld | Waarde |
|---|---|
| Versie | 0.6.0 |
| Trigger | Manual Trigger |
| Input | name, arguments |
| Output | Toolresultaat, direct-core-not-mcp |
| Services / limieten | 1 read-only /mcp-preview-call; 10 s |
| Policy / stopcondities | 6 bekende tools; stop bij onbekende naam / argument |
| Cursuseisen | M06-FR-009 |
| Tests | T19–T21 |
| Evidence | Offline test evidence in validation/; n8n runtime NOT EXECUTED |

## WF-05

| Veld | Waarde |
|---|---|
| Versie | 0.6.0 |
| Trigger | Manual Trigger |
| Input | issueId |
| Output | Analyse met PROPOSED, ready=false, blockers |
| Services / limieten | 1 read-only /issue-call; 10 s |
| Policy / stopcondities | Alle bron-ID’s behouden; geen GitHub-write |
| Cursuseisen | M06-FR-010 |
| Tests | T22–T23 |
| Evidence | Offline test evidence in validation/; n8n runtime NOT EXECUTED |

## WF-06A

| Veld | Waarde |
|---|---|
| Versie | 0.6.0 |
| Trigger | Manual Trigger |
| Input | issueId |
| Output | proposalId, digest, scope, pending, expiresAt |
| Services / limieten | 1 muterende /propose-call; 10 s |
| Policy / stopcondities | Niet idempotent; geen retry; pending verloopt na 600 s |
| Cursuseisen | M06-FR-011 |
| Tests | T24 |
| Evidence | Offline test evidence in validation/; n8n runtime NOT EXECUTED |

## WF-06B

| Veld | Waarde |
|---|---|
| Versie | 0.6.0 |
| Trigger | Manual Trigger (reviewer) |
| Input | proposalId, digest, decision |
| Output | Scopegebonden reviewstatus |
| Services / limieten | 1 muterende /approval-call; 10 s; Header Auth |
| Policy / stopcondities | Reviewer-token, digest, expiry; conflict bij omkering; geen retry |
| Cursuseisen | M06-FR-011 |
| Tests | T25–T30 |
| Evidence | Offline test evidence in validation/; n8n runtime NOT EXECUTED |

## WF-07

| Veld | Waarde |
|---|---|
| Versie | 0.6.0 |
| Trigger | Manual Trigger |
| Input | issueId |
| Output | DRAFT markdown, producttests NOT EXECUTED |
| Services / limieten | 1 read-only /docs-call; 10 s |
| Policy / stopcondities | Geen statuswijzigingen of verzonnen bewijs |
| Cursuseisen | M06-FR-012 |
| Tests | T31 |
| Evidence | Offline test evidence in validation/; n8n runtime NOT EXECUTED |

## WF-08

| Veld | Waarde |
|---|---|
| Versie | 0.6.0 |
| Trigger | Manual Trigger |
| Input | issueId, proposalId, digest |
| Output | BLOCKED of DEMO_PLAN_ONLY, nextAction |
| Services / limieten | 1 read-only /orchestrate-call; 10 s |
| Policy / stopcondities | Pending/rejected/expired → STOP; approval enkel demo |
| Cursuseisen | M06-FR-013,014 |
| Tests | T24–T30 |
| Evidence | Offline test evidence in validation/; n8n runtime NOT EXECUTED |

## WF-09

| Veld | Waarde |
|---|---|
| Versie | 0.6.0 |
| Trigger | Webhook POST (test) |
| Input | body: question, limit? |
| Output | Gevalideerde RAG-response of workflowfout |
| Services / limieten | 1 read-only /rag-call; 10 s |
| Policy / stopcondities | Alleen loopback; geen headers doorsturen; stop bij invalid body |
| Cursuseisen | M06-FR-004,008 |
| Tests | T06–T08 |
| Evidence | Offline test evidence in validation/; n8n runtime NOT EXECUTED |

## WF-10

| Veld | Waarde |
|---|---|
| Versie | 0.6.0 |
| Trigger | Error Trigger |
| Input | n8n foutmetadata |
| Output | Geschoond incidentrecord |
| Services / limieten | Geen externe call |
| Policy / stopcondities | Niet oorspronkelijke fout verbergen; geen payload |
| Cursuseisen | M06-FR-015 |
| Tests | T33 |
| Evidence | Offline test evidence in validation/; n8n runtime NOT EXECUTED |

## WF-11

| Veld | Waarde |
|---|---|
| Versie | 0.6.0 |
| Trigger | Webhook POST (lokale test) |
| Input | JSON-object |
| Output | Doelbewuste upstreamfout 503 |
| Services / limieten | 1 /fail-call; 10 s; optionele read-only retry-oefening |
| Policy / stopcondities | Verwacht FAILED; Error workflow selecteren; deactiveer na test |
| Cursuseisen | M06-FR-015 |
| Tests | T32–T33 |
| Evidence | Offline test evidence in validation/; n8n runtime NOT EXECUTED |

## WF-12

| Veld | Waarde |
|---|---|
| Versie | 0.6.0 |
| Trigger | Sub-workflow trigger |
| Input | question, limit? |
| Output | Normalisatieobject |
| Services / limieten | 1 read-only JS /normalize-call; 10 s |
| Policy / stopcondities | Accept all data; core valideert |
| Cursuseisen | M06-FR-005,006 |
| Tests | T09 |
| Evidence | Offline test evidence in validation/; n8n runtime NOT EXECUTED |

## WF-12B

| Veld | Waarde |
|---|---|
| Versie | 0.6.0 |
| Trigger | Manual Trigger |
| Input | question, limit? |
| Output | Resultaat WF-12 |
| Services / limieten | 1 sub-workflowcall; wacht op voltooiing |
| Policy / stopcondities | Configureer juiste workflow-ID, stop bij fout |
| Cursuseisen | M06-FR-006 |
| Tests | T09 |
| Evidence | Offline test evidence in validation/; n8n runtime NOT EXECUTED |

## WF-13

| Veld | Waarde |
|---|---|
| Versie | 0.6.0 |
| Trigger | Manual Trigger (optioneel) |
| Input | Vaste openbare repo-URL |
| Output | Maximaal 5 openbare issues, gefilterd op PR |
| Services / limieten | 1 read-only GitHub GET; 10 s |
| Policy / stopcondities | Internet; geen write; private repo alleen met beleid/credential |
| Cursuseisen | M06-FR-010 |
| Tests | L06 |
| Evidence | Offline test evidence in validation/; n8n runtime NOT EXECUTED |

## WF-L01

| Veld | Waarde |
|---|---|
| Versie | 0.6.0 |
| Trigger | Manual Trigger (optioneel) |
| Input | Leeg object |
| Output | Indexstatus, documents, chunks, mode |
| Services / limieten | 1 indexcall; timeout 360 s; meerdere embeddings in vaste collectie |
| Policy / stopcondities | Vast corpus; geen delete; geen retry; ready pas na succes |
| Cursuseisen | M06-FR-007 |
| Tests | L01–L02 |
| Evidence | Offline test evidence in validation/; n8n runtime NOT EXECUTED |

## WF-L02

| Veld | Waarde |
|---|---|
| Versie | 0.6.0 |
| Trigger | Manual Trigger (optioneel) |
| Input | question |
| Output | Gestructureerd live-RAG-antwoord + bronnen |
| Services / limieten | 1 live /rag-call; 120 s; embedding + max 1 generatie |
| Policy / stopcondities | Index ready; public fixturefilter; geen retry |
| Cursuseisen | M06-FR-008 |
| Tests | L03 |
| Evidence | Offline test evidence in validation/; n8n runtime NOT EXECUTED |

## WF-L03

| Veld | Waarde |
|---|---|
| Versie | 0.6.0 |
| Trigger | Manual Trigger (optioneel) |
| Input | name, arguments |
| Output | Toolresultaat, live-mcp-stdio-fixture |
| Services / limieten | 1 HTTP /mcp-call; 45 s; stdio MCP child timeout 30 s |
| Policy / stopcondities | 6 read-only tools; vaste executable; geen retry |
| Cursuseisen | M06-FR-009 |
| Tests | L04 |
| Evidence | Offline test evidence in validation/; n8n runtime NOT EXECUTED |

## WF-L04

| Veld | Waarde |
|---|---|
| Versie | 0.6.0 |
| Trigger | Manual Trigger (optioneel) |
| Input | question |
| Output | Gevalideerd modelantwoord met mode en bronnen |
| Services / limieten | 3 adaptercalls; 45 s elk; max 2 modelcalls, 1 MCP-call |
| Policy / stopcondities | 2 read-only tools, plan/argumenten/fixturefilter; geen retry |
| Cursuseisen | M06-FR-009 |
| Tests | L05 |
| Evidence | Offline test evidence in validation/; n8n runtime NOT EXECUTED |
