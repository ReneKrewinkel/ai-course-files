# Antwoordmodel — Module 08

## Kennistoets

| Vraag | Antwoord | Toelichting |
|---|---|---|
| 1 | A | De kandidaat identificeert expertise; engineering maakt die expertise expliciet. De conceptstatus blijft DRAFT. |
| 2 | B | name en description zijn de verplichte velden in het portable formaat; de andere velden zijn cursusconventies. |
| 3 | C | De slug gebruikt lowercase letters/cijfers en enkele koppeltekens en moet gelijk zijn aan de directorynaam. |
| 4 | A | De description helpt discovery; gedetailleerde instructies komen in de body. |
| 5 | B | Een verbod mag niet door een voorkeur of modelkeuze worden opgeheven. |
| 6 | C | Een SHOULD is een gemotiveerde voorkeur, geen vrije toestemming om verplichte regels te negeren. |
| 7 | A | Ontbrekende ontwerpgoedkeuring is een stopconditie, geen reden om een keuze te verzinnen. |
| 8 | B | De cursuscontracten ondersteunen eigen structurele validatie en zijn geen verplicht onderdeel van de open standaard. |
| 9 | C | Stopcondities voorkomen ongecontroleerde uitvoering. |
| 10 | A | Gericht laden beperkt contextgebruik en onnodige gegevensoverdracht. |
| 11 | B | Array.from itereert codepoints; het telt niet noodzakelijk zichtbare karakters. |
| 12 | C | Een booleaanse waarde mag niet als chunkconfiguratie worden geaccepteerd. |
| 13 | A | Scope wordt server-side gecontroleerd; onbevoegde content mag niet in de modelcontext belanden. |
| 14 | B | Bronlidmaatschap is niet hetzelfde als groundedness. |
| 15 | C | Annotaties informeren de client, maar vervangen geen autorisatie. |
| 16 | A | De actie kan al zijn uitgevoerd; blind herhalen kan een dubbele mutatie veroorzaken. |
| 17 | B | Verplichte conflicten worden niet zelfstandig door de agent opgelost. |
| 18 | C | Gedrags- en integratievalidatie blijven nodig. |
| 19 | A | De evidencefixture bepaalt de scope niet zelf; een mislukte vereiste gate blijft geblokkeerd. |
| 20 | B | Module 09 test of de Skills gewenste uitvoering daadwerkelijk ondersteunen. |

## Praktijkoefeningen

| Les | Verwachte bevindingen en beoordelingspunten |
|---|---|
| 8.1 | S12-R01 concretiseert FN-CHK-01, S12-R02 verbiedt I/O in de pure functie. S12-G01 is een meetbare gate. S18 vereist werkelijke toestemming en schema-check. CANDIDATE en DRAFT blijven afzonderlijke statussen. |
| 8.2 | Geldige naam `chunking-embeddings`; hoofdletters en dubbele koppeltekens zijn ongeldig. Description is taakgericht. De elf secties en metadata zijn cursusconventies waar passend. |
| 8.3 | ISS-022 → S12, geen S13; ISS-034 → S14 met dependency S13; ISS-002 → S08, maar Q-001 blijft open. S05/S06 zijn conditioneel. |
| 8.4 | Bijvoorbeeld MUST collectieprofiel verifiëren; MUST scopefilter toetsen; MUST NOT productiecollectie wissen; SHOULD bestaande fixtures hergebruiken; MAY een ontwerpwijziging voorstellen. Controleer de regels met negatieve fixtures. |
| 8.5 | Gegevenscontract bevat de juiste ID en dependencies, rollen, verplichte inputs, output, scopes, vier modaliteiten en gates. Verwijderen van `inputs` geeft een REQUIRED-fout, wijziging van remoteWrites een CONST-fout. |
| 8.6 | Onbekende tool, niet-geverifieerde scope of ontbrekende approval: direct stop. Ongeldige parameters corrigeren alleen als de taak en contractinformatie dat toelaten. Geen blind herhalen na onzekere mutatie. |
| 8.7 | ISS-022 bevat zeven geselecteerde Skills voor één taal; 6.000 + 7 × 350 = 8.450 fictieve tokens. Budget 7.000 blokkeert. ISS-001 blijft ongeverifieerde voorganger. ISS-002 met language none blijft geblokkeerd door Q-001 en eventuele voorgangers. |
| 8.8 | `ABCDEFGHIJ`, 4/1 → ABCD, DEFG, GHIJ; A😀B bij 2/0 → A😀, B. `split("")` splitst de emoji over UTF-16 code units. True als grootte moet geweigerd worden. Beide tests zijn lokale oefeningen. |
| 8.9 | Stale/admin-only hits niet in context, provider failure onderscheiden van lege resultaten; S1 als geldige bron bewijst niet dat 100 vakantiedagen correct is. |
| 8.10 | Valid request → PREVIEW_ONLY, limit 7 → $.limit:MAXIMUM, lege query → $.query:MIN_LENGTH, onbekende tool → UNKNOWN_TOOL_OR_SERVER, geen permission → PERMISSION. |
| 8.11 | Workflowcontract bevat preflight, type/schemavalidatie, expliciete stopcondities, inactieve export en menselijke scopegebonden approval. Een gewijzigd digest blokkeert uitvoering. |
| 8.12 | Externe tekst is data; model mag zichzelf geen toegang verlenen. Conflicten tussen harde regels escaleren. Git push en merge vallen buiten deze module. |
| 8.13 | Geldige library → 21 Skills / 50 issues STRUCTURE_VALID. Bewuste wijzigingen leveren concrete fouten op; werk uitsluitend in een kopie. Lokale tests bewijzen geen modelgedrag. |
| 8.14 | NOT_EXECUTED, verkeerde revisie en onvolledige partition → BLOCKED. Evidencepreview is slechts vormcontrole; synthetische fixtures zijn geen bewijs. |
| 8.15 | Volledige Skill + 2 fragmenten, traceability, positieve/negatieve test, werkelijke logs en een gedragstestplan. De baseline en DRAFT-status blijven ongemoeid. |
| 8.16 | 15/20 of meer correct; toelichting en demonstratie; harde voorwaarden afzonderlijk. Overdracht naar M09 zonder productieclaims. |

## Open vragen voor de mondelinge beoordeling

1. Waarom kan een Skill geen echte toolpermission verlenen?
2. Welke onderdelen van je Skill zijn standaardformaat en welke cursusbeleid?
3. Hoe weet je dat de regel precies bij dit issue hoort?
4. Wat is het verschil tussen een local fixture-test en een echte producttest?
5. Waarom gebruikt je validatie geen taalmodel?
6. Hoe zou je testen of een agent jouw MUST-regel ook echt opvolgt?
7. Wat doe je wanneer een upstream besluit nog niet genomen is?
8. Welke informatie zou je niet in de context van een agent opnemen?
9. Kan een evidence-record met status PASS onwaar zijn? Hoe controleer je dat?
10. Welke wijzigingen zijn noodzakelijk voordat een Skill naar een andere organisatie kan worden overgezet?

Beoordeel vooral het begrip van de student. De letterlijke formulering hoeft niet hetzelfde te zijn als de referentie.
