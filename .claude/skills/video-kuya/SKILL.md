---
name: video-kuya
description: Fa uno short di Kuya (storia vera in inglese con gli omini 3D in Blender), dalla storia al video finito. Usala solo quando Gio chiede una storia vera in 3D; i video normali dal 2/1/2027 usano le skill video-carta e video-mosse.
---

# Short di Kuya

Il kit e la guida ai comandi stanno in Motore-3D: `kuya/LEGGIMI.md` (leggilo tutto) e l'esempio completo `kuya/video/ada` (per il codice e la grafica: storia e inizio NON sono da imitare).
Giudizi di Gio sui primi 9 short: Motore-3D, ramo `kuya-sorgenti`, `KUYA.md`.

Prima dell'idea: `GUIDA-VIDEO-FORTE.md` qui accanto e `python3 concorrenti.py storie` (cosa va oggi, senza PC). Si prende la leva, mai storia o frasi. Dove differisce, vale questa skill.

## Cosa vuole Gio
- Storie vere di persone. "Si capisca meglio", "puo' andare piu' veloce".
- Ogni video diverso: persona, luogo, colori, musica e regia nati da quella storia. Il kit e' un attrezzo, non uno stampo.
- Il personaggio Kuya (capelli blu) nelle storie vere non compare: il protagonista e' la persona vera.

## Che storia scegliere (prova dal 31/12, dopo aver guardato i numeri con Gio)
- Una persona vera con un problema enorme e **un'idea strana che lo risolve**: un trucco, una fuga, una truffa, un'invenzione, un gesto furbo. Chi guarda deve pensare "e perche' lo fa?" oppure "e come fa a funzionare?".
- Prova della frase: "He [azione assurda]... to [scopo impossibile]". Se l'azione non si disegna in una sola immagine, o non incuriosisce, si cambia storia.
- Non piu' "e' sopravvissuto N giorni" e naufragi: ce ne sono troppi uguali. Prima di scegliere cerca la storia su YouTube Shorts: se c'e' gia' in tanti video con poche views, si scarta. Mai rifare la storia di un video appena uscito di altri.

