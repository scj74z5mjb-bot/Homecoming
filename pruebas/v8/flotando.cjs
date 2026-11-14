// spec 6v8.1 fila 28 (PASE fila 29) · primera pantalla de la bienvenida: «Objetos flotando». Sale con 1 si algo falla.
// 9 anchos, día y noche, español (inglés a 320, 390 y 440), teléfono nuevo (sin datos). Mide:
//  a. la casa no se ve; hay un cielo con la línea: los 33 íconos, cada uno una vez (sin el colchón ni el dominó, spec 6v8.20); la cola solo repite los primeros;
//  b. el cuadro y la perrita entre los puestos 2 y 6, nunca primeros ni seguidos (aquí y con las semillas 1 a 40);
//  c. ninguna pieza a más de un tercio de su ancho natural; 10 px o más entre cajas giradas de dos vecinas;
//  d. título, bajada, frase, «Empezar», «Ver con datos de ejemplo» y privacidad: los textos del diccionario, en ese orden, dentro de la pantalla,
//     sin taparse; «Empezar» y «Ver con datos de ejemplo» enteros a la vista sin deslizar y de 44 px o más; texto a 4,5:1 o más de su fondo (captura);
//     el cielo entre la bajada y la frase;
//  e. cambiar tema o idioma no cambia el orden; dos cargas sin semilla dan órdenes distintos (con un reintento);
//  f. «Empezar»: a los 150 ms sigue en la bienvenida y las piezas salen (izquierda las de la mitad izquierda, derecha las otras); un segundo
//     toque no hace nada; a los 900 ms está la pantalla del nombre; atrás vuelve a la línea con el mismo orden;
//  g. con «Reducir movimiento»: la línea quieta (sin animación) y «Empezar» avanza enseguida; h. sin errores de consola.
// Uso (desde pruebas/): node v8/flotando.cjs   (APP=ruta; ANCHOS=320,390; FALLA=1 piezas al doble; FALLA=2 cielo de 700 px fijo → fallan)
const { chromium } = require('playwright'); const path = require('path');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
const ALTO = { 320: 568, 360: 780, 375: 812, 390: 844, 393: 852, 402: 874, 414: 896, 430: 932, 440: 956 };
const ANCHOS = (process.env.ANCHOS || '320,360,375,390,393,402,414,430,440').split(',').map(Number);
const FALLA = { 1: '.fl-obj{transform:scale(2)!important}', 2: 'body.onb-barrio #view section.onb-barrio>.fl-cielo{flex:none!important;height:700px!important}' }[process.env.FALLA] || '';
const lum = ([r, g, b]) => { const f = c => { c /= 255; return c <= 0.03928 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4); }; return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b); };
const ratio = (a, b) => { const x = lum(a), y = lum(b); return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05); };
const FONDO = png => new Promise(res => { const im = new Image(); im.onload = () => { const c = document.createElement('canvas'); c.width = im.width; c.height = im.height; const x = c.getContext('2d'); x.drawImage(im, 0, 0);
  const d = x.getImageData(0, 0, c.width, c.height).data; const n = {}; let best = null, bn = 0; for (let i = 0; i < d.length; i += 4) { const k = (d[i] >> 3) + ',' + (d[i + 1] >> 3) + ',' + (d[i + 2] >> 3); n[k] = (n[k] || 0) + 1; if (n[k] > bn) { bn = n[k]; best = [d[i], d[i + 1], d[i + 2]]; } } res(best); }; im.src = 'data:image/png;base64,' + png; });
