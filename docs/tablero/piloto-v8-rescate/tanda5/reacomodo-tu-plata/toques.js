// toques.js · cuántos toques desde la pestaña «Tu plata» para cada función, antes (v8 de hoy) y después (cada propuesta), con clics reales,
// y si llega a la MISMA hoja o pantalla (huella: título de la hoja, pestaña y el comienzo del texto). También la regla «de ₡X» en la hoja de grupos.
// Sale con 1 si una función no llega a lo mismo. Uso: node toques.js
const { chromium } = require('playwright'); const h = require('./h'); const fs = require('fs');
const F = [
  // [función, estado, pasos antes, pasos después, pasos en la barra (solo mes-en-barra)]
  ['Por día', 'base', ['#mnDay'], ['#mnDay']],
  ['Hasta tu día de pago', 'base', ['#mnDays'], ['#mnDays']],
  ['Te llega al mes', 'base', ['#payOrder [data-action=settings]'], ['#payOrder [data-action=settings]']],
  ['Lo básico (hoja, sin PRO)', 'base', ['#payOrder [data-action=ess]'], ['#payOrder [data-action=ess]'], ['.reac-toque[data-k=ess]']],
  ['Lo que anotaste (sin PRO)', 'gastos', ['#bgAll'], ['#payOrder [data-action=ess]', '#sheet .reac-all']],
  ['Tus deudas', 'base', ['#payOrder [data-action=month]'], ['#payOrder [data-action=month]'], ['.reac-toque[data-k=debt]']],
  ['Ahorro de emergencia', 'base', ['#payOrder [data-scroll=fundProg]'], ['#payOrder [data-scroll=fundProg]'], ['.reac-toque[data-k=fund]']],
  ['Gastos del año (la lista)', 'base', ['#yrSee'], ['#payOrder [data-scroll=yearlyCard]'], ['.reac-toque[data-k=yr]']],
  ['Un gasto del año (Marchamo)', 'base', ['#yrSee', '#sheet .yr-rows .row-btn >> nth=1'], ['#payOrder [data-scroll=yearlyCard]', '#sheet .yr-rows .row-btn >> nth=1']],
  ['+ Agregar un gasto del año', 'base', ['#yearlyCard button.add'], ['#payOrder [data-scroll=yearlyCard]', '#sheet .reac-yr-add']],
  ['Presupuesto por grupo (PRO)', 'base', ['[data-action=pf-pro]'], ['[data-action=pf-pro]']],
  ['Grupo Comida (PRO)', 'pro-gastos', ['#bgC_comida'], ['#payOrder [data-action=ess]', '#sheet .reac-g >> nth=1'], ['.reac-toque[data-k=ess]', '#sheet .reac-g >> nth=1']],
  ['Cambiar montos, colores y emojis (PRO)', 'pro-gastos', ['#bgEdit'], ['#payOrder [data-action=ess]', '#sheet .reac-edit']],
  ['Lo que anotaste (PRO)', 'pro-gastos', ['#bgAll'], ['#payOrder [data-action=ess]', '#sheet .reac-rows [data-reac-src="#bgAll"]']],
  ['Presupuesto PRO · Activo', 'pro-gastos', ['[data-action=pf-pro]'], ['[data-action=pf-pro]']],
];
const huella = () => { const sh = document.getElementById('sheet'), open = sh && sh.classList.contains('open'); const N = s => (s || '').replace(/[  ]/g, ' ').replace(/\s+/g, ' ').trim();
  if (open) { const h3 = sh.querySelector('#sheetBody h3'); return { hoja: true, titulo: N(h3 && h3.textContent), k: (typeof SHCUR !== 'undefined' && SHCUR && SHCUR.k) || null }; }
  return { hoja: false, pestana: tab, arriba: N((document.elementFromPoint(innerWidth / 2, 200) || {}).textContent).slice(0, 40) }; };
