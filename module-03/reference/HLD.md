# High Level Design — Knowledge Assistant v1.0

Status: PROPOSED — no approval.

## Introduction

NovaTech (fictief, 45 medewerkers), RAG-pilot.

## Problem Statement

Informatie verspreid, herhaalde vragen, verouderde bronnen.

## Objective

Centrale kennisvoorziening met controleerbare bronnen en expliciete ontbrekende kennis.

## Stakeholders

Medewerkers, beheerders, management, documenteigenaren, ontwikkelaars en security.

## Scope

Markdown/TXT, CRUD, versiebeheer, REST, RAG en RBAC. Geen PDF, OCR, mobiele app, spraak of multi-tenant.

## Functional Requirements

| ID | Eis |
|---|---|
| FR-001 | Vraag ontvangen |
| FR-002 | Gebruikersvraag valideren |
| FR-003 | Document toevoegen |
| FR-004 | Document wijzigen |
| FR-005 | Document verwijderen |
| FR-006 | Document in chunks verdelen |
| FR-007 | Embeddings genereren |
| FR-008 | Relevante toegestane fragmenten zoeken |
| FR-009 | Context samenstellen |
| FR-010 | Antwoord op basis van context genereren |
| FR-011 | Bronnen vermelden |
| FR-012 | Onvoldoende informatie signaleren |
| FR-013 | Antwoord valideren |
| FR-014 | Herindexering ondersteunen |
| FR-015 | REST API aanbieden |
| FR-016 | Identiteit en rechten controleren |
| FR-017 | Systeemgebeurtenissen registreren |
| FR-018 | Indexeringsstatus aanbieden |

## Non-functional Requirements

| ID | Eis |
|---|---|
| NFR-001 | Vector retrieval p95 maximaal 2 seconden |
| NFR-002 | Volledig antwoord p95 maximaal 15 seconden |
| NFR-003 | Minimaal 10.000 chunks ondersteunen |
| NFR-004 | Geen API-keys in broncode |
| NFR-005 | Geen ongeautoriseerde documentwijzigingen |
| NFR-006 | Alleen goedgekeurde externe AI-verwerking |
| NFR-007 | Afgebakende componentverantwoordelijkheden |
| NFR-008 | Automatische tests voor kritieke logica |
| NFR-009 | Gecontroleerde externe fouten |
| NFR-010 | Gelijk extern API-contract in JS en Python |
| NFR-011 | Request-ID voor iedere aanvraag |
| NFR-012 | Geen ongecontroleerde duplicaten na herindexering |
| NFR-013 | Gedocumenteerde herstelprocedure |
| NFR-014 | Vastgelegde retrieval- en generatie-evaluatie |
Meetcondities nog goedkeuren.

## Architecture

Modular monolith per taal, Express/FastAPI, externe Qdrant en AI, lokale SQLite en bestanden, identity provider.

## Components

| ID | Component |
|---|---|
| CMP-001 | REST API |
| CMP-002 | Authentication Service |
| CMP-003 | Authorization Service |
| CMP-004 | Document Manager |
| CMP-005 | Document Storage |
| CMP-006 | Metadata Repository |
| CMP-007 | Indexing Service |
| CMP-008 | Chunker |
| CMP-009 | Embedding Adapter |
| CMP-010 | Vector Repository |
| CMP-011 | Retrieval Service |
| CMP-012 | Context Builder |
| CMP-013 | Generation Adapter |
| CMP-014 | Response Validator |
| CMP-015 | RAG Orchestrator |
| CMP-016 | Logging Service |
| CMP-017 | Source Resolver |

## Interfaces

Zie contracts/API.md; JSON, versie v1, authenticatie en autorisatie.

## Data Model

Document, DocumentVersion, Chunk, IndexJob, tijdelijke Question/Answer, SourceReference. SQLite voor metadata, files voor inhoud, Qdrant voor vectoren.

## Dataflows

DF-001 toevoegen, DF-002 bijwerken, DF-003 verwijderen, DF-004 vragen. Zie diagrams/. Nieuwe versie pas activeren na succesvolle indexering; autorisatie en actieve versie vóór AI-context.

## Architecture Decisions

Vijf voorgestelde ADR’s in decisions/.

## Security

| ID | Eis |
|---|---|
| SEC-001 | Beschermde endpoints authenticeren |
| SEC-002 | Permissions controleren voor acties |
| SEC-003 | Alleen toegestane actieve documentversies ophalen |
| SEC-004 | Documenten als onvertrouwde data behandelen |
| SEC-005 | Geen API-keys in prompts, output of logs |
| SEC-006 | Geen gegenereerde code uitvoeren |
| SEC-007 | Goedgekeurd gegevensbeleid volgen |
| SEC-008 | Request- en gebruikslimieten afdwingen |
| SEC-009 | Auditgebeurtenissen registreren |
| SEC-010 | Geen geheimen of stack traces in gebruikersfouten |

## Risks

Zie RISKS.md.

## Test Strategy

Unit, integration, contract, E2E, security, performance, recovery en RAG-evaluatie. Streef Hit Rate@3 ≥85%, ontbrekende kennis ≥95% op representatieve dataset; alle verplichte tests geslaagd; geen onbekende bronnen of ongeautoriseerde toegang.

## Traceability

Zie TRACEABILITY.md; testkoppelingen gepland, geen bewijs van uitvoering.

## Assumptions

A-001 vijf gelijktijdige gebruikers; A-002 10.000 chunks; A-003 Nederlands; A-004 goedgekeurde AI-provider; A-005 documenteigenaarschap. Alle onbevestigd.

## Open Questions

Q-001 identity provider; Q-002 extern gegevensbeleid; Q-003 bewaartermijn; Q-004 testomgeving; Q-005 budget. Alle open, blokkerend voor productie. Q-006 meertaligheid niet blokkerend.

## Approval

NOT REVIEWED. Human approval required.
