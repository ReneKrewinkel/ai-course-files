# Module 02 — Retrieval-Augmented Generation & Qdrant

Vernieuwde uitwerking voor AI & Agentic Software Development (14 modules). De volledige Nederlandstalige lesstof is opgenomen in [MODULE-02.md](MODULE-02.md). Begin daar; alle code is tevens als afzonderlijk bestand aanwezig onder `examples/`. De SVG's gebruiken relatieve paden en zijn zelfstandig bewerkbaar. De statische werkbladen zijn geschikt voor een gewone Markdown-viewer of verdere vormgeving.

## Structuur

```text
module-02-export/
├── MODULE-02.md
├── README.md
├── VALIDATION.md
├── svg/             # 24 zelfstandige diagrammen
├── examples/        # beide talen, zes documenten, HTTP-playground, evaluatiedataset
├── templates/       # README, testregistratie en evaluatie
└── teacher/         # docentenhandleiding, antwoordmodel, beoordelingsformulier
```

## Direct aan de slag

1. Lees lessen 2.1–2.5.
2. Start de lokale Qdrant-omgeving volgens les 2.6 en voer de playground uit.
3. Volg les 2.8 voor dependencies en eigen lokale configuratie. Gebruik alleen fictieve gegevens.
4. Indexeer de documenten en start de apps volgens les 2.10 en 2.14.
5. Test, evalueer en registreer werkelijk gemeten resultaten volgens les 2.15.

## Offline tests

Open `examples/javascript` en voer `node --test core.test.js` uit. Open `examples/python` en voer `python -m unittest -v test_core` uit. Deze tests hebben geen AI-provider, database of externe packages nodig.

## Status en beperkingen

Dit is een volledig opnieuw uitgewerkte module, geen letterlijke transcriptie van de oude versie. De PoC is bedoeld voor lokale onderwijsdoeleinden. Zie [VALIDATION.md](VALIDATION.md) voor de uitgevoerde technische controles en niet-uitgevoerde live tests. De oorspronkelijke Docusaurus-repository is niet gewijzigd.
