// 6v8.1 fila 27 · cifras y «homecoming» en Plus Jakarta Sans; Bricolage Grotesque fuera de la app. Sale con 1 si algo falla.
// Pantallas: las 4 pestañas, «Ya pagué», «Debés en total» (anillo), la bienvenida con el dato grande («… h», paso 6) y el paso 5 de Armá tu plan;
// ejemplos base y «grande» (base con montos × 10: el próximo pago de 7 cifras), y house y cuotas a 320, 390 y 440; 9 anchos, día y noche, español
// (inglés a 320, 390 y 440). Mide:
//  a. ningún texto a la vista usa Bricolage y no hay ninguna letra Bricolage en document.fonts; la marca y el dato grande usan 'PJS v8';
//  b. ninguna pieza con texto se sale de la pantalla; ninguna cifra (cifras tabulares) se sale de su caja ni queda cortada; el texto cabe en su caja;
//     el monto de «Ya pagué» cabe en su campo;
//  c. el dato grande de cada pestaña y el de la bienvenida: la tinta de la cifra a 8 px o más de la tinta del rótulo de abajo (en la captura).
// Uso (desde pruebas/): node v8/cifras.cjs   (APP=ruta; ANCHOS=320,390; FALLA=1 vuelve el margen de 4 px bajo el dato grande y abre las letras)
const { chromium } = require('playwright'); const path = require('path');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
const ALTO = { 320: 568, 360: 780, 375: 812, 390: 844, 393: 852, 402: 874, 414: 896, 430: 932, 440: 956 };
const ANCHOS = (process.env.ANCHOS || '320,360,375,390,393,402,414,430,440').split(',').map(Number);
const FALLA = process.env.FALLA ? "html #view .cr-heroe .big{margin-bottom:4px!important} #view .big,#view .num,#sheet .yp-amt input{letter-spacing:.12em!important}" : '';
const PANT = [['hoy', "tab='today';render()"], ['deudas', "tab='debts';render()"], ['tu-plata', "tab='savings';render()"], ['progreso', "tab='progress';render()"],
  ['ya-pague', 'shPay(monthPayments().filter(x=>!x.paid)[0].d.id)'], ['anillo', 'shTotal()'],
  ['arma-paso5', "wizOpen();wiz.step=5;render()"],
  ['bienvenida', "Object.assign(onbData,{debt:2500000,pay:150000,sal:650000,name:'',hw:40,hwSup:false,hwOther:false,day:''});onbStep=6;render()"]];   // la bienvenida, desde un teléfono nuevo (sin datos guardados)
