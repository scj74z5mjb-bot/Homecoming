// Ataque al negativo: el autor leyó todo con «reducir movimiento» y textContent, sin mirar si el elemento se ve.
// Aquí: mismo estado, con y sin reducir movimiento; lectura con innerText 2.5 s después (carretes terminados) y checkVisibility de cada elemento que su arnés lee.
const { chromium } = require('playwright');
const APP = '/home/user/Homecoming/app/index.html';
const SEL = { today: ['#view .cr-franja .big', '#hoursCard .num', '#untilCard .num', '#hoursCard .sub'], debts: ['#totalCard .big', '#planHead .big', '#dList .rc-parada .amt', '#dList .rc-este-mes strong', '#view .cuo-blk .dl', '#planOrder', '#splitCard .wz-row strong'],
  savings: ['#view .cr-franja .big', '#mnTot .amt', '#payOrder [data-action=month] .nw'], progress: ['#jarHero .big', '#view [data-action=way] .val', '#intCard .big', '#intCard .runway strong', '#fundTop .big', '#savNext .val', '#paysRow .val', '#tuLista .tl-row .tl-cdi b'] };
(async () => {
  const br = await chromium.launch(); const res = {};
  try {
    for (const demo of ['base', 'cuotas']) for (const rm of [true, false]) {
      const ctx = await br.newContext({ viewport: { width: 440, height: 956 }, serviceWorkers: 'block', locale: 'es-CR', timezoneId: 'America/Costa_Rica', ...(rm ? { reducedMotion: 'reduce' } : {}) });
      const pg = await ctx.newPage(); await pg.clock.setFixedTime(new Date('2026-11-14T10:00:00-06:00'));
      const listo = () => pg.waitForFunction(() => typeof render === 'function' && typeof loadDemo === 'function', null, { timeout: 30000 });
      await pg.goto('file://' + APP); await listo(); await pg.evaluate(d => { loadDemo(d); S.toured = true; save(true); }, demo);
      await pg.goto('about:blank'); await pg.goto('file://' + APP); await listo(); await pg.waitForTimeout(700);
      const r = {};
      for (const tb of Object.keys(SEL)) { await pg.click(`nav [data-action=tab][data-tab=${tb}]`); await pg.waitForTimeout(rm ? 600 : 2600);
        r[tb] = await pg.evaluate(S => S.map(s => { const es = [...document.querySelectorAll(s)]; return [s, es.map(e => ({ vis: e.checkVisibility({ checkOpacity: true, checkVisibilityCSS: true }), it: e.innerText.replace(/\s+/g, ' ').trim().slice(0, 60), tc: e.textContent.replace(/\s+/g, ' ').trim().slice(0, 60) }))]; }), SEL[tb]); }
      res[demo + (rm ? ':reduce' : ':normal')] = r; await ctx.close();
    }
    // comparación
    const dif = [], ocultos = [];
    for (const demo of ['base', 'cuotas']) { const a = res[demo + ':reduce'], b = res[demo + ':normal'];
      for (const tb in a) a[tb].forEach(([s, ea], i) => { const eb = b[tb][i][1]; ea.forEach((x, k) => { const y = eb[k] || {}; if (x.tc !== y.it) dif.push({ demo, s, k, reduce_textContent: x.tc, normal_innerText: y.it }); if (!x.vis || !y.vis) ocultos.push({ demo, s, k, visReduce: x.vis, visNormal: y.vis, txt: x.tc }); }); if (ea.length !== eb.length) dif.push({ demo, s, cuantos: [ea.length, eb.length] }); }); }
    console.log(JSON.stringify({ diferencias: dif, leidosPeroNoVisibles: ocultos, muestra: res['base:normal'].today }, null, 1));
  } finally { await br.close(); }
})().catch(e => { console.error(e); process.exit(2); });
