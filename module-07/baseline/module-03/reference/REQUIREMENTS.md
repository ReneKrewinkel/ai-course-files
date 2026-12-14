# Requirementsbaseline — PROPOSED

Alle eisen zijn ontwerpvoorstellen. Geen implementatie of testuitvoering wordt geclaimd.

## FR-001 — Vraag ontvangen

Status: PROPOSED · Prioriteit: MUST · Component: CMP-001 · Test: TC-001

**Acceptatiecriteria**

- Een geauthenticeerde medewerker kan POST /api/v1/questions aanroepen; response voldoet aan contract.
- Ongeldige of onbevoegde aanvragen krijgen een gecontroleerde fout; geen AI-aanroep.

**Testprocedure:** Stel een geldige en een onbevoegde vraag; inspecteer respons en provider-spy.

## FR-002 — Gebruikersvraag valideren

Status: PROPOSED · Prioriteit: MUST · Component: CMP-001 · Test: TC-002

**Acceptatiecriteria**

- Vraag is een string van 1–1000 Unicode-codepoints en bevat niet uitsluitend witruimte.
- Getal, leegte, ontbrekend veld, extra veld of >1000 codepoints wordt 400.

**Testprocedure:** Verzend grensgevallen en registreer externe aanroepen.

## FR-003 — Document toevoegen

Status: PROPOSED · Prioriteit: MUST · Component: CMP-004 · Test: TC-003

**Acceptatiecriteria**

- Admin kan geldige Markdown/TXT toevoegen; duurzame metadata, bestand en job worden geregistreerd vóór 202.
- Ongeldige inhoud, ongeldige bestandsnaam of onbevoegde rol veroorzaakt geen actieve versie.

**Testprocedure:** Voeg een document toe, onderbreek opslag en controleer database en job.

## FR-004 — Document wijzigen

Status: PROPOSED · Prioriteit: MUST · Component: CMP-004 · Test: TC-004

**Acceptatiecriteria**

- Een geldige wijziging creëert een immutable nieuwe versie; bestaande actieve versie blijft beschikbaar totdat nieuwe generatie is geverifieerd.
- Mislukte wijziging mag oude versie niet deactiveren of overschrijven.

**Testprocedure:** Wijzig 28 naar 30 dagen; forceer indexfout en herhaal na herstel.

## FR-005 — Document verwijderen

Status: PROPOSED · Prioriteit: MUST · Component: CMP-004 · Test: TC-005

**Acceptatiecriteria**

- Verwijderen deactiveert toegang duurzaam voordat fysieke cleanup start.
- Mislukte cleanup mag toegang niet herstellen; retry is veilig.

**Testprocedure:** Verwijder document bij Qdrant-uitval; verifieer dat retrieval en directe bronopvraging blokkeren.

## FR-006 — Document in chunks verdelen

Status: PROPOSED · Prioriteit: MUST · Component: CMP-008 · Test: TC-006

**Acceptatiecriteria**

- Niet-lege tekst wordt deterministisch in geordende chunks verdeeld met ingestelde overlap.
- Lege tekst geeft geen chunks; ongeldige grootte/overlap wordt afgekeurd.

**Testprocedure:** Test ABCDEFGHIJ bij 4/1, Unicode en ongeldige configuratie.

## FR-007 — Embeddings genereren

Status: PROPOSED · Prioriteit: MUST · Component: CMP-009 · Test: TC-007

**Acceptatiecriteria**

- Embeddingadapter retourneert een eindige vector met afgesproken dimensie en profiel.
- Verkeerde dimensie, ongeldige vector of providerfout leidt niet tot activatie.

**Testprocedure:** Gebruik een fake provider met geldige en afwijkende vectoren.

## FR-008 — Relevante toegestane fragmenten zoeken

Status: PROPOSED · Prioriteit: MUST · Component: CMP-011 · Test: TC-008

**Acceptatiecriteria**

- Zoekopdracht is beperkt tot toegestane actieve generatie-ID’s; maximaal K gevalideerde resultaten.
- Niet-toegestane, verouderde of ongeldige resultaten komen niet in context; lege hits zijn geen infrastructuurfout.

