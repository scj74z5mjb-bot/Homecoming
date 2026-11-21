// Líneas con «·» y fechas (hilo de diseño, 13 nov 04:35Z, regla b). De 360 px en adelante: cada parte de una línea con «·» en un renglón
// (un monto nunca separado de su palabra), salvo que esa parte sola no quepa en su columna; ninguna fecha partida. Los nombres no cuentan.
// Mira las 4 pestañas y las hojas «Lo que debés, deuda por deuda», historial de una deuda, «Pagos de este mes», «Tus cuotas» y «Ya pagué» con un monto escrito, con 4 ejemplos,
// en español e inglés. La fecha partida del historial de una deuda se lista aparte como PENDIENTE: su familia («hojas de leer») espera fila del PASE.
// Uso (desde pruebas/): node v8/partes.cjs   (APP=ruta; ANCHOS=360,390; sale con 1 si algo falla)
const { chromium } = require('playwright'); const path = require('path');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
const ALTO = { 320: 568, 360: 780, 375: 812, 390: 844, 393: 852, 402: 874, 414: 896, 430: 932, 440: 956 };
const ANCHOS = (process.env.ANCHOS || '360,375,390,393,402,414,430,440').split(',').map(Number);
const PANT = ["tab='today';render()", "tab='debts';render()", "tab='savings';render()", "tab='progress';render()", 'shTotal()', "shHist(S.debts[0].id)", 'shPays()', "S.payments[0].date='2026-10-15';shPays()", 'typeof shCuotas==="function"&&shCuotas()',
  // «Ya pagué» después de escribir un monto: la app vuelve a escribir #ypSum y sus partes tienen que volver (revisión de entrega, punto 7); se escribe 300 ms después de abrir, como una persona
  "shPay(S.debts[0].id);setTimeout(()=>{const i=document.getElementById('pTotal');i.value='150000';i.dispatchEvent(new Event('input',{bubbles:true}))},300)"];
const MEDIR = () => {
  const lineas = node => { const r = document.createRange(); r.selectNodeContents(node); const tops = new Set([...r.getClientRects()].filter(x => x.width > 0.5).map(x => Math.round(x.top))); return tops.size; };
  const vis = e => { const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0 && getComputedStyle(e).visibility !== 'hidden'; };
  const raiz = document.querySelector('#sheet.open') ? '#sheet' : '#view';
  const out = { partes: 0, malas: [], fechas: 0, partidas: [] };
  document.querySelectorAll(raiz + ' small .pt').forEach(p => { if (!vis(p)) return; out.partes++;
    { const r = document.createRange(), tx = p.firstChild; if (tx && tx.data.endsWith('·')) { const i = tx.data.search(/\S+\s*·$/); r.setStart(tx, i); r.setEnd(tx, tx.data.length);
      if (new Set([...r.getClientRects()].filter(x => x.width > 0.5).map(x => Math.round(x.top))).size > 1) out.malas.push(`el «·» de «${p.textContent}» quedó solo en un renglón`); } }
    const n = lineas(p), col = p.parentElement.getBoundingClientRect().width;
    if (n > 1 && p.getBoundingClientRect().width < col - 1) out.malas.push(`«${p.textContent}» en ${n} renglones (cabe: ${Math.round(p.scrollWidth)} de ${Math.round(col)} px)`); });
  // líneas con «·» que quedaron sin partes (las de solo texto deben tenerlas)
  document.querySelectorAll(raiz + ' small').forEach(s => { if (vis(s) && s.textContent.includes(' · ') && ![...s.childNodes].some(n => n.nodeType !== 3) ) out.malas.push(`«${s.textContent.slice(0, 40)}» sin partes`); });
  const RX = /\b\d{1,2} de [a-záéíóúñ]+(?: de \d{4})?|\b\d{1,2} (?:ene|feb|mar|abr|may|jun|jul|ago|set|oct|nov|dic)\.|\b(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]* \d{1,2}(?:, \d{4})?/g;
  const tw = document.createTreeWalker(document.querySelector(raiz), NodeFilter.SHOW_TEXT);
  for (let n; (n = tw.nextNode());) { if (!n.parentElement || !vis(n.parentElement)) continue; let m; RX.lastIndex = 0;
    while ((m = RX.exec(n.data))) { out.fechas++; const r = document.createRange(); r.setStart(n, m.index); r.setEnd(n, m.index + m[0].length);
      const tops = new Set([...r.getClientRects()].filter(x => x.width > 0.5).map(x => Math.round(x.top)));
      if (tops.size > 1) out.partidas.push({ f: m[0], hist: !!n.parentElement.closest('#dhList') }); } }
  return out; };
(async () => { const br = await chromium.launch({ executablePath: process.env.CHROME || undefined }); const fallas = [], pend = []; let casos = 0, partes = 0, fechas = 0;
  for (const est of ['base', 'cuotas', 'small', 'pro']) for (const lang of ['es', 'en']) for (const w of ANCHOS) {
    const ctx = await br.newContext({ viewport: { width: w, height: ALTO[w] || 844 }, serviceWorkers: 'block', reducedMotion: 'reduce' }); const pg = await ctx.newPage(); pg.setDefaultTimeout(8000);
    await pg.clock.setFixedTime(new Date('2026-11-11T10:00:00-06:00'));
    await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof render === 'function' && typeof loadDemo === 'function', null, { timeout: 20000 });
    await pg.evaluate(([e, l]) => { loadDemo(e); S.toured = true; S.tips = { today: true, debts: true, money: true, progress: true }; S.proTour = 0; S.lang = l; save(true); }, [est, lang]);
    await pg.reload(); await pg.waitForFunction(() => typeof render === 'function', null, { timeout: 20000 }); await pg.waitForTimeout(800);
    for (const p of PANT) { casos++; const k = `${est} ${lang} ${w} ${p}`;
      try { await pg.evaluate(p => { closeSheet(true); eval(p); }, p); await pg.waitForTimeout(700);
        const r = await pg.evaluate(MEDIR); partes += r.partes; fechas += r.fechas;
        r.malas.forEach(x => fallas.push(`${k}: ${x}`));
        r.partidas.forEach(x => (x.hist ? pend : fallas).push(`${k}: fecha partida «${x.f}»`));
      } catch (e) { fallas.push(`${k}: no se pudo medir: ${String(e.message).split('\n')[0]}`); } }
    await ctx.close(); }
  await br.close();
  console.log(`${casos} pantallas · ${partes} partes con «·» · ${fechas} fechas · ${fallas.length} fallas · ${pend.length} pendientes`);
  fallas.forEach(f => console.log('FALLA ' + f)); [...new Set(pend)].forEach(f => console.log('PENDIENTE (hojas de leer) ' + f));
  process.exit(fallas.length ? 1 : 0); })();
