// spec 6v8.16 (P1 de la revisión de velocidad y PWA, 14 nov): después de publicar una versión nueva,
// con señal mala la app no queda en blanco. El service worker corre la red contra la copia guardada
// con un reloj de 3 s; la red gana solo si la app bajó ENTERA en ese tiempo, no con los encabezados.
//
// Usa el app/sw.js de verdad y un index de prueba de 1,5 MB con la marca de la versión AL FINAL
// (como la app: nada se ve hasta que baja todo). Un servidor local contesta los encabezados al
// momento y después manda el cuerpo como se le diga: normal, lento, colgado o cortado a la mitad.
//
// Casos (cada uno con navegador y puerto nuevos):
//  c1 colgado: versión nueva B publicada, encabezados y 64 KB, y se cuelga → sale la copia A antes de 5 s
//  c2 lento: B a 150 KB/s (unos 10 s) → sale A antes de 5 s; al terminar de bajar, la copia guardada es B
//  c3 cortado: B se corta a la mitad → sale A (antes la página quedaba rota)
//  c4 control, red normal: B baja en menos de 3 s → sale B
//  c5 control, error 500: sale A (como antes)
//  c6 control, sin copia guardada y lento: se espera a la red y sale B
// MUTANTE=1 sirve el sw.js de antes (HEAD~ de este arreglo, guardado abajo): c1, c2 y c3 tienen que fallar.
// Uso: cd pruebas && NODE_PATH=$(npm root -g) node v8/swlento.cjs   (CHROME= ruta de Chromium)
'use strict';
const http = require('http'), fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const APP = path.resolve(__dirname, '../../app');
let SW = fs.readFileSync(path.join(APP, 'sw.js'), 'utf8');
if (process.env.MUTANTE === '1') {
  // el sw.js de antes: la carrera la gana la red apenas llegan los encabezados
  const antes = SW.replace(/\n *\/\* v8 · spec 6v8\.16[^\n]*\n *const entera=[^\n]*\n/, '\n').replace('Promise.race([entera,copia])', 'Promise.race([red,copia])');
  if (antes === SW || /entera/.test(antes)) { console.error('MUTANTE: no se pudo quitar el arreglo'); process.exit(2); }
  SW = antes;
}
const RELLENO = 1.5e6;
const pagina = v => Buffer.from('<!doctype html><html><head><meta charset="utf-8"><title>T</title></head><body>\n<!--' + 'x'.repeat(RELLENO) + '-->\n' +
  `<div id="ver">${v}</div><script>navigator.serviceWorker&&navigator.serviceWorker.register('sw.js');</script></body></html>`);
