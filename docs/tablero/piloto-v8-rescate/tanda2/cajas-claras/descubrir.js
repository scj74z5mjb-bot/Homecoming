// Cajas claras · paso 1: encuentra cada hoja y pantalla completa y guarda CÓMO se abre (los toques exactos), con la maqueta puesta, a 440 de día.
// La misma búsqueda de tanda2/hojas-sobre-hojas/inventario.js, recortada: una familia de hoja (hist, dcol, yv…) se abre por dentro una sola vez,
// y de las familias que se repiten con otro nombre (deuda, color, gasto del año, grupo, sticker del álbum) se miden 2.
// Estados: base (ejemplo «base»), pro (tanda2/hojas-sobre-hojas/datos/estado-pro.json, solo desde Tu plata), vacio (sin deudas, por el camino real de lib.js).
// Uso: HC_PUERTO=8128 bash ./con-servidor-p.sh node tanda2/cajas-claras/descubrir.js  → datos/rutas.json
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const C = require('./comun');
const NO = new Set(['close', 'sheet-back', 'set-back', 'ing-back', 'confirm-no', 'confirm-yes', 'tab', 'reset-go', 'export', 'csv', 'reminders', 'lang', 'theme', 'reload', 'sw-reload', 'full-back', 'wiz', 'demo', 'demo-load', 'restore', 'import']);
const REPITE = new Set(['hist', 'dcol', 'yv', 'bgc', 'bg', 'album-hijo']);
(async () => {
  const br = await chromium.launch(); const rutas = []; const nota = [];
  // estado sin deudas: por el camino real (bienvenida y quitar la única deuda), sin maqueta; se guarda S
  const AJ = process.env.DESC === 'settings';
  if (!AJ) { const [ctx, pg] = await C.L.nuevo(br, 440, 956); await C.L.estado(pg, 'vacio', 'light'); const s = await pg.evaluate(() => JSON.stringify(S)); fs.writeFileSync(path.join(C.O, 'datos', 'estado-vacio.json'), s); nota.push({ vacio: pg._pasos, deudas: await pg.evaluate(() => S.debts.length) }); await ctx.close(); }
  const ESTADOS = AJ ? [['base', null, 'settings']] : [['base', null, 'today,debts,savings,progress,settings'], ['pro', fs.readFileSync(path.join(C.HS, 'datos', 'estado-pro.json'), 'utf8'), 'savings'], ['vacio', fs.readFileSync(path.join(C.O, 'datos', 'estado-vacio.json'), 'utf8'), 'today,debts,savings,progress']];
  for (const [est, snap0, inicios] of ESTADOS) {
    const [ctx, pg] = await C.abrir(br, 440, 956, 'light', snap0, { ajustes: AJ });
    const snap = await pg.evaluate(() => JSON.stringify(S));
    const vistos = new Set(), expandidas = new Set(), porFam = {}; const cola = [];
    for (const tab of inicios.split(',')) cola.push({ tab, pasos: [], cadena: [] });
    // Ajustes es una hoja de pantalla completa: se mide ella misma
    if (inicios.includes('settings')) { rutas.push({ estado: est, tab: 'settings', pasos: [], cadena: ['Ajustes'], familia: 'set-root', tit: 'Ajustes', vista: true }); }
    let sondas = 0;
    while (cola.length) {
      const n = cola.shift(); if (!(await C.volver(pg, snap, n.tab, n.pasos))) { nota.push({ est, noVolvi: n.cadena.join(' › ') }); continue; }
      const scope = (await pg.evaluate(() => sheetOpen())) ? 'sheet' : 'app';
      const h1 = await pg.evaluate(() => (document.querySelector('#view h1') || {}).textContent || '');
      if (scope === 'sheet' && !(await pg.evaluate(() => sheetOpen()))) continue;
      const L0 = await pg.evaluate(C.lista, scope);
      for (const b of L0) { const a = JSON.parse(b.ds).action; if (NO.has(a)) continue; if (scope === 'app' && (a === 'settings' || a === 'set-close')) continue;
        sondas++; if (!(await C.volver(pg, snap, n.tab, n.pasos, 500))) continue;
        const ok = await pg.evaluate(C.tocar, b); if (!ok) continue; await pg.waitForTimeout(700);
        const ev = await pg.evaluate(() => ({ abierta: sheetOpen(), confirm: askOpen(), nombre: sheetOpen() ? ($('sheet').dataset.n || '') : null, full: $('sheet').classList.contains('full'), tit: sheetOpen() ? (($('sheetBody').querySelector('h3') || {}).textContent || '').replace(/\s+/g, ' ').trim() : '', antes: null }));
        if (ev.confirm) { await pg.evaluate(() => $('confirmNo').click()); continue; }
        if (!ev.abierta) { const h1b = await pg.evaluate(() => (document.querySelector('#view h1') || {}).textContent || ''); // otra pantalla de Ajustes («Más»): es #view, no hoja
          if (AJ && h1b && h1b !== h1 && !vistos.has('vista|' + h1b)) { vistos.add('vista|' + h1b); const pasos = n.pasos.concat([b]); rutas.push({ estado: est, tab: n.tab, pasos, cadena: n.cadena.map(x => x.tit).concat([h1b.trim()]), familia: 'vista', tit: h1b.trim(), vista: true }); if (pasos.length < 3) cola.push({ tab: n.tab, pasos, cadena: n.cadena.concat([{ nombre: 'vista', tit: h1b.trim() }]) }); }
          continue; }
        const padre = n.cadena.length ? n.cadena[n.cadena.length - 1] : null;
        // misma hoja que la de partida (un toque que no cambia de hoja: un campo, un selector)
        if (padre && padre.nombre === ev.nombre && padre.tit === ev.tit) continue;
        let fam = ev.nombre || ev.tit; if (padre && padre.nombre === 'album' && !ev.nombre) fam = 'album-hijo';
        const clave = fam + '|' + ev.tit; if (vistos.has(clave)) continue;
        porFam[fam] = (porFam[fam] || 0); if (REPITE.has(fam) && porFam[fam] >= 2) continue;
        vistos.add(clave); porFam[fam]++;
        const pasos = n.pasos.concat([b]), cadena = n.cadena.concat([{ nombre: ev.nombre, tit: ev.tit }]);
        rutas.push({ estado: est, tab: n.tab, pasos, cadena: cadena.map(x => x.tit), familia: fam, tit: ev.tit, full: ev.full });
        if (!expandidas.has(fam) && pasos.length < 4) { expandidas.add(fam); cola.push({ tab: n.tab, pasos, cadena }); }
      }
      process.stdout.write('.');
    }
    nota.push({ est, sondas, hojas: rutas.filter(r => r.estado === est).length, errores: pg._err.slice(0, 5) });
    await ctx.close();
  }
  fs.writeFileSync(path.join(C.O, 'datos', AJ ? 'rutas-ajustes.json' : 'rutas.json'), JSON.stringify({ nota, rutas }, null, 1));
  console.log('\n' + JSON.stringify(nota)); for (const r of rutas) console.log(r.estado.padEnd(6), r.tab.padEnd(9), r.familia.padEnd(14), r.cadena.join(' › '));
  await br.close();
})();
