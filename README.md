# libri-bimbi

Libreria di e-book e audiolibri per bambini, in italiano e inglese. È una web app installabile (PWA) che funziona anche senza internet.

## Come si aggiunge un libro
1. Crea una cartella `libri/<categoria>/<nome-libro>/` con dentro:
   - `libro.json`: titolo, categoria, pagine (immagine + testo IT/EN + audio facoltativo)
   - `img/`: illustrazioni (SVG; gli elementi con `class="tap"` e `data-say-it`/`data-say-en` si possono toccare)
   - `audio/` (facoltativa): file MP3 per pagina e lingua
2. Aggiungi il percorso del libro in `libri/indice.json`.

## Audio
Se in `libro.json` il campo `audio.it` o `audio.en` di una pagina contiene un file (es. `"audio/p02-it.mp3"`), l'app riproduce quel file.
Se vale `null`, legge il testo con la voce del tablet (impostazioni ⚙️: voce, velocità, tono).

## Categorie
Fiabe · Numeri · Lettere · Ogni giorno · Inglese (modificabili in `libri/indice.json`).

## Illustrazioni
Le illustrazioni SVG si rigenerano con gli script in `strumenti/`:
`python3 strumenti/genera_libro.py libri/fiabe/dinosauri-01/img icons`
(personaggi in `personaggi.py`, sfondi animati in `scene.py`).
