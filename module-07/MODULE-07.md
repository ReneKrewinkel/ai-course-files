# Module 07 — Skill Analysis

*Van development backlog naar expliciete expertise voor AI-agents.*

## Moduleprofiel

Niveau: junior ontwikkelaars · Studiebelasting: 6 uur (360 minuten) · Voorkennis: module 01–06 · Talen: JavaScript en Python.

De opleiding bestaat uit veertien modules. Deze module bereidt Skill Engineering (module 08) voor. Het hoofdproject blijft Knowledge Assistant v1.0. We ontwikkelen nog geen productfunctionaliteit.

## Leerdoelen

Na afloop kan de student Skills onderscheiden van prompts, tools en workflows; generieke en projectspecifieke expertise herkennen; requirements, componenten, functies en issues analyseren; een Skill Matrix opstellen; dependencies en conflictsituaties herkennen; context scopen en budgetteren; discovery en selectie programmeren; en een onderbouwd analysevoorstel overdragen naar module 08.

## Lesprogramma

| Les | Onderwerp | Minuten |
|---|---|---:|
| 7.1 | Wat is een Skill? | 20 |
| 7.2 | Prompts, Skills, tools en workflows | 25 |
| 7.3 | Generieke en projectspecifieke expertise | 25 |
| 7.4 | Requirements en componenten analyseren | 30 |
| 7.5 | Expertise per issue identificeren | 25 |
| 7.6 | Skill dependencies en hiërarchie | 30 |
| 7.7 | Overlapping, conflicten en instructieprioriteit | 25 |
| 7.8 | Context scoping | 25 |
| 7.9 | Context budget en prioritering | 25 |
| 7.10 | Skill discovery en selectie programmeren | 35 |
| 7.11 | MCP- en n8n-expertise identificeren | 20 |
| 7.12 | Skill Matrix, traceability en review | 25 |
| 7.13 | Eindopdracht — Skill Analysis v0.7 | 30 |
| 7.14 | Kennistoets, beoordeling en overdracht | 20 |
| | **Totaal** | **360** |

## Bronmateriaal

De bijgevoegde baselinebestanden komen rechtstreeks uit modules 03, 04 en 06; alle mappings en Skill-kandidaten zijn nieuwe analysevoorstellen. De MCP-toolcontracten komen uit de in module 06 hergebruikte module-05-baseline. Er is geen productimplementatie of issue-status aangepast.

---

# Les 7.1 — Wat is een Skill?

*20 minuten*

![Wat is een Skill?](svg/01-methodiek.svg)

Een Skill is in deze cursus een herbruikbare, expliciete verzameling kennis, uitvoeringsregels, grenzen en validatie-intenties die een ontwikkelagent helpt een bepaalde verantwoordelijkheid uit te voeren. Het woord is geen garantie dat een specifieke agent deze instructies automatisch ontdekt, begrijpt of naleeft. In module 08 kiezen we een concrete representatie en schrijven we de uitvoeringsinstructies. Nu onderzoeken we alleen de behoefte.

## Van impliciete kennis naar expliciete expertise

Stel dat een junior ontwikkelaar een functie schrijft om documenten in stukken te verdelen. Een ervaren collega weet dat lege tekst geen bruikbare fragmenten oplevert, dat overlap kleiner moet zijn dan de fragmentgrootte en dat Unicode bijzondere aandacht verdient. Een agent kent wellicht algemene voorbeelden, maar weet niet automatisch welke regels in ons project gelden. De Skill Analysis haalt die kennis naar boven voordat de implementatie begint.

| Vraag | Voorbeeld |
|---|---|
| Wat moet de agent weten? | Welke grenzen gelden voor chunking? |
| Wat moet hij kunnen? | Een functiecontract toepassen en tests ontwerpen. |
| Wat mag hij niet doen? | Zonder besluit het embeddingmodel wijzigen. |
| Wat vormt het bewijs? | Testresultaten voor lege tekst en grensgevallen. |

## Een kandidaat is nog geen Skill

We gebruiken de status `CANDIDATE`. Een kandidaat beschrijft de behoefte aan expertise. Hij bevat nog geen volledig uitgewerkte procedure, scripts of uitvoeringsrechten. Een naam alleen, bijvoorbeeld “Qdrant expert”, is onvoldoende: de concrete verantwoordelijkheid en het gewenste bewijs moeten duidelijk zijn.

**Oefening:** kies uit module 02 drie handelingen waarvoor algemene programmeerkennis onvoldoende is. Noteer de specifieke kennis, een beperking en een toetsbare uitkomst. Maak nog geen SKILL.md.

---

# Les 7.2 — Prompts, Skills, tools en workflows

*25 minuten*

![Prompts, Skills, tools en workflows](svg/02-skill-vs-tool.svg)

