// Sonda de trabajo (no es prueba): mide la barra y saca capturas rápidas a $HC_SCRATCH/anotar-lugar-tmp/sonda/.
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'); const C = require('./comun');
const O = path.join(process.env.HC_SCRATCH, 'anotar-lugar-tmp', 'sonda'); fs.mkdirSync(O, { recursive: true });
const W = +(process.env.W || 320), V = process.env.V || 'barra', ST = process.env.ST || 'normal', TH = process.env.TH || 'light';
(async () => { const br = await chromium.launch(); const h = C.ANCHOS.find(x => x[0] === W)[1];
  const [ctx, pg] = await C.abrir(br, W, h, TH, V, ST, { hoy: process.env.HOY, circulo: process.env.CIRC });
  for (const lang of (process.env.LANGS || 'es,en').split(',')) { await C.idioma(pg, lang);
    for (const tb of C.PESTANAS) { await C.pestana(pg, tb);
      const m = await pg.evaluate(() => { const n = document.querySelector('nav.tabs'); const r = n.getBoundingClientRect();
        return { nav: [Math.round(r.left), Math.round(r.top), Math.round(r.width), Math.round(r.height)], tabs: [...n.querySelectorAll('.in>*')].map(b => { const q = b.getBoundingClientRect(); const rg = document.createRange(); const tn = [...b.childNodes].concat([...b.querySelectorAll('*')].flatMap(x => [...x.childNodes])).find(x => x.nodeType === 3 && x.textContent.trim()); let tw = null; if (tn) { rg.selectNodeContents(tn); const rr = rg.getBoundingClientRect(); tw = [Math.round(rr.left), Math.round(rr.width), rg.getClientRects().length]; }
          return { t: b.innerText.trim(), x: Math.round(q.left), w: Math.round(q.width * 10) / 10, h: Math.round(q.height), txt: tw, on: b.classList.contains('on'), fs: getComputedStyle(b).fontSize, lh: getComputedStyle(b).lineHeight, pad: getComputedStyle(b).padding, kids: [...b.children].map(c => c.className + ':' + Math.round(c.getBoundingClientRect().height) + ':' + getComputedStyle(c).display) }; }) }; });
      console.log(lang, tb, JSON.stringify(m));
      const { pegados } = require('../../espacio-lib'); const e = await pg.evaluate(pegados, { raiz: 'nav.tabs', min: 8 }); console.log('  espacio', JSON.stringify(e.pares));
      await pg.screenshot({ path: path.join(O, `${V}-${tb}-${W}-${TH}-${lang}.png`) }); } }
  console.log('err', pg._err); await ctx.close(); await br.close(); })();
