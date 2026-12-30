---
name: video-kuya
description: Fa uno short di Kuya (storia vera in inglese con gli omini 3D in Blender), dalla storia al video finito. Usala per ogni video o prova del canale Kuya.
---

# Short di Kuya

Il kit e la guida ai comandi stanno in Motore-3D: `kuya/LEGGIMI.md` (leggilo tutto) e l'esempio completo `kuya/video/ada`.
Giudizi di Gio sui primi 9 short: Motore-3D, ramo `kuya-sorgenti`, `KUYA.md`.

## Cosa vuole Gio
- Storie vere di persone. "Si capisca meglio", "puo' andare piu' veloce".
- Ogni video diverso: persona, luogo, colori, musica e regia nati da quella storia. Il kit e' un attrezzo, non uno stampo.
- Il personaggio Kuya (capelli blu) nelle storie vere non compare: il protagonista e' la persona vera.

## Copione
- 90-125 parole, 40-52 secondi. 20-24 frasi corte da parlato.
- Prima frase = il fatto piu' forte, entro 2 secondi, e si VEDE ("This mom is terrified of polar bears" + un orso che si alza dietro di lei).
- **Una frase, un'azione, ben visibile.** Se non si vede si cambia o si toglie. Si mostra la causa, non solo il risultato.
- Una persona, un fatto, una svolta. Non tutta la vita. Un oggetto riconoscibile che torna alla fine (le scarpine di Ada).
- Perche' -> guaio -> peggio -> cosa si inventa -> finale che ripaga. Deve capirsi senza audio.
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

## Ordine del lavoro (circa 3 ore, di cui 1 e un quarto di render)
1. `prepara.sh` in sottofondo mentre cerchi la storia e controlli i fatti.
2. `nuovo.sh <nome>`, copione, voce. Ascolta i tempi: somma e pause.
3. `story.py`: 18-24 scene. Persone nuove in `WHO`, luoghi e oggetti nuovi in `gente.py` e `posti.py`.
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
Fatte: Violet Jessop (Titanic), Ada Blackjack. Troppo viste: Juliane Koepcke, Harrison Okene, "She survived the Titanic".
Pronta da scrivere: Poon Lim, 133 giorni su una zattera (fatti da ricontrollare in `kuya-sorgenti`, FONTI.md).

## Cosa ha funzionato
(da riempire con le views vere)