const LEER = () => { const s = document.querySelector('#view>section.onb-barrio'); if (!s) return null; const W = innerWidth, H = innerHeight;
  const vis = e => { if (!e) return false; const c = getComputedStyle(e); const r = e.getBoundingClientRect(); return c.display !== 'none' && c.visibility !== 'hidden' && r.width > 0 && r.height > 0; };
  const esc = s.querySelector('.bz-escena'), cielo = s.querySelector(':scope>.fl-cielo');
  const linea = cielo ? [...cielo.querySelectorAll('.fl-copia:not(.fl-cola) img')].map(i => i.dataset.arte) : [];
  const cola = cielo ? [...cielo.querySelectorAll('.fl-cola img')].map(i => i.dataset.arte) : [];
  const piezas = cielo ? [...cielo.querySelectorAll('.fl-copia:not(.fl-cola) .fl-obj')].map(o => ({ p: o.firstChild.dataset.arte, l: parseFloat(o.style.left), t: parseFloat(o.style.top), w: parseFloat(o.style.width), h: parseFloat(o.style.height), g: parseFloat(getComputedStyle(o.firstChild).getPropertyValue('--g')) || 0, nat: (window.__V8_FLOTA_NAT || {})[o.firstChild.dataset.arte] })) : [];
  const caja = e => { const r = e.getBoundingClientRect(); return { x: r.left, y: r.top, r: r.right, b: r.bottom, w: r.width, h: r.height }; };
  const T = [['h1', 'ob_h1'], ['.lead', 'ob_lead'], ['.onb-promise', 'ob_promise'], ['[data-action=onb-next]', 'ob_start'], ['[data-action=onb-demo]', 'ob_demo'], ['.onb-priv', 'ob_privacy']].map(([q, k]) => { const e = s.querySelector(q);
    return { q, k, ok: !!e && e.textContent.trim() === t(k), vis: vis(e), box: e ? caja(e) : null, c: e ? getComputedStyle(e).color.match(/\d+(\.\d+)?/g).slice(0, 3).map(Number) : null }; });
  return { W, H, scroll: s.scrollTop, casa: vis(esc), cielo: cielo ? caja(cielo) : null, linea, cola, piezas, T, anim: cielo ? getComputedStyle(cielo.querySelector('.fl-pista')).animationName : null, orden: (window.__v8Flota || {}).orden }; };