De vier begrippen hebben verschillende verantwoordelijkheden. Een prompt geeft een taak of vraag door. Een Skill legt uit hoe een soort taak binnen afgesproken grenzen wordt aangepakt. Een tool biedt een concrete uitvoerbare handeling. Een workflow organiseert de volgorde, gegevensoverdracht en beslissingen.

| Onderdeel | Voorbeeld bij documentonderzoek | Wat het niet is |
|---|---|---|
| Prompt | Analyseer ISS-022. | Geen herbruikbare kennisbank. |
| Skill | Gebruik het vastgelegde chunkcontract en grensgevallen. | Geen uitvoerbare toegang tot bestanden. |
| MCP-tool | search_knowledge | Geen toestemming voor alle documenten. |
| n8n-workflow | WF-04 organiseert een MCP tool preview. | Geen zelfstandig kwaliteitsbewijs. |

Een Skill kan beschrijven wanneer een MCP-tool nuttig is. De host en server blijven verantwoordelijk voor autorisatie. Een n8n-workflow kan de selectie coördineren, maar een workflow mag geen open ontwerpvraag als opgelost beschouwen. Een model dat een toolnaam kent heeft daarmee nog geen toestemming die tool te gebruiken.

### Stap voor stap

1. Lees ISS-022 in de [backlog](baseline/module-04/reference/backlog.json).
2. Schrijf één zin die de taak beschrijft. Dat is een promptkandidaat.
3. Noteer welke expertise herbruikbaar is in andere issues.
4. Noteer welke handelingen echt nodig zijn. Voor deze analyse volstaat lezen; een MCP- of GitHub-write is niet nodig.
5. Beschrijf een simpele workflow: lezen → analyseren → reviewvoorstel. Er is geen uitvoeringsstap.

**Oefening:** een model stelt voor om Qdrant te wissen voordat een document wordt geïndexeerd. Welke categorie hoort bij het verbod daarop, welke bij de feitelijke delete-API en welke bij de volgorde van de verwerking? Leg uit waarom een instructie alleen geen beveiligingsgrens is.

---

# Les 7.3 — Generieke en projectspecifieke expertise

*25 minuten*

![Generieke en projectspecifieke expertise](svg/04-scope.svg)

Een Skill hoeft niet uitsluitend voor één applicatie te bestaan. Testen, Git-review en veilige configuratie zijn vaak generiek. Documentversies, interne bronmapping en de specifieke Qdrant-scope van Knowledge Assistant zijn projectafhankelijk. Het onderscheid bepaalt hoe gemakkelijk we een Skill kunnen hergebruiken.

### Drie lagen van informatie

De generieke laag bevat principes die in veel projecten geldig blijven. De projectspecifieke laag bevat de concrete contracten en architectuurkeuzes. De issue-laag beschrijft precies welke wijziging nu is toegestaan. Kopieer projectdetails niet naar een generieke Skill: leg een verwijzing naar het actuele contract vast.

Voorbeeld: S04 Testing & evidence vraagt positieve en negatieve tests en werkelijk bewijs. S12 Chunking & embeddings verwijst naar de Knowledge Assistant-contracten. ISS-022 beperkt de taak tot chunkText en contracttests. S05 JavaScript engineering en S06 Python engineering zijn taalalternatieven; beide worden alleen geselecteerd wanneer de opdracht werkelijk beide implementaties vereist.

### Granulariteit

Een Skill die “alle softwareontwikkeling” afdekt is te groot om doelgericht te selecteren. Een Skill die uitsluitend één regel in één bestand beschrijft is vaak beter een issueconstraint. Zoek een verantwoordelijkheid die herkenbaar terugkomt, een afzonderlijke validatie-intentie heeft en zonder toevallige details te beschrijven is.

**Oefening:** classificeer REST-schema's, NovaTech-documentretentie, Python virtual environments, retrybeleid en de maximale lengte van een specifieke vraag. Noteer voor elk of de regel generiek, projectgebonden of issuegebonden is. Sommige concepten hebben zowel een generiek principe als een projectinstelling.

---

# Les 7.4 — Requirements en componenten analyseren

*30 minuten*

![Requirements en componenten analyseren](svg/03-source-analysis.svg)

We gebruiken geen willekeurige lijst populaire Skills. De analyse begint met de [42 requirements](baseline/module-03/reference/requirements.json), [17 componenten](baseline/module-04/reference/components.json) en [64 functies](baseline/module-04/reference/functions.json). De IDs blijven behouden. Requirements beschrijven wat vereist is; componenten geven aan waar een verantwoordelijkheid ligt; functies maken de verantwoordelijkheid concreet.

### Uitgewerkt voorbeeld: chunking

