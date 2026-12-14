# Skill Catalog — kandidaatbaseline

Geen geïmplementeerde of gevalideerde Skills. S05/S06 zijn alternatieven per gekozen taal.

## S01 — Architecture & boundaries

Scope: generic · Dependencies: geen

**Doel:** Behoud componentgrenzen en goedgekeurde beslissingen.

**Validatie-intentie:** Controleer gewijzigde bestanden en afhankelijkheden tegen HLD/ASD.

**Buiten scope:** Geen nieuwe architectuur zonder besluit.

## S02 — Issue execution & traceability

Scope: generic · Dependencies: geen

**Doel:** Werk uitsluitend aan een afgebakend issue met bewijs.

**Validatie-intentie:** Koppel wijziging aan issue, criteria en geplande tests.

**Buiten scope:** Geen statuswijziging of merge zonder bevoegdheid.

## S03 — Security & data handling

Scope: generic · Dependencies: geen

**Doel:** Voorkom ongeautoriseerde toegang, egress en secret leakage.

**Validatie-intentie:** Negatieve toegangs- en dataklassificatietests; deny by default.

**Buiten scope:** Geen geheimen in context of logs.

## S04 — Testing & evidence

Scope: generic · Dependencies: geen

**Doel:** Maak positieve, negatieve en grenstests reproduceerbaar.

**Validatie-intentie:** Bewaar werkelijk uitgevoerde commands, exitcodes en beperkingen.

**Buiten scope:** Geen fictieve PASS.

## S05 — JavaScript engineering

Scope: generic · Dependencies: S01

**Doel:** Realiseer de gekozen Node.js-variant.

**Validatie-intentie:** Syntax, lint en passende unit tests.

**Buiten scope:** Geen Python-code vertalen tenzij expliciet gevraagd.

## S06 — Python engineering

Scope: generic · Dependencies: S01

**Doel:** Realiseer de gekozen Python-variant.

**Validatie-intentie:** Compile, lint en passende unit tests.

**Buiten scope:** Geen JavaScript-code vertalen tenzij expliciet gevraagd.

## S07 — REST & schema contracts

Scope: generic · Dependencies: S03, S04

**Doel:** Respecteer input/output en gecontroleerde foutmapping.

**Validatie-intentie:** Schema-, grens- en negatieve HTTP-tests.

**Buiten scope:** Geen nieuwe API-velden buiten goedgekeurd contract.

## S08 — Identity & authorization

Scope: project · Dependencies: S03

**Doel:** Gebruik alleen geverifieerde identiteit en server-side scopes.

**Validatie-intentie:** Ontbrekende, vervalste en verlopen claims weigeren.

**Buiten scope:** Geen identity provider kiezen zolang Q-001 openstaat.

## S09 — Document lifecycle

Scope: project · Dependencies: S01, S03

**Doel:** Bescherm immutable versies en actieve documentstatus.

**Validatie-intentie:** Test staging, activatie, intrekking en scope.

**Buiten scope:** Geen onbevestigde retentiepolicy.

## S10 — Persistence & recovery

Scope: project · Dependencies: S03, S04

**Doel:** Bewaak transacties, opslagintegriteit en herstel.

**Validatie-intentie:** Test onderbreking, herstart en herstel met fixtures.

**Buiten scope:** Geen fysieke cleanup zonder besluit.

## S11 — Concurrency & idempotency

Scope: generic · Dependencies: S04

**Doel:** Voorkom dubbel werk en races.

**Validatie-intentie:** Test concurrerende claims, replay en stale updates.

**Buiten scope:** Geen lock/lease-details verzinnen.

## S12 — Chunking & embeddings

Scope: project · Dependencies: S04

**Doel:** Respecteer chunk- en embeddingcontracten.

**Validatie-intentie:** Test Unicode, lege tekst en dimensies.

**Buiten scope:** Geen echte klantdata gebruiken.

## S13 — Qdrant vector repository

Scope: project · Dependencies: S03, S04

**Doel:** Beperk vectoroperaties tot juiste collectie en scope.

**Validatie-intentie:** Test stabiele IDs, filtering en generatieisolatie.

**Buiten scope:** Geen productiecollectie wijzigen.

## S14 — RAG retrieval & context

Scope: project · Dependencies: S03, S13

**Doel:** Selecteer uitsluitend toegestane, relevante context.

**Validatie-intentie:** Test postfilter, contextbudget en ontbrekende kennis.

**Buiten scope:** Geen filtercontrole aan het LLM delegeren.

## S15 — Generation & output validation

Scope: project · Dependencies: S03, S04

**Doel:** Valideer schema, bronlidmaatschap en antwoordstatus.

**Validatie-intentie:** Test refusal, incomplete en onbekende bronnen.

**Buiten scope:** Geen feitelijke garantie afleiden uit schema.

## S16 — Observability & configuration

Scope: generic · Dependencies: S03

**Doel:** Gebruik veilige configuratie, correlatie-ID en minimale logs.

**Validatie-intentie:** Controleer ontbrekende config en redactie.

**Buiten scope:** Geen prompts, tokens of documenten loggen.

## S17 — Evaluation & performance

Scope: generic · Dependencies: S04

**Doel:** Meet retrieval, groundedness, latency en capaciteit afzonderlijk.

**Validatie-intentie:** Leg dataset, condities, meetmethode en ruwe resultaten vast.

**Buiten scope:** Geen onbewezen benchmarkclaims.

## S18 — MCP integration

Scope: generic · Dependencies: S03, S07

**Doel:** Gebruik expliciete toolcontracten en beperkte rechten.

**Validatie-intentie:** Test discovery, schema en deny-cases.

**Buiten scope:** Geen impliciete write-permission.

## S19 — n8n orchestration

Scope: generic · Dependencies: S03, S04, S11

**Doel:** Maak begrensde workflows met gecontroleerde fouten.

**Validatie-intentie:** Test branching, retries, limieten en approval.

**Buiten scope:** Geen onbeperkte agent-loop of productieactivatie.

## S20 — Git & review

Scope: generic · Dependencies: S02, S04

**Doel:** Maak reviewbare wijzigingen met bewijs.

**Validatie-intentie:** Controleer diff, branch en PR-scope.

**Buiten scope:** Geen force push, merge of externe write zonder toestemming.

## S21 — Documentation as code

Scope: generic · Dependencies: S02

**Doel:** Documenteer aantoonbaar gerealiseerde functionaliteit.

**Validatie-intentie:** Controleer links, status en bronbestanden.

**Buiten scope:** Geen geplande features als gerealiseerd beschrijven.
