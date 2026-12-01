// toques.js · cuántos toques desde la pestaña «Hoy» para cada función, antes (v8 de hoy) y después (cada propuesta), con clics reales,
// y si llega a la MISMA hoja o pantalla (huella: título de la hoja, su clave, el comienzo de su texto; o la pestaña y lo que queda arriba; o el archivo que baja).
// Sale con 1 si una función no llega a lo mismo o no se puede tocar. Uso (desde /home/user): node toques.js   ·   FALLA=otra|muda node toques.js (sabotajes)
const { chromium } = require('playwright'); const h = require('./h'); const fs = require('fs'), path = require('path');
const ACC = '#view .cr-accesos .door[data-action=month]', FILA = '#view #hoyCajitas > .rc-mes-fila', CAB = '#view button.rc-cab';
// [función, estado, pasos en la v8 de hoy, en «Lo de hoy primero», en «El mes en el camino», en la variante «todas las paradas», ¿variante plegada?]
// pasos = null: no hace falta tocar nada (ya está a la vista); se comprueba que el texto esté en pantalla. pasos = 'no': en esa versión no existe.
const MP = id => `#payList .mp-row[data-id=${id}] .mp-open`, PAR = id => `#view .rc-ruta .rc-parada[data-id=${id}]`;
const F = [
  ['«Ya pagué» del próximo pago', 'base', ['#view .pila [data-action=pay]'], ['#view .pila [data-action=pay]'], ['#view .pila [data-action=pay]'], ['#view .pila [data-action=pay]']],
  ['Ver los pagos que faltan en el mes (con fecha y monto)', 'base', [ACC], [FILA], null, null],
  ['Hoja «Pagos de este mes»', 'base', [ACC], [FILA], [CAB], [CAB]],
  ['Hoja «Pagos de este mes» con uno pagado (ver el ✓)', 'uno-pagado', [ACC], [FILA], [CAB], [CAB]],
  ['Hoja de una deuda que falta pagar (Carro)', 'base', [ACC, MP('d3')], [FILA, MP('d3')], [PAR('d3')], [PAR('d3')]],
  ['Hoja de la deuda del próximo pago (Tarjeta)', 'base', [ACC, MP('d1')], [FILA, MP('d1')], [CAB, MP('d1')], [PAR('d1')]],
  ['Hoja de una deuda ya pagada (Tarjeta)', 'uno-pagado', [ACC, MP('d1')], [FILA, MP('d1')], [CAB, MP('d1')], [PAR('d1')]],
  ['«Ya pagué» de un pago que no es el próximo (Carro)', 'base', [ACC, '#payList .mp-row[data-id=d3] .mp-pick', '#mpPay'], [FILA, '#payList .mp-row[data-id=d3] .mp-pick', '#mpPay'], [CAB, '#payList .mp-row[data-id=d3] .mp-pick', '#mpPay'], [CAB, '#payList .mp-row[data-id=d3] .mp-pick', '#mpPay']],
  ['«Recordármelos en el calendario» (baja el archivo)', 'base', [ACC, '#sheet [data-action=reminders]'], [FILA, '#sheet [data-action=reminders]'], [CAB, '#sheet [data-action=reminders]'], [CAB, '#sheet [data-action=reminders]']],
  ['«Tu deuda, en horas de trabajo»', 'base', ['#hoursCard'], ['#hoursCard'], ['#hoursCard'], ['#hoursCard']],
  ['«Hasta tu día de pago» (va a Tu plata)', 'base', ['#untilCard'], ['#untilCard'], ['#untilCard'], ['#untilCard']],
  ['«Hasta tu día de pago» sin lo básico (hoja de lo básico)', 'sin-basico', ['#untilCard'], ['#untilCard'], ['#untilCard'], ['#untilCard']],
  ['Paso «Tu aguinaldo»', 'base', ['#stepsCard [data-action=agui-step]'], ['#stepsCard [data-action=agui-step]'], ['#stepsCard [data-action=agui-step]'], ['#stepsCard [data-action=agui-step]']],
  ['«Anotar» de la barra', 'base', ['#nav [data-lg-anotar]'], ['#nav [data-lg-anotar]'], ['#nav [data-lg-anotar]'], ['#nav [data-lg-anotar]']],
  ['Con una sola deuda: «Recordármelo en el calendario» (baja el archivo)', 'una-deuda', ['#view .pila [data-action=reminders]'], ['#view .pila [data-action=reminders]'], ['#view .pila [data-action=reminders]'], ['#view .pila [data-action=reminders]']],
  ['Con una sola deuda: hoja de la deuda desde Hoy', 'una-deuda', 'no', 'no', 'no', [PAR('d1')]],
  ['Compras a cuotas: hoja de una compra que falta pagar (Lentes)', 'cuotas', [ACC, MP('k5')], [FILA, MP('k5')], [PAR('k5')], [PAR('k5')]],
  ['7 pagos: hoja de una deuda ya pagada (Mueblería; la variante, plegada)', 'siete', [ACC, MP('s2')], [FILA, MP('s2')], [CAB, MP('s2')], ['#view .rc-ruta .rc-pliegue', PAR('s2')], true],
];
const huella = () => { const sh = document.getElementById('sheet'), open = sh && sh.classList.contains('open'); const N = s => (s || '').replace(/[  ]/g, ' ').replace(/\s+/g, ' ').trim();
  if (open) { const b = sh.querySelector('#sheetBody'), h3 = b.querySelector('h3'); return { hoja: true, titulo: N(h3 && h3.textContent), k: (typeof SHCUR !== 'undefined' && SHCUR && SHCUR.k) || null, texto: N(b.textContent).slice(0, 90) }; }
  return { hoja: false, pestana: tab, arriba: N((document.querySelector('#view .cr-franja') || document.getElementById('view')).textContent).slice(0, 60) }; };
