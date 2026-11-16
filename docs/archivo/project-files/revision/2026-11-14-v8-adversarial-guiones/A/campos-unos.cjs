// ¿Los campos de monto que se achican con canvas (capa v8: 01-corredor.js:86 «Ya pagué», 07-bienvenida.js:37) cortan cifras con muchos «1»?
// Escribe con el teclado (type) montos con muchos «1» y con «8» del mismo largo, y mide si el texto del campo cabe (scrollWidth ≤ clientWidth).
const L = require('./lib.cjs');
const W = (process.env.ANCHOS || '320,390').split(',').map(Number), ALTO = { 320: 568, 390: 844, 440: 956 };
const MONTOS = (process.env.MONTOS || '1111111,8888888,11111111,88888888,111111111,888888888').split(',');
(async () => { const br = await L.chromium.launch(); const out = [];
  for (const w of W) { const pg = await L.abrir(br, { w, h: ALTO[w] }); const snap = await L.sembrar(pg, 'base');
    const medir = sel => pg.evaluate(sel => { const i = document.querySelector(sel); if (!i) return null; return { v: i.value, fs: getComputedStyle(i).fontSize, sw: i.scrollWidth, cw: i.clientWidth, cabe: i.scrollWidth <= i.clientWidth + 1 }; }, sel);
    for (const m of MONTOS) {
      // «Ya pagué» (Hoy)
      await L.restaurar(pg, snap); await L.irTab(pg, 'today'); await pg.evaluate(() => [...document.querySelectorAll('#view .pila [data-action=pay]')].find(e => e.checkVisibility()).click()); await pg.waitForTimeout(600);
      await pg.fill('#pTotal', ''); await pg.type('#pTotal', m, { delay: 15 }); await pg.waitForTimeout(300); await pg.evaluate(() => document.activeElement.blur()); await pg.waitForTimeout(300);
      out.push({ w, campo: 'Ya pagué #pTotal', m, ...(await medir('#pTotal')) });
      // bienvenida: ¿Cuánto debés?
      await pg.goto('file://' + L.APP); await pg.evaluate(() => localStorage.clear()); await pg.reload(); await L.listo(pg); await pg.waitForTimeout(600);
      const sig = async () => { await pg.evaluate(() => [...document.querySelectorAll('#view [data-action=onb-next]')].find(b => b.checkVisibility()).click()); await pg.waitForTimeout(400); };
      await sig(); await sig(); await pg.type('#onbIn', m, { delay: 15 }); await pg.waitForTimeout(300);
      out.push({ w, campo: 'bienvenida #onbIn (deuda)', m, ...(await medir('#onbIn')) });
    }
    await pg._ctx.close(); }
  for (const o of out) console.log((o.cabe ? '   ' : '!! ') + JSON.stringify(o));
  await br.close(); })();
