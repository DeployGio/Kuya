# Kuya (canale di storie vere in inglese)

Stesso schema di Story-Time: **Motore-3D fa i video sul PC, questo repo li pubblica** su YouTube e TikTok.
Questo repo e' pubblico: qui non si mettono mai mp4, copertine o chiavi.

## Pubblicare un video
Il PC consegna l'mp4 in Motore-3D (ramo `video-<numero>`, cartella `consegna/`). Poi si aggiunge `coda/<nome>.json` su main:

```json
{"video": "3d:video-123:consegna/nome.mp4", "copertina": "3d:video-123:consegna/nome.jpg", "titolo": "...",
 "descrizione": "...", "tag": ["..."], "privacy": "public", "ora": "2027-01-05 18:00"}
```

- `ora` e' di Zurigo e facoltativa: il video si carica subito e YouTube lo pubblica da solo all'orario. Senza `privacy` resta privato.
- Lo stesso file non viene mai caricato due volte (`data/storico.json`). Una scheda con un errore resta in `coda/` e il workflow diventa rosso.

## Collegamento
- Secret: `YT_CLIENT_SECRET` (app Google di Kuya), `BLOX_TOKEN` (lettura di Motore-3D), `BUFFER_API_KEY` (account Buffer di Kuya).
- Workflow **Collega YouTube**: la prima volta scrive da solo l'id del canale in `config.yaml` e il repo si blocca su quel canale.
- Permessi chiesti a Google: caricare, gestire i video del canale (titolo, copertina, visibilita') e leggere le statistiche.
- TikTok: nome del canale Buffer in `config.yaml` > `tiktok_buffer_canale`. Escono solo i video `public`; `"tiktok": false` lo salta.
