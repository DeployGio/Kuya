---
name: video-toon
description: Fa uno short di Kuya nello stile unico dall'1/1/2027, cartone 3D coi contorni neri, su una persona vera che fa una cosa che sembra folle e si scopre geniale. Usala per OGNI video di Kuya, automatico o chiesto da Gio.
---

# Il video di Kuya (stile unico dall'1/1/2027)

Gio 1/1/2027, dopo la prova della sedia: "da oggi in poi facciamo solo video cosi'". Carta, ombre e videogioco non si fanno piu'.
"Mi piace perche' dici prima: questo signore deve... c'e' subito qualcosa che fa mantenere l'attenzione, perche' dici se si muove esplode, e poi spieghi la storia. Se li fai sempre tutti cosi' e poi con una bella regia, i disegni fatti cosi' bene..."
Kit ed esempio: Motore-3D `kuya/toon/` (leggi `LEGGIMI.md`; modello da seguire: `esempio-fulmine`). Tutto nel cloud, niente PC di Gio, zero spesa.

## Regole di Gio
- **Solo fatti veri.** Ogni fatto da una fonte seria letta davvero, i fatti centrali da due. Leggende e numeri dubbi si tolgono o si cambia storia.
- **Personaggi e luoghi NUOVI in ogni storia.** Resta uguale solo lo stile dei disegni. L'omino coi baffi e' la foto del canale, non il protagonista fisso.
- **Inizio:** la cosa assurda nella prima frase, il pericolo nella seconda ("If he falls asleep, this whole hill blows up"), gia' mostrato. La spiegazione viene dopo.
- **Fluido, 60 fotogrammi al secondo** (Gio 1/1 23:40: il video "sembra un po' a scatti"). `film.sh` e' gia' a 60; le pose usano il tempo diretto, mai arrotondato.
- **Meno tagli rapidi, piu' dettagli** in quello che si vede, con qualche disegno 2D leggero sopra i luoghi (frecce, cerchi, raggi: `doodles` in `esempio-taxi/det.js`).
- **Il video finisce come inizia** (Gio: "mi piace tantissimo"): sempre, l'ultimo fotogramma si attacca al primo.
- **Due cose in una** (Gio 2/1/2027): un secondo fatto vero che SPIEGA il primo (lo sgabello coi piedi di vetro dentro la storia del fulmine). Se non lo spiega, una cosa sola.
- **Passaggi fatti coi movimenti di camera** (Gio 2/1/2027 01:13, al posto delle transizioni disegnate): la camera entra in una finestra, in un occhio, in un buco, scende sottoterra, si gira di lato, si allontana, e si e' gia' nella scena dopo. Codice: `esempio-fulmine/s.js` (`thru out r l u d`). Taglio secco solo sui colpi.
- **Si deve capire al primo ascolto** (Gio 2/1/2027, sul taxi: "lo conosco l'inglese e non lo capisco proprio"): UN protagonista, UNA domanda, ogni frase legata alla prima con so/but/then, parole da bambino, niente nomi, sigle e date nella voce, pochi luoghi.
- **Prima l'assurdo, poi il perche'** (Gio 2/1/2027): si apre col momento incredibile ("Lightning hit this man seven times. And he survived every time."), poi la domanda ("So, why him?"), che si chiude solo alla fine.
- **Personaggi interi, appoggiati bene, con peso:** niente busti incollati, oggetti tenuti davvero in mano, molle e rimbalzi. Vedi le Lezioni nel `LEGGIMI.md`.
- **Le prove chieste da Gio si mandano prima a lui** e escono solo col suo si'. I due video automatici del giorno escono da soli.
- Due al giorno, fatti bene. Disegni curati, bella regia, mondi larghi e pieni di dettagli, storie che crescono.

## La storia
20 idee, una sola. Deve passare tre prove: si capisce in una frase; si vede in una sola immagine senza audio; chi guarda pensa "ma perche'?". Una PERSONA (o un gruppo piccolo) che fa una cosa che sembra stupida, e funziona.
`python3 .claude/skills/video-kuya/concorrenti.py --storia "parole"`: se il tema e' gia' coperto da decine di short, si cambia. Mai testo, disegni o titoli di altri. Variare epoca, luogo ed emozione rispetto agli ultimi 4 video.

Banca idee (da verificare prima di usarle): pompiere che accende un fuoco davanti a se', Mann Gulch 1949 (Wagner Dodge); donna pagata per sparare piselli alle finestre, Londra; palazzi di Chicago sollevati con la gente dentro; esercito di carri gonfiabili, 1944.

## Il copione (45-65 secondi; con due cose fino a 85)
Ogni frase porta alla successiva ("But what's in the box?"), con pause vere prima delle rivelazioni.
1. Cosa assurda + pericolo (0-6 s), e il disastro si vede subito, poi riavvolto.
2. Dettagli concreti, un numero, il problema che cresce.
3. Il momento in cui va male, e la cosa assurda salva tutto.
4. Qualcuno dice quello che pensa chi guarda ("Get this man a proper chair!") con la sua voce; la risposta spiega il trucco.
5. Dove e quando: luogo e anno a schermo. Un fatto umano che pesa.
6. Due regole o dettagli strani e veri, veloci.
7. L'ultima crescita: la volta che non basta, e cosa si fa.
8. Ultima frase che ribalta la prima; ultima inquadratura uguale alla prima.
Frasi corte, parole semplici, battute nei disegni (cartelli, animali, oggetti) piu' che nella voce. Morti veri: una frase sobria, mai battute sopra.

## Regia
Un'inquadratura ogni 2,5-4 s (piu' corta solo nei colpi di scena), ognuna agganciata a una parola e con due cose che succedono dentro. Camera SEMPRE in movimento. Alternare dettaglio estremo, primo piano, figura intera, panorama; almeno 5 luoghi, almeno 2 larghi. Quello che dice la voce si vede nello stesso istante. Un fuori programma comico ogni 8-10 secondi.
Effetti su ogni gesto, musica scritta sulla storia (cambia quando cambia la scena, tace prima dei colpi).

## Ordine del lavoro (circa 2-3 ore)
`nuovo.sh`; idee, fonti, copione; voce e tempi; luoghi e personaggi nuovi (`extra.js`, `toon.js`); inquadrature (`s.js`); foglio di tutte le inquadrature e dei secondi 0, 0,5, 1, 2, 3, corretto finche' e' pulito; `film.sh` in sottofondo (circa 15 minuti per un minuto di video); intanto musica, effetti e copertina; controllo; pubblicazione.

## Controllo (Gio potrebbe non vederlo prima: e' tuo)
`foglio.jpg` guardato tutto (facce coperte, scritte tagliate, oggetti davanti, scene ferme, personaggi tagliati o sospesi) e `mom.sh` sui gesti e sulle transizioni, `sentito.txt` uguale al copione, fotogrammi giusti, circa -14,5 LUFS, fatti uguali alle fonti. Con un errore non esce.

## Titolo, descrizione, copertina
Titolo max 60 caratteri, la cosa assurda ("He Was Paid to Sit on a Chair With One Leg"). Descrizione: due righe di aggancio, la storia vera in breve, "Animated, with an AI voice. Original music.", fonti, massimo 5 hashtag. Copertina (`foto -1`): il personaggio nel momento peggiore, 4-6 parole enormi.

## Fatti
- La sedia con una gamba sola (Nobel, Ardeer), 1/1/2027.
- La nave travestita da isola (Abraham Crijnssen, 1942), 1/1/2027: mondo piu' largo, 35 inquadrature, 74 secondi.

## Cosa ha funzionato
(da riempire con i numeri)
