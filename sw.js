// © 2026 Mario. Todos los derechos reservados. Prohibida su copia, modificación, distribución o uso sin autorización escrita del autor.
// Mínimo para que el móvil la trate como app. Sin conexión muestra la última copia de la cáscara;
// el fichaje en sí siempre va por internet a Google (nunca se guarda un fichaje en el móvil).
const CACHE = 'fichalisto-v5';
const ARCHIVOS = ['./', './index.html', './manifest.webmanifest', './icono-192.png', './apple-touch-icon.png'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(ARCHIVOS)).then(() => self.skipWaiting()));
});

self.addEventListener('activate', e => {
  e.waitUntil(caches.keys()
    .then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});

self.addEventListener('fetch', e => {
  const url = new URL(e.request.url);
  if (e.request.method !== 'GET' || url.origin !== location.origin) return;  // Google va directo
  if (url.pathname.endsWith('/panel.html')) return;  // el panel de la empresa va siempre por la red: nunca se guarda ni sustituye a la app
  // primero la red (así los cambios llegan enseguida); sin red, la copia guardada
  e.respondWith(fetch(e.request).then(r => {
    if (r.ok) { const copia = r.clone(); caches.open(CACHE).then(c => c.put(e.request.mode === 'navigate' ? './index.html' : e.request, copia)); }
    return r;
  }).catch(() => caches.match(e.request.mode === 'navigate' ? './index.html' : e.request, {ignoreSearch: true})));
});