const SOLO = process.env.SOLO ? process.env.SOLO.split(',').map(Number) : null; // SOLO=2,4: solo esas funciones (por su lugar en la lista, desde 0)
const CUALES = process.env.CUALES ? process.env.CUALES.split(',') : null; // CUALES=camino-desde-arriba: solo esa propuesta contra la v8 de hoy (va a datos/toques-<cuales>.json)
const FF = F.filter((f, i) => !SOLO || SOLO.includes(i));
(async () => {
  await h.servir(); const br = await chromium.launch(); const filas = []; let malas = 0;
  for (const [fn, st, a, o, c, td, pl] of FF) for (const [cual, pasos, prop, todas] of [['v8-hoy', a, null], ['hoy-ordenado', o, 'hoy-ordenado'], ['mes-en-el-camino', c, 'mes-en-el-camino'], ['mes-en-el-camino+todas', td, 'mes-en-el-camino', true], ['camino-desde-arriba', c, 'camino-desde-arriba']].filter(x => !CUALES || x[0] === 'v8-hoy' || CUALES.includes(x[0]))) {
    const [ctx, pg] = await h.nuevo(br, 440, 900, 'v8', { acceptDownloads: true }); await h.estado(pg, st, 'light', { memo: true }); await h.capa(pg, prop, { plegar: !!pl && !!todas, todas: !!todas });
    // sabotaje (FALLA=otra): cada parada abre la hoja de OTRA deuda; (FALLA=muda): el encabezado y la fila nueva no abren nada
    if (prop && process.env.FALLA === 'otra') await pg.addScriptTag({ content: 'window.__v8runs.push(()=>document.querySelectorAll("#view .rc-parada[data-action=dhist]").forEach(p=>{p.dataset.id="d2"}));' });
    if (prop && process.env.FALLA === 'muda') await pg.addStyleTag({ content: '#view .rc-cab,#view #hoyCajitas>.rc-mes-fila{pointer-events:none!important}' });
    await pg.evaluate(() => { tab = 'today'; render(); scrollTo(0, 0); }); await pg.waitForTimeout(700);
    let hu, baja = null; pg.on('download', d => { baja = d.suggestedFilename(); });
    if (pasos === 'no') hu = { noExiste: true };
    else if (pasos === null) { // a la vista: los pagos del mes están en pantalla con su fecha y su monto (o, sin camino, la función no existe en esa versión)
      const txt = await pg.evaluate(() => document.getElementById('view').innerText.replace(/\s+/g, ' ')); const mp = await pg.evaluate(() => monthPayments().filter(x => !x.paid).map(x => [x.d.name, money(x.amount)]));
      hu = prop === 'mes-en-el-camino' || prop === 'camino-desde-arriba' ? { aLaVista: mp.every(([n, m]) => txt.includes(n) && txt.includes(m)), pagos: mp.length } : { noExiste: true };
    } else {
      let err = null; for (const s of pasos) { try { await pg.locator(s).first().click({ timeout: 3000 }); } catch (e) { err = s; break; } await pg.waitForTimeout(900); }
      hu = err ? { error: 'no se pudo tocar ' + err } : baja ? { baja: baja } : await pg.evaluate(huella);
      if (!err && !baja && /reminders/.test(pasos[pasos.length - 1])) { await pg.waitForTimeout(600); if (baja) hu = { baja }; }
    }
    filas.push({ fn, st, cual, toques: pasos === null || pasos === 'no' ? 0 : pasos.length, hu, errores: pg._err.slice() }); await ctx.close();
  }
  await br.close(); h.cerrar();
  const out = [];
  for (const [fn] of FF) { const v = filas.find(f => f.fn === fn && f.cual === 'v8-hoy');
    for (const f of filas.filter(f => f.fn === fn && f.cual !== 'v8-hoy')) {
      let igual;
      if (f.hu.aLaVista !== undefined) igual = f.hu.aLaVista;                                      // ya está en pantalla: 0 toques
      else if (v.hu.noExiste) igual = !f.hu.error && (f.hu.noExiste || f.hu.hoja === true);        // función que la v8 de hoy no tiene en ese estado (se anota como nueva)
      else igual = JSON.stringify(f.hu) === JSON.stringify(v.hu);
      if (!igual || f.errores.length || v.errores.length || f.hu.error || v.hu.error) malas++;
      out.push({ fn, st: f.st, cual: f.cual, antes: v.hu.noExiste ? '—' : v.toques, despues: f.hu.noExiste ? '—' : f.toques, igual, huellaAntes: v.hu, huellaDespues: f.hu, errores: f.errores.concat(v.errores) }); } }
  fs.mkdirSync(path.join(__dirname, 'datos'), { recursive: true }); fs.writeFileSync(path.join(__dirname, 'datos', 'toques' + (process.env.FALLA ? '-falla-' + process.env.FALLA : CUALES ? '-' + CUALES.join('+') : '') + '.json'), JSON.stringify(out, null, 1));
  const dice = hu => hu.error || (hu.noExiste ? 'no existe en esta versión' : hu.aLaVista !== undefined ? (hu.aLaVista ? `los ${hu.pagos} pagos a la vista` : 'NO están a la vista') : hu.baja ? 'baja ' + hu.baja : hu.hoja ? `hoja «${hu.titulo}» (${hu.k})` : 'pestaña ' + hu.pestana);
  console.log('| Función | Estado | Propuesta | Toques antes | Toques después | Llega a lo mismo | A dónde llega |'); console.log('|---|---|---|---|---|---|---|');
  out.forEach(o => console.log(`| ${o.fn} | ${o.st} | ${o.cual} | ${o.antes} | ${o.despues} | ${o.igual ? 'sí' : 'NO'} | ${dice(o.huellaDespues)} |`));
  console.log(`\ntoques: ${out.length - malas} de ${out.length} llegan a lo mismo y sin errores`);
  process.exit(malas ? 1 : 0);
})();
