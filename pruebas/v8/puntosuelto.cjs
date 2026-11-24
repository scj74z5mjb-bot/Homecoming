// spec 6v8.71 (K132, arreglo de error; hallazgo de Diseño del 24 nov, pasado por el coordinador): en Deudas, la fila de la deuda de la bienvenida
// («Faltan de anotar») sin día guardado (sinDia, 6v8.56) y sin lo de más decía «Este mes ₡32,456 ·» con un punto suelto al final: payWord da vacío
// y sinDia quita el día, pero la capa 18 (v8/js/18-camino.js) siempre ponía « ·». Ahora dice «Este mes ₡32,456» (rc_month_amt, sin texto nuevo).
// Controles: las demás filas, letra por letra iguales a la app con el arreglo apagado (window.__v8PuntoSuelto = false), con su « ·»; con un día
// guardado (dueOk) la fila de la bienvenida sigue con « · toca pagar el …» igual que antes.
// Persona nueva por onbFinish() (como v8/dia15.cjs) + una deuda anotada + el plan listo; Deudas por el toque de la pestaña.
// 440/390/320, día y noche, ES y EN, con y sin lo de más. Uso, desde pruebas/: CHROME=… NODE_PATH=$(npm root -g) node v8/puntosuelto.cjs  (APP=otra/index.html)
// MUTANTE=1 el arreglo apagado: tiene que fallar. Sale con 1 si algo falla.
const { chromium } = require('playwright'); const path = require('path');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
const MUT = process.env.MUTANTE || '';
const fallas = []; let casos = 0; const ok = (c, m) => { casos++; if (!c) fallas.push(m); };

async function abrir(br, { W, tema, lang, extra, off, dia }) {
  const ctx = await br.newContext({ viewport: { width: W, height: W === 320 ? 568 : 956 }, colorScheme: tema, serviceWorkers: 'block', reducedMotion: 'reduce', locale: 'es-CR', timezoneId: 'America/Costa_Rica' });
  await ctx.addInitScript(off => { if (off) window.__v8PuntoSuelto = false; }, !!off);
  const pg = await ctx.newPage(); pg._err = []; pg.on('pageerror', e => pg._err.push(String(e).slice(0, 200)));
  pg.on('console', m => { if (m.type() === 'error') pg._err.push(m.text().slice(0, 200)); });
  await pg.clock.setFixedTime(new Date('2026-11-24T10:00:00-06:00'));
  await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof onbFinish === 'function', null, { timeout: 20000 });
  await pg.evaluate(([lang, tema, extra, dia]) => { S.lang = lang; S.theme = tema; onbData.debt = 570000; onbData.pay = 50000; onbData.sal = 520000; onbData.hw = 40; onbData.day = '30'; onbData.name = 'Dani'; onbFinish();
    if (dia) { const o = S.debts.find(d => isOnbDebt(d)); o.dueOk = true; o.due = 12; }
    S.debts.push({ id: 'dx', name: 'Tarjeta', type: 'card', balance: 200000, apr: 36, min: 20000, due: 8 });
    S.budget = S.debts.reduce((a, d) => a + d.min, 0) + extra; S.planDone = true; save(); }, [lang, tema, extra, dia]);
  await pg.reload(); await pg.waitForTimeout(1200); await pg.addStyleTag({ content: '#toast{display:none!important}' });
  for (let i = 0; i < 3; i++) { const sk = pg.locator('[data-action="tour-skip"]').filter({ visible: true }); if (!(await sk.count())) break; await sk.first().click(); await pg.waitForTimeout(700); }   // el recorrido de Hoy, por «Saltar»
  await pg.locator('nav [data-action=tab][data-tab=debts]').first().click(); await pg.waitForTimeout(900);
  for (let i = 0; i < 3; i++) { const sk = pg.locator('[data-action="tour-skip"]').filter({ visible: true }); if (!(await sk.count())) break; await sk.first().click(); await pg.waitForTimeout(700); }
  return pg;
}
const LEER = () => [...document.querySelectorAll('#view .rc-ruta .row-btn')].map(b => { const d = S.debts.find(x => x.id === b.dataset.id) || {}, sm = b.querySelector('small.rc-linea-chica'), pt = b.querySelector('.rc-pt');
  return { id: d.id, onb: isOnbDebt(d), sinDia: sinDia(d), linea: sm ? sm.innerText.replace(/\s+/g, ' ').trim() : null, punto: !!pt && getComputedStyle(pt).display !== 'none',
    fuera: b.getBoundingClientRect().right > innerWidth + 0.5 }; });

