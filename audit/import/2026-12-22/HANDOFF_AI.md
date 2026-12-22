# Brief trasferibile per l'AI che integra la ricerca in OpenSource1st

## Obiettivo

Integrare in OpenSource1st.eu un osservatorio comparato sui controlli della spesa pubblica digitale in Europa, a livello nazionale, regionale e locale. La domanda non è semplicemente quali governi favoriscano il software open source, ma quale istituzione indipendente possa valutare se una pubblica amministrazione ha speso inutilmente di più acquistando prodotti proprietari o servizi IT, nonché decidere o raccomandare azioni correttive.

## Requisiti espliciti del progetto

- Mappare le Supreme Audit Institutions (SAI), corti dei conti, organi di audit e articolazioni regionali/locali; livelli territoriali, siti, contatti e canali attraverso cui un cittadino può sollecitare un controllo.
- Distinguere modelli giurisdizionali e non giurisdizionali, audit finanziario, compliance, performance/value for money, audit ex ante e audit successivo.
- Per istituzione: mandato, poteri di indagine e accesso informativo, possibilità di sollecitare azioni, audizioni, rapporti pubblici, raccomandazioni, follow-up, eventuali deferimenti e procedimenti di responsabilità, misure preventive e limiti. Non confondere questi strumenti con i rimedi giurisdizionali nelle gare.
- Collegare procurement, norme applicabili, motivazione della scelta, riuso, standard aperti, valutazione tecnico-economica obbligatoria se prevista, consultazione di mercato, analisi alternative, costi e concorrenza. Distinguere fasi preparatorie della stazione appaltante dall'audit preventivo dell'organismo.
- Cercare e classificare precedenti di audit relativi a software, infrastrutture, licenze, cloud, contratti, sviluppo e manutenzione, dipendenze tecnologiche, lock-in, prodotti delle Big Tech USA, acquisizioni con alternative OSS o fornitori locali. Cercare prove di differenze significative di prezzo/TCO e verificare se i rilievi hanno prodotto azioni o follow-up.
- Analizzare la capacità conoscitiva e tecnica dell'istituzione: auditor informatici, data scientist, ingegneri, specialisti, periti esterni, metodologie, dati, strumenti e gruppi di cooperazione; distinguere capacità dichiarata, struttura, attività esercitata e assenza di evidenza. La sola adesione a un gruppo di lavoro non dimostra competenza. Cercare evidenze concrete di valutazione tecnica di alternative realistiche.
- Raccogliere paper, studi comparativi, framework e guide tecniche di audit pubblico e procurement OSS.
- Rendere disponibili i dati in formato riutilizzabile, versionabile e verificabile, con fonti puntuali e qualificazioni.

## File d'autorità in questo archivio

- **Fonte canonica della versione 1.0.0:** `site/data/dataset.json`. Relazioni e definizioni nello schema. I file CSV, SQLite e dataset.js sono proiezioni del medesimo dataset.
- **Contesto di provenienza:** `research_notes/`. Questi file contengono i risultati intermedi originali della ricerca, non testi integrali delle fonti. Le schede possono avere formulazioni diverse; non sovrascrivere valori senza verificare.
- **KB di retrieval:** `knowledge_base/corpus.jsonl` e `source_index_corpus.jsonl`, oppure `rag_corpus_complete.jsonl`. Il corpus conserva ogni tema, paese e caso come documento modulare, con riferimenti e qualificazioni.
- **Evidenza:** tutti gli URL registrati o rinvenuti nei materiali conservati sono in `source_registry.jsonl`; `source_links.jsonl` collega i riferimenti ai chunk. I riferimenti di contesto sono indizi, non prova puntuale. Non utilizzare i record dell'indice fonti come se fossero il contenuto originale delle pagine.
- **Aggiornamento delle fonti core:** `research_notes/verified_core_sources.json` conserva quattro sintesi delle pagine ufficiali riaperte; sono supplementi al dataset originale, non modifiche silenziose della versione 1.0.0. In particolare il dato prospettico francese fino a 130 milioni di euro/anno è qualificato nel supplemento.

## Protocollo consigliato d'integrazione

