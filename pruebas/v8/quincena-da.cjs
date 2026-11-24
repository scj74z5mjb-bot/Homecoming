// spec 6bw.3 (N6 con prev) · «dA = mín(debt, redondeo(w + prev))»: la parte de las deudas en «Del 1 al 15» nunca pasa lo de las deudas del mes.
// Agarra el mutante m08 de v770/mutantes.py (sin el mín), que ninguna prueba agarraba (Revisión, 24 nov, revision/2026-11-24-d832/ANEXO-m08.md).
// Estado de Revisión (m08-pantalla.cjs): sin deudas con saldo, Visa (vence el 1, cuota ₡50,000) con pagos de ₡68,000 el 6 nov y ₡50,000 el 11 nov,
// día de pago 10, hoy 12 nov, lo básico ₡400,000, quincena de ₡500,000. Por 6bw.3: L = 10 nov, prev = 0 (el pago del 11 es de este mes; el del 6 es
// antes de L); w = lo pagado a la fila que vence el 1 (₡118,000); debt = ₡50,000 (se lee de monthParts y se exige); dA = mín(50,000, 118,000) = 50,000.
// Del 1 al 15: entra 500,000, sale 200,000 + 50,000 = 250,000, queda 250,000. Del 16: entra 500,000, sale 200,000, queda 300,000. Cajita: ₡250,000.
// Por los toques: pestaña Tu plata › la cajita «Esta quincena» › la hoja «Por quincena». 390 y 320, día y noche, ES y EN.
// Uso, desde pruebas/: CHROME=… NODE_PATH=$(npm root -g) node v8/quincena-da.cjs   (APP=otra/index.html). MUTANTE=1 (m08): tiene que fallar.
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'), os = require('os');
let APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
const MUT = process.env.MUTANTE || '';
if (MUT === '1') { const s = fs.readFileSync(APP, 'utf8'), a = 'const dA=Math.min(p.debt,Math.round(w+prev)),';
  if (s.split(a).length !== 2) { console.log('ERR el texto del mutante no aparece una sola vez'); process.exit(1); }
  const d = fs.mkdtempSync(path.join(os.tmpdir(), 'qda-')); for (const f of fs.readdirSync(path.dirname(APP))) { const src = path.join(path.dirname(APP), f); if (fs.statSync(src).isFile()) fs.copyFileSync(src, path.join(d, f)); }
  fs.writeFileSync(path.join(d, 'index.html'), s.replace(a, 'const dA=Math.round(w+prev),')); APP = path.join(d, 'index.html'); }
const ST = { theme: 'light', cur: '₡', onboarded: true, name: '', nameAsked: true, salary: 1000000, hours: 173, essentials: 400000, payday: 10, budget: 100000,
  method: 'snowball', planDone: true, debts: [{ id: 'd0', onb: false, name: 'Visa', type: 'card', balance: 0, apr: 36, min: 50000, due: 1, ins: 0 }],
  fund: { balance: 0, monthly: 0 }, yearly: [], aguinaldo: 0, toured: true, diaOk: true, tips: { today: true, debts: true, money: true, savings: true, progress: true },
  payments: [{ id: 'p1', debt: 'd0', date: '2026-11-06', total: 68000, interest: 0, ins: 0 }, { id: 'p2', debt: 'd0', date: '2026-11-11', total: 50000, interest: 0, ins: 0 }],
  pro: { on: true, g: [], q: { on: true, a: 500000 } } };
const HOJA = [500000, 250000, 250000, 500000, 200000, 300000];   // Entra, Sale, Queda de cada quincena (6bw.3, arriba)
const fallas = []; let casos = 0; const ok = (c, m) => { casos++; if (!c) fallas.push(m); };
const nums = s => (String(s || '').match(/₡[\d,]+/g) || []).map(x => +x.slice(1).replace(/,/g, ''));
(async () => {
  const br = await chromium.launch({ executablePath: process.env.CHROME || undefined });
  for (const W of [390, 320]) for (const tema of ['light', 'dark']) for (const lang of ['es', 'en']) {
    const k = `${W} ${tema} ${lang}`, st = { ...JSON.parse(JSON.stringify(ST)), lang, theme: tema };
    const ctx = await br.newContext({ viewport: { width: W, height: W === 320 ? 568 : 844 }, colorScheme: tema, serviceWorkers: 'block', reducedMotion: 'reduce', timezoneId: 'America/Costa_Rica', hasTouch: true, isMobile: true });
    await ctx.addInitScript(s => { try { if (!sessionStorage.getItem('f')) { sessionStorage.setItem('f', '1'); localStorage.clear(); localStorage.setItem('homecoming.v7.proto', s); } } catch (e) {} }, JSON.stringify(st));
    const pg = await ctx.newPage(), err = []; pg.on('pageerror', e => err.push(String(e).slice(0, 160))); pg.on('console', m => { if (m.type() === 'error' && !/Failed to load resource/.test(m.text())) err.push(m.text().slice(0, 160)); });
    await pg.clock.setFixedTime(new Date('2026-11-12T10:00:00-06:00'));
    await pg.goto('file://' + APP); await pg.waitForTimeout(1200); await pg.addStyleTag({ content: '#toast{display:none!important}' });
    const tabb = pg.locator('nav [data-action=tab][data-tab=savings]').filter({ visible: true });
    let caja = null, hoja = null;
    if (await tabb.count()) { await tabb.first().tap(); await pg.waitForTimeout(900);
      const c = pg.locator('#pfQNow').filter({ visible: true });
      if (await c.count()) { await c.first().scrollIntoViewIfNeeded(); caja = (await c.first().innerText()).replace(/\s+/g, ' ');
        await c.first().tap(); await pg.waitForTimeout(900);
        const sh = pg.locator('#sheet').filter({ visible: true }); if (await sh.count()) hoja = (await sh.first().innerText()).replace(/\s+/g, ' '); } }
    ok(caja && hoja, `${k}: no se llegó por los toques a la cajita y a la hoja (${!!caja}/${!!hoja})`);
    ok(JSON.stringify(nums(caja)) === '[250000]', `${k}: la cajita «Esta quincena» dice «${caja}» (espera ₡250,000)`);
    ok(JSON.stringify(nums(hoja).slice(0, 6)) === JSON.stringify(HOJA), `${k}: la hoja dice ${JSON.stringify(nums(hoja))} (espera ${JSON.stringify(HOJA)})`);
    const q = await pg.evaluate(() => { const Q = proQuin(), M = monthParts(); return Q && { dA: Q.dA, dB: Q.dB, debt: M.debt, live: M.live }; });
    ok(q && q.debt === 50000 && q.live === false, `${k}: control del estado: debt ${q && q.debt}, live ${q && q.live} (espera 50000, false)`);
    ok(q && q.dA >= 0 && q.dA <= q.debt && q.dB >= 0, `${k}: dA ${q && q.dA} fuera de 0…debt (${q && q.debt}), dB ${q && q.dB}`);
    ok(err.length === 0, `${k}: consola ${err.slice(0, 2).join(' / ')}`);
    await ctx.close();
  }
  await br.close();
  console.log(`${casos - fallas.length} de ${casos} comprobaciones pasan` + (MUT ? ` (MUTANTE=${MUT})` : ''));
  fallas.slice(0, 20).forEach(f => console.log(' - ' + f)); process.exit(fallas.length ? 1 : 0);
})().catch(e => { console.log('ERR', String(e && e.stack || e).slice(0, 700)); process.exit(1); });