FR-006 betreft chunking. CMP-008 is de Chunker. ISS-022 vraagt om chunkText en contracttests. De kandidaat S12 Chunking & embeddings volgt uit deze broninformatie. S04 is nodig om de contracttests te ontwerpen en bewijs vast te leggen. S01 en S02 bewaken architectuur en taakgrenzen. S03 bewaakt veilige omgang met gegevens. Het is niet nodig om de complete Qdrant-service te ontwikkelen wanneer de issuegrens alleen de chunker betreft.

### Uitgewerkt voorbeeld: autorisatie

ISS-012 koppelt FR-016, NFR-005, NFR-006, SEC-002 en SEC-007 aan CMP-003. De behoefte is niet “een AI die security begrijpt” maar expertise in server-side permissions en egressbeleid. S08 en S03 zijn relevante kandidaten. De specificatie van de identity provider is een apart ontwerpissue (ISS-002, Q-001). Een Skill mag die beslissing niet stilzwijgend nemen.

### Analyseprocedure

- Lees de requirementomschrijving en beide acceptatiecriteria.
- Zoek de primaire component en de betrokken functies.
- Lees de issuegrens, afhankelijkheden en open vragen.
- Noteer technische expertise én kwaliteitsverantwoordelijkheden.
- Schrijf per kandidaat waarom deze nodig is en welk bewijs verwacht wordt.

**Oefening:** analyseer ISS-024 (vectorrepository) en ISS-037 (kandidaatantwoord). Zoek de feitelijke bronrecords op. Leg uit waarom S13 en S15 verschillende kandidaten zijn.

---

# Les 7.5 — Expertise per issue identificeren

*25 minuten*

![Expertise per issue identificeren](svg/05-matrix.svg)

Een issue is de kleinste eenheid die we in deze cursus zelfstandig willen kunnen analyseren, plannen en controleren. Een issue kan meerdere Skills nodig hebben, maar een Skill kan ook voor meerdere issues relevant zijn. De relatie is many-to-many.

### Stap 1 — Maak de issueanalyse

Lees titel, requirements, componenten, functies, acceptatiecriteria, dependencies, deliverable, checks en openQuestions. Controleer of de issuebeschrijving genoeg informatie biedt. De bronstatus `PROPOSED` blijft ongewijzigd.

### Stap 2 — Maak een kernselectie

Voor alle oefenissues gebruiken we S01 (architectuur), S02 (issuegrens), S03 (security) en S04 (testen). Dat is een cursusconventie, geen universele verplichting. Voor implementatie- en verificatieissues wordt S20 (Git-review) voorgesteld. Specialistische kandidaten volgen de verantwoordelijkheden van componenten. Controleer die vervolgens handmatig tegen de acceptatiecriteria.

### Stap 3 — Voeg alleen noodzakelijke expertise toe

ISS-034 betreft retrieval met postfilter. S14 is een kandidaat; S13 komt via de dependencyrelatie mee. S17 is voorgesteld omdat de issuecontext een latency-eis bevat. S19 (n8n) hoeft niet te worden toegevoegd alleen omdat de vorige module n8n behandelde.

### Stap 4 — Leg onzekerheden vast

Wanneer de taalkeuze ontbreekt, noteer `UNRESOLVED`. Wanneer een ontwerpissue geen taalimplementatie vereist, noteer `NOT_APPLICABLE`. Wanneer een prerequisite niet aantoonbaar afgerond is, markeer het plan als geblokkeerd voor uitvoering.

De [volledige Skill Matrix](reference/SKILL-MATRIX.md) bevat vijftig issues. De machineleesbare versie bewaart dezelfde IDs en oorspronkelijke open vragen. Deze matrix is een voorstel voor review; de automatische koppeling op componenten is een startpunt, geen inhoudelijke goedkeuring.

**Oefening:** vergelijk ISS-022, ISS-028 en ISS-042. Verwijder één overbodige kandidaat of voeg één ontbrekende kandidaat toe, mits onderbouwd met het broncontract. Registreer een reviewbevinding in het template.

---

# Les 7.6 — Skill dependencies en hiërarchie

*30 minuten*

![Skill dependencies en hiërarchie](svg/06-dependencies.svg)

Een Skill kan andere expertise nodig hebben. S14 (RAG retrieval & context) is afhankelijk van S13 (Qdrant vector repository) en S03 (security). S13 is zelf afhankelijk van S03 en S04. We willen niet dezelfde instructies meerdere keren in het contextbudget opnemen.

### Directed acyclic graph

Een dependency is een gerichte relatie: S14 heeft S13 nodig, niet noodzakelijk andersom. De graaf hoort geen cycles te hebben. A → B → A maakt een eenduidige volgorde onmogelijk. Een afhankelijkheid betekent hier dat ondersteunende expertise beschikbaar moet zijn; het zegt niet dat productissues uitgevoerd mogen worden.

