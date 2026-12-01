// «Anotar» (W8) · cuántos toques desde Hoy, con clics reales, a 390 de día, en «aprobado» y en «anotar».
// Por cada acción del inventario: se abre de cero, se parte de Hoy, se toca el camino (cada pg.click es un toque) hasta que está abierta
// la hoja donde se anota (la que tiene el botón que guarda). Se comprueba en las dos versiones: título de la hoja, su texto entero (huella),
// la pestaña, y que debajo queden las mismas hojas que en «aprobado» (nunca «¿Qué querés anotar?»). Después, un «Atrás» del navegador: qué queda.
// Sale con 1 si un camino no llega, si la hoja de «anotar» no es la misma que la de «aprobado», o si la hoja «¿Qué querés anotar?» queda debajo.
// Uso: HC_PUERTO=8124 bash ./con-servidor-p.sh node tanda2/anotar/toques.js     (ST=largo|sin-gastos para otro estado)
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'); const C = require('./comun');
const ST = process.env.ST || 'normal';
const NOAPLICA = { 'sin-gastos': ['yearly'] }[ST] || []; // en ese estado la acción no existe en ninguna de las dos: tiene que faltar en las dos
const TAB = t => `nav [data-action=tab][data-tab=${t}]`, AC = '#view [data-an-acceso]', FI = k => `#sheet.open .an-fila[data-an=${k}]`;
// [clave, acción, camino en aprobado, camino en anotar, botón que guarda (tiene que estar en la hoja final)]
const F = [
  ['pay', 'Ya pagué (pago del mes)', ['#view .pila [data-action=pay]'], [AC, FI('pay')], '#sheet.open [data-action=pay-ok], #sheet.open .btn.apricot'],
  ['extra', 'Anotar un pago extra', ['#view [data-action=extra]'], [AC, FI('extra')], '#sheet.open input'],
  ['yearly', 'Ya lo pagué (gasto del año)', [TAB('savings'), '#view [data-action=yr-list]', '#sheet.open [data-action=yearly-view]'], [AC, FI('yearly'), '#sheet.open [data-action=yearly-view]'], '#sheet.open [data-action=yearly-paid]'],
  ['hand', 'Anotar a mano (un gasto)', [TAB('savings'), '#view [data-action=pf-hand]'], [AC, FI('hand')], '#sheet.open input'],
  ['ess', 'Lo básico', [TAB('savings'), '#view [data-action=ess]'], [AC, FI('ess')], '#sheet.open input'],
  ['add', 'Agregué (al ahorro)', [TAB('progress'), '#view [data-action=fund][data-k=add]'], [AC, FI('add')], '#sheet.open input'],
  ['use', 'Usé (del ahorro)', [TAB('progress'), '#view [data-action=fund][data-k=use]'], [AC, FI('use')], '#sheet.open input'],
];
const foto = pg => pg.evaluate(() => { const s = document.querySelector('#sheet.open'); const b = s && s.querySelector('#sheetBody'); const tx = b ? b.innerText.replace(/\s+/g, ' ').trim() : '';
  let h = 5381; for (let i = 0; i < tx.length; i++) h = ((h << 5) + h + tx.charCodeAt(i)) >>> 0;
  return { abierta: !!s, titulo: b && b.querySelector('h3') ? b.querySelector('h3').textContent.trim() : null, huella: tx.length + '-' + h.toString(36), tab, debajo: typeof SH !== 'undefined' ? SH.length : null, pila: typeof SH !== 'undefined' ? SH.map(x => String(x.k)) : [], full: !!(s && s.classList.contains('full')) }; });
