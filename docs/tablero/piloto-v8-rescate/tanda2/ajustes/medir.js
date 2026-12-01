// Ajustes agrupado · PRUEBA. Sale con 1 si algo falla. 9 anchos, día y noche, estados «normal» y «largos» (más «propios» a 320 y 390 de día, solo la bolsa).
// Por cada caso abre las tres versiones (app, estilo, agrupado) con el mismo estado, mismo ancho y mismo tema:
//  1. «No se pierde nada» (textos-lib.js): bolsa de (Ajustes + segunda pantalla). Segunda pantalla = «Más» en app y estilo, «Datos de ejemplo» en agrupado.
//     estilo contra app con la lista vacía; agrupado contra app con PERMITIDO (cada renglón con su porqué en MEDIDAS-ajustes.md).
//  2. Nada fuera, cortado ni encimado (revisar5.js) en Ajustes (alto completo) y en la segunda pantalla.
//  3. Zonas de toque de 44 × 44 en todo lo que se toca de #view y de la hoja.
//  4. Contraste: el peor píxel de cada texto (contraste8.py: 4,5:1, o 3:1 si es grande), en Ajustes y en la segunda pantalla, alto completo.
//     Lo que no es texto: la línea fina entre filas (contraste8.py, parte «gráficos», ≥ 3:1). Se mide y se informa; NO cuenta para la salida (ver MEDIDAS: es adorno, WCAG 1.4.11 no la pide).
//  5. 0 errores de consola.
// Uso: HC_PUERTO=8127 bash ./con-servidor-p.sh node tanda2/ajustes/medir.js      FALLA=1 … → con falla.css (sale en tmp-falla/ y medir-falla.json)
//      SOLO=390 mide un ancho; TEMA=light|dark un tema
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'); const { execFileSync } = require('child_process');
const C = require('./comun'); const revisar = require(path.join(C.D, 'revisar5.js'));
const FALLA = !!process.env.FALLA, SOLO = process.env.SOLO, TEMA = process.env.TEMA;
const TMP = path.join(__dirname, FALLA ? 'tmp-falla' : 'tmp-contraste'); fs.rmSync(TMP, { recursive: true, force: true }); fs.mkdirSync(TMP, { recursive: true });
const PERMITIDO = JSON.parse(fs.readFileSync(path.join(__dirname, 'permitido.json'), 'utf8')).renglones;
// exacto: la diferencia real (bolsa contra bolsa, con cuentas) tiene que ser igual a la lista, renglón por renglón
const exacto = (a, b, th) => { const m = L => { const x = new Map(); for (const k of L) x.set(k, (x.get(k) || 0) + 1); return x; }; const A = m(a), B = m(b), dif = new Map();
  for (const k of new Set([...A.keys(), ...B.keys()])) { const d = (B.get(k) || 0) - (A.get(k) || 0); if (d) dif.set(k, d); }
  const mal = []; for (const p of PERMITIDO.filter(p => !p.tema || p.tema === th)) { const d = dif.get(p.r) || 0; if (d !== p.d) mal.push(`«${p.r}» se esperaba ${p.d > 0 ? '+' : ''}${p.d} y dio ${d > 0 ? '+' : ''}${d}`); dif.delete(p.r); }
  for (const [k, d] of dif) mal.push(`«${k}» ${d > 0 ? 'sobra' : 'falta'} ${Math.abs(d)} (no está en la lista)`); return mal; };
const toques = sel => [...document.querySelectorAll(sel + ' button, ' + sel + ' a[href], ' + sel + ' [role=button], ' + sel + ' [data-action]')].filter(el => { const r = el.getBoundingClientRect(), s = getComputedStyle(el); return r.width > 0 && r.height > 0 && s.display !== 'none' && s.visibility !== 'hidden' && !el.parentElement.closest('button'); })
  .map(el => { const r = el.getBoundingClientRect(); return { t: (el.getAttribute('data-action') || el.tagName) + ' «' + (el.innerText || '').replace(/\s+/g, ' ').trim().slice(0, 30) + '»', w: Math.round(r.width * 10) / 10, h: Math.round(r.height * 10) / 10 }; }).filter(x => x.w < 44 || x.h < 44);
