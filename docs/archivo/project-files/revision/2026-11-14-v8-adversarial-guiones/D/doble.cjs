// D · doble toque en los botones de guardar: ¿un toque doble guarda dos veces? Tres formas: dblclick del ratón (mismo punto),
// dos toques de dedo a 60 ms en el mismo punto (touchscreen.tap) y dos click() seguidos sobre el mismo botón (lo más duro).
const { abrir, ESTADO } = require('./lib.cjs');
const CUENTA = () => ({ pagos: S.payments.length, fondo: S.fund.balance, fl: (typeof fundLog === 'function' ? fundLog().length : -1), saldo: S.debts.map(d => d.balance).reduce((a, b) => a + b, 0), deudas: S.debts.length });
(async () => { const { br, pg, errores, ir } = await abrir(); await ir();
  await pg.evaluate(() => { loadDemo('base'); S.toured = true; save(true); });
  const SNAP = await pg.evaluate(() => JSON.stringify(S));
  const base = async (tb) => { await pg.evaluate(sn => { localStorage.setItem(KEY, sn); }, SNAP); await pg.reload(); await pg.waitForFunction(() => typeof render === 'function' && document.querySelector('#view')); await pg.waitForTimeout(600);
    await pg.evaluate(tb => { const n = document.querySelector('nav [data-action=tab][data-tab=' + tb + ']'); if (n) n.click(); }, tb); await pg.waitForTimeout(500); };
  const toque = async (sel, modo) => { const L = pg.locator(sel).first(); await L.scrollIntoViewIfNeeded(); const bb = await L.boundingBox(); const x = bb.x + bb.width / 2, y = bb.y + bb.height / 2;
    if (modo === 'dblclick') await pg.mouse.dblclick(x, y);
    else if (modo === 'tap2') { await pg.touchscreen.tap(x, y); await pg.waitForTimeout(60); await pg.touchscreen.tap(x, y); }
    else if (modo === 'tap2lento') { await pg.touchscreen.tap(x, y); await pg.waitForTimeout(250); await pg.touchscreen.tap(x, y); }
    else await pg.evaluate(s => { const b = document.querySelector(s); b.click(); b.click(); }, sel); };
  const CASOS = [
    { n: 'Ya pagué (pila de Hoy)', tab: 'today', abrir: '#view .pila [data-action=pay]', llenar: null, btn: '#sheet [data-action=pay-confirm]', espera: { pagos: 1 } },
    { n: 'Ya pagué con monto a medias → ¿Pagaste todo? «Sí»', tab: 'today', abrir: '#view .pila [data-action=pay]', llenar: async () => { const v = await pg.inputValue('#pTotal'); const n = Math.round(+v.replace(/\D/g, '') * 0.6); await pg.fill('#pTotal', String(n)); }, btn: '#sheet [data-action=pay-confirm]', luego: '#sheet [data-action=pay-all][data-v="1"]', espera: { pagos: 1 } },
    { n: 'Pago extra', tab: 'today', abrir: () => pg.evaluate(() => shExtra()), llenar: async () => { await pg.fill('#xAmt', '20000'); }, btn: '#sheet [data-action=extra-confirm]', espera: { pagos: 1 } },
    { n: 'Agregué al ahorro', tab: 'progress', abrir: '#view [data-action=fund][data-k=add]', llenar: async () => { await pg.fill('#fAmt', '15000'); }, btn: '#sheet [data-action=fund-save]', espera: { fl: 1 } },
    { n: 'Usé del ahorro', tab: 'progress', abrir: '#view [data-action=fund][data-k=use]', llenar: async () => { await pg.fill('#fAmt', '1000'); }, btn: '#sheet [data-action=fund-save]', espera: { fl: 1 } },
  ];
  const out = [];
  for (const c of CASOS) for (const modo of ['dblclick', 'tap2', 'tap2lento', 'click2']) {
    await base(c.tab); const e0 = errores.length;
    if (typeof c.abrir === 'string') await pg.click(c.abrir); else await c.abrir(); await pg.waitForTimeout(700);
    if (c.llenar) await c.llenar();
    const a = await pg.evaluate(CUENTA);
    if (c.luego) { await pg.click(c.btn); await pg.waitForTimeout(600); await toque(c.luego, modo); } else await toque(c.btn, modo);
    await pg.waitForTimeout(1500);
    const b = await pg.evaluate(CUENTA), st = await pg.evaluate(ESTADO);
    const d = { pagos: b.pagos - a.pagos, fl: b.fl - a.fl };
    const mal = Object.entries(c.espera).filter(([k, v]) => d[k] !== v).map(([k, v]) => k + ' +' + d[k] + ' (esperado +' + v + ')');
    if (errores.length > e0) mal.push('errores: ' + errores.slice(e0).join(' | '));
    out.push({ caso: c.n, modo, d, hoja: st.hoja, conf: st.conf, mal });
    console.log(c.n, '|', modo, '|', JSON.stringify(d), '| hoja abierta:', st.hoja || '-', st.conf ? '| confirmación abierta' : '', mal.length ? '  <<< ' + mal.join('; ') : '');
  }
  require('fs').writeFileSync(__dirname + '/doble.json', JSON.stringify(out, null, 1)); console.log('casos', out.length, 'con falla', out.filter(x => x.mal.length).length, 'errores', errores.length);
  await br.close(); })();
