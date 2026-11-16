// D · service worker y sin conexión, contra una COPIA de app/ servida en 127.0.0.1:8604 (srv.py). El servidor se apaga de verdad (kill por PID):
// context.setOffline no corta al service worker.
const { chromium } = require('playwright'); const { spawn } = require('child_process'); const fs = require('fs'); const path = require('path');
const D = __dirname, U = 'http://127.0.0.1:8604/';
let srv = null;
const modo = m => fs.writeFileSync(path.join(D, 'modo.txt'), m); const version = v => fs.writeFileSync(path.join(D, 'version.txt'), v);
const sleep = ms => new Promise(r => setTimeout(r, ms));
async function prender() { if (srv) return; srv = spawn('python3', [path.join(D, 'srv.py')], { stdio: 'ignore' }); fs.appendFileSync(path.join(D, 'srv.pid'), srv.pid + '\n');
  for (let i = 0; i < 50; i++) { try { await fetch(U + 'manifest.webmanifest'); return; } catch (e) { await sleep(100); } } throw new Error('el servidor no prendió'); }
async function apagar() { if (!srv) return; const p = srv.pid; process.kill(p, 'SIGTERM'); srv = null; for (let i = 0; i < 50; i++) { try { await fetch(U); await sleep(100); } catch (e) { return; } } }
const CACHE_INFO = async () => { const ks = await caches.keys(); const o = {};
  for (const k of ks) { const c = await caches.open(k); const r = await c.match('./index.html'); let t = r ? await r.text() : '';
    o[k] = { n: (await c.keys()).length, index: r ? { largo: t.length, v2: t.includes('d-version'), cierra: /<\/html>\s*$/.test(t), portal: t.includes('Wi-Fi gratis'), status: r.status } : null, api: (await c.keys()).filter(q => q.url.includes('/api/')).length }; }
  return o; };
const PAG = () => ({ app: typeof render === 'function' && !!document.querySelector('#view') && document.querySelector('#view').innerText.length > 10, v2: !!document.querySelector('meta[name=d-version]'), titulo: document.title.slice(0, 40), texto: (document.body ? document.body.innerText : '').slice(0, 60).replace(/\s+/g, ' '), ctl: !!navigator.serviceWorker.controller });
(async () => {
  modo('normal'); version('v1'); await prender();
  const br = await chromium.launch(); const ctx = await br.newContext({ viewport: { width: 440, height: 956 }, serviceWorkers: 'allow', locale: 'es-CR', timezoneId: 'America/Costa_Rica' });
  const pg = await ctx.newPage(); const errores = []; pg.on('pageerror', e => errores.push(String(e.message).slice(0, 160)));
  const R = []; const anota = async (paso, extra) => { let p = null, c = null; try { p = await pg.evaluate(PAG); c = await pg.evaluate(CACHE_INFO); } catch (e) { p = { error: e.message.slice(0, 120) }; }
    const r = Object.assign({ paso, pag: p, cache: c }, extra || {}); R.push(r); console.log('\n## ' + paso + '\n' + JSON.stringify(p) + '\n' + JSON.stringify(c) + (extra ? '\n' + JSON.stringify(extra) : '')); return r; };
  const recargar = async (ms) => { const t0 = Date.now(); let ok = true; try { await pg.reload({ waitUntil: 'load', timeout: 20000 }); } catch (e) { ok = e.message.slice(0, 80); } await sleep(ms || 1500); return { ms: Date.now() - t0, ok }; };
  // 1 · primera visita
  await pg.goto(U); await pg.waitForFunction(() => navigator.serviceWorker.controller || false, null, { timeout: 30000 }).catch(() => {});
  await pg.evaluate(() => navigator.serviceWorker.ready); await sleep(2500);
  await pg.evaluate(() => { loadDemo('base'); S.toured = true; save(true); }); // datos para ver que no se pierden
  await anota('1 primera visita (v1)');
  // 2 · sin servidor
  await apagar(); let t = await recargar(2500); await anota('2 servidor apagado, recargar', t);
  // 3 · versión nueva (v2, CACHE distinto)
  version('v2'); await prender(); t = await recargar(4000); await anota('3a servidor con v2, 1.ª recarga', t);
  await sleep(4000); await anota('3b 4 s después (¿se recargó solo con controllerchange?)');
  t = await recargar(3000); await anota('3c 2.ª recarga', t);
  await apagar(); t = await recargar(2500); await anota('3d v2 sin servidor', t); await prender();
  const datos = await pg.evaluate(() => ({ deudas: S.debts.length, pagos: S.payments.length })); console.log('datos tras actualizar', JSON.stringify(datos));
  // 4..8 · respuestas malas con la v2 buena en la caché
  for (const m of ['500', '404', 'corta', 'cortaconexion', 'portal']) {
    modo('normal'); await recargar(2500);
    modo(m); t = await recargar(4500); await anota('4 modo ' + m + ': recargar con servidor', t);
    await apagar(); t = await recargar(3500); await anota('4 modo ' + m + ': después, sin servidor', t);
    await prender(); modo('normal');
  }
  // 9 · /api/ nunca sale de la caché
  modo('normal'); await recargar(2000);
  const api1 = await pg.evaluate(async () => { const a = await (await fetch('/api/cal/x')).json(); const b = await (await fetch('/api/cal/x')).json(); return [a.n, b.n]; });
  await apagar(); const api2 = await pg.evaluate(async () => { try { const r = await fetch('/api/cal/x'); return 'respondió ' + r.status + ' ' + (await r.text()).slice(0, 60); } catch (e) { return 'falló (bien): ' + e.message; } });
  await anota('9 /api/', { conServidor: api1, sinServidor: api2 });
  fs.writeFileSync(path.join(D, 'sw.json'), JSON.stringify({ R, errores }, null, 1)); console.log('\nerrores de página', errores.length, errores.slice(0, 5));
  await br.close(); await apagar(); })().catch(async e => { console.error(e); await apagar(); process.exit(1); });
