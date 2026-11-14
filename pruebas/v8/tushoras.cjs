// spec 6v8.1 fila 29 (PASE fila 28) · «Tus horas» en dos páginas, «La h es la puerta». Sale con 1 si algo falla.
// 9 anchos, día y noche, español (inglés a 320, 390 y 440). Mide:
//  a. página uno: el número, el rótulo y el monto con los textos del diccionario y la cifra de la app; «Siguiente» (ob_next); «Entrar»,
//     la marca y el bloque escondidos; el número de 112 px (96 con 720 de alto o menos) o menos, en un renglón, sin salirse;
//  b. un toque mientras el número rueda solo lo deja en su cifra (sigue en la página uno);
//  c. el paso a la página dos, cuadro por cuadro: el botón nunca falta y no se mueve; la «h» y la marca se ven juntas 170 ms o menos;
//  d. página dos: la marca de 165 px de alto o menos (120 a menos de 375 de ancho), a 8 px o más del bloque; la frase y la nota del
//     diccionario; «Entrar» (ob_enter) y no «Siguiente»; todo dentro de la pantalla, sin deslizar de lado; botones de 44 px o más;
//  e. letra a 4,5:1 o más de su fondo (captura), en las dos páginas;
//  f. tema e idioma (los botones de arriba) vuelven a pintar y la página dos se queda;
//  g. «Atrás» en la página dos vuelve a la uno; en la uno, a la pregunta de la semana; al volver, página uno;
//  h. «Entrar»: sigue en la pantalla a los 100 ms; un segundo toque no hace nada (la app recibe un solo «Entrar»); a los 900 ms, Hoy;
//     a los 1.300 ms no queda el plano ni la clase, y la barra de arriba se ve entera;
//  i. al volver con un monto grande, el número cabe (baja de tamaño); j. con «Reducir movimiento», las páginas cambian de golpe y «Entrar» entra enseguida;
//  k. sin errores de consola.
// Uso (desde pruebas/): node v8/tushoras.cjs   (APP=ruta; ANCHOS=320,390; MUTANTE=1 a 4 tienen que fallar)
const { chromium } = require('playwright'); const path = require('path');
let APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
// MUTANTE=1 la «h» y la marca juntas 350 ms; 2 marca de 165 a 320; 3 «Siguiente» se va a los 500 ms; 4 sin bloqueo del segundo toque → tienen que fallar
const MUT = { 1: ['clamp((m - 550) / 150)', 'clamp((m - 350) / 350)'], 2: ['innerWidth < 375 ? 120 : 165', 'innerWidth < 375 ? 165 : 165'], 3: ["sig.classList.toggle('th-oculto', m >= 700)", "sig.classList.toggle('th-oculto', m >= 500)"],
  4: ['if (saliendo) { e.preventDefault(); e.stopImmediatePropagation(); return; } // un segundo toque no hace nada', ''] }[process.env.MUTANTE];
if (MUT) { const fs = require('fs'), src = fs.readFileSync(APP, 'utf8'); if (src.split(MUT[0]).length !== 2) throw new Error('el mutante no calza'); APP = path.join(path.dirname(APP), '.tushoras-mutante.html'); fs.writeFileSync(APP, src.replace(MUT[0], MUT[1])); process.on('exit', () => { try { fs.unlinkSync(APP); } catch (e) {} }); }
const ALTO = { 320: 568, 360: 780, 375: 812, 390: 844, 393: 852, 402: 874, 414: 896, 430: 932, 440: 956 };
const ANCHOS = (process.env.ANCHOS || '320,360,375,390,393,402,414,430,440').split(',').map(Number);
const lum = ([r, g, b]) => { const f = c => { c /= 255; return c <= 0.03928 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4); }; return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b); };
const ratio = (a, b) => { const x = lum(a), y = lum(b); return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05); };
const FONDO = png => new Promise(res => { const im = new Image(); im.onload = () => { const c = document.createElement('canvas'); c.width = im.width; c.height = im.height; const x = c.getContext('2d'); x.drawImage(im, 0, 0);
  const d = x.getImageData(0, 0, c.width, c.height).data; const n = {}; let best = null, bn = 0; for (let i = 0; i < d.length; i += 4) { const k = (d[i] >> 3) + ',' + (d[i + 1] >> 3) + ',' + (d[i + 2] >> 3); n[k] = (n[k] || 0) + 1; if (n[k] > bn) { bn = n[k]; best = [d[i], d[i + 1], d[i + 2]]; } } res(best); }; im.src = 'data:image/png;base64,' + png; });
