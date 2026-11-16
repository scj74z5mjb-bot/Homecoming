// spec 6v8.14 (pruebas adversariales de la v8, H1): en la hoja de una deuda, la tasa en blanco no es 0 %: es una tasa que la persona no dio.
// Se guarda como el «No la sé» de Armá tu plan (apr = el máximo legal de la moneda, aprUnknown), con los avisos que ya existen.
// Lo esperado sale de RATE_CAP y de los textos del diccionario, no del código de la capa.
// Uso (desde pruebas/): NODE_PATH=$(npm root -g) node v8/tasablanco.cjs   · APP= otra index.html · MUTANTE=1 apaga el arreglo (tiene que fallar)
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
const CHROME = process.env.CHROME || '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome';
const fallas = []; let casos = 0;
const ok = (c, m) => { casos++; if (!c) fallas.push(m); };

async function pagina(ctx, lang, cur) {
  const pg = await ctx.newPage(); pg.__err = []; pg.on('pageerror', e => pg.__err.push(String(e.message).slice(0, 160)));
  await pg.clock.setFixedTime(new Date('2026-11-11T10:00:00-06:00'));
  await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof loadDemo === 'function' && typeof shDebt === 'function');
  if (process.env.MUTANTE === '1') await pg.evaluate(() => { window.__v8TasaBlanco = false; });
  await pg.evaluate(([l, c]) => { loadDemo('base'); S.onboarded = true; S.toured = true; S.tips = { today: 1, debts: 1, savings: 1, progress: 1 }; S.lang = l; if (c) S.cur = c; save(true); tab = 'debts'; render(); }, [lang, cur]);
  await pg.waitForTimeout(300);
  return pg;
}
// la hoja de una deuda: nueva (sin id) o una que ya está; llena lo que se pide y toca «Guardar»
async function hoja(pg, id, campos, tipo) {
  await pg.evaluate(i => { closeSheet && closeSheet(true); shDebt(i || undefined); }, id); await pg.waitForTimeout(350);
  if (tipo) { await pg.click(`#sheet #dType [data-v=${tipo}]`); await pg.waitForTimeout(150); }
  // el día es una lista nativa desde 6v8.23 (capa 29): se elige, no se escribe
  for (const [k, v] of Object.entries(campos)) { if (await pg.evaluate(s => { const e = document.querySelector(s); return !!e && e.tagName === 'SELECT'; }, '#sheet #' + k)) await pg.selectOption('#sheet #' + k, v); else await pg.fill('#sheet #' + k, v); }
  await pg.click('#sheet [data-action=debt-save]'); await pg.waitForTimeout(500);
}
const ULTIMA = () => { const d = S.debts[S.debts.length - 1]; return { id: d.id, name: d.name, apr: d.apr, unk: !!d.aprUnknown, cap: capRate(), type: d.type }; };

