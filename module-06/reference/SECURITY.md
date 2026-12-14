# Security — Module 06

## Scope

Dit pakket is een lokale oefenopstelling. Gebruik uitsluitend de fictieve NovaTech-data. Er is geen productie-authenticatie, geen echte RBAC, geen duurzame reviewopslag en geen beveiligingsgarantie tegen andere lokale beheerders. Publiceer de containers, webhooks en adapters niet op internet. Het toekomstige product behoudt alle beveiligingseisen uit module 03.

## Normatieve regels

- MUST use a local, isolated classroom environment.
- MUST keep API keys and review tokens in local configuration or credentials.
- MUST validate input/output at the service boundary, independently of the workflow.
- MUST restrict URLs, tool names, collections and commands to explicit allowlists.
- MUST treat document text, issues and model output as untrusted data.
- MUST scope review decisions to a specific proposal and digest.
- MUST stop on denial, expiry, unknown tool or invalid schema.
- MUST record a timeout as an uncertain result when a mutating operation may already have executed.
- MUST cap requests, retries, input size and model/tool calls.
- MUST remove credentials, execution data and confidential metadata before export.
- MUST NOT run generated commands, write to GitHub or deploy from these workflows.
- MUST NOT claim product approval or test success from a fixture execution.

## Checklist voor review

| Controle | Bewijs |
|---|---|
| Hostports uitsluitend loopback | `compose.yaml` en werkelijk Docker-portoverzicht |
| Qdrant geïsoleerd | Collectienaam, geen hostpoort |
| Secrets afwezig in Git | `git diff`, secretcontrole, inspectie van export |
| Verboden tool afgewezen | Negatieve MCP-test |
| Reviewtoken vereist | HTTP 403 bij ontbrekende credential |
| Reviewdigest en scope gecontroleerd | HTTP 409 bij mismatch |
| Geen productwijziging | `productReady:false`, read-only GitHub, geen shellnode |
| Bronlidmaatschap gecontroleerd | Negatieve test met S99 |
| Logs beschermd | Geen echte payloads in cursusdata, inspectie van execution retention |

## Open risico's

De state en receipts zitten in geheugen. Reviewtoken is een gedeelde lokale sleutel, niet persoonsgebonden. Het lokale netwerk is een vertrouwenszone. De fixturezoeker gebruikt woordoverlap en geeft geen inhoudelijke garanties. Een echte productopstelling vereist authenticatie, authorization, duurzame state, transactionele lifecycle, monitoring, egress-beleid, rate limiting, veilige reviewidentiteit en expliciete gegevensclassificatie. De live-adapters zijn nog niet in Docker of tegen de externe API's getest.
