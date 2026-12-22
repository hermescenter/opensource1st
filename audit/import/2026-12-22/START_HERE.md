# OpenSource1st — European Public Audit Observatory | Knowledge handoff

**Snapshot della ricerca: 22 dicembre 2026.**

Questo pacchetto unico è concepito per l'integrazione in OpenSource1st.eu da parte di un'altra AI o di un team di ricerca. Contiene il sito già realizzato, le basi dati, i materiali documentali distillati, l'inventario delle fonti e la struttura per retrieval e verifica. Non è stato modificato il repository esterno OpenSource1st.

## Per iniziare

1. **Per un'AI:** leggere `HANDOFF_AI.md`, `knowledge_base/README.md`, `knowledge_base/stats.json` e `site/data/schema.json`. Caricare `knowledge_base/corpus.jsonl` e `knowledge_base/source_index_corpus.jsonl` (oppure il file combinato `rag_corpus_complete.jsonl`, non tutti insieme per evitare duplicati).
2. **Per la consultazione umana:** aprire `site/index.html` in un browser dopo avere estratto lo ZIP. Non richiede connessione né server, tranne quando si seleziona un riferimento esterno. [Import 2026-12-22: indirizzo di un'anteprima privata rimosso, vedi ../PROVENANCE.md.]
3. **Per l'integrazione applicativa:** utilizzare `site/data/dataset.json`, `schema.json`, i CSV e `audit_observatory.sqlite`; gli ID originari vanno conservati.
4. **Per ricerca testuale e citazioni:** interrogare `knowledge_base/knowledge.sqlite` (FTS5), le schede Markdown in `knowledge_base/dossiers/`, il registro delle fonti e le associazioni tra fonti e chunk.
5. **Per la riproducibilità:** consultare `research_notes/`, `scripts/rebuild_dataset.py` e `scripts/build_knowledge_base.py`. Il primo rigenera la base dati per il sito; il secondo ricostruisce il corpus a partire dai dati normalizzati e dagli appunti.

## Perimetro e limiti

UE-27, istituzioni UE, Regno Unito, Svizzera, Norvegia e Islanda. Non è un censimento integrale di tutti gli stati europei, regioni, province o comuni. La copertura e la profondità sono differenti da paese a paese. Le ricerche originali contengono rapporti ufficiali, piste e fonti secondarie. Non tutti i riferimenti registrati sono stati aperti e letti integralmente. L'assenza di evidenza non costituisce evidenza di assenza.

**Le fonti esterne sono indicizzate, non replicate integralmente.** Il materiale qui contenuto è costituito da metadati bibliografici, indirizzi web, collegamenti alle evidenze, sintesi e dati derivati. Non sono incluse copie integrali di siti, PDF, articoli o materiali di terzi protetti: per l'esame originale, seguire gli URL; verificare licenze e condizioni prima di scaricare o redistribuire. Il registro conserva anche riferimenti individuati tramite ricerche o directory e non verificati a fondo. Non chiamare tutti gli URL "consultati integralmente".

I dati sono una ricognizione desk-based, non una consulenza giuridica, un audit formale o un accertamento di danno erariale.

## File principali

| Percorso | Utilizzo |
|---|---|
| HANDOFF_AI.md | Brief, istruzioni e criteri per l'integrazione nell'altro progetto |
| site/index.html | Sito offline e copia delle risorse statiche |
| site/data/dataset.json | Dataset originale completo |
| site/data/audit_observatory.sqlite | Base dati relazionale originale |
| site/data/*.csv | Formati tabellari |
| research_notes/*.json | Appunti distillati pre-normalizzazione e note sulle fonti principali |
| knowledge_base/source_registry.jsonl | Una scheda per URL, metadati e collegamenti al corpus |
| knowledge_base/source_sites.json | Indice per host e record URL associati |
| knowledge_base/source_links.jsonl | Relazioni tra fonte e chunk, con distinzione diretto/contesto |
| knowledge_base/corpus.jsonl | Corpus di conoscenza sintetizzata strutturato |
| knowledge_base/source_index_corpus.jsonl | Record bibliografici di retrieval per ogni URL |
| knowledge_base/rag_corpus_complete.jsonl | Unione dei due flussi precedenti |
| knowledge_base/knowledge.sqlite | Indicizzazione testuale, fonti e relazioni |
| knowledge_base/dossiers/ | Dossier Markdown per paese, audit, studi, metodologia e host |
| scripts/ | Ricostruzione e ricerca lessicale |
| MANIFEST.json | Inventario con hash SHA-256 e dimensione per file |

Nessuna credenziale, cookie o chiave API è necessaria.

Nota: `site/data/observatory-github.zip` è il precedente export standalone incluso invariato affinché funzioni il link del sito. Ha contenuto duplicato rispetto a `site/` e **non va ingerito di nuovo**. Il presente ZIP è il pacchetto unico di consegna completo.
