// Homecoming v7 service worker: works offline, updates when online.
const CACHE='homecoming-v7.81.1';
const CORE=["./guia.html","./encuesta.html","./manifest.webmanifest","./icons/icon-192-v2.png","./icons/icon-512-v2.png","./icons/icon-maskable-512-v2.png","./icons/icon-180-v2.png"];
/* v7.51 · R9-05 · la app (5,3 MB) solo se vuelve a guardar en la caché si cambió: con el mismo ETag (o misma fecha y mismo tamaño) que la copia guardada no se escribe otra vez en cada apertura */
const mismaCopia=(h,res)=>{if(!h)return false;const g=n=>[h.headers.get(n),res.headers.get(n)];const [a,b]=g('etag');if(a&&b)return a===b;const [c,d]=g('last-modified'),[e,f]=g('content-length');return !!(c&&d&&e&&f&&c===d&&e===f);};
/* v7.42 · la app se baja una sola vez por versión y se guarda como ./index.html, que es la llave que usa la navegación (art-05) */
self.addEventListener('install',e=>{e.waitUntil(caches.open(CACHE).then(c=>fetch('./').then(res=>{if(!res.ok)throw new Error('index '+res.status);return c.put('./index.html',res);}).then(()=>c.addAll(CORE))).then(()=>self.skipWaiting()));});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==CACHE).map(x=>caches.delete(x)))).then(()=>self.clients.claim()));});
self.addEventListener('fetch',e=>{
  const r=e.request;if(r.method!=='GET'||new URL(r.url).origin!==location.origin||new URL(r.url).pathname.startsWith('/api/'))return; /* v7.37 · el respaldo nunca sale de la caché (6j) */
  if(r.mode==='navigate'){const k=/\/(index\.html)?$/.test(new URL(r.url).pathname)?'./index.html':r; /* v7.38 · otra página (guía, encuesta, presupuesto) ya no se guarda encima de la app */
    /* v7.42 · una respuesta de error nunca se guarda encima de la app, y con un error del servidor se usa la copia buena (art-04) */
    const red=fetch(r).then(res=>{if(res.type==='opaqueredirect')return res; /* v7.43 · una redirección la sigue el navegador (antes la app podía quedar congelada en un dominio viejo) */if(!res.ok)return caches.match(k).then(h=>h||res);const copy=res.clone();e.waitUntil(caches.open(CACHE).then(c=>c.match(k).then(h=>{if(mismaCopia(h,res)){if(copy.body)copy.body.cancel().catch(()=>{});return;}return c.put(k,copy);})));return res;}).catch(()=>caches.match(k).then(h=>h||caches.match('./index.html')));
    /* v7.51 · R9-02 · con señal mala (conecta pero no baja) la copia guardada sale a los 3 s en vez de esperar a la red; la red sigue por detrás y guarda lo nuevo para la próxima vez. Sin copia guardada se espera a la red como antes */
    e.waitUntil(red);let tm;const copia=new Promise(ok=>{tm=setTimeout(()=>caches.match(k).then(h=>ok(h||red)),3000);});
    e.respondWith(Promise.race([red,copia]).then(res=>{clearTimeout(tm);return res;}));return;}
  e.respondWith(caches.match(r).then(hit=>hit||fetch(r).then(res=>{if(res.ok){const copy=res.clone();e.waitUntil(caches.open(CACHE).then(c=>c.put(r,copy)));}return res;})));
});
