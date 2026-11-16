// Tiempos: arranque, cambio de pestaña, abrir hojas, escribir un monto y anotar un gasto. 440×956, CPU 1× y 4× (CDP Emulation.setCPUThrottlingRate).
// Uso: node medir.cjs [reps=5] [sets=normal,pesado] [cpus=1,4]   -> resultados/medir.json y tabla en pantalla
const L = require('./lib.cjs'); const fs = require('fs'); const path = require('path');
const REPS = +(process.argv[2] || 5), SETS = (process.argv[3] || 'vacio,normal,pesado').split(','), CPUS = (process.argv[4] || '1,4').split(',').map(Number);
const TABS = ['debts', 'savings', 'progress', 'today'];
const SHEETS = [
  ['today', '[data-action=month]', 'Hoy · Ver los pagos del mes'],
  ['debts', '#view [data-action=total]', 'Deudas · Tu deuda total'],
  ['debts', '#view [data-action=dhist]', 'Deudas · historial de una deuda'],
  ['debts', '#view [data-action=whatif]', 'Deudas · ¿Y si pago más?'],
  ['savings', '#view [data-action=bg-list][data-l=all]', 'Tu plata · Lo que anotaste (gastos)'],
  ['savings', '#view [data-action=yr-list]', 'Tu plata · gastos del año'],
  ['progress', '#view [data-action=pays]', 'Progreso · Historial de pagos'],
  ['progress', '#view [data-action=album]', 'Progreso · Tus logros (álbum)'],
  ['progress', '#view [data-action=intereses]', 'Progreso · Tus intereses'],
  ['progress', '#view [data-action=fund-log]', 'Progreso · Entradas y salidas del ahorro'],
  ['progress', '[data-lg-anotar]', 'Barra · Anotar'],
];
const WRAP = () => {
  const P = window.__P = { c: {}, t: {} };
  const rec = (n, d) => { P.c[n] = (P.c[n] || 0) + 1; P.t[n] = (P.t[n] || 0) + d; };
  ['render', 'vToday', 'vDebts', 'vSavings', 'vProgress', 'simulate', 'save', 'openSheet', 'monthPayments', 'checkAchievements', 'bgState', 'proList', 'plan', 'tlData', 'paysSorted', 'payHours', 'achievementsHTML'].forEach(n => {
    const o = window[n]; if (typeof o !== 'function') return;
    window[n] = function () { const t0 = performance.now(); try { return o.apply(this, arguments); } finally { rec(n, performance.now() - t0); } };
  });
  const R = window.__v8runs || []; for (let i = 0; i < R.length; i++) { const f = R[i]; R[i] = function () { const t0 = performance.now(); try { return f.apply(this, arguments); } finally { rec('v8run', performance.now() - t0); } }; }
  window.__clk = []; document.addEventListener('click', () => { const t0 = performance.now(); requestAnimationFrame(() => { const ch = new MessageChannel(); ch.port1.onmessage = () => window.__clk.push(performance.now() - t0); ch.port2.postMessage(0); }); }, true);
  window.__key = []; document.addEventListener('keydown', () => { const t0 = performance.now(); requestAnimationFrame(() => { const ch = new MessageChannel(); ch.port1.onmessage = () => window.__key.push(performance.now() - t0); ch.port2.postMessage(0); }); }, true);
};
const snap = page => page.evaluate(() => ({ now: performance.now(), c: { ...__P.c }, t: { ...__P.t }, clk: __clk.length, key: __key.length, ev: __ev.length }));
const diff = async (page, a) => page.evaluate(a => {
  const c = {}, t = {}; for (const k in __P.c) { const dc = __P.c[k] - (a.c[k] || 0); if (dc) { c[k] = dc; t[k] = +(__P.t[k] - (a.t[k] || 0)).toFixed(2); } }
  const ev = __ev.slice(a.ev).filter(e => e.s >= a.now - 5); const inp = ev.length ? Math.max(...ev.map(e => e.d)) : null;
  const lt = __lt.filter(e => e.s >= a.now - 5);
  return { c, t, clk: __clk.slice(a.clk), key: __key.slice(a.key), inp, evs: ev.map(e => e.n + ':' + e.d), lt: lt.map(e => +e.d.toFixed(0)) };
}, a);
(async () => {
  const out = { inicio: new Date().toISOString(), loadavg: [L.loadavg()], runs: [] };
  const b = await L.launch();
  for (const cpu of CPUS) for (const set of SETS) for (let r = 0; r < REPS; r++) {
    const { page, cdp, errs, ctx } = await L.newPage(b);
    await L.seed(page, set);
    await cdp.send('Emulation.setCPUThrottlingRate', { rate: cpu });
    const st = await L.openApp(page); await page.waitForTimeout(2500 * cpu);
    const lt0 = await page.evaluate(() => __lt.map(e => ({ s: +e.s.toFixed(0), d: +e.d.toFixed(0) })));
    const run = { cpu, set, r, start: st, longtasks: lt0, acts: [], errs };
    if (set !== 'vacio') {
      await page.evaluate(WRAP);
      for (const tb of TABS) { const a = await snap(page); await page.click(`nav .tab[data-tab=${tb}]`); await page.waitForTimeout(500 + 300 * cpu); run.acts.push({ k: 'tab:' + tb, ...(await diff(page, a)) }); }
      for (const [tb, sel, name] of SHEETS) {
        await page.evaluate(() => { if (typeof closeSheet === 'function' && sheetOpen()) closeSheet(true); });
        if (await page.evaluate(() => tab) !== tb) { await page.click(`nav .tab[data-tab=${tb}]`); await page.waitForTimeout(400 + 200 * cpu); }
        const h = await page.$(sel); if (!h) { run.acts.push({ k: name, missing: true }); continue; }
        const a = await snap(page); await h.click({ timeout: 5000 }); await page.waitForTimeout(500 + 300 * cpu);
        const d = await diff(page, a); d.rows = await page.evaluate(() => document.querySelectorAll('#sheet .row-btn').length); run.acts.push({ k: name, ...d });
        await page.evaluate(() => { if (sheetOpen()) closeSheet(true); }); await page.waitForTimeout(300 + 200 * cpu);
      }
      // escribir un monto en «Anotar a mano» y anotarlo
      await page.evaluate(() => { if (sheetOpen()) closeSheet(true); }); await page.waitForTimeout(300);
      await page.click('[data-lg-anotar]'); await page.waitForTimeout(500 + 300 * cpu);
      const hand = await page.$('#sheet .an-fila[data-an=hand]');
      if (hand) {
        await hand.click(); await page.waitForTimeout(900 + 500 * cpu);
        const inp = await page.$('#sheet input[inputmode=numeric], #sheet input[data-amt], #sheet input');
        if (inp) {
          await inp.focus(); const a = await snap(page); await page.keyboard.type('12500', { delay: 120 }); await page.waitForTimeout(300 * cpu);
          run.acts.push({ k: 'Escribir 5 cifras en el monto', ...(await diff(page, a)) });
          // elegir un grupo si hace falta y anotar
          const k = await page.$('#sheet [data-action=pf-hk]'); if (k) { await k.click(); await page.waitForTimeout(200 * cpu); }
          const add = await page.$('#sheet [data-action=pf-hand-add]');
          if (add) { const a2 = await snap(page); await add.click(); await page.waitForTimeout(600 + 400 * cpu); const d2 = await diff(page, a2); d2.gastos = await page.evaluate(() => S.pro.g.length); run.acts.push({ k: 'Anotar el gasto (tocar Anotar)', ...d2 }); }
          else run.acts.push({ k: 'Anotar el gasto (tocar Anotar)', missing: true });
        }
      }
      // escribir en «¿Y si pago más?» (cada tecla vuelve a calcular el plan)
      await page.evaluate(() => { if (sheetOpen()) closeSheet(true); }); await page.waitForTimeout(300);
      await page.click('nav .tab[data-tab=debts]'); await page.waitForTimeout(400 + 200 * cpu);
      const wi = await page.$('#view [data-action=whatif]');
      if (wi) { await wi.click(); await page.waitForTimeout(500 + 300 * cpu); const w = await page.$('#wAmt');
        if (w) { await w.focus(); await page.keyboard.press('Control+A'); await page.keyboard.press('Backspace'); await page.waitForTimeout(200 * cpu); const a = await snap(page); await page.keyboard.type('450000', { delay: 120 }); await page.waitForTimeout(300 * cpu); run.acts.push({ k: 'Escribir 6 cifras en ¿Y si pago más?', ...(await diff(page, a)) }); } }
    }
    out.runs.push(run); out.loadavg.push(L.loadavg());
    console.error(cpu + '×', set, r, 'hoy', st.hoyPaint && st.hoyPaint.toFixed(0), 'onb', st.onb && st.onb.toFixed(0), 'errs', errs.length, L.loadavg());
    await ctx.close();
  }
  await b.close();
  fs.mkdirSync(path.join(L.DIR, 'resultados'), { recursive: true });
  const f = path.join(L.DIR, 'resultados', process.env.OUT || 'medir.json'); fs.writeFileSync(f, JSON.stringify(out, null, 1));
  // resumen
  const rows = [];
  for (const cpu of CPUS) for (const set of SETS) {
    const R = out.runs.filter(x => x.cpu === cpu && x.set === set);
    const startK = set === 'vacio' ? 'onb' : 'hoyPaint';
    rows.push([cpu + '×', set, 'Arranque hasta ' + (set === 'vacio' ? 'bienvenida' : 'Hoy pintado') + ' (ms)', L.stat(R.map(x => x.start[startK]))]);
    rows.push([cpu + '×', set, 'Arranque: suma de tareas largas (ms)', L.stat(R.map(x => x.longtasks.reduce((s, e) => s + e.d, 0)))]);
    rows.push([cpu + '×', set, 'Arranque: tarea larga mayor (ms)', L.stat(R.map(x => Math.max(0, ...x.longtasks.map(e => e.d))))]);
    if (set === 'vacio') continue;
    const keys = [...new Set(R.flatMap(x => x.acts.map(a => a.k)))];
    for (const k of keys) {
      const A = R.map(x => x.acts.find(a => a.k === k)).filter(a => a && !a.missing); if (!A.length) { rows.push([cpu + '×', set, k, 'no está']); continue; }
      const clk = A.map(a => k.startsWith('Escribir') ? Math.max(0, ...a.key) : (a.clk[0] || NaN)).filter(isFinite);
      rows.push([cpu + '×', set, k + ' · toque→pintado (ms)', L.stat(clk)]);
      rows.push([cpu + '×', set, k + ' · Event Timing máx (ms, <16 no se anota)', L.stat(A.map(a => a.inp || 0))]);
      rows.push([cpu + '×', set, k + ' · render()+v8 (ms) / llamadas', L.stat(A.map(a => a.t.render || 0)), 'render×' + L.med(A.map(a => a.c.render || 0)), 'v8run×' + L.med(A.map(a => a.c.v8run || 0)), 'v8 ms ' + L.med(A.map(a => a.t.v8run || 0)).toFixed(1)]);
      rows.push([cpu + '×', set, k + ' · simulate llamadas / ms', 'n=' + L.med(A.map(a => a.c.simulate || 0)), L.stat(A.map(a => a.t.simulate || 0)), 'save×' + L.med(A.map(a => a.c.save || 0)), 'save ms ' + L.med(A.map(a => a.t.save || 0)).toFixed(1), 'checkAch ms ' + L.med(A.map(a => a.t.checkAchievements || 0)).toFixed(1)]);
    }
  }
  for (const r of rows) console.log(r.map(x => typeof x === 'object' ? JSON.stringify(x) : x).join(' | '));
  console.log('loadavg', out.loadavg.join(' / '));
})();
