importScripts('https://storage.googleapis.com/workbox-cdn/releases/7.0.0/workbox-sw.js');

if (workbox) {
    self.addEventListener('message', (event) => {
      if (event.data && event.data.type === 'SKIP_WAITING') {
        self.skipWaiting();
      }
    });

    workbox.precaching.precacheAndRoute([
    {
        "url": "icon-72.png",
        "revision": "f014da780ef7e669eebbfce8044a0248"
    },
    {
        "url": "icon-96.png",
        "revision": "a96c3b0290ab9e0c0079f476ac997952"
    },
    {
        "url": "icon-128.png",
        "revision": "11b03dcc50d915fbea548c0cae44132d"
    },
    {
        "url": "icon-144.png",
        "revision": "96361c576de22df3c94fcfbda094ddbd"
    },
    {
        "url": "icon-152.png",
        "revision": "6ac2f1e2f4c62b81bc2e9a0cb569f467"
    },
    {
        "url": "icon-192.png",
        "revision": "edfe4c88efb1580afacb3a718c5c509e"
    },
    {
        "url": "icon-384.png",
        "revision": "8359523fc6d3b0b2c24cde960c361794"
    },
    {
        "url": "icon-512.png",
        "revision": "4c2d673ed98352129c9e3bbc912244dd"
    },
    {
        "url": "favicon.ico",
        "revision": "3959c6e16ef171ed4613470565961080"
    },
    {
        "url": "eng_ur_db.js",
        "revision": "738db0244883908d92ad9973b309632a"
    },
    {
        "url": "icon.png",
        "revision": "2d5013197746fa2849a4b76e357983d3"
    },
    {
        "url": "index.html",
        "revision": "8789be4627bbd8ee768b1b07ad10bc32"
    },
    {
        "url": "localforage.js",
        "revision": "9e3e12c4542a8a61826f02454aabd0a9"
    },
    {
        "url": "lughat_synonyms.js",
        "revision": "9c500ebc320f98916f20cc7314f3584a"
    },
    {
        "url": "manifest.json",
        "revision": "a03b167c07bb233f9a09aa279b558a90"
    },
    {
        "url": "offline.html",
        "revision": "7656c61e25225c4fcc77cb000be6d527"
    }
]);

    workbox.routing.registerRoute(
        ({request}) => request.destination === 'style' || request.destination === 'script',
        new workbox.strategies.StaleWhileRevalidate({ cacheName: 'asset-cache' })
    );

    workbox.routing.registerRoute(
        ({request}) => request.destination === 'image',
        new workbox.strategies.CacheFirst({
            cacheName: 'image-cache',
            plugins: [ new workbox.expiration.ExpirationPlugin({ maxEntries: 60, maxAgeSeconds: 30 * 24 * 60 * 60 }) ],
        })
    );

    workbox.routing.setCatchHandler(async ({event}) => {
        if (event.request.destination === 'document') {
            return await caches.match('offline.html') || Response.error();
        }
        return Response.error();
    });
}