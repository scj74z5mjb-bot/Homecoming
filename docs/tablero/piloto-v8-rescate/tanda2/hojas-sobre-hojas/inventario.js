// Tanda 2 · hojas sobre hojas · INVENTARIO en la app corriendo (7.114 sin v8: la navegación es la misma con o sin maqueta).
// Recorre la app a lo ancho: desde cada pestaña toca cada cosa con data-action; si abre una hoja, sigue tocando dentro de esa hoja (hasta 5 capas).
// Anota cada vez que openSheet abre algo con una hoja ya abierta (encima o en reemplazo) y cada vez que ask() abre una confirmación con una hoja abierta.
// No toca nunca «Sí» de una confirmación. Entre toque y toque vuelve al estado guardado (el mismo S) y repite el camino.
// Uso: HC_PUERTO=8125 bash ./con-servidor-p.sh node tanda2/hojas-sobre-hojas/inventario.js [base|pro]
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const D = '/mnt/project-files/diseno/v8-piloto'; const L = require(D + '/lib'); const O = __dirname;
const CONF = process.argv[2] || 'base';
const NO = new Set(['close', 'sheet-back', 'set-back', 'ing-back', 'confirm-no', 'confirm-yes', 'tab', 'reset-go', 'export', 'csv', 'reminders', 'lang', 'theme', 'reload', 'sw-reload']);
const INST = () => {
  window.__L = [];
  const nm = () => sheetOpen() ? [...SH.map(r => shName(r)), $('sheet').dataset.n || ''] : [];
  const tt = () => { const h = $('sheetBody').querySelector('h3'); return h ? h.textContent.replace(/\s+/g, ' ').trim() : ''; };
  const o = openSheet; window.openSheet = function () { const a = nm(), at = sheetOpen() ? tt() : null, af = $('sheet').classList.contains('full') && sheetOpen(); const r = o.apply(this, arguments); __L.push({ t: 'hoja', antes: a, antesTit: at, antesFull: af, despues: nm(), tit: tt(), full: $('sheet').classList.contains('full') }); return r; };
  const k = ask; window.ask = function (msg) { __L.push({ t: 'confirm', hojas: nm(), tit: sheetOpen() ? tt() : null, full: sheetOpen() && $('sheet').classList.contains('full'), msg }); return k.apply(this, arguments); };
  window.tipsMaybe = () => {}; window.proTourNow = () => {};
};
const lista = scope => { // lo tocable visible del alcance
  const R = scope === 'sheet' ? document.querySelector('#sheetBody') : document.querySelector('.app');
  const vis = e => { const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0 && getComputedStyle(e).visibility !== 'hidden'; };
  const out = [], cnt = {};
  for (const e of R.querySelectorAll('[data-action]')) { if (scope !== 'sheet' && (e.closest('#sheet') || e.closest('nav'))) continue; if (!vis(e)) continue;
    const ds = JSON.stringify(Object.assign({}, e.dataset)); cnt[ds] = (cnt[ds] || 0); out.push({ scope, ds, i: cnt[ds]++, txt: (e.getAttribute('aria-label') || e.innerText || '').replace(/\s+/g, ' ').trim().slice(0, 60) }); }
  return out;
};
const tocar = s => { const R = s.scope === 'sheet' ? document.querySelector('#sheetBody') : document.querySelector('.app');
  const m = [...R.querySelectorAll('[data-action]')].filter(e => (s.scope === 'sheet' || !(e.closest('#sheet') || e.closest('nav'))) && JSON.stringify(Object.assign({}, e.dataset)) === s.ds && e.getBoundingClientRect().width > 0);
  const e = m[s.i]; if (!e) return false; e.click(); return true; };
