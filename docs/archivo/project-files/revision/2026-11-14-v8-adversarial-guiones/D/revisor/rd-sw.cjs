// Revisor D · D2 (goteo con copia guardada) y D7 (200 ajeno pisa la copia) con servidor propio rd-srv.py en 127.0.0.1:8751
const { chromium } = require('playwright'); const fs = require('fs'); const MODO = __dirname + '/rd-modo.txt'; const U = 'http://127.0.0.1:8751/';
const modo = m => fs.writeFileSync(MODO, m);
(async () => { modo('normal'); const br = await chromium.launch(); const ctx = await br.newContext({ viewport: { width: 440, height: 956 }, locale: 'es-CR' }); const pg = await ctx.newPage();
  const usable = () => pg.evaluate(() => typeof render === 'function' && !!document.querySelector('#view') && document.querySelector('#view').innerText.length > 20).catch(() => false);
  const estado = () => pg.evaluate(() => ({ titulo: document.title, app: typeof render === 'function', v2: !!document.querySelector('meta[name=rd-version]'), texto: document.body ? document.body.innerText.slice(0, 50) : '', ctl: !!navigator.serviceWorker.controller })).catch(e => ({ err: String(e.message).slice(0, 80) }));
  const cache = () => pg.evaluate(async () => { const out = {}; for (const k of await caches.keys()) { const c = await caches.open(k); const r = await c.match('./index.html'); const t = r ? await r.text() : ''; out[k] = { largo: t.length, v2: t.includes('rd-version'), portal: t.includes('Wi-Fi gratis') }; } return out; });
  await pg.goto(U); await pg.waitForFunction(() => typeof render === 'function', null, { timeout: 60000 });
  await pg.waitForFunction(() => navigator.serviceWorker.ready.then(() => true), null, { timeout: 60000 }); await pg.reload(); await pg.waitForFunction(() => !!navigator.serviceWorker.controller && typeof render === 'function', null, { timeout: 60000 });
  await pg.evaluate(() => { loadDemo('base'); S.toured = true; save(true); });
  console.log('1 instalada', JSON.stringify(await estado()), JSON.stringify(await cache()));
  // D2
  modo('goteo'); const t0 = Date.now(); pg.reload({ waitUntil: 'commit', timeout: 120000 }).catch(() => {}); let ok = -1; const marcas = [];
  for (let s = 1; s <= 60; s++) { await new Promise(r => setTimeout(r, 1000)); const u = await usable(); if ([3, 5, 10, 20].includes(s)) marcas.push(s + ' s: ' + (u ? 'se puede usar' : 'en blanco')); if (u) { ok = Math.round((Date.now() - t0) / 1000); break; } }
  console.log('2 goteo (copia buena guardada, index nuevo a ~400 KB/s): la app se puede usar a los', ok, 's |', marcas.join(' · '), '|', JSON.stringify(await estado()));
  await pg.waitForTimeout(1500); console.log('  caché después del goteo', JSON.stringify(await cache()));
  // D7
  modo('portal'); await pg.reload().catch(() => {}); await pg.waitForTimeout(1500); console.log('3 portal en línea', JSON.stringify(await estado())); await pg.waitForTimeout(1000); console.log('  caché', JSON.stringify(await cache()));
  modo('caido'); await pg.reload().catch(e => console.log('  reload', String(e.message).slice(0, 80))); await pg.waitForTimeout(3500); console.log('4 sin red después del portal', JSON.stringify(await estado()));
  const datos = await pg.evaluate(() => { try { const k = Object.keys(localStorage).find(k => /homecoming/i.test(k) && !/\./.test(k.replace(/^[^.]*/, ''))); return Object.keys(localStorage).length; } catch (e) { return -1; } }); console.log('  claves en localStorage', datos);
  modo('normal'); await br.close(); })();
