// Atacante C · el reloj pasa de un mes a otro con la app abierta: ¿la pestaña que está a la vista queda igual que al abrirla de nuevo ese día?
// Para cada semilla y cada pestaña: abre a las 23:59:30 del último día del mes, deja correr el reloj 90 s (pasa la medianoche), lee la pestaña;
// después recarga (mismo día nuevo) y la lee otra vez. Compara las cifras (montos, horas, %) en orden. Uso: NODE_PATH=$(npm root -g) node reloj.cjs  (N=12 FIN=2026-11-30)
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const APP = process.env.APP || '/home/user/Homecoming/app/index.html', GEN = fs.readFileSync(path.join(__dirname, 'gen.js'), 'utf8');
const N = +(process.env.N || 12), FINES = (process.env.FIN || '2026-11-30,2026-12-31,2027-02-28').split(',');
const cifras = s => (s.match(/[₡$][\d,.]+|\d[\d,]*\s?h\b|\d+%|\b\d+ (?:meses|months|mes|month)\b/g) || []).join(' | ');
(async () => {
  const br = await chromium.launch(); const out = { casos: 0, dif: [], errores: [] };
  for (const fin of FINES) for (let s = 1; s <= N; s++) for (const tb of ['today', 'debts', 'savings', 'progress']) {
    const ctx = await br.newContext({ viewport: { width: 440, height: 956 }, deviceScaleFactor: 1, serviceWorkers: 'block', reducedMotion: 'reduce', locale: 'es-CR', timezoneId: 'America/Costa_Rica' });
    const pg = await ctx.newPage(); pg.on('pageerror', e => out.errores.push(fin + ' ' + s + ' ' + tb + ': ' + e.message));
    const t0 = new Date(fin + 'T23:59:30-06:00');
    await pg.clock.install({ time: t0 });
    const listo = () => pg.waitForFunction(() => typeof render === 'function' && typeof loadDemo === 'function', null, { timeout: 30000 });
    await pg.goto('file://' + APP); await listo(); await pg.evaluate(GEN); await pg.evaluate(sd => window.__gen(sd, { lang: 'es' }), 500 + s);
    await pg.reload(); await listo(); await pg.clock.runFor(800);
    await pg.click(`nav [data-action=tab][data-tab=${tb}]`); await pg.clock.runFor(800);
    const antes = await pg.evaluate(() => ({ d: localISO(), v: document.querySelector('#view').innerText }));
    await pg.clock.runFor(90000);
    const abierta = await pg.evaluate(() => ({ d: localISO(), v: document.querySelector('#view').innerText }));
    await pg.reload(); await listo(); await pg.clock.runFor(800); await pg.click(`nav [data-action=tab][data-tab=${tb}]`); await pg.clock.runFor(800);
    const nueva = await pg.evaluate(() => ({ d: localISO(), v: document.querySelector('#view').innerText }));
    out.casos++; (out.todos = out.todos || []).push({ fin, seed: 500 + s, tab: tb, dias: [antes.d, abierta.d, nueva.d], cambio: cifras(antes.v) !== cifras(abierta.v), hoy: antes.v.slice(0, 60).replace(/\n/g, ' ') + ' → ' + abierta.v.slice(0, 60).replace(/\n/g, ' ') });
    const A = cifras(abierta.v), B = cifras(nueva.v);
    if (A !== B) out.dif.push({ fin, seed: 500 + s, tab: tb, dias: [antes.d, abierta.d, nueva.d], abierta: A, recargada: B, cambioAlPasar: cifras(antes.v) !== A });
    await ctx.close();
  }
  fs.writeFileSync(path.join(__dirname, 'reloj.json'), JSON.stringify(out, null, 1));
  console.log('casos', out.casos, 'distintos', out.dif.length, 'errores', out.errores.length);
  out.dif.slice(0, 8).forEach(d => console.log(JSON.stringify(d).slice(0, 700)));
  await br.close();
})();
