// D · D6: red que conecta pero baja lento (index.html de 13 MB a ~400 KB/s, como una versión nueva o la caché HTTP borrada, con señal floja).
// ¿Cuándo se puede usar la app, si ya hay una copia buena guardada por el service worker? Y con la red que se cae a la mitad.
const { chromium } = require('playwright'); const { spawn } = require('child_process'); const fs = require('fs'); const path = require('path');
const D = __dirname, U = 'http://127.0.0.1:8604/'; let srv = null; const sleep = ms => new Promise(r => setTimeout(r, ms));
const modo = m => fs.writeFileSync(path.join(D, 'modo.txt'), m); fs.writeFileSync(path.join(D, 'version.txt'), 'v1');
async function prender() { srv = spawn('python3', [path.join(D, 'srv.py')], { stdio: 'ignore' }); fs.appendFileSync(path.join(D, 'srv.pid'), srv.pid + '\n'); for (let i = 0; i < 50; i++) { try { await fetch(U + 'manifest.webmanifest'); return; } catch (e) { await sleep(100); } } }
async function apagar() { if (srv) { process.kill(srv.pid, 'SIGTERM'); srv = null; await sleep(500); } }
(async () => { modo('normal'); await prender();
  const br = await chromium.launch(); const ctx = await br.newContext({ viewport: { width: 440, height: 956 }, serviceWorkers: 'allow' }); const pg = await ctx.newPage();
  await pg.goto(U); await pg.waitForFunction(() => navigator.serviceWorker.controller, null, { timeout: 30000 }).catch(() => {}); await sleep(3000);
  await pg.evaluate(() => { loadDemo('base'); S.toured = true; save(true); });
  const usable = () => pg.evaluate(() => typeof render === 'function' && !!document.querySelector('#view') && document.querySelector('#view').innerText.length > 20).catch(() => false);
  for (const m of ['normal', 'goteo']) {
    modo(m); const t0 = Date.now(); pg.reload({ timeout: 120000 }).catch(() => {}); let lista = null; const marcas = [];
    while (Date.now() - t0 < 60000) { await sleep(1000); const u = await usable(); const s = Math.round((Date.now() - t0) / 1000); if ([3, 5, 10, 20, 30].includes(s)) marcas.push(s + ' s: ' + (u ? 'se puede usar' : 'en blanco')); if (u) { lista = s; break; } }
    console.log('modo', m, '→ la app se puede usar a los', lista == null ? '>60' : lista, 's |', marcas.join(' · '));
    await sleep(1500);
  }
  modo('normal'); await br.close(); await apagar(); })().catch(async e => { console.error(e); await apagar(); });