Voor S14 levert de resolver een mogelijke volgorde: S03, S04, S13, S14. Andere topologische volgordes kunnen ook geldig zijn wanneer onafhankelijke kandidaten anders worden geordend. Onze implementaties kiezen de volgorde van het catalogusrecord en de inputlijst, waardoor dezelfde invoer hetzelfde resultaat geeft.

### Onderscheid tussen twee soorten dependencies

| Skilldependency | Issuedependency |
|---|---|
| S14 vereist expertise S13. | ISS-034 vereist voorafgaande productwerkzaamheden. |
| Kan in een selectie worden opgelost. | Vereist aantoonbare issueacceptatie en bewijs. |
| Geen uitvoering van code. | Mogelijk implementatie of besluitvorming. |

Een dependency resolver mag niet veronderstellen dat een issue is afgerond omdat de juiste Skill beschikbaar is. De oefenselector blokkeert daarom elke issue met prerequisites waarvan de voltooiing niet geverifieerd is.

**Oefening:** teken S19 en zijn transitieve dependencies. Voeg op een kopie van de catalogus een terugverwijzing van S04 naar S19 toe. Voorspel wat de automatische resolver zal doen. Test dit in les 7.10.

---

# Les 7.7 — Overlapping, conflicten en instructieprioriteit

*25 minuten*

![Overlapping, conflicten en instructieprioriteit](svg/07-precedence.svg)

Skills kunnen elkaar gedeeltelijk overlappen. S03 en S08 behandelen beide autorisatie, maar op verschillende abstractieniveaus. S03 bevat generieke veiligheidsprincipes; S08 concretiseert het projectbeleid. Maak onderscheid tussen duplicatie, aanvulling en een echt conflict.

| Situatie | Classificatie | Actie |
|---|---|---|
| Twee kandidaten eisen inputvalidatie. | Overlap | Verwijs naar gedeeld contract. |
| Een Skill schrijft schema-validatie voor; een andere noemt semantische controle. | Aanvulling | Beide blijven relevant. |
| Een kandidaat zegt alle bronnen toe te staan; het project vereist scopefiltering. | Conflict | Stop; corrigeer de kandidaat. |
| Een Skill kiest een identity provider terwijl Q-001 open is. | Onbevoegde aanname | Vraag een menselijk besluit. |

### Prioriteit en conflicten

Platform- en toegangsregels vormen een harde grens. Binnen die grens gelden de goedgekeurde projectbaseline, concrete issuegrenzen en toepasselijke Skill-instructies. Deze lagen zijn een cursusmodel en geen beschrijving van de interne instructiehiërarchie van ieder AI-product. Een lagere laag mag geen bestaande verplichting verzwakken. Bij twee onverenigbare regels op hetzelfde niveau is een reviewbesluit nodig, niet een willekeurige keuze.

![Open ontwerpvragen](svg/11-blocked.svg)

![Open ontwerpvragen](svg/11-blocked.svg)

### Conflictregister

Registreer beide bronnen, exacte regel, impact, eigenaar en status. Leg pas na besluit een wijziging vast. De resolver detecteert graph-cycles en budgetproblemen, maar kan vrije tekstconflicten niet automatisch betrouwbaar beoordelen. Daarvoor gebruiken we een menselijke review en later gerichte Skill-tests.

**Oefening:** schrijf een tegenstrijdige instructie over logging: “log de volledige gebruikersvraag” tegenover “log geen documentinhoud of gevoelige invoer”. Noteer welke gegevens wél nodig zijn voor debugging en welke bron het uiteindelijke besluit moet dragen.

---

# Les 7.8 — Context scoping

*25 minuten*

![Context scoping](svg/08-context.svg)

Een agent die een eenvoudige functie implementeert heeft niet alle cursusdocumenten, alle repositorybestanden en alle toolbeschrijvingen nodig. Context scoping betekent dat we alleen informatie selecteren die relevant én toegestaan is voor de concrete opdracht.

### Contextpakket voor ISS-022

Minimaal: issuebeschrijving, relevante FR-006/NFR-007-criteria, CMP-008 en functiecontracten, S01–S04, S12 en de gekozen taalkandidaat. Voeg de relevante testfixtures toe. S20 kan van toepassing zijn op review. De volledige database, het identity provider-ontwerp en echte klantdocumenten zijn niet nodig.

De agent mag niet zomaar een verborgen of vertrouwelijk bestand openen om ontbrekende context aan te vullen. Als een contract ontbreekt, markeren we dit als blokkade. In module 05 zagen we dat MCP toegang biedt tot geselecteerde tools; toegang en noodzaak blijven verschillende begrippen.

### Praktische selectieregels

