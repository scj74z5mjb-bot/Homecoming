// Copiada de la nota de Revisión del 25 nov (/mnt/project-files/revision/2026-11-25-d5/sonda/d5-revision.cjs, md5 b415222d). Cambios: los 7 ejemplos por defecto, APP por defecto
// la app de esta rama, y los mutantes en HC_SCRATCH o en la carpeta temporal, no al lado del repo. Sale con 1 si algo falla.
// Revisión: D5 (spec 6v8.82, K097) con la unión, por los toques. Mira lo que la prueba del Constructor (v8/d5-titulo.cjs) y la de Kimi (k6/k097.py) no miran:
//  a) volver al paso 4 con el atrás del teléfono (history.back), no solo con «‹ Atrás»;
//  b) volver al paso 4 desde atrás (paso 3 → «Siguiente»);
//  c) tocar el sugerido también cambia el título a «Tu plan empieza por…» (punto 2: «si tocaste un camino… también la primera vez»);
//  d) la misma pasada, pausada con el logo y abierta otra vez (wizPausa): sigue lleno el que tocaste y «Tu plan empieza por…»;
//  f) otra pasada («‹ Atrás» hasta el paso 0, «Después» y abrir otra vez): lleno el sugerido y «Te sugiero…», como la primera vez (punto 1: «en esta pasada»);
//  e) al revisar el plan ya armado después de elegir: lleno el guardado y «Tu plan empieza por…» (control).
// Se entra a Armá tu plan por los toques (el botón que lo abre; si no se ve, wizOpen() y se dice). Los títulos esperados salen de t() con wizTarget(), como la app.
// Sin nada que elegir (solo compras a cuotas) la app salta el paso 4: se comprueba que wizChoice() sea falso y se anota, no se cuenta como falla.
// Uso: APP=…/index.html DEMOS=base,cards LANGS=es,en ANCHOS=390,320 MUTANTE=1|2|3|4|5 NODE_PATH=… CHROME=… node d5-revision.cjs
const fs = require('fs'), os = require('os'), path = require('path'), crypto = require('crypto'); const { chromium } = require('playwright');
let APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
const md5 = f => crypto.createHash('md5').update(fs.readFileSync(f)).digest('hex').slice(0, 8);
const MUT = {
  1: ['el título sin la condición de 6v8.82', [["t(needsPlan()&&!wiz.picked?'wz4_sug_h':'wz4_mine_h'", "t(needsPlan()?'wz4_sug_h':'wz4_mine_h'"]]],
  2: ['al volver, lleno el sugerido otra vez (sin la guarda de wiz.picked)', [["if(!wiz.picked)wiz.pick=needsPlan()", "wiz.pick=needsPlan()"]]],
  3: ['«Tu plan empieza por…» solo si tocaste el que NO sugiere la app', [["t(needsPlan()&&!wiz.picked?'wz4_sug_h':'wz4_mine_h'", "t(needsPlan()&&!(wiz.picked&&pick!==sug)?'wz4_sug_h':'wz4_mine_h'"]]],
  4: ['al revisar un plan armado, lleno el sugerido y no el guardado', [["if(!wiz.picked)wiz.pick=needsPlan()?(recA?'avalanche':'snowball'):(S.method||'snowball');", "if(!wiz.picked)wiz.pick=(recA?'avalanche':'snowball');"]]],
  5: ['«Después» deja Armá tu plan en pausa: la pasada sigue al abrirlo otra vez', [["case 'wiz-exit':wiz=null;render();break;", "case 'wiz-exit':wizPause();render();break;"]]],
};
if (process.env.MUTANTE) {
  const [nom, pares] = MUT[process.env.MUTANTE]; let src = fs.readFileSync(APP, 'utf8');
  for (const [a, b] of pares) { if (src.split(a).length !== 2) { console.error('el texto del mutante no aparece una sola vez: ' + a); process.exit(2); } src = src.replace(a, b); }
  const dir = fs.mkdtempSync(path.join(process.env.HC_SCRATCH || os.tmpdir(), 'd5mut-')), orig = path.dirname(APP);
  for (const f of fs.readdirSync(orig)) if (f !== 'index.html') fs.symlinkSync(path.join(orig, f), path.join(dir, f));
  fs.writeFileSync(path.join(dir, 'index.html'), src); APP = path.join(dir, 'index.html'); console.log('MUTANTE ' + process.env.MUTANTE + ': ' + nom);
}
const DEMOS = (process.env.DEMOS || 'base,cards,small,house,tight,split,cuotas').split(','), LANGS = (process.env.LANGS || 'es,en').split(','), ANCHOS = (process.env.ANCHOS || '390,320').split(',').map(Number);
const LO_DE_MAS = process.env.LO_DE_MAS || '60000'; // si el paso 2 llega vacío (plan sin armar), lo de más que se escribe: con ₡0 de más los dos caminos son el mismo
const espera = ms => new Promise(r => setTimeout(r, ms));
(async () => {
  console.log(`app ${md5(APP)} · sonda de Revisión (copia en pruebas/v8) · ${new Date().toLocaleString('es-CR', { timeZone: 'America/Costa_Rica', dateStyle: 'medium', timeStyle: 'short' })} (hora de Costa Rica)`);
  const br = await chromium.launch({ executablePath: process.env.CHROME });
  let bien = 0, total = 0, dosCaminos = 0; const malos = [], notas = [];
  const ok = (c, n, d) => { total++; if (c) bien++; else malos.push({ n, d }); };
  const leer = pg => pg.evaluate(() => {
    const sec = document.querySelector('#view .wz-sug'); if (!sec) return { paso: (typeof wiz !== 'undefined' && wiz) ? wiz.step : null };
    const h = sec.querySelector('h1.onb-q'), ll = sec.querySelector('[data-action=wiz-choose]:not(.soft)');
    return { paso: wiz.step, h: h ? h.textContent : '', lleno: ll ? ll.dataset.m : null, sug: sec.dataset.sug, botones: [...sec.querySelectorAll('[data-action=wiz-choose]')].map(b => b.dataset.m) };
  });
  const titulo = (pg, m, k) => pg.evaluate(([m, k]) => { const W = wiz.debts.filter(d => d.balance > .005); return t(k, { name: esc(wizTarget(m, W).name) }); }, [m, k]);
  const vis = (pg, s) => pg.locator(s).filter({ visible: true }).first();
  const paso = pg => pg.evaluate(() => (typeof wiz !== 'undefined' && wiz) ? wiz.step : -1);
  async function tocar(pg, accion, extra = '') { await vis(pg, `#view [data-action=${accion}]${extra}`).click(); await espera(800); } // 6v8.19: dos toques iguales a menos de 700 ms no cuentan
  async function abrir(pg, nm) {
    for (const tb of ['today', 'debts']) {
      const n = pg.locator(`nav [data-action=tab][data-tab=${tb}]`).filter({ visible: true }); if (await n.count()) { await n.first().click(); await espera(700); }
      const b = pg.locator('#view [data-action=wiz-open]').filter({ visible: true }); if (await b.count()) { await b.first().click(); await espera(900); return 'toque'; }
    }
    await pg.evaluate(() => wizOpen()); await espera(900); notas.push(nm + ': Armá tu plan abierto con wizOpen(), no se vio el botón'); return 'código';
  }
  async function hastaPaso4(pg) {
    for (let i = 0; i < 8; i++) {
      const s = await paso(pg); if (s === 4) return true; if (s === 5) { if (!(await pg.evaluate(() => wizChoice()))) return 'sin4'; await tocar(pg, 'wiz-back'); continue; } // sin nada que elegir (solo compras a cuotas) la app salta el paso 4, como siempre (wizNext, st===3) if (s < 0 || s > 5) return false;
      if (s === 2) { const v = await pg.evaluate(() => { const i = document.getElementById('wBudget'); return i ? i.value.trim() : null; }); if (v === '') { await pg.fill('#wBudget', LO_DE_MAS); notas.push('paso 2 vacío: puse ' + LO_DE_MAS + ' de más'); } await tocar(pg, 'wiz-next'); if (await paso(pg) === 2) { const u = pg.locator('#view [data-action=wiz-use-need]').filter({ visible: true }); if (await u.count()) { await u.first().click(); await espera(600); } await tocar(pg, 'wiz-next'); } }
      else await tocar(pg, 'wiz-next');
    }
    return (await paso(pg)) === 4;
  }
  for (const demo of DEMOS) for (const lang of LANGS) for (const w of ANCHOS) {
    const nm = `${demo}/${lang}/${w}`;
    const ctx = await br.newContext({ viewport: { width: w, height: 844 }, serviceWorkers: 'block', reducedMotion: 'reduce', locale: 'es-CR', timezoneId: 'America/Costa_Rica' });
    const pg = await ctx.newPage(); const err = []; pg.on('pageerror', e => err.push(String(e).slice(0, 160)));
    try {
      await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof wizOpen === 'function');
      await pg.evaluate(([demo, lang]) => { loadDemo(demo); S.lang = lang; S.planDone = false; S.toured = true; S.tips = { today: 1, debts: 1, savings: 1, progress: 1 }; save(true); tab = 'today'; render(); }, [demo, lang]);
      await espera(800);
      await abrir(pg, nm);
      const h4 = await hastaPaso4(pg);
      if (h4 === 'sin4') { const c = await pg.evaluate(() => ({ eleccion: wizChoice(), paso: wiz.step, deudas: wiz.debts.map(d => d.type) })); ok(c.eleccion === false && c.paso === 5, nm + ': sin paso 4 porque no hay nada que elegir', c); notas.push(nm + ': sin paso 4 · ' + JSON.stringify(c)); await ctx.close(); continue; }
      if (!h4) { ok(false, nm + ': no llegué al paso 4 por los toques', await leer(pg)); await ctx.close(); continue; }
      let x = await leer(pg);
      ok(x.lleno === x.sug && x.h === await titulo(pg, x.sug, 'wz4_sug_h'), nm + ': control, la primera vez lleno el sugerido y «Te sugiero…»', x);
      const otro = x.sug === 'snowball' ? 'avalanche' : 'snowball', sug = x.sug;
      if (!x.botones.includes(otro)) { ok(x.botones.length === 1, nm + ': un solo botón cuando los dos caminos empiezan igual', x); notas.push(nm + ': un solo camino · ' + JSON.stringify(await pg.evaluate(() => ({ budget: wiz.budget, mins: wizMins(), more: wiz.more, deudas: wiz.debts.map(d => d.name + ' ' + d.balance) })))); await ctx.close(); continue; }
      dosCaminos++;
      const mineOtro = await titulo(pg, otro, 'wz4_mine_h'), mineSug = await titulo(pg, sug, 'wz4_mine_h'), sugSug = await titulo(pg, sug, 'wz4_sug_h');
      // a) el otro camino y el atrás del teléfono
      await tocar(pg, 'wiz-choose', `[data-m="${otro}"]`); const p5 = await paso(pg);
      await pg.goBack(); await espera(900); x = await leer(pg);
      ok(p5 === 5 && x.paso === 4, nm + ': a) con el atrás del teléfono, del paso 5 vuelve al paso 4', { p5, ahora: x.paso });
      ok(x.lleno === otro && x.h === mineOtro, nm + ': a) lleno el que tocaste y «Tu plan empieza por» su deuda', { x, esperado: { lleno: otro, h: mineOtro } });
      // b) de vuelta al paso 3 y «Siguiente»
      if (x.paso === 4) { await tocar(pg, 'wiz-back'); const p3 = await paso(pg); await tocar(pg, 'wiz-next'); x = await leer(pg);
        ok(p3 === 3 && x.paso === 4 && x.lleno === otro && x.h === mineOtro, nm + ': b) paso 3 y «Siguiente»: sigue lleno el que tocaste, mismo título', { p3, x }); }
      // c) tocar el sugerido: el título pasa a «Tu plan empieza por…» aunque sea el que sugiere la app
      if (x.paso === 4) { await tocar(pg, 'wiz-choose', `[data-m="${sug}"]`); await tocar(pg, 'wiz-back'); x = await leer(pg);
        ok(x.paso === 4 && x.lleno === sug && x.h === mineSug && x.h !== sugSug, nm + ': c) tocaste el sugerido: lleno ese y «Tu plan empieza por…», no «Te sugiero…»', { x, esperado: mineSug }); }
      // d) la misma pasada: tocar el otro, ir al paso 5, tocar el logo (Armá tu plan queda en pausa) y abrirlo otra vez
      if (x.paso === 4) {
        await tocar(pg, 'wiz-choose', `[data-m="${otro}"]`);
        const logo = pg.locator('[data-action=home]').filter({ visible: true });
        if (await logo.count()) { await logo.first().click(); await espera(900); const fuera = (await paso(pg)) < 0;
          await abrir(pg, nm + ' d'); let s5 = await paso(pg); if (s5 === 5) { await tocar(pg, 'wiz-back'); }
          if ((await paso(pg)) !== 4) await hastaPaso4(pg); x = await leer(pg);
          ok(fuera && x.paso === 4 && x.lleno === otro && x.h === mineOtro, nm + ': d) pausado con el logo y abierto otra vez: sigue lleno el que tocaste y «Tu plan empieza por» su deuda', { fuera, volvioEn: s5, x }); }
        else notas.push(nm + ': d) no se ve el logo en Armá tu plan');
      }
      // f) otra pasada: tocar el otro, volver con «‹ Atrás» hasta el paso 0, «Después» (wiz-exit) y abrir Armá tu plan otra vez: como la primera vez, lleno el sugerido y «Te sugiero…»
      if ((await paso(pg)) === 4) {
        await tocar(pg, 'wiz-choose', `[data-m="${otro}"]`);
        for (let i = 0; i < 8 && (await paso(pg)) > 0; i++) await tocar(pg, 'wiz-back');
        const p0 = await paso(pg); const sal = pg.locator('#view [data-action=wiz-exit]').filter({ visible: true });
        if (p0 === 0 && await sal.count()) { await sal.first().click(); await espera(900); const fuera = (await paso(pg)) < 0;
          await abrir(pg, nm + ' f'); const h = await hastaPaso4(pg); x = await leer(pg);
          ok(fuera && h === true && x.lleno === sug && x.h === sugSug, nm + ': f) otra pasada («Después» y abrir otra vez): lleno el sugerido y «Te sugiero…», como la primera vez', { fuera, x, esperado: { lleno: sug, h: sugSug } }); }
        else ok(false, nm + ': f) no llegué al paso 0 con «‹ Atrás» o no se ve «Después»', { p0 });
      }
      // e) elegir el otro, terminar y «Revisar mi plan»: lleno el guardado y «Tu plan empieza por…» (control)
      if ((await paso(pg)) === 4) {
        await tocar(pg, 'wiz-choose', `[data-m="${otro}"]`);
        const fin = pg.locator('#view [data-action=wiz-finish]').filter({ visible: true }); if (await fin.count()) { await fin.first().click(); await espera(1500); }
        await pg.evaluate(() => { if (document.querySelector('#sheet.open')) closeSheet(true); }); await espera(400);
        const guardado = await pg.evaluate(() => ({ metodo: S.method, planDone: S.planDone, wiz: (typeof wiz !== 'undefined') && !!wiz }));
        await abrir(pg, nm + ' e'); if ((await hastaPaso4(pg)) === true) { x = await leer(pg);
          ok(guardado.planDone === true && guardado.metodo === otro && x.lleno === otro && x.h === mineOtro, nm + ': e) control, al revisar el plan armado: lleno el guardado y «Tu plan empieza por…»', { guardado, x }); }
        else ok(false, nm + ': e) no llegué al paso 4 al revisar', await leer(pg));
      }
      ok(err.length === 0, nm + ': sin errores de consola', err);
    } catch (e) { ok(false, nm + ': el caso se cayó', String(e).slice(0, 200)); }
    await ctx.close();
  }
  await br.close();
  ok(dosCaminos >= 4, 'hay casos con los dos caminos (al menos 4)', dosCaminos);
  notas.forEach(n => console.log('NOTA', n));
  malos.forEach(m => console.log('FALLA', m.n, JSON.stringify(m.d).slice(0, 400)));
  console.log(`${bien} de ${total}${malos.length ? ' · ' + malos.length + ' fallas' : ''} · ${dosCaminos} casos con dos caminos`);
  process.exitCode = bien === total ? 0 : 1;
})().catch(e => { console.error(e); process.exit(1); });