// textos para contraste8.py (como prueba9.js), en la raíz dada; con la ventana del alto completo
const items = sel => { const S = document.querySelector(sel); const out = []; const col = s => (s.match(/[\d.]+/g) || []).map(Number);
  const vis = el => { const r = el.getBoundingClientRect(), s = getComputedStyle(el); return r.width > 0 && r.height > 0 && s.display !== 'none' && s.visibility !== 'hidden' && s.opacity !== '0' && !el.closest('[aria-hidden=true]:not(.chev)'); };
  const fb = S.querySelector('.full-bar'); const fbB = fb && fb.getBoundingClientRect().height ? fb.getBoundingClientRect().bottom - 14 : -1;
  for (const el of S.querySelectorAll('*')) { if (!vis(el)) continue; const s = getComputedStyle(el);
    const tn = [...el.childNodes].filter(n => n.nodeType === 3 && n.textContent.trim()); if (!tn.length) continue; const m = col(s.color); if (m.length < 3) continue;
    tn.forEach(n => { const rg = document.createRange(); rg.selectNodeContents(n); [...rg.getClientRects()].filter(r => r.width > 2 && r.height > 2 && r.bottom > 0 && r.top < innerHeight).forEach(r => { if (fb && !fb.contains(el) && r.top < fbB) return;
      out.push({ t: n.textContent.trim().slice(0, 40), c: m.slice(0, 3), a: m[3] === undefined ? 1 : m[3], fs: parseFloat(s.fontSize), fw: +s.fontWeight, x: r.left, y: r.top, w: r.width, h: r.height }); }); }); }
  return out; };
// la línea fina entre filas: un punto en la línea y 5 px arriba y abajo (lo que no es texto)
const lineas = sel => { const out = []; for (const el of document.querySelectorAll(sel + ' .door, ' + sel + ' .aj-filas>.btn, ' + sel + ' .demo-list .row-btn')) { const r = el.getBoundingClientRect(), s = getComputedStyle(el); if (!r.width || s.display === 'none') continue;
  if (parseFloat(s.borderBottomWidth) >= 1 && s.borderBottomStyle !== 'none') { const y = r.bottom - 0.5, x = r.left + 4; out.push({ que: 'línea bajo «' + (el.innerText || '').trim().split('\n')[0].slice(0, 24) + '»', pts: [{ trazo: [x, y], afuera: [x, y + 5], hueco: [x, y - 5] }] }); } } return out; };
