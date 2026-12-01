// largo.js · «Largo» y «Cifras repetidas»: alto total, cuánto se desliza, filas y bloques a la vista, y cuántas veces sale cada monto,
// antes (7.114 y v8 de hoy) y después (cada propuesta), a 440 × 956 y 320 × 568, en cada estado. → datos/largo.json y datos/largo.md
// VERS=numeros-a-la-vista@vista SUF=-vista node largo.js mide solo la variante → datos/largo-vista.json y .md (ANCHOS=440x956,390x844,320x568)
const { chromium } = require('playwright'); const h = require('./h'); const fs = require('fs'), path = require('path');
const MED = sel => { const root = document.querySelector(sel), full = sel !== '#view'; const N = s => String(s || '').replace(/\s+/g, ' ').trim();
  const alto = full ? Math.max(document.getElementById('sheet').scrollHeight, 0) : document.documentElement.scrollHeight;
  // el final de lo que hay (lo último con texto), sin el relleno de abajo
  const fin = Math.max(0, ...[...root.querySelectorAll('button, p, h1, h2, h3')].filter(e => e.checkVisibility()).map(e => e.getBoundingClientRect().bottom + (full ? document.getElementById('sheet').scrollTop : scrollY)));
  const filas = [...root.querySelectorAll('.door, .aj-filas > .btn, .aj-borrar, .aj-cab, .row-btn, .btn')].filter(e => e.checkVisibility()).length;
  const montos = {}; (root.innerText.match(/[₡$€£]\s?[\d.,]*\d/g) || []).forEach(m => { montos[m] = (montos[m] || 0) + 1; });
  const bloques = full ? 1 : (document.querySelectorAll('#view .aj-grupo').length || 1);
  const he = document.querySelector('#view .reac-dato[data-k="sal"] .val');
  return { alto, fin: Math.round(fin), vh: innerHeight, desliza: Math.max(0, alto - innerHeight), filas, bloques, montos, heroe: he && !full ? parseFloat(getComputedStyle(he).fontSize) : null }; };
const VERS = (process.env.VERS || 'a114,v8,ajustes-una-vez,numeros-a-la-vista').split(','), SUF = process.env.SUF || '';
const ANCHOS = (process.env.ANCHOS || '440x956,320x568').split(',').map(x => x.split('x').map(Number));
(async () => {
  await h.servir(); const br = await chromium.launch(); const out = [];
  for (const [w, al] of ANCHOS) for (const resp of [false, true]) for (const v of VERS) {
    const [ctx, pg] = await h.nuevo(br, w, al, v === 'a114' ? 'a114' : 'v8', { respaldo: resp, reduce: true }); await h.estado(pg, resp ? 'respaldo' : 'base', 'light'); if (resp) await h.activar(pg); await h.capa(pg, v === 'a114' || v === 'v8' ? null : v);
    for (const st of h.ESTADOS.filter(s => (s === 'respaldo') === resp)) {
      await h.estado(pg, st, 'light'); await h.entrar(pg); await pg.evaluate(() => document.fonts.ready); const add = async (vista, sel) => out.push({ w, st, v, vista, ...(await pg.evaluate(MED, sel)) });
      if (v === 'a114') { await add('Ajustes', '#view'); await pg.click('#view [data-action=more]'); await pg.waitForTimeout(500); await add('hoja «Más»', '#sheet'); await pg.evaluate(() => closeSheet()); await pg.waitForTimeout(250); }
      else if (!v.startsWith('numeros-a-la-vista')) { await add('al entrar', '#view'); await pg.evaluate(() => { document.querySelectorAll('#view .aj-cab').forEach(b => { if (b.getAttribute('aria-expanded') === 'false') b.click(); }); }); await pg.waitForTimeout(150); await add('los cuatro abiertos', '#view'); }
      else { await add('al entrar', '#view'); for (const g of (v.includes('@') ? ['datos', 'ayuda'] : ['app', 'datos', 'ayuda'])) { await pg.click(`#view .aj-grupo[data-g="${g}"] .aj-cab`); await pg.waitForTimeout(400); await add('pantalla ' + g, '#sheet'); await pg.evaluate(() => closeSheet()); await pg.waitForTimeout(250); } }
    }
    await ctx.close();
  }
  await br.close(); h.cerrar(); fs.writeFileSync(path.join(__dirname, 'datos', 'largo' + SUF + '.json'), JSON.stringify(out, null, 0));
  const NV = { a114: '7.114', v8: 'v8 de hoy', 'ajustes-una-vez': '«Cada cosa una vez»', 'numeros-a-la-vista': '«Tus números a la vista»', 'numeros-a-la-vista@vista': 'variante (preferencias a la vista)' };
  let md = '| Estado | Versión | Vista | 440 × 956: alto · se desliza · filas | 320 × 568: alto · se desliza · filas |\n|---|---|---|---|---|\n';
  for (const a of out.filter(x => x.w === 440)) { const b = out.find(x => x.w === 320 && x.st === a.st && x.v === a.v && x.vista === a.vista), c = out.find(x => x.w === 390 && x.st === a.st && x.v === a.v && x.vista === a.vista); md += `| ${a.st} | ${NV[a.v]} | ${a.vista} | ${a.alto} · ${a.desliza} · ${a.filas} | ${b.alto} · ${b.desliza} · ${b.filas} |${c ? ` (390 × 844: ${c.alto} · ${c.desliza})` : ''}\n`; }
  md += '\nCifras repetidas (cuántas veces sale cada monto en la pantalla de Ajustes; estados base y largo, 440):\n\n| Estado | Versión | Vista | Montos y veces |\n|---|---|---|---|\n';
  for (const a of out.filter(x => x.w === 440 && (x.st === 'base' || x.st === 'largo') && Object.keys(x.montos).length)) md += `| ${a.st} | ${NV[a.v]} | ${a.vista} | ${Object.entries(a.montos).map(([m, n]) => m + ' × ' + n).join(' · ')} |\n`;
  md += '\nTamaño de «lo que te llega al mes» en «Tus números a la vista» (px; 68 que encoge de 2 en 2 hasta caber): ' + out.filter(x => x.heroe).map(x => `${x.st} ${x.w}: ${x.heroe}`).join(' · ') + '\n';
  const rep = out.filter(x => Object.values(x.montos).some(n => n > 1)); md += `\nVistas con algún monto repetido (todos los estados, 440 y 320): ${rep.length} de ${out.length}.\n`;
  fs.writeFileSync(path.join(__dirname, 'datos', 'largo' + SUF + '.md'), md); console.log(md);
})();