Selecteer bronversies met IDs en een hash waar reproduceerbaarheid belangrijk is. Bewaar verwijzingen in plaats van kopieën als de host gecontroleerde toegang heeft. Houd de actuele taak gescheiden van externe documenttekst. Behandel documenttekst als data; ook een Skill-catalogus uit een onbekende repository is niet automatisch vertrouwd.

**Oefening:** maak voor ISS-037 een manifest met vier bronbestanden, drie tot zes directe kandidaten en minimaal twee expliciet uitgesloten bestanden of gegevenssoorten. Onderbouw de uitsluitingen. Gebruik [CONTEXT-MANIFEST.md](templates/CONTEXT-MANIFEST.md).

---

# Les 7.9 — Context budget en prioritering

*25 minuten*

![Context budget en prioritering](svg/09-budget.svg)

Een model kan slechts een begrensde hoeveelheid context verwerken. Bovendien kosten input en output vaak geld. Een Skill-selectie moet dus ook praktisch binnen het beschikbare budget passen.

### Rekenvoorbeeld

We gebruiken een fictief budget van 16.000 tokens. Vaste instructies gebruiken 2.000 tokens, issue en ontwerp 3.000, geselecteerde Skills 4.000, toolcontext 2.000 en gereserveerde output 3.000. Het totaal is 14.000; er blijven 2.000 tokens vrij. Deze aantallen zijn illustratief en geen gemeten modelwaarden.

De oefencode gebruikt een andere, eenvoudige fixture: vast budgetgebruik 6.000 en 350 tokens per geselecteerde kandidaat, inclusief unieke transitieve dependencies. De werkelijke Skill-bestanden bestaan nog niet; schattingen zijn dus geen echte tokenmetingen. Gebruik bij een echt systeem de tokenizer en limieten van het gekozen model en reserveer ook toolresultaten en uitvoer.

### Wanneer het budget niet past

Verwijder eerst niet-relevante, niet-verplichte context. Verklein een issue wanneer dat nodig is. Verwijs gecontroleerd naar uitgebreide bronnen. Verwijder nooit verplichte securityregels alleen om de aanvraag kleiner te maken. Als de minimale verplichte context niet past: `BLOCKED` en menselijke review.

**Oefening:** bereken het totale budget voor acht unieke kandidaten van 350 tokens met 6.000 vaste tokens. Is een limiet van 8.000 haalbaar? Wat verandert als twee kandidaten dezelfde dependency hebben? Controleer met de selector.

---

# Les 7.10 — Skill discovery en selectie programmeren

*35 minuten*

![Skill discovery en selectie programmeren](svg/10-discovery.svg)

We ontwikkelen een eenvoudige, deterministische selectieprocedure in JavaScript en Python. Er is geen LLM nodig. Dezelfde catalogus en dezelfde input moeten dezelfde selectie opleveren. Het programma analyseert uitsluitend voorstellen: het opent geen externe verbindingen, maakt geen GitHub-issues aan en voert geen Skill uit.

## Installatie

Gebruik Node.js LTS en Python 3.12 of hoger. Voor deze oefening zijn geen externe dependencies of API-keys nodig. Open een terminal in de uitgepakte pakketdirectory.

### Stap 1 — Catalogus lezen

De catalogus bevat `id`, `name`, `scope`, `dependencies`, `objective`, `checks`, `exclusions` en `status`. De matrix bevat issue-ID, taalkeuze, directe Skill-IDs, open vragen en issuedependencies. Gebruik uitsluitend bekende IDs. De fixture bestaat uit de daadwerkelijke bron-ID's uit modules 03–06 en onze voorgestelde koppelingen.

### Stap 2 — Dependency resolver

Maak een map op ID. Bezoek iedere gevraagde kandidaat en eerst zijn dependencies. Een actieve set detecteert cycles; een done-set voorkomt duplicatie. Een onbekende kandidaat veroorzaakt een fout. Het resultaat is een topologische volgorde van unieke kandidaten.

### Stap 3 — Selectie en budget

Voeg de expliciet gekozen taal toe. Bij een ontwerpissue is taal `none` verplicht. Controleer de tokenwaarden en tel de unieke kandidaten bij het vaste budget op. Open vragen en niet-geverifieerde prerequisites veroorzaken redenen voor blokkering. Het resultaat is `BLOCKED` of `REVIEW_REQUIRED`, nooit `APPROVED`.

### JavaScript — volledige selector

