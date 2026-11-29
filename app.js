/* Libri Bimbi — libreria di e-book/audiolibri bilingui IT/EN.
 * Ogni libro è una cartella con libro.json + img/ (+ audio/ facoltativo).
 * Se una pagina ha un file audio lo riproduce, altrimenti legge con la voce del tablet.
 */
'use strict';

const $ = (sel) => document.querySelector(sel);

/* ---------- Impostazioni (salvate sul tablet) ---------- */
const PREDEFINITE = { voceIt: '', voceEn: '', velocita: 0.8, tono: 1.1, lingua: 'it', autoLettura: true, autoAvanti: false };
function caricaImpostazioni() {
  try { return { ...PREDEFINITE, ...JSON.parse(localStorage.getItem('impostazioni') || '{}') }; }
  catch { return { ...PREDEFINITE }; }
}
function salvaImpostazioni() {
  try { localStorage.setItem('impostazioni', JSON.stringify(imp)); } catch { /* niente */ }
}
const imp = caricaImpostazioni();

/* ---------- Stato ---------- */
let indice = null;
let libri = [];            // { percorso, dati }
let categoriaScelta = 'fiabe';
let libro = null;          // { percorso, dati }
let pagina = 0;
const cacheSvg = new Map();

/* ---------- Voci ---------- */
const FEMMINILI = ['alice', 'federica', 'paola', 'elsa', 'isabella', 'emma', 'silvia', 'chiara', 'francesca', 'giulia', 'bianca',
  'samantha', 'ava', 'karen', 'serena', 'allison', 'susan', 'zira', 'moira', 'tessa', 'fiona', 'victoria', 'kate', 'libby',
  'sonia', 'jenny', 'aria', 'female', 'woman', 'donna'];
const MASCHILI = ['luca', 'diego', 'cosimo', 'riccardo', 'giorgio', 'benigno', 'daniel', 'alex', 'fred', 'tom', 'aaron',
  'arthur', 'oliver', 'rishi', 'ryan', 'guy', 'david', 'mark', 'george', 'male', 'man', 'uomo'];

function voci(lingua) {
  return speechSynthesis.getVoices().filter(v => v.lang.toLowerCase().replace('_', '-').startsWith(lingua));
}
function punteggio(v) {
  const n = v.name.toLowerCase();
  let p = 0;
  if (FEMMINILI.some(f => n.includes(f))) p += 5;
  if (MASCHILI.some(m => new RegExp(`\\b${m}\\b`).test(n))) p -= 10;
  if (/premium|enhanced|avanzat|neural|natural|migliorat/.test(n)) p += 3;
  if (v.localService) p += 1;
  return p;
}
function scegliVoce(lingua) {
  const salvata = lingua === 'it' ? imp.voceIt : imp.voceEn;
  const elenco = voci(lingua);
  return elenco.find(v => v.name === salvata) || elenco.sort((a, b) => punteggio(b) - punteggio(a))[0] || null;
}

/* ---------- Lettura ---------- */
let gettone = 0;           // cambia a ogni nuova lettura: annulla quelle vecchie
let audioCorrente = null;

function ferma() {
  gettone++;
  try { speechSynthesis.cancel(); } catch { /* niente */ }
  if (audioCorrente) { audioCorrente.pause(); audioCorrente = null; }
  document.querySelectorAll('.parola.letta').forEach(p => p.classList.remove('letta'));
  $('#btn-leggi').classList.remove('attivo');
}

// Legge un testo con la sintesi vocale. onParola(i) riceve l'indice della parola in lettura.
function parla(testo, lingua, onParola, mio) {
  return new Promise((fatto) => {
    if (!('speechSynthesis' in window)) return fatto();
    const u = new SpeechSynthesisUtterance(testo);
    const voce = scegliVoce(lingua);
    if (voce) u.voice = voce;
    u.lang = voce ? voce.lang : (lingua === 'it' ? 'it-IT' : 'en-GB');
    u.rate = imp.velocita;
    u.pitch = imp.tono;

    // Inizio di ogni parola nel testo, per sincronizzare l'evidenziazione
    const inizi = [];
    testo.replace(/\S+/g, (_, i) => { inizi.push(i); return _; });

    // Piano B: se il tablet non manda gli eventi "boundary", stimiamo i tempi
    let eventiVeri = false, timer = null, stimata = 0;
    const parole = testo.split(/\s+/);
    const avanzaStima = () => {
      if (eventiVeri || mio !== gettone || stimata >= parole.length) return;
      onParola && onParola(stimata);
      const ms = (180 + parole[stimata].length * 75) / imp.velocita;
      stimata++;
      timer = setTimeout(avanzaStima, ms);
    };

    u.onstart = () => { timer = setTimeout(() => { if (!eventiVeri) avanzaStima(); }, 350); };
    u.onboundary = (e) => {
      if (mio !== gettone) return;
      if (e.name && e.name !== 'word') return;
      eventiVeri = true; clearTimeout(timer);
      let i = 0;
      while (i + 1 < inizi.length && inizi[i + 1] <= e.charIndex) i++;
      onParola && onParola(i);
    };
    const fine = () => { clearTimeout(timer); fatto(); };
    u.onend = fine;
    u.onerror = fine;
    speechSynthesis.speak(u);
  });
}

