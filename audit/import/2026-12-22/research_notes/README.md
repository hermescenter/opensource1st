# Materiali di ricerca precedenti alla normalizzazione

Questi sette file JSON contengono le schede compilate durante la ricognizione documentale, prima della generazione del dataset unitario: mandati, contatti, poteri, casi, fonti, lacune, capacità tecniche, letteratura e articolazioni territoriali.

Sono appunti di ricerca distillati, non copie degli originali e non trascrizioni integrali dei siti consultati. Possono contenere varianti, approssimazioni e riferimenti duplicati o da verificare. Non attribuire una singola frase a una fonte solo perché si trova nella medesima scheda. Usare gli ID e le qualificazioni di evidenza del dataset normalizzato per il collegamento puntuale.
 
- northwest.json, south.json, east.json: schede nazionali e sovranazionale, casi ICT, fonti e lacune.
- benchmarks.json: Svizzera, Norvegia, Islanda.
- territorial.json: organismo e livello territoriale, siti e directory.
- core_research.json, east_research.json: letteratura, guide tecniche, risorse comparative, reti.

Per ricostruire il dataset del sito, eseguire `python scripts/rebuild_dataset.py` dalla radice dell'archivio. I path assoluti del generatore originale sono stati sostituiti con quelli relativi alla struttura di questo pacchetto. Il dataset già generato è incluso; non è necessario ricostruirlo per leggere il sito.