const St = { ver: 'A', modo: 'normal' };
const dormir = ms => new Promise(r => setTimeout(r, ms));
function servidor() {
  const srv = http.createServer(async (q, s) => {
    const ruta = q.url.split('?')[0];
    if (ruta === '/' || ruta === '/index.html') {
      if (St.modo === 'e500') { s.writeHead(500, { 'Content-Type': 'text/plain', 'Cache-Control': 'no-store' }); return s.end('error'); }
      const c = pagina(St.ver);
      s.writeHead(200, { 'Content-Type': 'text/html; charset=utf-8', 'Content-Length': c.length, 'Cache-Control': 'no-store', 'ETag': '"' + St.ver + '"' });
      if (St.modo === 'normal') return s.end(c);
      if (St.modo === 'colgado') { s.write(c.subarray(0, 65536)); return; }   // nunca termina
      if (St.modo === 'cortado') { s.write(c.subarray(0, c.length >> 1)); await dormir(500); return s.destroy(); }
      if (St.modo === 'lento') { // 150 KB/s
        for (let i = 0; i < c.length; i += 15000) { if (s.destroyed) return; s.write(c.subarray(i, i + 15000)); await dormir(100); }
        return s.end();
      }
    }
    if (ruta === '/sw.js') { s.writeHead(200, { 'Content-Type': 'text/javascript', 'Cache-Control': 'no-store' }); return s.end(SW); }
    const f = path.join(APP, decodeURIComponent(ruta));
    if (!f.startsWith(APP) || !fs.existsSync(f) || !fs.statSync(f).isFile()) { s.writeHead(404); return s.end(); }
    s.writeHead(200, { 'Cache-Control': 'no-store' }); fs.createReadStream(f).pipe(s);
  });
  return new Promise(ok => srv.listen(0, '127.0.0.1', () => ok(srv)));
}
const COPIA = `caches.keys().then(async ks=>{for(const k of ks){const r=await (await caches.open(k)).match('./index.html');if(r){const t=await r.text();const m=t.match(/<div id="ver">([^<]*)</);return m&&m[1];}}return null;})`;
const chrome = process.env.CHROME || undefined;
let bien = 0, total = 0; const fallas = [];
function ver(nombre, ok, dato) { total++; if (ok) bien++; else fallas.push(nombre + ' · ' + JSON.stringify(dato)); console.log((ok ? '✓ ' : '✗ ') + nombre + ' · ' + JSON.stringify(dato)); }
async function caso(nombre, fn) {
  const srv = await servidor(); St.ver = 'A'; St.modo = 'normal';
  const U = `http://127.0.0.1:${srv.address().port}/`;
  const b = await chromium.launch({ executablePath: chrome });
  const ctx = await b.newContext(); const p = await ctx.newPage();
  try {
    await p.goto(U); await p.waitForFunction('navigator.serviceWorker.ready.then(()=>true)', null, { timeout: 30000 });
    await p.waitForFunction(COPIA + '.then(v=>v==="A")', null, { timeout: 30000, polling: 200 });
    await p.reload(); await p.waitForFunction('!!navigator.serviceWorker.controller', null, { timeout: 15000 });
    await fn(p, U);
  } catch (e) { ver(nombre + ' (error)', false, String(e).slice(0, 200)); }
  await b.close(); srv.closeAllConnections && srv.closeAllConnections(); srv.close();
}
// recarga y mide cuándo aparece la marca y cuál es
async function recargar(p, tope) {
  const t0 = Date.now(); p.reload({ waitUntil: 'commit', timeout: tope + 5000 }).catch(() => {});
  await dormir(100);
  try {
    await p.waitForFunction(() => { const v = document.getElementById('ver'); return v && v.textContent; }, null, { timeout: tope, polling: 50 });
    return { ms: Date.now() - t0, ver: await p.evaluate(() => document.getElementById('ver').textContent) };
  } catch (e) { return { ms: null, ver: null }; }
}
(async () => {
  await caso('c1 colgado', async p => {
    St.ver = 'B'; St.modo = 'colgado'; const r = await recargar(p, 8000);
    ver('c1 colgado: sale la copia A antes de 5 s', r.ver === 'A' && r.ms < 5000, r);
  });
  await caso('c2 lento', async p => {
    St.ver = 'B'; St.modo = 'lento'; const r = await recargar(p, 8000);
    ver('c2 lento: sale la copia A antes de 5 s', r.ver === 'A' && r.ms < 5000, r);
    let g = null; for (let i = 0; i < 40 && g !== 'B'; i++) { await dormir(500); g = await p.evaluate(COPIA).catch(() => null); }
    ver('c2 lento: al terminar de bajar, la copia guardada es B', g === 'B', { copia: g });
  });
  await caso('c3 cortado', async p => {
    St.ver = 'B'; St.modo = 'cortado'; const r = await recargar(p, 8000);
    ver('c3 cortado a la mitad: sale la copia A', r.ver === 'A', r);
    const g = await p.evaluate(COPIA).catch(() => null);
    ver('c3 cortado: la copia guardada sigue siendo A', g === 'A', { copia: g });
  });
  await caso('c4 normal', async p => {
    St.ver = 'B'; St.modo = 'normal'; const r = await recargar(p, 8000);
    ver('c4 control, red normal: sale B antes de 3 s', r.ver === 'B' && r.ms < 3000, r);
  });
  await caso('c5 e500', async p => {
    St.ver = 'B'; St.modo = 'e500'; const r = await recargar(p, 8000);
    ver('c5 control, error 500: sale la copia A', r.ver === 'A', r);
  });
  await caso('c6 sin copia', async p => {
    await p.evaluate('caches.keys().then(ks=>Promise.all(ks.map(k=>caches.delete(k))))');
    St.ver = 'B'; St.modo = 'lento'; const r = await recargar(p, 20000);
    ver('c6 control, sin copia y lento: espera a la red y sale B', r.ver === 'B', r);
  });
  console.log(`\n${bien} de ${total}${process.env.MUTANTE ? ' (MUTANTE=' + process.env.MUTANTE + ')' : ''} · service worker con señal mala después de publicar (spec 6v8.16)`);
  process.exit(fallas.length ? 1 : 0);
})();
