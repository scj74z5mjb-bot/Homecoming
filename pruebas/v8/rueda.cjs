// spec 6v8.23 (Wil, tarjeta G): el día del mes es una lista del 1 al 31 (en el iPhone, la rueda) en la bienvenida, Ajustes,
// la hoja de una deuda y Armá tu plan. Mide a 9 anchos, de día y de noche (ES):
//  1. bienvenida: #onbDay es una lista; vacía al llegar; mismo alto que el monto; dentro de la pantalla; elegir 15 y seguir
//     guarda «15»; sin elegir, sale day_range (6bu.19, antes wz_err_due) y no avanza;
//  2. Ajustes › «Día de pago»: lista sin fila vacía con el día guardado; guardar sin tocar no cambia; elegir 5 guarda 5;
//  3. hoja de una deuda: lista con fila vacía y el día de la deuda; elegir 12 y guardar deja due 12;
//  4. Armá tu plan: #wDue es una lista con fila vacía, dentro de la pantalla.
// MUTANTE=1 apaga la capa: tiene que fallar.  Uso (desde pruebas/): node v8/rueda.cjs
'use strict';
const { chromium } = require('playwright'); const path = require('path');
const APP = 'file://' + path.resolve(__dirname, '../../app/index.html');
const ALTO = { 320: 568, 360: 780, 375: 812, 390: 844, 393: 852, 402: 874, 414: 896, 430: 932, 440: 956 };
const ANCHOS = (process.env.ANCHOS || Object.keys(ALTO).join(',')).split(',').map(Number);
const INFO = id => { const e = document.getElementById(id); if (!e) return null; const r = e.getBoundingClientRect();
  return { tag: e.tagName, v: e.value, n: e.options ? e.options.length : 0, vacia: !!(e.options && e.options[0] && e.options[0].value === ''), x: r.left, r: r.right, y: r.top, b: r.bottom, h: r.height, W: innerWidth, H: innerHeight, vis: e.checkVisibility() }; };
