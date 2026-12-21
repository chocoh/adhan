// Réseau d'abord, copie locale si hors connexion.
const CACHE = "adhan-18";
const FICHIERS = ["./", "index.html", "style.css", "calc.js", "adhkar.js", "app.js", "manifest.webmanifest", "icon-192.png", "icon-512.png", "sons/adhan-1.mp3", "sons/adhan-2.mp3"];
self.addEventListener("install", e => e.waitUntil(caches.open(CACHE).then(c => c.addAll(FICHIERS)).then(() => self.skipWaiting())));
self.addEventListener("activate", e => e.waitUntil(caches.keys().then(l => Promise.all(l.filter(k => k.startsWith("adhan-") && k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim())));
self.addEventListener("fetch", e => {
  if (e.request.method !== "GET" || new URL(e.request.url).origin !== location.origin) return;
  // no-cache : toujours vérifier auprès du serveur, jamais l'ancienne copie du navigateur.
  e.respondWith(fetch(e.request.url, { cache: "no-cache" }).then(r => {
    if (r.ok) { const copie = r.clone(); e.waitUntil(caches.open(CACHE).then(c => c.put(e.request, copie))); }
    return r;
  }).catch(async () => (await caches.match(e.request, { ignoreSearch: true })) || Response.error()));
});
self.addEventListener("notificationclick", e => {
  e.notification.close();
  e.waitUntil(self.clients.matchAll({ type: "window" }).then(l => (l[0] ? l[0].focus() : self.clients.openWindow("./"))));
});
