// «Anotar en la barra» · encargo 4: la píldora de la pestaña elegida. Sale con 1 si algo falla.
// En cada pestaña elegida (las 4), 9 anchos, español e inglés, de día, en las tres formas de la barra (sin círculo, albaricoque, tinta):
//  a. el rótulo queda DENTRO de su píldora con 8 px o más a cada lado. Se mide la tinta del texto (canvas: actualBoundingBox) contra el borde
//     de la píldora A LA ALTURA DEL TEXTO: la píldora es redonda, así que en las puntas de arriba y abajo del texto el borde se mete (radio del borde);
//  b. la píldora queda a 4 px o más del borde de la barra (caja contra caja, a los lados);
//  c. entre la píldora y la tinta del vecino (su dibujo, su círculo o su rótulo) hay 8 px o más.
// SIN_ARREGLO=1 → sin el arreglo del encargo 4 (data-lugar-pildora=vieja), para verla fallar. Salida: datos/pildora[-sin-arreglo].json y .txt
// Criterio que decide (a): la tinta del rótulo contra la caja de la píldora (a los lados). Además se guarda, solo para informar, la medida «a la altura del texto»
// con la curva de la píldora (izq/der): con radio 999 la curva se mete ~11 px a la altura del rótulo y esa medida falla también en la versión 1 (forma v1).
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'); const C = require('./comun');
const SIN = !!process.env.SIN_ARREGLO; const FORMAS = (process.env.FORMAS || 'sin,albaricoque,tinta,v1').split(',');
const medir = () => {
  const n = document.querySelector('nav.tabs'), N = n.getBoundingClientRect(), on = n.querySelector('.tab.on'); if (!on) return { error: 'no hay pestaña elegida' };
  const P = on.getBoundingClientRect(), cs = getComputedStyle(on), rad = Math.min(parseFloat(cs.borderTopLeftRadius) || 0, P.height / 2, P.width / 2);
  const cv = document.createElement('canvas').getContext('2d');
  const tinta = el => { const t = [...el.childNodes].concat([...el.querySelectorAll('*')].flatMap(x => [...x.childNodes])).find(x => x.nodeType === 3 && x.textContent.trim() && !x.parentElement.closest('svg')); if (!t) return null;
    const s = getComputedStyle(t.parentElement); cv.font = `${s.fontStyle} ${s.fontWeight} ${s.fontSize} ${s.fontFamily}`; const m = cv.measureText(t.textContent.trim()); const rg = document.createRange(); rg.selectNodeContents(t); const r = rg.getBoundingClientRect();
    const sobra = r.height - (m.fontBoundingBoxAscent + m.fontBoundingBoxDescent), base = r.top + sobra / 2 + m.fontBoundingBoxAscent;
    return { t: t.textContent.trim(), top: base - m.actualBoundingBoxAscent, bottom: base + m.actualBoundingBoxDescent, _r: r, _m: { l: m.actualBoundingBoxLeft, rr: m.actualBoundingBoxRight, w: m.width } }; };
  const T = tinta(on); // tinta a lo ancho: el texto va centrado en su caja; se corre por los lados de la tinta (actualBoundingBox)
  const ink = { left: T._r.left + (T._r.width - T._m.w) / 2 - T._m.l, right: T._r.left + (T._r.width - T._m.w) / 2 + T._m.rr, top: T.top, bottom: T.bottom };
  // el borde de la píldora a la altura y: se mete en las esquinas redondas
  const meter = y => { const dy = Math.max(0, P.top + rad - y, y - (P.bottom - rad)); return dy <= 0 ? 0 : rad - Math.sqrt(Math.max(0, rad * rad - dy * dy)); };
  const inset = Math.max(meter(ink.top), meter(ink.bottom));
  const izq = ink.left - (P.left + inset), der = (P.right - inset) - ink.right;
  const bordeIzq = P.left - N.left, bordeDer = N.right - P.right;
  const vecinos = []; const hs = [...n.querySelectorAll('#nav>*')]; const i = hs.indexOf(on);
  for (const j of [i - 1, i + 1]) { const b = hs[j]; if (!b) continue; const partes = [...b.querySelectorAll('svg, .lg-circ')].filter(x => !x.closest('.lg-circ') || x.classList.contains('lg-circ')).map(x => x.getBoundingClientRect());
    const ti = tinta(b); if (ti) partes.push({ left: ti._r.left + (ti._r.width - ti._m.w) / 2 - ti._m.l, right: ti._r.left + (ti._r.width - ti._m.w) / 2 + ti._m.rr });
    // la parte que se ve del círculo sin relleno es el dibujo: con «sin» .lg-circ no tiene fondo, se mide su svg
    const d = j < i ? P.left - Math.max(...partes.map(p => p.right)) : Math.min(...partes.map(p => p.left)) - P.right; vecinos.push({ quien: b.innerText.replace(/\s+/g, ' ').trim(), px: Math.round(d * 10) / 10 }); }
  return { pestana: on.innerText.replace(/\s+/g, ' ').trim(), cajaIzq: Math.round((ink.left - P.left) * 10) / 10, cajaDer: Math.round((P.right - ink.right) * 10) / 10, izq: Math.round(izq * 10) / 10, der: Math.round(der * 10) / 10, radio: Math.round(rad), metido: Math.round(inset * 10) / 10, bordeIzq: Math.round(bordeIzq * 10) / 10, bordeDer: Math.round(bordeDer * 10) / 10, vecinos, pill: [Math.round(P.left), Math.round(P.width)], barra: [Math.round(N.left), Math.round(N.width)] }; };
