// Una llamada de simulate con 50 deudas, save() y otras funciones calientes, llamadas sueltas, a 1× y 4×. Uso: node motor.cjs [reps=30]
const L = require('./lib.cjs'); const fs = require('fs'); const path = require('path');
const REPS = +(process.argv[2] || 30);
(async () => {
  const b = await L.launch(); const out = { loadavg: [L.loadavg()] };
  for (const set of ['normal', 'pesado']) for (const cpu of [1, 4]) {
    const { page, cdp, ctx } = await L.newPage(b); await L.seed(page, set); await L.openApp(page); await page.waitForTimeout(2000);
    await cdp.send('Emulation.setCPUThrottlingRate', { rate: cpu });
    const r = await page.evaluate(N => {
      const T = (f) => { const a = []; for (let i = 0; i < N; i++) { const t0 = performance.now(); f(); a.push(performance.now() - t0); } a.sort((x, y) => x - y); return { med: +a[N >> 1].toFixed(2), min: +a[0].toFixed(2), max: +a[N - 1].toFixed(2), n: N }; };
      const R = simulate(S.debts, S.budget, S.method);
      const o = { deudas: S.debts.length, vivas: S.debts.filter(d => d.balance > .005).length, meses: R.months, ok: R.ok,
        simulate: T(() => simulate(S.debts, S.budget, S.method)), simulate_aval: T(() => simulate(S.debts, S.budget, 'avalanche')),
        simulate_soloMin: T(() => simulate(S.debts, S.budget, S.method, { soloMin: true })),
        monthPayments: T(() => monthPayments()), bgState: T(() => bgState()), checkAchievements: T(() => checkAchievements()),
        save: T(() => save(true)), stringify: T(() => JSON.stringify(S)), vToday: T(() => vToday()), vDebts: T(() => vDebts()), vSavings: T(() => vSavings()), vProgress: T(() => vProgress()) };
      return o; }, set === 'pesado' && cpu === 4 ? Math.min(REPS, 15) : REPS);
    out[set + '_' + cpu + 'x'] = r; console.log(set, cpu + '×', JSON.stringify(r)); await ctx.close();
  }
  out.loadavg.push(L.loadavg());
  fs.mkdirSync(path.join(L.DIR, 'resultados'), { recursive: true }); fs.writeFileSync(path.join(L.DIR, 'resultados', 'motor.json'), JSON.stringify(out, null, 1));
  await b.close();
})();
