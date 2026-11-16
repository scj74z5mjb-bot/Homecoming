// C2 · «Siguiente paso» del ahorro: la meta se redondea al colón más cercano y «Te faltan» hacia arriba: Tenés + Te faltan ≠ la meta que se ve.
// Ejemplo «base» (lo básico ₡800,000, meta de tres meses ₡2,400,000) con el ahorro en ₡1,800,000.60: «Tenés hoy» redondea (₡1,800,001) y «Te faltan» va hacia arriba (₡600,000).
// Barrido: lo básico de ₡100,000 a ₡1,500,000 (de ₡1,000 en ₡1,000), con ahorro entero y con céntimos.
// Uso: NODE_PATH=$(npm root -g) node repro-ahorro.cjs   (MUTANTE=1: «Te faltan» = meta que se ve − tenés que se ve, en una copia; el chequeo tiene que pasar)
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
let APP = process.env.APP || '/home/user/Homecoming/app/index.html'; const OUT = process.env.OUT || __dirname;
if (process.env.MUTANTE) { const src = fs.readFileSync(APP, 'utf8'), a = 'const miss=Math.ceil(nxt[0]-f);'; if (src.split(a).length !== 2) throw new Error('no calza');
  APP = path.join(__dirname, '.mut-ahorro.html'); fs.writeFileSync(APP, src.replace(a, 'const miss=Math.ceil(nxt[0])-Math.round(f);')); process.on('exit', () => { try { fs.unlinkSync(APP); } catch (e) {} }); }
(async () => {
  const br = await chromium.launch(); const ctx = await br.newContext({ viewport: { width: 440, height: 956 }, deviceScaleFactor: 1, serviceWorkers: 'block', reducedMotion: 'reduce', locale: 'es-CR', timezoneId: 'America/Costa_Rica' });
  const pg = await ctx.newPage(); const errs = []; pg.on('pageerror', e => errs.push(e.message));
  await pg.clock.setFixedTime(new Date('2026-11-14T10:00:00-06:00'));
  const listo = () => pg.waitForFunction(() => typeof render === 'function' && typeof loadDemo === 'function', null, { timeout: 30000 });
  await pg.goto('file://' + APP); await listo();
  await pg.evaluate(() => { loadDemo('base'); S.toured = true; S.fund.balance = 1800000.60; S.fund.log = [{ id: 'f1', date: '2026-09-24', amount: 1800000.60 }]; save(true); });
  await pg.goto('about:blank'); await pg.goto('file://' + APP); await listo(); await pg.waitForTimeout(600);
  await pg.click('nav [data-action=tab][data-tab=progress]'); await pg.waitForTimeout(800);
  const prog = await pg.evaluate(() => ({ fondo: document.querySelector('#fundTop .big').textContent, faltan: document.querySelector('#savNext .val').textContent }));
  await pg.click('#view [data-action=sav-next]'); await pg.waitForTimeout(900);
  const hoja = await pg.evaluate(() => ({ titulo: document.querySelector('#sheetT').textContent, meta: document.querySelector('#sheetBody .big').textContent, filas: [...document.querySelectorAll('#snRows .runway')].map(r => [r.querySelector('span').textContent, r.querySelector('strong').textContent]) }));
  await pg.screenshot({ path: path.join(OUT, 'C2-ahorro-hoja.png') });
  const m = s => +String(s).replace(/[^\d.]/g, '');
  // barrido: lo básico entero, ahorro ₡0 y ahorro entero al azar (semilla fija), lo que se ve en la hoja
  const barrido = await pg.evaluate(() => { let a = 77; const R = () => { a = (a * 1103515245 + 12345) % 2147483648; return a / 2147483648; };
    let n = 0, mal = 0, malF = 0, nF = 0, ej = null; const mo = s => +String(s).replace(/[^\d.]/g, '');
    for (let e = 100000; e <= 1500000; e += 1000) { for (const f of [Math.round(R() * e * 3), Math.round(R() * e * 3 * 100) / 100]) { S.essentials = e; S.fund.balance = f; const st = savNext(); if (!st || !st.miss) continue;
      const metaVe = mo(money(st.amt)), tenVe = mo(money(f)), falVe = mo(money(st.miss));
      if (Number.isInteger(f)) { n++; if (tenVe + falVe !== metaVe) { mal++; ej = ej || { e, f, meta: money(st.amt), tenes: money(f), faltan: money(st.miss) }; } } else { nF++; if (tenVe + falVe !== metaVe) malF++; } } }
    return { ahorroEntero: n, distintosEntero: mal, ahorroConCentimos: nF, distintosConCentimos: malF, ejemplo: ej }; }).catch(e => ({ error: String(e) }));
  const r = { prog, hoja, cuenta: { meta: m(hoja.meta), tenes: m(hoja.filas[0][1]), faltan: m(hoja.filas[1][1]), suma: m(hoja.filas[0][1]) + m(hoja.filas[1][1]), progresoFaltan: m(prog.faltan) }, barrido, errores: errs };
  console.log(JSON.stringify(r, null, 1)); await br.close();
})();