## Inizio e tenuta (i numeri dicono che si perde qui)
- **Secondo 0-2: l'azione strana e' gia' in corso**, in primo piano, con la camera che si muove. Mai il personaggio in piedi che presenta se stesso o il suo stato d'animo. Niente luogo e data nella prima frase.
- Prima frase = "You + azione o situazione assurda", senza spiegare perche'. Luogo e anno solo in scritta, dopo il secondo 2.
- Secondo 3-6: il contrasto (tutti gli altri fanno il contrario, qualcuno lo prende in giro, o cosa succedera' stasera). La domanda resta aperta fino alla fine.
- Passato e famiglia: al massimo una frase, dopo il secondo 10 e solo se serve al trucco. (Ada: figlio malato e orfanotrofio al secondo 4 hanno fermato la storia.)
- Ogni 5-7 secondi qualcosa va storto o si scopre un pezzo del trucco. Il trucco si VEDE funzionare: spaccato, vista dall'alto, oggetto aperto.
- Se nella storia vera c'e' qualcuno che non ci crede (vicino, guardia, capo), torna alla fine e resta a bocca aperta: fa ridere e chiude il cerchio.
- Durata 40-55 secondi, 90-125 parole: conta che ogni secondo aggiunga qualcosa, non che sia corto. Il finale chiude il "come" in una frase e l'ultima immagine si attacca alla prima, cosi' si riguarda.
- Prima del render: guarda solo i primi 3 secondi senza audio. Se non si capisce cosa sta facendo, si rifa' l'inizio.

- **Tre inizi a confronto** (dal 1/1): per la storia scelta disegna 3 versioni diverse dei primi 3 secondi (azione, inquadratura o prima frase diversa, non tre ritocchi). Provini a 0, 0,5, 1, 2 e 3 secondi in un foglio unico, piccoli come sul telefono e senza audio. Si tiene quella che si capisce prima e fa chiedere "perche'?"; il motivo in una riga nella discussione Kuya. Solo dopo si fa il resto.
- **Una storia sola che cresce fino a una svolta.** Rileggi ogni scena: se togliendola la storia si capisce lo stesso, via.
- **Obiettivo in YouTube Studio: almeno 75% che resta a guardare e 80% guardato.** Per ora: Bully 70% e 86%, Ada 60% e circa 50%.

## Come si racconta (Gio 31/12: "guarda TOI Histoire per come racconta le cose")
Il fatto e' vero, ma lo VIVE chi guarda. Si prende il modo di raccontare, mai storie, frasi, disegni o personaggi di altri.
- **"You", al presente**: "You are Germany's best spy in London." Il nome vero della persona e la scritta TRUE STORY appaiono in etichetta.
- **Un segreto che sa solo chi guarda**: subito dopo la prima frase arriva quella che la ribalta ("You've never been to London"). Il gusto e' vedere gli altri che ci cascano.
- **Scenette, non riassunto**: ogni 8-10 secondi qualcuno parla (3-5 battute brevi in tutto), con voce sua: quinto valore in `copione.json` (bm_george, bm_lewis, af_bella...). Battuta, pausa, reazione.
- **Narratore serio, cose assurde**: la voce resta calma, la risata la fanno il dettaglio e la pausa. Dettagli piccoli e precisi (una guida turistica, un necrologio), mai aggettivi.
- **Gag sullo sfondo**: qualcosa di buffo che la voce non commenta.
- **La cosa cresce**: 1 spia, poi 27. Ogni passo piu' assurdo del precedente, poi una frase finale che ribalta l'inizio.
- Fatti, numeri, date ed esito restano veri. Le battute inventate sono solo reazioni ovvie, mai un fatto nuovo; nella descrizione: "Dialogue is dramatized."
- Tragedie, schiavitu', vittime vere: niente scherzi e niente "you" comico, oppure si sceglie un'altra storia.
- Esempio di copione: Motore-3D `kuya/copioni/garbo.json`.

## Copione
- 18-24 frasi corte da parlato.
- **Una frase, un'azione, ben visibile.** Se non si vede si cambia o si toglie. Si mostra la causa, non solo il risultato.
- Una persona, un fatto, una svolta. Non tutta la vita. Un oggetto riconoscibile che torna alla fine (le scarpine di Ada).
- Azione strana -> contrasto -> guaio -> come funziona il trucco -> finale che ripaga. Deve capirsi senza audio.
- Morti e tragedie con rispetto, senza sangue.

## Grafica e dinamica (Gio 31/12: "usa piu' skill per rendere meglio i video graficamente", "falli piu' dinamici")
- Prima delle scene leggi in Motore-3D `.claude/skills/regia-video` (SKILL.md, reference/regia.md, inquadrature.md, effetti.md) e `kuya/LEGGIMI.md`, parte "Grafica e movimento". Regia intensita' 2-3.
- Scrivi prima la lista delle inquadrature: per ogni frase piano, angolo, movimento di camera, effetto, cosa fa il personaggio. Mai due uguali di fila, mai camera ferma, mai fondo vuoto.
- Ogni luogo nuovo con cielo, lontano, personaggio e vicino, ombre a terra e qualcosa che si muove dietro (neve, nuvole, onde, foglie, gente).

## Scene
- Personaggi grandi, inquadrature vicine: si guarda dal telefono. Taglio ogni 1,5-3 s, qualcosa si muove dal fotogramma 0.
- Protagonista con un colore forte e sempre quello (parka rosso). Cielo o fondo in contrasto con chi parla.
- Chi, dove, quando in scritta (`LABELS`) a ogni cambio.
- Sottotitoli a 1400 px di altezza: niente di importante sotto.
- Canzoni di Gio prima di tutto (Motore-3D, `kuya/musica/`, regole in `kuya/LEGGIMI.md`): scegli quella adatta, mai la stessa degli ultimi 2 video. La voce si deve sentire sempre bene (Gio 30/12). Se nessuna va bene:
- Musica che segue la storia: tensione, vuoto, respiro; una melodia dell'oggetto che torna nel finale. Silenzio breve prima dei colpi.

- Suggerimenti dai rivali Roblox (31/12, da provare): facce piu' grandi, luce che cambia durante la storia, pochi posti curati visti da molte angolazioni.

## Ordine del lavoro (render sul PC al proprio turno, circa 1 ora e un quarto)
1. `prepara.sh` in sottofondo mentre cerchi la storia e controlli i fatti.
2. `nuovo.sh <nome>`, copione, voce. Ascolta i tempi: somma e pause.
3. I tre inizi a confronto, poi `story.py`: 18-24 scene. Persone nuove in `WHO`, luoghi e oggetti nuovi in `gente.py` e `posti.py`.
4. `prova.sh`: 2-3 fogli di provini con inizio, meta' e fine di ogni scena (la camera si muove: il soggetto deve restare intero); correggi finche' ogni scena si legge da piccola.
5. Copertina, audio, `prefaces.py`, push: parte il render. Intanto sottotitoli e scheda.
6. Montaggio, `verifica.py`, guarda `/tmp/verifica.jpg` e i fotogrammi a 0, 0,5, 1, 2 e 3 secondi. Poi si pubblica.
Tetto: 5 fogli di prova, 1 render (un secondo solo se c'e' un errore vero).

## Errori gia' visti
- Orsi bianchi su neve bianca: cielo storm o eve. Oggetto portato in mano davanti alla faccia: abbassarlo o rimpicciolirlo.
- `lid` a meta' = faccia arrabbiata. Sbuffi e fumo troppo grandi coprono il viso.
- Chi cammina davanti alla camera copre gli altri: metterlo di lato e piu' indietro.

## Titolo, descrizione, copertina
- Titolo: la situazione, max 60 caratteri, senza svelare il finale. Descrizione: 2 righe, le fonti, 3-5 hashtag.
- Copertina: soggetto grande, 2-4 parole enormi, etichetta TRUE STORY.

## Storie gia' fatte o da non fare
SCELTA DA GIO per l'uscita delle 15:00 del 31/12: Garbo (Juan Pujol), copione in Motore-3D `kuya/copioni/garbo.json` (da copiare dopo `nuovo.sh garbo`); fonti: mi5.gov.uk/agent-garbo e en.wikipedia.org/wiki/Juan_Pujol_Garc%C3%ADa.
Fatte: Violet Jessop (Titanic), Ada Blackjack. Troppo viste: Juliane Koepcke, Harrison Okene, "She survived the Titanic".
Uscita 1/1/2027: la nave travestita da isola (Abraham Crijnssen, 1942), Motore-3D `kuya/video/isola`.
Uscita 31/12: Garbo, la spia con 27 agenti inventati (Motore-3D `kuya/video/garbo`).
Prova dell'automatico 31/12 (NON pubblicata: se Gio dice si' esce quella, non rifarla): l'appartamento segreto nel centro commerciale (Providence, 2003-2007), Motore-3D `kuya/video/mall`.
Prima di scegliere: `python3 concorrenti.py --storia "parole" "parole"` dice quanti short ci sono gia' e con che views.
Gia' piene di video con 1-2 mila views (31/12): Reg Spiers nella cassa, capitano di Köpenick, patate di Parmentier, Blondin, cavallo di legno, aliante di Colditz, Corrigan, Tudor e il ghiaccio, imperatore Norton.
Scartata: Poon Lim, 133 giorni su una zattera (storia di sopravvivenza, gia' troppo vista).

## Lezioni del 1/1 (isola)
- Ormai ogni storia famosa ha gia' decine di short: conta se qualcuno di canali piccoli fa 10 volte la media (l'isola: 17-32 mila contro 1-2 mila). Se si', la leva funziona; la differenza la fanno dettagli che gli altri non hanno.
- I dettagli buoni stanno nelle fonti del posto e nella lingua del posto (museo olandese: mezzo equipaggio rimasto a terra, due scimmie a bordo). Cercare sempre anche li'.
- Le pause dentro una frase spostano le parole: prima di fissare i tempi delle scene lanciare `subs.py` e guardare `env` in v.json (erano sbagliati fino a 1 secondo).
- Provino ogni 0,2 s prima del render: le scene ferme oltre 1 secondo si vedono subito. Rimedi usati: camera che si allontana e scopre il resto, occhi che si aprono nel buio, chi guarda due volte.
- Oggetti in mano: carta all'altezza del petto, asta e ascia dal lato opposto alla faccia.