(async () => {
  await h.servir(); const br = await chromium.launch(); const filas = []; let malas = 0;
  for (const prop of [null, 'una-cuenta', 'mes-en-barra']) {
    for (const [fn, st, a, d, b] of F) {
      for (const via of prop === 'mes-en-barra' && b ? ['fila', 'barra'] : ['fila']) {
        const pasos = prop ? (via === 'barra' ? b : d) : a; if (!prop && via === 'barra') continue;
        const [ctx, pg] = await h.nuevo(br, 440, 900); await h.estado(pg, st, 'light'); await h.capa(pg, prop);
        await pg.evaluate(() => { tab = 'savings'; render(); scrollTo(0, 0); }); await pg.waitForTimeout(400);
        let err = null; for (const s of pasos) { try { await pg.locator(s).first().click({ timeout: 3000 }); } catch (e) { err = s; break; } await pg.waitForTimeout(800); }
        const hu = err ? { error: 'no se pudo tocar ' + err } : await pg.evaluate(huella);
        filas.push({ fn, prop: prop || 'v8-hoy', via, toques: pasos.length, hu, errores: pg._err.slice() });
        await ctx.close();
      }
    }
  }
  // la regla «de ₡X»: en la hoja de grupos, «de» solo cuando es distinto de lo que le queda (Comida tiene gastos; Casa no)
  const regla = [];
  for (const prop of ['una-cuenta', 'mes-en-barra']) {
    const [ctx, pg] = await h.nuevo(br, 440, 900); await h.estado(pg, 'pro-gastos', 'light'); await h.capa(pg, prop);
    await pg.click('#payOrder [data-action=ess]'); await pg.waitForTimeout(800);
    const r = await pg.evaluate(() => [...document.querySelectorAll('#sheet .reac-g')].map(b => ({ n: b.querySelector('.reac-gn').textContent.trim(), queda: b.querySelector('.amt').textContent.trim(), debajo: (b.querySelector('.reac-sub small') || {}).textContent || '' })));
    const B = await pg.evaluate(() => bgState().grp.map(g => ({ id: g.id, a: money(g.a), r: g.r < 0 ? '−' + money(-g.r) : money(g.r), pasado: g.s > g.a })));
    r.forEach((x, i) => { const g = B[i], debe = g.pasado ? 'te pasaste' : (g.a === g.r ? '' : 'de ' + g.a); regla.push({ prop, grupo: x.n, queda: x.queda, debajo: x.debajo, esperado: debe, ok: x.debajo.trim() === debe }); if (x.debajo.trim() !== debe) malas++; });
    await ctx.close();
  }
  await br.close(); h.cerrar();
  // comparar con la v8 de hoy
  const out = [];
  for (const [fn] of F) { const v = filas.find(f => f.fn === fn && f.prop === 'v8-hoy');
    for (const f of filas.filter(f => f.fn === fn && f.prop !== 'v8-hoy')) { const igual = JSON.stringify(f.hu) === JSON.stringify(v.hu) || (v.hu.hoja && f.hu.hoja && v.hu.titulo === f.hu.titulo) || (!v.hu.hoja && !f.hu.hoja && v.hu.pestana === f.hu.pestana && v.hu.pestana !== 'savings');
      // «Lo básico» con el PRO: hoy no abre hoja, baja a #bgCard (no hay huella de hoja que comparar); se compara contra lo que había en #bgCard
      if (!igual) malas++; out.push({ fn, prop: f.prop, via: f.via, antes: v.toques, despues: f.toques, igual, huellaAntes: v.hu, huellaDespues: f.hu, errores: f.errores.concat(v.errores) }); } }
  fs.writeFileSync(__dirname + '/datos/toques.json', JSON.stringify({ out, regla }, null, 1));
  console.log('| Función | Propuesta | Por | Toques antes | Toques después | Misma hoja | Huella |'); console.log('|---|---|---|---|---|---|---|');
  out.forEach(o => console.log(`| ${o.fn} | ${o.prop} | ${o.via} | ${o.antes} | ${o.despues} | ${o.igual ? 'sí' : 'NO'} | ${o.huellaDespues.hoja ? '«' + o.huellaDespues.titulo + '»' : o.huellaDespues.error || 'pestaña ' + o.huellaDespues.pestana} |`));
  console.log('\nRegla «de ₡X»:'); regla.forEach(r => console.log(`${r.prop} · ${r.grupo}: queda ${r.queda} · debajo «${r.debajo}» · esperado «${r.esperado}» ${r.ok ? 'ok' : 'NO'}`));
  const errs = out.filter(o => o.errores.length); if (errs.length) { console.log('errores de consola', errs.map(e => e.fn + ': ' + e.errores.join(' | '))); malas++; }
  console.log(`\ntoques: ${out.filter(o => o.igual).length} de ${out.length} llegan a lo mismo; regla «de»: ${regla.filter(r => r.ok).length} de ${regla.length}`);
  process.exit(malas ? 1 : 0);
})();
