# Kennistoets — Module 08

20 meerkeuzevragen, één juist antwoord per vraag. Richtlijn: minimaal 15/20 correct. Gebruik uitsluitend de studentversie bij afname.

1. **Wat is het verschil tussen een kandidaat uit module 07 en een concept-Skill uit module 08?**
   - A. Een kandidaat beschrijft de behoefte; een concept bevat uitgewerkte instructies en controles.
   - B. Een kandidaat is automatisch een goedgekeurde Skill.
   - C. Er is geen verschil.


2. **Welke twee velden zijn minimaal vereist in de Agent Skills-frontmatter?**
   - A. id en version
   - B. name en description
   - C. scope en qualityGates


3. **Welke Skill-naam is geldig?**
   - A. Chunking--Embeddings
   - B. -chunker
   - C. chunking-embeddings


4. **Wat beschrijft een goede description?**
   - A. Welke taken de Skill ondersteunt en wanneer die relevant is.
   - B. Alle credentials van de host.
   - C. Alle code uit de repository.


5. **Wat is een MUST NOT-regel?**
   - A. Een aanbeveling die altijd kan worden genegeerd.
   - B. Een verbod binnen het toepasselijke contract.
   - C. Een optionele toolcall.


6. **Wat moet gebeuren bij een afwijking van een SHOULD?**
   - A. Altijd een FAIL zonder context.
   - B. De afwijking stilzwijgend accepteren.
   - C. De reden vastleggen en laten beoordelen binnen de overige verplichte regels.


7. **Welke input ontbreekt wanneer een agent een open architectuurvraag zelf wil oplossen?**
   - A. Een vastgelegd bevoegd ontwerpbesluit.
   - B. Een langere prompt.
   - C. Een groter context window.


8. **Waarom gebruiken we een afzonderlijk JSON-cursuscontract?**
   - A. Omdat YAML in SKILL.md niet is toegestaan.
   - B. Om verwachtingen, regels en gates machineleesbaar te controleren.
   - C. Omdat dit automatisch echte hostrechten afdwingt.


9. **Wanneer moet een agent stoppen?**
   - A. Alleen wanneer de gebruiker de terminal sluit.
   - B. Nooit, retries kosten niets.
   - C. Wanneer verplichte informatie, toestemming of bewijs ontbreekt of een harde limiet is bereikt.


10. **Wat betekent progressive disclosure?**
   - A. Eerst metadata, dan relevante instructies en alleen benodigde resources.
   - B. Altijd alle Skills en alle brondata laden.
   - C. Alle securityregels verwijderen bij een klein contextbudget.


11. **Waarom gebruikt S05 Array.from bij de chunker?**
   - A. Om de vector op te slaan.
   - B. Om Unicode-codepoints te behandelen in plaats van UTF-16 code units.
   - C. Om automatisch grapheme clusters te tellen.


12. **Waarom is in Python een controle met alleen isinstance(v, int) onvoldoende?**
   - A. Omdat Python geen gehele getallen ondersteunt.
   - B. Omdat alle floats automatisch strings zijn.
   - C. Omdat bool ook een subtype van int is.


13. **Wat moet een retrieval-Skill bij stale of onbevoegde hits voorschrijven?**
   - A. De applicatie verifieert actuele scope en verwijdert die hits vóór context assembly.
   - B. De LLM beslist zelfstandig welke documenten zichtbaar mogen zijn.
   - C. De collectie wordt gereset.


14. **Wat betekent een geldige bron-ID in een AI-antwoord?**
   - A. Het antwoord is zeker feitelijk correct.
   - B. De bron zit in de toegestane set; inhoudelijke controle blijft nodig.
   - C. De provider is volledig getest.


15. **Geeft een MCP readOnlyHint-annotation de agent automatisch toestemming?**
   - A. Ja, altijd.
   - B. Alleen als de Skill een mooie beschrijving heeft.
   - C. Nee, host en server moeten echte toestemming afdwingen.


16. **Welke workflow mag automatisch doorgaan na een onzekere mutatietimeout?**
   - A. Geen, zolang status/idempotency niet is geverifieerd.
   - B. Iedere workflow, na precies één seconde.
   - C. Elke workflow als de AI confidence hoog is.


17. **Wat doe je bij een onopgelost conflict tussen twee verplichte regels?**
   - A. Kies willekeurig de kortste regel.
   - B. Stop, registreer het conflict en vraag bevoegde beoordeling.
   - C. Maak van beide regels een MAY.


18. **Wat bewijst STRUCTURE_VALID?**
   - A. Dat een agent alle instructies volgt.
   - B. Dat producttests en live integraties zijn geslaagd.
   - C. Dat de geïmplementeerde structurele controles zijn geslaagd.


19. **Wanneer mag een verplichte gate als NOT_APPLICABLE worden geregistreerd?**
   - A. Alleen wanneer een vertrouwde reviewer de gate vooraf gemotiveerd buiten de scope heeft geplaatst.
   - B. Wanneer een test mislukt.
   - C. Wanneer het model geen tijd meer heeft.


20. **Wat leveren we aan module 09 over?**
   - A. Een automatisch vrijgegeven productieagent.
   - B. Een conceptbibliotheek met echte structurele testresultaten, beperkingen en gedragstestplan.
   - C. Een PR waarmee alle productissues zijn gesloten.
