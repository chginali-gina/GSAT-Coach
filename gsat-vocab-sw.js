// 學測單字卡 App 的離線快取（只管 gsat-vocab-flashcards.html 這一頁）
const CACHE = 'gsat-vocab-v1';
const CORE = ['./gsat-vocab-flashcards.html', './gsat-vocab.webmanifest',
  './gsat-vocab-icons/icon-192.png', './gsat-vocab-icons/icon-512.png', './gsat-vocab-icons/apple-touch-icon.png'];
self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(CORE)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith('gsat-vocab-') && k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  const isPage = req.mode === 'navigate' || url.pathname.endsWith('/gsat-vocab-flashcards.html');
  const isFont = url.host === 'fonts.googleapis.com' || url.host === 'fonts.gstatic.com';
  if (isPage) {
    // 有網路就拿最新版並更新快取；沒網路用快取
    e.respondWith(fetch(req).then(res => { const copy = res.clone(); caches.open(CACHE).then(c => c.put('./gsat-vocab-flashcards.html', copy)); return res; })
      .catch(() => caches.match('./gsat-vocab-flashcards.html')));
  } else if (isFont || url.pathname.includes('/gsat-vocab')) {
    e.respondWith(caches.match(req).then(hit => hit || fetch(req).then(res => { const copy = res.clone(); caches.open(CACHE).then(c => c.put(req, copy)); return res; })));
  }
});