const MEDIR = () => { const W = innerWidth, out = []; const vis = e => { const s = getComputedStyle(e); return s.display !== 'none' && s.visibility !== 'hidden' && +s.opacity > 0.05; };
  const raices = document.querySelector('#sheet.open') ? ['#sheet'] : ['header', '#view', 'nav.tabs'];
  const bric = [...document.fonts].filter(f => /Bricolage/i.test(f.family)).length; if (bric) out.push(`${bric} letras Bricolage en document.fonts`);
  for (const q of raices) for (const e of document.querySelectorAll(q + ' *')) {
    if (e.closest('svg')) continue; const tieneTexto = [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim()) || e.tagName === 'INPUT'; if (!tieneTexto) continue;
    let oculto = false; for (let p = e; p && p !== document.body; p = p.parentElement) if (!vis(p)) { oculto = true; break; } if (oculto) continue;
    const r = e.getBoundingClientRect(); if (!r.width || !r.height) continue; const s = getComputedStyle(e);
    const quien = (e.id ? '#' + e.id : e.className && typeof e.className === 'string' ? '.' + e.className.split(' ')[0] : e.tagName) + ' «' + (e.value || e.textContent).trim().slice(0, 18) + '»';
    if (/Bricolage/i.test(s.fontFamily)) out.push('usa Bricolage: ' + quien);
    if (r.right > W + 0.5 || r.left < -0.5) out.push('fuera de la pantalla: ' + quien + ` ${r.left.toFixed(1)}–${r.right.toFixed(1)}`);
    const cifra = /tabular/.test(s.fontVariantNumeric) && /\d/.test(e.value || e.textContent);
    if (cifra && e.tagName !== 'INPUT') { const p = e.parentElement.getBoundingClientRect(); if (r.right > p.right + 1.5) out.push('la cifra se sale de su caja por la derecha: ' + quien);   // a la izquierda, el «−» de Tu plata sale a propósito (letratest p16), igual en la 7.114
      const g = document.createRange(); g.selectNodeContents(e); const gw = g.getBoundingClientRect(); if (gw.width > r.width + 1 && s.whiteSpace === 'nowrap') out.push('el texto no cabe: ' + quien + ` ${gw.width.toFixed(1)} > ${r.width.toFixed(1)}`); }
    if (e.clientWidth > 2 && e.scrollWidth > e.clientWidth + 1 && s.overflowX !== 'visible') out.push('cortado: ' + quien + ` ${e.scrollWidth} > ${e.clientWidth}`);
  }
  const marca = document.querySelector('.brand'); if (marca && vis(marca) && !/^"?PJS v8/.test(getComputedStyle(marca).fontFamily)) out.push('la marca no usa PJS v8: ' + getComputedStyle(marca).fontFamily);
  const big = document.querySelector('#sheet.open') ? null : document.querySelector('#view .cr-heroe .big, #view .onb-reveal .big'); let par = null, arriba = null;
  if (big && vis(big)) { if (!/^"?PJS v8/.test(getComputedStyle(big).fontFamily)) out.push('el dato grande no usa PJS v8');
    const B = big.getBoundingClientRect(); const sig = [...big.parentElement.children].filter(x => x !== big && vis(x) && x.textContent.trim()).map(x => [x, x.getBoundingClientRect()]).filter(([, r]) => r.top >= B.top + B.height / 2).sort((a, b) => a[1].top - b[1].top)[0];
    if (sig) { const L = sig[1]; const x0 = Math.max(0, Math.min(B.left, L.left)), x1 = Math.min(W, Math.max(B.right, L.right)); par = { x: Math.floor(x0), y: Math.floor(B.top), width: Math.ceil(x1 - x0), height: Math.ceil(L.bottom - B.top), corte: B.bottom - B.top, rotulo: sig[0].textContent.trim().slice(0, 20) }; }
    // 6v8.1 fila 35 y 6v8.8 dif. 11: en Tu plata el rótulo va ARRIBA del dato («Lo que te queda» y debajo la cifra, nada más en la caja); no hay rótulo de abajo que medir, y se pide el de arriba
    else { const ar = [...big.parentElement.children].filter(x => x !== big && vis(x) && x.textContent.trim() && x.getBoundingClientRect().bottom <= B.top + 1).pop(); if (ar) arriba = ar.textContent.trim().slice(0, 20); } }
  const inp = document.querySelector('#sheet.open .yp-amt input'); if (inp && inp.scrollWidth > inp.clientWidth + 1) out.push(`el monto no cabe en su campo: ${inp.scrollWidth} > ${inp.clientWidth}`);
  return { out, par, arriba, scroll: scrollY }; };
// en la captura: filas con tinta (algún píxel que difiere del borde izquierdo de su fila); el hueco más grande entre la tinta de arriba (la cifra) y la de abajo (el rótulo)
const HUECO = ([png, corte]) => new Promise(res => { const im = new Image(); im.onload = () => { const c = document.createElement('canvas'); c.width = im.width; c.height = im.height; const x = c.getContext('2d'); x.drawImage(im, 0, 0); const d = x.getImageData(0, 0, c.width, c.height).data;
  const tinta = []; for (let y = 0; y < c.height; y++) { const b = (y * c.width) * 4; let t = false; for (let i = 1; i < c.width; i++) { const k = b + i * 4; if (Math.max(Math.abs(d[k] - d[b]), Math.abs(d[k + 1] - d[b + 1]), Math.abs(d[k + 2] - d[b + 2])) > 60) { t = true; break; } } tinta.push(t); }
  // la cifra termina en la última fila con tinta antes del primer hueco que pasa el borde de su caja
  let y = 0; while (y < c.height && !tinta[y]) y++; let fin = y; while (fin < c.height && (tinta[fin] || fin < corte - 4)) fin++;
  let ini = fin; while (ini < c.height && !tinta[ini]) ini++;
  res({ hueco: ini - fin, alto: c.height, finCifra: fin }); }; im.src = 'data:image/png;base64,' + png; });
(async () => { const br = await chromium.launch({ executablePath: process.env.CHROME || undefined }); const fallas = []; let casos = 0, peor = 99;
  for (const w of ANCHOS) for (const th of ['light', 'dark']) for (const lang of ['es', 'en']) {
    if (lang === 'en' && ![320, 390, 440].includes(w)) continue;
    for (const est of ['base', 'grande', 'house', 'cuotas']) { if ((est === 'house' || est === 'cuotas') && ![320, 390, 440].includes(w)) continue;
      const ctx = await br.newContext({ viewport: { width: w, height: ALTO[w] || 844 }, serviceWorkers: 'block', reducedMotion: 'reduce' }); const pg = await ctx.newPage(); const err = []; pg.on('pageerror', e => err.push(String(e.message).slice(0, 150)));
      await pg.clock.setFixedTime(new Date('2026-11-11T10:00:00-06:00'));
      await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof render === 'function' && typeof loadDemo === 'function', null, { timeout: 20000 });
      await pg.evaluate(([est, th, lang]) => { loadDemo(est === 'grande' ? 'base' : est); if (est === 'grande') { S.debts.forEach(d => { d.balance *= 10; if (d.min) d.min *= 10; if (d.b0) d.b0 *= 10; }); (S.payments || []).forEach(p => { p.amount *= 10; }); S.salary *= 10; S.budget *= 10; }
        S.toured = true; S.tips = { today: true, debts: true, money: true, progress: true }; S.proTour = 0; S.theme = th; S.lang = lang; save(true); }, [est, th, lang]);
      for (const [nom, js0] of PANT) { if (nom === 'bienvenida' && (est === 'house' || est === 'cuotas')) continue; casos++;
        const js = nom === 'bienvenida' && est === 'grande' ? js0.replace('debt:2500000', 'debt:25000000') : js0; const k = `${w} ${th} ${lang} ${est} ${nom}`;
        try {
          if (nom === 'bienvenida') await pg.evaluate(() => localStorage.clear());
          await pg.goto('about:blank'); await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof render === 'function', null, { timeout: 20000 }); await pg.waitForTimeout(600);
          await pg.addStyleTag({ content: '#toast{display:none!important}' + FALLA });
          if (nom === 'bienvenida') await pg.evaluate(([th, lang]) => { S.theme = th; S.lang = lang; applyTheme(); }, [th, lang]);
          await pg.evaluate(js => { closeSheet(true); (0, eval)(js); }, js); await pg.waitForTimeout(1900);
          await pg.evaluate(() => { try { document.getAnimations().forEach(a => { try { a.finish(); } catch (e) {} }); } catch (e) {} });
          if (await pg.evaluate(() => !!document.querySelector('#view .cr-heroe .big, #view .onb-reveal .big'))) await pg.evaluate(() => scrollTo(0, 0));
          await pg.waitForTimeout(300);
          const m = await pg.evaluate(MEDIR); m.out.forEach(x => fallas.push(`${k}: ${x}`));
          if (m.par) { const png = await pg.screenshot({ clip: { x: m.par.x, y: m.par.y, width: m.par.width, height: m.par.height } });
            const h = await pg.evaluate(HUECO, [png.toString('base64'), m.par.corte]); peor = Math.min(peor, h.hueco);
            if (h.hueco < 8) fallas.push(`${k}: la cifra grande a ${h.hueco} px de «${m.par.rotulo}»`); }
          else if (nom === 'tu-plata' && m.arriba) { /* rótulo arriba (6v8.8 dif. 11): no hay hueco de abajo que medir */ }
          else if (['hoy', 'deudas', 'tu-plata', 'progreso', 'bienvenida'].includes(nom)) fallas.push(`${k}: no se halló el dato grande con su rótulo`);
        } catch (e) { fallas.push(`${k}: no se pudo medir: ${String(e.message).split('\n')[0]}`); } }
      if (err.length) fallas.push(`${w} ${th} ${lang} ${est}: errores ${[...new Set(err)].join(' | ')}`);
      await ctx.close(); } }
  await br.close();
  console.log(`${casos} pantallas · cifra grande a ${peor} px o más de su rótulo · ${fallas.length} fallas`); fallas.forEach(f => console.log('FALLA ' + f)); process.exit(fallas.length ? 1 : 0); })();