const DATOS = { debt: 500000, sal: 2883340, hw: 40, name: '' };
// lo que se ve de la pantalla: cajas, textos, visibilidad
const LEER = () => { const s = document.querySelector('#view>section.onb-reveal'); if (!s) return null;
  const vis = e => { if (!e) return false; let n = e; while (n && n !== document.body) { const c = getComputedStyle(n); if (c.display === 'none' || c.visibility === 'hidden' || +c.opacity < .02) return false; n = n.parentElement; } const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0; };
  const caja = e => { if (!e) return null; const r = e.getBoundingClientRect(); return { x: r.left, y: r.top, r: r.right, b: r.bottom, w: r.width, h: r.height }; };
  const col = e => e ? getComputedStyle(e).color.match(/\d+(\.\d+)?/g).slice(0, 3).map(Number) : null;
  const q = c => s.querySelector(c), tx = e => e ? e.textContent.replace(/\s+/g, ' ').trim() : null;
  const hr = onbData.sal / onbHm(), h = hr > 0 ? onbData.debt / hr : 0;
  const esp = { num: hrs(h) + ' h', eb: t('ob_reveal_eb'), lead: t('ob_reveal_body', { debt: money(onbData.debt), hourly: money(hr) }), body: onbData.name ? t('ob_reveal_worth_name', { name: onbData.name }) : t('ob_reveal_worth'),
    nota: t(onbData.hwSup ? 'ob_reveal_hint_h' : 'ob_reveal_hint'), sig: t('ob_next'), fin: t('ob_enter') };
  const E = { big: q('.th-p1 .big') || q('.big'), num: q('#revealNum'), eb: q('.th-p1 .eyebrow') || q('.eyebrow'), lead: q('.th-p1 .lead') || q('.lead'), body: q('.th-bloque .body') || q('p.body'),
    nota: q('.th-bloque .onb-note') || q('.onb-note'), sig: q('[data-action=th-sig]'), fin: q('[data-action=onb-finish]'), back: q('.onb-back'), marca: q('.th-marca'), bloque: q('.th-bloque') };
  const o = { th: s.classList.contains('th'), W: innerWidth, H: innerHeight, sx: document.documentElement.scrollWidth, esp, est: window.__v8Th ? window.__v8Th() : null, reel: !!(E.num && E.num.querySelector('.reel')),
    fit: E.big ? parseFloat(getComputedStyle(E.big).fontSize) : 0, bigCabe: E.big ? E.big.scrollWidth <= E.big.clientWidth + 1 && E.big.getBoundingClientRect().height < parseFloat(getComputedStyle(E.big).fontSize) * 1.6 : false };
  for (const [k, e] of Object.entries(E)) o[k] = { vis: vis(e), box: caja(e), tx: tx(e), c: col(e) };
  return o; };
