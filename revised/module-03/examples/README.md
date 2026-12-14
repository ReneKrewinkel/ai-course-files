# Voorbeeldprogramma's — Module 03

De kernvoorbeelden gebruiken Node.js en Python, zonder live externe diensten. Gebruik Node.js LTS en Python 3.12+ (zie module 1). De referentie-HLD en contracts bevinden zich één niveau boven deze examples-directory.

## JavaScript: offline

```bash
cd examples/javascript
node performance-demo.js
node --test tests.js
node validate-hld.js
node validate-traceability.js
node validate-traceability.js --baseline
```

De eerste traceabilitycontrole is bewust 75% en retourneert exitcode 1. De baselinecontrole verwacht 100% geplande koppelingen, geen daadwerkelijke testuitvoering.

## JavaScript: JSON Schema en optionele AI-review

```bash
npm install
node validate-request.js
```

Voor de optionele AI-review: maak een lokale `.env` vanuit `.env.example`, kies een beschikbaar model met Structured Outputs en voer `node review-hld.js` uit. Gebruik alleen goedgekeurde fictieve gegevens. Een reeds bestaand `HLD-REVIEW.json` wordt niet overschreven.

## Python: offline

```bash
cd examples/python
python performance_demo.py
python -m unittest -v test_design.py
python validate_hld.py
python validate_traceability.py
python validate_traceability.py --baseline
```

## Python: JSON Schema en optionele AI-review

Maak en activeer eerst een virtual environment zoals in module 1.

```bash
python -m pip install -r requirements.txt
python validate_request.py
```

Voor optionele live review: maak `.env`, vul een geautoriseerd model en key in en voer `python review_hld.py` uit. De SDK-dependencies zijn als versiebereiken opgegeven; leg de geïnstalleerde versies na succesvolle installatie vast. Deze export bevat geen geïnstalleerde dependencybestanden of live API-credentials.

## Interpretatie

De tests valideren alleen voorbeeldlogica en synthetische fixtures. Ze voeren geen daadwerkelijke Qdrant-, database-, authenticatie- of v1.0-API-operaties uit. Een HLD met alle koppen kan nog inhoudelijk onvoldoende zijn; traceabilitydekking is geen kwaliteits- of producttestbewijs. Bewaar werkelijke testuitvoer, foutscenario's en menselijke review in je eigen project.