(async () => {
  const br = await chromium.launch(); const filas = [], fallas = [];
  for (const [k, nom, cA, cN, guarda] of F) { const r = { k, accion: nom };
    for (const [v, cam] of [['aprobado', cA], ['anotar', cN]]) {
      const [ctx, pg] = await C.abrir(br, 390, 844, 'light', v, ST);
      let toques = 0, nota = '';
      try { for (const s of cam) { await pg.click(s, { timeout: 5000 }); toques++; await pg.waitForTimeout(1800); } } catch (e) { nota = 'no se pudo tocar: ' + e.message.split('\n')[0]; }
      const f = await foto(pg); const g = await pg.locator(guarda).count();
      await pg.goBack().catch(() => {}); await pg.waitForTimeout(1200); const atras = await foto(pg);
      r[v] = { toques, nota, ...f, botonQueGuarda: g, atras: { abierta: atras.abierta, titulo: atras.titulo, tab: atras.tab }, errores: pg._err };
      if (NOAPLICA.includes(k)) { r[v].noAplica = !!nota && !g; if (!r[v].noAplica) fallas.push(`${v} · ${nom}: tendría que no estar en «${ST}» y está`); await ctx.close(); continue; }
      if (nota) fallas.push(`${v} · ${nom}: ${nota}`); if (!f.abierta || !g) fallas.push(`${v} · ${nom}: no llegó a la hoja donde se anota (${JSON.stringify(f)}, botón ${g})`);
      if (f.pila.includes('anotar')) fallas.push(`${v} · ${nom}: «¿Qué querés anotar?» quedó debajo`); if (pg._err.length) fallas.push(`${v} · ${nom}: errores ${JSON.stringify(pg._err)}`);
      await ctx.close(); }
    if (NOAPLICA.includes(k)) { filas.push(r); console.log(`${nom.padEnd(30)} no aplica en «${ST}»: aprobado ${r.aprobado.noAplica ? 'no está' : 'ESTÁ'} (${r.aprobado.nota}) · anotar ${r.anotar.noAplica ? 'no está la fila' : 'ESTÁ'}`); continue; }
    r.misma = r.aprobado.titulo === r.anotar.titulo && r.aprobado.huella === r.anotar.huella && r.aprobado.tab === r.anotar.tab;
    if (!r.misma) fallas.push(`${nom}: la hoja de «anotar» no es la misma (${r.aprobado.titulo} ${r.aprobado.huella} ${r.aprobado.tab} | ${r.anotar.titulo} ${r.anotar.huella} ${r.anotar.tab})`);
    if (r.anotar.debajo !== r.aprobado.debajo) fallas.push(`${nom}: hojas debajo ${r.aprobado.debajo} en aprobado y ${r.anotar.debajo} en anotar`);
    r.cambio = r.anotar.toques - r.aprobado.toques;
    filas.push(r); console.log(`${nom.padEnd(30)} aprobado ${r.aprobado.toques} · anotar ${r.anotar.toques} (${r.cambio > 0 ? '+' : ''}${r.cambio}) · misma hoja ${r.misma ? 'sí' : 'NO'} «${r.anotar.titulo}» en ${r.anotar.tab} · debajo ${r.anotar.debajo} · Atrás: aprobado ${r.aprobado.atras.abierta ? '«' + r.aprobado.atras.titulo + '»' : 'sin hoja'} en ${r.aprobado.atras.tab}, anotar ${r.anotar.atras.abierta ? '«' + r.anotar.atras.titulo + '»' : 'sin hoja'} en ${r.anotar.atras.tab}`); }
  // la hoja «¿Qué querés anotar?» misma: Atrás la cierra y deja Hoy
  { const [ctx, pg] = await C.abrir(br, 390, 844, 'light', 'anotar', ST); await C.abrirHoja(pg); const a = await foto(pg); await pg.goBack().catch(() => {}); await pg.waitForTimeout(1200); const b = await foto(pg);
    const filasHoja = await pg.evaluate(() => window.__anotarFilas());
    console.log(`\nHoja «${a.titulo}» (${a.abierta ? 'abierta' : 'NO abierta'}, debajo ${a.debajo}); Atrás: ${b.abierta ? 'sigue «' + b.titulo + '»' : 'se cierra'}, pestaña ${b.tab}`);
    console.log('Filas en este estado:', filasHoja.map(f => `${f.k}:${f.aplica ? 'sí' : 'no'}`).join(' '));
    if (!a.abierta || a.titulo !== '¿Qué querés anotar?') fallas.push('la hoja «¿Qué querés anotar?» no abrió'); if (b.abierta || b.tab !== 'today') fallas.push('Atrás con la hoja abierta no vuelve a Hoy');
    filas.push({ hojaAnotar: a, atras: b, filasHoja }); await ctx.close(); }
  fs.mkdirSync(path.join(__dirname, 'datos'), { recursive: true }); fs.writeFileSync(path.join(__dirname, 'datos', `toques-${ST}.json`), JSON.stringify({ fallas, filas }, null, 1));
  await br.close(); if (fallas.length) { console.log('\nFALLA:\n' + fallas.join('\n')); process.exit(1); } console.log(`\nPASA (${ST}): ${F.length - NOAPLICA.length} de ${F.length - NOAPLICA.length} acciones (más ${NOAPLICA.length} que no aplica en las dos) llegan a la misma hoja en las dos versiones, y con las mismas hojas debajo que hoy (nunca «¿Qué querés anotar?» debajo)`);
})();