(async () => { const br = await chromium.launch({ executablePath: process.env.CHROME || undefined }); const fallas = []; let casos = 0, peor = 99;
  const nueva = async (w, th, lang, reduce) => { const ctx = await br.newContext({ viewport: { width: w, height: ALTO[w] }, serviceWorkers: 'block', reducedMotion: reduce ? 'reduce' : 'no-preference' }); const pg = await ctx.newPage(); pg.__err = [];
    pg.on('pageerror', e => pg.__err.push(String(e.message).slice(0, 150))); pg.on('console', m => { if (m.type() === 'error' && !/favicon/.test(m.text())) pg.__err.push(m.text().slice(0, 150)); });
    await pg.addInitScript(() => { window.__finPasa = 0; addEventListener('click', e => { const b = e.target && e.target.closest && e.target.closest('[data-action=onb-finish]'); if (b && (b.__v8pasa || !window.__v8Th)) window.__finPasa++; }, true); });
    await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof render === 'function', null, { timeout: 20000 });
    await pg.evaluate(([th, lang, d]) => { S.theme = th; S.lang = lang; applyTheme(); Object.assign(onbData, d); onbStep = 6; render(); }, [th, lang, DATOS]); return [ctx, pg]; };
  const dentro = (k, x, n) => { const b = x[n] && x[n].box; if (!b) return fallas.push(`${k}: no está ${n}`); if (b.x < -.5 || b.r > x.W + .5 || b.y < -.5 || b.b > x.H + .5) fallas.push(`${k}: ${n} fuera de la pantalla (${b.x.toFixed(0)},${b.y.toFixed(0)}–${b.r.toFixed(0)},${b.b.toFixed(0)})`); };
  const contraste = async (pg, k, x, n, fondo) => { const e = x[fondo || n]; if (!e || !e.box) return; const b = e.box; const png = await pg.screenshot({ clip: { x: Math.max(0, b.x), y: Math.max(0, b.y), width: Math.min(b.w, x.W - Math.max(0, b.x)), height: Math.min(b.h, x.H - Math.max(0, b.y)) } });
    const f = await pg.evaluate(FONDO, png.toString('base64')); const r = ratio(x[n].c, f); peor = Math.min(peor, r); if (r < 4.5) fallas.push(`${k}: ${n} a ${r.toFixed(2)}:1 de su fondo`); };
  const pagina2 = async pg => { await pg.click('[data-action=th-sig]'); await pg.waitForTimeout(1300); };
  for (const w of ANCHOS) for (const th of ['light', 'dark']) for (const lang of ['es', 'en']) { if (lang === 'en' && ![320, 390, 440].includes(w)) continue; casos++; const k = `${w} ${th} ${lang}`;
    const [ctx, pg] = await nueva(w, th, lang); try {
      // b. un toque mientras rueda
      await pg.waitForTimeout(300); let x = await pg.evaluate(LEER);
      if (!x || !x.th) { fallas.push(`${k}: no está «Tus horas» en dos páginas`); continue; }
      if (!x.reel) fallas.push(`${k}: el número no rueda al llegar`);
      await pg.click('[data-action=th-sig]'); await pg.waitForTimeout(80); x = await pg.evaluate(LEER);
      if (x.reel || x.num.tx !== x.esp.num.replace(/ h$/, '')) fallas.push(`${k}: el toque mientras rueda no deja la cifra (${x.num.tx})`);
      if (x.est.pag !== 1 || x.est.prog > 0) fallas.push(`${k}: el toque mientras rueda pasó de página`);
      await pg.waitForTimeout(300); x = await pg.evaluate(LEER);
      // a. página uno
      for (const n of ['big', 'eb', 'lead']) { const want = n === 'big' ? x.esp.num : x.esp[n]; if (x[n].tx !== want) fallas.push(`${k}: ${n} dice «${x[n].tx}», el diccionario «${want}»`); if (!x[n].vis) fallas.push(`${k}: ${n} no se ve en la página uno`); dentro(k, x, n); }
      if (!x.sig.vis || x.sig.tx !== x.esp.sig) fallas.push(`${k}: «Siguiente» no está o dice «${x.sig.tx}»`);
      if (x.fin.vis || x.marca.vis || x.bloque.vis) fallas.push(`${k}: en la página uno se ve ${['fin', 'marca', 'bloque'].filter(n => x[n].vis).join(', ')}`);
      const tope = x.H <= 720 ? 96 : 112; if (x.fit > tope || x.fit < 36 || !x.bigCabe) fallas.push(`${k}: número de ${x.fit} px (tope ${tope}) o no cabe en un renglón`);
      for (const n of ['back', 'sig']) dentro(k, x, n); if (x.sig.box.h < 44) fallas.push(`${k}: «Siguiente» de ${x.sig.box.h} px`);
      if (x.sx > x.W) fallas.push(`${k}: se desliza de lado en la página uno (${x.sx})`);
      for (const n of ['big', 'eb', 'lead']) await contraste(pg, k, x, n); await contraste(pg, k, x, 'sig');
      const pie1 = x.sig.box;
      // c. el paso, cuadro por cuadro
      const cuadros = await pg.evaluate(() => new Promise(res => { const s = document.querySelector('#view>section.th'), q = c => s.querySelector(c), out = [], t0 = performance.now();
        const op = e => { let n = e, o = 1; while (n && n !== s) { const c = getComputedStyle(n); if (c.visibility === 'hidden' || c.display === 'none') return 0; o *= +c.opacity; n = n.parentElement; } return o; };
        const f = () => { const sig = q('[data-action=th-sig]'), fin = q('[data-action=onb-finish]'), lab = b => b.querySelector('.th-tx') || b;
          const vb = [sig, fin].filter(b => op(b) > .02 && getComputedStyle(b).visibility !== 'hidden').map(b => { const r = b.getBoundingClientRect(); return [r.left, r.top, r.width, r.height]; });
          out.push({ t: performance.now() - t0, m: window.__v8Th().prog * 1050, h: op(q('.th-h')), mk: op(q('.th-marca')), vb, lab: Math.max(op(lab(sig)) * (getComputedStyle(sig).visibility === 'hidden' ? 0 : 1), op(lab(fin)) * (getComputedStyle(fin).visibility === 'hidden' ? 0 : 1)) });
          if (performance.now() - t0 < 1250) requestAnimationFrame(f); else res(out); };
        q('[data-action=th-sig]').click(); requestAnimationFrame(f); }));
      if (cuadros.some(c => !c.vb.length)) fallas.push(`${k}: en algún cuadro del paso no hay botón (${cuadros.filter(c => !c.vb.length).map(c => c.t.toFixed(0)).join(',')} ms)`);
      if (cuadros.some(c => c.vb.some(v => Math.abs(v[0] - pie1.x) > 1 || Math.abs(v[1] - pie1.y) > 1 || Math.abs(v[3] - pie1.h) > 1))) fallas.push(`${k}: el botón se mueve durante el paso`);
      const juntos = cuadros.filter(c => c.h > .02 && c.mk > .02); if (juntos.length && juntos[juntos.length - 1].m - juntos[0].m > 170) fallas.push(`${k}: la «h» y la marca juntas ${(juntos[juntos.length - 1].m - juntos[0].m).toFixed(0)} ms`);
      const ult = cuadros[cuadros.length - 1]; if (ult.h > .02 || ult.mk < .98) fallas.push(`${k}: al final del paso h ${ult.h.toFixed(2)}, marca ${ult.mk.toFixed(2)}`);
      // d. página dos
      x = await pg.evaluate(LEER);
      if (!x.est || x.est.pag !== 2 || x.est.prog < 1) fallas.push(`${k}: no llegó a la página dos`);
      if (x.body.tx !== x.esp.body || x.nota.tx !== x.esp.nota) fallas.push(`${k}: el bloque dice «${x.body.tx}» / «${x.nota.tx}»`);
      if (!x.fin.vis || x.fin.tx !== x.esp.fin || x.sig.vis) fallas.push(`${k}: en la página dos «Entrar» ${x.fin.vis ? 'dice «' + x.fin.tx + '»' : 'no se ve'}${x.sig.vis ? ' y se ve «Siguiente»' : ''}`);
      if (x.big.vis && x.num.vis) fallas.push(`${k}: el número se ve en la página dos`);
      const mtope = x.W < 375 ? 120 : 165; if (!x.marca.vis || x.marca.box.h > mtope + .5 || x.marca.box.h < 48) fallas.push(`${k}: la marca mide ${x.marca.box && x.marca.box.h.toFixed(1)} px (tope ${mtope})`);
      if (x.marca.box && x.bloque.box && x.bloque.box.y - x.marca.box.b < 8) fallas.push(`${k}: la marca a ${(x.bloque.box.y - x.marca.box.b).toFixed(1)} px del bloque`);
      for (const n of ['back', 'marca', 'bloque', 'body', 'nota', 'fin']) dentro(k, x, n); if (x.fin.box.h < 44) fallas.push(`${k}: «Entrar» de ${x.fin.box.h} px`);
      if (x.sx > x.W) fallas.push(`${k}: se desliza de lado en la página dos (${x.sx})`);
      await contraste(pg, k, x, 'body', 'bloque'); await contraste(pg, k, x, 'nota', 'bloque'); await contraste(pg, k, x, 'fin'); await contraste(pg, k, x, 'back');
      // f. tema e idioma
      await pg.click('.brand-bar [data-action=theme]'); await pg.waitForTimeout(400); x = await pg.evaluate(LEER);
      if (!x || x.est.pag !== 2 || !x.marca.vis || !x.fin.vis || !x.bloque.vis) fallas.push(`${k}: cambiar el tema saca de la página dos`);
      await pg.click('#langPill'); await pg.waitForTimeout(400); x = await pg.evaluate(LEER);
      if (!x || x.est.pag !== 2 || !x.fin.vis || x.fin.tx !== x.esp.fin || x.body.tx !== x.esp.body) fallas.push(`${k}: cambiar el idioma saca de la página dos o deja textos del otro idioma (${x && x.fin.tx})`);
      await pg.click('#langPill'); await pg.click('.brand-bar [data-action=theme]'); await pg.waitForTimeout(400);
      // g. Atrás
      await pg.click('.onb-back'); await pg.waitForTimeout(1300); x = await pg.evaluate(LEER);
      if (!x || x.est.pag !== 1 || !x.num.vis || !x.sig.vis || x.fin.vis || x.marca.vis) fallas.push(`${k}: «Atrás» en la página dos no vuelve a la uno`);
      await pg.click('.onb-back'); await pg.waitForTimeout(500);
      const paso = await pg.evaluate(() => ({ step: onbStep, reveal: !!document.querySelector('#view>section.onb-reveal'), th: document.body.classList.contains('th-on') }));
      if (paso.step !== 5 || paso.reveal || paso.th) fallas.push(`${k}: «Atrás» en la página uno no vuelve a la pregunta de la semana (${JSON.stringify(paso)})`);
      // i. al volver, con un monto grande: página uno y el número cabe
      await pg.evaluate(() => { Object.assign(onbData, { debt: 99999999, sal: 250000 }); onbStep = 6; render(); }); await pg.waitForTimeout(2300); x = await pg.evaluate(LEER);
      if (!x || x.est.pag !== 1 || x.fin.vis) fallas.push(`${k}: al volver a «Tus horas» no empieza en la página uno`);
      if (!x || x.big.tx !== x.esp.num || !x.bigCabe) fallas.push(`${k}: el monto grande no cabe (${x && x.big.tx}, ${x && x.fit} px)`); else dentro(k + ' monto grande', x, 'big');
      // h. Entrar
      await pagina2(pg); const antes = await pg.evaluate(() => window.__finPasa);
      await pg.click('[data-action=onb-finish]'); await pg.waitForTimeout(100);
      let e = await pg.evaluate(() => ({ reveal: !!document.querySelector('#view>section.onb-reveal'), sal: window.__v8Th().saliendo }));
      if (!e.reveal || !e.sal) fallas.push(`${k}: «Entrar» salta sin la salida (${JSON.stringify(e)})`);
      // el segundo toque: con el dedo (cae en el plano) y con el teclado (Intro sobre «Entrar», que tiene el foco)
      await pg.mouse.click(w / 2, ALTO[w] - 40); await pg.evaluate(() => { const b = document.querySelector('[data-action=onb-finish]'); if (b) { b.focus(); b.click(); } });
      const planos = await pg.evaluate(() => document.querySelectorAll('.th-panel').length); if (planos > 1) fallas.push(`${k}: el segundo toque arranca otra salida (${planos} planos)`);
      await pg.waitForTimeout(800);
      e = await pg.evaluate(() => ({ reveal: !!document.querySelector('#view>section.onb-reveal'), hoy: !!document.querySelector('#view .cr-franja'), onb: typeof onbStep === 'number' && document.body.classList.contains('onb-mode') }));
      if (e.reveal || !e.hoy) fallas.push(`${k}: a los 900 ms no está Hoy (${JSON.stringify(e)})`);
      await pg.waitForTimeout(400);
      e = await pg.evaluate(a => ({ panel: !!document.querySelector('.th-panel'), th: document.body.classList.contains('th-on'), bar: getComputedStyle(document.querySelector('.brand-bar')).opacity, pasa: window.__finPasa - a }), antes);
      if (e.panel || e.th || e.bar !== '1') fallas.push(`${k}: después de entrar queda ${JSON.stringify(e)}`);
      if (e.pasa !== 1) fallas.push(`${k}: la app recibió ${e.pasa} «Entrar»`);
      if (pg.__err.length) fallas.push(`${k}: consola: ${pg.__err.join(' | ')}`);
    } catch (err) { fallas.push(`${k}: ${String(err.message).split('\n')[0]}`); } finally { await ctx.close(); } }
  // j. reducir movimiento
  for (const w of [320, 390]) for (const th of ['light', 'dark']) { casos++; const k = `${w} ${th} reducir`; const [ctx, pg] = await nueva(w, th, 'es', true); try {
    await pg.waitForTimeout(300); let x = await pg.evaluate(LEER); if (!x || !x.th) { fallas.push(`${k}: no está «Tus horas» en dos páginas`); continue; }
    await pg.click('[data-action=th-sig]'); await pg.waitForTimeout(60); x = await pg.evaluate(LEER);
    if (x.est.pag !== 2 || !x.fin.vis || !x.marca.vis || x.sig.vis) fallas.push(`${k}: «Siguiente» no cambia de golpe a la página dos`);
    await pg.evaluate(() => document.querySelector('[data-action=onb-finish]').click()); await pg.waitForTimeout(150); // como el teclado o un lector de pantalla: click() del botón
    const e = await pg.evaluate(() => ({ reveal: !!document.querySelector('#view>section.onb-reveal'), panel: !!document.querySelector('.th-panel'), hoy: !!document.querySelector('#view .cr-franja') }));
    if (e.reveal || e.panel || !e.hoy) fallas.push(`${k}: «Entrar» no entra enseguida (${JSON.stringify(e)})`);
    if (pg.__err.length) fallas.push(`${k}: consola: ${pg.__err.join(' | ')}`);
  } catch (err) { fallas.push(`${k}: ${String(err.message).split('\n')[0]}`); } finally { await ctx.close(); } }
  await br.close();
  console.log(`${casos} casos · peor contraste ${peor.toFixed(2)}:1 · ${fallas.length} fallas`); fallas.forEach(f => console.log('FALLA ' + f)); process.exit(fallas.length ? 1 : 0); })();
