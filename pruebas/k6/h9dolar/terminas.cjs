// H9 · Compara ¿Y si…? › Me entra más con casos.json de ref_h9.py.
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const APP = process.env.APP || path.join(__dirname, '../../../app/index.html');
const FIX = JSON.parse(fs.readFileSync(path.join(__dirname, 'casos.json'), 'utf8'));
const elegidos = [...FIX.dolares,
  ...FIX.spec_ejemplos.filter(c => ['tarjeta_2pct', 'mas_tarde_colones', 'mas_tarde_dolares'].includes(c.nombre)),
  ...FIX.controles_colones];
function estado(e, lang) {
  return { lang, theme: 'light', cur: e.cur, onboarded: true, name: '', nameAsked: true,
    salary: e.salary, hours: 173, essentials: 300000, payday: 30, diaOk: true, budget: e.budget,
    method: e.method, planDone: true, debts: e.debts, fund: { balance: 0, monthly: 0, log: [] }, yearly: [], aguinaldo: 0,
    payments: [], toured: true, tips: { today: true, debts: true, money: true, progress: true }, pro: { on: true, g: [], q: { on: false, a: 0 } } };
}
(async () => {
  const br = await chromium.launch({ executablePath: process.env.CHROME });
  let bien = 0, total = 0; const malos = [];
  const ok = (c, n, d) => { total++; if (c) bien++; else malos.push({ n, d }); };
  for (const c of elegidos) for (const lang of ['es', 'en']) {
    const ctx = await br.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: 'block', reducedMotion: 'reduce' });
    const pg = await ctx.newPage(); await pg.clock.setFixedTime(new Date(c.entrada.hoy + 'T10:00:00-06:00'));
    await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof shWhatIf === 'function');
    await pg.addScriptTag({ content: `window.estado=${estado.toString()};` });
    await pg.evaluate(([e, lang]) => { S = estado(e, lang); save(true); tab = 'debts'; render();
      window.__presupuestos = []; const original = simulate; simulate = function (ds, budget, ...rest) { __presupuestos.push(budget); return original(ds, budget, ...rest); };
      shWhatIf('raise');
    }, [c.entrada, lang]);
    await pg.locator('#wAmt').fill(c.entrada.pct); await pg.locator('#wAmt').dispatchEvent('input'); await pg.waitForTimeout(80);
    const got = await pg.evaluate(() => ({ caj: [...document.querySelectorAll('#wRes .cajitas .cajita')].map(x => ({ rotulo: x.querySelector('.eyebrow')?.textContent.trim(), texto: x.querySelector('.num')?.textContent.trim() })),
      txt: document.getElementById('wRes').innerText, presupuestos: window.__presupuestos }));
    const esp = c.esperado[lang], id = `${c.nombre}/${lang}`;
    const esperadas = [];
    for (const x of esp.cajitas || []) {
      let texto = x.texto;
      if (texto == null && x.clave_del_texto) texto = await pg.evaluate(([k, n]) => t(k, { n }), [x.clave_del_texto, x.valor]);
      esperadas.push({ rotulo: x.rotulo, texto });
    }
    ok(JSON.stringify(got.caj) === JSON.stringify(esperadas), id + ': cajitas y meses', { esperado: esperadas, recibido: got.caj });
    let mensaje = true;
    if (esp.sale_wi_same) mensaje = got.txt.includes(esp.wi_same.texto);
    else if (esp.resultado !== 'cajitas') mensaje = got.txt.includes(esp.mensaje.texto);
    else mensaje = !got.txt.includes(lang === 'es' ? 'El mes en que terminás todo no cambia.' : 'The month you finish everything stays the same.');
    ok(mensaje, id + ': wiSame o mensaje', got.txt);
    ok(esp.resultado !== 'cajitas' || got.presupuestos.some(x => Math.abs(x - esp.pago_simulado) < 1e-7), id + ': simulate con plan', { esperado: esp.pago_simulado, recibido: got.presupuestos });
    await ctx.close();
  }
  await br.close(); malos.forEach(m => console.log('FALLA', JSON.stringify(m)));
  console.log(`H9 dólar: ${bien} de ${total} · ${elegidos.length} casos ES/EN contra casos.json`);
  process.exitCode = bien === total ? 0 : 1;
})().catch(e => { console.error(e); process.exit(1); });
