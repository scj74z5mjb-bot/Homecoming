// «Anotar en la barra» · encargo 3: variante sin círculo (data-lugar-circulo=sin). Sale con 1 si algo falla.
//  1. Alto de la barra a 320, 390 y 440 (contra los 63 px de la barra de la 7.114, medidos en la versión 1).
//  2. Espacio en la barra (espacio-lib, 8 px) y toques ≥ 44 en la barra: 320, 390 y 440, día y noche, 4 pestañas, español; y 320 y 440 en inglés.
//     Además: el botón nunca queda elegido (sin .on ni aria-current) y el rótulo en un renglón.
//  3. Contraste (contraste8.py, peor píxel), Hoy, 9 anchos, día y noche, español: el dibujo contra la barra (≥ 3:1) y los rótulos de la barra (≥ 4,5:1).
//  4. Capturas: barra-sin-circulo-<pestaña>-<440|320>-<dia|noche>.png y barra-sin-circulo-hoy-fila-440-<dia|noche>.png (alto completo).
// Uso: HC_PUERTO=8130 bash ./con-servidor-p.sh node tanda3/anotar-lugar/sincirculo.js     FALLA=1 → dibujo y rótulo en #DDD6C8 y sin espacio entre ellos (sin capturas)
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'); const { execFileSync } = require('child_process');
const C = require('./comun'); const { pegados } = require(path.join(C.D, 'espacio-lib'));
const FALLA = !!process.env.FALLA; const TMP = path.join(process.env.HC_SCRATCH, 'anotar-lugar-tmp', FALLA ? 'sin-falla' : 'sin'); fs.rmSync(TMP, { recursive: true, force: true }); fs.mkdirSync(TMP, { recursive: true });
const O = path.join(__dirname, 'capturas'); const TN = th => th === 'light' ? 'dia' : 'noche';
const OPC = { circulo: 'sin', fallaJs: FALLA ? "document.head.insertAdjacentHTML('beforeend','<style>html[data-lugar] nav.tabs .tab.lg-anotar{color:#DDD6C8!important;gap:0!important}</style>')" : '' };
const puntos = () => { const s = document.querySelector('nav .lg-circ svg').getBoundingClientRect(); const k = s.width / 24, P = (x, y) => [s.left + x * k, s.top + y * k];
  return [{ que: 'dibujo', pts: [[12, 3.5], [12, 20.5], [3.5, 12], [20.5, 12], [12, 12]].map(([x, y]) => ({ trazo: P(x, y), afuera: P(12, -5), hueco: P(-5, 12) })) }]; };
const items = () => { const out = []; for (const el of document.querySelectorAll('nav.tabs #nav>* , nav.tabs #nav>* *')) { const s = getComputedStyle(el); const m = (s.color.match(/[\d.]+/g) || []).map(Number);
  for (const n of el.childNodes) { if (n.nodeType !== 3 || !n.textContent.trim() || el.closest('svg')) continue; const rg = document.createRange(); rg.selectNodeContents(n); for (const r of rg.getClientRects()) if (r.width > 2) out.push({ t: n.textContent.trim(), c: m.slice(0, 3), a: m[3] === undefined ? 1 : m[3], fs: parseFloat(s.fontSize), fw: +s.fontWeight, x: r.left, y: r.top, w: r.width, h: r.height }); } } return out; };
