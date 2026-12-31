# Kuya: come si fa ogni video

**STATO: ACCESO dal 31/12/2026** (Gio 30/12: "automatizziamo, da domani 3 video su delle storie esistenti fatte in metodo interessante").

**Dal 1/1/2027: UN video serio al giorno**, in inglese, storie vere di PERSONE, con i nostri personaggi 3D (Gio 31/12: "un video serio per tutti e 3 i canali"). Uscita alle **10:00** di Zurigo, **preparato il giorno prima**.
**Prima di pubblicare si manda il video a Gio nella discussione Kuya e si aspetta il suo si'** (31/12: "me li fai vedere prima di postarli e ti dico se vanno bene o rifarli"). Senza risposta non esce. Se avanza tempo si migliorano le scene deboli e si tengono tutte le versioni finche' non e' pubblicato.
Una sessione sola al giorno: il tempo in piu' va tutto nella scelta della storia e nei primi 3 secondi. Metodo di Mappamondo: poche regole, si guarda cosa va, idea originale, regia fatta apposta per la storia.

## Chi fa cosa
- **Questo repo**: istruzioni, storico e pubblicazione (YouTube + TikTok).
- **Motore-3D** (privato): kit, scene e render sul PC di Gio. Mai mp4, copertine o chiavi qui: questo repo e' pubblico.

## Ogni video
1. Uscita: le 10 di domani. Se `coda/` o `data/storico.json` (campo `esce`)
   hanno gia' un video per quell'ora, fermati.
2. Leggi `data/storico.json` e le views. Un video molto sopra o sotto gli altri: scrivi il perche' in una riga nella skill, "Cosa ha funzionato".
3. Guarda cosa va adesso su YouTube Shorts (true story, clever, escape, trick, "why he", "how she"). Prendi il tipo di aggancio, mai storia, testo o titolo di altri.
4. Scrivi 20 storie vere e tienine UNA: si capisce in una frase e in una sola immagine. Una persona, un problema, un'idea strana che lo risolve (skill `video-kuya`, "Che storia scegliere"). Mai una gia' fatta. Varia rispetto agli ultimi 3 video
   (epoca, luogo, emozione: fuga, truffa, ingegno, giustizia, gesto gentile).
5. Controlla ogni fatto su almeno 2 fonti serie. Se e' discusso la voce lo dice ("soldiers said"). Se non torna si toglie.
6. Copione, voce, scene, tre versioni dei primi 3 secondi a confronto, prova, render, montaggio, verifica: skill `video-kuya`.
7. Manda il video a Gio e aspetta il si'. Poi mp4 e jpg finiti in un ramo nuovo di Motore-3D, `kuya-pronto-<nome>` (solo la cartella `pronto/`), poi `coda/<nome>.json` su main qui (formato nel README, con `fonti`).
8. Guarda che il workflow "Pubblica" sia verde e che la scheda sia finita nello storico.
9. Una riga nella discussione Kuya: titolo, link, ora di uscita, eventuali problemi.

## Il PC
- **Un render alla volta** (Gio 31/12): mai mentre un'altra discussione usa il PC. Prima di Kuya tocca a Block Stories: il push parte quando ha finito, e poi la si avvisa. Di solito il PC si spegne alle 18:30: push del render intero entro le 16. Prima si scrive, si disegna e si provano gli inizi nel cloud. Lo script aspetta da solo se trova Blender acceso. Un render dura circa 1 ora e un quarto: **un push solo, quando la prova e' giusta**.
- Un solo render di Kuya in attesa alla volta: prima di fare il push guarda in Actions di Motore-3D che "Kuya sul PC" non sia gia' in coda per un altro video.
- PC spento (il lavoro resta "queued"): aspetta. Se a 45 minuti dall'uscita non c'e' il video, l'uscita si sposta alla prima ora libera e si scrive nella discussione. Mai un video a meta'.

## Regole fisse
- Un video con errori non esce: si salta e si scrive nella discussione.
- Mai soldi o chiavi a pagamento. Copertina sempre. TikTok massimo 5 hashtag.
- Orari e numero di video li cambia solo Gio. Un extra non toglie mai un video fisso.
- Sul PC non si cancella niente. In Motore-3D si possono unire a main le aggiunte al kit fatte per i video, senza chiedere.
