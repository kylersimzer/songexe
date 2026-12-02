// songexe's service worker: keeps the app itself on this machine, so the installed app opens even when
// the little local server isn't running. It asks the server first (so a reload always gets the newest
// version) and only falls back to the saved copy when the server doesn't answer.
const CACHE = 'songexe-v43'; // v43: long names in the sidebar shorten so their buttons stay clickable; the sidebar can be dragged wider
const SHELL = ['./', './index.html', './manifest.webmanifest', './icons/icon-192.png', './icons/icon-512.png', './icons/icon-maskable-512.png',
  './icons/favicon.svg', './icons/songexe.ico', './icons/apple-touch-icon.png', './models/adtof-frame-rnn.bin'];

self.addEventListener('install', (e) => {
  e.waitUntil(caches.open(CACHE).then((c) => c.addAll(SHELL)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', (e) => {
  e.waitUntil(caches.keys().then((keys) => Promise.all(keys.filter((k) => k !== CACHE).map((k) => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener('fetch', (e) => {
  const url = new URL(e.request.url);
  if (e.request.method !== 'GET' || url.origin !== location.origin) return;
  const shell = SHELL.some((p) => url.pathname.endsWith(p.replace('./', '/')) || (p === './' && url.pathname.endsWith('/')));
  if (!shell) return; // songs and everything else go straight to the network
  e.respondWith(caches.open(CACHE).then(async (c) => {
    try {
      const r = await fetch(e.request, { cache: 'no-store' });
      if (r.ok) { c.put(e.request, r.clone()); return r; }
    } catch (_) { /* the server isn't running: use the saved copy */ }
    return (await c.match(e.request, { ignoreSearch: true })) || new Response('songexe is offline and not cached yet.', { status: 503 });
  }));
});
