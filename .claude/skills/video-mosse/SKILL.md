---
name: video-mosse
description: Fa uno short di Kuya con le OMBRE oppure a VIDEOGIOCO a 64 bit, su cosa fare (e non fare) in una situazione assurda ma possibile. Usala quando il turno del giorno e' ombre o videogioco.
---

# Ombre e videogioco (due dei tre stili di Kuya dall'1/1/2027)

Gio 1/1/2027 15:18: tre video al giorno, "uno con le ombre, uno questo stile qua [carta] e uno a 64 bits. Pero' dovresti mettere piu' una canzone a 64 bits da sotto".
Kit ed esempi finiti in Motore-3D, `kuya/mosse/` (leggi `LEGGIMI.md`). Tutto nel cloud. Il terzo stile ha la sua skill, `video-carta`.

## L'idea (tutti e due gli stili)
- Una situazione che puo' capitare davvero e in cui l'istinto sbaglia: la cosa che fanno tutti peggiora tutto, quella giusta sembra folle. "Your car just went into a lake. Do not call 911."
- 20 idee, una sola: si capisce in una frase, fa chiedere "e allora cosa faccio?". Meglio se puo' succedere stasera. Mai una gia' fatta, mai lo stesso tema nei due stili.
- `python3 .claude/skills/video-kuya/concorrenti.py --storia "parole"`: cosa va e con che views. Si prende la leva, mai testo, disegni o titolo di altri.
- **E' sicurezza vera: un consiglio sbagliato fa male a qualcuno.** Ogni mossa viene da una fonte seria letta davvero (enti di soccorso, pompieri, protezione civile, medici), confermata da una seconda. Se le fonti non sono d'accordo si cambia idea. Mai medicine, dosi, armi, o come fare del male.
- Un caso vero in una frase (luogo e anno, con fonte), senza morti mostrati.

## Il copione
- 60-80 secondi, "you" al presente, 18-24 frasi corte. L'azione e' gia' in corso al secondo 0, la frase che spiazza entro il secondo 3.
- Tre mosse sbagliate, una alla volta, ognuna con la sua fine e il PERCHE' (la parte che insegna). Poi la mossa giusta, chiara, in 3 parole che si ricordano. Poi il caso vero. Ultima frase: una domanda a chi guarda.
- Ogni mossa sbagliata finisce in modo diverso; battute brevi, mai cattive.

## VIDEOGIOCO
- Pixel 180x320 ingranditi, quattro vite, menu con la scelta, GAME OVER, livello finale vinto.
- **Canzone vera sotto, tutta la durata**: `canzone64.py`, con strofa, ritornello che resta in testa, momento buio, ritornello della vittoria. Melodia, accordi, bpm e strumenti nuovi per ogni video. Si ferma solo ai game over. Si deve sentire, ma la voce vince sempre (almeno 9-10 dB). Se Gio manda una canzone sua, si usa quella.
- Effetti da console corti, uno per azione.

## OMBRE
- Sagome nere su cieli accesi, teatro d'ombre: una luce forte, profondita' in tre piani, un solo colore che conta (rosso = pericolo). Occhi e bocca chiari, cosi' le facce si leggono.
- Musica: le canzoni di Gio prima di tutto (Motore-3D `kuya/musica/`, come si usano in `kuya/mosse/LEGGIMI.md`, "canzoni.py"). Per le ombre c'e' "Sirens" (Gio 1/1: "la parte in mezzo puo' andare bene per i video con l'ombra"): tensione sulle mosse sbagliate, si apre sulla mossa giusta. Mai la stessa canzone in due video di ombre di fila: in mezzo, musica cinematografica scritta sulla storia (archi, piano, silenzio prima del colpo). Mai la canzone a 64 bit.
- **Con una canzone di un altro il video dura massimo 58 secondi** (YouTube blocca gli Short sopra il minuto se la riconosce): due mosse sbagliate invece di tre, o frasi piu' corte.
- Ambienti veri: vento, acqua, grilli.

## Ordine del lavoro (circa 2 ore)
`nuovo.sh` in sottofondo; idea, fonti, copione; voce e tempi; `st.js` (scene, pose, oggetti); foglio di prova di tutte le scene e dei secondi 0, 0,5, 1, 2, 3; suoni; `film.sh`; controllo; copertina.
Scene, luoghi, oggetti e colori nuovi per ogni idea: dagli esempi si prendono gli attrezzi. I due esempi (treno, lago) sono gia' usciti in tutti e due gli stili: non rifarli.

## Controllo prima di pubblicare (Gio potrebbe non vederlo prima)
Foglio di tutto il video guardato (scritte tagliate, facce coperte, oggetti davanti, scene ferme oltre 2 secondi), voce riconosciuta parola per parola nel mix, circa -14,5 LUFS, numero di fotogrammi giusto, log senza errori, ogni mossa uguale a quella della fonte. Con un errore non esce.

## Titolo, descrizione, copertina
Titolo max 60 caratteri con la mossa che spiazza. Descrizione: 2-3 righe, le mosse giuste scritte, fonti, "Animated, with an AI voice. General safety information.", massimo 5 hashtag. Copertina nello stesso stile, 3-5 parole enormi.

## Fatti
Treno fermo sui binari e auto nel lago (1/1/2027, tutti e due gli stili).

## Cosa ha funzionato
(da riempire con i numeri, stile per stile)