(async () => {
  const b = await chromium.launch({ executablePath: process.env.CHROME || undefined });
  let bien = 0, total = 0; const fallas = [];
  const ver = (n, ok, dato) => { total++; if (ok) bien++; else { fallas.push(n); console.log('✗ ' + n + ' · ' + JSON.stringify(dato)); } };
  const dentro = r => r && r.x >= -.5 && r.r <= r.W + .5;
  for (const w of ANCHOS) for (const th of ['light', 'dark']) {
    const k = `${w} ${th}`;
    const c = await b.newContext({ viewport: { width: w, height: ALTO[w] }, serviceWorkers: 'block', reducedMotion: 'reduce' });
    const p = await c.newPage(); const err = []; p.on('pageerror', e => err.push(e.message));
    if (process.env.MUTANTE === '1') await p.addInitScript(() => { Object.defineProperty(window, '__v8Rueda', { get: () => false, set: () => {}, configurable: true }); });
    await p.clock.setFixedTime(new Date('2026-11-14T10:00:00-06:00'));
    await p.goto(APP); await p.waitForFunction(() => typeof render === 'function' && typeof loadDemo === 'function');
    // 1. bienvenida
    await p.evaluate(th => { S.theme = th; applyTheme(); Object.assign(onbData, { debt: 5000000, sal: 500000, day: '' }); onbStep = 4; render(); }, th);
    await p.waitForTimeout(300);
    let d = await p.evaluate(INFO, 'onbDay'), m = await p.evaluate(INFO, 'onbIn');
    ver(`${k} bienvenida: lista vacía al llegar`, d && d.tag === 'SELECT' && d.v === '' && d.vacia && d.n === 32, d);
    ver(`${k} bienvenida: mismo alto que el monto y dentro de la pantalla`, d && m && Math.abs(d.h - m.h) <= 1 && dentro(d) && d.vis, { d, m });
    let r = await p.evaluate(() => { onbNext(); return { paso: onbStep, err: ($('onbErr') || {}).textContent || '' }; });
    ver(`${k} bienvenida: sin elegir, el error de siempre y no avanza`, r.paso === 4 && r.err === (await p.evaluate(() => t('day_range'))), r);
    if (d && d.tag === 'SELECT') await p.selectOption('#onbDay', '15'); else await p.fill('#onbDay', '15');
    r = await p.evaluate(() => { onbNext(); return { paso: onbStep, dia: onbData.day }; });
    ver(`${k} bienvenida: elegir 15 guarda «15» y sigue`, r.dia === '15' && r.paso !== 4, r);
    // 2. Ajustes › Día de pago
    await p.evaluate(th => { loadDemo('base'); S.toured = true; S.theme = th; S.payday = 30; save(true); applyTheme(); render(true); shSetField('pay'); }, th);
    await p.waitForTimeout(500);
    d = await p.evaluate(INFO, 'sPay');
    ver(`${k} Ajustes: lista sin fila vacía con el 30`, d && d.tag === 'SELECT' && d.v === '30' && !d.vacia && d.n === 31 && dentro(d) && d.vis, d);
    r = await p.evaluate(() => { const s = document.querySelector('#sheet [data-action=set-save]'); if (s) s.click(); return S.payday; });
    ver(`${k} Ajustes: guardar sin tocar deja el 30`, r === 30, r);
    // 800 ms: el seguro del doble clic (6v8.19) frena un segundo «Guardar» igual antes de 700 ms
    await p.evaluate(() => shSetField('pay')); await p.waitForTimeout(800);
    if (d && d.tag === 'SELECT') await p.selectOption('#sPay', '5'); else await p.fill('#sPay', '5');
    r = await p.evaluate(() => { document.querySelector('#sheet [data-action=set-save]').click(); return S.payday; });
    ver(`${k} Ajustes: elegir 5 guarda 5`, r === 5, r);
    await p.evaluate(() => closeSheet(true)); await p.waitForTimeout(300);
    // 3. hoja de una deuda
    const id = await p.evaluate(() => { const x = S.debts.find(z => z.type !== 'cuotas') || S.debts[0]; x.due = 20; save(true); shDebt(x.id); return x.id; });
    await p.waitForTimeout(500);
    d = await p.evaluate(INFO, 'dDue');
    ver(`${k} deuda: lista con fila vacía y el 20`, d && d.tag === 'SELECT' && d.v === '20' && d.vacia && d.n === 32 && dentro(d) && d.vis, d);
    if (d && d.tag === 'SELECT') await p.selectOption('#dDue', '12'); else await p.fill('#dDue', '12');
    r = await p.evaluate(id => { document.querySelector('#sheet [data-action=debt-save]').click(); return S.debts.find(z => z.id === id).due; }, id);
    ver(`${k} deuda: elegir 12 y guardar deja 12`, r === 12, r);
    await p.evaluate(() => closeSheet(true)); await p.waitForTimeout(300);
    // 4. Armá tu plan
    await p.evaluate(() => { tab = 'today'; render(); wizOpen(); }); await p.waitForTimeout(500);
    for (let i = 0; i < 3 && !(await p.evaluate(() => !!document.getElementById('wDue'))); i++) {
      const bt = await p.$('#view [data-action=wiz-next]:visible, #view [data-action=wiz-new]:visible, #view [data-action=wiz-add-open]:visible'); if (!bt) break; await bt.click(); await p.waitForTimeout(400); }
    d = await p.evaluate(INFO, 'wDue');
    ver(`${k} Armá tu plan: #wDue es una lista con fila vacía, dentro de la pantalla`, d && d.tag === 'SELECT' && d.vacia && d.n === 32 && dentro(d), d);
    // 5. redibujar (cambiar el tema pasa por keepView) no pierde el día elegido
    if (d && d.tag === 'SELECT') await p.selectOption('#wDue', '30');
    r = await p.evaluate(() => { keepView(() => { applyTheme(); render(true); }); const e = document.getElementById('wDue'); return e ? e.tagName + ':' + e.value : null; });
    ver(`${k} Armá tu plan: al redibujar sigue el 30`, r === 'SELECT:30', r);
    // 6. «¿Salir sin guardar?»: cambiar el día en la hoja cuenta como cambio (shTyped)
    await p.evaluate(() => { wizClose && wizClose(); }).catch(() => {});
    await p.evaluate(() => shSetField('pay')); await p.waitForTimeout(400);
    r = await p.evaluate(() => { const a = Object.keys(shTyped()); const e = document.getElementById('sPay'); if (e && e.tagName === 'SELECT') { e.value = e.value === '7' ? '8' : '7'; } return [a, Object.keys(shTyped())]; });
    ver(`${k} Ajustes: sin tocar no hay cambio; con otro día, sí (sPay)`, r[0].indexOf('sPay') < 0 && r[1].indexOf('sPay') >= 0, r);
    await p.evaluate(() => closeSheet(true)); await p.waitForTimeout(200);
    ver(`${k} sin errores`, !err.length, err.slice(0, 2));
    await c.close();
  }
  await b.close();
  console.log(`\n${bien} de ${total}${process.env.MUTANTE ? ' (MUTANTE=1)' : ''} · el día del mes con la rueda en los cuatro lugares (spec 6v8.23)`);
  process.exit(fallas.length ? 1 : 0);
})();
