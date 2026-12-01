// Parte 2 · dónde va el dibujo en «Anotar un pago extra». Para cada opción, a 320×568, 375×667, 390×844 y 440×956, de día y de noche:
// px desde arriba de la pantalla del primer campo (borde de arriba del campo «Monto») y del botón principal (arriba y abajo), si el botón se ve sin deslizar,
// el tamaño y lugar del dibujo y si toca algún texto. Además guarda las dos versiones del dibujo (día y noche, tal cual las trae la app) y una foto del
// fondo de la hoja detrás del dibujo, para dibujo.py (contraste del dibujo contra el fondo oscuro).
// Uso: HC_PUERTO=8123 bash ./con-servidor-p.sh node tanda1/hojas-con-campos/dibujo.js   → datos/dibujo.json, datos/dibujo/*.png|webp
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'); const C = require('./comun');
const OUT = path.join(C.B, 'datos'); const DD = path.join(OUT, 'dibujo'); fs.mkdirSync(DD, { recursive: true });
const CAP = path.join(C.B, 'capturas', 'opciones'); fs.mkdirSync(CAP, { recursive: true });
const TAM = [[320, 568], [375, 667], [390, 844], [440, 956]];
const VS = (process.env.VS || 'app,sin-dibujo,campos-sin-dibujo,al-lado,arriba').split(',');
const geo = () => { const S0 = document.querySelector('#sheet.open'), q = s => S0.querySelector(s), r = e => { if (!e) return null; const b = e.getBoundingClientRect(); return { top: Math.round(b.top), bottom: Math.round(b.bottom), left: Math.round(b.left), right: Math.round(b.right), w: Math.round(b.width), h: Math.round(b.height) }; };
  const a = q('#sheetBody>.card-art'); const av = a && getComputedStyle(a).display !== 'none' && a.getBoundingClientRect().width > 0 ? a : null;
  const toca = []; if (av) { const R = av.getBoundingClientRect(); const tw = document.createTreeWalker(S0, NodeFilter.SHOW_TEXT); let n; while ((n = tw.nextNode())) { if (!n.textContent.trim() || av.contains(n)) continue; const rg = document.createRange(); rg.selectNodeContents(n); for (const x of rg.getClientRects()) if (Math.min(x.right, R.right) - Math.max(x.left, R.left) > 1 && Math.min(x.bottom, R.bottom) - Math.max(x.top, R.top) > 1) toca.push(n.textContent.trim().slice(0, 24)); }
    for (const f of S0.querySelectorAll('input,select')) { const x = f.getBoundingClientRect(); if (x.width && Math.min(x.right, R.right) - Math.max(x.left, R.left) > 1 && Math.min(x.bottom, R.bottom) - Math.max(x.top, R.top) > 1) toca.push('campo ' + f.id); } }
  const h = q('#sheetBody>h3'), hs = getComputedStyle(h), hint = q('#sheetBody>h3+p.hint'); const lin = e => { if (!e) return null; const rg = document.createRange(); rg.selectNodeContents(e); return new Set([...rg.getClientRects()].filter(x => x.width > 1).map(x => Math.round(x.top))).size; };
  const btn = q('#xBtn'); const b = r(btn);
  return { hoja: r(S0), titulo: r(h), letraTitulo: hs.fontSize + '/' + hs.fontWeight, lineasTitulo: lin(h), lineasFrase: lin(hint), campo: r(q('#xAmt')), boton: b, botonVisible: !!b && b.bottom <= innerHeight && b.top >= 0, dibujo: r(av), toca, alto: innerHeight, desliza: S0.scrollHeight > S0.clientHeight + 2, src: av ? (av.querySelector('img') || {}).currentSrc || '' : '' };
};
(async () => { const br = await chromium.launch(); const res = {};
  for (const v of VS) for (const [w, hgt] of TAM) for (const th of ['light', 'dark']) {
    const tn = th === 'light' ? 'dia' : 'noche', k = `${v}-${w}x${hgt}-${tn}`;
    const ctx = await br.newContext({ viewport: { width: w, height: hgt }, deviceScaleFactor: 2, locale: 'es-CR', timezoneId: 'America/Costa_Rica', serviceWorkers: 'block' });
    const pg = await ctx.newPage(); pg._err = []; pg.on('pageerror', e => pg._err.push(String(e))); pg.on('console', m => { if (m.type() === 'error') pg._err.push(m.text()); });
    await pg.clock.setFixedTime(new Date('2026-11-11T10:00:00-06:00')); await pg.goto(C.L.URL); await pg.waitForTimeout(2200); await C.L.estado(pg, 'base', th);
    await C.maqueta(pg, v); await C.HOJAS.extra(pg); await pg.evaluate(() => document.activeElement && document.activeElement.blur()); await pg.waitForTimeout(400);
    const g = await pg.evaluate(geo); g.errores = pg._err; await pg.screenshot({ path: path.join(CAP, `extra-${k}.png`) });
    // el dibujo y su fondo: foto del recuadro con el dibujo y sin él (visibility:hidden)
    if (g.dibujo) { const c = { x: g.dibujo.left, y: g.dibujo.top, width: g.dibujo.w, height: g.dibujo.h }; await C.recorte(pg, path.join(DD, `${k}-con.png`), c);
      const st = await pg.addStyleTag({ content: '#sheet .card-art img{visibility:hidden!important}' }); await pg.waitForTimeout(150); await C.recorte(pg, path.join(DD, `${k}-sin.png`), c); await st.evaluate(n => n.remove());
      if (w === 390) { const b64 = g.src.split(',')[1]; if (b64) fs.writeFileSync(path.join(DD, `wings-${tn}.webp`), Buffer.from(b64, 'base64')); } }
    delete g.src; res[k] = g; { const fj = path.join(OUT, 'dibujo.json'); let prev = {}; try { prev = JSON.parse(fs.readFileSync(fj, 'utf8')); } catch (e) {} prev[k] = g; fs.writeFileSync(fj, JSON.stringify(prev, null, 1)); }
    console.log(k.padEnd(34), JSON.stringify({ campo: g.campo && g.campo.top, boton: g.boton && [g.boton.top, g.boton.bottom], visible: g.botonVisible, alto: g.alto, desliza: g.desliza, titulo: [g.letraTitulo, g.lineasTitulo], frase: g.lineasFrase, dibujo: g.dibujo && [g.dibujo.left, g.dibujo.top, g.dibujo.w, g.dibujo.h], toca: g.toca, err: g.errores.length }));
    await ctx.close(); }
  const fj = path.join(OUT, 'dibujo.json'); let prev = {}; try { prev = JSON.parse(fs.readFileSync(fj, 'utf8')); } catch (e) {} fs.writeFileSync(fj, JSON.stringify(Object.assign(prev, res), null, 1)); await br.close(); })();
