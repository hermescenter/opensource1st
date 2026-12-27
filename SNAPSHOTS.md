# Snapshot settimanali dei dati

Ogni domenica il progetto pubblica uno snapshot **completo** dei suoi dati, prove comprese: chiunque può scaricarlo e
rifare tutto sul proprio server (decisione di Fabio, 13/12/2026). Everything public, evidence included (country analyses with sources, research logs, translation reviews, outreach directory of organisations). Only cleaning: the exit IP of the residential line. Not included because not public data: ~/outreach-private (researcher contacts)..
Lo snapshot si fa con `tools/release/snapshot.py`, la configurazione è `pipeline/snapshot.json`.
`pubblicazione/git/` holds the full repository as a git bundle (history included), `pubblicazione/sito/` the built site (`_site`); the data folders are also in clear for those who do not use git. How to rebuild everything: pipeline/PIPELINE.md.

## Replica dell'ultima settimana

```
curl -fsSLO https://visibilita.51-158-36-151.sslip.io/snapshots/opensource1st/replica.sh
bash replica.sh https://visibilita.51-158-36-151.sslip.io/snapshots/opensource1st 2026-W52 ./opensource1st
```

Lo script scarica il manifest e i pacchetti, verifica lo sha256 di ognuno ed estrae i file al loro posto; si può
interrompere e riprendere. Servono curl, sha256sum, zstd, tar e python3.

## Settimane disponibili

| settimana | creato | dimensione | pacchetti | commit del codice | file |
|---|---|---:|---:|---|---|
| 2026-W52 | 2026-12-27 | 0.03 GB | 16 | `fa10a6fa21` | [manifest](https://visibilita.51-158-36-151.sslip.io/snapshots/opensource1st/2026-W52/manifest.json) · [replica](https://visibilita.51-158-36-151.sslip.io/snapshots/opensource1st/2026-W52/REPLICA.md) |
| 2026-W51 | 2026-12-20 | 0.03 GB | 16 | `e8302bc9d0` | [manifest](https://visibilita.51-158-36-151.sslip.io/snapshots/opensource1st/2026-W51/manifest.json) · [replica](https://visibilita.51-158-36-151.sslip.io/snapshots/opensource1st/2026-W51/REPLICA.md) |
| 2026-W50 | 2026-12-13 | 0.04 GB | 21 | `21c3e05bf5` | [manifest](https://visibilita.51-158-36-151.sslip.io/snapshots/opensource1st/2026-W50/manifest.json) · [replica](https://visibilita.51-158-36-151.sslip.io/snapshots/opensource1st/2026-W50/REPLICA.md) |

Si tengono le ultime settimane; i pacchetti che non cambiano sono condivisi, quindi una settimana nuova occupa solo
quello che è cambiato.