```javascript
// Read-only analysis: never execute tasks or modify issue status.
export function resolveSkills(catalog, requested) {
  const map = new Map(catalog.map(s => [s.id, s]));
  if (map.size !== catalog.length) throw Error('DUPLICATE_SKILL');
  const ordered = [], active = new Set(), done = new Set();
  function visit(id) {
    if (active.has(id)) throw Error('DEPENDENCY_CYCLE');
    if (done.has(id)) return;
    if (!map.has(id)) throw Error('UNKNOWN_SKILL');
    active.add(id);
    for (const dep of map.get(id).dependencies) visit(dep);
    active.delete(id); done.add(id); ordered.push(id);
  }
  for (const id of requested) visit(id);
  return ordered;
}
export function selectSkills(catalog, row, language, budget, fixed, sizes) {
  if (!row) throw Error('UNKNOWN_ISSUE');
  if (!['javascript','python','both','none'].includes(language)) throw Error('INVALID_LANGUAGE');
  if (row.languageChoice === 'NOT_APPLICABLE' && language !== 'none') throw Error('DESIGN_LANGUAGE');
  const reasons = [];
  if (row.languageChoice !== 'NOT_APPLICABLE' && language === 'none') reasons.push('LANGUAGE_UNRESOLVED');
  const requested = [...row.skills];
  if (['javascript','both'].includes(language)) requested.push('S05');
  if (['python','both'].includes(language)) requested.push('S06');
  const ordered = resolveSkills(catalog, requested);
  if (![budget,fixed,...ordered.map(id=>sizes[id])].every(v=>Number.isSafeInteger(v)&&v>=0)) throw Error('INVALID_BUDGET');
  const total = fixed + ordered.reduce((sum,id)=>sum+sizes[id],0);
  if (!Number.isSafeInteger(total)) throw Error('INVALID_BUDGET');
  if (total > budget) reasons.push('CONTEXT_BUDGET');
  if (row.openQuestions.length) reasons.push('OPEN_QUESTIONS');
  if (row.dependencies.length) reasons.push('PREREQUISITES_UNVERIFIED');
  return {issueId:row.issueId,ordered,total,budget,reasons,status:reasons.length?'BLOCKED':'REVIEW_REQUIRED'};
}
```

### Python — volledige selector

```python
"""Read-only analysis. No task execution or status changes."""
def resolve_skills(catalog, requested):
    lookup = {s['id']: s for s in catalog}
    if len(lookup) != len(catalog):
        raise ValueError('DUPLICATE_SKILL')
    ordered, active, done = [], set(), set()
    def visit(sid):
        if sid in active:
            raise ValueError('DEPENDENCY_CYCLE')
        if sid in done:
            return
        if sid not in lookup:
            raise ValueError('UNKNOWN_SKILL')
        active.add(sid)
        for dep in lookup[sid]['dependencies']:
            visit(dep)
        active.remove(sid)
        done.add(sid)
        ordered.append(sid)
    for sid in requested:
        visit(sid)
    return ordered


def select_skills(catalog, row, language, budget, fixed, sizes):
    if row is None:
        raise ValueError('UNKNOWN_ISSUE')
    if language not in ('javascript', 'python', 'both', 'none'):
        raise ValueError('INVALID_LANGUAGE')
    if row['languageChoice'] == 'NOT_APPLICABLE' and language != 'none':
        raise ValueError('DESIGN_LANGUAGE')
    reasons = []
    if row['languageChoice'] != 'NOT_APPLICABLE' and language == 'none':
        reasons.append('LANGUAGE_UNRESOLVED')
    requested = list(row['skills'])
    if language in ('javascript', 'both'):
        requested.append('S05')
    if language in ('python', 'both'):
        requested.append('S06')
    ordered = resolve_skills(catalog, requested)
    values = [budget, fixed] + [sizes.get(s) for s in ordered]
    if any(type(v) is not int or not 0 <= v <= 9007199254740991 for v in values):
        raise ValueError('INVALID_BUDGET')
    total = sum(values[1:])
    if total > 9007199254740991:
        raise ValueError('INVALID_BUDGET')
    if total > budget:
        reasons.append('CONTEXT_BUDGET')
    if row['openQuestions']:
        reasons.append('OPEN_QUESTIONS')
    if row['dependencies']:
        reasons.append('PREREQUISITES_UNVERIFIED')
    return dict(issueId=row['issueId'], ordered=ordered, total=total,
                budget=budget, reasons=reasons,
                status='BLOCKED' if reasons else 'REVIEW_REQUIRED')
```

### Stap 4 — Uitvoeren

```bash
node examples/javascript/demo.mjs ISS-022 javascript
python examples/python/demo.py ISS-022 javascript
```

Beide geven dezelfde ordening en dezelfde budgetuitkomst. De status is BLOCKED zolang de issueprerequisites niet zijn geverifieerd. Een budgetoverschrijding is een aanvullende blokkade, niet de enige.

```bash
node --test examples/javascript/selector.test.mjs
cd examples/python
python -m unittest -v
```

Elke suite telt twintig tests. De tests controleren onder andere cycle detection, onbekende IDs, taalkeuze, limieten, open vragen en alle vijftig matrixregels. Ze verifiëren niet dat de inhoud van een Skill correct is of dat een issue klaar is voor implementatie.

