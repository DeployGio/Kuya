# Kuya: come si fa ogni video

**STATO: ACCESO dal 31/12/2026** (Gio 30/12: "automatizziamo, da domani 3 video su delle storie esistenti fatte in metodo interessante").

**3 video al giorno in inglese, storie vere di PERSONE**, con i nostri personaggi 3D. Uscite alle **15:00, 18:00 e 21:00** di Zurigo (9, 12 e 15 a New York).
Una sessione per ogni video, avviata molte ore prima. Metodo di Mappamondo: poche regole, si guarda cosa va, idea originale, regia fatta apposta per la storia.

## Chi fa cosa
- **Questo repo**: istruzioni, storico e pubblicazione (YouTube + TikTok).
- **Motore-3D** (privato): kit, scene e render sul PC di Gio. Mai mp4, copertine o chiavi qui: questo repo e' pubblico.

## Ogni video
1. Quale uscita: la sessione delle 8:41 fa il video delle 15, quella delle 11:41 le 18, quella delle 14:41 le 21. Se `coda/` o `data/storico.json` (campo `esce`)
   hanno gia' un video per quell'ora di oggi, fermati.
2. Leggi `data/storico.json` e le views. Un video molto sopra o sotto gli altri: scrivi il perche' in una riga nella skill, "Cosa ha funzionato".
3. Guarda cosa va adesso su YouTube Shorts (true story, clever, escape, trick, "why he", "how she"). Prendi il tipo di aggancio, mai storia, testo o titolo di altri.
4. Scrivi 10 storie e scegli: una persona, un problema, un'idea strana che lo risolve (skill `video-kuya`, "Che storia scegliere"). Mai una gia' fatta. Varia: i 3 video del giorno non si somigliano
   (epoca, luogo, emozione: fuga, truffa, ingegno, giustizia, gesto gentile).
5. Controlla ogni fatto su almeno 2 fonti serie. Se e' discusso la voce lo dice ("soldiers said"). Se non torna si toglie.
6. Copione, voce, scene, prova, render, montaggio, verifica: skill `video-kuya`.
7. mp4 e jpg finiti in un ramo nuovo di Motore-3D, `kuya-pronto-<nome>` (solo la cartella `pronto/`), poi `coda/<nome>.json` su main qui (formato nel README, con `fonti`).
8. Guarda che il workflow "Pubblica" sia verde e che la scheda sia finita nello storico.
9. Una riga nella discussione Kuya: titolo, link, ora di uscita, eventuali problemi.

## Il PC
- Dalle 8 alle 11 e' di Storytime. Kuya dalle 11. Lo script aspetta da solo se trova Blender acceso. Un render dura circa 1 ora e un quarto: **un push solo, quando la prova e' giusta**.
- Un solo render di Kuya in attesa alla volta: prima di fare il push guarda in Actions di Motore-3D che "Kuya sul PC" non sia gia' in coda per un altro video.
- PC spento (il lavoro resta "queued"): aspetta. Se a 45 minuti dall'uscita non c'e' il video, l'uscita si sposta alla prima ora libera e si scrive nella discussione. Mai un video a meta'.

## Regole fisse
- Un video con errori non esce: si salta e si scrive nella discussione.
- Mai soldi o chiavi a pagamento. Copertina sempre. TikTok massimo 5 hashtag.
- Orari e numero di video li cambia solo Gio. Un extra non toglie mai un video fisso.
- Sul PC non si cancella niente. In Motore-3D si possono unire a main le aggiunte al kit fatte per i video, senza chiedere.