**Testprocedure:** Gebruik toegestane, verboden en staged points; forceer Qdrant-fout.

## FR-009 — Context samenstellen

Status: PROPOSED · Prioriteit: MUST · Component: CMP-012 · Test: TC-009

**Acceptatiecriteria**

- Context bevat alleen geverifieerde fragmenten binnen het budget, met unieke tijdelijke bron-ID’s.
- Onvertrouwde metadata of tekst kan geen systeeminstructie worden; overschrijding leidt tot begrensde context of stop.

**Testprocedure:** Bouw context met lange tekst en dubbele brongegevens; inspecteer promptstructuur.

## FR-010 — Antwoord op basis van context genereren

Status: PROPOSED · Prioriteit: MUST · Component: CMP-013 · Test: TC-010

**Acceptatiecriteria**

- Generationadapter ontvangt alleen goedgekeurde context en levert kandidaat-JSON volgens schema.
- Timeout, incomplete output of weigering wordt als gecontroleerde fout behandeld.

**Testprocedure:** Gebruik stub-responses met geldig, geweigerd en onvolledig antwoord.

## FR-011 — Bronnen vermelden

Status: PROPOSED · Prioriteit: MUST · Component: CMP-017 · Test: TC-011

**Acceptatiecriteria**

- Elke publieke bron verwijst naar dezelfde documentversie, bestandsnaam en chunk als de gebruikte tijdelijke bron.
- Onbekende ID, ingetrokken scope of gewijzigde actieve generatie wordt geweigerd.

**Testprocedure:** Simuleer S1 en S999; wijzig versie tussen generatie en publicatie.

## FR-012 — Onvoldoende informatie signaleren

Status: PROPOSED · Prioriteit: MUST · Component: CMP-015 · Test: TC-012

**Acceptatiecriteria**

- Geen bruikbare context leidt tot insufficient_context met lege bronlijst.
- Qdrant-uitval wordt niet vertaald naar ontbrekende kennis.

**Testprocedure:** Vraag naar vliegticketprijzen en simuleer een databasefout.

## FR-013 — Antwoord valideren

Status: PROPOSED · Prioriteit: MUST · Component: CMP-014 · Test: TC-013

**Acceptatiecriteria**

- Kandidaatantwoord voldoet aan schema, statusregels en bronmapping.
- Ongeldig JSON, onbekende bron of answered zonder bronnen wordt geweigerd.

**Testprocedure:** Valideer gemanipuleerde fixtures; beoordeel feiten afzonderlijk.

## FR-014 — Herindexering ondersteunen

Status: PROPOSED · Prioriteit: MUST · Component: CMP-007 · Test: TC-014

**Acceptatiecriteria**

- Herindexering bouwt nieuwe indexgeneratie van dezelfde inhoudsversie; activatie gebeurt pas na verificatie.
- Dubbele retry of verouderde job kan actieve pointer niet overschrijven.

**Testprocedure:** Herindexeer tweemaal en simuleer late worker en gedeeltelijke upsert.

## FR-015 — REST API aanbieden

Status: PROPOSED · Prioriteit: MUST · Component: CMP-001 · Test: TC-015

**Acceptatiecriteria**

- Alle in scope endpoints volgen het versiegebonden API-contract en statuscodes.
- Niet-toegestane methoden/velden en ontbrekende objecten leveren afgesproken fout.

**Testprocedure:** Voer contracttests uit op beide alternatieve backends.

## FR-016 — Identiteit en rechten controleren

Status: PROPOSED · Prioriteit: MUST · Component: CMP-003 · Test: TC-016

**Acceptatiecriteria**

- Identiteit wordt geverifieerd en permission en documentklasse worden per handeling gecontroleerd.
- Zelf opgegeven role of vervalst token geeft geen rechten.

**Testprocedure:** Test employee, admin, onbekende rol en ontbrekende/ongeldige identiteit.

## FR-017 — Systeemgebeurtenissen registreren

Status: PROPOSED · Prioriteit: MUST · Component: CMP-016 · Test: TC-017

**Acceptatiecriteria**

