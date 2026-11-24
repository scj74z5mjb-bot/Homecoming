// 6v8.8 diferencia 11 · la franja en los estados sin maqueta: Hoy con todo el mes pagado, Tu plata cuando no alcanza y Tu plata sin lo básico.
// 9 anchos, día y noche, español (inglés a 320, 390 y 440). Mide:
//  a. cada texto de la franja (menos el botón, que tiene su fondo) contra el fondo que tiene detrás en la captura: 4,5:1 o más;
//  b. el orden de arriba abajo: el rótulo, el dato (título o cifra), la frase, el botón (6v8.79, punto 4; antes el dato iba arriba: ROT_ABAJO=1 lo mide así);
//  c. nada se sale de la pantalla y la frase no queda cortada; sin errores de consola.
// Uso (desde pruebas/): node v8/franja-estados.cjs   (APP=ruta; ANCHOS=320,390; FALLA=1 vuelve la tinta oscura y el orden de la v7 → falla)
const { chromium } = require('playwright'); const path = require('path');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
const ALTO = { 320: 568, 360: 780, 375: 812, 390: 844, 393: 852, 402: 874, 414: 896, 430: 932, 440: 956 };
const ANCHOS = (process.env.ANCHOS || '320,360,375,390,393,402,414,430,440').split(',').map(Number);
const FALLA = process.env.FALLA ? '#view .cr-heroe .focus-body,#view .cr-heroe .fr-body>p.body{color:#252B3A!important;order:0!important}#view .cr-heroe .focus-title{order:0!important}' : '';
const ROT_ABAJO = !!process.env.ROT_ABAJO;   // 6v8.79: <html data-rot-abajo> apaga la capa 72 (el rótulo arriba)
const BASE = "S.toured=true;S.tips={today:true,debts:true,money:true,progress:true};S.proTour=0;";
const EST = { 'hoy-todo-pagado': ["loadDemo('base');", 'today', 'focus_done_t'], 'plata-no-alcanza': ["loadDemo('base');S.salary=Math.round(S.salary*0.3);", 'savings', 'mn_short'], 'plata-sin-basico': ["loadDemo('base');S.essentials=0;", 'savings', 'until_need_ess'] };
const lum = ([r, g, b]) => { const f = c => { c /= 255; return c <= 0.03928 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4); }; return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b); };
const ratio = (a, b) => { const x = lum(a), y = lum(b); return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05); };
const LEER = () => { const h = document.querySelector('#view .cr-heroe'); if (!h) return null; const W = innerWidth; const out = [];
  for (const e of h.querySelectorAll('*')) { if (![...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim())) continue; const s = getComputedStyle(e); if (s.display === 'none' || s.visibility === 'hidden') continue;
    const r = e.getBoundingClientRect(); if (!r.width) continue; const rol = e.closest('button') ? 'boton' : e.matches('.big,.focus-title') ? 'dato' : e.matches('.eyebrow') ? 'rotulo' : 'frase';
    out.push({ rol, t: e.textContent.trim().slice(0, 24), c: s.color.match(/\d+(\.\d+)?/g).slice(0, 3).map(Number), x: r.x, y: r.y + scrollY, w: r.width, h: r.height, fuera: r.right > W + 0.5 || r.left < -0.5, cortado: e.clientWidth > 2 && e.scrollWidth > e.clientWidth + 1 && s.overflowX !== 'visible' }); }
  return out; };
// el fondo detrás de un texto: el color más común de su caja en la captura (las letras ocupan menos que el fondo)
const FONDO = png => new Promise(res => { const im = new Image(); im.onload = () => { const c = document.createElement('canvas'); c.width = im.width; c.height = im.height; const x = c.getContext('2d'); x.drawImage(im, 0, 0);
  const d = x.getImageData(0, 0, c.width, c.height).data; const n = {}; let best = null, bn = 0; for (let i = 0; i < d.length; i += 4) { const k = (d[i] >> 2) + ',' + (d[i + 1] >> 2) + ',' + (d[i + 2] >> 2); n[k] = (n[k] || 0) + 1; if (n[k] > bn) { bn = n[k]; best = [d[i], d[i + 1], d[i + 2]]; } } res(best); }; im.src = 'data:image/png;base64,' + png; });
