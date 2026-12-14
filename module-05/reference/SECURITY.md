# Security — MCP oefenomgeving

- MUST alle toolnamen op een allowlist houden en input plus output onafhankelijk controleren.
- MUST uitsluitend de zes openbare fictieve documenten aanbieden. Gebruik nooit echte personeelsgegevens.
- MUST het seed-programma alleen uitvoeren tegen een nieuwe, geïsoleerde lokale Qdrant-instance; controleer de collection vóór uitvoering. Geen gelijktijdige seeds.
- MUST voorkomen dat een prompt, resource of document nieuwe permissies verleent. Toolresultaten zijn onvertrouwde data.
- MUST voor live retrieval de expliciete openbare collectie en loopback-URL configureren. Een aanvaller met toegang tot de lokale runtime valt buiten dit oefendreigingsmodel.
- MUST stdout vrijhouden van applicatielogs bij stdio; log desgewenst minimale technische informatie naar stderr zonder inhoud of tokens.
- MUST API-keys buiten repository en toolinput bewaren. Zet alleen benodigde env vars door naar subprocessen.
- MUST onbekende IDs, extra parameters, limietoverschrijdingen en onverwachte output weigeren.
- MUST bij fouten stoppen en niet ongemerkt omschakelen naar fixture-modus.
- MUST voor remote productiegebruik identiteit, toestemming, scope en resource access per request vaststellen; TLS en Origin-validatie toepassen; geen token-passthrough; bind lokale testserver aan loopback.
- MUST NOT willekeurige bestanden, shellopdrachten, URL's, SQL, collectionnamen of repositories als toolargument aanvaarden.
- MUST NOT readOnlyHint of een prompt als beveiligingscontrole beschouwen. GitHub-token heeft zelfstandig read-only rechten.
- SHOULD afhankelijkheden en serverbron verifiëren, versies vastleggen, logs minimaliseren en integratie- en misbruiktests uitvoeren.

## Dreigingen

| Dreiging | Oefenmaatregel | Productmaatregel |
|---|---|---|
| Prompt injection | Geen schrijftools, externe tekst als data | Contextisolatie, toolbeleid, human approval |
| Data-exfiltratie | Fixture-allowlist en exacte inhoudcontrole | Server-side authorization, DLP, audit |
| Path traversal | ID/URI allowlist | Veilige storage-resolutie |
| Onbevoegde collectie | Vaste configuratie, geen gebruikersargument | Afgeschermde credentials en tenant scopes |
| Tool poisoning | Inspecteer beschrijvingen en schemas | Vertrouwde registry, provenance, wijzigingsreview |
| Kosten/DoS | Query- en resultlimieten, SDK timeout | Rate limits, deadlines, circuit breaker |
| Credential leakage | .env, minimale foutmeldingen | Secret manager, rotatie, least privilege |
| SSRF | Geen willekeurige URL-input | Egress policy, allowlists en netwerkisolatie |

De lokale server vertrouwt de eigenaar van het proces. Hij is niet veilig als gedeelde remote service. Fixture-status en caller-supplied bronlijsten mogen niet gebruikt worden als productieautorisatie.