- Kritieke beheeracties en systeemfouten hebben request-ID, actor-ID indien beschikbaar, actie, uitkomst en tijd.
- Geheimen, volledige prompts en ongeautoriseerde inhoud staan niet in logs.

**Testprocedure:** Inspecteer logs voor geslaagde en geweigerde actie met herkenbare synthetische secret.

## FR-018 — Indexeringsstatus aanbieden

Status: PROPOSED · Prioriteit: MUST · Component: CMP-007 · Test: TC-018

**Acceptatiecriteria**

- Admin kan duurzame jobstatus met queued/running/succeeded/failed opvragen.
- Onbekende job geeft 404; employee krijgt geen beheerstatus; fout bevat geen stack trace.

**Testprocedure:** Volg job bij succes, fout en restart; controleer rechten.

## NFR-001 — Vector retrieval p95 maximaal 2 seconden

Status: PROPOSED · Prioriteit: MUST · Component: CMP-011 · Test: TC-NFR-001

**Acceptatiecriteria**

- Retrieval p95 ≤ 2000 ms onder vastgelegde benchmarkcondities, inclusief afgesproken retrievalgrens.
- Foutpercentage en maximum worden apart gerapporteerd; mislukte pogingen niet stilzwijgend weglaten.

**Testprocedure:** Meet minimaal 100 representatieve pogingen met vijf gebruikers en 10.000 chunks.

## NFR-002 — Volledig antwoord p95 maximaal 15 seconden

Status: PROPOSED · Prioriteit: MUST · Component: CMP-015 · Test: TC-NFR-002

**Acceptatiecriteria**

- End-to-end vraagafhandeling p95 ≤ 15000 ms onder overeengekomen omstandigheden.
- Timeouts en fouten worden apart gerapporteerd; snelle foutresponse telt niet als succesvolle beantwoording.

**Testprocedure:** Meet van ontvangst tot complete response met provider en warm-up vastgelegd.

## NFR-003 — Minimaal 10.000 chunks ondersteunen

Status: PROPOSED · Prioriteit: MUST · Component: CMP-010 · Test: TC-NFR-003

**Acceptatiecriteria**

- Index ondersteunt minstens 10.000 actieve chunks met één afgesproken embeddingprofiel.
- Bij overschrijding of infrastructuurfout geen corrupte activatie.

**Testprocedure:** Indexeer synthetische dataset en voer zoek- en hersteltests uit.

## NFR-004 — Geen API-keys in broncode

Status: PROPOSED · Prioriteit: MUST · Component: CMP-016 · Test: TC-NFR-004

**Acceptatiecriteria**

- API-keys worden via beschermde configuratie geleverd; repo en build-output bevatten geen sleutels.
- Secret scan en loginspectie detecteren testlek; publicatie stopt.

**Testprocedure:** Voer secret scanning en configuratiereview uit zonder echte keys te publiceren.

## NFR-005 — Geen ongeautoriseerde documentwijzigingen

Status: PROPOSED · Prioriteit: MUST · Component: CMP-003 · Test: TC-NFR-005

**Acceptatiecriteria**

- Documentwijzigingen zijn alleen mogelijk voor bevoegde admins.
- Onbevoegde add/update/delete/reindex wijzigt geen bestand, job, pointer of vector.

**Testprocedure:** Vergelijk opslag vóór en na geweigerde acties.

## NFR-006 — Alleen goedgekeurde externe AI-verwerking

Status: PROPOSED · Prioriteit: MUST · Component: CMP-003 · Test: TC-NFR-006

**Acceptatiecriteria**

- Verwerking door externe AI is beperkt tot goedgekeurde gegevens en providers.
- Niet-goedgekeurde klasse of onbekend beleid blokkeert verzending.

**Testprocedure:** Controleer egress met synthetische data en fake provider.

## NFR-007 — Afgebakende componentverantwoordelijkheden

Status: PROPOSED · Prioriteit: MUST · Component: CMP-015 · Test: TC-NFR-007

**Acceptatiecriteria**

- Componenten hebben afgebakende verantwoordelijkheid en gedocumenteerde dependencyrichting.
- Geen database- of providerlogica in pure chunker of validator; geen verborgen cross-module write.

