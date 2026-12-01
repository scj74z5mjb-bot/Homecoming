// Captura «¿Y si…?» con una propuesta. Uso: PROP=respuesta-arriba W=440 TH=light node ver.js   (MONTO=2900000 escribe ese monto; FONDO0=1 deja el ahorro en cero; SUF=caso- va al principio del nombre)   Salida: capturas/<prop>-ysi-<k>-<w>-<dia|noche>.png
const { chromium } = require('playwright'); const path = require('path'), fs = require('fs');
const h = require(path.join(__dirname, '..', 'reacomodo-tu-plata', 'h'));
(async () => { await h.servir(); const br = await chromium.launch(); const th = process.env.TH || 'light', w = +(process.env.W || 440), prop = process.env.PROP || 'respuesta-grande', alto = w <= 320 ? 568 : w <= 390 ? 844 : 956;
  const [ctx, pg] = await h.nuevo(br, w, alto, 'v8');
  await h.estado(pg, process.env.ST || 'base', th); await h.capa(pg, null);
  if (prop !== 'v8-hoy') { // PROP=v8-hoy: la v8 sin capa (el «antes»)
    await pg.evaluate(p => document.documentElement.setAttribute('data-reac', p), prop);
    await pg.addStyleTag({ content: fs.readFileSync(path.join(__dirname, 'reac.css'), 'utf8') }); await pg.addScriptTag({ content: fs.readFileSync(path.join(__dirname, 'reac.js'), 'utf8') }); }
  await pg.evaluate(() => { tab = 'debts'; render(); scrollTo(0, 0); }); await pg.waitForTimeout(600);
  for (const k of (process.env.K || 'extra,raise,surprise,job').split(',')) {
    if (process.env.FONDO0) await pg.evaluate(() => { S.fund.balance = 0; S.fund.log = []; save(true); render(); });
    await pg.evaluate(k => shWhatIf(k), k); await pg.waitForTimeout(900);
    if (process.env.MONTO && k !== 'job') await pg.evaluate(v => { const i = document.getElementById('wAmt'); i.value = v; i.dispatchEvent(new Event('input', { bubbles: true })); }, process.env.MONTO);
    await pg.waitForTimeout(500);
    await pg.screenshot({ path: path.join(__dirname, 'capturas', `${process.env.SUF || ''}${prop}-ysi-${k}-${w}-${th === 'light' ? 'dia' : 'noche'}.png`), animations: 'disabled' });
    await pg.evaluate(() => closeSheet(true)); await pg.waitForTimeout(500); }
  console.log('errores', pg._err.length, JSON.stringify(pg._err.slice(0, 3))); await br.close(); process.exit(0); })();
