// F · prueba 2: cuota llena. (a) cuánto cabe en localStorage de Chromium (texto ASCII y texto con «₡», que en WebKit pesa 2 bytes por letra);
// (b) cuánto pesa el estado real por pago, deuda y gasto PRO; (c) con el teléfono lleno a ras: «Ya pagué», agregar deuda, Agregué al ahorro,
// terminar Armá tu plan y restaurar: qué aviso sale, si lo viejo queda entero (JSON que se lee), si la pantalla miente, y qué pasa al recargar;
// (d) al liberar espacio, el guardado siguiente lleva todo.
const L = require('./f-lib.cjs'), fs = require('fs');
const SAL = process.env.SALIDA || __dirname + '/cuota.json';
(async () => {
  const srv = await L.server(); const br = await L.chromium.launch(); const out = {};
  const ctx = await br.newContext({ viewport: { width: 440, height: 956 }, serviceWorkers: 'block', locale: 'es-CR', timezoneId: 'America/Costa_Rica', hasTouch: true, reducedMotion: 'reduce' });
  const err = []; const pg = await L.pagina(ctx, srv.url, err);
  // (a) tope de Chromium, búsqueda binaria
  out.tope = await pg.evaluate(() => { const r = {}; for (const [k, ch] of [['ascii', 'a'], ['colon', '₡']]) { localStorage.clear(); let lo = 0, hi = 1 << 24;
      while (lo < hi) { const m = (lo + hi + 1) >> 1; try { localStorage.setItem('x', ch.repeat(m)); lo = m; } catch (e) { hi = m - 1; r.error = e.name; } } r[k] = lo + 1; } localStorage.clear(); return r; });
  console.log('tope Chromium (letras, clave+valor):', JSON.stringify(out.tope));
  // (b) peso del estado
  await pg.reload(); await L.listo(pg);
  out.peso = await pg.evaluate(() => { const r = {}; const tam = () => JSON.stringify(S, restOut).length;
    loadDemo('base'); delete S.demo; r.base = tam(); r.base16bit = /[^\u0000-ÿ]/.test(JSON.stringify(S));
    const p0 = S.payments[0]; const n0 = tam(); for (let i = 0; i < 1000; i++) S.payments.push(Object.assign({}, p0, { id: 'p' + i.toString(36).padStart(6, '0'), date: '2025-' + String(1 + i % 12).padStart(2, '0') + '-10' }));
    r.porPago = (tam() - n0) / 1000; const d0 = S.debts[0]; const n1 = tam(); for (let i = 0; i < 100; i++) S.debts.push(Object.assign({}, d0, { id: 'dd' + i, name: 'Deuda número ' + i }));
    r.porDeuda = (tam() - n1) / 100; S.pro = { on: true, g: [], q: { on: false, a: 0 } }; const n2 = tam();
    for (let i = 0; i < 1000; i++) S.pro.g.push({ id: 'g' + i, d: '2026-11-' + String(1 + i % 28).padStart(2, '0'), a: 1000 + i, k: PRO_K[i % PRO_K.length], g: proGrp(PRO_K[i % PRO_K.length]), m: 'Pulpería La Esquina', src: PRO_SRC[0] });
    r.porGasto = (tam() - n2) / 1000; r.pagoEjemplo = JSON.stringify(p0); return r; });
  const P = out.peso, topeC = out.tope.colon, topeW = 5 * 1024 * 1024 / 2; // WebKit: 5 MB, 2 bytes por letra si el texto tiene «₡»
  out.cabe = { pagosChromium: Math.floor((topeC - P.base) / P.porPago), pagosWebKit: Math.floor((topeW - P.base) / P.porPago), gastosWebKit: Math.floor((topeW - P.base) / P.porGasto),
    añosA5PagosPorMesWebKit: Math.floor((topeW - P.base) / P.porPago / 60) };
  console.log('peso:', JSON.stringify(P).slice(0, 400)); console.log('cabe:', JSON.stringify(out.cabe));
  // (c) teléfono lleno a ras
  const ACC = {
    pago: async () => { await pg.click('#view .pila [data-action=pay]'); await pg.waitForSelector('#sheet.open [data-action=pay-confirm]'); await pg.waitForTimeout(300); await pg.click('#sheet.open [data-action=pay-confirm]'); },
    deuda: async () => { await pg.click('nav [data-action=tab][data-tab=debts]'); await pg.waitForTimeout(400); await pg.click('#view [data-action=edit]:has-text("Agregar")'); await pg.waitForSelector('#sheet.open #dName'); await pg.waitForTimeout(300);
      await pg.fill('#dName', 'Deuda F'); for (const [k, v] of [['#dBal', '123456'], ['#dMin', '10000'], ['#dApr', '20']]) if (await pg.$(k)) await pg.fill(k, v); await pg.click('#sheet.open [data-action=debt-save]'); },
    agregue: async () => { await pg.click('[data-lg-anotar]'); await pg.waitForSelector('#sheet.open .an-fila[data-an=add]'); await pg.waitForTimeout(300); await pg.click('#sheet.open .an-fila[data-an=add]'); await pg.waitForSelector('#sheet.open #fAmt'); await pg.waitForTimeout(300); await pg.fill('#fAmt', '4321'); await pg.click('#sheet.open [data-action=fund-save]'); },
    plan: async () => { await pg.evaluate(() => { S.planDone = false; delete S.bkAt; }); await pg.click('nav [data-action=tab][data-tab=debts]'); await pg.waitForTimeout(400); await pg.click('#view [data-action=wiz-open]'); await pg.waitForTimeout(500);
      for (let i = 0; i < 12; i++) { if (await pg.$('[data-action=wiz-finish]')) break; if (await pg.$('[data-action=wiz-next]')) await pg.click('[data-action=wiz-next]'); else if (await pg.$('[data-action=wiz-choose]')) await pg.click('[data-action=wiz-choose]'); await pg.waitForTimeout(400); }
      await pg.click('[data-action=wiz-finish]'); },
  };
  out.lleno = [];
  for (const a of Object.keys(ACC)) {
    await pg.evaluate(() => { localStorage.clear(); loadDemo('base'); delete S.demo; delete S.demoSig; S.toured = true; S.nameAsked = true; S.bkAt = '2026-11-10'; save(true); });
    await pg.reload(); await L.listo(pg); await pg.waitForTimeout(700);
    // relleno: lo que queda libre es menos que lo que crece el estado con la acción (20 letras de holgura)
    const lib = await pg.evaluate(() => { const k = KEY, v = localStorage.getItem(k); let lo = 0, hi = 1 << 24; while (lo < hi) { const m = (lo + hi + 1) >> 1; try { localStorage.setItem('relleno', '₡'.repeat(m)); lo = m; } catch (e) { hi = m - 1; } }
      localStorage.setItem('relleno', '₡'.repeat(Math.max(0, lo - 20))); let libre = 0; try { localStorage.setItem('prueba', 'x'.repeat(10)); libre = 10; localStorage.removeItem('prueba'); } catch (e) {} return { antes: v, relleno: lo - 20, libre10: libre }; });
    const toasts = []; await pg.exposeFunction('__t' + a, x => toasts.push(x)).catch(() => {});
    await pg.evaluate(n => { const e = document.getElementById('toast'); new MutationObserver(() => { if (e.classList.contains('on')) window[n](e.textContent.trim()); }).observe(e, { attributes: true, childList: true, subtree: true, characterData: true }); }, '__t' + a);
    await ACC[a](); await pg.waitForTimeout(3500);
    const r = await pg.evaluate(antes => { const v = localStorage.getItem(KEY); let ok = true; try { JSON.parse(v); } catch (e) { ok = false; }
      return { discoIgualAntes: v === antes, jsonSeLee: ok, memoriaDistintaDeDisco: JSON.stringify(S, restOut) !== v, deudasEnPantalla: S.debts.length, pagosEnPantalla: S.payments.length, fondoEnPantalla: S.fund.balance, planDone: S.planDone }; }, lib.antes);
    await pg.reload(); await L.listo(pg); await pg.waitForTimeout(500);
    const tr = await pg.evaluate(() => ({ deudas: S.debts.length, pagos: S.payments.length, fondo: S.fund.balance, planDone: S.planDone, aviso: document.getElementById('toast').textContent.trim() }));
    // (d) se libera espacio y se anota otra cosa: ¿entra la primera? (no: se perdió al recargar) — sin recargar, sí
    const caso = { a, relleno: lib.relleno, avisos: [...new Set(toasts)], ...r, trasRecargar: tr };
    out.lleno.push(caso); console.log('LLENO', a, JSON.stringify(caso));
  }
  // (d) sin recargar: lleno → pago (falla) → se libera espacio → otro pago → ¿quedan los dos?
  await pg.evaluate(() => { localStorage.clear(); loadDemo('base'); delete S.demo; delete S.demoSig; S.toured = true; S.nameAsked = true; S.bkAt = '2026-11-10'; save(true); }); await pg.reload(); await L.listo(pg); await pg.waitForTimeout(600);
  await pg.evaluate(() => { let lo = 0, hi = 1 << 24; while (lo < hi) { const m = (lo + hi + 1) >> 1; try { localStorage.setItem('relleno', '₡'.repeat(m)); lo = m; } catch (e) { hi = m - 1; } } localStorage.setItem('relleno', '₡'.repeat(lo - 20)); });
  const f0 = await pg.evaluate(() => S.fund.balance); console.log('fondo antes', f0);
  await ACC.agregue(); await pg.waitForTimeout(1500); await pg.evaluate(() => localStorage.removeItem('relleno')); await ACC.agregue(); await pg.waitForTimeout(1500);
  await pg.reload(); await L.listo(pg); out.liberar = await pg.evaluate(() => ({ fondo: S.fund.balance, entradas: (S.fund.log || []).length }));
  console.log('LIBERAR (fondo base 0? + 2×4321 esperado):', JSON.stringify(out.liberar));
  out.err = err; console.log('errores de consola:', err.length, err.slice(0, 3));
  fs.writeFileSync(SAL, JSON.stringify(out, null, 1)); await br.close(); await srv.close();
})().catch(e => { console.error('FALLA', e); process.exit(1); });