## Cosa ha funzionato
31/12: tra i primi video tengono meglio quelli con una domanda aperta (scambio di vita col bullo, "quante volte ti rivedro'"); Ada, triste e lenta all'inizio, si guarda circa a meta'. Tra gli altri canali vanno molto sopra la loro media le storie con un trucco, anche con grafica semplice.

## Lezioni della prova del 31/12 (centro commerciale)
- Un oggetto grande e rosso che torna (il divano) tiene insieme la storia: apre, e chiude con la stessa battuta ("Nice couch").
- In verticale due persone che portano una cosa larga non ci stanno: la cosa va sopra la testa.
- Il segreto che sa solo chi guarda si fa vedere in fondo alla scena, mentre i protagonisti ridono (la guardia sulla porta). E' anche la copertina.
- Un alone di luce davanti ai personaggi li rende grigi: gli aloni vanno sempre dietro.
- `foglio.sh` con piu' di 12 scene supera i 2 minuti: lanciarlo a pezzi. `subs.py` (1 minuto e mezzo) va lanciato PRIMA di scrivere le scene, cosi' i tempi delle parole sono giusti dal principio.
- Il render e' durato oltre 2 ore invece di 1 e un quarto: le scene con la folla costavano 4 volte le altre. Il kit ora prepara ogni immagine 5-10 volte piu' in fretta. Resta la regola: massimo una scena di folla, corta. Se dopo 30 minuti di render ne e' fatto meno di un terzo, l'uscita si sposta piu' tardi lo stesso giorno e lo si scrive subito nella discussione.