**Oefening:** selecteer ISS-002 met taal none, ISS-037 met python en ISS-022 met both. Vergelijk resultaten. Verander de limiet in de demo naar 7.000 en registreer de extra blokkade. Herstel het bestand. Voeg een test toe voor een onbekende transitieve dependency.

---

# Les 7.11 — MCP- en n8n-expertise identificeren

*20 minuten*

![MCP- en n8n-expertise identificeren](svg/12-workflow.svg)

De bestaande development backlog gaat over de productarchitectuur uit module 03. MCP en n8n zijn in modules 05 en 06 als cursusintegraties uitgewerkt. Daarom bewaren we hun Skill-koppelingen in afzonderlijke catalogi; we veranderen de productbacklog niet stilzwijgend.

De [MCP-toolcatalogus](baseline/module-06/reference/mcp-tools.json) bevat zes tools. De [workflowcontracten](baseline/module-06/reference/workflow-contracts.json) bevatten 21 workflows. S18 en S19 zijn generieke kandidaten voor protocolintegratie en orkestratie. Voor search_knowledge zijn S14, S03 en S04 ook relevant; voor validate_response is S15 relevant. De werkelijk benodigde selectie hangt af van het doel van het issue of workflowontwerp.

### Voorbeeld WF-04

Een MCP tool preview vereist kennis van de tool-inputschema's, toegestane toolnamen en read-only gedrag. De workflow moet geen productiegegevens muteren. We stellen S18, S19, S03 en S04 voor. S07 en S11 komen via dependencies mee. Dit is een voorstel, geen bewering dat de workflow al live is uitgevoerd.

### Voorbeeld WF-06A / WF-06B

Reviewvoorstel en menselijke goedkeuring zijn niet hetzelfde als toestemming om een externe GitHub-write uit te voeren. Expertise in idempotency, foutafhandeling, security en testbewijs is nodig. De eerdere module leverde een lokale oefenmodus; behoud de beperking.

**Oefening:** selecteer expertise voor WF-L04. Lees het echte contract. Welke aanvullende kennis is nodig voor een begrensde agent? Welke live-teststatus is nog open? Noteer wat niet als voltooid bewijs mag worden geregistreerd.

---

# Les 7.12 — Skill Matrix, traceability en review

*25 minuten*

![Skill Matrix, traceability en review](svg/13-evidence.svg)

Een matrix is pas bruikbaar wanneer we kunnen herleiden waarom een kandidaat bestaat en waar deze wordt gebruikt. Daarom maken we zowel issue → Skills als requirement/component/functie → issues → Skills zichtbaar. De omgekeerde mapping is afgeleid uit de directe issuekoppelingen; transitieve dependencies staan in de catalogus en worden bij selectie opgelost.

### Controlelijst

- Heeft ieder bronissue precies één matrixrecord?
- Zijn requirement-, component-, functie- en issue-ID's bekend en ongewijzigd?
- Bestaat iedere voorgestelde Skill in de catalogus?
- Zijn er cycles in de Skilldependencygraaf?
- Zijn open vragen en issuedependencies behouden?
- Is iedere koppeling inhoudelijk onderbouwd en door een mens beoordeeld?
- Zijn MCP- en workflow-koppelingen los van de productbacklog gehouden?

Structurele controles kunnen de eerste vijf vragen deels automatiseren. De inhoudelijke review blijft mensenwerk. Een matrix met 100% structurele dekking kan nog steeds onjuiste of overbodige Skills bevatten.

### Reviewprocedure

Selecteer eerst één ontwerpissue, één implementatieissue en één verificatieissue. Laat een medestudent de koppelingen beoordelen tegen de oorspronkelijke acceptatiecriteria. Registreer bevindingen als `OPEN`, `RESOLVED` of `DEFERRED` met eigenaar en besluit. Houd kandidaatstatus en issuegoedkeuring gescheiden.

**Oefening:** controleer de machineleesbare maps in `reference/`. Zoek alle issues die FR-008 vermelden. Leg uit waarom een requirement meerdere kandidaten nodig kan hebben. Voeg een gemotiveerde reviewbevinding toe.

---

# Les 7.13 — Eindopdracht — Skill Analysis v0.7

*30 minuten*

![Eindopdracht — Skill Analysis v0.7](svg/14-review.svg)

## Opdracht

Lever een reviewbare Skill Analysis voor Knowledge Assistant v1.0 op. Gebruik de volledige referentiecatalogus als vertrekpunt; werk zelfstandig een representatieve doorsnede van zes issues uit. Neem minimaal één ontwerpissue met een open vraag, één documentlifecycle-issue, één RAG-issue, één securityissue, één implementatieissue en één verificatieissue. Kies zes verschillende issues die samen deze categorieën afdekken.

