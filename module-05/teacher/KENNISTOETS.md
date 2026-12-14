# Kennistoets module 05

20 vragen. Kies steeds één antwoord. Minimaal 15 correct.

1. Wat is MCP?
   - A. Een model voor embeddings
   - B. Een protocol voor toegang tot context en mogelijkheden
   - C. Een database

2. Waar bevindt de MCP-client zich doorgaans?
   - A. Bij de host
   - B. In de vector database
   - C. In de embeddingvector

3. Moet een MCP-server een LLM bevatten?
   - A. Ja, altijd
   - B. Alleen in Python
   - C. Nee

4. Wie voert een door een model voorgestelde toolcall daadwerkelijk uit?
   - A. De modeltekst zelf
   - B. Host en server/backend
   - C. Het JSON Schema

5. Welke methode ontdekt tools?
   - A. tools/list
   - B. tools/run
   - C. resources/read

6. Waarvoor is een resource bedoeld?
   - A. Een geheime sleutel delen
   - B. Een willekeurig proces starten
   - C. Adresseerbare informatie aanbieden

7. Wat is een prompt in MCP?
   - A. Een verplichte toestemming
   - B. Een herbruikbare berichttemplate
   - C. Een databasecollectie

8. Wat doet de JSON-RPC id?
   - A. Verzoek en antwoord correleren
   - B. Gebruiker autoriseren
   - C. Toolresultaten waar maken

9. Wat onderscheidt een notification?
   - A. Altijd een foutcode
   - B. Een verplicht document-ID
   - C. Geen request-ID en geen RPC-response

10. Waar mogen stdio-serverlogs niet worden geschreven?
   - A. Naar stderr
   - B. Naar stdout
   - C. Naar een toegestane logservice

11. Welk transport wordt in de praktijkserver gebruikt?
   - A. Stdio
   - B. FTP
   - C. HTTP+SSE

12. Wat is nodig voor een remote MCP-server?
   - A. Alleen een andere poort
   - B. Geen verdere maatregelen
   - C. Eigen authenticatie- en autorisatieontwerp

13. Waarom is de core gescheiden van de SDK-adapter?
   - A. Om secrets te delen
   - B. Om domeinlogica offline te testen
   - C. Om tests te vermijden

14. Welke limit is volgens de cursus toegestaan?
   - A. 1–6
   - B. 0–100
   - C. Iedere string

15. Wat betekent een readOnlyHint?
   - A. Een gegarandeerde machtigingscontrole
   - B. Een bewijs van correcte data
   - C. Een annotatie, geen autorisatie

16. Wat bewijst validate_response?
   - A. Feitelijke juistheid
   - B. Bronlidmaatschap volgens de aangeboden lijst
   - C. Dat alle documenten actueel zijn

17. Wat betekent een lege hits-lijst na succesvolle retrieval?
   - A. Geen passende resultaten binnen de zoekinstellingen
   - B. De API-key is altijd ongeldig
   - C. De vraag is bewezen onjuist

18. Wat moet gebeuren bij uitval van live RAG?
   - A. Stiekem fixturedata tonen
   - B. Een nieuw token genereren
   - C. Gecontroleerde fout melden zonder silent fallback

19. Welke gegevens mogen de oefentools ontsluiten?
   - A. Alle bedrijfsdata
   - B. De zes openbare fictieve documenten
   - C. Willekeurige lokale bestanden

20. Wanneer mag een test PASS krijgen?
   - A. Als de test is uitgevoerd en bewijs de verwachting ondersteunt
   - B. Als een AI zegt dat hij werkt
   - C. Als de test is gepland
