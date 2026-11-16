// spec 6v8.25 (16 nov; K108; Wil, «Si dele»): Armá tu plan y la hoja de la deuda avisan cuando bajan la póliza a la cuota. TEXTO PROVISIONAL.
//  · el aviso ([data-prov=recorte], data-provisional="1") sale debajo del campo de pólizas de un préstamo cuando póliza > cuota > 0;
//  · el número del aviso es lo que se guarda: la hoja con «Guardar» (S.debts) y Armá tu plan con wizRead() (lo que guarda «Agregar»);
//  · controles: póliza igual a la cuota, sin cuota, tarjeta, compra a cuotas, corregir la póliza, subir la cuota; datos viejos al abrir;
//  · aria-live="polite" y el campo lo nombra con aria-describedby; español e inglés; 320 px sin salirse.
// Escrita antes de la capa 31: con la app sin la capa falla.
// Uso (desde pruebas/): NODE_PATH=$(npm root -g) node v8/aviso-recorte.cjs   · APP= otra index.html · MUTANTE=1 apaga la capa (tiene que fallar)
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
const CHROME = process.env.CHROME || '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome';
const fallas = []; let casos = 0;
const ok = (c, m) => { casos++; if (!c) fallas.push(m); };
const TXT = {   // spec 6v8.25, letra por letra (provisional); {min} con money()
  es: m => `Las pólizas no pueden ser más que la cuota. Al guardar quedan en ${m}.`,
  en: m => `Insurance can't be more than the installment. When you save, it stays at ${m}.` };
const deuda = (type, min, ins) => ({ id: 'p', name: 'Préstamo', type, balance: 100000, apr: 24, min, ins, due: 5, b0: 100000 });

async function abrir(br, lang, W, debts) {
  const ctx = await br.newContext({ serviceWorkers: 'block', viewport: { width: W, height: 844 } }); const pg = await ctx.newPage();
  const err = []; pg.on('pageerror', e => err.push(String(e.message).slice(0, 160)));
  await pg.clock.setFixedTime(new Date('2026-11-16T10:00:00-06:00'));
  await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof loadDemo === 'function');
  if (process.env.MUTANTE === '1') await pg.evaluate(() => { window.__v8AvisoRecorte = false; });
  await pg.evaluate(([l, ds]) => { loadDemo('base'); S.onboarded = true; S.toured = true; S.lang = l; S.tips = { today: 1, debts: 1, savings: 1, progress: 1 };
    S.debts = ds; S.budget = 20000; S.payments = []; save(true); tab = 'debts'; render(); }, [lang, debts]);
  await pg.waitForTimeout(300);
  return { ctx, pg, err };
}
// lo que se ve del aviso en el formulario abierto
const LEER = (campo) => {
  const av = [...document.querySelectorAll('[data-prov=recorte]')].filter(e => e.checkVisibility());
  const c = document.getElementById(campo), a = av[0];
  const r = a && a.getBoundingClientRect();
  return { n: av.length, txt: a ? a.textContent : null, prov: a ? a.dataset.provisional === '1' : null, live: a ? a.getAttribute('aria-live') : null,
    nombra: !!(a && a.id && c && (c.getAttribute('aria-describedby') || '').split(/\s+/).includes(a.id)),
    dentro: a ? r.left >= 0 && r.right <= innerWidth + 0.5 : null, sinScroll: document.documentElement.scrollWidth <= innerWidth,
    total: document.querySelectorAll('[data-prov=recorte]').length, b: a ? a.querySelectorAll('*').length : null };
};
async function escribir(pg, id, v) { await pg.fill('#' + id, v); await pg.waitForTimeout(120); }

