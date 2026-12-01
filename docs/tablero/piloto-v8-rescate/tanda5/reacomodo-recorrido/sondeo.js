// Sondeo de la v8 de hoy: qué pasos tiene cada recorrido en cada caso, qué ilumina y qué dice (ES y EN), sin capas («hoy») y con las capas
// que ya tienen voto pero sin la mía («capas»: qué pasos se quedan sin lo que iluminaban). Escribe datos/sondeo.json. No toma capturas.
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const H = require('./h'), R = require('./rec');
const TABS = ['today', 'debts', 'savings', 'progress', 'pro'];
// ANCHO=320 ALTO=568 ESTADOS=base,pro node sondeo.js → datos/sondeo-320.json (para comparar el alto de la tarjeta en pantallas chicas)
const ANCHO = +process.env.ANCHO || 440, ALTO = +process.env.ALTO || 900, EST = process.env.ESTADOS ? process.env.ESTADOS.split(',') : H.ESTADOS;
(async () => {
  await H.servir(); const br = await chromium.launch(); const out = { textos: null, hoy: {}, capas: {}, sale: {} };
  for (const modo of ['hoy', 'capas']) {
    const [ctx, pg] = await H.nuevo(br, ANCHO, ALTO, { quieto: true });
    await H.estado(pg, 'base', 'light'); await H.capa(pg, modo === 'capas' ? 'capas' : '');
    if (!out.textos) out.textos = await pg.evaluate(() => { const o = {}; Object.keys(I18N.es).filter(k => /^(ct_|pro_t\d|pp_ct_|tour_)/.test(k)).forEach(k => { o[k] = { es: I18N.es[k], en: I18N.en[k] }; }); ['an_door', 'tab_today', 'tab_debts', 'tab_savings', 'tab_progress', 'tab_money'].forEach(k => { if (I18N.es[k]) o[k] = { es: I18N.es[k], en: I18N.en[k] }; }); return o; });
    for (const st of EST) {
      await H.estado(pg, st, 'light'); out[modo][st] = {};
      for (const tb of TABS) {
        await pg.evaluate(() => { try { if (tourI >= 0) endTour(false); } catch (e) {} delete S.tourStep; delete S.proStep; Object.keys(tourHold).forEach(k => delete tourHold[k]); tourAfter = null; });
        const est = await pg.evaluate(tb => { tab = tb === 'pro' ? 'savings' : tb; render(); scrollTo(0, 0);
          return TIPS[tb]().map(x => { const a = document.querySelector(x.sel), b = x.alt ? document.querySelector(x.alt) : null, e = a || b; const vis = e && (e.checkVisibility ? e.checkVisibility() : true);
            return { sel: x.sel, alt: x.alt || '', t: x.t, b: x.b, hay: !!e, porAlt: !a && !!b, seVe: !!vis }; }); }, tb);
        const pasos = await R.correr(pg, pg => pg.evaluate(tb => startTour(tb, 0), tb));
        await pg.evaluate(() => { try { if (tourI >= 0) endTour(false); } catch (e) {} });
        out[modo][st][tb] = { estatico: est, pasos };
      }
    }
    out.err = (out.err || []).concat(pg._err); await ctx.close();
  }
  await br.close(); H.cerrar();
  fs.writeFileSync(path.join(__dirname, 'datos', ANCHO === 440 ? 'sondeo.json' : 'sondeo-' + ANCHO + '.json'), JSON.stringify(out, null, 1));
  for (const modo of ['hoy', 'capas']) for (const st of EST) console.log(modo, st, TABS.map(tb => tb + ':' + out[modo][st][tb].pasos.length + '/' + out[modo][st][tb].estatico.length + (out[modo][st][tb].pasos.some(p => !p.elVisible || !p.hueco) ? '!' : '')).join(' '));
  console.log('errores de consola:', out.err.length, out.err.slice(0, 5));
})();
