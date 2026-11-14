// spec 6v8.11 h (S3 de la revisión de seguridad, 14 nov): en el CSV, un nombre de deuda que empieza con = + - @ lleva un apóstrofo delante,
// para que Excel o Sheets no lo tomen como fórmula; los montos y las otras columnas no cambian (se compara con el csv() de la app sin la capa).
// Uso (desde pruebas/): NODE_PATH=$(npm root -g) node v8/csvformula.cjs   · APP= otra index.html · MUTANTE=1 apaga la capa (tiene que fallar)
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
const CHROME = process.env.CHROME || '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome';
const fallas = []; let casos = 0;
const ok = (c, m) => { casos++; if (!c) fallas.push(m); };
// un lector de CSV aparte (RFC 4180), para no leer con la misma regla que escribe
const leer = t => { const F = []; let f = [], c = '', q = false; for (let i = 0; i < t.length; i++) { const x = t[i];
  if (q) { if (x === '"') { if (t[i + 1] === '"') { c += '"'; i++; } else q = false; } else c += x; }
  else if (x === '"') q = true; else if (x === ',') { f.push(c); c = ''; } else if (x === '\n') { f.push(c); F.push(f); f = []; c = ''; } else c += x; }
  f.push(c); F.push(f); return F; };
const NOMBRES = { k1: '=HYPERLINK("http://x","clic")', k2: '+1', k3: '-2', k4: '@a', k5: 'Tarjeta' };
const QUIERE = { k1: `'=HYPERLINK("http://x","clic")`, k2: "'+1", k3: "'-2", k4: "'@a", k5: 'Tarjeta' };

(async () => {
  if (!fs.existsSync(APP)) { console.log('no está ' + APP); process.exit(1); }
  const br = await chromium.launch({ executablePath: CHROME });
  for (const lang of ['es', 'en']) {
    const ctx = await br.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: 'block' });
    const pg = await ctx.newPage(); const err = []; pg.on('pageerror', e => err.push(String(e.message).slice(0, 160)));
    await pg.clock.setFixedTime(new Date('2026-11-11T10:00:00-06:00'));
    await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof loadDemo === 'function' && typeof csv === 'function');
    if (process.env.MUTANTE === '1') await pg.evaluate(() => { window.__v8CsvNeutro = false; });
    const r = await pg.evaluate(([N, l]) => { loadDemo('cuotas'); S.lang = l; S.toured = true;
      S.debts.forEach(d => { if (N[d.id]) d.name = N[d.id]; }); save(true); render();
      const ids = S.payments.map(p => p.debt);
      const capa = csv(); const v = window.__v8CsvNeutro; window.__v8CsvNeutro = false; const app = csv(); window.__v8CsvNeutro = v;
      return { capa, app, ids: S.payments.slice().sort((a, b) => a.date.localeCompare(b.date)).map(p => p.debt), nombre: S.debts.find(d => d.id === 'k1').name }; }, [NOMBRES, lang]);
    const C = leer(r.capa), A = leer(r.app);
    ok(C.length === A.length && C.length > 1, `${lang}: el CSV tiene ${C.length} filas y sin la capa ${A.length}`);
    ok(r.nombre === NOMBRES.k1, `${lang}: el nombre guardado cambió (${r.nombre})`);
    const vistos = new Set();
    for (let i = 1; i < C.length; i++) {
      const id = r.ids[i - 1], f = C[i], g = A[i];
      ok(f.length === 7, `${lang} fila ${i}: ${f.length} columnas`);
      for (const j of [0, 2, 3, 4, 5, 6]) ok(f[j] === g[j], `${lang} fila ${i} columna ${j}: «${f[j]}» y sin la capa «${g[j]}»`);
      if (QUIERE[id]) { vistos.add(id); ok(f[1] === QUIERE[id], `${lang} ${id}: el nombre en el CSV es «${f[1]}», tenía que ser «${QUIERE[id]}»`); }
      ok(!/^[=+\-@]/.test(f[1]), `${lang} fila ${i}: el nombre «${f[1]}» empieza como fórmula`);
    }
    ok(['k2', 'k3'].every(x => vistos.has(x)), `${lang}: el ejemplo no trae pagos de k2 y k3 (${[...vistos]})`);
    // la capa no deja cleanName() cambiado
    ok(await pg.evaluate(() => cleanName('=x') === '=x'), `${lang}: cleanName() quedó cambiado después del CSV`);
    ok(!err.length, `${lang}: errores de consola: ${err.slice(0, 3).join(' | ')}`);
    await ctx.close();
  }
  await br.close();
  console.log(`${casos - fallas.length} de ${casos} · CSV sin fórmulas en el nombre (spec 6v8.11 h)`);
  for (const f of fallas.slice(0, 20)) console.log(' ✗ ' + f);
  process.exit(fallas.length ? 1 : 0);
})();
