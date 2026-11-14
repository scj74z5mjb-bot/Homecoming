// spec 6v8.1 fila 30 (PASE fila 30, ICONO-B) · el logo con la pieza volteada y el pellizco en la barra. Sale con 1 si algo falla.
// 9 anchos, día y noche. Mide:
//  a. la marca de arriba (.brand i) en la bienvenida (primera pantalla y el nombre), en Hoy y en Ajustes: barra 12 × 30 con radios 3 3 6 3,
//     pieza 12 × 18 en 12,12 con radios 3 8 3 3; los colores y el tamaño de la marca, los de antes (BASE=, la app sin este cambio, si se da);
//  b. la marca grande de la página dos de «Tus horas»: la misma forma por k (alto 30·k; 165 px, o 120 a menos de 375 de ancho, o lo que quepa);
//  c. los íconos -v3 son los de Diseño (mismos bytes que en DISENO=, si la carpeta está) y CACHE de sw.js ya no es el de la vista 1.
// Uso (desde pruebas/): node v8/logo.cjs   (APP=ruta; BASE=ruta a la versión anterior para comparar colores; ANCHOS=320,390)
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs'); const crypto = require('crypto');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
const BASE = process.env.BASE || '';
const DISENO = process.env.DISENO || '/mnt/project-files/diseno/v8-piloto/tanda4/revelacion/pagina-marca/iconos-barra';
const ALTO = { 320: 568, 360: 780, 375: 812, 390: 844, 393: 852, 402: 874, 414: 896, 430: 932, 440: 956 };
const ANCHOS = (process.env.ANCHOS || '320,360,375,390,393,402,414,430,440').split(',').map(Number);
const PALO = [3, 3, 6, 3], PTA = [3, 8, 3, 3];
const LEER = () => { const i = document.querySelector('header .brand i, .brand-bar .brand i'); if (!i) return null; const r = i.getBoundingClientRect();
  const p = sel => { const c = getComputedStyle(i, sel); return { w: parseFloat(c.width), h: parseFloat(c.height), l: parseFloat(c.left), t: parseFloat(c.top), bg: c.backgroundColor,
    r: ['borderTopLeftRadius', 'borderTopRightRadius', 'borderBottomRightRadius', 'borderBottomLeftRadius'].map(k => parseFloat(c[k])) }; };
  return { w: r.width, h: r.height, palo: p('::before'), pta: p('::after') }; };
const GRANDE = () => { const m = document.querySelector('#view section.th .th-marca'); if (!m) return null; const r = m.getBoundingClientRect();
  const p = sel => { const e = m.querySelector(sel), c = getComputedStyle(e), b = e.getBoundingClientRect(); return { w: b.width, h: b.height, l: b.left - r.left, t: b.top - r.top,
    r: ['borderTopLeftRadius', 'borderTopRightRadius', 'borderBottomRightRadius', 'borderBottomLeftRadius'].map(k => parseFloat(c[k])) }; };
  return { w: r.width, h: r.height, palo: p('.th-palo'), pta: p('.th-pta') }; };
