/* Bord'O — service worker minimal (coquille hors-ligne) */
const CACHE = "bordo-v4";
const SHELL = ["./index.html", "./manifest.json"];

self.addEventListener("install", e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(SHELL)).catch(()=>{}));
  self.skipWaiting();
});

self.addEventListener("activate", e => {
  e.waitUntil(
    caches.keys().then(keys => Promise.all(keys.filter(k => k !== CACHE).map(k => caches.delete(k))))
  );
  self.clients.claim();
});

self.addEventListener("fetch", e => {
  const url = e.request.url;
  // On ne met en cache que la coquille ; les données restent fraîches (réseau d'abord).
  if (SHELL.some(s => url.endsWith(s.replace("./", "")))) {
    e.respondWith(caches.match(e.request).then(r => r || fetch(e.request)));
  }
});