(async () => {
  const br = await chromium.launch({ executablePath: process.env.CHROME || undefined });
  for (const W of [440, 390, 320]) for (const tema of ['light', 'dark']) for (const lang of ['es', 'en']) for (const extra of [0, 20000]) {
    const k = `${W} ${tema} ${lang} lo de más ${extra}`;
    const ref = await abrir(br, { W, tema, lang, extra, off: true }), pg = await abrir(br, { W, tema, lang, extra, off: MUT === '1' });
    const a = await ref.evaluate(LEER), b = await pg.evaluate(LEER);
    const est = await pg.evaluate(() => { const o = S.debts.find(d => isOnbDebt(d)), f = document.querySelector(`#view .rc-ruta .row-btn[data-id="${CSS.escape(o.id)}"] .rc-este-mes`); return f ? f.innerText.replace(/\s+/g, ' ').trim() : null; });
    const ob = b.find(x => x.onb), oa = a.find(x => x.onb);
    ok(!!ob && ob.sinDia, `${k}: no está la fila de la bienvenida sin día`);
    ok(!!oa && /·$/.test(oa.linea || ''), `${k}: control, con el arreglo apagado no sale el punto suelto («${oa && oa.linea}»)`);
    ok(!!ob && !/·$/.test(ob.linea || '') && !ob.punto, `${k}: la fila de la bienvenida dice «${ob && ob.linea}»`);
    ok(!!ob && ob.linea === est && /^(Este mes|This month) ₡[\d,]+$/.test(ob.linea), `${k}: la fila de la bienvenida no es «Este mes {amt}» sola: «${ob && ob.linea}»`);
    for (const x of b.filter(x => !x.onb)) { const y = a.find(z => z.id === x.id);
      ok(!!y && y.linea === x.linea && x.punto === y.punto, `${k}: la fila ${x.id} cambió: «${x.linea}» contra «${y && y.linea}»`); }
    ok(b.every(x => !x.fuera), `${k}: una fila se sale a lo ancho`);
    ok(pg._err.length === 0 && ref._err.length === 0, `${k}: consola ${pg._err.concat(ref._err).slice(0, 2).join(' / ')}`);
    await ref.context().close(); await pg.context().close();
  }
  // control: con un día guardado (dueOk), la fila de la bienvenida sigue con « · toca pagar el 12» como antes
  for (const lang of ['es', 'en']) { const k = `390 control con día ${lang}`;
    const ref = await abrir(br, { W: 390, tema: 'light', lang, extra: 0, dia: true, off: true }), pg = await abrir(br, { W: 390, tema: 'light', lang, extra: 0, dia: true, off: MUT === '1' });
    const a = (await ref.evaluate(LEER)).find(x => x.onb), b = (await pg.evaluate(LEER)).find(x => x.onb);
    ok(!!a && !!b && !b.sinDia && a.linea === b.linea && /12/.test(b.linea), `${k}: «${b && b.linea}» contra «${a && a.linea}»`);
    await ref.context().close(); await pg.context().close(); }
  await br.close();
  console.log(`${casos - fallas.length} de ${casos} comprobaciones pasan` + (MUT ? ` (MUTANTE=${MUT})` : ''));
  fallas.slice(0, 20).forEach(f => console.log(' - ' + f)); process.exit(fallas.length ? 1 : 0);
})().catch(e => { console.log('ERR', String(e && e.stack || e).slice(0, 600)); process.exit(1); });
