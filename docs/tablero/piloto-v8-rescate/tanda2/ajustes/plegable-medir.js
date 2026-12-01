// Ajustes plegable · PRUEBA. Sale con 1 si algo falla. 9 anchos × día y noche × estados normal, largos y propios.
// Por caso: la forma de entrada (solo «Tus números» abierto), cada grupo solo, todos cerrados y todos abiertos:
//  · la forma de entrada es 1000 (num abierto, los otros tres cerrados); lo de un grupo cerrado no se pinta (0 elementos con caja dentro de .aj-cuerpo[hidden]);
//  · nada fuera de pantalla, cortado ni encimado (revisar5.js) en las 6 formas; zonas de toque ≥ 44 × 44 en las 6 formas (los encabezados incluidos);
//  · contraste de texto, peor píxel (contraste8.py, 4,5:1 o 3:1 si es grande), en la forma de entrada y con todo abierto, alto completo;
//  · lo que no es texto ≥ 3:1 (plegable-graf.py): las 4 flechas (entrada) y el anillo de foco con teclado en «Tus números»;
//  · «no se pierde nada» (textos-lib.js): todo abierto contra agrupado sin plegar (mismo estado; su 2.º rótulo cambiado a «Preferencias»).
//    Diferencia permitida: ninguna en textos, campos y dibujos; en toques, SOLO los 4 encabezados nuevos (`toca: button | <rótulo>`), que son el botón de abrir y cerrar.
//  · alto de la pantalla en la forma de entrada (fin de .set-scr + 24) y si cabe en la ventana;  · 0 errores de consola.
// Uso: HC_PUERTO=8127 bash ./con-servidor-p.sh node tanda2/ajustes/plegable-medir.js   SOLO=390 · TEMA=light|dark · ESTADO=normal
//      PLEG_FALLA=tanda2/ajustes/plegable-falla.css … → tmp-pleg-falla/ y datos/plegable-medir-falla.json
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'); const { execFileSync } = require('child_process');
const P = require('./plegable-comun'); const C = P.C; const revisar = require(path.join(C.D, 'revisar5.js'));
const FALLA = !!process.env.PLEG_FALLA, SOLO = process.env.SOLO, TEMA = process.env.TEMA, ESTADO = process.env.ESTADO;
const TMP = path.join(__dirname, FALLA ? 'tmp-pleg-falla' : 'tmp-pleg'); fs.rmSync(TMP, { recursive: true, force: true }); fs.mkdirSync(TMP, { recursive: true });
const ENC = ['toca: button | tus números', 'toca: button | preferencias', 'toca: button | tus datos', 'toca: button | ayuda'];
const FORMAS = { entrada: null, app: ['app'], datos: ['datos'], ayuda: ['ayuda'], ninguno: [], todos: ['num', 'app', 'datos', 'ayuda'] };
const toques = sel => [...document.querySelectorAll(sel + ' button, ' + sel + ' a[href], ' + sel + ' [role=button], ' + sel + ' [data-action]')].filter(el => { const r = el.getBoundingClientRect(), s = getComputedStyle(el); return r.width > 0 && r.height > 0 && s.display !== 'none' && s.visibility !== 'hidden' && !el.parentElement.closest('button'); })
  .map(el => { const r = el.getBoundingClientRect(); return { t: (el.getAttribute('data-action') || el.tagName) + ' «' + (el.innerText || '').replace(/\s+/g, ' ').trim().slice(0, 30) + '»', w: Math.round(r.width * 10) / 10, h: Math.round(r.height * 10) / 10 }; }).filter(x => x.w < 44 || x.h < 44);
// textos para contraste8.py (copia de la de medir.js)
const items = sel => { const S = document.querySelector(sel); const out = []; const col = s => (s.match(/[\d.]+/g) || []).map(Number);
  const vis = el => { const r = el.getBoundingClientRect(), s = getComputedStyle(el); return r.width > 0 && r.height > 0 && s.display !== 'none' && s.visibility !== 'hidden' && s.opacity !== '0' && !el.closest('[aria-hidden=true]:not(.chev)'); };
  for (const el of S.querySelectorAll('*')) { if (!vis(el)) continue; const s = getComputedStyle(el);
    const tn = [...el.childNodes].filter(n => n.nodeType === 3 && n.textContent.trim()); if (!tn.length) continue; const m = col(s.color); if (m.length < 3) continue;
    tn.forEach(n => { const rg = document.createRange(); rg.selectNodeContents(n); [...rg.getClientRects()].filter(r => r.width > 2 && r.height > 2 && r.bottom > 0 && r.top < innerHeight).forEach(r => {
      out.push({ t: n.textContent.trim().slice(0, 40), c: m.slice(0, 3), a: m[3] === undefined ? 1 : m[3], fs: parseFloat(s.fontSize), fw: +s.fontWeight, x: r.left, y: r.top, w: r.width, h: r.height }); }); }); }
  return out; };
