// Copiada de la nota de Revisión del 25 nov (/mnt/project-files/revision/2026-11-25-d5/sonda/d5-c2.cjs, md5 4b139468). Cambios: los 7 ejemplos por defecto, APP por defecto
// la app de esta rama y MUTANTE=6, el mutante 6 de la nota (sonda/hacer-mut751.py): tocar el sugerido no deja la pasada elegida. Sale con 1 si algo falla.
// Revisión: D5 (spec 6v8.82, punto 2), caso c2. En una pasada nueva, el PRIMER toque es el camino que sugiere la app.
// La sonda d5-revision.cjs (caso c) toca el sugerido solo después de tocar el otro, así que no ve una app que deja la pasada
// sin «elegida» cuando el primer toque es el sugerido. Este caso sí:
//  c2) primer toque en el sugerido, paso 5, «‹ Atrás»: lleno el sugerido y «Tu plan empieza por…», no «Te sugiero…»;
//  c2b) lo mismo otra vez, con el atrás del teléfono (history.back).
// Los títulos esperados salen de t() con wizTarget(), como la app (igual que d5-revision.cjs).
// Uso: APP=…/index.html DEMOS=… LANGS=es,en ANCHOS=390,320 NODE_PATH=… CHROME=… node d5-c2.cjs
const fs = require('fs'), os = require('os'), path = require('path'), crypto = require('crypto'); const { chromium } = require('playwright');
let APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
if (process.env.MUTANTE === '6') {
  const a = "case 'wiz-choose':wizDir='fwd';wiz.picked=true;", b = "case 'wiz-choose':wizDir='fwd';wiz.picked=wiz.picked||b.dataset.m!==((document.querySelector('#view .wz-sug')||{dataset:{}}).dataset.sug);";
  let src = fs.readFileSync(APP, 'utf8'); if (src.split(a).length !== 2) { console.error('el texto del mutante no aparece una sola vez'); process.exit(2); } src = src.replace(a, b);
  const dir = fs.mkdtempSync(path.join(process.env.HC_SCRATCH || os.tmpdir(), 'd5c2mut-')), orig = path.dirname(APP);
  for (const f of fs.readdirSync(orig)) if (f !== 'index.html') fs.symlinkSync(path.join(orig, f), path.join(dir, f));
  fs.writeFileSync(path.join(dir, 'index.html'), src); APP = path.join(dir, 'index.html'); console.log('MUTANTE 6: tocar el sugerido no deja la pasada elegida');
}
const md5 = f => crypto.createHash('md5').update(fs.readFileSync(f)).digest('hex').slice(0, 8);
const DEMOS = (process.env.DEMOS || 'base,cards,small,house,tight,split,cuotas').split(','), LANGS = (process.env.LANGS || 'es,en').split(','), ANCHOS = (process.env.ANCHOS || '390,320').split(',').map(Number);
const LO_DE_MAS = process.env.LO_DE_MAS || '60000';
const espera = ms => new Promise(r => setTimeout(r, ms));
(async () => {
  console.log(`app ${md5(APP)} · sonda de Revisión (copia en pruebas/v8) · ${new Date().toLocaleString('es-CR', { timeZone: 'America/Costa_Rica', dateStyle: 'medium', timeStyle: 'short' })} (hora de Costa Rica) · caso c2`);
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
  async function tocar(pg, accion, extra = '') { await vis(pg, `#view [data-action=${accion}]${extra}`).click(); await espera(800); }
  async function abrir(pg, nm) {
    for (const tb of ['today', 'debts']) {
      const n = pg.locator(`nav [data-action=tab][data-tab=${tb}]`).filter({ visible: true }); if (await n.count()) { await n.first().click(); await espera(700); }
      const b = pg.locator('#view [data-action=wiz-open]').filter({ visible: true }); if (await b.count()) { await b.first().click(); await espera(900); return 'toque'; }
    }
    await pg.evaluate(() => wizOpen()); await espera(900); notas.push(nm + ': Armá tu plan abierto con wizOpen(), no se vio el botón'); return 'código';
  }
  async function hastaPaso4(pg) {
    for (let i = 0; i < 8; i++) {
      const s = await paso(pg);
      if (s === 4) return true;
      if (s < 0 || s > 5) return false;
      if (s === 5) { if (!(await pg.evaluate(() => wizChoice()))) return 'sin4'; await tocar(pg, 'wiz-back'); continue; }
      if (s === 2) {
        const v = await pg.evaluate(() => { const i = document.getElementById('wBudget'); return i ? i.value.trim() : null; });
        if (v === '') { await pg.fill('#wBudget', LO_DE_MAS); notas.push('paso 2 vacío: puse ' + LO_DE_MAS + ' de más'); }
        await tocar(pg, 'wiz-next');
        if (await paso(pg) === 2) { const u = pg.locator('#view [data-action=wiz-use-need]').filter({ visible: true }); if (await u.count()) { await u.first().click(); await espera(600); } await tocar(pg, 'wiz-next'); }
      } else await tocar(pg, 'wiz-next');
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
      if (h4 === 'sin4') { notas.push(nm + ': sin paso 4 (no hay nada que elegir)'); await ctx.close(); continue; }
      if (!h4) { ok(false, nm + ': no llegué al paso 4 por los toques', await leer(pg)); await ctx.close(); continue; }
      let x = await leer(pg); const sug = x.sug, otro = sug === 'snowball' ? 'avalanche' : 'snowball';
      const sugSug = await titulo(pg, sug, 'wz4_sug_h'), mineSug = await titulo(pg, sug, 'wz4_mine_h');
      ok(x.lleno === sug && x.h === sugSug, nm + ': control, la primera vez lleno el sugerido y «Te sugiero…»', x);
      if (!x.botones.includes(otro)) { notas.push(nm + ': un solo camino'); ok(err.length === 0, nm + ': sin errores de consola', err); await ctx.close(); continue; }
      dosCaminos++;
      // c2) el primer toque de la pasada es el sugerido
      await tocar(pg, 'wiz-choose', `[data-m="${sug}"]`); const p5 = await paso(pg);
      await tocar(pg, 'wiz-back'); x = await leer(pg);
      ok(p5 === 5 && x.paso === 4 && x.lleno === sug && x.h === mineSug && x.h !== sugSug, nm + ': c2) primer toque en el sugerido y «‹ Atrás»: lleno ese y «Tu plan empieza por…»', { p5, x, esperado: mineSug });
      // c2b) otra vez el sugerido y el atrás del teléfono
      if (x.paso === 4) { await tocar(pg, 'wiz-choose', `[data-m="${sug}"]`); const q5 = await paso(pg); await pg.goBack(); await espera(900); x = await leer(pg);
        ok(q5 === 5 && x.paso === 4 && x.lleno === sug && x.h === mineSug, nm + ': c2b) el sugerido y el atrás del teléfono: lleno ese y «Tu plan empieza por…»', { q5, x }); }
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
