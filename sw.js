/* Maktabatullah Lughat — Production Offline-First Service Worker */
const APP_VERSION = '1798194298';
const CACHE_NAME = 'pwa-cache-' + APP_VERSION;
const FONT_CACHE = 'pwa-fonts-v1';
const DATA_CACHE = 'pwa-data-v1';
const OFFLINE_URL = './offline.html';

const PRECACHE_URLS = [
  "./",
  "./index.html",
  "./manifest.json",
  "./offline.html",
  "./pwa-register.js",
  "./drive_pages_map.js",
  "./localforage.js",
  "./lughat_synonyms.js",
  "./eng_ur_db.js",
  "./fatawa.js",
  "./fatawa_eng.js",
  "./jquery.min.js",
  "./vid.html",
  "./lang/manifest.json",
  "./favicon.ico",
  "./apple-touch-icon.png",
  "./icon.png",
  "./icon-72.png",
  "./icon-96.png",
  "./icon-128.png",
  "./icon-144.png",
  "./icon-152.png",
  "./icon-192.png",
  "./icon-384.png",
  "./icon-512.png",
  "./icon-maskable-192.png",
  "./icon-maskable-512.png"
];

self.addEventListener('install', (event) => {
  event.waitUntil((async () => {
    const cache = await caches.open(CACHE_NAME);
    await Promise.all(PRECACHE_URLS.map(async (url) => {
      try {
        const request = new Request(url, { cache: 'reload' });
        const response = await fetch(request);
        if (response && (response.ok || response.type === 'opaque')) {
          await cache.put(new Request(url), response);
        }
      } catch (error) {
        console.warn('[SW] Could not precache:', url, error);
      }
    }));
    await self.skipWaiting();
  })());
});

self.addEventListener('activate', (event) => {
  event.waitUntil((async () => {
    const keys = await caches.keys();
    await Promise.all(keys
      .filter((key) => key.startsWith('pwa-cache-') && key !== CACHE_NAME)
      .map((key) => caches.delete(key)));
    await self.clients.claim();
  })());
});

self.addEventListener('message', (event) => {
  if (event.data && event.data.type === 'SKIP_WAITING') {
    self.skipWaiting();
  }
});

async function offlineFallback() {
  const cache = await caches.open(CACHE_NAME);
  return (await cache.match(OFFLINE_URL)) || Response.error();
}

async function matchAppShell(cache, request) {
  const direct = await cache.match(request, { ignoreSearch: true });
  if (direct) return direct;
  const indexRel = await cache.match('./index.html', { ignoreSearch: true });
  if (indexRel) return indexRel;
  try {
    const scopeIndex = new URL('index.html', self.registration.scope).toString();
    const indexAbs = await cache.match(scopeIndex, { ignoreSearch: true });
    if (indexAbs) return indexAbs;
  } catch (e) {}
  return null;
}

self.addEventListener('fetch', (event) => {
  const request = event.request;
  if (request.method !== 'GET') return;

  const url = new URL(request.url);

  // 1. Offline Cache-First for Google Fonts (CSS + WOFF2)
  if (url.hostname === 'fonts.googleapis.com' || url.hostname === 'fonts.gstatic.com') {
    event.respondWith((async () => {
      const cache = await caches.open(FONT_CACHE);
      const cached = await cache.match(request);
      if (cached) return cached;
      try {
        const response = await fetch(request);
        if (response && (response.ok || response.type === 'opaque')) {
          cache.put(request, response.clone());
        }
        return response;
      } catch (e) {
        return new Response('', { status: 200 });
      }
    })());
    return;
  }

  if (url.origin !== self.location.origin) return;
  if (url.pathname.endsWith('/sw.js')) return;

  // 2. Large Dictionary Database (data.AM): Network-First with persistent DATA_CACHE fallback
  if (url.pathname.toLowerCase().endsWith('/data.am')) {
    event.respondWith((async () => {
      const cache = await caches.open(DATA_CACHE);
      try {
        const response = await fetch(request);
        if (response && response.ok) {
          cache.put(request, response.clone()).catch(() => {});
        }
        return response;
      } catch (e) {
        const cached = await cache.match(request, { ignoreSearch: true });
        if (cached) return cached;
        return Response.error();
      }
    })());
    return;
  }

  // 3. Page Navigation: Network-First when online, instant cached index.html when offline
  if (request.mode === 'navigate') {
    event.respondWith((async () => {
      const cache = await caches.open(CACHE_NAME);
      const shell = await matchAppShell(cache, request);
      const refresh = fetch(request).then((response) => {
        if (response && response.ok) {
          cache.put('./index.html', response.clone());
        }
        return response;
      }).catch(() => null);
      if (shell) return shell;
      const response = await refresh;
      return (response && response.ok) ? response : (await offlineFallback());
    })());
    return;
  }

  // 4. Static App Assets: Stale-While-Revalidate (instant offline load + silent background update)
  event.respondWith((async () => {
    const cache = await caches.open(CACHE_NAME);
    const cached = await cache.match(request, { ignoreSearch: true });
    if (cached) {
      fetch(request).then((response) => {
        if (response && response.ok) cache.put(request, response.clone());
      }).catch(() => {});
      return cached;
    }
    try {
      const response = await fetch(request);
      if (response && response.ok) cache.put(request, response.clone());
      return response;
    } catch (error) {
      return (await cache.match(OFFLINE_URL)) || Response.error();
    }
  })());
});