const finScr = () => { const s = document.querySelector('#view .set-scr'); return s ? Math.round(s.getBoundingClientRect().bottom + scrollY + 24) : null; };
const fuga = () => [...document.querySelectorAll('#view .aj-cuerpo[hidden] *')].filter(e => { const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0; }).length;
async function alto(pg, cb) { const [w, h0] = [pg.viewportSize().width, pg.viewportSize().height]; const H = Math.max(h0, Math.min(6000, await pg.evaluate(() => Math.ceil(document.documentElement.scrollHeight))));
  await pg.setViewportSize({ width: w, height: H }); await pg.waitForTimeout(400); await pg.evaluate(() => scrollTo(0, 0)); await cb(w); await pg.setViewportSize({ width: w, height: h0 }); await pg.waitForTimeout(300); }
async function contraste(pg, k) { await alto(pg, async w => {
  const it = await pg.evaluate(items, '#view');
  const st = await pg.addStyleTag({ content: '*,*::first-line{color:transparent!important;-webkit-text-fill-color:transparent!important;text-shadow:none!important}' }); await pg.waitForTimeout(150);
  await pg.screenshot({ path: path.join(TMP, `c-${k}.png`) }); fs.writeFileSync(path.join(TMP, `c-${k}.png.json`), JSON.stringify({ w, items: it })); await st.evaluate(n => n.remove()); }); }
// flechas: con y sin la flecha; anillo: «Tus números» con foco de teclado y sin foco
async function graficos(pg, k) { await alto(pg, async w => {
  const cajas = await pg.evaluate(() => [...document.querySelectorAll('#view .aj-cab')].map(b => { const r = b.getBoundingClientRect(); return { que: 'flecha de «' + b.textContent + '» ' + (b.getAttribute('aria-expanded') === 'true' ? 'abierto' : 'cerrado'), x: r.right - 32, y: r.top + 8, w: 32, h: r.height - 16 }; }));
  await pg.screenshot({ path: path.join(TMP, `a-${k}-flechas.png`) }); fs.writeFileSync(path.join(TMP, `a-${k}-flechas.png.json`), JSON.stringify({ w, cajas }));
  const st = await pg.addStyleTag({ content: '#view .aj-cab::after{visibility:hidden!important}' }); await pg.waitForTimeout(150);
  await pg.screenshot({ path: path.join(TMP, `b-${k}-flechas.png`) }); await st.evaluate(n => n.remove());
  await pg.evaluate(() => document.activeElement && document.activeElement.blur()); await pg.waitForTimeout(100);
  await pg.screenshot({ path: path.join(TMP, `b-${k}-anillo.png`) });
  await pg.focus('#view [data-action=set-close]'); await pg.keyboard.press('Tab'); await pg.waitForTimeout(150);
  const f = await pg.evaluate(() => { const a = document.activeElement; const r = a.getBoundingClientRect(); return { id: a.id, x: r.left - 8, y: r.top - 8, w: r.width + 16, h: r.height + 16 }; });
  await pg.evaluate(() => scrollTo(0, 0)); await pg.screenshot({ path: path.join(TMP, `a-${k}-anillo.png`) });
  fs.writeFileSync(path.join(TMP, `a-${k}-anillo.png.json`), JSON.stringify({ w, cajas: [{ que: 'anillo de foco en ' + f.id, x: f.x, y: f.y, w: f.w, h: f.h }] }));
  await pg.evaluate(() => document.activeElement && document.activeElement.blur()); }); }