(async () => { const br = await chromium.launch({ executablePath: process.env.CHROME || undefined }); const fallas = []; let casos = 0, peor = 99;
  for (const w of ANCHOS) for (const th of ['light', 'dark']) for (const lang of ['es', 'en']) { if (lang === 'en' && ![320, 390, 440].includes(w)) continue;
    for (const [nom, [js, tb, clave]] of Object.entries(EST)) { casos++; const k = `${w} ${th} ${lang} ${nom}`;
      const ctx = await br.newContext({ viewport: { width: w, height: ALTO[w] }, serviceWorkers: 'block', reducedMotion: 'reduce' }); const pg = await ctx.newPage(); const err = []; pg.on('pageerror', e => err.push(String(e.message).slice(0, 150)));
      try {
        await pg.clock.setFixedTime(new Date('2026-11-11T10:00:00-06:00'));
        await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof loadDemo === 'function', null, { timeout: 20000 });
        await pg.evaluate(([js, th, lang]) => { (0, eval)(js + "S.toured=true;S.tips={today:true,debts:true,money:true,progress:true};S.proTour=0;"); S.theme = th; S.lang = lang; save(true); }, [js, th, lang]);
        await pg.reload(); await pg.waitForFunction(() => typeof render === 'function'); await pg.waitForTimeout(500);
        await pg.addStyleTag({ content: '#toast{display:none!important}' + FALLA });
        if (ROT_ABAJO) await pg.evaluate(() => document.documentElement.setAttribute('data-rot-abajo', ''));
        if (nom === 'hoy-todo-pagado') for (let i = 0; i < 8; i++) { if (!(await pg.locator('#view .focus-card [data-action=pay]').count())) break;
          await pg.click('#view .focus-card [data-action=pay]'); await pg.waitForTimeout(700); await pg.click('[data-action=pay-confirm]'); await pg.waitForTimeout(900); await pg.evaluate(() => closeSheet(true)); await pg.waitForTimeout(500); }
        await pg.evaluate(t => { tab = t; render(); }, tb); await pg.waitForTimeout(1500);
        await pg.evaluate(() => { try { document.getAnimations().forEach(a => { try { a.finish(); } catch (e) {} }); } catch (e) {} });
        const esperado = await pg.evaluate(c => t(c), clave); const L = await pg.evaluate(LEER);
        if (!L) { fallas.push(`${k}: no hay franja`); continue; }
        // desde el punto 4 c de Wil (14 nov), cuando no alcanza «No alcanza por» va en la línea de la franja (.cr-franja > p.lead, fuera de .cr-heroe) y el rótulo se esconde
        const lead = await pg.evaluate(() => { const p = document.querySelector('#view .cr-franja > p.lead'); return p && getComputedStyle(p).display !== 'none' ? p.textContent.trim() : ''; });
        if (!L.some(e => esperado.startsWith(e.t) || e.t.startsWith(esperado.slice(0, 20))) && !(lead && lead.startsWith(esperado.slice(0, 20)))) fallas.push(`${k}: no es el estado (falta «${esperado.slice(0, 30)}»)`);
        for (const e of L) { if (e.fuera) fallas.push(`${k}: «${e.t}» se sale de la pantalla`); if (e.cortado) fallas.push(`${k}: «${e.t}» cortado`);
          if (e.rol === 'boton') continue;
          await pg.evaluate(y => scrollTo(0, Math.max(0, y - 100)), e.y); await pg.waitForTimeout(80); const sy = await pg.evaluate(() => scrollY);
          const png = await pg.screenshot({ clip: { x: Math.max(0, e.x), y: e.y - sy, width: Math.min(e.w, w - Math.max(0, e.x)), height: e.h } });
          const fondo = await pg.evaluate(FONDO, png.toString('base64')); const r = ratio(e.c, fondo); peor = Math.min(peor, r);
          if (r < 4.5) fallas.push(`${k}: «${e.t}» a ${r.toFixed(2)}:1 de su fondo (rgb ${e.c} sobre ${fondo})`); }
        const pos = rol => { const x = L.filter(e => e.rol === rol); return x.length ? Math.min(...x.map(e => e.y)) : null; };
        // 6v8.79 (punto 4, 24 nov): el rótulo va arriba del dato; con ROT_ABAJO=1 (la capa 72 apagada) se mide el orden de antes
        const orden = (ROT_ABAJO ? ['dato', 'rotulo', 'frase', 'boton'] : ['rotulo', 'dato', 'frase', 'boton']).map(r => [r, pos(r)]).filter(([, y]) => y !== null);
        for (let i = 1; i < orden.length; i++) if (orden[i][1] < orden[i - 1][1]) fallas.push(`${k}: «${orden[i][0]}» queda arriba de «${orden[i - 1][0]}»`);
        if (!orden.some(([r]) => r === 'frase') && nom !== 'plata-no-alcanza') fallas.push(`${k}: no se halló la frase`);
      } catch (e) { fallas.push(`${k}: no se pudo medir: ${String(e.message).split('\n')[0]}`); }
      if (err.length) fallas.push(`${k}: errores ${[...new Set(err)].join(' | ')}`); await ctx.close(); } }
  await br.close();
  console.log(`${casos} casos · peor contraste ${peor.toFixed(2)}:1 · ${fallas.length} fallas`); fallas.forEach(f => console.log('FALLA ' + f)); process.exit(fallas.length ? 1 : 0); })();