(async () => {
  const br = await chromium.launch(); const [ctx, pg] = await L.nuevo(br, 440, 956); await L.estado(pg, 'base', 'light');
  await pg.evaluate(INST);
  if (CONF === 'pro') { // el PRO prendido con sus grupos: el camino real (pfToggle y guardar la repartición sugerida)
    await pg.evaluate(() => pfToggle()); await pg.waitForTimeout(900);
    for (const i of await pg.$$('#sheet.open input[id^=bgA_]')) await i.fill('50000'); // 5 grupos de ₡50,000: bgState().ok queda en true (comprobado aparte)
    if (await pg.evaluate(() => !!document.querySelector('#sheet.open [data-action=bg-save]'))) { await pg.evaluate(() => document.querySelector('#sheet.open [data-action=bg-save]').click()); await pg.waitForTimeout(900); }
    if (!(await pg.evaluate(() => bgState().ok))) { console.log('el PRO no quedó con grupos'); process.exit(1); }
    await pg.evaluate(() => { if (askOpen()) $('confirmNo').click(); closeSheet(true); if (tourI >= 0) endTour(); S.proTour = 2; save(true); render(true); }); await pg.waitForTimeout(500);
  }
  const SNAP = await pg.evaluate(() => JSON.stringify(S));
  const volver = async (tab, pasos) => {
    await pg.evaluate(([snap, tab]) => { if (askOpen()) $('confirmNo').click(); closeSheet(true); if (tourI >= 0) endTour(); if (typeof wiz !== 'undefined' && wiz) { try { wiz = null; } catch (e) {} } S = JSON.parse(snap); save(true); render(true); __L.length = 0; const b = document.querySelector(`nav [data-action=tab][data-tab=${tab === 'settings' ? 'today' : tab}]`); b.click(); if (tab === 'settings') shSettings(); }, [SNAP, tab]);
    await pg.waitForTimeout(450);
    for (const p of pasos) { const ok = await pg.evaluate(tocar, p); if (!ok) return false; await pg.waitForTimeout(650); if (await pg.evaluate(() => askOpen())) return false; }
    await pg.evaluate(() => { __L.length = 0; }); return true;
  };
  const vistos = new Map(); const aristas = []; const confirmaciones = []; let sondas = 0;
  const cola = [];
  for (const tab of (process.env.INICIOS || 'today,debts,savings,progress,settings').split(',')) cola.push({ tab, pasos: [], cadena: [] });
  while (cola.length) {
    const n = cola.shift(); if (!(await volver(n.tab, n.pasos))) { console.log('no pude volver a', n.tab, n.cadena.join(' › ')); continue; }
    const scope = n.pasos.length ? 'sheet' : 'app';
    if (scope === 'sheet' && !(await pg.evaluate(() => sheetOpen()))) continue;
    const L0 = await pg.evaluate(lista, scope);
    for (const b of L0) { const a = JSON.parse(b.ds).action; if (NO.has(a)) continue; if (scope === 'app' && (a === 'wiz' || a === 'settings' || a === 'set-close')) continue;
      sondas++; if (!(await volver(n.tab, n.pasos))) continue;
      const ok = await pg.evaluate(tocar, b); if (!ok) continue; await pg.waitForTimeout(800);
      const ev = await pg.evaluate(() => { const r = { log: __L.slice(), abierta: sheetOpen(), cadena: sheetOpen() ? [...SH.map(r => shName(r)), $('sheet').dataset.n || ''] : [], confirm: askOpen(), wiz: typeof wiz !== 'undefined' && !!wiz }; return r; });
      const desde = n.cadena.map(x => x.nombre + '«' + x.tit + '»').join(' › ') || '(pestaña ' + n.tab + ')';
      for (const e of ev.log) {
        if (e.t === 'confirm' && e.hojas.length) confirmaciones.push({ tab: n.tab, camino: n.cadena.map(x => x.tit).concat([b.txt]), hojas: e.hojas, full: e.full, tit: e.tit, msg: e.msg, accion: JSON.parse(b.ds).action });
        if (e.t === 'confirm' && !e.hojas.length) confirmaciones.push({ tab: n.tab, camino: [b.txt], hojas: [], msg: e.msg, accion: JSON.parse(b.ds).action, sobrePestana: true });
        if (e.t === 'hoja' && e.antes.length) aristas.push({ tab: n.tab, camino: n.cadena.map(x => x.tit).concat([b.txt]), antes: e.antes, antesTit: e.antesTit, antesFull: e.antesFull, despues: e.despues, tit: e.tit, full: e.full, accion: JSON.parse(b.ds).action });
      }
      const ul = ev.log.filter(e => e.t === 'hoja').pop();
      if (ev.abierta && ul && !ev.confirm && n.pasos.length < 5) { const clave = ev.cadena.join('>') + '|' + ul.tit;
        if (!vistos.has(clave)) { vistos.set(clave, { tab: n.tab, camino: n.cadena.map(x => x.tit).concat([ul.tit]) }); cola.push({ tab: n.tab, pasos: n.pasos.concat([b]), cadena: n.cadena.concat([{ nombre: ev.cadena[ev.cadena.length - 1], tit: ul.tit, full: ul.full }]) }); } }
      if (ev.confirm) await pg.evaluate(() => $('confirmNo').click());
    }
    process.stdout.write(`.${cola.length}`);
  }
  const out = { conf: CONF, sondas, hojas: [...vistos.entries()].map(([k, v]) => ({ clave: k, ...v })), aristas, confirmaciones, errores: pg._err };
  fs.mkdirSync(path.join(O, 'datos'), { recursive: true }); fs.writeFileSync(path.join(O, 'datos', `inventario-${CONF}${process.env.INICIOS ? '-' + process.env.INICIOS.replace(/,/g, '-') : ''}.json`), JSON.stringify(out, null, 1));
  console.log(`\n${CONF}: ${sondas} toques, ${vistos.size} hojas distintas, ${aristas.length} aperturas con hoja abierta, ${confirmaciones.length} confirmaciones, ${pg._err.length} errores`);
  await ctx.close(); await br.close();
})();
