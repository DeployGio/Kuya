---
name: video-carta
description: Fa uno short di Kuya nello stile approvato l'1/1/2027, mondo di carta in 3D sulla vita e sull'eta', voce calda inglese e musica scritta sulla storia. Usala quando il turno del giorno e' carta (uno dei tre stili, vedi docs/claude-qui.md).
---

# Short di carta (stile di Kuya dall'1/1/2027)

Gio 1/1/2027: "mi piace... secondo me dobbiamo fare video cosi'". Modello: "The last time your mother picked you up" (69 s).
Il kit e l'esempio stanno in Motore-3D, `kuya/carta/` (leggi `LEGGIMI.md`). Tutto nel cloud: il PC non serve e non si tocca.

## L'idea
- Qualcosa di strano e vero sulla vita, che chi guarda riconosce in se stesso, e che si VEDE mettendo a confronto due eta' ("at eight you run everywhere, at thirty you run for the bus").
- Scrivi 20 idee e tienine UNA: si capisce in una frase, fa dire "e' vero, e' successo anche a me", ha una immagine che stringe lo stomaco. Mai un tema gia' fatto.
- Cerca il tema con `python3 .claude/skills/video-kuya/concorrenti.py --storia "parole"`: serve sapere cosa va e con che views. Si prende la leva, mai testo, disegni o titolo di altri.
- Alternare l'emozione: nostalgia, sorpresa, tenerezza, sorriso. Due video dello stesso giorno non devono sembrare lo stesso video: tema, colori, luoghi, musica e finale diversi.
- Niente videogiochi, niente libro che si apre.

## Il copione
- Prima frase = il fatto che colpisce, gia' in scena al secondo 0. Niente presentazioni, niente "did you know".
- 15-20 frasi corte, "you" al presente, 55-75 secondi. Pause vere prima delle frasi importanti.
- 2-4 quadri, ognuno con un salto di eta' (cartellino con l'eta'). L'ultimo ribalta: qualcosa si puo' ancora fare. Mai lasciare solo tristezza.
- L'ultima immagine torna alla prima (li' la mamma solleva il bambino, alla fine tocca a te).
- **Numeri e fatti**: ognuno con una fonte seria letta davvero, messa in `fonti` e nella descrizione. Se lo studio non si trova la frase si toglie (esempio scartato: "95% never sprint again after 30"). Le esperienze comuni si dicono come esperienze, non come statistiche.

## Voce, musica, suoni (Gio: "effetti sottili ma fatti apposta", "la musica perfetta")
- Voce: Kokoro `bm_lewis`, en-gb, velocita' 0,78-0,90 (piu' lenta sulle frasi che pesano). Sempre la stessa: e' la voce del canale.
- Musica NUOVA per ogni storia, scritta sulle scene: stesso tema di poche note che torna cambiato, si svuota nel momento piu' triste, si apre nel finale. Bassa e ferma sotto la voce (-11,5 dB), mai su e giu'. Non riusare melodia e strumenti dell'ultimo video.
- Effetti piccoli e di carta: fogli che girano, cartellini, passi, spago, neve. Uno per azione che si vede, mai sopra una parola.

## Immagine
- Carta ritagliata con ombre vere, camera che si muove sempre piano e con profondita' (vicino, personaggio, lontano). Il foglio che passa davanti fa da cambio scena.
- Ogni quadro con colori e stagione suoi. Personaggi grandi, facce leggibili dal telefono.
- Ogni frase ha un'azione che si capisce anche senza audio.
- Scene nuove disegnate per la storia: dall'esempio si prendono gli attrezzi, non le scene.

## Ordine del lavoro (circa 2 ore)
1. `nuovo.sh` in sottofondo; idea, ricerca, fatti, copione. 2. Voce e tempi. 3. Scene, fogli di prova di tutte le scene, correzioni. 4. Primi 3 secondi: fotogrammi a 0, 0,5, 1, 2 e 3 s, piccoli e senza audio. 5. Render in sottofondo (circa 18 minuti) e intanto musica, effetti, copertina. 6. Montaggio e controllo.

## Controllo prima di pubblicare (Gio potrebbe non vederlo prima)
- Foglio di tutto il video guardato: facce coperte, mani davanti al viso, piedi sotto le scritte, cartelli nascosti, scene ferme piu' di 2 secondi.
- Voce riconosciuta parola per parola nel mix finale (faster-whisper). Volume circa -14,5 LUFS. Numero di fotogrammi giusto, 1080x1920. Nessun errore nei log del render.
- Se c'e' un errore non esce.

## Titolo, descrizione, copertina
- Titolo max 60 caratteri, la frase che colpisce, senza punto esclamativo. Descrizione: 2-3 righe, fonti, "Animated, with an AI voice. Original music.", 5 hashtag al massimo.
- Copertina: la scena che stringe lo stomaco, in grande, 4-6 parole enormi.

## Fatti
- 1/1/2027 "The last time your mother picked you up": ultima volta in braccio, correre, suoni acuti, amici.

## Cosa ha funzionato
(da riempire con i numeri: views, chi resta, quanto si guarda)