function suonaFile(url, mio) {
  return new Promise((fatto) => {
    const a = new Audio(url);
    audioCorrente = a;
    a.onended = a.onerror = () => fatto();
    a.play().catch(() => fatto());
    if (mio !== gettone) { a.pause(); fatto(); }
  });
}

async function leggiPagina() {
  ferma();
  const mio = gettone;
  const p = libro.dati.pagine[pagina];
  const lingue = imp.lingua === 'itEn' ? ['it', 'en'] : [imp.lingua];
  $('#btn-leggi').classList.add('attivo');

  for (const l of lingue) {
    if (mio !== gettone) return;
    const frase = document.querySelector(`.frase.${l}`);
    const spans = frase ? [...frase.querySelectorAll('.parola')] : [];
    const evidenzia = (i) => { spans.forEach((s, k) => s.classList.toggle('letta', k === i)); };

    if (p.audio && p.audio[l]) {
      spans.forEach(s => s.classList.add('letta'));         // con i file audio evidenziamo tutta la frase
      await suonaFile(libro.percorso + p.audio[l], mio);
    } else {
      await parla(p.testo[l], l, evidenzia, mio);
    }
    spans.forEach(s => s.classList.remove('letta'));
    if (mio === gettone && lingue.length > 1) await new Promise(r => setTimeout(r, 500));
  }
  if (mio !== gettone) return;
  $('#btn-leggi').classList.remove('attivo');
  if (imp.autoAvanti && pagina < libro.dati.pagine.length - 1) {
    setTimeout(() => { if (mio === gettone) vaiA(pagina + 1); }, 1200);
  }
}

/* ---------- Libreria ---------- */
async function caricaJson(url) {
  const r = await fetch(url, { cache: 'no-cache' });
  if (!r.ok) throw new Error(url);
  return r.json();
}

async function avviaLibreria() {
  indice = await caricaJson('libri/indice.json');
  libri = await Promise.all(indice.libri.map(async (l) => ({ percorso: l.percorso, dati: await caricaJson(l.percorso + 'libro.json') })));
  mostraCategorie();
  mostraScaffale();
}

function mostraCategorie() {
  const nav = $('#categorie');
  nav.innerHTML = '';
  for (const c of indice.categorie) {
    const b = document.createElement('button');
    b.className = 'categoria' + (c.id === categoriaScelta ? ' scelta' : '');
    b.style.background = c.colore;
    b.textContent = `${c.emoji} ${c.nome.it}`;
    b.onclick = () => {
      categoriaScelta = c.id;
      mostraCategorie(); mostraScaffale();
      ferma(); parla(c.nome.it, 'it', null, gettone);
    };
    nav.appendChild(b);
  }
}

function mostraScaffale() {
  const s = $('#scaffale');
  s.innerHTML = '';
  const qui = libri.filter(l => l.dati.categoria === categoriaScelta);
  if (!qui.length) {
    s.innerHTML = '<p class="vuoto">Presto nuovi libri! 🐣</p>';
    return;
  }
  for (const l of qui) {
    const card = document.createElement('button');
    card.className = 'libro';
    card.innerHTML = `<img src="${l.percorso + l.dati.copertina}" alt=""><h3>${l.dati.titolo.it}</h3>`;
    card.onclick = () => apriLibro(l);
    s.appendChild(card);
  }
}

/* ---------- Lettore ---------- */
async function caricaSvg(url) {
  if (!cacheSvg.has(url)) cacheSvg.set(url, fetch(url).then(r => r.text()));
  return cacheSvg.get(url);
}

function apriLibro(l) {
  libro = l;
  libro.dati.pagine.forEach(p => caricaSvg(l.percorso + p.img));   // precarica (e salva offline)
  $('#libreria').classList.remove('attiva');
  $('#lettore').classList.add('attiva');
  aggiornaLingue();
  vaiA(0);
}

function chiudiLibro() {
  ferma();
  $('#lettore').classList.remove('attiva');
  $('#libreria').classList.add('attiva');
}

