// Ajustes agrupado · capturas y competencia. Uso: HC_PUERTO=8127 bash ./con-servidor-p.sh node tanda2/ajustes/armar.js [filtro]
// Por cada versión (app, estilo, agrupado), ancho (9), tema (día, noche) y estado:
//   capturas/<versión>-<ancho>-<dia|noche>-<estado>-ajustes.png   Ajustes, pantalla ENTERA (la ventana se agranda al alto del contenido)
//   capturas/<versión>-<ancho>-<dia|noche>-<estado>-segunda.png   «Más» (app, estilo) o «Datos de ejemplo» (agrupado), alto completo
// Estados: normal (ejemplo «base») y largos (nombre de 30 letras sin espacio, ₡1,116,220,000 en «Lo que te llega al mes») en los 9 anchos y los dos temas;
//          propios (sin datos de ejemplo cargados) a 390 y 320 de día: solo cambia la pantalla de los ejemplos (otro párrafo y sin ✓).
// Competencia (a) tamaños, (b) rellenos, (c) negrita o acento, (d) acciones, (e) dato principal ÷ texto que le sigue, sobre la pantalla entera, en datos/armar.json.
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'); const C = require('./comun'); const revisar = require(path.join(C.D, 'revisar5.js'));
const f = process.argv[2] || ''; const OUT = path.join(__dirname, 'capturas'); fs.mkdirSync(OUT, { recursive: true }); fs.mkdirSync(path.join(__dirname, 'datos'), { recursive: true });
// la competencia de armar10.js, sobre una raíz (#view o la hoja), sin exigir que esté dentro de la ventana
const competencia = sel => {
  const R = document.querySelector(sel);
  const rgb = s => { const m = (s || '').match(/[\d.]+/g); return m ? m.map(Number) : null; };
  const sat = ([r, g, b]) => (Math.max(r, g, b) - Math.min(r, g, b)) / 255;
  const lum = ([r, g, b]) => { const f = c => { c /= 255; return c <= 0.03928 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4); }; return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b); };
  const cr = (a, b) => { const x = lum(a), y = lum(b); return (Math.max(x, y) + .05) / (Math.min(x, y) + .05); };
  const vis = el => { const r = el.getBoundingClientRect(), s = getComputedStyle(el); return r.width > 0 && r.height > 0 && s.display !== 'none' && s.visibility !== 'hidden' && s.opacity !== '0'; };
  const zona = [...R.querySelectorAll('*')].filter(vis);
  const own = el => [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim());
  const textos = zona.filter(own);
  let fondo = rgb(getComputedStyle(sel === '#view' ? document.body : R).backgroundColor);
  const tam = [...new Set(textos.map(el => getComputedStyle(el).fontSize))].sort((a, b) => parseFloat(b) - parseFloat(a));
  const rell = zona.filter(el => { const s = getComputedStyle(el), r = el.getBoundingClientRect(); if (r.width < 24 || r.height < 24 || el.closest('svg')) return false; const c = rgb(s.backgroundColor); const op = c && (c[3] === undefined || c[3] > 0.05); const fuerte = op && (fondo ? (cr(c.slice(0, 3), fondo.slice(0, 3)) >= 1.15 || sat(c) >= 0.08) : true); return fuerte || /gradient/.test(s.backgroundImage) || (el.tagName === 'IMG' && r.width >= 40); });
  const acento = textos.filter(el => { const s = getComputedStyle(el); return +s.fontWeight >= 600 || sat(rgb(s.color)) >= 0.15; });
  const acc = [...R.querySelectorAll('button, a, [role=button]')].filter(vis).filter(el => !el.parentElement.closest('button'));
  const fsz = textos.map(el => ({ el, fs: parseFloat(getComputedStyle(el).fontSize) })).sort((a, b) => b.fs - a.fs);
  const big = fsz[0]; const sig = fsz.find(x => x.fs < big.fs);
  const nom = el => (el.innerText || el.textContent || el.tagName).replace(/\s+/g, ' ').trim().slice(0, 34);
  return { a: tam.length, tamanos: tam, b: rell.length, rellenos: rell.map(el => (el.id || (typeof el.className === 'string' ? el.className : el.tagName)) + ''), c: acento.length, d: acc.length, acciones: acc.map(nom),
    e: big && sig ? Math.round(big.fs / sig.fs * 100) / 100 : null, eTexto: big ? `${big.fs} «${nom(big.el)}» ÷ ${sig ? sig.fs + ' «' + nom(sig.el) + '»' : '—'}` : null };
};
(async () => {
  const br = await chromium.launch(); const fr = path.join(__dirname, 'datos', 'armar.json'); let res = {}; try { res = JSON.parse(fs.readFileSync(fr, 'utf8')); } catch (e) {}
  const casos = [];
  for (const st of ['normal', 'largos']) for (const th of ['light', 'dark']) for (const [w, h] of C.ANCHOS) casos.push([w, h, th, st]);
  casos.push([390, 844, 'light', 'propios'], [320, 568, 'light', 'propios']);
  for (const [w, h, th, st] of casos) for (const v of C.VERSIONES) {
    const n = `${v}-${w}-${th === 'light' ? 'dia' : 'noche'}-${st}`; if (f && !n.includes(f)) continue;
    const [ctx, pg] = await C.abrir(br, w, h, th, v, st); const m = {};
    const alto = await C.altoCompleto(pg); m.alto = alto; await pg.setViewportSize({ width: w, height: Math.max(h, alto) }); await pg.waitForTimeout(600);
    m.ajustes = await pg.evaluate(competencia, '#view'); m.revision = await pg.evaluate(revisar);
    await pg.screenshot({ path: path.join(OUT, n + '-ajustes.png') }); await pg.setViewportSize({ width: w, height: h }); await pg.waitForTimeout(400);
    await C.segunda(pg); const a2 = await C.altoCompleto(pg, 'sheet'); m.alto2 = a2;
    await pg.setViewportSize({ width: w, height: Math.max(h, a2) }); await pg.waitForTimeout(700);
    m.segunda = await pg.evaluate(competencia, '#sheet.open'); m.revision2 = await pg.evaluate(revisar);
    m.titulo2 = await pg.evaluate(() => (document.querySelector('#sheet.open #sheetBody>h3') || {}).textContent || null);
    m.parrafo2 = await pg.evaluate(() => (document.querySelector('#sheet.open #sheetBody>p.hint') || {}).textContent || null);
    await pg.screenshot({ path: path.join(OUT, n + '-segunda.png') }); m.errores = pg._err;
    res[n] = m; console.log(n, JSON.stringify({ alto: [alto, a2], a: [m.ajustes.a, m.segunda.a], b: [m.ajustes.b, m.segunda.b], c: [m.ajustes.c, m.segunda.c], d: [m.ajustes.d, m.segunda.d], e: [m.ajustes.e, m.segunda.e], rev: [m.revision, m.revision2].map(q => q.fuera.length + q.cortado.length + q.encima.length), err: m.errores.length }));
    await ctx.close();
  }
  fs.writeFileSync(fr, JSON.stringify(res, null, 1)); await br.close();
})();
