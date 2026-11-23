// Wil 23 nov 19:03:57Z («esto sigue sin estar centrado»; capa v8/css/63-cajita-centro.css) · las filas de cajitas (Hoy, Tu plata):
// sin la línea chica de abajo (.sub), el centro del rótulo y el del número a 1 px o menos; con .sub, el rótulo y la .sub en el mismo
// lugar que con la capa apagada. Ninguna fila cambia de alto. Persona nueva por onbFinish() y la misma con un pago (sale «N h menos»).
// 440/390/320, día y noche, ES y EN. Sale con 1 si algo falla. Uso (desde pruebas/): node v8/centro.cjs   (MUTANTE=1 apaga la capa → falla)
const { chromium } = require('playwright'); const path = require('path');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html'); const MUT = process.env.MUTANTE === '1';
const ALTO = { 320: 568, 390: 844, 440: 956 };
(async () => { const br = await chromium.launch({ executablePath: process.env.CHROME || undefined }); const fallas = []; let comprob = 0; const ok = (c, m) => { comprob++; if (!c) fallas.push(m); };
  const LEE = () => [...document.querySelectorAll('#view .cr-hoja .cajita')].filter(c => c.offsetParent).map(c => { const R = e => { if (!e) return null; const r = e.getBoundingClientRect(); return [r.top, r.bottom]; };
    const e = c.querySelector(':scope>.eyebrow'), n = c.querySelector(':scope>.num'), s = c.querySelector(':scope>.sub'); return { id: c.id || (e && e.textContent.trim().slice(0, 24)), sub: !!s, e: R(e), n: R(n), s: R(s), c: R(c) }; });
  for (const w of [440, 390, 320]) for (const th of ['light', 'dark']) for (const lang of ['es', 'en']) for (const pago of [false, true]) {
    const k = `${w} ${th} ${lang}${pago ? ' con pago' : ''}`; const ctx = await br.newContext({ viewport: { width: w, height: ALTO[w] }, serviceWorkers: 'block' }); const pg = await ctx.newPage(); const err = [];
    pg.on('pageerror', e => err.push(String(e.message).slice(0, 150)));
    await pg.addInitScript(() => { const F = new Date('2026-11-23T12:00:00-06:00').getTime(), O = Date; class D extends O { constructor(...a) { super(...(a.length ? a : [F])); } static now() { return F; } } window.Date = D; });
    await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof onbFinish === 'function', null, { timeout: 20000 });
    await pg.evaluate(([th, lang, pago]) => { S.lang = lang; onbData.debt = 570000; onbData.pay = 50000; onbData.sal = 520000; onbData.hw = 40; onbData.day = '30'; onbData.name = 'Dani'; onbFinish(); try { tourEnd(); } catch (e) {} S.toured = true; S.theme = th;
      if (pago) { const d = S.debts[0]; S.payments.push({ id: uid(), debt: d.id, date: '2026-11-20', total: 50000, interest: 0, ins: 0 }); d.balance -= 50000; } save(); applyTheme(); render(); }, [th, lang, pago]);
    for (const tb of ['today', 'savings']) {
      await pg.evaluate(tb => { tab = tb; render(); }, tb); await pg.waitForTimeout(1600);
      const apagar = v => pg.evaluate(v => { if (v) document.documentElement.dataset.cajitaCentro = 'no'; else delete document.documentElement.dataset.cajitaCentro; }, v);
      await apagar(true); await pg.waitForTimeout(50); const A = await pg.evaluate(LEE); await apagar(MUT); await pg.waitForTimeout(50); const B = await pg.evaluate(LEE);
      ok(B.length > 0, `${k} ${tb}: no hay filas de cajitas`);
      B.forEach((x, i) => { const a = A[i]; const q = `${k} ${tb} «${x.id}»`; if (!x.e || !x.n) return;
        ok(a && Math.abs(a.c[1] - a.c[0] - (x.c[1] - x.c[0])) < 0.5, `${q}: la fila cambia de alto`);
        if (x.sub) ok(a && Math.abs(a.e[0] - x.e[0]) < 0.5 && Math.abs(a.s[0] - x.s[0]) < 0.5, `${q}: con la línea de abajo el rótulo se movió`);
        else { const d = (x.e[0] + x.e[1]) / 2 - (x.n[0] + x.n[1]) / 2; ok(Math.abs(d) <= 1, `${q}: el rótulo a ${d.toFixed(1)} px del centro del número`); } });
    }
    ok(!err.length, `${k}: errores ${err.join(' | ')}`); await ctx.close(); }
  await br.close(); console.log(JSON.stringify({ prueba: 'centro', mutante: MUT, comprobaciones: comprob, pasan: comprob - fallas.length, fallas: fallas.slice(0, 30) }, null, 1)); process.exit(fallas.length ? 1 : 0); })();