const prioridad = o => { const a = o.indexOf('cuadro'), b = o.indexOf('perrita'); return a >= 1 && a <= 5 && b >= 1 && b <= 5 && Math.abs(a - b) !== 1; };
(async () => { const br = await chromium.launch({ executablePath: process.env.CHROME || undefined }); const fallas = []; let casos = 0;
  const nueva = async (w, th, lang, opts = {}) => { const ctx = await br.newContext({ viewport: { width: w, height: ALTO[w] }, serviceWorkers: 'block', reducedMotion: opts.reduce ? 'reduce' : 'no-preference' }); const pg = await ctx.newPage(); pg.__err = [];
    pg.on('pageerror', e => pg.__err.push(String(e.message).slice(0, 150))); pg.on('console', m => { if (m.type() === 'error' && !/favicon/.test(m.text())) pg.__err.push(m.text().slice(0, 150)); });
    if (opts.semilla !== undefined) await pg.addInitScript(s => { window.__v8FlotaSemilla = s; }, opts.semilla);
    await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof render === 'function', null, { timeout: 20000 });
    await pg.evaluate(([th, lang]) => { S.theme = th; S.lang = lang; applyTheme(); render(); }, [th, lang]); if (FALLA) await pg.addStyleTag({ content: FALLA }); await pg.waitForTimeout(900); return [ctx, pg]; };
  for (const w of ANCHOS) for (const th of ['light', 'dark']) for (const lang of ['es', 'en']) { if (lang === 'en' && ![320, 390, 440].includes(w)) continue; casos++; const k = `${w} ${th} ${lang}`;
    const [ctx, pg] = await nueva(w, th, lang); try {
      const L = await pg.evaluate(LEER); if (!L) { fallas.push(`${k}: no está la bienvenida`); continue; }
      if (L.casa) fallas.push(`${k}: la casa se ve`); if (!L.cielo) { fallas.push(`${k}: no hay cielo`); continue; }
      if (L.linea.length !== 33 || new Set(L.linea).size !== 33) fallas.push(`${k}: la línea trae ${L.linea.length} piezas (${new Set(L.linea).size} distintas)`);
      if (L.linea.includes('colchon')) fallas.push(`${k}: está el colchón`);
      if (L.linea.includes('domino')) fallas.push(`${k}: está el dominó`);
      if (L.cola.some((p, i) => p !== L.linea[i])) fallas.push(`${k}: la cola no repite los primeros`);
      if (!prioridad(L.linea)) fallas.push(`${k}: cuadro en ${L.linea.indexOf('cuadro') + 1} y perrita en ${L.linea.indexOf('perrita') + 1}`);
      // c. tamaños y separación (en la pista, sin el vaivén; el vaivén lo cuenta el hueco de la maqueta)
      const real = await pg.evaluate(() => [...document.querySelectorAll('#view .fl-copia:not(.fl-cola) .fl-obj')].map(o => o.getBoundingClientRect().width / (parseFloat(o.style.width) || 1)));
      L.piezas.forEach((p, i) => { const esc = real[i] || 1; if (p.w * esc > p.nat[0] / 3 + 0.5) fallas.push(`${k}: ${p.p} a ${(p.w * esc).toFixed(1)} px (natural ${p.nat[0]})`); });
      const rot = p => { const r = p.g * Math.PI / 180; const W = p.w * Math.cos(r) + p.h * Math.sin(r); return [p.l + p.w / 2 - W / 2, p.l + p.w / 2 + W / 2]; };
      for (let i = 1; i < L.piezas.length; i++) { const a = rot(L.piezas[i - 1]), b = rot(L.piezas[i]); if (b[0] - a[1] < 10 - 0.01) fallas.push(`${k}: ${L.piezas[i - 1].p} y ${L.piezas[i].p} a ${(b[0] - a[1]).toFixed(1)} px`); }
      if (FALLA === '' ) {} // (FALLA=1 escala con transform: lo mide «real»)
      // d. textos
      for (const x of L.T) { if (!x.ok) fallas.push(`${k}: ${x.q} no dice ${x.k}`); if (!x.vis) fallas.push(`${k}: ${x.q} no se ve`);
        if (x.box && (x.box.x < -0.5 || x.box.r > L.W + 0.5)) fallas.push(`${k}: ${x.q} se sale de lado`); }
      for (let i = 1; i < L.T.length; i++) { const a = L.T[i - 1].box, b = L.T[i].box; if (a && b && b.y < a.b - 0.5) fallas.push(`${k}: ${L.T[i].q} tapa o va antes de ${L.T[i - 1].q}`); }
      for (const q of ['[data-action=onb-next]', '[data-action=onb-demo]']) { const b = L.T.find(x => x.q === q).box; if (!b || b.b > L.H + 0.5 || b.y < 0) fallas.push(`${k}: ${q} no está entero a la vista (${b && b.y.toFixed(0)}–${b && b.b.toFixed(0)} de ${L.H})`); if (b && b.h < 44) fallas.push(`${k}: ${q} mide ${b.h}`); }
      const lead = L.T[1].box, prom = L.T[2].box; if (L.cielo.y < lead.b - 0.5 || L.cielo.b > prom.y + 0.5) fallas.push(`${k}: el cielo no queda entre la bajada y la frase`);
      if (L.cielo.h < 60) fallas.push(`${k}: el cielo mide ${L.cielo.h.toFixed(0)} px`);
      await pg.evaluate(() => { document.getAnimations().forEach(a => a.pause()); });
      for (const x of L.T) { if (!x.box || /onb-next|onb-demo/.test(x.q)) continue; const png = await pg.screenshot({ clip: { x: Math.max(0, x.box.x), y: Math.max(0, x.box.y), width: Math.min(x.box.w, L.W - Math.max(0, x.box.x)), height: Math.min(x.box.h, L.H - Math.max(0, x.box.y)) } });
        const f = await pg.evaluate(FONDO, png.toString('base64')); const r = ratio(x.c, f); if (r < 4.5) fallas.push(`${k}: ${x.q} a ${r.toFixed(2)}:1 de su fondo`); }
      // e. tema e idioma no cambian el orden
      const o1 = L.orden.join(); await pg.click('[data-action=theme]'); await pg.waitForTimeout(300); await pg.click('#langPill'); await pg.waitForTimeout(300);
      if ((await pg.evaluate(() => window.__v8Flota.orden.join())) !== o1) fallas.push(`${k}: cambiar tema o idioma cambió el orden`);
      if (await pg.evaluate(() => document.querySelectorAll('#view .fl-cielo').length) !== 1) fallas.push(`${k}: más de un cielo después de cambiar tema e idioma`);
      // f. la salida
      if (w === 390 || w === 320 || w === 440) {
        const cx = await pg.evaluate(() => [...document.querySelectorAll('#view .fl-obj')].filter(o => { const r = o.getBoundingClientRect(); return r.right > 0 && r.left < innerWidth; }).map(o => { const r = o.getBoundingClientRect(); return [o.firstChild.dataset.arte + (o.firstChild.dataset.cola ? '·' : ''), (r.left + r.right) / 2]; }));
        await pg.click('#view [data-action=onb-next]'); await pg.waitForTimeout(150);
        const m = await pg.evaluate(() => ({ step: onbStep, sal: [...document.querySelectorAll('#view .fl-obj[data-salida]')].map(o => [o.firstChild.dataset.arte + (o.firstChild.dataset.cola ? '·' : ''), o.dataset.salida, parseFloat(o.style.getPropertyValue('--sx'))]) }));
        if (m.step !== 0) fallas.push(`${k}: a los 150 ms ya no está la bienvenida`);
        for (const [p, c] of cx) { const s = m.sal.find(x => x[0] === p); if (!s) { fallas.push(`${k}: ${p} no sale`); continue; } const lado = c < L.W / 2 ? 'izquierda' : 'derecha'; if (s[1] !== lado || (lado === 'izquierda') !== (s[2] < 0)) fallas.push(`${k}: ${p} sale por la ${s[1]} (centro en ${c.toFixed(0)})`); }
        await pg.evaluate(() => { const b = document.querySelector('#view [data-action=onb-next]'); if (b) b.click(); }); // segundo toque
        await pg.waitForTimeout(900); const st = await pg.evaluate(() => onbStep); if (st !== 1) fallas.push(`${k}: después de «Empezar» y un segundo toque, paso ${st} (se esperaba 1)`);
        await pg.goBack().catch(() => {}); await pg.waitForTimeout(700);
        const v = await pg.evaluate(() => ({ step: onbStep, orden: (window.__v8Flota || {}).orden, n: document.querySelectorAll('#view .fl-cielo').length, sal: document.querySelectorAll('#view .fl-obj[data-salida]').length }));
        if (v.step !== 0 || v.n !== 1 || v.sal || (v.orden || []).join() !== o1) fallas.push(`${k}: atrás no vuelve a la línea de antes (${JSON.stringify({ step: v.step, n: v.n, sal: v.sal })})`); }
      if (pg.__err.length) fallas.push(`${k}: errores ${[...new Set(pg.__err)].join(' | ')}`);
    } catch (e) { fallas.push(`${k}: no se pudo medir: ${String(e.message).split('\n')[0]}`); } await ctx.close(); }
  // b y e con semillas; dos cargas sin semilla
  for (let s = 1; s <= 40; s++) { casos++; const [ctx, pg] = await nueva(390, 'dark', 'es', { semilla: s }); const o = await pg.evaluate(() => (window.__v8Flota || {}).orden || []); if (o.length !== 33 || o.includes('domino') || !prioridad(o)) fallas.push(`semilla ${s}: cuadro ${o.indexOf('cuadro') + 1}, perrita ${o.indexOf('perrita') + 1} (${o.length})`); await ctx.close(); }
  casos++; let dist = false; for (let i = 0; i < 2 && !dist; i++) { const os = []; for (let j = 0; j < 2; j++) { const [ctx, pg] = await nueva(390, 'light', 'es'); os.push(await pg.evaluate(() => ((window.__v8Flota || {}).orden || []).join())); await ctx.close(); } dist = os[0] && os[0] !== os[1]; }
  if (!dist) fallas.push('dos cargas sin semilla dieron el mismo orden');
  // g. reducir movimiento
  for (const w of [320, 390]) { casos++; const [ctx, pg] = await nueva(w, 'dark', 'es', { reduce: true }); const L = await pg.evaluate(LEER);
    if (!L || !L.cielo) fallas.push(`${w} reducir: no hay cielo`); else if (L.anim !== 'none') fallas.push(`${w} reducir: la línea se mueve (${L.anim})`);
    const img = await pg.evaluate(() => { const i = document.querySelector('#view .fl-obj img'); return i ? getComputedStyle(i).animationName : 'x'; }); if (img !== 'none') fallas.push(`${w} reducir: las piezas se mecen`);
    await pg.click('#view [data-action=onb-next]'); await pg.waitForTimeout(120); if (await pg.evaluate(() => onbStep) !== 1) fallas.push(`${w} reducir: «Empezar» no avanza enseguida`);
    if (pg.__err.length) fallas.push(`${w} reducir: errores ${pg.__err.join(' | ')}`); await ctx.close(); }
  await br.close();
  console.log(`${casos} casos · ${fallas.length} fallas`); fallas.slice(0, 60).forEach(f => console.log('FALLA ' + f)); process.exit(fallas.length ? 1 : 0); })();
