// medidas.js · tablas para MEDIDAS: cifras repetidas (cuántas veces sale cada monto en Tu plata) y largo (bloques y alto total), antes y después.
const { chromium } = require('playwright'); const h = require('./h'); const fs = require('fs');
const CIFRAS = () => { const N = s => s.replace(/[  ]/g, ' '); const m = {}; for (const e of document.querySelectorAll('#view *')) { if (!e.checkVisibility()) continue; for (const n of e.childNodes) if (n.nodeType === 3) (N(n.nodeValue).match(/₡[\d,]+/g) || []).forEach(x => { m[x] = (m[x] || 0) + 1; }); } return m; };
const LARGO = () => { const hoja = document.querySelector('#view .cr-hoja'); const vis = e => e.checkVisibility() && e.getBoundingClientRect().height > 1;
  // bloque = cada caja con fondo dentro de la hoja (las tarjetas y el vidrio) más la fila del PRO al final
  const b = [...hoja.children].filter(vis).filter(e => /\bcard\b|cr-vid|pf-doors/.test(e.className) || e.id === 'mnTop').map(e => e.id || e.className.split(' ')[0]);
  return { bloques: b.length, cuales: b.join(' + '), alto: Math.round(document.documentElement.scrollHeight) }; };
(async () => {
  await h.servir(); const br = await chromium.launch(); const R = { cifras: {}, largo: {} };
  for (const w of [440, 320]) for (const prop of [null, 'una-cuenta', 'mes-en-barra']) {
    const [ctx, pg] = await h.nuevo(br, w, 900); await h.estado(pg, 'base', 'light'); await h.capa(pg, prop);
    for (const st of ['base', 'pro', 'pro-gastos']) { await h.estado(pg, st, 'light'); await pg.evaluate(() => { tab = 'savings'; render(); }); await pg.waitForTimeout(300);
      const k = prop || 'v8-hoy'; if (w === 440) R.cifras[st + '·' + k] = await pg.evaluate(CIFRAS); R.largo[st + '·' + k + '·' + w] = await pg.evaluate(LARGO); }
    await ctx.close();
  }
  await br.close(); h.cerrar(); fs.writeFileSync(__dirname + '/datos/medidas.json', JSON.stringify(R, null, 1));
  for (const st of ['base', 'pro', 'pro-gastos']) { const a = R.cifras[st + '·v8-hoy'], u = R.cifras[st + '·una-cuenta'], b = R.cifras[st + '·mes-en-barra']; const ks = [...new Set([...Object.keys(a), ...Object.keys(u), ...Object.keys(b)])];
    console.log(`\n### Cifras repetidas · ${st} · 440\n| Monto | v8 hoy | Una sola cuenta | El mes en una barra |\n|---|---|---|---|`); ks.forEach(x => console.log(`| ${x} | ${a[x] || 0} | ${u[x] || 0} | ${b[x] || 0} |`)); }
  console.log('\n### Largo\n| Estado | Ancho | v8 hoy | Una sola cuenta | El mes en una barra |\n|---|---|---|---|---|');
  for (const st of ['base', 'pro', 'pro-gastos']) for (const w of [440, 320]) { const f = k => { const x = R.largo[st + '·' + k + '·' + w]; return `${x.bloques} bloques · ${x.alto} px`; }; console.log(`| ${st} | ${w} | ${f('v8-hoy')} | ${f('una-cuenta')} | ${f('mes-en-barra')} |`); }
  console.log('\nbloques:', Object.entries(R.largo).filter(([k]) => k.includes('·440')).map(([k, v]) => k + ': ' + v.cuales).join('\n'));
})();
