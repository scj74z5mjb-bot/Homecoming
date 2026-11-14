// spec 6v8.17 (A1, Wil eligió .09 el 14 nov): «Ver con datos de ejemplo» en la bienvenida pasa 4,5:1 en su punto más claro,
// de día y de noche, a 9 anchos. Mide en la captura (DPR 2): se pinta la letra transparente y se toma el píxel más claro
// del vidrio contra el blanco de la letra. De día el vidrio es .09; de noche sigue .14.
// MUTANTE=1 vuelve a poner .14 de día: tiene que fallar.
'use strict';
const { chromium } = require('playwright');
const path = require('path');
const APP = 'file://' + path.resolve(__dirname, '../../app/index.html');
const lum = (r, g, b) => { const f = c => { c /= 255; return c <= .03928 ? c / 12.92 : Math.pow((c + .055) / 1.055, 2.4); }; return .2126 * f(r) + .7152 * f(g) + .0722 * f(b); };
const ANCHOS = [320, 360, 375, 390, 393, 402, 414, 430, 440];
(async () => {
  const b = await chromium.launch({ executablePath: process.env.CHROME || undefined });
  let bien = 0, total = 0; const fallas = [];
  for (const tema of ['light', 'dark']) for (const w of ANCHOS) {
    const ctx = await b.newContext({ viewport: { width: w, height: 900 }, deviceScaleFactor: 2, colorScheme: tema, serviceWorkers: 'block', reducedMotion: 'reduce' });
    const p = await ctx.newPage(); await p.clock.setFixedTime(new Date('2026-11-11T10:00:00-06:00'));
    await p.goto(APP); await p.waitForSelector('.onb-2nd'); await p.waitForTimeout(800);
    let css = '.onb-2nd{color:transparent!important}';
    if (process.env.MUTANTE === '1') css += 'body.onb-barrio{--fl-vidrio:rgba(255,255,255,.14)!important}';
    await p.addStyleTag({ content: css });
    const info = await p.evaluate(() => { const e = document.querySelector('.onb-2nd'); const r = e.getBoundingClientRect(); return { r: { x: r.x + 18, y: r.y + 6, width: r.width - 36, height: r.height - 12 }, fg: getComputedStyle(document.body).getPropertyValue('--fl-fg') }; });
    const buf = await p.screenshot({ clip: info.r });
    const px = await p.evaluate(async b64 => { const im = new Image(); im.src = 'data:image/png;base64,' + b64; await im.decode(); const c = document.createElement('canvas'); c.width = im.width; c.height = im.height; const x = c.getContext('2d'); x.drawImage(im, 0, 0); return Array.from(x.getImageData(0, 0, c.width, c.height).data); }, buf.toString('base64'));
    let max = 0; for (let i = 0; i < px.length; i += 4) max = Math.max(max, lum(px[i], px[i + 1], px[i + 2]));
    const cr = 1.05 / (max + .05); total++;
    const ok = cr >= 4.5; if (ok) bien++; else fallas.push(`${tema} ${w}: ${cr.toFixed(2)}`);
    console.log(`${ok ? '✓' : '✗'} ${tema} ${w} px · peor punto ${cr.toFixed(2)}:1`);
    await ctx.close();
  }
  await b.close();
  console.log(`\n${bien} de ${total}${process.env.MUTANTE ? ' (MUTANTE=1)' : ''} · «Ver con datos de ejemplo» a 4,5:1 o más (spec 6v8.17)`);
  process.exit(fallas.length ? 1 : 0);
})();
