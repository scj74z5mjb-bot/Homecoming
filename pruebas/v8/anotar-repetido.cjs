// spec 6v8.1 fila 37 (PASE fila 37; tarjetas de Wil del 16 nov): «Anotar» sin repetir, sin lo básico anotado (essentials en 0).
//  (b) «Solo el botón de arriba» (20:51:31Z): en Tu plata, la fila «Lo básico» de «Tu mes» ya no lleva la línea chica «Anotar lo básico»;
//      queda «Lo básico», la raya «—» y se toca (abre la misma hoja que el botón de arriba, que no cambia).
//  (d) «Como fila» (21:31:28Z): en Progreso, «Anotar lo básico» es una fila más encima de «Agregué» y «Usé», con su misma forma
//      (borde izquierdo y ancho, alto, raya de arriba, letra, color, fondo, «›»), pegada a «Agregué»; abre la misma hoja.
//  Controles: con lo básico anotado la fila de Tu plata tiene monto y Progreso no tiene «Anotar lo básico»; la frase de Progreso sigue.
//  440, 390 y 320 px; día y noche; español e inglés. Escrita antes de la capa 53: con la app de antes falla.
// Uso (desde pruebas/): NODE_PATH=$(npm root -g) node v8/anotar-repetido.cjs · APP= otra index.html · MUTANTE=1 apaga la capa (window.__v8AnotarRepetido=false; tiene que fallar)
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
const CHROME = process.env.CHROME || '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome';
const fallas = []; let casos = 0;
const ok = (c, m) => { casos++; if (!c) fallas.push(m); };
const TX = { es: { add: 'Anotar lo básico', row: 'Lo básico', need: 'Anotá lo básico para saber cuántos meses te cubre tu ahorro de emergencia.' },
  en: { add: 'Add essentials', row: 'Essentials', need: 'Add your essentials to see how many months your emergency savings cover.' } };

async function abrir(br, lang, W, tema, ess, pestaña) {
  const ctx = await br.newContext({ serviceWorkers: 'block', viewport: { width: W, height: 900 }, colorScheme: tema === 'dark' ? 'dark' : 'light' }); const pg = await ctx.newPage();
  const err = []; pg.on('pageerror', e => err.push(String(e.message).slice(0, 160)));
  if (process.env.MUTANTE === '1') await pg.addInitScript(() => { window.__v8AnotarRepetido = false; });
  await pg.clock.setFixedTime(new Date('2026-11-16T10:00:00-06:00'));
  await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof loadDemo === 'function');
  await pg.evaluate(([l, e, tb, tm]) => { loadDemo('base'); S.onboarded = true; S.toured = true; S.lang = l; S.theme = tm; S.tips = { today: 1, debts: 1, savings: 1, progress: 1 };
    S.essentials = e; save(true); if (typeof applyTheme === 'function') applyTheme(); tab = tb; render(); }, [lang, ess, pestaña, tema]);
  await pg.waitForTimeout(700);
  return { ctx, pg, err };
}
// el título de la hoja que abre un toque, y la cierra
async function hojaDe(pg, sel) {
  await pg.locator(sel).first().scrollIntoViewIfNeeded(); await pg.click(sel); await pg.waitForTimeout(600);
  const h = await pg.evaluate(() => { const s = document.getElementById('sheet'); return s && s.classList.contains('open') ? (s.querySelector('h3') || {}).textContent || '(sin título)' : null; });
  await pg.evaluate(() => { if (typeof closeSheet === 'function') closeSheet(true); }); await pg.waitForTimeout(500);
  return h;
}

