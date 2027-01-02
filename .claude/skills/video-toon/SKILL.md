---
name: video-toon
description: Fa uno short di Kuya nello stile unico dall'1/1/2027, cartone 3D con luci da cinema, su una persona vera che fa una cosa che sembra folle e si scopre geniale. Usala per OGNI video di Kuya, automatico o chiesto da Gio.
---

# Il video di Kuya (stile unico dall'1/1/2027)

Gio 1/1/2027, dopo la prova della sedia: "da oggi in poi facciamo solo video cosi'". Carta, ombre e videogioco non si fanno piu'.
"Mi piace perche' dici prima: questo signore deve... c'e' subito qualcosa che fa mantenere l'attenzione, perche' dici se si muove esplode, e poi spieghi la storia. Se li fai sempre tutti cosi' e poi con una bella regia, i disegni fatti cosi' bene..."
**Base dal 2/1/2027 (Gio sulla prova del medico: "mi piace", "resta a quel livello come minimo, pero' non ti limitare"): grafica `cine.js`.** Superare RicksClips, prendere rischi, stile nostro e non una copia.
Kit ed esempi: Motore-3D `kuya/toon/` (leggi `LEGGIMI.md`; da seguire: `esempio-pisa`, `esempio-mucca`). Tutto nel cloud, niente PC di Gio, zero spesa.

## Regole di Gio
- **Solo fatti veri.** Ogni fatto da una fonte seria letta davvero, i fatti centrali da due. Leggende e numeri dubbi si tolgono o si cambia storia.
- **Personaggi e luoghi NUOVI in ogni storia.** Resta uguale solo lo stile dei disegni. L'omino coi baffi e' la foto del canale, non il protagonista fisso.
- **Inizio:** la cosa assurda nella prima frase, il pericolo nella seconda ("If he falls asleep, this whole hill blows up"), gia' mostrato. La spiegazione viene dopo.
- **Fluido, 60 fotogrammi al secondo** (Gio 1/1 23:40: il video "sembra un po' a scatti"). `film.sh` e' gia' a 60; le pose usano il tempo diretto, mai arrotondato.
- **Meno tagli rapidi, piu' dettagli** in quello che si vede, con qualche disegno 2D leggero sopra i luoghi (frecce, cerchi, raggi: `doodles` in `esempio-taxi/det.js`).
- **Il video finisce come inizia** (Gio: "mi piace tantissimo"): l'ultimo fotogramma si attacca al primo. Ma la storia e' chiusa: mai finire con una frase tronca (sul fulmine sembrava tagliato).
- **Profondita' nei piccoli dettagli** (Gio 2/1/2027): qualcosa di sfocato davanti, soggetto a fuoco, sfondo lontano; raggi, polvere, bordi illuminati, ore del giorno diverse.
- **Effetti sonori che si sentono e musica con una melodia** adatta alla storia (Gio 2/1/2027), voce sempre chiara.
- Una cosa sola. Una seconda entra solo se spiega la prima; se no no.
- **Passaggi fatti coi movimenti di camera** (Gio 2/1/2027 01:13, al posto delle transizioni disegnate): la camera entra in una finestra, in un occhio, in un buco, scende sottoterra, si gira di lato, si allontana, e si e' gia' nella scena dopo. Taglio secco solo sui colpi.
- **Si deve capire al primo ascolto** (Gio 2/1/2027, sul taxi: "lo conosco l'inglese e non lo capisco proprio"): UN protagonista, UNA domanda, ogni frase legata alla prima con so/but/then, parole da bambino, niente nomi, sigle e date nella voce, pochi luoghi.
- **Prima l'assurdo, poi il perche'** (Gio 2/1/2027): si apre col momento incredibile ("Lightning hit this man seven times. And he survived every time."), poi la domanda ("So, why him?"), che si chiude solo alla fine.
- **Personaggi interi, appoggiati bene, con peso:** niente busti incollati, oggetti tenuti davvero in mano, molle e rimbalzi. Vedi le Lezioni nel `LEGGIMI.md`.
- **Le prove chieste da Gio si mandano prima a lui** e escono solo col suo si'. Il video automatico del giorno esce da solo.
- **Uno al giorno, senza fretta** (Gio 2/1/2027): il tempo in piu' va nella cura, non in altri video. Disegni curati, bella regia, mondi larghi e pieni di dettagli, storie che crescono.