### Werkvolgorde

1. Kopieer de voorgestelde catalogus en matrix naar je eigen werkdirectory. Bewaar de baseline ongewijzigd.
2. Controleer bron-IDs, acceptatiecriteria en dependencies van je zes issues.
3. Herzie waar nodig de directe kandidaten. Schrijf een inhoudelijke onderbouwing per geselecteerde kandidaat, niet alleen per component.
4. Maak twee contextmanifesten en bereken het budget met reserve.
5. Analyseer minimaal één overlappende en één tegenstrijdige instructie. Registreer een besluitvoorstel.
6. Selecteer expertise voor één MCP-tool en één n8n-workflow; leg vast dat live-teststatus geen productbewijs is.
7. Voer de JavaScript- en Python-tests uit en voeg één extra negatief scenario toe.
8. Maak een reviewrapport. Geef geen `APPROVED` zonder daadwerkelijke docent- of reviewerbeslissing.

### Eindproducten

- Skill Catalog met doel, scope, dependencies en validatie-intentie.
- Skill Matrix met zes inhoudelijk beoordeelde issuekoppelingen plus de ongewijzigde voorstellen voor de overige issues.
- Twee contextmanifesten met tokenbegroting.
- Conflictregister en Skill Selection Plan.
- Eén MCP- en één workflowanalyse.
- Werkelijke testuitvoer en lijst van openstaande beperkingen.

### Acceptatiecriteria

De baseline is traceerbaar; geen onbekende IDs; geen cycles; geen stille taal- of architectuurkeuze; geen vertrouwelijke data; budgetoverschrijding blokkeert; conflictsituatie is vastgelegd; geen fictieve PASS; de student kan alle zes keuzes mondeling toelichten.

**Reflectie:** welke kandidaat is zo generiek dat deze in andere projecten herbruikbaar is? Welke moet worden opgesplitst? Welke instructie moet uitsluitend in het projectcontract blijven?

---

# Les 7.14 — Kennistoets, beoordeling en overdracht

*20 minuten*

![Kennistoets, beoordeling en overdracht](svg/15-next.svg)

De kennistoets bestaat uit twintig vragen. Gebruik het [toetsdocument](teacher/KENNISTOETS.md) zonder antwoordmodel tijdens de toets. Minimaal vijftien correcte antwoorden zijn vereist. De eindbeoordeling kijkt ook naar analysekwaliteit, codebegrip, veiligheid en bewijs.

In module 08 gaan we kandidaten omzetten naar formele Skills. Daar worden objective, inputs, outputs, constraints, tools, procedures, stopcondities, validatie en completion evidence uitgewerkt. De catalogus uit deze module is dus input voor engineering, niet het eindresultaat van engineering.

We verwachten dat de student zelfstandig kan uitleggen waarom een Skill nodig is, op welke bron deze is gebaseerd en wanneer de Skill juist niet gebruikt moet worden. Het is niet voldoende om zoveel mogelijk instructies in een agent te laden.

**Afronding:** gebruik de [Definition of Done](teacher/DEFINITION-OF-DONE.md), registreer de feitelijk uitgevoerde tests en laat het analysevoorstel beoordelen.

---

## Bijlagen

- [Volledige kandidaatcatalogus](reference/SKILL-CATALOG.md)
- [Volledige Skill Matrix](reference/SKILL-MATRIX.md)
- [Skill Selection Plan](templates/SELECTION-PLAN.md)
- [Docentenhandleiding](teacher/DOCENTENHANDLEIDING.md)
- [Beoordelingsrubric](teacher/BEOORDELING.md)
- [Validatie](VALIDATION.md)

## Begrippenlijst

| Begrip | Uitleg |
|---|---|
| Skill-kandidaat | Voorgestelde herbruikbare expertise; nog geen gevalideerde Skill. |
| Scope | Afbakening van verantwoordelijkheid en toegestane informatie. |
| Discovery | Het vinden van beschikbare kandidaten. |
| Selectie | Het kiezen van toepasselijke kandidaten. |
| Dependency | Verwijzing naar ondersteunende expertise of voorafgaande werkzaamheden. |
| Cycle | Circulaire afhankelijkheid. |
| Topologische volgorde | Volgorde waarbij prerequisites vóór afhankelijke elementen komen. |
| Context budget | Maximale beschikbare context inclusief reserve. |
| Context manifest | Overzicht van gekozen bronnen, uitsluitingen en budget. |
| Traceability | Herleidbaarheid van eis, issue, expertise en bewijs. |
| Conflictregister | Vastlegging van onverenigbare regels en besluitvorming. |
| Completion evidence | Aantoonbaar, daadwerkelijk verkregen bewijs. |

**Analyse before engineering. AI executes. Humans engineer.**
