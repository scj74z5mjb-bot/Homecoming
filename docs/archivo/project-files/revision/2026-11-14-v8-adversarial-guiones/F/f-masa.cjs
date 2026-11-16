// F · prueba 3: miles de registros. Estados: 1 000 y 10 000 pagos, 200 deudas, 5 000 gastos del PRO, y todo junto.
// Mide bytes, tiempo de save(), tiempo de abrir (navegación → app lista), tiempo de cada pestaña y de hojas con listas,
// y cuenta si lo que se ve trae todos los registros (Historial de pagos, Tus deudas) o se recorta sin avisar.
const L = require('./f-lib.cjs'), fs = require('fs');
const SAL = process.env.SALIDA || __dirname + '/masa.json';
const CASOS = (process.argv[2] || 'p1000,p10000,d200,g5000,todo').split(',');
const ARMA = ([caso]) => { loadDemo('base'); delete S.demo; delete S.demoSig; S.toured = true; S.nameAsked = true; S.bkAt = '2026-11-10';
  const np = { p1000: 1000, p10000: 10000, todo: 10000 }[caso] || 0, nd = { d200: 200, todo: 200 }[caso] || 0, ng = { g5000: 5000, todo: 5000 }[caso] || 0;
  const d0 = S.debts[0]; for (let i = 0; i < nd; i++) S.debts.push(Object.assign({}, d0, { id: 'dd' + i, name: 'Deuda ' + i, balance: 100000 + i * 37, color: undefined, b0: undefined }));
  S.debts.forEach(d => { if (d.color === undefined) delete d.color; if (d.b0 === undefined) delete d.b0; });
  const p0 = S.payments[0]; const ids = S.debts.map(d => d.id);
  // pagos viejos de los últimos 10 años (de más viejo a más nuevo), montos chicos para que no salden nada
  for (let i = 0; i < np; i++) { const m = Math.floor(i * 120 / Math.max(1, np)); const y = 2016 + Math.floor(m / 12), mm = 1 + m % 12;
    S.payments.splice(S.payments.length - 5, 0, Object.assign({}, p0, { id: 'p' + i.toString(36).padStart(6, '0'), debt: ids[i % ids.length], date: y + '-' + String(mm).padStart(2, '0') + '-' + String(1 + i % 28).padStart(2, '0'), total: 1000 + i % 50, interest: 0 })); }
  if (ng) { S.pro = { on: true, g: [], q: { on: false, a: 0 } }; for (let i = 0; i < ng; i++) { const k = PRO_K[i % PRO_K.length]; S.pro.g.push({ id: 'g' + i, d: '2026-' + String(1 + i % 11).padStart(2, '0') + '-' + String(1 + i % 28).padStart(2, '0'), a: 1000 + i, k, g: proGrp(k), m: 'Gasto ' + i, src: PRO_SRC[0] }); } }
  const t0 = performance.now(); const ok = save(true); const t1 = performance.now();
  return { ok, saveMs: Math.round(t1 - t0), letras: localStorage.getItem(KEY).length, deudas: S.debts.length, pagos: S.payments.length, gastos: S.pro ? S.pro.g.length : 0 }; };
(async () => {
  const srv = await L.server(); const br = await L.chromium.launch(); const out = [];
  for (const caso of CASOS) {
    const ctx = await br.newContext({ viewport: { width: 440, height: 956 }, serviceWorkers: 'block', locale: 'es-CR', timezoneId: 'America/Costa_Rica', hasTouch: true, reducedMotion: 'reduce' });
    const err = []; const pg = await L.pagina(ctx, srv.url, err); await pg.waitForTimeout(500);
    const r = { caso, ...(await pg.evaluate(ARMA, [caso])) };
    const t0 = Date.now(); await pg.reload(); await L.listo(pg); await pg.waitForFunction(() => document.querySelector('#view') && document.querySelector('#view').children.length > 0); r.abrirMs = Date.now() - t0;
    r.trasAbrir = await pg.evaluate(() => ({ deudas: S.debts.length, pagos: S.payments.length, gastos: S.pro ? S.pro.g.length : 0 }));
    // un pago con la app cargada: cuánto tarda el toque hasta que está guardado
    r.tabs = {};
    for (const tb of ['today', 'debts', 'savings', 'progress']) { const a = Date.now(); await pg.click(`nav [data-action=tab][data-tab=${tb}]`); await pg.evaluate(() => new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)))); r.tabs[tb] = Date.now() - a; }
    // Historial de pagos (Progreso): ¿salen todos?
    await pg.click('nav [data-action=tab][data-tab=progress]'); await pg.waitForTimeout(300);
    let a = Date.now(); await pg.click('#view [data-action=pays]'); await pg.waitForSelector('#sheet.open'); await pg.waitForTimeout(200); r.historialMs = Date.now() - a;
    r.historial = await pg.evaluate(() => { const sh = document.querySelector('#sheet.open'); return { filas: sh.querySelectorAll('.row-btn,.pay-row,li,[data-action=pay-edit],[data-action=hpay]').length, texto: sh.textContent.replace(/\s+/g, ' ').slice(0, 160), html: sh.innerHTML.length }; });
    await pg.evaluate(() => closeSheet(true)); await pg.waitForTimeout(300);
    // Ya pagué con todo eso
    await pg.click('nav [data-action=tab][data-tab=today]'); await pg.waitForTimeout(300);
    a = Date.now(); await pg.click('#view .pila [data-action=pay]'); await pg.waitForSelector('#sheet.open [data-action=pay-confirm]'); r.hojaPagoMs = Date.now() - a; await pg.waitForTimeout(300);
    a = Date.now(); await pg.click('#sheet.open [data-action=pay-confirm]'); await pg.waitForFunction(n => JSON.parse(localStorage.getItem(KEY)).payments.length === n + 1, r.trasAbrir.pagos, { timeout: 60000 }); r.pagoGuardaMs = Date.now() - a;
    // respaldo de ese tamaño: okFile + restaurar (sin el diálogo de archivo: la misma función)
    r.restaurar = await pg.evaluate(async () => { const txt = JSON.stringify(S, restOut); const t0 = performance.now(); const d = cleanPays(JSON.parse(txt)); const ok = okFile(d); return { okFile: ok, ms: Math.round(performance.now() - t0), bytes: txt.length }; });
    r.err = err.slice(0, 5); out.push(r); console.log(JSON.stringify(r));
    await ctx.close();
  }
  fs.writeFileSync(SAL, JSON.stringify(out, null, 1)); await br.close(); await srv.close();
})().catch(e => { console.error('FALLA', e); process.exit(1); });
