// Service worker for JIRSN CyberSec Academy — enables full offline use after the first online load.
//
// MAINTENANCE NOTE: index.html is fetched network-first (see the fetch handler below), so page
// updates appear on the next load without any change here. Bump CACHE_VERSION only when sw.js
// itself or the list of cached library URLs changes, so old caches are cleared.
const CACHE_VERSION = 'v43';
const CACHE_NAME = `cybersec-notes-${CACHE_VERSION}`;

// Everything needed for the app to run fully offline: the app shell itself plus the
// two CDN libraries used only by the PDF-import feature.
const URLS_TO_CACHE = [
  './',
  './index.html',
  'https://cdnjs.cloudflare.com/ajax/libs/jszip/3.10.1/jszip.min.js',
  'https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.min.js',
  'https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.worker.min.js'
];

// Install-app files (manifest and icons). Cached best-effort: a missing icon must never
// stop the service worker installing, or the app would lose offline support.
const OPTIONAL_URLS = [
  './manifest.webmanifest',
  './icons/icon.svg',
  './icons/icon-192.png',
  './icons/icon-512.png',
  './icons/icon-maskable-512.png',
  './icons/apple-touch-icon.png',
  './icons/favicon-32.png',
  './images/hero-hawk-1254.webp',
  './images/bot-hawk-128.webp',
  './images/campaigns/black-feather/banner.webp',
  './images/campaigns/black-feather/immersion/black_feather_symbol.webp',
  './images/campaigns/black-feather/immersion/corporate_office.webp',
  './images/campaigns/black-feather/immersion/enterprise_datacenter.webp',
  './images/campaigns/black-feather/immersion/executive_briefing_room.webp',
  './images/campaigns/black-feather/immersion/final_incident_report.webp',
  './images/campaigns/black-feather/immersion/global_threat_map.webp',
  './images/campaigns/black-feather/immersion/lateral_movement.webp',
  './images/campaigns/black-feather/immersion/operations_badges.webp',
  './images/campaigns/black-feather/immersion/rivershore_headquarters.webp',
  './images/campaigns/black-feather/immersion/rivershore_hq_night.webp',
  './images/campaigns/black-feather/immersion/soc_operations_center.webp',
  './images/campaigns/black-feather/immersion/talon_operations_avatar.webp',
  './images/campaigns/black-feather/immersion/threat_actor.webp',
  './images/campaigns/black-feather/soc.webp',
  './images/campaigns/black-feather/infrastructure.webp',
  './images/campaigns/black-feather/intelligence.webp',
  './images/campaigns/black-feather/briefing.webp',
  './images/bot-hawk-256.webp',
  './images/hero-hawk-720.webp',
  './images/boot-hawk.webp',
  './images/bg-server-1376.webp',
  './images/bg-server-900.webp'
];

self.addEventListener('install', (event) => {
  event.waitUntil(
    caches.open(CACHE_NAME)
      // cache:'reload' bypasses the browser's HTTP cache, so a new service worker never
      // pre-caches a stale copy of index.html left over from the previous deploy.
      .then((cache) => cache.addAll(URLS_TO_CACHE.map((url) => new Request(url, { cache: 'reload' })))
        .then(() => Promise.all(OPTIONAL_URLS.map((url) => cache.add(new Request(url, { cache: 'reload' })).catch(() => {})))))
      .then(() => self.skipWaiting())
  );
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys().then((cacheNames) => {
      return Promise.all(
        cacheNames
          .filter((name) => name !== CACHE_NAME)
          .map((name) => caches.delete(name))
      );
    }).then(() => self.clients.claim())
  );
});

// The app page itself is fetched network-first, so an updated index.html shows up on the
// very next load instead of one load later; the cached copy is used only when offline.
// Everything else (the CDN libraries) stays cache-first with a background refresh.
self.addEventListener('fetch', (event) => {
  if(event.request.method !== 'GET') return;

  const url = new URL(event.request.url);
  const isAppPage = event.request.mode === 'navigate' ||
    (url.origin === self.location.origin && (url.pathname.endsWith('/') || url.pathname.endsWith('/index.html')));

  if(isAppPage){
    event.respondWith(
      fetch(event.request, { cache: 'no-cache' }).then((networkResponse) => {
        if(networkResponse && networkResponse.status === 200){
          const responseClone = networkResponse.clone();
          caches.open(CACHE_NAME).then((cache) => cache.put(event.request, responseClone));
        }
        return networkResponse;
      }).catch(() => caches.match(event.request).then((cached) => cached || caches.match('./index.html')))
    );
    return;
  }

  event.respondWith(
    caches.match(event.request).then((cachedResponse) => {
      const networkFetch = fetch(event.request).then((networkResponse) => {
        if(networkResponse && networkResponse.status === 200){
          const responseClone = networkResponse.clone();
          caches.open(CACHE_NAME).then((cache) => cache.put(event.request, responseClone));
        }
        return networkResponse;
      }).catch(() => cachedResponse);

      return cachedResponse || networkFetch;
    })
  );
});
