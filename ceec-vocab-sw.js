// 大考單字卡 App 的離線快取（只管 ceec-vocab-flashcards.html 這一頁與它的資料）
const CACHE = 'ceec-vocab-v1';
const CORE = ['./ceec-vocab-flashcards.html', './ceec-vocab-data.json', './ceec-vocab.webmanifest',
  './ceec-vocab-icons/icon-192.png', './ceec-vocab-icons/icon-512.png', './ceec-vocab-icons/apple-touch-icon.png'];
self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(CORE)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith('ceec-vocab-') && k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  const fresh = req.mode === 'navigate' || /ceec-vocab-(flashcards\.html|data\.json)$/.test(url.pathname);
  const isFont = url.host === 'fonts.googleapis.com' || url.host === 'fonts.gstatic.com';
  if (fresh) {
    // 有網路就拿最新版並更新快取；沒網路用快取
    const key = url.origin + url.pathname;
    e.respondWith(fetch(req).then(res => { const copy = res.clone(); caches.open(CACHE).then(c => c.put(key, copy)); return res; })
      .catch(() => caches.match(key, { ignoreSearch: true })));
  } else if (isFont || url.pathname.includes('/ceec-vocab')) {
    e.respondWith(caches.match(req).then(hit => hit || fetch(req).then(res => { const copy = res.clone(); caches.open(CACHE).then(c => c.put(req, copy)); return res; })));
  }
});
