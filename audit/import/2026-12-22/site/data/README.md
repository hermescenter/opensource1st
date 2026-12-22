# European Public Audit Observatory – research dataset
Versione 1.0.0, snapshot 2026-12-22. Perimetro: 32 ordinamenti (UE-27, UE, UK, CH, NO, IS), 75 record istituzionali inclusi indici territoriali, 79 precedenti o piste ICT, 397 record di fonte per paese, 31 studi/reti/manuali. 
## Uso
Aprire index.html dopo l'estrazione dello ZIP: applicazione statica offline (nessun backend richiesto). La cartella data contiene JSON, CSV UTF-8 BOM, SQLite e schema JSON. Il file dataset.js è una serializzazione locale del JSON per l'interfaccia offline. Dati e codice separati; non contiene segreti. Non è stato fatto alcun push su GitHub.
## Modello relazionale
- countries: una riga per ordinamento; chiave code, campo scope. Flag della matrice ECA 2024 e dati nazionali narrativi. Null = non verificato/applicabile.
- institutions: una riga per SAI o organismo/indice territoriale; chiave id, country_code FK. L'elenco regionale è parziale fuori DE/ES; i contatti individuali non confermati restano null.
- audit_cases: un record per audit/pista, country_code FK, source_id collegato a sources. Evidenza open source e pre-market separata, classificazioni multi-label, source_status. 'Direct' significa confronto o riferimento esplicito, non prova del risparmio netto. 'lead_or_secondary' necessita verifica del documento originale.
- sources: una URL per paese e source id (il medesimo URL può comparire in più paesi). Titolo, tipo, data di rilevazione.
- research: studi, standard, reti. Identificativi deterministici basati su paese/URL/titolo per i casi.
## Riproducibilità / limiti
Ricognizione desk-based, con ricerche mirate e fonti istituzionali; non revisione sistematica esaustiva. Link individuati in fonti indicizzate o consultati: non tutti i testi originali sono stati letti integralmente. L'assenza di un caso non è prova di assenza. I siti/link territoriali provengono da directory ufficiali/associative, non verifica individuale di ogni servizio di posta. L'adesione ITWG non misura competenza; non equiparare audit ICT a comparazione tecnica OSS. Le regole procurement variano per ambito, valore e tempo; verificare testi primari. Non è parere legale. Non è un audit formalmente eseguito.
## Aggiornamenti
Conservare id, aggiornare data di verifica e fonti; aggiungere report originali, pagine specifiche, quantificazioni, interventi, risposta dell'ente e follow-up. Distinguere dati pubblici da ipotesi e piste. Per la ripubblicazione rispettare licenze dei documenti di origine. Fonte concettuale: https://opensource1st.eu/it/ (nessuna affiliazione o approvazione implicita).
