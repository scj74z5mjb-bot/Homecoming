const { chromium } = require('playwright');
const { PNG } = (() => { try { return require('pngjs'); } catch (e) { return {}; } })();
const A = '/home/user/Homecoming/app/';
const lum = (r, g, b) => { const f = c => { c /= 255; return c <= .03928 ? c / 12.92 : Math.pow((c + .055) / 1.055, 2.4); }; return .2126 * f(r) + .7152 * f(g) + .0722 * f(b); };
(async () => {
  const br = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome' });
  for (const [nom, f] of [['antes', 'index.html'], ['despues', '_despues_a1a2.html'], ['09', '_a1_09.html'], ['08', '_a1_08.html']]) for (const tema of ['light']) {
    const ctx = await br.newContext({ viewport: { width: 440, height: 956 }, deviceScaleFactor: 2, colorScheme: tema, serviceWorkers: 'block', reducedMotion: 'reduce' });
    const pg = await ctx.newPage(); await pg.clock.setFixedTime(new Date('2026-11-11T10:00:00-06:00'));
    await pg.goto('file://' + A + f); await pg.waitForTimeout(1500);
    await pg.addStyleTag({ content: '.onb-2nd{color:transparent!important}' });
    const r = await pg.evaluate(() => { const e = document.querySelector('.onb-2nd').getBoundingClientRect(); return { x: e.x + 18, y: e.y + 6, width: e.width - 36, height: e.height - 12 }; });
    const buf = await pg.screenshot({ clip: r });
    // decodificar con el navegador
    const px = await pg.evaluate(async b64 => { const im = new Image(); im.src = 'data:image/png;base64,' + b64; await im.decode(); const c = document.createElement('canvas'); c.width = im.width; c.height = im.height; const x = c.getContext('2d'); x.drawImage(im, 0, 0); return Array.from(x.getImageData(0, 0, c.width, c.height).data); }, buf.toString('base64'));
    let max = 0, sum = 0, n = 0; for (let i = 0; i < px.length; i += 4) { const L = lum(px[i], px[i + 1], px[i + 2]); max = Math.max(max, L); sum += L; n++; }
    const cr = L => (1.05) / (L + .05);
    console.log(nom, tema, 'peor', cr(max).toFixed(3), 'promedio', cr(sum / n).toFixed(3));
    await ctx.close();
  }
  await br.close();
})();