const barra = () => { const n = document.querySelector('nav.tabs'), b = n.querySelector('[data-lg-anotar]'); const rs = [...b.querySelectorAll('.lg-dl')].map(x => { const rg = document.createRange(); rg.selectNodeContents(x); return new Set([...rg.getClientRects()].map(q => Math.round(q.top))).size; });
  const t44 = [...n.querySelectorAll('#nav>*')].map(el => { const r = el.getBoundingClientRect(); return { t: el.innerText.replace(/\s+/g, ' ').trim(), w: Math.round(r.width * 10) / 10, h: Math.round(r.height * 10) / 10 }; }).filter(x => x.w < 44 || x.h < 44);
  const base = [...n.querySelectorAll('#nav>*')].map(el => { const t = [...el.querySelectorAll('*')].concat([el]).flatMap(x => [...x.childNodes]).find(x => x.nodeType === 3 && x.textContent.trim() && !x.parentElement.closest('svg')); const rg = document.createRange(); rg.selectNodeContents(t); return Math.round(rg.getBoundingClientRect().bottom * 10) / 10; });
  return { alto: Math.round(n.getBoundingClientRect().height), elegido: b.classList.contains('on') || b.hasAttribute('aria-current'), renglones: Math.max(...rs), t44, lineaBase: [...new Set(base)] }; };
