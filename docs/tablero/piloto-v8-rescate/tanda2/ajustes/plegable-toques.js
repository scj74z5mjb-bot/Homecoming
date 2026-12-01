// Ajustes plegable · «cuántos toques» desde Hoy con clics reales, a 390 de día: 7.114 (app), agrupado sin plegar y plegable (forma de entrada).
// Cada función: se carga la app, se parte de Hoy, se toca el camino (cada clic es un toque; deslizar no cuenta). En plegable el camino NO está escrito a mano:
// antes de cada toque, si lo que hay que tocar está dentro de un grupo cerrado, se toca su encabezado (y eso suma un toque).
// Comprueba que pasó lo mismo que en la 7.114 (misma hoja, mismo archivo, selector, recorrido, confirmación, ejemplo) y que la nota de plegable es igual a la de agrupado.
// Sale con 1 si algo no llega o no hace lo mismo. Uso: HC_PUERTO=8127 bash ./con-servidor-p.sh node tanda2/ajustes/plegable-toques.js   (PLEG_JS=… otra versión)
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'); const P = require('./plegable-comun'); const C = P.C;
const G = 'button.icon[data-action=settings]', MAS = '#view [data-action=more]', fila = k => `#view [data-action=set-f][data-k="${k}"]`, hoja = t => ({ tipo: 'hoja', t });
// [función, grupo en la tabla del hilo, camino 7.114, camino agrupado (= el que se intenta en plegable), comprobación]
const F = [
  ['Lo que te llega al mes', 'num', [G, fila('sal')], [G, fila('sal')], hoja('Lo que te llega al mes')],
  ['Día de pago', 'num', [G, fila('pay')], [G, fila('pay')], hoja('Día de pago')],
  ['Horas que trabajás a la semana', 'num', [G, fila('hrs')], [G, fila('hrs')], hoja('Horas que trabajás a la semana')],
  ['Lo básico al mes', 'num', [G, fila('ess')], [G, fila('ess')], hoja('Lo básico al mes')],
  ['Ahorro al mes', 'num', [G, fila('fund')], [G, fila('fund')], hoja('Ahorro al mes')],
  ['Cómo te llamo', 'app', [G, fila('name')], [G, fila('name')], hoja('Cómo te llamo')],
  ['Idioma', 'app', [G, fila('lang')], [G, fila('lang')], hoja('Idioma')],
  ['Tema', 'app', [G, fila('theme')], [G, fila('theme')], hoja('Tema')],
  ['Moneda', 'app', [G, '#view [data-action=cur-sheet]'], [G, '#view [data-action=cur-sheet]'], hoja('Moneda')],
  ['Descargar respaldo', 'datos', [G, MAS, '#sheet.open [data-action=backup]'], [G, '#view [data-action=backup]'], { tipo: 'descarga' }],
  ['Exportar pagos (CSV)', 'datos', [G, MAS, '#sheet.open [data-action=csv]'], [G, '#view [data-action=csv]'], { tipo: 'descarga' }],
  ['Restaurar un respaldo', 'datos', [G, MAS, '#sheet.open [data-action=restore]'], [G, '#view [data-action=restore]'], { tipo: 'archivo' }],
  ['Borrar todo y empezar de cero (hasta la confirmación)', 'datos', [G, MAS, '#sheet.open [data-action=reset]'], [G, '#view [data-action=reset]'], { tipo: 'confirmar' }],
  ['Ver el recorrido otra vez', 'tour', [G, MAS, '#sheet.open [data-action=tour]'], [G, '#view [data-action=tour]'], { tipo: 'recorrido' }],
  ['Datos de ejemplo (la lista)', 'ej', [G, MAS], [G, MAS], { tipo: 'lista-ejemplos' }],
  ['Contanos', 'ej', [G, '#view [data-action=fb-sheet]'], [G, '#view [data-action=fb-sheet]'], hoja(null)],
  ['Cargar un ejemplo («Tarjeta cara»)', 'cargar', [G, MAS, '#sheet.open [data-action=demo-load][data-k=cards]'], [G, MAS, '#sheet.open [data-action=demo-load][data-k=cards]'], { tipo: 'ejemplo', k: 'cards' }],
];
const MANO = { num: [2, 2, 2], app: [2, 2, 3], datos: [3, 2, 3], tour: [3, 2, 3], ej: [2, 2, 3], cargar: [3, 3, 4] };   // lo que el hilo de diseño le dijo a Wil, contado a mano
const FILA = { num: 'Los 5 de «Tus números»', app: 'Los 4 de «La app» (hoy «Preferencias»)', datos: 'Respaldo, exportar, restaurar y borrar', tour: 'Ver el recorrido otra vez', ej: '«Datos de ejemplo» y «Contanos»', cargar: 'Cargar un ejemplo' };
(async () => {
  const br = await chromium.launch(); const filas = [], fallas = [];
  for (const [nom, gr, cA, cG, ok] of F) { const r = { funcion: nom, grupo: gr };
    for (const [v, cam] of [['app', cA], ['agrupado', cG], ['plegable', cG]]) {
      const [ctx, pg] = await P.abrir(br, 390, 844, 'light', v, 'normal', { entrar: false });
      const desde = await pg.evaluate(() => ({ tab, ajustes: document.body.classList.contains('set-mode'), hoja: !!document.querySelector('#sheet.open') }));
      if (desde.tab !== 'today' || desde.ajustes || desde.hoja) fallas.push(`${v} · ${nom}: no parte de Hoy ${JSON.stringify(desde)}`);
      let toques = 0, nota = ''; const camino = [];
      const ev = ok.tipo === 'descarga' ? pg.waitForEvent('download', { timeout: 9000 }).catch(() => null) : ok.tipo === 'archivo' ? pg.waitForEvent('filechooser', { timeout: 9000 }).catch(() => null) : null;
      try { for (const s of cam) {
          if (v === 'plegable') { const cab = await pg.evaluate(s => { const e = document.querySelector(s); const c = e && e.closest('.aj-cuerpo[hidden]'); return c ? '#' + c.parentElement.querySelector('.aj-cab').id : null; }, s);
            if (cab) { await pg.click(cab, { timeout: 5000 }); toques++; camino.push(cab); await pg.waitForTimeout(500); } }
          await pg.click(s, { timeout: 5000 }); toques++; camino.push(s); await pg.waitForTimeout(1500); } } catch (e) { nota = 'no se pudo tocar: ' + e.message.split('\n')[0]; }
      let llego = false;
      if (!nota) {
        if (ok.tipo === 'hoja') { const t = await pg.evaluate(() => { const s = document.querySelector('#sheet.open'); const h = s && s.querySelector('#sheetBody h3'); return s ? (h ? h.textContent.trim() : '') : null; }); llego = t != null && (ok.t == null || t === ok.t); nota = 'hoja: ' + t; }
        if (ok.tipo === 'lista-ejemplos') { const n = await pg.evaluate(() => document.querySelectorAll('#sheet.open [data-action=demo-load]').length); llego = n === 7; nota = n + ' ejemplos a la vista'; }
        if (ok.tipo === 'ejemplo') { await pg.waitForTimeout(800); const d = await pg.evaluate(() => S.demo); llego = d === ok.k; nota = 'S.demo = ' + d; }
        if (ok.tipo === 'descarga') { const d = await ev; llego = !!d; nota = d ? 'bajó ' + d.suggestedFilename() : 'no bajó nada'; }
        if (ok.tipo === 'archivo') { const d = await ev; llego = !!d; nota = d ? 'abrió el selector de archivo' : 'no abrió el selector'; }
        if (ok.tipo === 'recorrido') { const t = await pg.evaluate(() => typeof tourI === 'number' ? tourI : null); llego = t >= 0; nota = 'tourI = ' + t; }
        if (ok.tipo === 'confirmar') { const t = await pg.evaluate(() => { const c = document.querySelector('#confirm.open'); return c ? c.innerText.replace(/\s+/g, ' ').trim().slice(0, 80) : null; }); llego = !!t; nota = 'confirmación: ' + t; }
      }
      r[v] = { toques, llego, nota, camino, errores: pg._err.length }; if (!llego) fallas.push(`${v} · ${nom}: ${nota}`); if (pg._err.length) fallas.push(`${v} · ${nom}: errores ${JSON.stringify(pg._err)}`);
      await ctx.close(); }
    for (const v of ['agrupado', 'plegable']) if (r[v].nota !== r.app.nota) fallas.push(`${v} · ${nom}: no hace lo mismo que la 7.114 («${r[v].nota}» ≠ «${r.app.nota}»)`);
    filas.push(r); console.log(`${nom.padEnd(54)} 7.114 ${r.app.toques} · agrupado ${r.agrupado.toques} · plegable ${r.plegable.toques} · ${r.plegable.llego ? 'llega' : 'NO LLEGA'} · ${r.plegable.nota}`); }
  // la tabla del hilo de diseño contra lo medido
  const tabla = Object.keys(MANO).map(g => { const fs_ = filas.filter(f => f.grupo === g); const med = ['app', 'agrupado', 'plegable'].map(v => { const s = [...new Set(fs_.map(f => f[v].toques))]; return s.length === 1 ? s[0] : s.join('–'); });
    return { fila: FILA[g], aMano: MANO[g].join('/'), medido: med.join('/'), igual: MANO[g].join('/') === med.join('/') }; });
  console.log('\nTabla (7.114 / agrupado / plegable): a mano → medido'); tabla.forEach(t => console.log(`${t.fila.padEnd(42)} ${t.aMano} → ${t.medido} ${t.igual ? 'igual' : 'DISTINTO'}`));
  fs.mkdirSync(path.join(__dirname, 'datos'), { recursive: true }); fs.writeFileSync(path.join(__dirname, 'datos', process.env.PLEG_JS ? 'plegable-toques-otra.json' : 'plegable-toques.json'), JSON.stringify({ fallas, tabla, filas }, null, 1));
  await br.close(); if (fallas.length) { console.log('\nFALLA:\n' + fallas.join('\n')); process.exit(1); } console.log('\nPASA: cada función llega desde Hoy y hace lo mismo que en la 7.114 en las tres versiones');
})();
