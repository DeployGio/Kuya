---
name: video-kuya
description: Fa uno short di Kuya (storia vera in inglese con gli omini 3D in Blender), dalla storia al video finito. Usala per ogni video o prova del canale Kuya.
---

# Short di Kuya

## Esempi da guardare prima (Motore-3D, cartella `scene/`)
| Video | Ramo | Cosa insegna |
|---|---|---|
| She Survived The Titanic (70 s) | `short-violet` | storia vera: una frase = una scena, personaggi e navi fatti apposta, telefonata finale |
| This Calm Water Can Kill You (39 s) | `short-corrente` | Kuya spiega sbagliando, granchio come spalla, vista dall'alto per far capire |
| How Many Times I'll See You Again (56 s) | `short-numeri` | emozione, un'idea visiva sola (il numero), musica che segue la storia |

I sorgenti completi, montaggio compreso, sono in `kuya/kuya-archivio.bundle` tra i file del progetto (`git clone -b short-bugie` di quel file), cartella `scene/numeri`.

## Kuya
Capelli blu a punte, felpa bianca e arancione. "I'm Kuya. I make the mistakes, so you don't have to."
Puo' essere protagonista, narratore o non comparire: nelle storie di persone vere il protagonista e' la persona vera.

## Copione
- Prima frase = il fatto piu' incredibile, detta entro 2 secondi ("Doctors said this girl would die."). Niente saluti prima.
- Frasi corte da parlato, 3-12 parole. Ogni frase deve potersi VEDERE: se non si vede, si cambia o si toglie.
- Fatto -> conseguenza -> peggio -> svolta -> finale che ripaga l'inizio. Un dettaglio vero e strano vale piu' di tre date.
- 40-70 secondi. Si capisce anche senza audio.
- Morti e tragedie con rispetto: niente battute sulle vittime.

## Come si costruisce
1. **Voce** (`vo.py`): Kokoro in locale, gratis. Misura la durata vera di ogni frase, poi si fissano i tempi in `story.py`
   (`AT` = inizio frasi, `SHOTS` = tagli, `DUR`).
2. **Scene** (`story.py` + `chars.py`, `sets.py`, `lib.py`): si parte da una cartella esistente e si riscrive la storia. Personaggi e luoghi della storia si
   fanno apposta. Inquadratura nuova ogni 1,5-3 s, sempre qualcosa che si muove, dal fotogramma 0.
3. **Prova veloce** nella sessione (`shoot.sh`): fotogrammi piccoli di ogni scena. Si correggono qui, non sul PC.
4. **Facce e audio**: `prefaces.py` disegna tutte le facce prima del render; `audio.py` fa musica ed effetti (piu' libreria `suoni/`) e crea `mix.wav`.
5. **Render sul PC**: ramo nuovo in Motore-3D con `scene/<nome>/` e un workflow come `short-corrente.yml`. Il push lo fa partire;
   il video grezzo arriva nel ramo `video-<numero>`, cartella `consegna/`.
6. **Montaggio** nella sessione (`subs.py`, `post.py`, `cover.py`, `finish.sh`): sottotitoli parola per parola, colore, effetti, copertina. Il video dal PC e'
   GREZZO: non si pubblica mai quello. mp4 e jpg finiti vanno in un ramo di Motore-3D e da li' nella scheda di `coda/`.

## Tempi del render (misurati il 29-30/12)
Circa 2,5-3,5 secondi a fotogramma, a 50 fps: "Titanic" (70 s) 3 ore e 26 minuti. Meta' del tempo e' preparare la scena, non disegnarla.
Il PC fa un lavoro alla volta e lo usa anche Storytime. Quindi: video vicini ai 45 s, un push solo quando la prova e' giusta, mai due render inutili.

## Controllo prima di uscire
- 24 fotogrammi in fila: niente corpi tagliati, oggetti dentro altri, facce coperte, scene vuote; soggetto leggibile in piccolo.
- 0 / 0,5 / 1 / 2 / 3 secondi: devono essere diversi tra loro.
- Trascrizione dell'audio finito uguale al copione. Sottotitoli giusti e dentro lo schermo.
- Ogni fatto del copione ha la sua fonte nella scheda.
- Copertina: un soggetto grande, 2-4 parole enormi, si capisce da piccola.

## Cosa ha funzionato
(da riempire con le views vere)
