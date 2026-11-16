// Arreglo de un error (16 nov; lo halló Diseño, NOTAS-pro.md hallazgo aparte 2): «Cuánto va a cada grupo», la hoja que se abre al tocar
// «Activar el PRO», cortaba los nombres de los grupos («C», «C…», «Gu…»). bgNameFit (spec 6aw.2 d) mide el texto y le suma 2 px; la hoja de la
// v8 le pone a los campos 16 px de relleno a cada lado y 1 px de borde, así que al campo le faltaban 34 px.
// Qué mide, entrando por el camino de verdad (Tu plata › el PRO › «Activar el PRO»), a 440, 390 y 320, de día y de noche, ES y EN:
//  · cada nombre de fábrica cabe entero: el ancho del campo ≥ texto (con la misma letra) + relleno + borde;
//  · el lápiz queda a la derecha del campo, sin taparlo, y el campo no se sale de su fila;
//  · control: un nombre de 30 letras no se sale de la fila (ahí sí puede cortar con «…», como antes);
//  · control: con el foco, el campo ocupa la fila (la regla :focus de la v7).
// Uso (desde pruebas/): NODE_PATH=$(npm root -g) node v8/nombre-grupo.cjs   · APP= otra index.html · MUTANTE=1 apaga el arreglo (tiene que fallar)
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
const CHROME = process.env.CHROME || '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome';
const fallas = []; let casos = 0;
const ok = (c, m) => { casos++; if (!c) fallas.push(m); };
const MEDIR = () => [...document.querySelectorAll('#sheetBody .bg-name')].map(e => {
  const c = getComputedStyle(e), s = document.createElement('span');
  s.style.cssText = 'position:absolute;left:-9999px;top:0;visibility:hidden;white-space:pre';
  ['fontStyle', 'fontWeight', 'fontSize', 'fontFamily', 'letterSpacing', 'fontVariantNumeric'].forEach(k => s.style[k] = c[k]);
  s.textContent = e.value || e.placeholder; document.body.appendChild(s); const tw = s.getBoundingClientRect().width; s.remove();
  const caja = parseFloat(c.paddingLeft) + parseFloat(c.paddingRight) + parseFloat(c.borderLeftWidth) + parseFloat(c.borderRightWidth);
  const r = e.getBoundingClientRect(), fila = e.closest('.bg-nr').getBoundingClientRect(), pen = e.parentElement.querySelector('.bg-pen');
  const p = pen && pen.getBoundingClientRect();
  return { txt: e.value || e.placeholder, w: +r.width.toFixed(1), necesita: +(tw + caja).toFixed(1), caja,
    penDer: p ? p.left >= r.right - 0.5 : null, dentro: r.left >= fila.left - 0.5 && r.right <= fila.right + 0.5 && r.right <= innerWidth };
});

(async () => {
  if (!fs.existsSync(APP)) { console.log('no está ' + APP); process.exit(1); }
  const br = await chromium.launch({ executablePath: CHROME }); const R = {};
  for (const lang of ['es', 'en']) for (const W of [440, 390, 320]) for (const tema of ['light', 'dark']) {
    const et = `${lang}_${W}_${tema}`;
    const ctx = await br.newContext({ serviceWorkers: 'block', viewport: { width: W, height: 900 }, colorScheme: tema }); const pg = await ctx.newPage();
    const err = []; pg.on('pageerror', e => err.push(String(e.message).slice(0, 160)));
    await pg.clock.setFixedTime(new Date('2026-11-16T10:00:00-06:00'));
    await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof loadDemo === 'function');
    if (process.env.MUTANTE === '1') await pg.evaluate(() => { window.__v8NombreGrupo = false; });
    await pg.evaluate(([l, th]) => { loadDemo('base'); S.onboarded = true; S.toured = true; S.lang = l; S.theme = th;
      S.tips = { today: 1, debts: 1, savings: 1, money: 1, progress: 1 }; delete S.pro; save(true); tab = 'savings'; render(); shPro(); }, [lang, tema]);
    await pg.waitForTimeout(600);
    await pg.click('#sheet [data-action=pf-toggle]');   // «Activar el PRO»
    await pg.waitForFunction(() => document.querySelectorAll('#sheetBody .bg-name').length === 5, null, { timeout: 4000 }).catch(() => {});
    await pg.waitForTimeout(700);
    const L = await pg.evaluate(MEDIR); R[et] = L;
    ok(L.length === 5, `${et}: «Cuánto va a cada grupo» no abrió con 5 nombres (${L.length})`);
    for (const x of L) {
      ok(x.w >= x.necesita - 0.5, `${et}: «${x.txt}» cortado: el campo mide ${x.w} y el nombre pide ${x.necesita}`);
      ok(x.penDer === true, `${et}: el lápiz tapa «${x.txt}»`); ok(x.dentro, `${et}: «${x.txt}» se sale de su fila`);
    }
    // control: con el foco el campo ocupa la fila
    const f = await pg.evaluate(() => { const e = document.querySelector('#sheetBody .bg-name'); e.focus(); const r = e.getBoundingClientRect(), fi = e.closest('.bg-nr').getBoundingClientRect(); return { w: r.width, fila: fi.width }; });
    ok(f.w >= f.fila - 1, `${et}: con el foco el campo no ocupa la fila (${f.w} de ${f.fila})`);
    // control: un nombre de 30 letras se queda en su fila
    await pg.fill('#sheetBody .bg-name', 'Comida de la casa y del super');   // 29 letras
    await pg.evaluate(() => document.activeElement.blur()); await pg.waitForTimeout(150);
    const lg = (await pg.evaluate(MEDIR))[0]; R[et + '_largo'] = lg;
    ok(lg.dentro && lg.penDer === true, `${et}: un nombre largo se sale de su fila o queda bajo el lápiz`);
    ok(err.length === 0, `${et}: errores de consola ${JSON.stringify(err)}`);
    await ctx.close();
  }
  await br.close();
  console.log(JSON.stringify(R, null, 1));
  console.log(`nombre-grupo: ${casos - fallas.length} de ${casos}`); fallas.forEach(f => console.log('FALLA ' + f));
  process.exit(fallas.length ? 1 : 0);
})();