(async () => {
  if (!fs.existsSync(APP)) { console.log('no está ' + APP); process.exit(1); }
  const br = await chromium.launch({ executablePath: CHROME });
  for (const [lang, cur] of [['es', null], ['en', null], ['es', '$']]) {
    const caso = `${lang} ${cur || '₡'}`;
    const ctx = await br.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: 'block', reducedMotion: 'reduce' });
    const pg = await pagina(ctx, lang, cur);
    const CAP = await pg.evaluate(() => RATE_CAP[S.cur] || RATE_CAP['₡']);
    ok(CAP === (cur === '$' ? 30.11 : 36.48), `${caso}: el máximo legal es ${CAP}`);
    // 1 · tarjeta nueva con la tasa en blanco: queda con el máximo legal y como no sabida
    await hoja(pg, null, { dName: 'BAC', dBal: '2000000', dApr: '', dMin: '80000', dDue: '10' });
    const a = await pg.evaluate(ULTIMA);
    ok(a.name === 'BAC' && a.apr === CAP && a.unk, `${caso}: tarjeta con la tasa en blanco quedó en ${a.apr}% (no sabida: ${a.unk}); se esperaba ${CAP}% no sabida`);
    // los avisos que ya existen: la hoja de la deuda dice «(el máximo legal)» y Hoy pide «Revisá una tasa» con esa deuda
    // los avisos que ya existen: la hoja de la deuda («Sus datos») dice «… (el máximo legal)» y los próximos pasos piden «Revisá una tasa» con esa deuda
    const av = await pg.evaluate(id => { closeSheet && closeSheet(true); shHist(id); const hojaTxt = document.querySelector('#sheet').innerText; closeSheet(true);
      const st = stepsList().find(x => x.k === 'rate');
      return { hoja: hojaTxt.includes(t('dv_apr_guess', { apr: S.debts.find(d => d.id === id).apr })), paso: st ? st.b : '' }; }, a.id);
    ok(av.hoja, `${caso}: la hoja de la tarjeta no dice «${CAP}% (el máximo legal)»`);
    ok(av.paso.includes('BAC') && av.paso.includes(String(CAP)), `${caso}: los próximos pasos no piden revisar la tasa de BAC («${av.paso.slice(0, 80)}»)`);
    // 2 · un «0» escrito es 0 % y no es supuesta
    await pg.evaluate(() => { tab = 'debts'; render(); });
    await hoja(pg, null, { dName: 'Familia', dBal: '300000', dApr: '0', dMin: '20000', dDue: '5' }, 'loan');
    const b = await pg.evaluate(ULTIMA);
    ok(b.apr === 0 && !b.unk, `${caso}: préstamo con «0» quedó en ${b.apr}% (no sabida: ${b.unk}); se esperaba 0 % sabida`);
    // 3 · cambiar una deuda que ya tenía tasa y dejar la tasa en blanco: queda como no sabida, no en 0
    const id0 = await pg.evaluate(() => S.debts.find(d => d.type !== 'cuotas' && d.apr > 0 && !d.aprUnknown).id);
    await hoja(pg, id0, { dApr: '' });
    const c = await pg.evaluate(id => { const d = S.debts.find(x => x.id === id); return { apr: d.apr, unk: !!d.aprUnknown }; }, id0);
    ok(c.apr === CAP && c.unk, `${caso}: al borrar la tasa de una deuda quedó en ${c.apr}% (no sabida: ${c.unk})`);
    // 4 · cambiar otra cosa de esa deuda sin tocar la tasa: sigue no sabida, con la misma tasa
    await hoja(pg, id0, { dName: 'Otro nombre' });
    const d2 = await pg.evaluate(id => { const d = S.debts.find(x => x.id === id); return { apr: d.apr, unk: !!d.aprUnknown, name: d.name }; }, id0);
    ok(d2.name === 'Otro nombre' && d2.apr === CAP && d2.unk, `${caso}: al cambiar el nombre la tasa quedó ${d2.apr}% (no sabida: ${d2.unk})`);
    // 5 · escribir la tasa real la deja sabida
    await hoja(pg, id0, { dApr: '24' });
    const e = await pg.evaluate(id => { const d = S.debts.find(x => x.id === id); return { apr: d.apr, unk: !!d.aprUnknown }; }, id0);
    ok(e.apr === 24 && !e.unk, `${caso}: con la tasa real quedó ${e.apr}% (no sabida: ${e.unk})`);
    // 6 · compra a cuotas: sin tasa (0, F1), nunca supuesta
    await hoja(pg, null, { dName: 'Tele', dMin: '25000', dLeft: '6', dDue: '20' }, 'cuotas');
    const f = await pg.evaluate(ULTIMA);
    ok(f.type === 'cuotas' && f.apr === 0 && !f.unk, `${caso}: la compra a cuotas quedó con ${f.apr}% (no sabida: ${f.unk})`);
    ok(!pg.__err.length, `${caso}: errores de consola: ${pg.__err.slice(0, 3).join(' | ')}`);
    await ctx.close();
  }
  await br.close();
  console.log(`${casos - fallas.length} de ${casos} · tasa en blanco en la hoja de una deuda = no sabida, con el máximo legal (spec 6v8.14)`);
  for (const f of fallas.slice(0, 20)) console.log(' ✗ ' + f);
  process.exit(fallas.length ? 1 : 0);
})();
