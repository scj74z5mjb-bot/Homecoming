// «Agregué a mi ahorro» con un número de 308 cifras: ¿el ahorro queda en Infinity y se pierde al recargar?
const L = require('./lib.cjs');
(async () => { const br = await L.chromium.launch(); const pg = await L.abrir(br, { w: +(process.env.W || 440), h: 956 });
  const snap = await L.sembrar(pg, 'base'); await L.restaurar(pg, snap); const out = {};
  const leer = () => pg.evaluate(() => ({ bal: S.fund.balance, log: (S.fund.log || []).slice(-2).map(x => x.amount), guardado: JSON.parse(localStorage.getItem(KEY)).fund.balance }));
  out.antes = await leer();
  for (let i = 1; i <= (+process.env.VECES || 1); i++) {
    await L.irTab(pg, 'progress'); await pg.click('#view [data-action=fund][data-k=add]'); await pg.waitForTimeout(500);
    await pg.fill('#fAmt', process.env.MONTO || '9'.repeat(308)); out['campo' + i] = (await pg.inputValue('#fAmt')).slice(0, 40) + '… (' + (await pg.inputValue('#fAmt')).length + ' letras)';
    await pg.click('#sheet [data-action=fund-save]'); await pg.waitForTimeout(800); out['tras' + i] = await leer();
  }
  out.pantalla = await L.barrerTodo(pg, 'tras guardar');
  out.toast = await pg.evaluate(() => $('toast').textContent);
  await pg.reload(); await L.listo(pg); await pg.waitForTimeout(800);
  out.recargado = await leer(); out.pantallaRecargada = await L.barrerTodo(pg, 'tras recargar');
  await L.irTab(pg, 'progress'); out.progreso = (await pg.evaluate(() => document.querySelector('#view').innerText)).replace(/\s+/g, ' ').slice(0, 400);
  out.err = pg._err; console.log(JSON.stringify(out, null, 1)); await br.close(); })();
