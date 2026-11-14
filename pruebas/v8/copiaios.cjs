// spec 6v8.21 (pruebas adversariales de la v8, H5; Wil, tarjeta C2 «Cuando ya toca copia»): en iPhone con Safari sin instalar,
// si ya toca hacer copia sale «Guardar copia» primero; los demás días, «Ponela en tu inicio». Escrita a partir del guion del
// revisor F (rf-wil1.cjs). Sirve app/ por http (como el teléfono), reloj fijo, 390 × 844, día y noche.
// Casos: iPhone con la copia vencida (40 días) → copia; iPhone con la copia al día (10 días) → instalar; iPhone con la copia
// vencida y «Ahora no» en la copia hace 8 días → instalar; con «Ahora no» hace 3 días → ninguna (la espera de 7 días de siempre);
// escritorio con la copia vencida → copia (como antes); 75 días seguidos sin tocar nada en iPhone: la copia sale al menos
// una vez y la de instalar sale los otros días. MUTANTE=1 apaga la capa (window.__v8CopiaIOS=false): tiene que fallar.
// Uso (desde pruebas/): node v8/copiaios.cjs
'use strict';
const { chromium } = require('playwright'); const http = require('http'), fs = require('fs'), path = require('path');
const APP = path.resolve(__dirname, '../../app');
const UA = 'Mozilla/5.0 (iPhone; CPU iPhone OS 18_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.5 Mobile/15E148 Safari/604.1';
const TIPO = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.png': 'image/png', '.webp': 'image/webp', '.webmanifest': 'application/manifest+json', '.json': 'application/json' };
const srv = http.createServer((q, s) => { let r = decodeURIComponent(q.url.split('?')[0]); if (r.endsWith('/')) r += 'index.html'; const f = path.join(APP, r);
  if (!f.startsWith(APP) || !fs.existsSync(f) || !fs.statSync(f).isFile()) { s.writeHead(404); return s.end(); }
  s.writeHead(200, { 'Content-Type': TIPO[path.extname(f)] || 'application/octet-stream', 'Cache-Control': 'no-store' }); fs.createReadStream(f).pipe(s); });
const DIA = n => new Date(Date.parse('2026-11-14T10:00:00-06:00') + n * 864e5);
(async () => {
  await new Promise(ok => srv.listen(0, '127.0.0.1', ok)); const U = `http://127.0.0.1:${srv.address().port}/`;
  const b = await chromium.launch({ executablePath: process.env.CHROME || undefined });
  let bien = 0, total = 0; const fallas = [];
  const ver = (n, ok, dato) => { total++; if (ok) bien++; else fallas.push(n); console.log((ok ? '✓ ' : '✗ ') + n + ' · ' + JSON.stringify(dato)); };
  async function estado(th, ua, dia, prep) {
    const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: 'block', userAgent: ua, reducedMotion: 'reduce' });
    const p = await ctx.newPage(); const err = []; p.on('pageerror', e => err.push(e.message));
    if (process.env.MUTANTE === '1') await p.addInitScript(() => { Object.defineProperty(window, '__v8CopiaIOS', { get: () => false, set: () => {}, configurable: true }); });
    await p.clock.setFixedTime(DIA(dia)); await p.goto(U); await p.waitForFunction(() => typeof loadDemo === 'function' && document.querySelector('#view'));
    await p.evaluate(([th, pr]) => { loadDemo('base'); delete S.demo; delete S.demoSig; S.toured = true; S.nameAsked = true; S.planDone = true; S.theme = th;
      S.bkAt = pr.bkAt; S.nudge = Object.assign({ k36: pr.k36 }, pr.nudge || {}); save(true); }, [th, prep]);
    await p.reload(); await p.waitForFunction(() => typeof nudgeCard === 'function' && document.querySelector('#view')); await p.waitForTimeout(300);
    const r = await p.evaluate(() => ({ card: nudgeCard(), bkDue: bkDue(), inst: !!document.querySelector('#instCard'), bk: !!document.querySelector('#bkCard') }));
    r.err = err.length; await ctx.close(); return r;
  }
  const iso = n => DIA(n).toISOString().slice(0, 10);
  for (const th of ['light', 'dark']) {
    const D = 40, k36 = iso(D - 23);
    let r = await estado(th, UA, D, { bkAt: iso(0), k36 });
    ver(`${th} · iPhone, copia vencida: sale «Guardar copia»`, r.card === 'bk' && r.bk && !r.inst && !r.err, r);
    r = await estado(th, UA, D, { bkAt: iso(D - 10), k36 });
    ver(`${th} · iPhone, copia al día: sale «Ponela en tu inicio»`, r.card === 'inst' && r.inst && !r.bk && !r.err, r);
    r = await estado(th, UA, D, { bkAt: iso(0), k36, nudge: { bk: iso(D - 8) } });
    ver(`${th} · iPhone, «Ahora no» en la copia hace 8 días: sale «Ponela en tu inicio»`, r.card === 'inst' && r.inst && !r.bk && !r.err, r);
    r = await estado(th, UA, D, { bkAt: iso(0), k36, nudge: { bk: iso(D - 3) } });
    ver(`${th} · iPhone, «Ahora no» hace 3 días: no sale ninguna (la espera de 7 días, como antes)`, r.card === null && !r.inst && !r.bk && !r.err, r);
    r = await estado(th, undefined, D, { bkAt: iso(0), k36 });
    ver(`${th} · escritorio, copia vencida: sale la copia (como antes)`, r.card === 'bk' && r.bk && !r.err, r);
  }
  // 75 días seguidos sin tocar nada (iPhone, de día): la copia sale y la de instalar también
  const vistos = { bk: 0, inst: 0, otra: 0 };
  // el aviso del día 1 (k36) se da por visto el 1 de cada mes, y se miran los días 8 en adelante (antes, la espera de 7 días)
  for (let d = 1; d <= 75; d += 2) { const f = iso(d); if (+f.slice(8) < 8) continue;
    const r = await estado('light', UA, d, { bkAt: iso(0), k36: f.slice(0, 8) + '01' }); vistos[r.card === 'bk' ? 'bk' : r.card === 'inst' ? 'inst' : 'otra']++;
    if ((r.card === 'bk') !== r.bk || (r.card === 'inst') !== r.inst) vistos.pantallaDistinta = (vistos.pantallaDistinta || 0) + 1; }
  ver('75 días en iPhone sin tocar nada: «Guardar copia» sale y «Ponela en tu inicio» también, y la pantalla muestra la misma', vistos.bk > 0 && vistos.inst > 0 && !vistos.pantallaDistinta, vistos);
  await b.close(); srv.close();
  console.log(`\n${bien} de ${total}${process.env.MUTANTE ? ' (MUTANTE=1)' : ''} · «Guardar copia» sale en iPhone sin instalar cuando ya toca (spec 6v8.21)`);
  process.exit(fallas.length ? 1 : 0);
})();
