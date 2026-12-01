// Bienvenida v8 · CAPTURAS de antes (7.114 sin v8) y después (v8 de las pestañas + bienvenida.css/js), en los 9 anchos, de día
// y de noche, con todos los estados del recorrido (comun.js), y la COMPETENCIA (a)–(e) de lo que se ve sin bajar, a 440 y a 320.
// Uso: cd /mnt/project-files/diseno/v8-piloto/ && HC_PUERTO=8121 bash ./con-servidor-p.sh node tanda1/bienvenida/armar.js [filtro]
//   → tanda1/bienvenida/capturas/*.png y datos/armar.json. filtro: parte del nombre «<versión>-<ancho>-<tema>» (p. ej. «despues-390»)
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'); const C = require('./comun');
const OUT = path.join(C.B, 'capturas'), DAT = path.join(C.B, 'datos'); fs.mkdirSync(OUT, { recursive: true }); fs.mkdirSync(DAT, { recursive: true });
const f = process.argv[2] || '';
// competencia, como armar10.js pero sobre la pantalla entera (.app: la barra de arriba y el paso), solo lo que se ve sin bajar
const competencia = () => {
  const R = document.querySelector('.app'), H = innerHeight;
  const rgb = s => { const m = (s || '').match(/[\d.]+/g); return m ? m.map(Number) : null; };
  const sat = ([r, g, b]) => (Math.max(r, g, b) - Math.min(r, g, b)) / 255;
  const lum = ([r, g, b]) => { const f = c => { c /= 255; return c <= 0.03928 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4); }; return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b); };
  const cr = (a, b) => { const x = lum(a), y = lum(b); return (Math.max(x, y) + .05) / (Math.min(x, y) + .05); };
  const vis = el => { const r = el.getBoundingClientRect(), s = getComputedStyle(el); return r.width > 0 && r.height > 0 && r.bottom > 0 && r.top < H && s.display !== 'none' && s.visibility !== 'hidden' && s.opacity !== '0' && !el.closest('.bz-escena'); };
  const zona = [...R.querySelectorAll('*')].filter(vis);
  const own = el => [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim()) || (el.tagName === 'INPUT' && el.value);
  const textos = zona.filter(own);
  const base = rgb(getComputedStyle(document.body).backgroundColor);
  const tam = [...new Set(textos.map(el => getComputedStyle(el).fontSize))].sort((a, b) => parseFloat(b) - parseFloat(a));
  const rell = zona.filter(el => { const s = getComputedStyle(el), r = el.getBoundingClientRect(); if (r.width < 24 || r.height < 24 || el.closest('svg')) return false; const c = rgb(s.backgroundColor); const op = c && (c[3] === undefined || c[3] > 0.05); const fuerte = op && (base ? (cr(c.slice(0, 3), base.slice(0, 3)) >= 1.15 || sat(c) >= 0.08) : true); return fuerte || /gradient/.test(s.backgroundImage) && !el.matches('.app,body,main') || (el.tagName === 'IMG' && r.width >= 40); });
  const escena = !!document.querySelector('#view .bz-escena'); // la escena cuenta como UN relleno (sus capas no se cuentan una por una)
  const acento = textos.filter(el => { const s = getComputedStyle(el); return +s.fontWeight >= 600 || sat(rgb(s.color)) >= 0.15; });
  const acc = [...R.querySelectorAll('button, a[href], [role=button], input')].filter(vis).filter(el => !el.parentElement.closest('button'));
  const fsz = textos.map(el => ({ el, fs: parseFloat(getComputedStyle(el).fontSize) })).sort((a, b) => b.fs - a.fs);
  const big = fsz[0]; const sig = big && fsz.find(x => x.fs < big.fs);
  const nom = el => ((el.tagName === 'INPUT' ? el.value : el.innerText || el.textContent) || el.tagName).replace(/\s+/g, ' ').trim().slice(0, 34);
  return { a_tamanos: tam.length, tamanos: tam, b_rellenos: rell.length + (escena ? 1 : 0), rellenos: rell.map(el => (el.id || (typeof el.className === 'string' ? el.className : el.tagName)) + '').concat(escena ? ['escena'] : []),
    c_negritaOAcento: acento.length, negritas: acento.map(nom), d_acciones: acc.length, acciones: acc.map(nom),
    e_mayor: big ? big.fs : null, e_mayorTexto: big ? nom(big.el) : null, e_siguiente: sig ? sig.fs : null, e_razon: big && sig ? Math.round(big.fs / sig.fs * 100) / 100 : null,
    altoPagina: document.documentElement.scrollHeight, altoVista: innerHeight };
};
(async () => {
  const br = await chromium.launch(); const fr = path.join(DAT, 'armar.json'); let res = {}; try { res = JSON.parse(fs.readFileSync(fr, 'utf8')); } catch (e) {}
  const tareas = [];
  for (const v of ['antes', 'despues', 'despues-crema']) for (const [w, h] of C.ANCHOS) for (const th of ['light', 'dark']) {
    const clave = `${v}-${w}-${th === 'light' ? 'dia' : 'noche'}`; if (f && !clave.includes(f)) continue;
    for (const camino of (v === 'despues-crema' ? ['bienvenida'] : ['largo', 'corto'])) tareas.push(async () => {
      const [ctx, pg] = await C.nuevo(br, w, h, th, camino !== 'corto');
      await C.maqueta(pg, v === 'antes' ? 'antes' : 'despues', [], v === 'despues-crema' ? 'casa-sobre-crema' : '');
      const cb = async (paso, est) => {
        const n = `${v}-${paso}-${C.NOMBRE[paso]}-${est}-${w}-${th === 'light' ? 'dia' : 'noche'}`;
        await pg.screenshot({ path: path.join(OUT, n + '.png') });
        const m = await pg.evaluate(competencia);
        if (m.altoPagina > m.altoVista + 4) await pg.screenshot({ path: path.join(OUT, n + '-completa.png'), fullPage: true });
        m.errores = pg._err.slice(); res[n] = m;
        if (w === 440 || w === 320) console.log(n, JSON.stringify({ a: m.a_tamanos, b: m.b_rellenos, c: m.c_negritaOAcento, d: m.d_acciones, e: [m.e_mayor, m.e_siguiente, m.e_razon, m.e_mayorTexto], err: m.errores.length }));
      };
      try { if (camino === 'largo') await C.recorrer(pg, cb); else if (camino === 'corto') await C.corto(pg, cb); else await C.recorrer(pg, cb, { soloBienvenida: true }); await pg.waitForTimeout(100); await (async () => { const e = await pg.evaluate(() => 0); })(); }
      catch (e) { console.log('ERROR', clave, camino, e.message.split('\n')[0]); res[`${clave}-${camino}-ERROR`] = e.message; }
      await ctx.close();
    });
  }
  await C.enParalelo(tareas, 4);
  fs.writeFileSync(fr, JSON.stringify(res, null, 1)); await br.close(); console.log('capturas:', Object.keys(res).length);
})();
