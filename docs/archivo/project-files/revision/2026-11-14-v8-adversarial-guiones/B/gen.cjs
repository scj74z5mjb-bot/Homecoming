// Genera respaldos reales: v8 con bkDownload (descarga de verdad) desde loadDemo, y de versiones viejas (v7.16, v7.60, v7.87).
const L = require('./lib.cjs'); const fs = require('fs'); const W = __dirname;
(async () => { const br = await L.chromium.launch(); const out = {};
  for (const demo of ['base', 'cuotas', 'cards']) {
    const { ctx, pg, errs } = await L.nuevo(br); await L.sembrar(pg, demo);
    const [dl] = await Promise.all([pg.waitForEvent('download', { timeout: 15000 }), pg.evaluate(() => bkDownload())]);
    const fn = W + '/f/v8_' + demo + '.json'; await dl.saveAs(fn);
    const j = JSON.parse(fs.readFileSync(fn, 'utf8'));
    out['v8_' + demo] = { nombre: dl.suggestedFilename(), debts: j.debts.length, payments: j.payments.length, bytes: fs.statSync(fn).size, errs };
    await ctx.close(); }
  for (const c of ['ccc7fa15', 'ce8aa8bc', '1d030a22']) {
    const { ctx, pg, errs } = await L.nuevo(br); const url = 'file://' + W + '/old/' + c + '.html';
    await pg.goto(url); await pg.waitForFunction(() => typeof render === 'function', null, { timeout: 40000 }); await pg.waitForTimeout(600);
    const ds = await pg.evaluate(() => typeof DEMOS !== 'undefined' ? DEMOS : []);
    for (const d of ['_init', ...ds.filter(x => ['cards', 'house', 'cuotas'].includes(x))]) {
      if (d !== '_init') await pg.evaluate(d => { loadDemo(d); S.onboarded = true; if (typeof save === 'function') save(); }, d);
      else await pg.evaluate(() => { S.onboarded = true; });
      const txt = await pg.evaluate(() => JSON.stringify(S, typeof restOut === 'function' ? restOut : null, 2));
      const fn = W + '/f/old_' + c + '_' + d + '.json'; fs.writeFileSync(fn, txt);
      const j = JSON.parse(txt); out['old_' + c + '_' + d] = { debts: j.debts.length, payments: j.payments.length, keys: Object.keys(j).length };
    }
    out[c + '_errs'] = errs; await ctx.close(); }
  console.log(JSON.stringify(out, null, 1)); await br.close(); })();
