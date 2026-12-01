// vivo.js · las dos propuestas en uso, con la capa puesta y clics reales. Sale con 1 si algo falla. Uso (desde /home/user): node vivo.js   ·   FALLA=pegada|salto node vivo.js
// Comprueba: (1) «Ya pagué» con la capa puesta. En «El mes en el camino»: antes, el camino trae los pagos que siguen al de la franja y el día de pago; después,
// el que pasó a la franja sale del camino y el encabezado dice «1 ya pagado»; las horas van dentro del mismo bloque y debajo de la franja quedan 3 bloques.
// En la variante «todas las paradas»: la parada pasa a ✓ y la resaltada es la que sigue, la misma de la franja. En «Lo de hoy primero» la fila pasa a decir «1 ya pagado»; (2) cambiar de tema y de pestaña y volver deja la pantalla igual; (3) en inglés todo el camino sale del diccionario en inglés;
// (4) variante plegada: tocar «N ya pagados» abre las paradas en el mismo lugar, se queda abierto al volver a pintar y se cierra al salir de la pestaña;
// (5) el recorrido de Hoy corre con la capa: cada paso encuentra lo que ilumina y no hay errores; (6) a media bienvenida o en Armá tu plan la capa no hace nada.
const { chromium } = require('playwright'); const h = require('./h'); const fs = require('fs'), path = require('path');
const FALLA = process.env.FALLA || '';
const fallas = []; let n = 0; const ok = (bien, que) => { n++; if (!bien) fallas.push(que); };
const N = s => String(s || '').replace(/[  ]/g, ' ').replace(/\s+/g, ' ').trim();
const CAMINO = () => ({ paradas: [...document.querySelectorAll('#view .rc-ruta .rc-parada')].filter(p => p.checkVisibility()).map(p => [p.id || p.dataset.id || 'pliegue', p.querySelector('.rc-ok') ? '✓' : '', p.classList.contains('rc-va') ? 'va' : '', (p.querySelector('.rc-nombre, .eyebrow') || {}).textContent, (p.querySelector('.amt, .num') || {}).textContent || '', (p.querySelector('small, .sub') || {}).textContent || '']),
  cab: (document.querySelector('#view .rc-cab') || {}).innerText || '', pie: !!document.querySelector('#view #rcMes > #hoyCajitas #hoursCard'), bloques: [...document.querySelectorAll('#view .cr-hoja > *')].filter(e => e.checkVisibility() && e.getBoundingClientRect().height > 0).length, franja: (b => b ? b.dataset.id : null)(document.querySelector('#view .pila [data-action=pay]')), texto: document.getElementById('view').innerText.replace(/\s+/g, ' ') });
