# Application Structure Diagram — werkblad

ASD-ID: ASD-… | Primaire entiteit: … | Status: PROPOSED

## Vier verticale lanes
| View | Controller | Business Logic | Model |
|---|---|---|---|
| | | | |

Gebruik de tabel als inventaris; teken daarna de vier lanes verticaal en verbind de functieblokken in een SVG. Laat een lane leeg als er geen verantwoordelijkheid is.

## Functieblokken
| Functie-ID | Naam | Lane | Component | Input | Output |
|---|---|---|---|---|---|
| | | | | | |

## Functionele relaties
| Van functie | Naar functie | Data / contract | Binnen of buiten ASD |
|---|---|---|---|
| | | | |

## Controle
- [ ] Eén primaire entiteit.
- [ ] Alleen functionele relaties; geen uitvoeringsvolgorde suggereren zonder PSD.
- [ ] Geen IF/ELSE, loops, assignments of RETURN in het ASD.
- [ ] Cross-ASD via owning contract; geen directe vreemde Model-toegang.
- [ ] Iedere functie heeft een uniek ID.
