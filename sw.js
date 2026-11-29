// Service worker: salva tutto quello che viene aperto, così i libri funzionano anche senza internet.
// Strategia "stale-while-revalidate": risponde subito dalla cache e intanto scarica l'eventuale versione nuova.
const CACHE = 'libri-bimbi-v3';
const BASE = ['./', 'index.html', 'style.css', 'app.js', 'manifest.json', 'libri/indice.json',
  'icons/icona.svg', 'icons/icona-192.png', 'icons/apple-touch-icon.png'];

self.addEventListener('install', (e) => {
  e.waitUntil(caches.open(CACHE).then((c) => c.addAll(BASE)).then(() => self.skipWaiting()));
});

self.addEventListener('activate', (e) => {
  e.waitUntil(caches.keys()
    .then((k) => Promise.all(k.filter((n) => n !== CACHE).map((n) => caches.delete(n))))
    .then(() => self.clients.claim()));
});

self.addEventListener('fetch', (e) => {
  if (e.request.method !== 'GET' || !e.request.url.startsWith(self.location.origin)) return;
  e.respondWith(caches.open(CACHE).then(async (cache) => {
    const inCache = await cache.match(e.request, { ignoreSearch: true });
    const rete = fetch(e.request).then((r) => {
      if (r.ok && r.status === 200) cache.put(e.request, r.clone());
      return r;
    }).catch(() => inCache);
    return inCache || rete;
  }));
});
