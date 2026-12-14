# Module 06 — Voorbeelden

Voer opdrachten uit vanuit deze map. Gebruik de bijbehorende cursuslessen voor de volledige instructies. Installeer eventuele dependencies volgens de meegeleverde package.json of requirements.txt.

```bash
cp .env.example .env
# Configure secrets in .env before running Docker.
docker compose up -d
node --test examples/javascript/service-core.test.mjs
(cd examples/python && python -B -m unittest -v test_service_core)
python -B validation/test_http.py
node --test validation/test_workflows.mjs
```

De map `templates/` bevat invulbare oefentemplates; eventuele `baseline/` en `reference/` bevatten ondersteunende oefenbestanden. Geen echte API-keys opnemen.
