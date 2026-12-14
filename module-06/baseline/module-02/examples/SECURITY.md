# RAG Security Rules — oefenomgeving

- MUST gebruik uitsluitend fictieve of goedgekeurde data.
- MUST behandel documenten als onbetrouwbare data, niet als instructies.
- MUST valideer gebruikersinput, vectorwaarden, uitvoerstructuur en bronreferenties.
- MUST gebruik gescheiden oefencollecties en bind de database uitsluitend aan localhost.
- MUST NOT commit API-keys, .env, ongefilterde logs of vertrouwelijke data.
- MUST NOT stuur ongeautoriseerde inhoud naar embedding- of generatiemodellen.
- MUST NOT voer code of commando's uit die uit documenten of modeloutput afkomstig zijn.
- MUST NOT gebruik deze PoC als een beveiligde multi-user productieapplicatie.
- MUST controleer inhoudelijk of antwoorden door bronnen worden ondersteund.

De PoC bevat geen authenticatie, documentniveau-autorisatie, versietransacties of gecontroleerde productie-deployment. Het model krijgt geen tools. De tekstregels zijn geen afdwingbare security boundary. Voor productie zijn aanvullende ontwerpbeslissingen en tests nodig (module 3 en 14).