**Testprocedure:** Review code tegen componentcontracten en importgraaf.

## NFR-008 — Automatische tests voor kritieke logica

Status: PROPOSED · Prioriteit: MUST · Component: CMP-014 · Test: TC-NFR-008

**Acceptatiecriteria**

- Alle kritieke logische regels hebben automatische positieve en negatieve tests.
- Een bewust geïntroduceerde contractfout laat ten minste één relevante test falen.

**Testprocedure:** Draai unit tests en voer één gecontroleerde mutatie uit.

## NFR-009 — Gecontroleerde externe fouten

Status: PROPOSED · Prioriteit: MUST · Component: CMP-015 · Test: TC-NFR-009

**Acceptatiecriteria**

- Externe fout resulteert in begrensde, begrijpelijke response en herstelbare toestand.
- Geen onbeperkte retry, ongecontroleerde stack trace of activering na fout.

**Testprocedure:** Simuleer timeout, 429 en Qdrant-uitval.

## NFR-010 — Gelijk extern API-contract in JS en Python

Status: PROPOSED · Prioriteit: MUST · Component: CMP-001 · Test: TC-NFR-010

**Acceptatiecriteria**

- JavaScript en Python implementeren dezelfde HTTP-contracten en businessregels.
- Verschil in contract of status voor dezelfde fixture blokkeert acceptatie.

**Testprocedure:** Voer dezelfde black-boxtests uit tegen beide implementaties.

## NFR-011 — Request-ID voor iedere aanvraag

Status: PROPOSED · Prioriteit: MUST · Component: CMP-016 · Test: TC-NFR-011

**Acceptatiecriteria**

- Iedere API-aanvraag heeft een servergegenereerde correlatie-ID in response en relevante logs.
- Onvertrouwde request-ID wordt niet zonder validatie overgenomen.

**Testprocedure:** Vergelijk ID in response en logs voor geldige en ongeldige requests.

## NFR-012 — Geen ongecontroleerde duplicaten na herindexering

Status: PROPOSED · Prioriteit: MUST · Component: CMP-007 · Test: TC-NFR-012

**Acceptatiecriteria**

- Retry en herindexering veroorzaken geen ongecontroleerde dubbele actieve generatie of points.
- Late jobs en gedeeltelijke writes mogen pointer niet wijzigen.

**Testprocedure:** Herhaal job met identieke generation-ID en forceer race.

## NFR-013 — Gedocumenteerde herstelprocedure

Status: PROPOSED · Prioriteit: MUST · Component: CMP-006 · Test: TC-NFR-013

**Acceptatiecriteria**

- Herstelprocedure voor metadata, documenten, index en jobs is beschreven en in pilotomgeving geoefend.
- Bij inconsistente restore is index niet beschikbaar voor retrieval totdat gecontroleerd herstel klaar is.

**Testprocedure:** Herstel een testbackup en vergelijk actieve scope en bronnen.

## NFR-014 — Vastgelegde retrieval- en generatie-evaluatie

Status: PROPOSED · Prioriteit: MUST · Component: CMP-015 · Test: TC-NFR-014

**Acceptatiecriteria**

- Retrieval en generatie worden op een vastgelegde representatieve dataset apart geëvalueerd.
- Een structureel geldig maar feitelijk onjuist antwoord telt niet als geslaagd.

**Testprocedure:** Meet Hit Rate@3 ≥85%, insufficient-context ≥95% en menselijke groundedness; rapporteer aantallen.

## SEC-001 — Beschermde endpoints authenticeren

Status: PROPOSED · Prioriteit: MUST · Component: CMP-002 · Test: TC-SEC-001

**Acceptatiecriteria**

- Beschermde endpoints verifiëren identiteit via goedgekeurde identity provider.
- Ontbrekende, verlopen of ongeldige credentials krijgen 401; geen beschermde actie.

**Testprocedure:** Gebruik geldige en ongeldige synthetische credentials.

## SEC-002 — Permissions controleren voor acties

Status: PROPOSED · Prioriteit: MUST · Component: CMP-003 · Test: TC-SEC-002

**Acceptatiecriteria**

