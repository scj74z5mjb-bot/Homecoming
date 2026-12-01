// Ajustes agrupado · «cuántos toques» con clics reales, desde Hoy, a 390 de día, en la 7.114 (app) y en agrupado.
// Por cada función: se recarga, se parte de Hoy, se toca el camino (cada pg.click es un toque) y se comprueba que pasó lo que la app hace:
// abre su hoja (título), baja un archivo, abre el selector de archivo, empieza el recorrido, pide confirmar, carga el ejemplo o cierra la pantalla.
// Sale con 1 si algún camino no llega o no hace lo que hace en la 7.114. Uso: HC_PUERTO=8127 bash ./con-servidor-p.sh node tanda2/ajustes/toques.js
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'); const C = require('./comun');
const G = 'button.icon[data-action=settings]', MAS = '#view [data-action=more]';
const fila = k => `#view [data-action=set-f][data-k="${k}"]`;
// [función, camino en app, camino en agrupado, comprobación]
const hoja = t => ({ tipo: 'hoja', t });
const F = [
  ['Lo que te llega al mes', [G, fila('sal')], [G, fila('sal')], hoja('Lo que te llega al mes')],
  ['Día de pago', [G, fila('pay')], [G, fila('pay')], hoja('Día de pago')],
  ['Horas que trabajás a la semana', [G, fila('hrs')], [G, fila('hrs')], hoja('Horas que trabajás a la semana')],
  ['Lo básico al mes', [G, fila('ess')], [G, fila('ess')], hoja('Lo básico al mes')],
  ['Ahorro al mes', [G, fila('fund')], [G, fila('fund')], hoja('Ahorro al mes')],
  ['Cómo te llamo', [G, fila('name')], [G, fila('name')], hoja('Cómo te llamo')],
  ['Idioma', [G, fila('lang')], [G, fila('lang')], hoja('Idioma')],
  ['Tema', [G, fila('theme')], [G, fila('theme')], hoja('Tema')],
  ['Moneda', [G, '#view [data-action=cur-sheet]'], [G, '#view [data-action=cur-sheet]'], hoja('Moneda')],
  ['Contanos', [G, '#view [data-action=fb-sheet]'], [G, '#view [data-action=fb-sheet]'], hoja(null)],
  ['Ver los datos de ejemplo («Más» / «Datos de ejemplo»)', [G, MAS], [G, MAS], { tipo: 'lista-ejemplos' }],
  ['Cargar un ejemplo («Tarjeta cara»)', [G, MAS, '#sheet.open [data-action=demo-load][data-k=cards]'], [G, MAS, '#sheet.open [data-action=demo-load][data-k=cards]'], { tipo: 'ejemplo', k: 'cards' }],
  ['Descargar respaldo', [G, MAS, '#sheet.open [data-action=backup]'], [G, '#view [data-action=backup]'], { tipo: 'descarga' }],
  ['Exportar pagos (CSV)', [G, MAS, '#sheet.open [data-action=csv]'], [G, '#view [data-action=csv]'], { tipo: 'descarga' }],
  ['Restaurar un respaldo', [G, MAS, '#sheet.open [data-action=restore]'], [G, '#view [data-action=restore]'], { tipo: 'archivo' }],
  ['Ver el recorrido otra vez', [G, MAS, '#sheet.open [data-action=tour]'], [G, '#view [data-action=tour]'], { tipo: 'recorrido' }],
  ['Borrar todo y empezar de cero (hasta la confirmación)', [G, MAS, '#sheet.open [data-action=reset]'], [G, '#view [data-action=reset]'], { tipo: 'confirmar' }],
];
(async () => {
  const br = await chromium.launch(); const filas = [], fallas = [];
  for (const [nom, cA, cG, ok] of F) { const r = { funcion: nom };
    for (const [v, cam] of [['app', cA], ['agrupado', cG]]) {
      const [ctx, pg] = await C.L.nuevo(br, 390, 844); await C.estado(pg, 'normal', 'light'); await C.poner(pg, v); await pg.waitForTimeout(1200);
      let toques = 0, nota = '';
      const ev = ok.tipo === 'descarga' ? pg.waitForEvent('download', { timeout: 8000 }).catch(() => null) : ok.tipo === 'archivo' ? pg.waitForEvent('filechooser', { timeout: 8000 }).catch(() => null) : null;
      try { for (const s of cam) { await pg.click(s, { timeout: 5000 }); toques++; await pg.waitForTimeout(1500); } } catch (e) { nota = 'no se pudo tocar: ' + e.message.split('\n')[0]; }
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
      r[v] = { toques, llego, nota, errores: pg._err.length }; if (!llego) fallas.push(`${v} · ${nom}: ${nota}`); if (pg._err.length) fallas.push(`${v} · ${nom}: errores ${JSON.stringify(pg._err)}`);
      await ctx.close(); }
    filas.push(r); console.log(`${nom.padEnd(56)} app ${r.app.toques} ${r.app.llego ? 'sí' : 'NO'} · agrupado ${r.agrupado.toques} ${r.agrupado.llego ? 'sí' : 'NO'} · ${r.agrupado.nota}`); }
  fs.mkdirSync(path.join(__dirname, 'datos'), { recursive: true }); fs.writeFileSync(path.join(__dirname, 'datos', 'toques.json'), JSON.stringify({ fallas, filas }, null, 1));
  await br.close(); if (fallas.length) { console.log('\nFALLA:\n' + fallas.join('\n')); process.exit(1); } console.log('\nPASA: cada función llega y hace lo mismo que en la 7.114');
})();
