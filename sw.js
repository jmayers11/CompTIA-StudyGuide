// Service worker for JIRSN CyberSec Academy — enables full offline use after the first online load.
//
// MAINTENANCE NOTE: app.html (the app) and index.html (the front page) are fetched network-first (see the fetch handler below), so page
// updates appear on the next load without any change here. Bump CACHE_VERSION only when sw.js
// itself or the list of cached library URLs changes, so old caches are cleared.
const CACHE_VERSION = 'v67';
const CACHE_NAME = `cybersec-notes-${CACHE_VERSION}`;

// The app page. Content packs (pack-*.js) are stored by the page itself once it is running (tools/packs/loader.js).
const URLS_TO_CACHE = [
  './app.html',
  './index.html'
];

// Install-app files (manifest and icons). Cached best-effort: a missing icon must never
// stop the service worker installing, or the app would lose offline support.
const OPTIONAL_URLS = [
  'https://cdnjs.cloudflare.com/ajax/libs/jszip/3.10.1/jszip.min.js',
  'https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.min.js',
  'https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.worker.min.js',
  './manifest.webmanifest',
  './legal.html',
  './front-quiz.webp',
  './front-term.webp',
  './front-camp.webp',
  './front-quiz-phone.webp',
  './front-term-phone.webp',
  './front-camp-phone.webp',
  './icons/icon.svg',
  './icons/icon-192.png',
  './icons/icon-512.png',
  './icons/icon-maskable-512.png',
  './icons/apple-touch-icon.png',
  './icons/favicon-32.png',
  './images/hero-hawk-1254.webp',
  './images/bot-hawk-128.webp',
  './assets/jirsn/headers/academy.webp',
  './assets/jirsn/headers/acronyms.webp',
  './assets/jirsn/headers/analyst.webp',
  './assets/jirsn/headers/appearance.webp',
  './assets/jirsn/headers/attacks.webp',
  './assets/jirsn/headers/binary.webp',
  './assets/jirsn/headers/campaigns.webp',
  './assets/jirsn/headers/careerprep.webp',
  './assets/jirsn/headers/climastery.webp',
  './assets/jirsn/headers/cmdquery.webp',
  './assets/jirsn/headers/cram.webp',
  './assets/jirsn/headers/dashboard.webp',
  './assets/jirsn/headers/data.webp',
  './assets/jirsn/headers/diamond.webp',
  './assets/jirsn/headers/exam.webp',
  './assets/jirsn/headers/flashcards.webp',
  './assets/jirsn/headers/home.webp',
  './assets/jirsn/headers/invest.webp',
  './assets/jirsn/headers/jobsim.webp',
  './assets/jirsn/headers/medal.webp',
  './assets/jirsn/headers/notes.webp',
  './assets/jirsn/headers/planner.webp',
  './assets/jirsn/headers/ports.webp',
  './assets/jirsn/headers/quizzes.webp',
  './assets/jirsn/headers/raven.webp',
  './assets/jirsn/headers/readiness.webp',
  './assets/jirsn/headers/recognition.webp',
  './assets/jirsn/headers/reconops.webp',
  './assets/jirsn/headers/settings.webp',
  './assets/jirsn/headers/shortcuts.webp',
  './assets/jirsn/headers/soc.webp',
  './assets/jirsn/headers/tour.webp',
  './assets/jirsn/cards/academy.webp',
  './assets/jirsn/cards/acronyms.webp',
  './assets/jirsn/cards/analyst.webp',
  './assets/jirsn/cards/appearance.webp',
  './assets/jirsn/cards/attacks.webp',
  './assets/jirsn/cards/binary.webp',
  './assets/jirsn/cards/campaigns.webp',
  './assets/jirsn/cards/careerprep.webp',
  './assets/jirsn/cards/climastery.webp',
  './assets/jirsn/cards/cmdquery.webp',
  './assets/jirsn/cards/cram.webp',
  './assets/jirsn/cards/dashboard.webp',
  './assets/jirsn/cards/data.webp',
  './assets/jirsn/cards/diamond.webp',
  './assets/jirsn/cards/exam.webp',
  './assets/jirsn/cards/flashcards.webp',
  './assets/jirsn/cards/home.webp',
  './assets/jirsn/cards/invest.webp',
  './assets/jirsn/cards/jobsim.webp',
  './assets/jirsn/cards/medal.webp',
  './assets/jirsn/cards/notes.webp',
  './assets/jirsn/cards/planner.webp',
  './assets/jirsn/cards/ports.webp',
  './assets/jirsn/cards/quizzes.webp',
  './assets/jirsn/cards/raven.webp',
  './assets/jirsn/cards/readiness.webp',
  './assets/jirsn/cards/recognition.webp',
  './assets/jirsn/cards/reconops.webp',
  './assets/jirsn/cards/settings.webp',
  './assets/jirsn/cards/shortcuts.webp',
  './assets/jirsn/cards/soc.webp',
  './assets/jirsn/cards/tour.webp',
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
      // cache:'no-cache' checks with the server, so a stale page is never stored, but a copy that was
      // just downloaded isn't downloaded a second time.
      .then((cache) => cache.addAll(URLS_TO_CACHE.map((url) => new Request(url, { cache: 'no-cache' })))
        .then(() => Promise.all(OPTIONAL_URLS.map((url) => cache.add(new Request(url, { cache: 'no-cache' })).catch(() => {})))))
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

// The app page itself is fetched network-first, so an updated page shows up on the
// very next load instead of one load later; the cached copy is used only when offline.
// Everything else (the CDN libraries) stays cache-first with a background refresh.
self.addEventListener('fetch', (event) => {
  if(event.request.method !== 'GET') return;

  const url = new URL(event.request.url);
  const isAppPage = event.request.mode === 'navigate' ||
    (url.origin === self.location.origin && (url.pathname.endsWith('/') || /\/(index|app|legal)\.html$/.test(url.pathname)));

  if(isAppPage){
    event.respondWith(
      fetch(event.request, { cache: 'no-cache' }).then((networkResponse) => {
        if(networkResponse && networkResponse.status === 200){
          const responseClone = networkResponse.clone();
          caches.open(CACHE_NAME).then((cache) => cache.put(event.request, responseClone));
        }
        return networkResponse;
      }).catch(() => caches.match(event.request).then((cached) => cached || caches.match(/\/legal\.html$/.test(url.pathname) ? './legal.html' : './app.html')))
    );
    return;
  }

  // A content pack's address changes whenever its content does, so a stored copy never needs checking.
  const isPack = url.origin === self.location.origin && /\/pack-[a-z0-9_]+\.js$/.test(url.pathname) && url.searchParams.has('v');

  event.respondWith(
    caches.match(event.request).then((cachedResponse) => {
      if(isPack && cachedResponse) return cachedResponse;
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
