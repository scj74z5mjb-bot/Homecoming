const { chromium } = require('playwright');
const A = '/home/user/Homecoming/app/';
(async () => {
  const br = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome' });
  const out = {};
  for (const [nom, f] of [['antes', 'index.html'], ['despues', '_despues_a1a2.html']]) for (const tema of ['light', 'dark']) {
    const ctx = await br.newContext({ viewport: { width: 440, height: 956 }, deviceScaleFactor: 2, colorScheme: tema, serviceWorkers: 'block', reducedMotion: 'reduce' });
    await ctx.addInitScript(() => { let x = 12345; Math.random = () => { x = (x * 1103515245 + 12345) % 2147483648; return x / 2147483648; }; });
    const pg = await ctx.newPage(); await pg.clock.setFixedTime(new Date('2026-11-11T10:00:00-06:00'));
    await pg.goto('file://' + A + f); await pg.waitForTimeout(1500);
    const b = pg.locator('.onb-2nd').first();
    const info = await pg.evaluate(() => { const e = document.querySelector('.onb-2nd'); if (!e) return null; const r = e.getBoundingClientRect(); return { t: e.textContent.trim(), bg: getComputedStyle(e).backgroundColor, h: r.height, y: r.top, root: document.documentElement.className + '|' + document.documentElement.dataset.theme }; });
    out[`a1-${nom}-${tema}`] = info;
    await pg.screenshot({ path: `a1-${nom}-${tema}.png` });
    // A2: Progreso con el ejemplo
    await pg.evaluate(t => { loadDemo('base'); S.debts.forEach(d => { if (d.name === 'Préstamo Popular') d.name = 'Préstamo del banco'; }); S.toured = true; S.theme = t; save(true); applyTheme && applyTheme(); tab = 'progress'; render(); }, tema);
    await pg.waitForTimeout(1200);
    await pg.addStyleTag({ content: '.toast,#toast{display:none!important} #view .cr-heroe .door.wbar{outline:2px dashed #F1B38C;outline-offset:0}' });
    const w = await pg.evaluate(() => { const e = document.querySelector('#view .cr-heroe .door.wbar'); if (!e) return null; const r = e.getBoundingClientRect(); const n = document.querySelector('#view .cr-heroe .door.wbar').nextElementSibling || document.querySelector('#view .cr-heroe').nextElementSibling; const txt = e.querySelector('.dl,span'); return { sig: n ? n.getBoundingClientRect().top : null, ty: txt ? txt.getBoundingClientRect().top : null, h: r.height, w: r.width, y: r.top, t: e.innerText.replace(/\s+/g, ' ') }; });
    out[`a2-${nom}-${tema}`] = w;
    await pg.screenshot({ path: `a2-${nom}-${tema}.png` });
    await ctx.close();
  }
  console.log(JSON.stringify(out, null, 1));
  await br.close();
})();
