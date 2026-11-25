// spec 6v8.82 (D5, K097): en el paso 4 de Armá tu plan, si tocaste un camino, al volver queda lleno ese camino y el título es
// wz4_mine_h («Tu plan empieza por {name}») con la deuda por la que empieza; sin tocar, la primera vez wz4_sug_h y al revisar wz4_mine_h.
// Camino: el paso 4 abierto (como k6/k097.py), toque en el otro camino (wiz-choose), toque en «‹ Atrás» (wiz-back); y recargar en el paso 5 y volver.
// Los 7 ejemplos, ES y EN, 390 y 320. Controles: sin tocar, la primera vez «Te sugiero…»; al revisar un plan armado, «Tu plan empieza por…».
// MUTANTE=1 (el título sin la condición de 6v8.82) y MUTANTE=2 (el toque sin wiz.picked, sin K097) tienen que fallar.
const { chromium } = require('playwright');
const fs = require('fs'), os = require('os'), path = require('path');
let APP = process.env.APP || path.join(__dirname, '../../app/index.html');
const MUT = {
  1: ["t(needsPlan()&&!wiz.picked?'wz4_sug_h':'wz4_mine_h'", "t(needsPlan()?'wz4_sug_h':'wz4_mine_h'"],
  2: ["case 'wiz-choose':wizDir='fwd';wiz.picked=true;", "case 'wiz-choose':wizDir='fwd';"],
};
if (process.env.MUTANTE) {
  const [a, b] = MUT[process.env.MUTANTE]; const src = fs.readFileSync(APP, 'utf8');
  if (src.split(a).length !== 2) { console.error('el texto del mutante no aparece una sola vez'); process.exit(2); }
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'd5-')), orig = path.dirname(APP);
  for (const f of fs.readdirSync(orig)) if (f !== 'index.html') fs.symlinkSync(path.join(orig, f), path.join(dir, f));
  fs.writeFileSync(path.join(dir, 'index.html'), src.replace(a, b)); APP = path.join(dir, 'index.html');
  console.log('MUTANTE ' + process.env.MUTANTE);
}
const DEMOS = ['base', 'cards', 'small', 'house', 'tight', 'split', 'cuotas'];
(async () => {
  const br = await chromium.launch({ executablePath: process.env.CHROME });
  let bien = 0, total = 0, dos = 0; const malos = [];
  const ok = (c, n, d) => { total++; if (c) bien++; else malos.push({ n, d }); };
  const leer = pg => pg.evaluate(() => {
    const sec = document.querySelector('#view .wz-sug'); if (!sec) return null;
    const h = sec.querySelector('h1.onb-q'), lleno = sec.querySelector('.wz-two .btn:not(.soft)') || sec.querySelector('[data-action=wiz-choose]:not(.soft)');
    return { h: h ? h.textContent : '', lleno: lleno ? lleno.dataset.m : null, sug: sec.dataset.sug, pick: sec.dataset.pick,
      botones: [...sec.querySelectorAll('[data-action=wiz-choose]')].map(b => b.dataset.m) };
  });
  const titulos = (pg, m) => pg.evaluate(m => { const W = wiz.debts.filter(d => d.balance > .005); const me = wizTarget(m, W);
    return { mine: t('wz4_mine_h', { name: esc(me.name) }), sug: t('wz4_sug_h', { name: esc(me.name) }) }; }, m);
  for (const demo of DEMOS) for (const lang of ['es', 'en']) for (const w of [390, 320]) {
    const nm = `${demo}/${lang}/${w}`;
    const ctx = await br.newContext({ viewport: { width: w, height: 844 }, serviceWorkers: 'block', reducedMotion: 'reduce' });
    const pg = await ctx.newPage(); const errores = []; pg.on('pageerror', e => errores.push(String(e)));
    try {
      await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof wizOpen === 'function');
      await pg.evaluate(([demo, lang]) => { loadDemo(demo); S.lang = lang; S.planDone = false; S.toured = true; save(true); wizOpen(); wiz.step = 4; render(); }, [demo, lang]);
      await pg.waitForTimeout(500);
      let x = await leer(pg);
      if (!x) { ok(false, nm + ': no se ve el paso 4', null); await ctx.close(); continue; }
      let T = await titulos(pg, x.sug);
      ok(x.lleno === x.sug && x.h === T.sug, nm + ': control, la primera vez «Te sugiero…» y lleno el sugerido', { x, T });
      const otro = x.sug === 'snowball' ? 'avalanche' : 'snowball';
      if (!x.botones.includes(otro)) { ok(x.botones.length === 1, nm + ': un solo botón cuando los dos caminos empiezan igual', x); await ctx.close(); continue; }
      dos++;
      await pg.locator(`#view .wz-sug [data-action=wiz-choose][data-m="${otro}"]`).click(); await pg.waitForTimeout(600);
      await pg.locator('#view [data-action=wiz-back]:visible').first().click(); await pg.waitForTimeout(600);
      x = await leer(pg); T = await titulos(pg, otro);
      ok(x && x.lleno === otro, nm + ': al volver con «‹ Atrás», lleno el que tocaste', x);
      ok(x && x.h === T.mine, nm + ': al volver, el título es «Tu plan empieza por» la deuda de ese camino', { x, T });
      ok(x && x.h !== T.sug, nm + ': al volver, el título no dice «Te sugiero…»', { x, T });
      // recargar en el paso 5 y volver
      await pg.locator(`#view .wz-sug [data-action=wiz-choose][data-m="${otro}"]`).click(); await pg.waitForTimeout(600);
      await pg.reload(); await pg.waitForFunction(() => typeof wizOpen === 'function'); await pg.waitForTimeout(500);
      const b = pg.locator('#view [data-action=wiz-back]:visible').first();
      if (await b.count()) { await b.click(); await pg.waitForTimeout(600); }
      x = await leer(pg);
      ok(x && x.lleno === otro && x.h === T.mine, nm + ': recargando y volviendo, lo mismo', { x, T });
      // control: al revisar un plan armado sin tocar, «Tu plan empieza por» el guardado
      await pg.evaluate(() => { wiz = null; S.planDone = true; save(true); wizOpen(); wiz.step = 4; render(); });
      await pg.waitForTimeout(500);
      x = await leer(pg); const T2 = x ? await titulos(pg, x.pick) : null;
      ok(x && T2 && x.h === T2.mine, nm + ': control, al revisar un plan armado, «Tu plan empieza por…»', { x, T2 });
      ok(errores.length === 0, nm + ': sin errores de consola', errores);
    } catch (e) { ok(false, nm + ': el caso se cayó a medio camino', String(e).slice(0, 200)); }
    await ctx.close();
  }
  await br.close();
  ok(dos >= 8, 'hay casos con los dos caminos (al menos 8)', dos);
  malos.forEach(m => console.log('FALLA', m.n, JSON.stringify(m.d).slice(0, 400)));
  console.log(`${bien} de ${total}${malos.length ? ' · ' + malos.length + ' fallas' : ''} · ${dos} casos con dos caminos`);
  process.exitCode = bien === total ? 0 : 1;
})().catch(e => { console.error(e); process.exit(1); });
