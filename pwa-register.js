import { Workbox } from 'https://storage.googleapis.com/workbox-cdn/releases/7.0.0/workbox-window.prod.mjs';

function registerSW(swUrl) {
  if (!('serviceWorker' in navigator)) return;
  const hadController = Boolean(navigator.serviceWorker.controller);
  const wb = new Workbox(swUrl);
  wb.addEventListener('waiting', () => {
    wb.messageSW({ type: 'SKIP_WAITING' });
  });
  wb.addEventListener('controlling', () => {
    if (hadController) {
      window.location.reload();
    }
  });
  wb.register().catch(() => {});
}

if (location.protocol === 'http:' || location.protocol === 'https:') {
  fetch('./version.json?t=' + Date.now())
    .then(r => r.json())
    .then(data => registerSW('./sw.js?v=' + data.version))
    .catch(() => registerSW('./sw.js'));
}
