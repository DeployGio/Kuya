# Kuya: come si fa ogni video

**STATO: ACCESO dal 31/12/2026** (Gio 30/12: "automatizziamo, da domani 3 video su delle storie esistenti fatte in metodo interessante").

**Dal 1/1/2027: DUE video seri al giorno** (Gio 31/12 14:23), in inglese, storie vere di PERSONE, con i nostri personaggi 3D (Gio 31/12: "un video serio per tutti e 3 i canali"). Uscite alle **15:00** e alle **19:00** di Zurigo, **fatti il giorno stesso**: si parte alle 11 e alle 15 (Gio 31/12 14:18: "devono uscire il giorno stesso e li fai il giorno stesso"). Mai video preparati per i giorni dopo.
**Tutto automatico: esce da solo, senza aspettare il si' di Gio** (Gio 31/12 02:52: "fallo uscire di sicuro, voglio che e' automatizzato da tutti i canali"). Il video finito si manda comunque nella discussione Kuya. Se avanza tempo si migliorano le scene deboli e si tengono le versioni finche' non e' uscito.
Una sessione per video: il tempo va quasi tutto nella scelta della storia e nei primi 3 secondi. Metodo di Mappamondo: poche regole, si guarda cosa va, idea originale, regia fatta apposta per la storia.

> **DAL 3/1/2027: UN SOLO VIDEO AL GIORNO, alle 20:00** (Gio 2/1/2027 04:17), con piu' tempo e piu' cura per colori, dettagli e grafica. Si parte alle 11:37. Dove sotto si parla di due video o di altri orari, vale questa riga.
>
> **DAL 2/1/2027: DUE VIDEO AL GIORNO, UN SOLO STILE** (Gio 1/1 22:50-23:00). Escono alle **14:00 e alle 20:00** di Zurigo, fatti il giorno stesso, da soli. Questo blocco vince su tutto il resto di questa pagina.
> - Skill **`video-toon`**, kit Motore-3D `kuya/toon/`: cartone 3D coi contorni neri, storie vere di chi fa una cosa che sembra folle e si scopre geniale. Personaggi e luoghi nuovi ogni volta.
> - Carta, ombre, videogioco e storie in Blender (`video-carta`, `video-mosse`, `video-kuya`) si fanno solo se Gio le chiede.
> - Tutto nel cloud: la parte "Il PC" qui sotto non serve.

## Chi fa cosa
- **Questo repo**: istruzioni, storico e pubblicazione (YouTube + TikTok).
- **Motore-3D** (privato): kit, scene e render sul PC di Gio. Mai mp4, copertine o chiavi qui: questo repo e' pubblico.

## Ogni video
1. Uscita: le 15 o le 19 di oggi, secondo quando sei partito. Se `coda/` o `data/storico.json` (campo `esce`)
   hanno gia' un video per quell'ora, fermati. Un extra chiesto da Gio non conta. Se mancano meno di 10 minuti la scheda va senza `ora`: esce appena pronta.
2. Leggi `data/storico.json` e le views. Un video molto sopra o sotto gli altri: scrivi il perche' in una riga nella skill, "Cosa ha funzionato".
3. Guarda cosa va adesso su YouTube Shorts (true story, clever, escape, trick, "why he", "how she"). Prendi il tipo di aggancio, mai storia, testo o titolo di altri.
4. Scrivi 20 storie vere e tienine UNA: si capisce in una frase e in una sola immagine. Una persona, un problema, un'idea strana che lo risolve (skill `video-kuya`, "Che storia scegliere"). Mai una gia' fatta. Varia rispetto agli ultimi 3 video
   (epoca, luogo, emozione: fuga, truffa, ingegno, giustizia, gesto gentile).
5. Controlla ogni fatto su almeno 2 fonti serie. Se e' discusso la voce lo dice ("soldiers said"). Se non torna si toglie.
6. Copione, voce, scene, tre versioni dei primi 3 secondi a confronto, prova, render, montaggio, verifica: skill `video-kuya`.
7. mp4 e jpg finiti in un ramo nuovo di Motore-3D, `kuya-pronto-<nome>` (solo la cartella `pronto/`), poi `coda/<nome>.json` su main qui (formato nel README, con `fonti`).
8. Guarda che il workflow "Pubblica" sia verde e che la scheda sia finita nello storico.
9. Una riga nella discussione Kuya: video, titolo, link, ora di uscita, eventuali problemi.

## Il PC
- **Un render alla volta** (Gio 31/12): mai mentre un'altra discussione usa il PC. Prima di Kuya tocca a Block Stories: il push parte quando ha finito, e poi la si avvisa. Di solito il PC si spegne alle 18:30: il PC e' di Kuya dalle 12 alle 14 (video delle 15, render entro le 12:35) e dalle 16:30 alle 18:30 (video delle 19, render entro le 17:05). Prima si scrive, si disegna e si provano gli inizi nel cloud. Lo script aspetta da solo se trova Blender acceso. Un render dura circa 1 ora e un quarto: **un push solo, quando la prova e' giusta**.
- Un solo render di Kuya in attesa alla volta: prima di fare il push guarda in Actions di Motore-3D che "Kuya sul PC" non sia gia' in coda per un altro video.
- PC spento (il lavoro resta "queued"): aspetta. Se a 45 minuti dall'uscita non c'e' il video, l'uscita si sposta piu' tardi lo stesso giorno e si scrive nella discussione; mai al giorno dopo da soli. Mai un video a meta'.

## Regole fisse
- Un video con errori non esce: si salta e si scrive nella discussione.
- Mai soldi o chiavi a pagamento. Copertina sempre. TikTok massimo 5 hashtag.
- Far uscire subito un video gia' programmato (se lo chiede Gio): stessa scheda, senza `ora`, con `"anticipa": true`. Non fa doppioni.
- Orari e numero di video li cambia solo Gio. Un extra non toglie mai un video fisso.
- Sul PC non si cancella niente. In Motore-3D si possono unire a main le aggiunte al kit fatte per i video, senza chiedere.
