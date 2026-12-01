// Capturas de «Barritas con porcentaje» con la capa ya votada (14 nov): reemplaza las cuatro barritas-pct-* de las 05:09Z y suma «largo» («<1 %») y «pasado» (más de 100 %).
// Uso: node capturar-pct.js   Salida: ../reacomodo-tu-plata/capturas/barritas-pct-tuplata-<caso>-440-<dia|noche>.png (página entera). Puerto propio 8143.
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'), { spawn } = require('child_process');
const R = path.join(__dirname, '..', 'reacomodo-tu-plata'); const h = require(R + '/h');
const S0 = process.env.HC_SCRATCH || '/tmp/claude-0/-home-user/ed6fd163-376d-57e1-9393-593cb13c290f/scratchpad';
const JS = fs.readFileSync(R + '/reac.js', 'utf8'), CSS = fs.readFileSync(R + '/reac.css', 'utf8');
const PAGAR = () => { const r = monthPayments().find(x => !x.paid); payCommit(r.d.id, Math.round(r.amount), 0, 0, localISO(), false); };
const CASOS = [['base', 'base', 'light', null], ['base-pagada', 'base', 'light', PAGAR], ['gastos', 'gastos', 'dark', null], ['negativo', 'negativo', 'light', null], ['largo', 'largo', 'light', null], ['pasado', 'base', 'light', () => { S.salary = 400000; save(true); }]].filter(c => !process.env.CASOS || process.env.CASOS.split(',').includes(c[0]));
(async () => { h.PUERTOS.v8 = 8143; const srv = spawn('/usr/local/bin/python3', ['-m', 'http.server', '8143', '--bind', '127.0.0.1'], { cwd: S0 + '/wv8/app', stdio: 'ignore' }); await new Promise(r => setTimeout(r, 1500));
  const br = await chromium.launch();
  try { for (const [caso, st, th, fn] of CASOS) { const [ctx, pg] = await h.nuevo(br, 440, 956, 'v8'); await h.estado(pg, st, th); await h.capa(pg, null);
    await pg.evaluate(() => { S.debts.forEach(d => { if (/Popular/.test(d.name)) d.name = 'Préstamo personal'; }); save(true); });
    if (fn) { await pg.evaluate(fn); await pg.waitForTimeout(800); await pg.evaluate(() => { if (typeof sheetOpen === 'function' && sheetOpen()) closeSheet(true); }); }
    await pg.evaluate(() => { document.documentElement.setAttribute('data-reac', 'barritas'); document.documentElement.setAttribute('data-reac-pct', '1'); });
    await pg.addStyleTag({ content: CSS }); await pg.addScriptTag({ content: JS });
    await pg.evaluate(() => { tab = 'today'; render(); }); await pg.waitForTimeout(300);
    await pg.evaluate(() => { tab = 'savings'; render(); scrollTo(0, 0); }); await pg.waitForTimeout(1700);
    const d = await pg.evaluate(() => [...document.querySelectorAll('#payOrder > button.row-btn')].filter(b => b.checkVisibility()).map(b => [(b.querySelector('.name') || b).innerText.replace(/\s+/g, ' ').slice(0, 30), (b.querySelector('.amt') || {}).textContent, (b.querySelector('.reac-pct') || {}).textContent || null]));
    console.log(caso, JSON.stringify(d), 'errores', pg._err.length);
    await pg.screenshot({ path: path.join(R, 'capturas', `barritas-pct-tuplata-${caso}-440-${th === 'light' ? 'dia' : 'noche'}.png`), fullPage: true, animations: 'disabled' }); await ctx.close(); }
  } finally { await br.close(); srv.kill(); } process.exit(0); })();
