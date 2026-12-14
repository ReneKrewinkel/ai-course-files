# Program Structure Diagram — werkblad

Functie-ID: … | Contract: … | Status: PROPOSED

## Precondities
…

## Nassi–Shneiderman-diagram
Teken één omvattende rechthoek. Plaats sequentiële stappen onder elkaar; gebruik een gesplitst blok voor selectie en een omvattend iteratieblok voor herhaling. Teken geen losse flowchartpijlen. Elke tak moet een helder vervolg of eindresultaat hebben.

## Interne logica
```text
INPUT ...
VALIDATE ...
IF ...
    ...
ELSE
    ...
END IF
RETURN ...
```

## Grenzen
Maximale iteraties / timeout: …
Foutpaden: …
Toegestane side effects: …

## Tests
| Scenario | Input | Verwacht resultaat | Actual | Status |
|---|---|---|---|---|
| Normaal | | | | NOT_EXECUTED |
| Grensgeval | | | | NOT_EXECUTED |
| Fout | | | | NOT_EXECUTED |

- [ ] Contract en PSD komen overeen.
- [ ] Iedere tak en loop heeft een einde.
- [ ] Geen extra functionaliteit toegevoegd.
