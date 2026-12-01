// Tanda 1 · «Armá tu plan» · capturas de ANTES (7.114 sola) y DESPUÉS (base v8 + arma-tu-plan.css/.js) de cada estado (comun.js),
// en los 9 anchos, de día y de noche, de página entera (la hoja «¿Cuál me conviene?»: la ventana). Y la competencia (a)–(e), antes y después,
// en todos los anchos (en MEDIDAS se citan 440 y 320). Modelo: armar10.js.
// Uso: HC_PUERTO=8122 bash ./con-servidor-p.sh node tanda1/arma-tu-plan/armar.js   (SOLO=320,440 · TEMAS=light · VERS=antes · ESTADOS=p5)
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const C = require('./comun');
const SOLO = process.env.SOLO ? process.env.SOLO.split(',').map(Number) : null, TEMAS = (process.env.TEMAS || 'light,dark').split(','), VERS = (process.env.VERS || 'antes,v8').split(','), FE = process.env.ESTADOS ? process.env.ESTADOS.split(',') : null;
const OUT = path.join(C.YO, 'capturas'); fs.mkdirSync(OUT, { recursive: true }); fs.mkdirSync(path.join(C.YO, 'datos'), { recursive: true });
// competencia en la zona entera del estado (el paso completo, no solo lo que se ve sin bajar): (a) tamaños de letra, (b) rellenos, (c) negritas o color,
// (d) acciones, (e) letra más grande ÷ la que le sigue. Mismo criterio que armar10.js; el fondo de referencia es el de la página (--vd-base o el body).
const competencia = sel => {
  const Z = document.querySelector(sel); if (!Z) return null;
  const rgb = s => { const m = (s || '').match(/[\d.]+/g); return m ? m.map(Number) : null; };
  const sat = ([r, g, b]) => (Math.max(r, g, b) - Math.min(r, g, b)) / 255;
  const lum = ([r, g, b]) => { const f = c => { c /= 255; return c <= 0.03928 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4); }; return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b); };
  const cr = (a, b) => { const x = lum(a), y = lum(b); return (Math.max(x, y) + .05) / (Math.min(x, y) + .05); };
  const vis = el => { const r = el.getBoundingClientRect(), s = getComputedStyle(el); return r.width > 0 && r.height > 0 && s.display !== 'none' && s.visibility !== 'hidden' && s.opacity !== '0' && !el.closest('details:not([open]) > :not(summary)') && !el.closest('.sr'); };
  const zona = [...Z.querySelectorAll('*')].filter(vis); const own = el => [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim());
  const textos = zona.filter(own); const baseBg = rgb(getComputedStyle(sel === '#sheet.open' ? Z : document.body).backgroundColor);
  const tam = [...new Set(textos.map(el => getComputedStyle(el).fontSize))].sort((a, b) => parseFloat(b) - parseFloat(a));
  const rell = zona.filter(el => { const s = getComputedStyle(el), r = el.getBoundingClientRect(); if (r.width < 24 || r.height < 24 || el.closest('svg') || el.tagName === 'INPUT') return false; const c = rgb(s.backgroundColor); const op = c && (c[3] === undefined || c[3] > 0.05); const fuerte = op && (baseBg ? (cr(c.slice(0, 3), baseBg.slice(0, 3)) >= 1.15 || sat(c) >= 0.08) : true); return fuerte || /gradient/.test(s.backgroundImage) || (el.tagName === 'IMG' && r.width >= 40); });
  const acento = textos.filter(el => { const s = getComputedStyle(el); return +s.fontWeight >= 600 || sat(rgb(s.color)) >= 0.15; });
  const acc = [...Z.querySelectorAll('button, a, [role=button], summary, input')].filter(vis).filter(el => !el.parentElement.closest('button'));
  const fsz = textos.map(el => ({ el, fs: parseFloat(getComputedStyle(el).fontSize) })).sort((a, b) => b.fs - a.fs); const big = fsz[0]; const sig = big && fsz.find(x => x.fs < big.fs);
  const nom = el => (el.innerText || el.textContent || el.tagName).replace(/\s+/g, ' ').trim().slice(0, 34);
  return { a: tam.length, tamanos: tam, b: rell.length, rellenos: rell.map(el => (el.id || (typeof el.className === 'string' ? el.className : el.tagName)) + ''), c: acento.length, d: acc.length, acciones: acc.map(nom),
    e: big && sig ? Math.round(big.fs / sig.fs * 100) / 100 : null, e_mayor: big ? big.fs + ' «' + nom(big.el) + '»' : null, e_sigue: sig ? sig.fs : null, alto: Math.round(document.documentElement.scrollHeight) };
};
(async () => {
  const br = await chromium.launch(); const fr = path.join(C.YO, 'datos', 'armar' + (process.env.SOLO ? '-' + process.env.SOLO.replace(/,/g, '_') : '') + (process.env.TEMAS ? '-' + process.env.TEMAS : '') + (process.env.VERS ? '-' + process.env.VERS : '') + '.json'); let res = {}; try { res = JSON.parse(fs.readFileSync(fr, 'utf8')); } catch (e) {} // se actualiza: con ESTADOS=… solo cambian esos
  for (const [W, H] of C.ANCHOS) { if (SOLO && !SOLO.includes(W)) continue;
    for (const th of TEMAS) for (const v of VERS) { const tn = th === 'light' ? 'dia' : 'noche';
      const [ctx, pg] = await C.L.nuevo(br, W, H); await C.preparar(pg, th); await C.poner(pg, v);
      for (const [n, f] of Object.entries(C.ESTADOS)) { if (FE && !FE.some(x => n.includes(x))) continue;
        await C.reiniciar(pg); const sel = await f(pg); await pg.waitForTimeout(300);
        const nombre = `${n}-${v === 'antes' ? 'antes' : 'despues'}-${W}-${tn}`;
        await pg.screenshot({ path: path.join(OUT, nombre + '.png'), fullPage: sel !== '#sheet.open' });
        const m = await pg.evaluate(competencia, sel); m.errores = pg._err.splice(0); res[nombre] = m;
        console.log(nombre, JSON.stringify({ a: m.a, b: m.b, c: m.c, d: m.d, e: m.e, mayor: m.e_mayor, err: m.errores.length })); }
      await ctx.close(); } }
  fs.writeFileSync(fr, JSON.stringify(res, null, 1)); await br.close(); })();
