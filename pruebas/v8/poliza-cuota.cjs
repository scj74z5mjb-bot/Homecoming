// spec 6v8.25 (16 nov; Wil 19:31:58Z, «A. No guardar y avisar»; trae la regla 6bu.16 de la App): en un préstamo, si la póliza no es menor que la cuota,
// no se guarda nada de esa deuda y sale ins_bad en la línea de error, con el foco en el campo de la póliza. Sin recorte.
//  · la hoja de la deuda (debtSave, #dErr) y Armá tu plan (wizRead, #wErr), deuda guardada y nueva;
//  · cuota ₡215,000: póliza ₡300,000 → aviso y nada cambia; ₡215,000 → aviso (igual no es menos); ₡214,999 → se guarda tal cual;
//  · bajar la cuota por debajo de la póliza guardada → aviso; guardar sin tocar una póliza ≥ cuota que ya estaba → nada cambia y sin aviso;
//  · póliza vacía → se guarda sin póliza; un error de antes (sin tasa) sale primero; ya no está el aviso gris de antes (prov_recorte);
//  · español con el texto aprobado (6bu.11) e inglés con «installment» (Wil 16 nov 21:31:36Z, «Sí, con installment»), 390 y 320 px sin salirse.
// Escrita antes de la capa: con la app del recorte (capa 31 de K108) falla. Uso (desde pruebas/): NODE_PATH=$(npm root -g) node v8/poliza-cuota.cjs
// APP= otra index.html · MUTANTE=1 apaga la capa (window.__v8PolizaCuota=false; tiene que fallar)
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
const CHROME = process.env.CHROME || '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome';
const fallas = []; let casos = 0;
const ok = (c, m) => { casos++; if (!c) fallas.push(m); };
const TXT = { es: 'La póliza tiene que ser menos que la cuota.', en: 'Insurance must be less than the installment.' };   // 6bu.11 y 16 nov 21:31:36Z, aprobados por Wil
const CUOTA = 215000;
const deuda = (min, ins) => ({ id: 'p', name: 'Préstamo', type: 'loan', balance: 5000000, apr: 24, min, ins, due: 5, b0: 5000000 });

async function abrir(br, lang, W, debts) {
  const ctx = await br.newContext({ serviceWorkers: 'block', viewport: { width: W, height: 844 } }); const pg = await ctx.newPage();
  const err = []; pg.on('pageerror', e => err.push(String(e.message).slice(0, 160)));
  if (process.env.MUTANTE === '1') await pg.addInitScript(() => { window.__v8PolizaCuota = false; });
  await pg.clock.setFixedTime(new Date('2026-11-16T10:00:00-06:00'));
  await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof loadDemo === 'function');
  await pg.evaluate(([l, ds]) => { loadDemo('base'); S.onboarded = true; S.toured = true; S.lang = l; S.tips = { today: 1, debts: 1, savings: 1, progress: 1 };
    S.debts = ds; S.budget = 400000; S.payments = []; save(true); tab = 'debts'; render(); }, [lang, debts]);
  await pg.waitForTimeout(300);
  return { ctx, pg, err };
}
// si el formulario ya se cerró (la app de antes guarda), no se cuelga: lo cuenta como falla y sigue
async function escribir(pg, id, v) { if (!await pg.isVisible('#' + id)) { ok(false, `#${id} no está a la vista: el formulario se cerró`); return; } await pg.fill('#' + id, v); await pg.waitForTimeout(100); }
// el día de pago: lista nativa en la v8 (6v8.23) o campo en la app de antes
async function dia(pg, id, v) { const tag = await pg.evaluate(id => { const e = document.getElementById(id); return e && e.tagName; }, id); if (tag === 'SELECT') await pg.selectOption('#' + id, v); else if (tag) await pg.fill('#' + id, v); await pg.waitForTimeout(100); }
const deudas = pg => pg.evaluate(() => JSON.stringify(S.debts));
// la línea de error, el foco y lo que queda del aviso de antes
const VER = ([errId, campo]) => {
  const e = document.getElementById(errId), r = e && e.getBoundingClientRect();
  const vis = !!(e && e.checkVisibility() && e.textContent.trim());
  return { vis, txt: e ? e.textContent : null, foco: document.activeElement && document.activeElement.id, campo: !!document.getElementById(campo),
    dentro: vis ? r.left >= 0 && r.right <= innerWidth + 0.5 : null, sinScroll: document.documentElement.scrollWidth <= innerWidth,
    viejo: document.querySelectorAll('[data-prov=recorte]').length };
};

