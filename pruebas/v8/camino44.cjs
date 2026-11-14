// spec 6v8.11 e (A2 de la revisión de accesibilidad, 14 nov): «Cuánto del camino llevás» (Progreso) se toca en 44 px o más,
// y lo que se ve no cambia: la captura es igual, píxel por píxel, a la de la regla de antes (margin:24px 0 0; padding:0; min-height:0).
// Uso (desde pruebas/): NODE_PATH=$(npm root -g) node v8/camino44.cjs   · APP= otra index.html · ANCHOS=320,390
// MUTANTE=1 quita el alto (44 → 34) y MUTANTE=2 deja el padding sin compensar (todo baja 5 px): las dos tienen que fallar
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
const CHROME = process.env.CHROME || '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome';
const ANCHOS = (process.env.ANCHOS || '320,360,375,390,393,402,414,430,440').split(',').map(Number);
const SEL = '#view .cr-heroe .door.wbar';
const ANTES = `${SEL}{margin:24px 0 0!important;padding:0!important;min-height:0!important}`;
const MUT = { 1: `${SEL}{min-height:0!important;padding:0!important;margin:24px 0 0!important}`, 2: `${SEL}{margin:24px 0 0!important}` }[process.env.MUTANTE];
const fallas = []; let casos = 0;
const ok = (c, m) => { casos++; if (!c) fallas.push(m); };

(async () => {
  if (!fs.existsSync(APP)) { console.log('no está ' + APP); process.exit(1); }
  const br = await chromium.launch({ executablePath: CHROME });
  for (const w of ANCHOS) for (const th of ['light', 'dark']) for (const lang of ['es', 'en']) {
    if (lang === 'en' && ![320, 390, 440].includes(w)) continue;
    const caso = `${w} ${th} ${lang}`;
    const ctx = await br.newContext({ viewport: { width: w, height: 900 }, colorScheme: th, serviceWorkers: 'block', reducedMotion: 'reduce' });
    const pg = await ctx.newPage(); const err = []; pg.on('pageerror', e => err.push(String(e.message).slice(0, 160)));
    await pg.clock.setFixedTime(new Date('2026-11-11T10:00:00-06:00'));
    await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof loadDemo === 'function');
    await pg.evaluate(([l, t]) => { loadDemo('base'); S.toured = true; S.lang = l; S.theme = t; save(true); if (typeof applyTheme === 'function') applyTheme(); tab = 'progress'; render(); }, [lang, th]);
    await pg.addStyleTag({ content: '.toast,#toast{visibility:hidden!important}' + (MUT || '') });
    await pg.waitForTimeout(400);
    const m = await pg.evaluate(s => { const e = document.querySelector(s); if (!e) return null; const r = e.getBoundingClientRect();
      const arriba = document.elementFromPoint(r.left + r.width / 2, r.top + 2), abajo = document.elementFromPoint(r.left + r.width / 2, r.bottom - 2);
      return { h: r.height, top: r.top, bottom: r.bottom, l: r.left, r: r.right, ancho: innerWidth, act: e.dataset.action, arriba: !!(arriba && e.contains(arriba)), abajo: !!(abajo && e.contains(abajo)),
        bar: (() => { const b = e.querySelector('.bar'); if (!b) return null; const q = b.getBoundingClientRect(); return q.top >= r.top - .5 && q.bottom <= r.bottom + .5 && q.left >= r.left - .5 && q.right <= r.right + .5; })() }; }, SEL);
    ok(!!m, `${caso}: no está «Cuánto del camino llevás»`);
    if (m) {
      ok(m.h >= 44 - .01, `${caso}: se toca en ${m.h.toFixed(1)} px de alto, se piden 44`);
      ok(m.arriba && m.abajo, `${caso}: 2 px adentro del borde de arriba o de abajo no cae en el botón (${m.arriba}, ${m.abajo})`);
      ok(m.l >= -.5 && m.r <= m.ancho + .5, `${caso}: se sale por los lados`);
      ok(m.bar === true, `${caso}: la barra queda fuera del botón`);
      // lo que se ve: la pantalla igual a la de la regla de antes
      await pg.evaluate(() => window.scrollTo(0, 0));
      const con = await pg.screenshot();
      const st = await pg.addStyleTag({ content: ANTES }); await pg.waitForTimeout(100);
      const sin = await pg.screenshot();
      await st.evaluate(n => n.remove()); await pg.waitForTimeout(100);
      ok(con.equals(sin), `${caso}: la pantalla de Progreso cambió contra la regla de antes (algo visible se movió)`);
      // tocarla abre la misma hoja que antes
      await pg.click(SEL, { position: { x: 30, y: 3 } }); await pg.waitForTimeout(500);
      const hoja = await pg.evaluate(() => { const s = document.querySelector('#sheet.open'); return s ? (s.querySelector('h2,h3') || {}).textContent || '?' : null; });
      ok(!!hoja, `${caso}: tocar arriba del botón no abrió nada`);
      ok(m.act === 'way', `${caso}: el botón ya no es data-action=way (${m.act})`);
    }
    ok(!err.length, `${caso}: errores de consola: ${err.slice(0, 3).join(' | ')}`);
    await ctx.close();
  }
  await br.close();
  console.log(`${casos - fallas.length} de ${casos} · «Cuánto del camino llevás» se toca en 44 px y se ve igual (spec 6v8.11 e)`);
  for (const f of fallas.slice(0, 20)) console.log(' ✗ ' + f);
  process.exit(fallas.length ? 1 : 0);
})();
