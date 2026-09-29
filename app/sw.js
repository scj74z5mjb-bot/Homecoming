// Homecoming v7 service worker: works offline, updates when online.
const CACHE='homecoming-v7.41';
const CORE=["./","./index.html","./guia.html","./encuesta.html","./manifest.webmanifest","./icons/icon-192.png","./icons/icon-512.png","./icons/icon-maskable-512.png","./icons/icon-180.png"];
self.addEventListener('install',e=>{e.waitUntil(caches.open(CACHE).then(c=>c.addAll(CORE)).then(()=>self.skipWaiting()));});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==CACHE).map(x=>caches.delete(x)))).then(()=>self.clients.claim()));});
self.addEventListener('fetch',e=>{
  const r=e.request;if(r.method!=='GET'||new URL(r.url).origin!==location.origin||new URL(r.url).pathname.startsWith('/api/'))return; /* v7.37 · el respaldo nunca sale de la caché (6j) */
  if(r.mode==='navigate'){const k=/\/(index\.html)?$/.test(new URL(r.url).pathname)?'./index.html':r; /* v7.38 · otra página (guía, encuesta, presupuesto) ya no se guarda encima de la app */
    e.respondWith(fetch(r).then(res=>{const copy=res.clone();caches.open(CACHE).then(c=>c.put(k,copy));return res;}).catch(()=>caches.match(k).then(h=>h||caches.match('./index.html'))));return;}
  e.respondWith(caches.match(r).then(hit=>hit||fetch(r).then(res=>{const copy=res.clone();caches.open(CACHE).then(c=>c.put(r,copy));return res;})));
});