(async () => {
  const br = await chromium.launch(); const fallas = [], res = {}, altos = {};
  for (const th of ['light', 'dark']) for (const [w, h] of C.ANCHOS) for (const st of ['normal', 'largos', 'propios']) {
    if (SOLO && String(w) !== SOLO) continue; if (TEMA && th !== TEMA) continue; if (ESTADO && st !== ESTADO) continue;
    const nom = `${w}-${th === 'light' ? 'dia' : 'noche'}-${st}`; const r = { formas: {} };
    { const [ctx, pg] = await P.abrir(br, w, h, th, 'agrupado', st); r.ref = await C.T.visibles(pg, '#view'); if (pg._err.length) fallas.push(`agrupado-${nom}: errores ${JSON.stringify(pg._err)}`); await ctx.close(); }
    const [ctx, pg] = await P.abrir(br, w, h, th, 'plegable', st);
    for (const [fn, lista] of Object.entries(FORMAS)) {
      if (lista) await P.ponerForma(pg, lista);
      const x = { forma: await P.forma(pg), fuga: await pg.evaluate(fuga), rev: await pg.evaluate(revisar), toques: await pg.evaluate(toques, '#view') };
      const k = `${nom}-${fn}`; const n = x.rev.fuera.length + x.rev.cortado.length + x.rev.encima.length;
      if (fn === 'entrada') { x.fin = await pg.evaluate(finScr); altos[nom] = { fin: x.fin, ventana: h, cabe: x.fin <= h }; if (x.forma !== '1000') fallas.push(`${k}: la forma de entrada es ${x.forma}, se esperaba 1000`); await contraste(pg, k); await graficos(pg, k); }
      if (fn === 'todos') { const b = await C.T.visibles(pg, '#view'); const d = C.T.comparar(r.ref, b, ENC); x.bolsa = d; const enc = ENC.filter(e => !b.includes(e));
        if (d.faltan.length || d.sobran.length) fallas.push(`${k}: no se pierde nada FALLA ${JSON.stringify(d)}`); if (enc.length) fallas.push(`${k}: faltan encabezados ${JSON.stringify(enc)}`);
        if (x.forma !== '1111') fallas.push(`${k}: no se pudo abrir todo (${x.forma})`); await contraste(pg, k); }
      if (x.fuga) fallas.push(`${k}: ${x.fuga} elementos de un grupo cerrado se pintan`);
      if (n) fallas.push(`${k}: fuera/cortado/encimado ${JSON.stringify({ fuera: x.rev.fuera, cortado: x.rev.cortado, encima: x.rev.encima })}`);
      if (x.toques.length) fallas.push(`${k}: toque menor de 44 × 44 ${JSON.stringify(x.toques)}`);
      delete x.rev.fit; r.formas[fn] = x; }
    r.errores = pg._err; if (pg._err.length) fallas.push(`plegable-${nom}: errores de consola ${JSON.stringify(pg._err)}`); await ctx.close(); delete r.ref;
    res[nom] = r; console.log(nom, 'alto entrada', altos[nom].fin, altos[nom].cabe ? 'cabe' : 'desliza', '·', Object.entries(r.formas).map(([f, x]) => `${f} ${x.forma} rev ${x.rev.fuera.length + x.rev.cortado.length + x.rev.encima.length} toq ${x.toques.length} fuga ${x.fuga}`).join(' · '), '· bolsa', JSON.stringify(r.formas.todos.bolsa && [r.formas.todos.bolsa.faltan.length, r.formas.todos.bolsa.sobran.length]));
  }
  await br.close();
  const salida = execFileSync('python3', [path.join(C.D, 'contraste8.py'), TMP], { encoding: 'utf8' }); fs.writeFileSync(path.join(TMP, 'contraste8.txt'), salida);
  const cj = JSON.parse(fs.readFileSync(path.join(TMP, 'contraste8.json'), 'utf8')); let peor = null;
  for (const [k, v] of Object.entries(cj.texto)) { if (v.peor && (!peor || v.peor.ratio / v.peor.minimo < peor.ratio / peor.minimo)) peor = { ...v.peor, caso: k };
    if (v.noPasan.length) fallas.push(`${k}: contraste ${v.noPasan.map(m => `«${m.t}» ${m.ratio}:1 (mín ${m.minimo})`).join('; ')}`); }
  const gj = JSON.parse(execFileSync('python3', [path.join(__dirname, 'plegable-graf.py'), TMP], { encoding: 'utf8', maxBuffer: 1 << 26 })); const peorG = {};
  for (const [k, v] of Object.entries(gj)) for (const g of v) { const tipo = g.que.startsWith('anillo') ? 'anillo' : 'flecha'; if (!peorG[tipo] || (g.ratio || 0) < (peorG[tipo].ratio || 0)) peorG[tipo] = { ...g, caso: k };
    if (!g.pasa) fallas.push(`${k}: no es texto «${g.que}» ${g.ratio || 0}:1 (${g.a3 || 0} de ${g.pixeles} píxeles a 3:1; mín 3)`); }
  fs.mkdirSync(path.join(__dirname, 'datos'), { recursive: true });
  fs.writeFileSync(path.join(__dirname, 'datos', FALLA ? 'plegable-medir-falla.json' : 'plegable-medir.json'), JSON.stringify({ fallas, altos, peorTexto: peor, peorNoTexto: peorG, graficos: gj, res }, null, 1));
  console.log('\nAlto en la forma de entrada (fin de .set-scr + 24) por caso:', JSON.stringify(altos));
  console.log('Peor texto:', JSON.stringify(peor)); console.log('Peor lo que no es texto:', JSON.stringify(peorG));
  console.log(`Casos: ${Object.keys(res).length}`);
  if (fallas.length) { console.log(`\nFALLA: ${fallas.length}\n` + fallas.slice(0, 80).join('\n')); process.exit(1); }
  console.log('\nPASA: forma de entrada 1000, 0 fugas, 0 fuera/cortado/encimado en 6 formas, toques ≥ 44, texto ≥ mínimo, flechas y anillo ≥ 3:1, todo abierto = agrupado + 4 encabezados, 0 errores');
})();