(async () => {
  if (!fs.existsSync(APP)) { console.log('no está ' + APP); process.exit(1); }
  const br = await chromium.launch({ executablePath: CHROME }); const R = {};
  const mon = (pg, n) => pg.evaluate(n => money(n), n);
  for (const lang of ['es', 'en']) for (const W of [390, 320]) {
    const et0 = `${lang}_${W}`;
    const sale = async (pg, campo, et, min) => {
      const L = await pg.evaluate(LEER, campo); R[et] = L;
      const m = await mon(pg, min);
      ok(L.n === 1, `${et}: el aviso no se ve (n=${L.n})`);
      if (L.n) {
        ok(L.txt === TXT[lang](m), `${et}: texto «${L.txt}», quiero «${TXT[lang](m)}»`);
        ok(L.prov === true, `${et}: sin data-provisional="1"`); ok(L.live === 'polite', `${et}: sin aria-live="polite"`);
        ok(L.nombra, `${et}: #${campo} no lo nombra con aria-describedby`); ok(L.dentro && L.sinScroll, `${et}: se sale de la pantalla`);
        ok(L.b === 0, `${et}: el aviso trae HTML adentro`);
      }
    };
    const noSale = async (pg, campo, et) => { const L = await pg.evaluate(LEER, campo); R[et] = L; ok(L.n === 0, `${et}: control: el aviso no tenía que salir («${L.txt}»)`); };

    // ---- la hoja de la deuda ----
    { const et = `${et0}_hoja`; const { ctx, pg, err } = await abrir(br, lang, W, [deuda('loan', 3000, 0)]);
      await pg.evaluate(() => shDebt('p')); await pg.waitForTimeout(500);
      await noSale(pg, 'dIns', `${et}_al_abrir_sin_poliza`);
      await escribir(pg, 'dIns', '5000'); await sale(pg, 'dIns', `${et}_mayor`, 3000);
      await escribir(pg, 'dIns', '3000'); await noSale(pg, 'dIns', `${et}_igual`);
      await escribir(pg, 'dIns', '5000'); await escribir(pg, 'dMin', '6000'); await noSale(pg, 'dIns', `${et}_sube_la_cuota`);
      await escribir(pg, 'dMin', ''); await noSale(pg, 'dIns', `${et}_sin_cuota`);
      await escribir(pg, 'dMin', '3,000'); await sale(pg, 'dIns', `${et}_cuota_con_coma`, 3000);
      await escribir(pg, 'dIns', '5000.50'); await sale(pg, 'dIns', `${et}_con_centimos`, 3000);
      await pg.click('#sheet [data-action=debt-save]'); await pg.waitForTimeout(500);
      const g = await pg.evaluate(() => S.debts.find(d => d.id === 'p'));
      ok(g && g.ins === 3000 && g.min === 3000, `${et}: lo guardado (ins ${g && g.ins}, min ${g && g.min}) no es el número del aviso (3000)`);
      ok(err.length === 0, `${et}: errores de consola ${JSON.stringify(err)}`); await ctx.close(); }
    { const et = `${et0}_hoja_vieja`; const { ctx, pg, err } = await abrir(br, lang, W, [deuda('loan', 3000, 5000)]);
      await pg.evaluate(() => shDebt('p')); await pg.waitForTimeout(500);
      await sale(pg, 'dIns', `${et}_al_abrir`, 3000);
      ok(err.length === 0, `${et}: errores de consola ${JSON.stringify(err)}`); await ctx.close(); }
    for (const ty of ['card', 'cuotas']) { const et = `${et0}_hoja_${ty}`; const { ctx, pg, err } = await abrir(br, lang, W, [deuda(ty, 3000, 0)]);
      await pg.evaluate(() => shDebt('p')); await pg.waitForTimeout(500);
      await pg.evaluate(() => { const i = document.getElementById('dIns'); if (i) { i.value = '5000'; i.dispatchEvent(new Event('input', { bubbles: true })); } }); await pg.waitForTimeout(150);
      await noSale(pg, 'dIns', `${et}_control`);
      ok(err.length === 0, `${et}: errores de consola ${JSON.stringify(err)}`); await ctx.close(); }

    // ---- Armá tu plan ----
    { const et = `${et0}_wiz`; const { ctx, pg, err } = await abrir(br, lang, W, [deuda('loan', 3000, 0)]);
      await pg.evaluate(() => { wizOpen(); }); await pg.waitForTimeout(300);
      await pg.evaluate(() => { wiz.step = 1; wiz.edit = null; render(); }); await pg.waitForTimeout(300);
      await pg.click('#wType [data-v=loan]'); await pg.waitForTimeout(150);
      await escribir(pg, 'wName', 'Otro'); await escribir(pg, 'wBal', '200000'); await escribir(pg, 'wApr', '20');
      await escribir(pg, 'wMin', '3000'); await escribir(pg, 'wIns', '5000'); await sale(pg, 'wIns', `${et}_mayor`, 3000);
      const r = await pg.evaluate(() => wizRead().d); ok(r.ins === 3000, `${et}: wizRead guarda ins ${r.ins}, el aviso dice 3000`);
      await escribir(pg, 'wIns', '3000'); await noSale(pg, 'wIns', `${et}_igual`);
      await escribir(pg, 'wIns', '5000'); await escribir(pg, 'wMin', ''); await noSale(pg, 'wIns', `${et}_sin_cuota`);
      await escribir(pg, 'wMin', '3000'); await sale(pg, 'wIns', `${et}_otra_vez`, 3000);
      await pg.click('#wType [data-v=card]'); await pg.waitForTimeout(200); await noSale(pg, 'wIns', `${et}_tarjeta`);
      await pg.click('#wType [data-v=cuotas]'); await pg.waitForTimeout(200); await noSale(pg, 'wIns', `${et}_cuotas`);
      await pg.click('#wType [data-v=loan]'); await pg.waitForTimeout(200); await sale(pg, 'wIns', `${et}_vuelve_a_prestamo`, 3000);
      ok(err.length === 0, `${et}: errores de consola ${JSON.stringify(err)}`); await ctx.close(); }
    { const et = `${et0}_wiz_vieja`; const { ctx, pg, err } = await abrir(br, lang, W, [deuda('loan', 3000, 5000)]);
      await pg.evaluate(() => { wizOpen(); }); await pg.waitForTimeout(300);
      // lo mismo que el botón de editar del paso 1 (case 'wiz-edit'): render y wizFill con la deuda guardada
      await pg.evaluate(() => { wiz.step = 1; const i = wiz.debts.findIndex(d => d.id === 'p'); wiz.edit = i; wizDir = 'none'; render(); wizFill(wiz.debts[i]); }); await pg.waitForTimeout(300);
      await sale(pg, 'wIns', `${et}_al_editar`, 3000);
      ok(err.length === 0, `${et}: errores de consola ${JSON.stringify(err)}`); await ctx.close(); }
  }
  await br.close();
  console.log(JSON.stringify(R, null, 1));
  console.log(`aviso-recorte: ${casos - fallas.length} de ${casos}`); fallas.forEach(f => console.log('FALLA ' + f));
  process.exit(fallas.length ? 1 : 0);
})();