async function contraste(pg, sel, k, alto) {
  const [w, h0] = [pg.viewportSize().width, pg.viewportSize().height]; await pg.setViewportSize({ width: w, height: Math.max(h0, Math.min(6000, alto)) }); await pg.waitForTimeout(500);
  const it = await pg.evaluate(items, sel); const gr = await pg.evaluate(lineas, sel);
  await pg.screenshot({ path: path.join(TMP, `g-${k}.png`) }); fs.writeFileSync(path.join(TMP, `g-${k}.png.json`), JSON.stringify({ w, graficos: gr }));
  const st = await pg.addStyleTag({ content: '*,*::first-line{color:transparent!important;-webkit-text-fill-color:transparent!important;text-shadow:none!important}' }); await pg.waitForTimeout(150);
  await pg.screenshot({ path: path.join(TMP, `c-${k}.png`) }); fs.writeFileSync(path.join(TMP, `c-${k}.png.json`), JSON.stringify({ w, items: it })); await st.evaluate(n => n.remove());
  await pg.setViewportSize({ width: w, height: h0 }); await pg.waitForTimeout(400);
}
(async () => {
  const br = await chromium.launch(); const fallas = [], res = {};
  const casos = [];
  for (const th of ['light', 'dark']) for (const [w, h] of C.ANCHOS) for (const st of ['normal', 'largos']) casos.push([w, h, th, st]);
  casos.push([320, 568, 'light', 'propios'], [390, 844, 'light', 'propios']);
  for (const [w, h, th, st] of casos) {
    if (SOLO && String(w) !== SOLO) continue; if (TEMA && th !== TEMA) continue;
    const nom = `${w}-${th === 'light' ? 'dia' : 'noche'}-${st}`; const bolsa = {}; const r = {};
    for (const v of C.VERSIONES) {
      const [ctx, pg] = await C.abrir(br, w, h, th, v, st);
      const k = `${v}-${nom}`; const x = {};
      const vista = await C.T.visibles(pg, '#view');
      x.revision = await pg.evaluate(revisar); x.toques = await pg.evaluate(toques, '#view');
      if (st !== 'propios') await contraste(pg, '#view', k + '-ajustes', await C.altoCompleto(pg));
      await C.segunda(pg);
      const hoja = await C.T.visibles(pg, '#sheet.open') || [];
      x.titulo2 = await pg.evaluate(() => { const h = document.querySelector('#sheet.open #sheetBody>h3'); return h ? h.textContent.trim() : null; });
      x.revision2 = await pg.evaluate(revisar); x.toques2 = await pg.evaluate(toques, '#sheet.open');
      if (st !== 'propios') await contraste(pg, '#sheet.open', k + '-segunda', await C.altoCompleto(pg, 'sheet'));
      x.errores = pg._err; bolsa[v] = vista.concat(hoja); r[v] = x; await ctx.close();
      if (v !== 'app') {
        const rv = [x.revision, x.revision2]; rv.forEach((q, i) => { const n = q.fuera.length + q.cortado.length + q.encima.length; if (n) fallas.push(`${k} ${i ? 'segunda' : 'ajustes'}: fuera/cortado/encimado ${JSON.stringify({ fuera: q.fuera, cortado: q.cortado, encima: q.encima })}`); });
        if (x.toques.length || x.toques2.length) fallas.push(`${k}: toque menor de 44 × 44 ${JSON.stringify(x.toques.concat(x.toques2))}`);
      }
      if (x.errores.length) fallas.push(`${k}: errores de consola ${JSON.stringify(x.errores)}`);
    }
    { const d = C.T.comparar(bolsa.app, bolsa.estilo, []); r.estilo.bolsa = d;
      if (d.faltan.length || d.sobran.length) fallas.push(`estilo-${nom}: no se pierde nada FALLA ${JSON.stringify({ faltan: d.faltan, sobran: d.sobran })}`); }
    { const mal = exacto(bolsa.app, bolsa.agrupado, th); r.agrupado.bolsa = { faltan: mal.filter(x => / falta |se esperaba -/.test(x)), sobran: mal.filter(x => !/ falta |se esperaba -/.test(x)) };
      if (mal.length) fallas.push(`agrupado-${nom}: no se pierde nada FALLA ${JSON.stringify(mal)}`); }
    // los permitidos tienen que aparecer de verdad (si la lista sobra, también se dice)
    r.agrupadoDiferencias = C.T.comparar(bolsa.app, bolsa.agrupado, []);
    res[nom] = r;
    console.log(nom, ['estilo', 'agrupado'].map(v => `${v}: bolsa ${r[v].bolsa.faltan.length}/${r[v].bolsa.sobran.length} rev ${[r[v].revision, r[v].revision2].map(q => q.fuera.length + q.cortado.length + q.encima.length).join('+')} toques ${r[v].toques.length + r[v].toques2.length} err ${r[v].errores.length}`).join(' · '), '· diferencias reales agrupado', r.agrupadoDiferencias.faltan.length + r.agrupadoDiferencias.sobran.length);
  }
  await br.close();
  // contraste
  const salida = execFileSync('python3', [path.join(C.D, 'contraste8.py'), TMP], { encoding: 'utf8' }); fs.writeFileSync(path.join(TMP, 'contraste8.txt'), salida);
  const cj = JSON.parse(fs.readFileSync(path.join(TMP, 'contraste8.json'), 'utf8')); const peor = {};
  for (const [k, v] of Object.entries(cj.texto)) { const ver = k.split('-')[0]; if (!v.peor) continue; if (!peor[ver] || v.peor.ratio / v.peor.minimo < peor[ver].ratio / peor[ver].minimo) peor[ver] = { ...v.peor, caso: k };
    if (ver !== 'app' && v.noPasan.length) fallas.push(`${k}: contraste ${v.noPasan.map(m => `«${m.t}» ${m.ratio}:1 (mín ${m.minimo})`).join('; ')}`); }
  const lin = {}; for (const [k, v] of Object.entries(cj.graficos)) { const ver = k.split('-')[0]; for (const g of v) if (g.ratio != null && (!lin[ver] || g.ratio < lin[ver].ratio)) lin[ver] = { ...g, caso: k }; }
  // el rojo de «Borrar todo»: peor píxel en cada captura donde está (rojo.py, la misma cuenta)
  const rojo = JSON.parse(execFileSync('python3', [path.join(__dirname, 'rojo.py'), TMP], { encoding: 'utf8' })); const rojoMin = {};
  for (const [k, v] of Object.entries(rojo)) { const ver = k.split('-')[0]; if (rojoMin[ver] == null || v < rojoMin[ver]) rojoMin[ver] = v; if (ver !== 'app' && v < 4.5) fallas.push(`${k}: «Borrar todo» ${v}:1`); }
  console.log('«Borrar todo», peor por versión:', JSON.stringify(rojoMin));
  const res2 = { fallas, peorTexto: peor, peorLinea: lin, rojo, res }; fs.mkdirSync(path.join(__dirname, 'datos'), { recursive: true });
  fs.writeFileSync(path.join(__dirname, 'datos', FALLA ? 'medir-falla.json' : 'medir.json'), JSON.stringify(res2, null, 1));
  console.log('\nPeor texto por versión:', JSON.stringify(peor)); console.log('Línea entre filas (no cuenta), la más baja por versión:', JSON.stringify(lin));
  if (fallas.length) { console.log(`\nFALLA: ${fallas.length}\n` + fallas.slice(0, 60).join('\n')); process.exit(1); }
  console.log('\nPASA: bolsas iguales (estilo sin permitidos; agrupado solo con los permitidos), 0 fuera/cortado/encimado, toques ≥ 44, contraste ≥ mínimo, 0 errores');
})();