const cerca = (a, b, t = .6) => Math.abs(a - b) <= t;
(async () => { const br = await chromium.launch({ executablePath: process.env.CHROME || undefined }); const fallas = []; let casos = 0;
  const abrir = async (app, w, th) => { const ctx = await br.newContext({ viewport: { width: w, height: ALTO[w] }, serviceWorkers: 'block' }); const pg = await ctx.newPage(); pg.__err = [];
    pg.on('pageerror', e => pg.__err.push(String(e.message).slice(0, 150)));
    await pg.goto('file://' + app); await pg.waitForFunction(() => typeof render === 'function', null, { timeout: 20000 }); await pg.evaluate(th => { S.theme = th; applyTheme(); render(); }, th); return [ctx, pg]; };
  const pantallas = [['bienvenida', () => { onbStep = 0; render(); }], ['nombre', () => { onbStep = 1; render(); }], ['hoy', () => { loadDemo('base'); S.toured = true; tab = 'today'; save(); applyTheme(); render(); }],
    ['ajustes', () => { const b = document.querySelector('header [data-action=settings]'); if (b) b.click(); }]];
  for (const w of ANCHOS) for (const th of ['light', 'dark']) { const k0 = `${w} ${th}`; casos++;
    const [ctx, pg] = await abrir(APP, w, th); let ref = null, rctx = null;
    try {
      if (BASE) { const [c2, p2] = await abrir(BASE, w, th); rctx = c2; ref = {}; for (const [n, f] of pantallas) { await p2.evaluate(f).catch(() => {}); await p2.waitForTimeout(250); ref[n] = await p2.evaluate(LEER); } }
      for (const [n, f] of pantallas) { const k = `${k0} ${n}`;
        await pg.evaluate(f).catch(e => fallas.push(`${k}: ${String(e.message).split('\n')[0]}`)); await pg.waitForTimeout(250); const x = await pg.evaluate(LEER);
        if (!x) { fallas.push(`${k}: no está la marca de arriba`); continue; }
        if (x.palo.r.some((v, i) => !cerca(v, PALO[i], .05))) fallas.push(`${k}: barra con radios ${x.palo.r.join(' ')} (spec ${PALO.join(' ')})`);
        if (x.pta.r.some((v, i) => !cerca(v, PTA[i], .05))) fallas.push(`${k}: pieza con radios ${x.pta.r.join(' ')} (spec ${PTA.join(' ')})`);
        if (!cerca(x.palo.w, 12, .05) || !cerca(x.palo.h, 30, .05) || !cerca(x.pta.w, 12, .05) || !cerca(x.pta.h, 18, .05) || !cerca(x.pta.l, 12, .05) || !cerca(x.pta.t, 12, .05)) fallas.push(`${k}: medidas ${JSON.stringify([x.palo.w, x.palo.h, x.pta.w, x.pta.h, x.pta.l, x.pta.t])}`);
        const a = ref && ref[n]; if (a && (a.palo.bg !== x.palo.bg || a.pta.bg !== x.pta.bg || !cerca(a.w, x.w, .05) || !cerca(a.h, x.h, .05))) fallas.push(`${k}: color o tamaño distinto de antes (${a.palo.bg}/${a.pta.bg} → ${x.palo.bg}/${x.pta.bg})`);
      }
      // la marca grande
      const [c3, p3] = await abrir(APP, w, th);
      await p3.evaluate(() => { Object.assign(onbData, { debt: 500000, sal: 2883340, hw: 40, name: '' }); onbStep = 6; render(); }); await p3.waitForTimeout(300);
      const hay = await p3.evaluate(() => !!document.querySelector('[data-action=th-sig]'));
      if (!hay) fallas.push(`${k0}: no está «Tus horas» en dos páginas`);
      else { await p3.click('[data-action=th-sig]'); await p3.click('[data-action=th-sig]'); await p3.waitForTimeout(1300); const g = await p3.evaluate(GRANDE); const kk = g.h / 30, tope = w < 375 ? 120 : 165;
        if (g.h > tope + .5 || g.h < 48) fallas.push(`${k0} grande: alto ${g.h.toFixed(1)} (tope ${tope})`);
        if (g.palo.r.some((v, i) => !cerca(v, PALO[i] * kk, .6))) fallas.push(`${k0} grande: barra con radios ${g.palo.r.map(v => v.toFixed(1)).join(' ')} (spec ${PALO.map(v => (v * kk).toFixed(1)).join(' ')})`);
        if (g.pta.r.some((v, i) => !cerca(v, PTA[i] * kk, .6))) fallas.push(`${k0} grande: pieza con radios ${g.pta.r.map(v => v.toFixed(1)).join(' ')} (spec ${PTA.map(v => (v * kk).toFixed(1)).join(' ')})`);
        if (!cerca(g.palo.w, 12 * kk) || !cerca(g.palo.h, 30 * kk) || !cerca(g.pta.w, 12 * kk) || !cerca(g.pta.h, 18 * kk) || !cerca(g.pta.l, 12 * kk) || !cerca(g.pta.t, 12 * kk)) fallas.push(`${k0} grande: medidas fuera de proporción`); }
      await c3.close();
      if (pg.__err.length) fallas.push(`${k0}: consola: ${pg.__err.join(' | ')}`);
    } catch (e) { fallas.push(`${k0}: ${String(e.message).split('\n')[0]}`); } finally { await ctx.close(); if (rctx) await rctx.close(); } }
  await br.close();
  // los íconos y el caché
  const dir = path.dirname(APP), md5 = f => crypto.createHash('md5').update(fs.readFileSync(f)).digest('hex');
  for (const n of ['icon-180-v3', 'icon-192-v3', 'icon-512-v3', 'icon-maskable-512-v3']) { const f = path.join(dir, 'icons', n + '.png');
    if (!fs.existsSync(f)) { fallas.push(`ícono: falta ${n}.png`); continue; }
    if (fs.existsSync(DISENO)) { const d = path.join(DISENO, n + '.png'); if (!fs.existsSync(d) || md5(d) !== md5(f)) fallas.push(`ícono: ${n}.png no es el de Diseño`); } }
  const cache = (fs.readFileSync(path.join(dir, 'sw.js'), 'utf8').match(/const CACHE='([^']+)'/) || [])[1];
  if (!cache || cache === 'homecoming-v8.0-vista1') fallas.push(`sw.js: CACHE sigue en ${cache}`);
  console.log(`${casos} casos · ${fallas.length} fallas${fs.existsSync(DISENO) ? '' : ' (sin la carpeta de Diseño: no se compararon los bytes de los íconos)'}`); fallas.forEach(f => console.log('FALLA ' + f)); process.exit(fallas.length ? 1 : 0); })();
