// spec 6v8.55 (P186) opción A: la tarjeta del recorrido con Vidrio. En cada paso de los recorridos de Hoy y Deudas, a 440/390/320, día y noche, ES y EN,
// con la capa prendida y apagada (html[data-rec186="no"]) en la misma app: la tarjeta con la raya transparente (no se quita: quitarla movía la tarjeta 2 px
// y en Progreso paso 4 a 320 asomaba «Siguiente paso», lo vio rec39/auditar), con el filo de luz y la sombra de Vidrio y esquina 24;
// los dos botones en píldora; el ancho, la x, la y y el alto de la tarjeta y la x de cada texto iguales; el texto de cada paso igual;
// nada sale de la pantalla. MUTANTE=1 (la capa apagada siempre) y MUTANTE=2 (la raya quitada) fallan.
// Uso (desde pruebas/): NODE_PATH=$(npm root -g) node v8/recorrido186.cjs
const { chromium } = require('playwright');
const path = require('path');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
const CHROME = process.env.CHROME || '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome';
(async () => {
  const br = await chromium.launch({ executablePath: CHROME });
  const fallas = []; let n = 0; const ok = (c, m) => { n++; if (!c) fallas.push(m); };
  const medir = pg => pg.evaluate(() => { const c = document.getElementById('tour'), s = getComputedStyle(c), r = c.getBoundingClientRect();
    const tx = [...c.querySelectorAll('h3,h2,p,.tour-n,#tourT,#tourB')].filter(e => e.offsetParent).map(e => ({ t: e.textContent, x: e.getBoundingClientRect().x }));
    const bt = ['tourSkip', 'tourNext'].map(id => { const b = document.getElementById(id); if (!b || !b.offsetParent) return null; const q = b.getBoundingClientRect(); return { r: parseFloat(getComputedStyle(b).borderTopLeftRadius), h: q.height, x0: q.x, x1: q.right }; }).filter(Boolean);
    return { w: r.width, x: r.x, y: r.y, b: r.bottom, vw: innerWidth, vh: innerHeight, borde: s.borderTopWidth + ' ' + s.borderTopColor, radio: s.borderTopLeftRadius, sombra: s.boxShadow, tx, bt }; });
  for (const W of [440, 390, 320]) for (const tema of ['light', 'dark']) for (const lang of ['es', 'en']) {
    const ctx = await br.newContext({ viewport: { width: W, height: W === 320 ? 568 : 900 }, serviceWorkers: 'block', colorScheme: tema });
    const pg = await ctx.newPage(); const err = []; pg.on('pageerror', e => err.push(e.message));
    await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof startTour === 'function');
    if (process.env.MUTANTE === '1') await pg.evaluate(() => document.documentElement.setAttribute('data-rec186', 'no'));
    if (process.env.MUTANTE === '2') await pg.addStyleTag({ content: 'html[data-v8="vidrio"]:not([data-rec186="no"]) .tour{border:0}' });   // la raya quitada, como en la primera versión
    await pg.evaluate(([t, l]) => { S = sample(); S.onboarded = true; S.toured = true; S.theme = t; S.lang = l; S.tips = { today: 1, debts: 1, savings: 1, progress: 1, money: 1 }; save(); applyTheme(); render(); }, [tema, lang]);
    await pg.waitForTimeout(800);
    for (const tb of ['today', 'debts']) {
      await pg.evaluate(tb => { tab = tb; render(); }, tb); await pg.waitForTimeout(500);
      await pg.evaluate(tb => startTour(tb), tb); await pg.waitForTimeout(1200);
      for (let i = 0; i < 6; i++) {
        const k = `${W} ${tema} ${lang} ${tb} paso ${i + 1}`;
        const on = await medir(pg);
        await pg.evaluate(() => document.documentElement.setAttribute('data-rec186', 'no')); await pg.waitForTimeout(80);
        const off = await medir(pg);
        await pg.evaluate(m => { if (!m) document.documentElement.removeAttribute('data-rec186'); }, process.env.MUTANTE === '1'); await pg.waitForTimeout(80);
        ok(on.borde === '1px rgba(0, 0, 0, 0)' && on.radio === '24px' && /inset/.test(on.sombra) && /8px 30px/.test(on.sombra), `${k}: tarjeta de Vidrio (borde ${on.borde}, esquina ${on.radio}, sombra ${on.sombra.slice(0, 60)})`);
        ok(on.bt.length === 2 && on.bt.every(b => b.r >= b.h / 2 - 0.5), `${k}: los dos botones en píldora (${JSON.stringify(on.bt.map(b => [b.r, Math.round(b.h)]))})`);
        ok(Math.abs(on.w - off.w) < 0.5 && Math.abs(on.x - off.x) < 0.5, `${k}: mismo ancho y lugar (${on.w}/${off.w})`);
        ok(Math.abs(on.y - off.y) < 0.5 && Math.abs(on.b - off.b) < 0.5, `${k}: la tarjeta no se mueve ni cambia de alto (${Math.round(on.y)}/${Math.round(off.y)})`);
        ok(on.tx.length > 0 && on.tx.length === off.tx.length && on.tx.every((e, j) => e.t === off.tx[j].t && Math.abs(e.x - off.tx[j].x) < 0.5), `${k}: los textos iguales y en la misma x (${JSON.stringify(on.tx.map((e, j) => e.x - (off.tx[j] || {}).x))})`);
        ok(on.x >= 0 && on.x + on.w <= on.vw + 0.5 && on.bt.every(b => b.x0 >= on.x && b.x1 <= on.x + on.w + 0.5), `${k}: nada sale de la pantalla ni de la tarjeta`);
        const nx = await pg.$('#tourNext'); if (!nx || !(await nx.isVisible())) break;
        const fin = await pg.evaluate(() => { const d = document.querySelectorAll('#tourDots *'); return d.length && d[d.length - 1].classList.length && [...d].indexOf([...d].find(x => x.classList.contains('on'))) === d.length - 1; });
        if (fin) break;
        await nx.click(); await pg.waitForTimeout(1000);
        if (await pg.evaluate(() => tourI < 0)) break;
      }
      await pg.evaluate(() => { if (tourI >= 0) endTour(); }); await pg.waitForTimeout(400);
    }
    ok(!err.length, `${W} ${tema} ${lang}: consola ` + err.join(' | '));
    await ctx.close();
  }
  await br.close();
  console.log(JSON.stringify({ total: `${n - fallas.length} de ${n}`, fallas: fallas.slice(0, 30), mutante: process.env.MUTANTE || null }, null, 1));
  process.exit(fallas.length ? 1 : 0);
})();
