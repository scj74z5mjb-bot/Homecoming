// Punto 3: el teléfono sin espacio. Modo «real»: otra clave llena la cuota hasta el borde. Modo «tira»: setItem tira QuotaExceededError para la clave de la app.
// Acciones con toques reales: Ya pagué (Hoy), agregar deuda (Deudas), Agregué al ahorro (Anotar), cambiar tema, restaurar un respaldo válido, Armá tu plan.
// Se anotan TODOS los avisos que salen (MutationObserver), si quedó guardado y qué queda al recargar.
const L = require('./lib.cjs'); const fs = require('fs'); const W = __dirname; const K = L.KEY;
const MODO = process.argv[2] || 'real';
const espia = () => { window.__avisos = []; const go = () => { const t = document.getElementById('toast'); if (!t) return setTimeout(go, 50);
  new MutationObserver(() => { if (t.classList.contains('on')) { const x = t.textContent; if (window.__avisos[window.__avisos.length - 1] !== x) window.__avisos.push(x); } }).observe(t, { attributes: true, childList: true, subtree: true, characterData: true }); };
  document.addEventListener('DOMContentLoaded', go); };
const tira = () => { const o = Storage.prototype.setItem; Storage.prototype.setItem = function (k, v) { if (window.__lleno && String(k).startsWith('homecoming.v7.proto')) { throw new DOMException('The quota has been exceeded.', 'QuotaExceededError'); } return o.call(this, k, v); }; };
async function llenar(pg) { // deja menos de 16 caracteres libres
  return pg.evaluate(() => { let lo = 0, hi = 12e6; localStorage.removeItem('relleno');
    while (hi - lo > 8) { const m = (lo + hi) >> 1; try { localStorage.setItem('relleno', 'x'.repeat(m)); lo = m; } catch (e) { hi = m; } }
    localStorage.setItem('relleno', 'x'.repeat(lo)); let libre = 0; try { for (libre = 1; libre < 64; libre++) localStorage.setItem('prueba', 'x'.repeat(libre)); } catch (e) {} localStorage.removeItem('prueba'); return { relleno: lo, libre: libre - 1 }; });
}
const avisos = pg => pg.evaluate(() => { const a = window.__avisos.slice(); window.__avisos.length = 0; return a; });
const acciones = {
  ya_pague: async pg => { await pg.click('nav [data-action=tab][data-tab=today]'); await pg.waitForTimeout(300); await pg.click('#view .pila [data-action=pay] >> nth=0'); await pg.waitForTimeout(600);
    await pg.click('#sheet.open [data-action=pay-confirm]'); await pg.waitForTimeout(900);
    const b = await pg.$('#sheet.open button[data-action]'); if (b) { const a = await b.getAttribute('data-action'); if (/pay-all|pay-part|pay-yes/.test(a)) { await b.click(); await pg.waitForTimeout(600); } }
    return pg.evaluate(() => S.payments.length); },
  agregar_deuda: async pg => { await pg.click('nav [data-action=tab][data-tab=debts]'); await pg.waitForTimeout(400); await pg.click('#view [data-action=edit][data-id=""]'); await pg.waitForTimeout(600);
    await pg.fill('#dName', 'Préstamo nuevo'); await pg.fill('#dBal', '300000'); if (await pg.$('#dApr')) await pg.fill('#dApr', '24'); await pg.fill('#dMin', '20000'); if (await pg.$('#dDue')) await pg.fill('#dDue', '10');
    await pg.click('#sheet.open [data-action=debt-save]'); await pg.waitForTimeout(900); return pg.evaluate(() => S.debts.length); },
  ahorro_anotar: async pg => { await pg.click('nav [data-action=tab][data-tab=progress]'); await pg.waitForTimeout(400); await pg.click('#view [data-action=fund][data-k=add]'); await pg.waitForTimeout(600);
    await pg.fill('#fAmt', '15000'); await pg.click('#sheet.open [data-action=fund-save]'); await pg.waitForTimeout(900); return pg.evaluate(() => S.fund.balance); },
  tema: async pg => { await L.cambiarTema(pg); await pg.waitForTimeout(600); return pg.evaluate(() => S.theme); },
  restaurar_valido: async pg => { await pg.click('nav [data-action=tab][data-tab=today]'); const r = await L.restaurar(pg, W + '/f/v8_cuotas.json', true); return pg.evaluate(() => S.debts.length); },
};
(async () => { const br = await L.chromium.launch(); const out = { modo: MODO };
  for (const [k, f] of Object.entries(acciones)) {
    const { ctx, pg, errs } = await L.nuevo(br, { init: MODO === 'tira' ? tira : () => {} }); await pg.addInitScript(espia);
    await L.sembrar(pg, 'cards'); await pg.waitForTimeout(300);
    const antes = await L.guardado(pg);
    let lleno = null; if (MODO === 'real') lleno = await llenar(pg); else await pg.evaluate(() => { window.__lleno = true; });
    await pg.mouse.click(5, 300); await pg.waitForTimeout(200); await avisos(pg); // un toque: HCUSER
    let valor, error = null; try { valor = await f(pg); } catch (e) { error = e.message.slice(0, 160); }
    await pg.waitForTimeout(3200); // también los avisos de logros
    const vistos = await avisos(pg); const despues = await L.guardado(pg);
    const enPantalla = await pg.evaluate(() => ({ debts: S.debts.length, payments: S.payments.length, fondo: S.fund.balance, theme: S.theme }));
    if (MODO === 'real') await pg.evaluate(() => localStorage.removeItem('relleno')); else await pg.evaluate(() => { window.__lleno = false; });
    await L.recargar(pg);
    const alRecargar = await pg.evaluate(() => ({ debts: S.debts.length, payments: S.payments.length, fondo: S.fund.balance, theme: S.theme }));
    out[k] = { lleno, valorTrasAccion: valor, error, avisos: vistos, guardoAlgo: despues !== antes, enPantalla, alRecargar, errores: errs.slice(0, 4) };
    console.log(k, JSON.stringify(out[k]));
    await ctx.close(); }
  fs.writeFileSync(W + '/lleno-' + MODO + '.json', JSON.stringify(out, null, 1)); await br.close(); })();