function costruisciFrase(testo, lingua, secondaria) {
  const el = document.createElement('p');
  el.className = `frase ${lingua}` + (secondaria ? ' secondaria' : '');
  testo.split(/\s+/).forEach((w, i) => {
    if (i) el.appendChild(document.createTextNode(' '));
    const s = document.createElement('span');
    s.className = 'parola';
    s.textContent = w;
    s.onclick = (e) => {
      e.stopPropagation(); ferma();
      s.classList.add('letta');
      parla(w.replace(/[.,!?:;«»"]/g, ''), lingua, null, gettone).then(() => s.classList.remove('letta'));
    };
    el.appendChild(s);
  });
  return el;
}

async function vaiA(n) {
  ferma();
  const tot = libro.dati.pagine.length;
  pagina = Math.max(0, Math.min(tot - 1, n));
  const p = libro.dati.pagine[pagina];

  $('#illustrazione').innerHTML = await caricaSvg(libro.percorso + p.img);
  $('#illustrazione').querySelectorAll('.tap').forEach(el => {
    el.addEventListener('click', () => {
      el.classList.remove('salta'); void el.getBBox(); el.classList.add('salta');
      const l = imp.lingua === 'en' ? 'en' : 'it';
      const frase = el.dataset[l === 'it' ? 'sayIt' : 'sayEn'];
      if (frase) { ferma(); parla(frase, l, null, gettone); }
    });
  });

  const testi = $('#testi');
  testi.innerHTML = '';
  if (imp.lingua === 'itEn') {
    testi.appendChild(costruisciFrase(p.testo.it, 'it'));
    testi.appendChild(costruisciFrase(p.testo.en, 'en', true));
  } else {
    testi.appendChild(costruisciFrase(p.testo[imp.lingua], imp.lingua));
  }

  $('#numero-pagina').textContent = `${pagina + 1} / ${tot}`;
  $('#btn-indietro').disabled = pagina === 0;
  $('#btn-avanti').disabled = pagina === tot - 1;
  if (imp.autoLettura) setTimeout(leggiPagina, 400);
}

function aggiornaLingue() {
  document.querySelectorAll('.lingua').forEach(b => b.classList.toggle('scelta', b.dataset.lingua === imp.lingua));
}

/* ---------- Impostazioni ---------- */
function riempiVoci() {
  for (const [sel, lingua, chiave] of [['#voce-it', 'it', 'voceIt'], ['#voce-en', 'en', 'voceEn']]) {
    const s = $(sel);
    const scelta = scegliVoce(lingua);
    s.innerHTML = '';
    for (const v of voci(lingua).sort((a, b) => punteggio(b) - punteggio(a))) {
      const o = document.createElement('option');
      o.value = v.name; o.textContent = `${v.name} (${v.lang})`;
      if (scelta && v.name === scelta.name) o.selected = true;
      s.appendChild(o);
    }
    if (!s.options.length) s.innerHTML = '<option>Nessuna voce trovata</option>';
    s.onchange = () => { imp[chiave] = s.value; salvaImpostazioni(); };
  }
}

function apriImpostazioni() {
  riempiVoci();
  const vel = $('#velocita'), ton = $('#tono');
  vel.value = imp.velocita; ton.value = imp.tono;
  $('#velocita-val').textContent = imp.velocita;
  $('#tono-val').textContent = imp.tono;
  vel.oninput = () => { imp.velocita = +vel.value; $('#velocita-val').textContent = vel.value; salvaImpostazioni(); };
  ton.oninput = () => { imp.tono = +ton.value; $('#tono-val').textContent = ton.value; salvaImpostazioni(); };
  $('#auto-lettura').checked = imp.autoLettura;
  $('#auto-avanti').checked = imp.autoAvanti;
  $('#auto-lettura').onchange = (e) => { imp.autoLettura = e.target.checked; salvaImpostazioni(); };
  $('#auto-avanti').onchange = (e) => { imp.autoAvanti = e.target.checked; salvaImpostazioni(); };
  $('#btn-prova').onclick = async () => {
    ferma(); const g = gettone;
    await parla("C'era una volta un piccolo dinosauro verde.", 'it', null, g);
    if (g === gettone) parla('Once upon a time there was a little green dinosaur.', 'en', null, g);
  };
  $('#impostazioni').showModal();
}

/* ---------- Comandi ---------- */
$('#btn-casa').onclick = chiudiLibro;
$('#btn-indietro').onclick = () => vaiA(pagina - 1);
$('#btn-avanti').onclick = () => vaiA(pagina + 1);
$('#btn-leggi').onclick = () => ($('#btn-leggi').classList.contains('attivo') ? ferma() : leggiPagina());
$('#btn-impostazioni').onclick = apriImpostazioni;
document.querySelectorAll('.lingua').forEach(b => b.onclick = () => {
  imp.lingua = b.dataset.lingua; salvaImpostazioni(); aggiornaLingue(); vaiA(pagina);
});

// Scorrimento col dito per girare pagina
let xIniziale = null;
$('#pagina').addEventListener('touchstart', e => { xIniziale = e.touches[0].clientX; }, { passive: true });
$('#pagina').addEventListener('touchend', e => {
  if (xIniziale === null) return;
  const dx = e.changedTouches[0].clientX - xIniziale;
  xIniziale = null;
  if (Math.abs(dx) > 70) vaiA(pagina + (dx < 0 ? 1 : -1));
});

// Le voci si caricano in ritardo su alcuni browser
if ('speechSynthesis' in window) {
  speechSynthesis.getVoices();
  speechSynthesis.onvoiceschanged = () => { if ($('#impostazioni').open) riempiVoci(); };
}

// Funzionamento senza internet
if ('serviceWorker' in navigator) {
  window.addEventListener('load', () => navigator.serviceWorker.register('sw.js').catch(() => {}));
}

avviaLibreria().catch(err => {
  $('#scaffale').innerHTML = `<p class="vuoto">Non riesco a caricare i libri 😕<br><small>${err.message}</small></p>`;
});