## La storia
20 idee, una sola. Deve passare tre prove: si capisce in una frase; si vede in una sola immagine senza audio; chi guarda pensa "ma perche'?". Una PERSONA (o un gruppo piccolo) che fa una cosa che sembra stupida, e funziona.
`python3 .claude/skills/video-kuya/concorrenti.py --storia "parole"`: se il tema e' gia' coperto da decine di short, si cambia. Mai testo, disegni o titoli di altri. Variare epoca, luogo ed emozione rispetto agli ultimi 4 video.

Banca idee (da verificare prima di usarle): pompiere che accende un fuoco davanti a se', Mann Gulch 1949 (Wagner Dodge); donna pagata per sparare piselli alle finestre, Londra; palazzi di Chicago sollevati con la gente dentro; esercito di carri gonfiabili, 1944.

## Il copione (60-70 secondi)
Da prendere a modello: `esempio-pisa/copione.json`, `esempio-mucca/copione.json`.
1. La cosa assurda, gia' in corso ("This tower is falling. And to save it, this man is digging a hole under it.").
2. La domanda che si fa chi guarda ("So, why does it work?").
3. Il problema spiegato con una cosa di casa (il budino, il tavolino che balla).
4. Chi ci ha provato prima e ha peggiorato le cose: comico e veloce.
5. L'idea al contrario, mostrata mentre la voce la dice; il rischio.
6. Funziona, con UN numero che si vede.
7. Un'ultima domanda o sorpresa, poi la frase che chiude e riporta alla prima immagine.
Frasi corte, parole da bambino, so/but/then. Battute nei disegni. Morti veri: una frase sobria.

## Regia
Un'inquadratura ogni 2,5-4 s (piu' corta solo nei colpi di scena), ognuna agganciata a una parola e con due cose che succedono dentro. Camera SEMPRE in movimento. Alternare dettaglio estremo, primo piano, figura intera, panorama; almeno 5 luoghi, almeno 2 larghi. Quello che dice la voce si vede nello stesso istante. Un fuori programma comico ogni 8-10 secondi.
Effetti su ogni gesto, musica scritta sulla storia (cambia quando cambia la scena, tace prima dei colpi).

## Ordine del lavoro (tutto il giorno: primo montaggio intero presto, poi si rifanno solo i pezzi da migliorare)
`nuovo.sh`; idee, fonti, copione; voce e tempi; luoghi e personaggi nuovi (`luoghi.js`, `toon.js`); inquadrature (`s.js`); foglio di tutte le inquadrature e dei secondi 0, 0,5, 1, 2, 3, corretto finche' e' pulito; `film.sh` in sottofondo (circa 45 minuti per un minuto di video); intanto musica, effetti e copertina; controllo; pubblicazione.

## Controllo (Gio potrebbe non vederlo prima: e' tuo)
`foglio.jpg` guardato tutto (facce coperte, scritte tagliate, oggetti davanti, scene ferme, personaggi tagliati o sospesi) e `mom.sh` sui gesti e sulle transizioni, `sentito.txt` uguale al copione, fotogrammi giusti, circa -14,5 LUFS, fatti uguali alle fonti. Con un errore non esce.

## Titolo, descrizione, copertina
Titolo max 60 caratteri, la cosa assurda ("He Was Paid to Sit on a Chair With One Leg"). Descrizione: due righe di aggancio, la storia vera in breve, "Animated, with an AI voice. Original music.", fonti, massimo 5 hashtag. Copertina (`foto -1`): il personaggio nel momento peggiore, 4-6 parole enormi.

## Fatti
- La sedia con una gamba sola (Nobel, Ardeer), 1/1/2027.
- La nave travestita da isola (Abraham Crijnssen, 1942), 1/1/2027: mondo piu' largo, 35 inquadrature, 74 secondi.
- Gli occhi dipinti sul sedere delle mucche (Botswana, 2015-2018), 2/1/2027.
- La Torre di Pisa salvata scavandoci sotto (John Burland, 1999-2001), 2/1/2027.
- Medico che beve i batteri (Barry Marshall, 1984): prova di 20 secondi approvata, video intero da fare.

## Cosa ha funzionato
Letti il 2/1/2027 alle 9:20 (i video vecchi, altri stili, facevano 800-1.400 views):
- Sedia con una gamba sola (1/1 23:04): circa 1.100 views in 10 ore, 830 gia' nelle prime 2. Si e' fermata presto.
- Nave travestita da isola (1/1 23:34): circa 1.100 views e 28 mi piace in 10 ore.
Lo stile toon da solo non basta: stesse views di prima. Da confrontare con i primi due a grafica cinema (mucca, Torre di Pisa, 2/1).
