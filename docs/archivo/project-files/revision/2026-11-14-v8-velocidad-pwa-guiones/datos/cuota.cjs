// Cuota de localStorage y qué pasa cuando setItem falla (QuotaExceededError). Chromium, 127.0.0.1:8303.
// Uso: node cuota.cjs
const L = require('./lib.cjs'); const fs = require('fs'); const path = require('path');
const out = { loadavg: L.loadavg() };
(async () => {
  const b = await L.launch();
  // 1. tamaño real de lo guardado después de abrir la app con cada conjunto
  for (const set of ['normal', 'pesado']) {
    const { page, ctx } = await L.newPage(b); await L.seed(page, set); await L.openApp(page); await page.waitForTimeout(2500);
    out['tam_' + set] = await page.evaluate(() => { const o = {}; let tot = 0; for (let i = 0; i < localStorage.length; i++) { const k = localStorage.key(i), v = localStorage.getItem(k); o[k] = v.length; tot += k.length + v.length; } o.__total = tot;
      const s = JSON.parse(localStorage.getItem('homecoming.v7.proto'));
      o.__porGasto = s.pro && s.pro.g.length ? +(JSON.stringify(s.pro.g).length / s.pro.g.length).toFixed(1) : null; o.__porPago = +(JSON.stringify(s.payments).length / s.payments.length).toFixed(1);
      o.__gastos = s.pro.g.length; o.__pagos = s.payments.length; const t0 = performance.now(); for (let i = 0; i < 20; i++) JSON.stringify(S); o.__stringifyMs = +((performance.now() - t0) / 20).toFixed(2);
      const t1 = performance.now(); for (let i = 0; i < 20; i++) localStorage.setItem('homecoming.v7.proto', JSON.stringify(S)); o.__saveMs = +((performance.now() - t1) / 20).toFixed(2); return o; });
    await ctx.close();
  }
  // 2. la cuota: el texto más largo que entra en una clave (búsqueda binaria, caracteres de 1 unidad UTF-16)
  { const { page, ctx } = await L.newPage(b); await page.goto(L.BASE + 'blank.html');
    out.cuota = await page.evaluate(() => { localStorage.clear(); let lo = 0, hi = 64 * 1024 * 1024; while (hi - lo > 1024) { const m = (lo + hi) >> 1; try { localStorage.setItem('x', 'a'.repeat(m)); lo = m; } catch (e) { hi = m; } } localStorage.clear();
      let lo2 = 0, hi2 = 64 * 1024 * 1024; while (hi2 - lo2 > 1024) { const m = (lo2 + hi2) >> 1; try { localStorage.setItem('x', 'ñ'.repeat(m)); lo2 = m; } catch (e) { hi2 = m; } } localStorage.clear();
      return { asciiChars: lo, enieChars: lo2 }; });
    await ctx.close(); }
  // 3. lleno: relleno que deja menos espacio que el estado; se anota un gasto por la app, se mira el aviso y se recarga
  const caso = async (nombre, prep) => {
    const { page, ctx, errs } = await L.newPage(b); await L.seed(page, 'pesado'); await L.openApp(page); await page.waitForTimeout(1500);
    await page.mouse.click(5, 5); // HCUSER: la persona ya tocó algo (spec 6bq.1: al arrancar no se avisa)
    const antes = await page.evaluate(() => S.pro.g.length);
    await page.evaluate(prep);
    await page.click('[data-lg-anotar]'); await page.waitForTimeout(600); await page.click('#sheet .an-fila[data-an=hand]'); await page.waitForTimeout(1200);
    await page.fill('#pfAmt', '7777'); await page.click('#sheet [data-action=pf-hand-add]'); await page.waitForTimeout(400);
    const r = await page.evaluate(() => ({ enMemoria: S.pro.g.length, aviso: (document.getElementById('toast') || {}).textContent || '', avisoVisible: !!(document.getElementById('toast') && document.getElementById('toast').classList.contains('on')),
      guardado: JSON.parse(localStorage.getItem('homecoming.v7.proto')).pro.g.length }));
    // un segundo cambio, después de 2 s (otro gasto)
    await page.waitForTimeout(2000); await page.click('[data-lg-anotar]'); await page.waitForTimeout(600); await page.click('#sheet .an-fila[data-an=hand]'); await page.waitForTimeout(1200);
    await page.fill('#pfAmt', '8888'); await page.click('#sheet [data-action=pf-hand-add]'); await page.waitForTimeout(400);
    r.segundo = await page.evaluate(() => ({ enMemoria: S.pro.g.length, aviso: (document.getElementById('toast') || {}).textContent || '', avisoVisible: document.getElementById('toast').classList.contains('on') }));
    await page.screenshot({ path: path.join(L.DIR, 'resultados', 'cuota-' + nombre + '.png') });
    await page.reload(); await page.waitForTimeout(2500);
    r.antes = antes; r.trasRecargar = await page.evaluate(() => ({ gastos: S.pro.g.length, onboarded: S.onboarded, deudas: S.debts.length })); r.errs = errs;
    await ctx.close(); return r;
  };
  out.lleno_relleno = await caso('relleno', () => { const cur = (localStorage.getItem('homecoming.v7.proto') || '').length; let lo = 0, hi = 64 * 1024 * 1024;
    while (hi - lo > 64) { const m = (lo + hi) >> 1; try { localStorage.setItem('relleno', 'a'.repeat(m)); lo = m; } catch (e) { hi = m; } } localStorage.setItem('relleno', 'a'.repeat(lo)); return lo; });
  out.lleno_setItem_tira = await caso('tira', () => { const o = Storage.prototype.setItem; Storage.prototype.setItem = function (k, v) { if (k === 'homecoming.v7.proto') { const e = new DOMException('lleno', 'QuotaExceededError'); throw e; } return o.call(this, k, v); }; });
  // 4. Armá tu plan / borradores: otras claves que también fallan en silencio (try/catch vacío): solo se lista dónde
  fs.mkdirSync(path.join(L.DIR, 'resultados'), { recursive: true }); fs.writeFileSync(path.join(L.DIR, 'resultados', 'cuota.json'), JSON.stringify(out, null, 1));
  console.log(JSON.stringify(out, null, 1));
  await b.close();
})();
