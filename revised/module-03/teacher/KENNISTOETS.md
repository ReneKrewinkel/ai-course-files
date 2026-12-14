# Kennistoets — Module 03

Minimaal 15 van de 20 vragen correct.

**1. Wat is het primaire doel van een HLD?**

- A. Alle broncode schrijven.
- B. De hoofdstructuur, verantwoordelijkheden en randvoorwaarden van een systeem vastleggen.
- C. De software automatisch in productie plaatsen.

**2. Wat is een goede probleemstelling?**

- A. Een beschrijving van de huidige belemmering, belanghebbenden en behoefte.
- B. Een lijst van packages die geïnstalleerd moeten worden.
- C. Een onvoorwaardelijke keuze voor een vector database.

**3. Wat is een stakeholder?**

- A. Uitsluitend de ontwikkelaar.
- B. Altijd een admin.
- C. Een persoon of groep met belang bij of invloed op het systeem.

**4. Wat betekent scope?**

- A. De afgesproken grenzen van de projectversie.
- B. De omvang van het context window.
- C. Het aantal regels broncode.

**5. Welke uitspraak over een MVP is correct?**

- A. Alle beveiliging mag tot een latere versie worden uitgesteld.
- B. Een MVP bevat afgebakende functionaliteit, met noodzakelijke veiligheid en kwaliteitsvoorwaarden.
- C. Een MVP moet alle denkbare features bevatten.

**6. Wat is een functionele requirement?**

- A. Een specifieke libraryversie.
- B. Een gemeten foutpercentage.
- C. Een toetsbare beschrijving van gedrag dat het systeem moet bieden.

**7. Welke eis is een non-functionele eis?**

- A. Retrieval p95 ≤ 2 seconden onder afgesproken condities.
- B. Een beheerder kan een document toevoegen.
- C. Een gebruiker kan een vraag stellen.

**8. Wat betekent nearest-rank p95 bij 20 gesorteerde waarden?**

- A. Het gemiddelde van alle waarden.
- B. De waarde op positie 19, 1-based.
- C. Altijd de hoogste waarde.

**9. Wat is het onderscheid tussen een logisch diagram en een deploymentdiagram?**

- A. Er is geen verschil.
- B. Een logisch diagram toont uitsluitend bestanden.
- C. Een logisch diagram toont verantwoordelijkheden; deployment toont processen en infrastructuur.

**10. Wat is een modular monolith?**

- A. Een deploybare applicatie met expliciete interne modules.
- B. Een verzameling verplicht afzonderlijk draaiende microservices.
- C. Een applicatie zonder componentgrenzen.

**11. Welke component is primair verantwoordelijk voor het opdelen van tekst?**

- A. Generation Adapter.
- B. Chunker.
- C. Logging Service.

**12. Wat betekent HTTP 202 bij documentupload?**

- A. Indexering is volledig geslaagd.
- B. De gebruiker heeft geen rechten.
- C. De verwerking is geaccepteerd maar nog niet voltooid.

**13. Waarom is JSON Schema alleen onvoldoende?**

- A. Het controleert de structuur, maar niet automatisch semantiek, actuele scope en toegangsrechten.
- B. Het kan geen strings beschrijven.
- C. Het is uitsluitend beschikbaar in Python.

**14. Waarom scheiden we documentversie en indexgeneratie?**

- A. Om bij iedere retry de inhoud te wijzigen.
- B. Dezelfde inhoud kan opnieuw worden geïndexeerd zonder nieuwe inhoudsversie.
- C. Omdat Qdrant altijd twee databases nodig heeft.

**15. Wat gebeurt er wanneer de nieuwe indexgeneratie niet volledig wordt opgeslagen?**

- A. De oude versie wordt altijd verwijderd.
- B. De incomplete generatie wordt actief.
- C. De nieuwe generatie blijft niet-actief; de oude actieve versie blijft behouden bij een update.

**16. Wat is het verschil tussen authenticatie en autorisatie?**

- A. Authenticatie verifieert identiteit; autorisatie bepaalt welke handeling en gegevens zijn toegestaan.
- B. Authenticatie bepaalt alle permissions automatisch.
- C. Autorisatie genereert embeddings.

**17. Wat is een ADR?**

- A. Een automatisch testresultaat.
- B. Een document met context, alternatieven, beslissing, motivatie en gevolgen.
- C. Een tijdelijke modelbron-ID.

**18. Wat betekent 100% traceability coverage in het oefenscript?**

- A. De toekomstige API is foutloos.
- B. Alle tests zijn geslaagd.
- C. Ieder uniek requirement heeft minimaal één geplande testkoppeling.

**19. Wat mag een AI-review zelfstandig besluiten?**

- A. Bevindingen voorstellen; geen formele goedkeuring of testresultaat vaststellen.
- B. Een HLD zonder menselijke beoordeling goedkeuren.
- C. Een architectuurbesluit automatisch vervangen.

**20. Wat is het eindproduct van module 3?**

- A. Een volledig operationele productierelease.
- B. Een beoordeeld, traceerbaar ontwerp als basis voor functionele decompositie.
- C. Een volledig afgeronde GitHub-backlog met uitgevoerde PR’s.
