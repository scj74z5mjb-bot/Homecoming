// Arreglo de un error (16 nov; K109, lo halló Diseño, NOTAS-pro.md hallazgo aparte 2; K110): «Cuánto va a cada grupo», la hoja que se abre al
// tocar «Activar el PRO», cortaba los nombres de los grupos («C», «C…», «Gu…»). El spec 6aw.2 d pide el nombre como texto gris, sin caja (sin
// borde y sin fondo); la regla general de campos de la v8 le puso caja y relleno, y bgNameFit mide solo el texto (+2 px): faltaban 34 px.
// Qué mide, entrando por el camino de verdad, a 440, 390 y 320, de día y de noche, ES y EN. Desde 6v8.45 (20 nov, sin PRO) el camino es Tu plata ›
// «Lo básico» › «Repartí lo básico en grupos ›» (antes: Tu plata › el PRO › «Activar el PRO», que ya no existe):
//  · 6aw.2 d: sin foco, el nombre va sin borde y sin fondo (texto gris);
//  · cada nombre de fábrica cabe entero: el ancho del campo ≥ texto (con la misma letra) + relleno + borde;
//  · el lápiz queda a la derecha del campo, sin taparlo, y el campo no se sale de su fila;
//  · control: un nombre de 30 letras no se sale de la fila (ahí sí puede cortar con «…», como antes);
//  · control: con el foco, el campo ocupa la fila (la regla :focus de la v7).
// Uso (desde pruebas/): NODE_PATH=$(npm root -g) node v8/nombre-grupo.cjs   · APP= otra index.html
//   MUTANTE=1 le vuelve a poner la caja de la regla general (el error del 16 nov) y MUTANTE=2 la caja con el ancho corregido: las dos tienen que fallar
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
  const sinCaja = (c.borderTopStyle === 'none' || parseFloat(c.borderTopWidth) === 0) && (c.backgroundColor === 'rgba(0, 0, 0, 0)' || c.backgroundColor === 'transparent') && c.backgroundImage === 'none';
  return { txt: e.value || e.placeholder, w: +r.width.toFixed(1), necesita: +(tw + caja).toFixed(1), caja, sinCaja,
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
    if (process.env.MUTANTE === '1' || process.env.MUTANTE === '2') await pg.evaluate(m => {
      const st = document.createElement('style');
      st.textContent = '#sheet #sheetBody input.bg-name:not(:focus){height:52px;padding:0 16px;border:1.5px solid var(--cr-field);border-radius:12px;background:var(--cr-block)}';
      document.head.appendChild(st);
      if (m === '2') { const f = bgNameFit; bgNameFit = function (el) { const r = f.apply(this, arguments); if (el && el.style.width && document.activeElement !== el) el.style.width = (parseFloat(el.style.width) + 35) + 'px'; return r; }; }
    }, process.env.MUTANTE);
    await pg.evaluate(([l, th]) => { loadDemo('base'); S.onboarded = true; S.toured = true; S.lang = l; S.theme = th;
      S.tips = { today: 1, debts: 1, savings: 1, money: 1, progress: 1 }; delete S.pro; save(true); tab = 'savings'; render(); }, [lang, tema]);
    await pg.waitForTimeout(600);
    await pg.evaluate(() => { const t = document.getElementById('toast'); if (t) t.style.display = 'none'; });
    await pg.click('#view [data-action="ess"]'); await pg.waitForTimeout(700);   // la fila «Lo básico» de Tu plata
    await pg.click('#sheetBody [data-tp-src*="bg-split"]');   // «Repartí lo básico en grupos ›» (6v8.45)
    await pg.waitForFunction(() => document.querySelectorAll('#sheetBody .bg-name').length === 5, null, { timeout: 4000 }).catch(() => {});
    await pg.waitForTimeout(700);
    const L = await pg.evaluate(MEDIR); R[et] = L;
    ok(L.length === 5, `${et}: «Cuánto va a cada grupo» no abrió con 5 nombres (${L.length})`);
    for (const x of L) {
      ok(x.sinCaja, `${et}: «${x.txt}» con caja (borde o fondo); 6aw.2 d lo pide como texto`);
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