(async () => {
  if (!fs.existsSync(APP)) { console.log('no está ' + APP); process.exit(1); }
  const br = await chromium.launch({ executablePath: CHROME }); const R = {};
  for (const lang of ['es', 'en']) for (const W of [390, 320]) {
    const et0 = `${lang}_${W}`;
    const avisa = async (pg, errId, campo, et, antes) => {
      const L = await pg.evaluate(VER, [errId, campo]); R[et] = L;
      ok(L.vis && L.txt === TXT[lang], `${et}: la línea de error dice «${L.txt}» (visible ${L.vis}), quiero «${TXT[lang]}»`);
      ok(L.foco === campo, `${et}: el foco está en #${L.foco}, no en #${campo}`);
      ok(L.campo, `${et}: el formulario se cerró`); ok(L.dentro !== false && L.sinScroll, `${et}: el aviso se sale de la pantalla`);
      ok(L.viejo === 0, `${et}: sigue el aviso gris de antes (prov_recorte)`);
      if (antes != null) { const d = await deudas(pg); ok(d === antes, `${et}: S.debts cambió: ${d.slice(0, 220)}`); }
    };
    const noAvisa = async (pg, errId, et) => { const L = await pg.evaluate(VER, [errId, 'x']); R[et] = L; ok(!(L.vis && L.txt === TXT[lang]), `${et}: control: el aviso no tenía que salir`); ok(L.viejo === 0, `${et}: sigue el aviso gris de antes`); };
    // 750 ms antes de cada toque: la capa 26 (6v8.19, doble clic) no acepta el mismo botón de guardar dos veces en 700 ms
    const guardar = async pg => { await pg.waitForTimeout(750); if (!await pg.$('#sheet [data-action=debt-save]')) return; await pg.click('#sheet [data-action=debt-save]'); await pg.waitForTimeout(450); };

    // ---- la hoja de una deuda guardada: 300,000 y 215,000 no; 214,999 sí ----
    { const et = `${et0}_hoja`; const { ctx, pg, err } = await abrir(br, lang, W, [deuda(CUOTA, 0)]);
      const antes = await deudas(pg);
      await pg.evaluate(() => shDebt('p')); await pg.waitForTimeout(500);
      await escribir(pg, 'dIns', '300000'); await guardar(pg); await avisa(pg, 'dErr', 'dIns', `${et}_300000`, antes);
      await escribir(pg, 'dIns', '215000'); await guardar(pg); await avisa(pg, 'dErr', 'dIns', `${et}_215000_igual`, antes);
      await escribir(pg, 'dIns', '214999'); await guardar(pg);
      const g = await pg.evaluate(() => S.debts.find(d => d.id === 'p')), cerro = await pg.evaluate(() => !document.getElementById('dIns'));
      ok(g && g.ins === 214999 && g.min === CUOTA && cerro, `${et}_214999: no se guardó tal cual (ins ${g && g.ins}, min ${g && g.min}, hoja cerrada ${cerro})`);
      ok(err.length === 0, `${et}: errores de consola ${JSON.stringify(err)}`); await ctx.close(); }
    // ---- bajar la cuota por debajo de la póliza guardada ----
    { const et = `${et0}_hoja_baja_cuota`; const { ctx, pg, err } = await abrir(br, lang, W, [deuda(CUOTA, 210000)]);
      const antes = await deudas(pg);
      await pg.evaluate(() => shDebt('p')); await pg.waitForTimeout(500);
      await escribir(pg, 'dMin', '200000'); await guardar(pg); await avisa(pg, 'dErr', 'dIns', et, antes);
      ok(err.length === 0, `${et}: errores de consola ${JSON.stringify(err)}`); await ctx.close(); }
    // ---- lo guardado no se toca: póliza ≥ cuota que ya estaba, guardar sin tocar ----
    { const et = `${et0}_hoja_sin_tocar`; const { ctx, pg, err } = await abrir(br, lang, W, [deuda(CUOTA, 300000)]);
      await pg.evaluate(() => shDebt('p')); await pg.waitForTimeout(500);
      await noAvisa(pg, 'dErr', `${et}_al_abrir`);
      await guardar(pg);
      const g = await pg.evaluate(() => S.debts.find(d => d.id === 'p')), cerro = await pg.evaluate(() => !document.getElementById('dIns'));
      ok(g && g.ins === 300000 && g.min === CUOTA, `${et}: lo guardado cambió (ins ${g && g.ins}, min ${g && g.min}); tenía que quedar 300000 / ${CUOTA}`);
      ok(cerro, `${et}: la hoja no se cerró al guardar sin tocar`);
      // cambiar otra cosa (el nombre) tampoco avisa ni toca la póliza
      await pg.evaluate(() => shDebt('p')); await pg.waitForTimeout(500); await escribir(pg, 'dName', 'Banco'); await guardar(pg);
      const g2 = await pg.evaluate(() => S.debts.find(d => d.id === 'p'));
      ok(g2 && g2.name === 'Banco' && g2.ins === 300000, `${et}_otro_campo: (nombre ${g2 && g2.name}, ins ${g2 && g2.ins})`);
      ok(err.length === 0, `${et}: errores de consola ${JSON.stringify(err)}`); await ctx.close(); }
    // ---- una deuda nueva desde la hoja ----
    { const et = `${et0}_hoja_nueva`; const { ctx, pg, err } = await abrir(br, lang, W, [deuda(CUOTA, 0)]);
      const antes = await deudas(pg);
      await pg.evaluate(() => shDebt()); await pg.waitForTimeout(500);
      await pg.click('#dType [data-v=loan]'); await pg.waitForTimeout(200);
      await escribir(pg, 'dName', 'Carro'); await escribir(pg, 'dBal', '3000000'); await escribir(pg, 'dApr', '18'); await escribir(pg, 'dMin', '215000');
      await escribir(pg, 'dIns', '215000'); await guardar(pg); await avisa(pg, 'dErr', 'dIns', `${et}_215000`, antes);
      await escribir(pg, 'dIns', ''); await guardar(pg);
      const n = await pg.evaluate(() => S.debts.find(d => d.name === 'Carro'));
      ok(n && n.ins === 0 && n.min === CUOTA, `${et}_sin_poliza: control: sin póliza no se guardó (${JSON.stringify(n)})`);
      ok(err.length === 0, `${et}: errores de consola ${JSON.stringify(err)}`); await ctx.close(); }

    // ---- Armá tu plan, deuda nueva ----
    { const et = `${et0}_wiz`; const { ctx, pg, err } = await abrir(br, lang, W, [deuda(CUOTA, 0)]);
      await pg.evaluate(() => { wizOpen(); }); await pg.waitForTimeout(300);
      await pg.evaluate(() => { wiz.step = 1; wiz.edit = null; render(); }); await pg.waitForTimeout(300);
      await pg.click('#wType [data-v=loan]'); await pg.waitForTimeout(150);
      await escribir(pg, 'wName', 'Carro'); await escribir(pg, 'wBal', '3000000'); await dia(pg, 'wDue', '5'); await escribir(pg, 'wMin', '215000'); await escribir(pg, 'wIns', '300000');
      const r0 = await pg.evaluate(() => [wizRead().err, t('wz_err_rate')]);
      ok(r0[0] === r0[1], `${et}_sin_tasa: el error de antes (sin tasa) no sale primero: «${r0[0]}»`);
      await escribir(pg, 'wApr', '18');
      const antes = await pg.evaluate(() => JSON.stringify(wiz.debts));
      for (const v of ['300000', '215000']) {
        await escribir(pg, 'wIns', v);
        const e = await pg.evaluate(() => wizRead().err); ok(e === TXT[lang], `${et}_${v}: wizRead da «${e}»`);
        await pg.waitForTimeout(750); if (await pg.$('[data-action=wiz-add]')) { await pg.click('[data-action=wiz-add]'); await pg.waitForTimeout(350); }
        await avisa(pg, 'wErr', 'wIns', `${et}_${v}_agregar`, null);
        const d = await pg.evaluate(() => JSON.stringify(wiz.debts)); ok(d === antes, `${et}_${v}: «Agregar» guardó algo en wiz.debts`);
      }
      await escribir(pg, 'wIns', '214999');
      const r = await pg.evaluate(() => { const x = wizRead(); return { err: x.err, ins: x.d.ins }; });
      ok(r.err === '' && r.ins === 214999, `${et}_214999: wizRead da err «${r.err}», ins ${r.ins}`);
      ok(err.length === 0, `${et}: errores de consola ${JSON.stringify(err)}`); await ctx.close(); }
    // ---- Armá tu plan, editar una guardada: sin tocar se queda; bajar la cuota avisa ----
    for (const [caso, ins, cambio, espera] of [['sin_tocar', 300000, null, 'nada'], ['baja_cuota', 210000, ['wMin', '200000'], 'aviso']]) {
      const et = `${et0}_wiz_${caso}`; const { ctx, pg, err } = await abrir(br, lang, W, [deuda(CUOTA, ins)]);
      await pg.evaluate(() => { wizOpen(); }); await pg.waitForTimeout(300);
      // lo mismo que el botón de editar del paso 1 (case 'wiz-edit'): render y wizFill con la deuda guardada
      await pg.evaluate(() => { wiz.step = 1; const i = wiz.debts.findIndex(d => d.id === 'p'); wiz.edit = i; wizDir = 'none'; render(); wizFill(wiz.debts[i]); }); await pg.waitForTimeout(300);
      if (cambio) await escribir(pg, cambio[0], cambio[1]);
      const r = await pg.evaluate(() => { const x = wizRead(); return { err: x.err, ins: x.d.ins, min: x.d.min }; }); R[et] = r;
      if (espera === 'nada') ok(r.err === '' && r.ins === ins && r.min === CUOTA, `${et}: sin tocar cambió: err «${r.err}», ins ${r.ins}, min ${r.min}`);
      else ok(r.err === TXT[lang], `${et}: wizRead da «${r.err}»`);
      ok(err.length === 0, `${et}: errores de consola ${JSON.stringify(err)}`); await ctx.close();
    }
  }
  // ---- el texto aprobado en el diccionario y nada del aviso de antes ----
  { const { ctx, pg } = await abrir(br, 'es', 390, [deuda(CUOTA, 0)]);
    const d = await pg.evaluate(() => ({ es: I18N.es.ins_bad, en: I18N.en.ins_bad, viejo: 'prov_recorte' in I18N.es || 'prov_recorte' in I18N.en }));
    ok(d.es === TXT.es && d.en === TXT.en, `I18N: ins_bad es «${d.es}» / «${d.en}»`); ok(!d.viejo, 'I18N: sigue prov_recorte'); await ctx.close(); }
  await br.close();
  console.log(JSON.stringify(R, null, 1));
  console.log(`poliza-cuota: ${casos - fallas.length} de ${casos}`); fallas.forEach(f => console.log('FALLA ' + f));
  process.exit(fallas.length ? 1 : 0);
})();
