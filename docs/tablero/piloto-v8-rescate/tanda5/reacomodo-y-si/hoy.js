// Captura la hoja «¿Y si…?» de la v8 de hoy (sin capa), con sus cuatro pestañas, a 440 × 956. Usa el arnés de ../reacomodo-tu-plata (ejemplo base).
// Uso: node hoy.js [light|dark]   Salida: capturas/v8-hoy-ysi-<k>-440-<dia|noche>.png y datos-hoy.json (textos y medidas)
const { chromium } = require('playwright'); const path = require('path'), fs = require('fs');
const h = require(path.join(__dirname, '..', 'reacomodo-tu-plata', 'h'));
(async () => { await h.servir(); const br = await chromium.launch(); const th = process.argv[2] || 'light'; const [ctx, pg] = await h.nuevo(br, 440, 956, 'v8'); const datos = {};
  await h.estado(pg, 'base', th); await h.capa(pg, null);
  await pg.evaluate(() => { tab = 'debts'; render(); scrollTo(0, 0); }); await pg.waitForTimeout(600);
  for (const k of ['extra', 'raise', 'surprise', 'job']) {
    await pg.evaluate(k => shWhatIf(k), k); await pg.waitForTimeout(1100);
    datos[k] = await pg.evaluate(() => { const s = document.querySelector('#sheet'); const c = s.querySelector('.sheet-card, .sheet-in, .sheet') || s; return { texto: s.innerText.replace(/\n+/g, ' | ').slice(0, 900), alto: Math.round(c.scrollHeight), palabras: s.innerText.trim().split(/\s+/).length }; });
    await pg.screenshot({ path: path.join(__dirname, 'capturas', `v8-hoy-ysi-${k}-440-${th === 'light' ? 'dia' : 'noche'}.png`), animations: 'disabled' });
    await pg.evaluate(() => closeSheet(true)); await pg.waitForTimeout(500); }
  fs.writeFileSync(path.join(__dirname, 'datos-hoy.json'), JSON.stringify(datos, null, 1)); console.log(JSON.stringify(datos, null, 1), 'errores', pg._err.length);
  await br.close(); process.exit(0); })();
