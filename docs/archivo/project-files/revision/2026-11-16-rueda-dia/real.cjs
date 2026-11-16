// Revisión 16 nov: el día elegido sobrevive al cambio de tema por el camino real (el teléfono pasa a oscuro con el tema
// «Automático»: matchMedia → keepView), en la bienvenida (#onbDay) y en Armá tu plan (#wDue), y Armá tu plan lee ese día.
// Uso: node real.cjs <árbol con app/>. Sale con 1 si falla algo.
const { chromium } = require('playwright'); const path = require('path');
const APP = 'file://' + path.resolve(process.argv[2], 'app/index.html');
(async () => {
  const b = await chromium.launch({ executablePath: process.env.CHROME }); const out = {}; let ok = true;
  const nueva = async () => { const c = await b.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: 'block', reducedMotion: 'reduce', colorScheme: 'light' });
    const p = await c.newPage(); const err = []; p.on('pageerror', e => err.push(e.message));
    await p.clock.setFixedTime(new Date('2026-11-14T10:00:00-06:00')); await p.goto(APP); await p.waitForFunction(() => typeof loadDemo === 'function'); return { c, p, err }; };
  { // bienvenida
    const { c, p, err } = await nueva();
    await p.evaluate(() => { S.theme = 'auto'; applyTheme(); Object.assign(onbData, { debt: 5000000, sal: 500000, day: '' }); onbStep = 4; render(); }); await p.waitForTimeout(300);
    await p.selectOption('#onbDay', '15'); const antes = await p.evaluate(() => document.documentElement.classList.contains('light'));
    await p.emulateMedia({ colorScheme: 'dark' }); await p.waitForTimeout(400);
    const r = await p.evaluate(() => { const e = document.getElementById('onbDay'); return { oscuro: !document.documentElement.classList.contains('light'), tag: e && e.tagName, v: e && e.value }; });
    out.bienvenida = { claro_antes: antes, ...r, err }; ok = ok && antes && r.oscuro && r.tag === 'SELECT' && r.v === '15' && !err.length; await c.close();
  }
  { // Armá tu plan
    const { c, p, err } = await nueva();
    await p.evaluate(() => { loadDemo('base'); S.toured = true; S.theme = 'auto'; save(); applyTheme(); tab = 'today'; render(); wizOpen(); }); await p.waitForTimeout(500);
    for (let i = 0; i < 4 && !(await p.evaluate(() => !!document.getElementById('wDue'))); i++) {
      const bt = await p.$('#view [data-action=wiz-next]:visible, #view [data-action=wiz-new]:visible, #view [data-action=wiz-add-open]:visible'); if (!bt) break; await bt.click(); await p.waitForTimeout(400); }
    await p.fill('#wName', 'Prueba'); for (const id of ['wBal', 'wMin']) if (await p.$('#' + id)) await p.fill('#' + id, id === 'wBal' ? '300000' : '15000');
    await p.selectOption('#wDue', '30');
    await p.emulateMedia({ colorScheme: 'dark' }); await p.waitForTimeout(400);
    const r = await p.evaluate(() => { const e = document.getElementById('wDue'); const w = wizRead(); return { oscuro: !document.documentElement.classList.contains('light'), tag: e && e.tagName, v: e && e.value, nombre: (document.getElementById('wName') || {}).value, lee_due: w && w.d ? w.d.due : null, lee_err: w && w.err || null }; });
    out.arma = { ...r, err }; ok = ok && r.oscuro && r.tag === 'SELECT' && r.v === '30' && r.lee_due === 30 && !err.length; await c.close();
  }
  await b.close(); console.log(JSON.stringify(out)); process.exit(ok ? 0 : 1);
})();
