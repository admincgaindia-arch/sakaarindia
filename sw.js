// SAKAAR service worker: offline-friendly, always-fresh pages
const C = 'sakaar-v2';
const CORE = ['/', '/hi/', '/assets/style.css', '/assets/sakaar-emblem.webp', '/assets/sakaar-emblem-sm.webp', '/assets/monuments-gold.svg', '/assets/monuments-faint.svg'];
self.addEventListener('install', e => { e.waitUntil(caches.open(C).then(c => c.addAll(CORE)).then(() => self.skipWaiting())); });
self.addEventListener('activate', e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== C).map(k => caches.delete(k)))).then(() => self.clients.claim())); });
self.addEventListener('fetch', e => {
  const u = new URL(e.request.url);
  if (e.request.method !== 'GET' || u.origin !== location.origin) return;
  if (u.pathname.startsWith('/data/')) return; // live data always from network
  if (e.request.mode === 'navigate' || u.pathname.endsWith('.html') || u.pathname.endsWith('.css')) {
    e.respondWith(fetch(e.request).then(r => { const cp = r.clone(); caches.open(C).then(c => c.put(e.request, cp)); return r; }).catch(() => caches.match(e.request).then(r => r || caches.match('/'))));
    return;
  }
  e.respondWith(caches.match(e.request).then(r => r || fetch(e.request).then(n => { if (n.ok) { const cp = n.clone(); caches.open(C).then(c => c.put(e.request, cp)); } return n; })));
});
