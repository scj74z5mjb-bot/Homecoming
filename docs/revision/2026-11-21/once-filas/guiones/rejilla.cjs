// 116-Q54: ¿en qué combinaciones (día en que se arma el plan, día de pago) Hoy dice «Tocaba pagar…» con «Ya pagué» para un pago que la persona ya hizo?
const { chromium } = require('playwright');
(async () => {
  const APP = process.argv[2];
  const br = await chromium.launch({ executablePath: process.env.CHROME });
  const ctx = await br.newContext({ viewport: { width: 440, height: 956 }, serviceWorkers: 'block', reducedMotion: 'reduce' });
  const pg = await ctx.newPage(); await pg.clock.install({ time: new Date('2026-11-01T10:00:00-06:00') });
  await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof loadDemo === 'function', null, { timeout: 30000 });
  const filas = []; let si = 0, n = 0, yp = 0, sinBoton = 0;
  for (const dia of [1, 4, 8, 12, 16, 20, 24, 28]) for (const due of [1, 5, 10, 15, 20, 25, 28]) {
    await pg.clock.setFixedTime(new Date(`2026-11-${String(dia).padStart(2, '0')}T10:00:00-06:00`));
    const r = await pg.evaluate((due) => {
      loadDemo('base'); delete S.demo; delete S.demoSig;
      S.debts = [{ id: 'd1', name: 'Tarjeta', type: 'card', balance: 440000, apr: 36, min: 46000, due, ins: 0, color: 0 }];
      S.payments = []; S.budget = 46000; S.toured = true; save(true); closeSheet(true); tab = 'today'; render();
      const v = document.querySelector('#view').innerText; const pay = [...document.querySelectorAll('#view [data-action=pay]')].some(x => /Ya pagué/.test(x.innerText)); return { tocaba: /Tocaba pagar/.test(v), toca: /Toca pagar/.test(v), pay, ypagaste: /¿Ya pagaste\?/.test(v) };
    }, due);
    n++; if (r.tocaba && r.pay) si++; if (r.tocaba && r.ypagaste) yp++; if (r.tocaba && !r.pay) sinBoton++;
    filas.push(`${dia}\t${due}\t${r.tocaba ? 'Tocaba pagar' : (r.toca ? 'Toca pagar' : '-')}\t${r.pay ? 'Ya pagué' : '-'}\t${r.ypagaste ? '¿Ya pagaste?' : '-'}\t${due < dia ? 'ya pasó' : 'no ha pasado'}`);
  }
  console.log('día del plan\tdía de pago\tHoy dice\tbotón\ttarjeta\tel día de pago este mes'); console.log(filas.join('\n'));
  console.log(`«Tocaba pagar» con el botón «Ya pagué»: ${si} de ${n} combinaciones · «Tocaba pagar» sin el botón: ${sinBoton} · con la tarjeta «¿Ya pagaste?»: ${yp} de ${si}`);
  await br.close();
})().catch(e => { console.error(e); process.exit(1); });