1. Ispezionare schema e convenzioni di OpenSource1st. Usare le chiavi internazionali normalizzate dei paesi e conservare gli ID stabili per casi, ricerca e fonti. Creare un campo source_app/source_dataset per tracciare la provenienza dell'import.
2. Integrare in tabelle/modelli separati: giurisdizioni, organismi territoriali, poteri e azioni, contatti, norme procurement, competenze tecniche, casi audit, fonti, letteratura e lacune. Evitare di comprimere in un unico booleano confronti OSS, rapporto costi, policy, giurisdizione, autonomia territoriale.
3. Ingestire i chunk con metadati e ID; gli URL vanno conservati esatti, anche i frammenti di pagina PDF. Mantenere separati i riferimenti diretti e tematici. Prima di pubblicare un'affermazione, leggere la fonte primaria e aggiungere localizzatore (pagina, sezione), data di verifica e tipo di evidenza.
4. Non trasformare null/"non verificato" in false. Non dedurre inefficienza, illegalità, assenza di competenza, inadempimento, causalità o danno erariale dal solo uso di software proprietario o di un'azienda estera. Non equiparare spesa lorda, costo ipotizzato, risparmio netto e risparmio realizzato.
5. Gestire l'evoluzione normativa su base temporale e per soglie, eccezioni, oggetto e livello amministrativo. Per ogni risultato di audit aggiungere il periodo, campione, criterio di confronto, tipo di azione, risposta della PA e stato follow-up; se non verificato, marcarlo esplicitamente.
6. Verificare tecnicamente ogni proposta di alternativa: requisiti equivalenti, costi di ciclo di vita, migrazione, integrazione, formazione, continuità, sicurezza, interoperabilità, aggiornamenti, canoni, hardware/cloud, personale e costi di uscita. Separare provenienza geografica del vendor, licenza, hosting e controllo effettivo.
7. Integrare le lacune come backlog di ricerca. Estendere anche ai paesi europei ancora mancanti, completare i livelli territoriali e i canali individuali. Ricercare in lingua locale con parole chiave su appalti ICT, open source, licenze, valore, cloud e lock-in. Verificare in via prioritaria fonti originali, testo vigente e seguito dei rilievi.
8. Proporre patch o branch revisionabili senza alterare dati esistenti o pubblicare senza autorizzazione. Generare report di conflitti e duplicati e test di integrità, prima dell'unione.

## Priorità analitiche consigliate per OpenSource1st

1. Francia: indagine d'iniziativa cittadina 2024, rapporto ufficiale 2026 sulle suite e gli strumenti di collaborazione; confronto e proposta di adozione OSS con scenario prospettico di spesa proprietaria evitabile. Separare perimetro centrale/deconcentrato e locale.
2. Germania: casi federali/regionali di OSS, sovranità digitale e licenze; distinguere le competenze dei Länder da quelle federali.
3. Spagna: rapporti 664 (progetto RHODAS) e 694, esaminare ipotesi e assenza di conclusione sui risparmi effettivi; relazione con regole di riuso e OCEX.
4. Paesi Bassi: rapporto sulle possibilità e limiti economici dell'OSS, e caso governance cloud; non attribuire universalmente la convenienza.
5. Lituania: licenze Microsoft acquistate ma non utilizzate; è una prova circoscritta di problema di fabbisogno/utilizzo, non confronto OSS.
6. Lettonia: audit cloud, fornitori nazionali/esteri e assenza di calcoli sui benefici; non prova che il fornitore locale sia in assoluto più conveniente.
7. Italia: CAD artt. 68–69, linee guida AgID, collegamento tra valutazione comparativa preventiva e controllo della spesa. Verificare i rapporti/decisioni originali per le piste giurisprudenziali e le condizioni del danno erariale.
8. Capacità tecnica: ECA, EUROSAI ITWG, ITASA, AITAM e standard sulle competenze degli auditor; confrontare casi per tipo di test tecnico, affidabilità del benchmark e professionalità dimostrata.

## Output atteso dall'AI ricevente

- Una mappatura fra schema esistente del progetto e schema dell'osservatorio.
- Moduli di dati integrati con attribuzione e data di verifica.
- Una sezione esplorabile dedicata a public audit & procurement, navigabile per paese/istituzione e tipo di evidenza.
- Un backlog esplicito di verifica e approfondimento.
- Una distinzione operativa fra "audit ICT", "comparazione tecnica o economica", "confronto OSS esplicito", "confronto fornitori locali", "rilievo di economicità", "azione concreta" e "risultato verificato".

Non considerare il dataset una verità definitiva. Il materiale è una base di ricerca riutilizzabile e una fotografia del lavoro svolto.