(async () => { const br = await chromium.launch(); const fallas = [], res = {}; let nCap = 0, nB = 0, nBok = 0;
  const alto1 = {}; { const [ctx, pg] = await C.abrir(br, 390, 844, 'light', 'solo-hoy', 'normal'); for (const [w, h] of [[320, 568], [390, 844], [440, 956]]) { await pg.setViewportSize({ width: w, height: h }); await pg.evaluate(() => render()); await pg.waitForTimeout(500); alto1[w] = await pg.evaluate(() => Math.round(document.querySelector('nav.tabs').getBoundingClientRect().height)); } await ctx.close(); }
  for (const th of ['light', 'dark']) { const [ctx, pg] = await C.abrir(br, 390, 844, th, 'barra', 'normal', OPC);
    for (const l of ['es', 'en']) { await C.idioma(pg, l);
      for (const [w, h] of C.ANCHOS) { const medirB = l === 'es' ? [320, 390, 440].includes(w) : [320, 440].includes(w); const conC = l === 'es';
        if (!medirB && !conC) continue; await pg.setViewportSize({ width: w, height: h }); await pg.evaluate(() => render()); await pg.waitForTimeout(500);
        for (const tb of C.PESTANAS) { if (!medirB && tb !== 'today') continue; await C.pestana(pg, tb); const k = `${l}-${TN(th)}-${w}-${C.PNOM[tb]}`;
          if (medirB) { const e = (await pg.evaluate(pegados, { raiz: 'nav.tabs', min: 8 })).pares; const b = await pg.evaluate(barra); res[k] = { ...b, espacio: e.map(p => `${p.a} | ${p.b} ${p.px} px ${p.clase}`) }; nB++; const f0 = fallas.length;
            if (e.length) fallas.push(`${k}: espacio ${JSON.stringify(res[k].espacio)}`); if (b.t44.length) fallas.push(`${k}: toque < 44 ${JSON.stringify(b.t44)}`); if (b.elegido) fallas.push(`${k}: «Anotar» quedó elegido`); if (b.renglones > 1) fallas.push(`${k}: el rótulo en ${b.renglones} renglones`); if (b.lineaBase.length > 1) fallas.push(`${k}: rótulos en distinta línea de base ${JSON.stringify(b.lineaBase)}`);
            if (fallas.length === f0) nBok++; }
          if (conC && tb === 'today') { const kk = `${TN(th)}-${w}`; const g = await pg.evaluate(puntos); await pg.screenshot({ path: path.join(TMP, `g-${kk}.png`) }); fs.writeFileSync(path.join(TMP, `g-${kk}.png.json`), JSON.stringify({ w, graficos: g }));
            const it = await pg.evaluate(items); const st = await pg.addStyleTag({ content: '*{color:transparent!important;-webkit-text-fill-color:transparent!important;text-shadow:none!important}' }); await pg.waitForTimeout(120);
            await pg.screenshot({ path: path.join(TMP, `c-${kk}.png`) }); fs.writeFileSync(path.join(TMP, `c-${kk}.png.json`), JSON.stringify({ w, items: it })); await st.evaluate(n => n.remove()); } } } }
    if (!FALLA) { // encargo 4: las 4 pestañas a 320, 360 y 440 de día; Hoy de noche a 320 y 440; Hoy a 320 de día en inglés
      await C.idioma(pg, 'es');
      for (const [w, h] of [[320, 568], [360, 780], [440, 956]]) { await pg.setViewportSize({ width: w, height: h }); await pg.evaluate(() => render()); await pg.waitForTimeout(500);
        for (const tb of (th === 'light' ? C.PESTANAS : (w === 360 ? [] : ['today']))) { await C.pestana(pg, tb); await entera(pg, `barra-sin-circulo-${C.PNOM[tb]}-${w}-${TN(th)}.png`); nCap++; } }
      if (th === 'light') { await pg.setViewportSize({ width: 320, height: 568 }); await C.idioma(pg, 'en'); await C.pestana(pg, 'today'); await entera(pg, 'barra-sin-circulo-hoy-320-dia-en.png'); nCap++; await C.idioma(pg, 'es'); } }
    if (pg._err.length) fallas.push(`${TN(th)}: errores de consola ${JSON.stringify(pg._err)}`); await ctx.close(); }
  await br.close();
  execFileSync('python3', [path.join(C.D, 'contraste8.py'), TMP], { encoding: 'utf8' }); const cj = JSON.parse(fs.readFileSync(path.join(TMP, 'contraste8.json'), 'utf8'));
  let gN = 0, gOk = 0, tN = 0, tOk = 0; const peor = {};
  for (const [k, g] of Object.entries(cj.graficos)) for (const x of g) { if (x.ratio == null) continue; gN++; const z = 'dibujo de ' + (k.startsWith('dia') ? 'día' : 'noche'); if (!peor[z] || x.ratio < peor[z].ratio) peor[z] = { ratio: x.ratio, color: x.color, fondo: x.fondo, caso: k }; if (x.pasa) gOk++; else fallas.push(`${k}: dibujo ${x.ratio}:1 (mín 3) ${x.color} sobre ${x.fondo}`); }
  for (const [k, v] of Object.entries(cj.texto)) { if (!v.peor) continue; tN++; const z = 'rótulo de ' + (k.startsWith('dia') ? 'día' : 'noche'); if (!peor[z] || v.peor.ratio < peor[z].ratio) peor[z] = { ...v.peor, caso: k }; if (v.noPasan.length) fallas.push(`${k}: rótulo ${v.noPasan.map(m => `«${m.t}» ${m.ratio}:1`).join('; ')}`); else tOk++; }
  const altos = Object.fromEntries([320, 390, 440].map(w => [w, { antes: alto1[w], sin: (res[`es-dia-${w}-hoy`] || {}).alto }]));
  console.log('Alto de la barra (7.114 → sin círculo):', JSON.stringify(altos));
  console.log(`Barra (espacio ≥ 8, toques ≥ 44, nunca elegido, un renglón, misma línea de base): ${nBok} de ${nB}`);
  console.log(`Contraste del dibujo ≥ 3:1: ${gOk} de ${gN} · rótulos ≥ 4,5:1: ${tOk} de ${tN} · peor ${JSON.stringify(peor)} · capturas ${nCap}`);
  fs.writeFileSync(path.join(__dirname, 'datos', FALLA ? 'sincirculo-falla.json' : 'sincirculo.json'), JSON.stringify({ fallas, altos, peor, res }, null, 1));
  if (fallas.length) { console.log(`\nFALLA: ${fallas.length}\n` + fallas.slice(0, 20).join('\n')); process.exit(1); } console.log('\nPASA');
})();
async function entera(pg, archivo) { const vp = pg.viewportSize(); const H = await pg.evaluate(() => document.documentElement.scrollHeight);
  if (H > vp.height) { await pg.setViewportSize({ width: vp.width, height: Math.min(H, 8000) }); await pg.evaluate(() => dispatchEvent(new Event('resize'))); await pg.waitForTimeout(500); }
  await pg.screenshot({ path: path.join(O, archivo) }); await pg.setViewportSize(vp); await pg.waitForTimeout(300); }