(async () => {
  if (!fs.existsSync(APP)) { console.log('no está ' + APP); process.exit(1); }
  const br = await chromium.launch({ executablePath: CHROME }); const R = {};
  for (const lang of ['es', 'en']) for (const W of [440, 390, 320]) for (const tema of ['light', 'dark']) {
    const et0 = `${lang}_${W}_${tema}`, T = TX[lang];
    // ---- (b) Tu plata ----
    { const et = `${et0}_tuplata`; const { ctx, pg, err } = await abrir(br, lang, W, tema, 0, 'savings');
      const L = await pg.evaluate(() => { const f = document.querySelector('#payOrder > button.row-btn[data-action="ess"]'), top = document.querySelector('#moneyCard [data-action="ess"]');
        return { fila: !!f, nombre: f ? (f.querySelector('.name') || {}).textContent.trim() : null, small: f ? f.querySelectorAll('.name small').length : -1,
          amt: f ? (f.querySelector('.amt') || {}).textContent.trim() : null, todo: f ? f.textContent : '', vis: f ? f.checkVisibility() : false,
          top: top ? top.textContent.trim() : null, topVis: top ? top.checkVisibility() : false }; });
      R[et] = L;
      ok(L.fila && L.vis, `${et}: no está la fila «Lo básico» de «Tu mes»`);
      ok(L.small === 0, `${et}: la fila todavía trae la línea chica (${L.small})`);
      ok(L.nombre === T.row, `${et}: el nombre de la fila es «${L.nombre}», quiero «${T.row}»`);
      ok(!L.todo.includes(T.add), `${et}: la fila todavía dice «${T.add}»`);
      ok(L.amt === '—', `${et}: el monto de la fila es «${L.amt}», quiero la raya «—»`);
      ok(L.top === T.add && L.topVis, `${et}: control: el botón de arriba cambió («${L.top}», visible ${L.topVis})`);
      const h1 = await hojaDe(pg, '#moneyCard [data-action="ess"]'), h2 = await hojaDe(pg, '#payOrder > button.row-btn[data-action="ess"]');
      ok(h1 && h2 === h1, `${et}: la fila no abre la hoja del botón de arriba («${h2}» y «${h1}»)`);
      ok(err.length === 0, `${et}: errores de consola ${JSON.stringify(err)}`); await ctx.close(); }
    // ---- (b) control: con lo básico anotado ----
    { const et = `${et0}_tuplata_con_basico`; const { ctx, pg, err } = await abrir(br, lang, W, tema, 400000, 'savings');
      const L = await pg.evaluate(() => { const f = document.querySelector('#payOrder > button.row-btn[data-action="ess"]'); return { amt: f ? (f.querySelector('.amt') || {}).textContent.trim() : null }; });
      ok(L.amt && /\d/.test(L.amt), `${et}: control: con lo básico la fila no tiene monto («${L.amt}»)`);
      ok(err.length === 0, `${et}: errores de consola ${JSON.stringify(err)}`); await ctx.close(); }
    // ---- (d) Progreso ----
    { const et = `${et0}_progreso`; const { ctx, pg, err } = await abrir(br, lang, W, tema, 0, 'progress');
      await pg.locator('#fundProg').scrollIntoViewIfNeeded(); await pg.waitForTimeout(200);
      const L = await pg.evaluate(() => {
        const c = document.getElementById('fundProg'), e = c && c.querySelector('[data-action="ess"]'), a = c && c.querySelector('[data-action="fund"][data-k="add"]'), u = c && c.querySelector('[data-action="fund"][data-k="use"]');
        if (!e || !a || !u) return { falta: [!e && 'ess', !a && 'add', !u && 'use'].filter(Boolean) };
        const m = x => { const r = x.getBoundingClientRect(), s = getComputedStyle(x), af = getComputedStyle(x, '::after');
          return { l: r.left, r: r.right, t: r.top, b: r.bottom, h: r.height, bt: s.borderTopWidth + ' ' + s.borderTopStyle + ' ' + s.borderTopColor, bb: s.borderBottomWidth, rad: s.borderTopLeftRadius,
            bg: s.backgroundColor, col: s.color, font: s.fontWeight + ' ' + s.fontSize + ' ' + s.fontFamily, ta: s.textAlign, jc: s.justifyContent, after: af.content, afCol: af.color, txt: x.textContent.trim() }; };
        const p = [...c.querySelectorAll('p.body')].map(x => x.textContent.trim());
        return { e: m(e), a: m(a), u: m(u), frases: p };
      });
      R[et] = L;
      if (L.falta) { ok(false, `${et}: faltan ${L.falta}`); }
      else {
        const { e, a, u } = L;
        ok(e.txt === T.add, `${et}: la fila dice «${e.txt}»`);
        ok(Math.abs(e.l - a.l) <= 0.5 && Math.abs(e.r - a.r) <= 0.5, `${et}: «${T.add}» no va de borde a borde como «Agregué» (${e.l.toFixed(1)}–${e.r.toFixed(1)} y ${a.l.toFixed(1)}–${a.r.toFixed(1)})`);
        ok(Math.abs(e.h - a.h) <= 0.5, `${et}: alto ${e.h.toFixed(1)}, «Agregué» ${a.h.toFixed(1)}`);
        ok(Math.abs(e.b - a.t) <= 0.5, `${et}: no va pegada encima de «Agregué» (abajo ${e.b.toFixed(1)}, «Agregué» arriba ${a.t.toFixed(1)})`);
        for (const k of ['bt', 'bb', 'rad', 'bg', 'col', 'font', 'ta', 'jc', 'after', 'afCol']) ok(e[k] === a[k], `${et}: ${k} «${e[k]}», en «Agregué» «${a[k]}»`);
        ok(a.b <= u.t + 0.5, `${et}: control: «Usé» no va debajo de «Agregué»`);
        ok(L.frases.includes(TX[lang].need), `${et}: falta la frase de arriba «${TX[lang].need}»`);
      }
      const h = await hojaDe(pg, '#fundProg [data-action="ess"]'); ok(!!h, `${et}: la fila no abre ninguna hoja`); R[et + '_hoja'] = h;
      ok(err.length === 0, `${et}: errores de consola ${JSON.stringify(err)}`); await ctx.close(); }
    // ---- (d) control: con lo básico anotado no hay «Anotar lo básico» ----
    { const et = `${et0}_progreso_con_basico`; const { ctx, pg, err } = await abrir(br, lang, W, tema, 400000, 'progress');
      const n = await pg.evaluate(() => document.querySelectorAll('#fundProg [data-action="ess"]').length);
      ok(n === 0, `${et}: control: con lo básico anotado sale «Anotar lo básico» (${n})`);
      ok(err.length === 0, `${et}: errores de consola ${JSON.stringify(err)}`); await ctx.close(); }
  }
  await br.close();
  console.log(JSON.stringify(R, null, 1));
  console.log(`anotar-repetido: ${casos - fallas.length} de ${casos}`); fallas.forEach(f => console.log('FALLA ' + f));
  process.exit(fallas.length ? 1 : 0);
})();