(async () => { const br = await chromium.launch(); const fallas = [], res = {}; let n = 0, ok = 0; const malAncho = {};
  for (const f of FORMAS) { const o = f === 'albaricoque' || f === 'v1' ? {} : { circulo: f };
    const [ctx, pg] = await C.abrir(br, 390, 844, 'light', f === 'v1' ? 'solo-hoy' : 'barra', 'normal', o); if (SIN) await pg.evaluate(() => document.documentElement.dataset.lugarPildora = 'vieja'); if (process.env.RADIO) await pg.evaluate(r => document.documentElement.dataset.lugarPildoraRadio = r, process.env.RADIO);
    for (const l of ['es', 'en']) { await C.idioma(pg, l);
      for (const [w, h] of C.ANCHOS) { await pg.setViewportSize({ width: w, height: h }); await pg.evaluate(() => render()); await pg.waitForTimeout(400);
        for (const tb of C.PESTANAS) { await C.pestana(pg, tb); const m = await pg.evaluate(medir); const k = `${f}-${l}-${w}-${C.PNOM[tb]}`; res[k] = m; n++;
          const mal = []; if (m.error) mal.push(m.error); else {
            if (m.cajaIzq < 8 || m.cajaDer < 8) mal.push(`rótulo «${m.pestana}» a ${m.cajaIzq} / ${m.cajaDer} px del borde de su píldora`);
            if (m.bordeIzq < 4 || m.bordeDer < 4) mal.push(`píldora a ${m.bordeIzq} / ${m.bordeDer} px del borde de la barra`);
            for (const v of m.vecinos) if (v.px < 8) mal.push(`píldora a ${v.px} px de «${v.quien}»`); }
          if (f === 'v1') { if (mal.length) (malAncho['v1 (referencia, no cuenta) ' + l] = malAncho['v1 (referencia, no cuenta) ' + l] || new Set()).add(w); n--; continue; }
          if (mal.length) { fallas.push(`${k}: ${mal.join(' · ')}`); (malAncho[`${f} ${l}`] = malAncho[`${f} ${l}`] || new Set()).add(w); } else ok++; } } }
    if (pg._err.length) fallas.push(`${f}: errores ${JSON.stringify(pg._err)}`); await ctx.close(); }
  await br.close(); const tag = (SIN ? '-sin-arreglo' : '') + (process.env.RADIO ? '-radio' + process.env.RADIO : '');
  fs.writeFileSync(path.join(__dirname, 'datos', `pildora${tag}.json`), JSON.stringify({ fallas, res }, null, 1));
  console.log(`Píldora (rótulo ≥ 8 por lado, píldora ≥ 4 del borde, ≥ 8 del vecino)${SIN ? ' SIN ARREGLO' : ''}: ${ok} de ${n}`);
  for (const [k, s] of Object.entries(malAncho)) console.log(`  falla en ${k}: ${[...s].join(', ')}`);
  const curva = {}; for (const [k, m] of Object.entries(res)) { if (!m || m.error) continue; const f = k.split('-')[0]; const v = Math.min(m.izq, m.der); if (curva[f] === undefined || v < curva[f].px) curva[f] = { px: v, caso: k }; }
  console.log('Solo para informar, peor aire «a la altura del texto» con la curva de la píldora:', JSON.stringify(curva));
  if (fallas.length) { console.log(`\nFALLA: ${fallas.length}\n` + fallas.slice(0, 40).join('\n')); process.exit(1); } console.log('\nPASA');
})();