(async () => {
  await h.servir(); const br = await chromium.launch();
  // ---- (1) y (2) El mes en el camino
  { const [ctx, pg] = await h.nuevo(br, 440, 956, 'v8', { reducedMotion: 'reduce' }); await h.estado(pg, 'base', 'light'); await h.capa(pg, 'mes-en-el-camino');
    if (FALLA === 'pegada') await pg.addScriptTag({ content: 'window.__v8runs.unshift(()=>{const c=document.querySelector("#view #hoyCajitas");if(c&&typeof justPaid!=="undefined"&&justPaid)c.dataset.rc="x"});' }); // sabotaje: después de pagar la capa no vuelve a armar el camino
    const a = await pg.evaluate(CAMINO); ok(a.franja === 'd1' && JSON.stringify(a.paradas.map(p => p[0])) === '["d2","d3","untilCard"]' && a.paradas.every(p => !p[1] && !p[2]) && !/ya pagado/.test(a.cab) && a.pie && a.bloques === 3, '(1) antes de pagar: franja ' + a.franja + ' ' + JSON.stringify(a.paradas) + ' cab ' + a.cab + ' pie ' + a.pie + ' bloques ' + a.bloques);
    await h.pagar(pg); const b = await pg.evaluate(CAMINO);
    ok(b.franja === 'd2' && JSON.stringify(b.paradas.map(p => p[0])) === '["d3","untilCard"]' && N(b.paradas[0][5]) === 'toca pagar el 20' && /1 ya pagado/.test(b.cab) && b.pie && b.bloques === 3, '(1) después de «Ya pagué»: franja ' + b.franja + ' ' + JSON.stringify(b.paradas) + ' cab ' + b.cab);
    await pg.evaluate(() => { S.theme = 'dark'; save(true); applyTheme(); render(); }); await pg.waitForTimeout(300); const c = await pg.evaluate(CAMINO); ok(JSON.stringify(c.paradas) === JSON.stringify(b.paradas), '(2) al cambiar de tema cambia el camino');
    await pg.locator('#nav [data-tab=debts]').click(); await pg.waitForTimeout(600); await pg.locator('#nav [data-tab=today]').click(); await pg.waitForTimeout(800); const d = await pg.evaluate(CAMINO); ok(JSON.stringify(d.paradas) === JSON.stringify(b.paradas), '(2) al ir a Deudas y volver cambia el camino: ' + JSON.stringify(d.paradas));
    // tocar una parada abre la hoja de esa deuda y, al cerrarla, Hoy sigue igual
    await pg.locator('#view .rc-ruta .rc-parada[data-id=d3]').click(); await pg.waitForTimeout(800); const hoja = await pg.evaluate(() => ({ abierta: document.getElementById('sheet').classList.contains('open'), txt: document.getElementById('sheetBody').innerText.slice(0, 60) })); ok(hoja.abierta && /Carro/.test(hoja.txt), '(2) la parada de Carro no abre su hoja: ' + JSON.stringify(hoja));
    await pg.evaluate(() => closeSheet(true)); await pg.waitForTimeout(500); const e = await pg.evaluate(CAMINO); ok(JSON.stringify(e.paradas) === JSON.stringify(b.paradas), '(2) al cerrar la hoja cambia el camino');
    ok(!pg._err.length, 'consola (camino): ' + pg._err.join(' | ')); await ctx.close(); }
  // ---- (1) variante «todas las paradas»
  { const [ctx, pg] = await h.nuevo(br, 440, 956, 'v8', { reducedMotion: 'reduce' }); await h.estado(pg, 'base', 'light'); await h.capa(pg, 'mes-en-el-camino', { todas: true });
    const a = await pg.evaluate(CAMINO); ok(a.paradas.length === 4 && a.paradas[0][2] === 'va' && a.paradas[0][0] === a.franja && a.paradas[3][0] === 'untilCard' && !a.pie, '(1) todas, antes de pagar: ' + JSON.stringify(a.paradas));
    await h.pagar(pg); const b = await pg.evaluate(CAMINO);
    ok(b.paradas.length === 4 && b.paradas[0][1] === '✓' && N(b.paradas[0][5]) === 'pagado el 11' && b.paradas[1][2] === 'va' && b.paradas[1][0] === b.franja && /1 ya pagado/.test(b.cab), '(1) todas, después de «Ya pagué»: ' + JSON.stringify(b.paradas) + ' cab ' + b.cab);
    ok(!pg._err.length, 'consola (todas): ' + pg._err.join(' | ')); await ctx.close(); }
  // ---- (1) «Todo el mes en un camino»: la franja es la primera parada; al pagar, la marca sigue en la franja (con el pago que sigue) y la línea llega al bloque
  { const [ctx, pg] = await h.nuevo(br, 440, 956, 'v8', { reducedMotion: 'reduce' }); await h.estado(pg, 'base', 'light'); await h.capa(pg, 'camino-desde-arriba');
    const FR = () => pg.evaluate(() => { const F = document.querySelector('#view .cr-franja'), m = F.querySelector(':scope > .rc-marca'), l = F.querySelector(':scope > .rc-baja'), s = document.querySelector('#view #rcMes'); const tx = F.querySelector('.cr-heroe .big, .cr-heroe .focus-title'), g = document.createRange(); g.selectNodeContents(tx);
      return { marca: !!m, llega: l && s ? +(s.getBoundingClientRect().top - l.getBoundingClientRect().bottom).toFixed(1) : null, inicio: F.classList.contains('rc-inicio'), hecha: F.classList.contains('rc-hecha'), columna: +g.getBoundingClientRect().left.toFixed(1), ejeMarca: m ? +(m.getBoundingClientRect().left + m.getBoundingClientRect().width / 2).toFixed(1) : null }; });
    if (FALLA === 'salto') await pg.addStyleTag({ content: '#view .cr-franja.rc-inicio .cr-heroe .fr-body{padding-left:0!important;align-items:center!important;text-align:center!important}' }); // sabotaje: con todo pagado la franja vuelve al centro
    const a = await pg.evaluate(CAMINO), fa = await FR(); ok(a.franja === 'd1' && JSON.stringify(a.paradas.map(p => p[0])) === '["d2","d3","untilCard"]' && fa.marca && fa.llega >= 3.5 && fa.llega <= 6 && a.pie && a.bloques === 3, '(1) desde arriba, antes de pagar: ' + JSON.stringify(a.paradas.map(p => p[0])) + ' ' + JSON.stringify(fa));
    await h.pagar(pg); await pg.waitForTimeout(300); const b = await pg.evaluate(CAMINO), fb = await FR(); ok(b.franja === 'd2' && JSON.stringify(b.paradas.map(p => p[0])) === '["d3","untilCard"]' && /1 ya pagado/.test(b.cab) && fb.marca && fb.llega >= 3.5 && fb.llega <= 6, '(1) desde arriba, después de «Ya pagué»: ' + JSON.stringify(b.paradas.map(p => p[0])) + ' cab ' + b.cab + ' ' + JSON.stringify(fb));
    await pg.locator('#nav [data-tab=debts]').click(); await pg.waitForTimeout(600); await pg.locator('#nav [data-tab=today]').click(); await pg.waitForTimeout(800); const fc = await FR(); ok(fc.marca && fc.llega >= 3.5 && fc.llega <= 6, '(2) desde arriba, al ir a Deudas y volver: ' + JSON.stringify(fc));
    await h.pagar(pg); await pg.waitForTimeout(300); const fu = await FR();   // queda un solo pago: el último
    await h.pagar(pg); await pg.waitForTimeout(400); const fd = await FR(), d = await pg.evaluate(CAMINO);
    ok(fd.marca && fd.inicio && fd.hecha && fd.llega >= 3.5 && fd.llega <= 6 && d.paradas.length === 1 && d.paradas[0][0] === 'untilCard' && /3 ya pagados/.test(d.cab), '(1) desde arriba, con todo pagado: ' + JSON.stringify(fd) + ' ' + JSON.stringify(d.paradas.map(p => p[0])) + ' cab ' + d.cab);
    ok(Math.abs(fd.columna - fu.columna) <= 0.5 && Math.abs(fd.ejeMarca - fu.ejeMarca) <= 0.5, '(1) desde arriba, al pagar el último pago el texto de la franja salta: columna ' + fu.columna + ' → ' + fd.columna + ' · eje de la marca ' + fu.ejeMarca + ' → ' + fd.ejeMarca);
    ok(!pg._err.length, 'consola (desde arriba): ' + pg._err.join(' | ')); await ctx.close(); }
  // ---- (1) Lo de hoy primero
  { const [ctx, pg] = await h.nuevo(br, 440, 956, 'v8', { reducedMotion: 'reduce' }); await h.estado(pg, 'base', 'light'); await h.capa(pg, 'hoy-ordenado');
    const lee = () => pg.evaluate(() => { const f = document.querySelector('#view #hoyCajitas > .rc-mes-fila'); return f ? { txt: f.innerText.replace(/\s+/g, ' ').trim(), filas: document.querySelectorAll('#view #hoyCajitas > *').length, acc: !!document.querySelector('#view .cr-accesos') && document.querySelector('#view .cr-accesos').checkVisibility() } : null; });
    const a = await lee(); ok(a && /^Ver los 3 pagos del mes ›?$/.test(a.txt) && a.filas === 3 && !a.acc, '(1) ordenado antes de pagar: ' + JSON.stringify(a));
    await h.pagar(pg); const b = await lee(); ok(b && /^Ver los 3 pagos del mes 1 ya pagado/.test(b.txt) && b.filas === 3 && !b.acc, '(1) ordenado después de «Ya pagué»: ' + JSON.stringify(b));
    ok(!pg._err.length, 'consola (ordenado): ' + pg._err.join(' | ')); await ctx.close(); }
  // ---- (3) en inglés
  for (const prop of h.PROPS) { const [ctx, pg] = await h.nuevo(br, 440, 956, 'v8', { reducedMotion: 'reduce' }); await h.estado(pg, 'uno-pagado', 'light', { en: true }); await h.capa(pg, prop); const c = await pg.evaluate(CAMINO);
    if (prop === 'mes-en-el-camino') ok(/THIS MONTH'S PAYMENTS/i.test(c.cab) && /1 already paid/.test(c.cab) && c.paradas.length === 2 && /^due on the 20/.test(N(c.paradas[0][5])) && /Until payday/i.test(c.paradas[1][3]), '(3) inglés, camino: ' + c.cab + ' ' + JSON.stringify(c.paradas));
    else ok(/See all 3 payments|3 payments/.test(c.texto) && /1 already paid/.test(c.texto), '(3) inglés, ordenado: ' + c.texto.slice(0, 300));
    ok(!/(pagado|toca pagar|Pagos de este mes|ya pagado|Hasta tu día)/.test(c.texto), '(3) queda español en inglés (' + prop + '): ' + c.texto.slice(0, 400));
    ok(!pg._err.length, 'consola (inglés ' + prop + '): ' + pg._err.join(' | ')); await ctx.close(); }
  // ---- (4) variante plegada
  { const [ctx, pg] = await h.nuevo(br, 440, 956, 'v8', { reducedMotion: 'reduce' }); await h.estado(pg, 'siete', 'light'); await h.capa(pg, 'mes-en-el-camino', { plegar: true, todas: true });
    const a = await pg.evaluate(CAMINO); ok(a.paradas.length === 7 && a.paradas[0][0] === 'pliegue' && N(a.paradas[0][3]) === '2 ya pagados' && !/ya pagados/.test(a.cab), '(4) plegado: ' + JSON.stringify(a.paradas.map(p => p[0])) + ' cab ' + a.cab);
    await pg.locator('#view .rc-ruta .rc-pliegue').click(); await pg.waitForTimeout(200); const b = await pg.evaluate(CAMINO); ok(b.paradas.length === 8 && b.paradas[0][1] === '✓' && b.paradas[1][1] === '✓' && /2 ya pagados/.test(b.cab), '(4) abierto: ' + JSON.stringify(b.paradas.map(p => p[0])) + ' cab ' + b.cab);
    await pg.evaluate(() => { render(); }); await pg.waitForTimeout(200); const c = await pg.evaluate(CAMINO); ok(c.paradas.length === 8, '(4) al volver a pintar se cierra: ' + c.paradas.length);
    await pg.locator('#nav [data-tab=debts]').click(); await pg.waitForTimeout(600); await pg.locator('#nav [data-tab=today]').click(); await pg.waitForTimeout(800); const d = await pg.evaluate(CAMINO); ok(d.paradas.length === 7 && d.paradas[0][0] === 'pliegue', '(4) al salir y volver no se pliega de nuevo: ' + d.paradas.length);
    ok(!pg._err.length, 'consola (plegado): ' + pg._err.join(' | ')); await ctx.close(); }
  // ---- (5) el recorrido de Hoy con la capa
  for (const prop of [...h.PROPS, 'camino-desde-arriba']) { const [ctx, pg] = await h.nuevo(br, 440, 956, 'v8', { reducedMotion: 'reduce' }); await h.estado(pg, 'base', 'light'); await h.capa(pg, prop);
    const pasos = await pg.evaluate(async () => { const L = TIPS.today(), o = []; startTour('today'); await new Promise(r => setTimeout(r, 900));
      for (let i = 0; i < L.length; i++) { const el = document.querySelector(L[i].sel) || (L[i].alt && document.querySelector(L[i].alt)); o.push([L[i].sel, !!el && el.checkVisibility(), typeof tourI === 'number' ? tourI : null]); const nx = [...document.querySelectorAll('button')].find(b => b.checkVisibility() && /^(Siguiente|Listo)/.test(b.innerText.trim())); if (nx) nx.click(); await new Promise(r => setTimeout(r, 700)); }
      if (typeof tourI === 'number' && tourI >= 0) endTour(); return o; });
    ok(pasos.length >= 3 && pasos.every(p => p[1]), '(5) recorrido con ' + prop + ': ' + JSON.stringify(pasos)); ok(!pg._err.length, 'consola (recorrido ' + prop + '): ' + pg._err.join(' | ')); console.log('recorrido', prop, JSON.stringify(pasos)); await ctx.close(); }
  // ---- (6) Armá tu plan abierto desde Hoy: la capa no toca nada
  { const [ctx, pg] = await h.nuevo(br, 440, 956, 'v8', { reducedMotion: 'reduce' }); await h.estado(pg, 'base', 'light'); await h.capa(pg, 'mes-en-el-camino');
    await pg.evaluate(() => { tab = 'debts'; render(); }); await pg.waitForTimeout(300); await pg.evaluate(() => { const b = [...document.querySelectorAll('#view [data-action=wiz-open]')].pop(); if (b) b.click(); }); await pg.waitForTimeout(900);
    const r = await pg.evaluate(() => ({ wiz: !!document.querySelector('#view > section.wiz'), capa: !!document.querySelector('#view .rc-ruta, #view .rc-mes-fila') })); ok(r.wiz && !r.capa, '(6) en Armá tu plan: ' + JSON.stringify(r)); ok(!pg._err.length, 'consola (Armá tu plan): ' + pg._err.join(' | ')); await ctx.close(); }
  await br.close(); h.cerrar();
  console.log(`\nen vivo${FALLA ? ' (sabotaje: ' + FALLA + ')' : ''}: ${n - fallas.length} de ${n}`); fallas.forEach(f => console.log('  FALLA · ' + f.slice(0, 700)));
  fs.mkdirSync(path.join(__dirname, 'datos'), { recursive: true }); fs.writeFileSync(path.join(__dirname, 'datos', 'vivo' + (FALLA ? '-falla-' + FALLA : '') + '.json'), JSON.stringify({ n, fallas }, null, 1));
  process.exit(fallas.length ? 1 : 0);
})();
