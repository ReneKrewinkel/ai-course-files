# Module 03 — Voorbeeldprojecten

Voer commando’s uit in de taalmap. Node 20+ en Python 3.12+ aanbevolen. Voor de basisvoorbeelden zijn geen externe diensten nodig.

## JavaScript

```bash
cd javascript
npm install
node performance.js
node document-state.js
node permissions.js
node validate-request.js
node validate-hld.js
node validate-traceability.js
npm test
```

## Python

```bash
cd python
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python performance.py
python document_state.py
python permissions.py
python validate_request.py
python validate_hld.py
python validate_traceability.py
python -m unittest test_design
```

Windows PowerShell: `.\.venv\Scripts\Activate.ps1`. Gebruik eventueel python3. Traceability geeft bewust 75% en exitcode 1. Voeg de ontbrekende koppeling toe in test-cases.json.

Voor een AI-review kopieer `.env.example` naar `.env`, vul een geldige API-key en beschikbare Structured Outputs-model-ID in. Voer `node review-hld.js` of `python review_hld.py` uit. Gebruik alleen goedgekeurde oefendata. Voor eigen HLD geef je het pad als eerste argument mee aan beide validators/reviewers. De review leest alleen HLD.md, niet automatisch de gekoppelde bestanden; beoordeel die apart. Review-output is geen goedkeuring.

De reference-map bevat een voorgesteld ontwerp, geen productieklare implementatie. De traceability van NFR/SEC en gedetailleerde acceptatiecriteria moeten door de student worden uitgewerkt.
