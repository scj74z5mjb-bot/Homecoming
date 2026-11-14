// Revisión de entrega, punto 5: el color de arriba del navegador (meta theme-color) es el de lo que se ve arriba en la pantalla.
// Mide el píxel de la captura en (4, 4) y lo compara con el meta: cada canal a 12 o menos. Bienvenida (primera pantalla y la del nombre),
// las 4 pestañas, una hoja que sube encima de Hoy (arriba sigue la franja, con el oscurecido: se compara contra la franja sin él),
// «Lo que debés, deuda por deuda» (pantalla completa), Ajustes y Armá tu plan; 320 y 390, día y noche. No comprobado en iPhone:
// Safari decide si usa el meta.
// Uso (desde pruebas/): node v8/color-arriba.cjs   (APP=ruta). Sale con 1 si algo falla.
const { chromium } = require('playwright'); const path = require('path'); const zlib = require('zlib');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
const SALIDA = "typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')";
function pix(png) { // PNG de 1×1 sin filtro raro: decodificar a mano (RGBA o RGB de 8 bits)
  let o = 8, idat = []; let ct = 6; while (o < png.length) { const n = png.readUInt32BE(o), t = png.toString('ascii', o + 4, o + 8);
    if (t === 'IHDR') ct = png[o + 8 + 9]; if (t === 'IDAT') idat.push(png.slice(o + 8, o + 8 + n)); o += 12 + n; }
  const d = zlib.inflateSync(Buffer.concat(idat)); return [d[1], d[2], d[3]]; }
const hex = c => { c = c.trim(); if (c.startsWith('#')) { const h = c.slice(1); return [0, 2, 4].map(i => parseInt(h.slice(i, i + 2), 16)); } const m = c.match(/\d+/g); return m ? m.slice(0, 3).map(Number) : null; };
const CASOS = [
  ['bienvenida', null], ['nombre', null],
  ['hoy', "tab='today';render()"], ['deudas', "tab='debts';render()"], ['tu plata', "tab='savings';render()"], ['progreso', "tab='progress';render()"],
  ['hoja sobre hoy', "tab='today';render();shPay(S.debts[0].id)"], ['deuda por deuda', 'shTotal()'], ['ajustes', "document.querySelector('[data-action=settings]').click()"], ['armá tu plan', 'wizOpen()']];
(async () => { const br = await chromium.launch({ executablePath: process.env.CHROME || undefined }); const fallas = []; let casos = 0;
  for (const W of [320, 390]) for (const th of ['light', 'dark']) for (const [nom, js] of CASOS) { casos++; const k = `${nom} ${W} ${th}`;
    const ctx = await br.newContext({ viewport: { width: W, height: W === 320 ? 568 : 844 }, serviceWorkers: 'block', reducedMotion: 'reduce' }); const pg = await ctx.newPage();
    await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof render === 'function');
    if (js) { await pg.evaluate(() => { loadDemo('base'); S.toured = true; S.tips = { today: true, debts: true, money: true, progress: true }; S.proTour = 1; save(true); }); await pg.reload(); await pg.waitForFunction(() => typeof render === 'function'); }
    await pg.evaluate(th => { S.theme = th; save(true); applyTheme(); render(); }, th);
    if (nom === 'nombre') { await pg.click('#view [data-action=onb-next]'); await pg.waitForFunction(SALIDA); }
    if (js) await pg.evaluate(js => { try { closeSheet(true); } catch (e) {} (0, eval)(js); }, js);
    await pg.waitForTimeout(900);
    let fondo = null;
    if (nom === 'hoja sobre hoy') { await pg.addStyleTag({ content: '#sheet,#scrim,.scrim,#shade{display:none!important}' }); await pg.waitForTimeout(200); }
    fondo = pix(await pg.screenshot({ clip: { x: 4, y: 4, width: 1, height: 1 } }));
    const meta = await pg.evaluate(() => document.querySelector('meta[name=theme-color]').content); const m = hex(meta);
    if (!m || m.some((v, i) => Math.abs(v - fondo[i]) > 12)) fallas.push(`${k}: meta ${meta}, arriba se ve rgb(${fondo.join(',')})`);
    await ctx.close(); }
  await br.close(); console.log(`${casos} casos · ${fallas.length} fallas`); fallas.forEach(f => console.log('FALLA ' + f)); process.exit(fallas.length ? 1 : 0); })();
