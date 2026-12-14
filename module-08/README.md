# Module 08 — Skill Engineering

Zelfstandig Nederlandstalig Markdown-lespakket, 16 lessen (8 uur netto) met 17 nieuwe SVG-illustraties, 21 concept-Skills, JavaScript- en Python-oefenvoorbeelden, tests, templates en docentenmateriaal. Sluit aan op de 21 kandidaten, 50 issues en oorspronkelijke ontwerp-ID's uit module 07.

## Start

Open [MODULE-08.md](MODULE-08.md) in een Markdown-viewer of VS Code. Alle afbeeldingen en bijlagen hebben relatieve paden. Er zijn geen externe afbeeldingafhankelijkheden. Gebruik Node.js 20+ en Python 3.12+.

Vanuit de pakketroot:

```bash
node examples/javascript/demo.mjs
python examples/python/demo.py
node examples/javascript/validate-library.mjs
python examples/python/validate_library.py
node --test examples/javascript/lab.test.mjs
```

Voor Python-tests:

```bash
cd examples/python
python -m unittest -v test_lab
cd ../..
```

Voor de zelfstandige Skill-validatie (voorbeeld):

```bash
node examples/javascript/validate-skill.mjs skills/chunking-embeddings
python examples/python/validate_skill.py skills/chunking-embeddings
```

Geen npm/pip-installatie, API-key, Qdrant, MCP, n8n of internetverbinding vereist voor de verplichte lokale voorbeelden. Gebruik alleen synthetische oefengegevens. De beperkte lokale parser is niet een algemene YAML/JSON Schema-implementatie.

## Pakketstructuur

```text
module-08-export/
├── MODULE-08.md
├── README.md
├── VALIDATION.md
├── svg/                         # 17 nieuwe diagrammen
├── skills/                      # 21 DRAFT Skill-directories
│   └── <skill-name>/
│       ├── SKILL.md
│       ├── assets/contract.json
│       ├── references/REFERENCE.md
│       └── scripts/             # waar toepasselijk
├── baseline/                    # ongewijzigde bronbestanden
├── reference/                   # library, schema, traceability, testplan
├── examples/
│   ├── javascript/
│   ├── python/
│   └── fixtures/
├── templates/
├── teacher/
└── validation/                  # werkelijk uitgevoerde lokale controles
```

## Gebruik van de referentie-Skills

Alle Skills hebben status DRAFT en versie 0.8.0. De catalogus en contractschema's zijn extra cursusconventies, geen universeel hostconfiguratieformaat. Verander de referentiebestanden niet in-place; werk in een kopie. Voor het installeren in een echte AI-host gelden de documentatie en rechten van die host. De bibliotheek is nog niet gevalideerd op feitelijk agentgedrag. De oorspronkelijke productissues blijven PROPOSED/NOT_REVIEWED; er is geen GitHub-write of productdeploy uitgevoerd.

De verplichte opdracht: ontwerp één volledige eigen Skill, twee aanvullende fragmenten, test de structuur en lever een review/gedragstestplan op. Module 09 behandelt de feitelijke Skill Testing & Validation; module 10 het GitHub-framework.

Lees [VALIDATION.md](VALIDATION.md) voor de concrete exportcontroles en beperkingen. In Docusaurus kan dezelfde module interactief worden bestudeerd via het afzonderlijke uitbreidingspakket.