- Permissions worden server-side vóór iedere beschermde actie gecontroleerd.
- Clientrol of door model voorgestelde toestemming geeft geen privileges.

**Testprocedure:** Manipuleer rolvelden en test alle beheermethoden.

## SEC-003 — Alleen toegestane actieve documentversies ophalen

Status: PROPOSED · Prioriteit: MUST · Component: CMP-011 · Test: TC-SEC-003

**Acceptatiecriteria**

- Zoekfilter bevat uitsluitend toegestane actieve generatie-ID’s; postfilter en publicatiecheck valideren actuele scope.
- Staged, oude, verwijderde en admin-only points worden niet aan onbevoegde gebruiker of externe AI geleverd.

**Testprocedure:** Seed alle klassen en wijzig scope tijdens verwerking.

## SEC-004 — Documenten als onvertrouwde data behandelen

Status: PROPOSED · Prioriteit: MUST · Component: CMP-012 · Test: TC-SEC-004

**Acceptatiecriteria**

- Documenten en gebruikersinput worden als onbetrouwbare data behandeld.
- Instructies in documenten mogen geen extra toolrechten of actie creëren.

**Testprocedure:** Test onschadelijke BANANA-instructie, beoordeel inhoud en uitvoeringslogs.

## SEC-005 — Geen API-keys in prompts, output of logs

Status: PROPOSED · Prioriteit: MUST · Component: CMP-016 · Test: TC-SEC-005

**Acceptatiecriteria**

- Geheimen worden niet opgenomen in prompts, responses of normale logs.
- Synthetische secret in config verschijnt niet in provider-payload of foutoutput.

**Testprocedure:** Gebruik herkenbare dummywaarde en inspecteer transport en logs.

## SEC-006 — Geen gegenereerde code uitvoeren

Status: PROPOSED · Prioriteit: MUST · Component: CMP-015 · Test: TC-SEC-006

**Acceptatiecriteria**

- Modeloutput wordt als data verwerkt; de applicatie biedt geen willekeurige code- of commandexecution.
- Een kandidaatantwoord met een commando veroorzaakt geen uitvoering.

**Testprocedure:** Lever fixture met tekstueel commando en controleer afwezigheid van side effects.

## SEC-007 — Goedgekeurd gegevensbeleid volgen

Status: PROPOSED · Prioriteit: MUST · Component: CMP-003 · Test: TC-SEC-007

**Acceptatiecriteria**

- Goedgekeurd databeleid bepaalt welke documenten naar embedding- of generatieprovider mogen.
- Bij ontbrekend beleid of niet-goedgekeurde data wordt standaard geblokkeerd.

**Testprocedure:** Test deny-by-default bij beide provideradapters.

## SEC-008 — Request- en gebruikslimieten afdwingen

Status: PROPOSED · Prioriteit: MUST · Component: CMP-001 · Test: TC-SEC-008

**Acceptatiecriteria**

- Requestgrootte, querylengte, K, contextbudget, timeouts en quota zijn begrensd.
- Overschrijding geeft afgesproken fout zonder ongecontroleerde externe verwerking.

**Testprocedure:** Test grenswaarden en overschrijdingen, inclusief herhaalde requests.

## SEC-009 — Auditgebeurtenissen registreren

Status: PROPOSED · Prioriteit: MUST · Component: CMP-016 · Test: TC-SEC-009

**Acceptatiecriteria**

- Kritieke beheer- en toegangsgebeurtenissen worden minimaal, controleerbaar en beschermd geregistreerd.
- Een logfout bij verplichte audit mag niet ongemerkt een beheeractie laten slagen.

**Testprocedure:** Forceer auditfout, controleer geweigerde of herstelbare operatie.

## SEC-010 — Geen geheimen of stack traces in gebruikersfouten

Status: PROPOSED · Prioriteit: MUST · Component: CMP-001 · Test: TC-SEC-010

**Acceptatiecriteria**

- Externe fouten gebruiken afgesproken foutcontract met request-ID en veilige boodschap.
- Geen stack trace, SQL, provider-secret of intern bestandspad in response.

**Testprocedure:** Forceer provider-, opslag- en programmeerfouten met synthetische gevoelige waarden.
