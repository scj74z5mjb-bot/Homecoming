// spec 6v8.12 (PASE fila 27; votos de Wil 14 nov 08:36:54Z a 08:38:05Z): íconos del juego por lugar.
// 1 mapa en la tarjeta «Armá tu plan» (82 px, caja 96 × 72); 2 primer paso de Armá tu plan sin dibujo; 3 consejo de «Ya pagué» sin dibujo;
// 4 «Logro nuevo» con el tarrito del juego quieto (26 × 36); 5 y 6 (álbum y sticker) iguales a antes. Los bytes del ícono se comparan con el juego.
// Uso (desde pruebas/): NODE_PATH=$(npm root -g) node v8/iconos.cjs   · APP= · ANCHOS=440 · SHOTS=carpeta guarda capturas · MUTANTE=1 apaga la capa (tiene que fallar)
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
const CHROME = process.env.CHROME || '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome';
const ANCHOS = (process.env.ANCHOS || '440,390,320').split(',').map(Number);
const SHOTS = process.env.SHOTS;
const fallas = []; let casos = 0;
const ok = (c, m) => { casos++; if (!c) fallas.push(m); };
const b64 = s => (String(s || '').match(/base64,(.*)$/) || [])[1] || '';

async function pagina(ctx, th) {
  const pg = await ctx.newPage(); pg.__err = []; pg.on('pageerror', e => pg.__err.push(String(e.message).slice(0, 160)));
  await pg.clock.setFixedTime(new Date('2026-11-11T10:00:00-06:00'));
  await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof loadDemo === 'function');
  if (process.env.MUTANTE === '1') await pg.evaluate(() => { window.__v8Iconos = false; document.documentElement.classList.add('v8-iconos-off'); });
  await pg.evaluate(t => { S.theme = t; save(true); applyTheme(); }, th);
  return pg;
}
const foto = async (pg, n) => { if (SHOTS) { fs.mkdirSync(SHOTS, { recursive: true }); await pg.screenshot({ path: path.join(SHOTS, n + '.png') }); } };
const visible = e => { if (!e) return false; const r = e.getBoundingClientRect(), s = getComputedStyle(e); return r.width > 1 && r.height > 1 && s.display !== 'none' && s.visibility !== 'hidden'; };

(async () => {
  if (!fs.existsSync(APP)) { console.log('no está ' + APP); process.exit(1); }
  const br = await chromium.launch({ executablePath: CHROME });
  for (const w of ANCHOS) for (const th of ['light', 'dark']) {
    const caso = `${w} ${th}`;
    const ctx = await br.newContext({ viewport: { width: w, height: w === 440 ? 956 : 844 }, serviceWorkers: 'block', reducedMotion: 'reduce' });
    const pg = await pagina(ctx, th);
    const ARTE = await pg.evaluate(() => ({ mapa: (window.__V8_FLOTA_ARTE || {}).mapa, tarrito: (window.__V8_FLOTA_ARTE || {}).tarrito, nat: window.__V8_FLOTA_NAT || {} }));
    ok(!!ARTE.mapa && !!ARTE.tarrito, `${caso}: no están los íconos del juego`);
    // 1 · la tarjeta «Armá tu plan» en Deudas
    const b = await pg.evaluate(async () => { wiz = null; loadDemo('base'); S.toured = true; S.planDone = false; save(true); tab = 'debts'; render(); await new Promise(r => setTimeout(r, 60));   // el observador pone el ícono después de pintar
      const c = document.querySelector('#wizBanner .card-art'), im = c && c.querySelector('img'); if (!c || !im) return null;
      const rc = c.getBoundingClientRect(), ri = im.getBoundingClientRect();
      return { src: im.src, w: ri.width, h: ri.height, caja: [rc.width, rc.height], dentro: ri.left >= rc.left - .5 && ri.right <= rc.right + .5 && ri.top >= rc.top - .5 && ri.bottom <= rc.bottom + .5, imgs: c.querySelectorAll('img').length }; });
    ok(!!b, `${caso}: no está la tarjeta «Armá tu plan» con su dibujo`);
    if (b) {
      ok(b64(b.src) === ARTE.mapa, `${caso} 1: el dibujo de la tarjeta no es el mapa del juego`);
      ok(Math.abs(b.w - 82) < .6, `${caso} 1: el mapa mide ${b.w.toFixed(1)} px de ancho, se esperaban 82`);
      ok(Math.round(b.caja[0]) === 96 && Math.round(b.caja[1]) === 72, `${caso} 1: la caja mide ${b.caja.map(Math.round).join(' × ')}, se esperaba 96 × 72`);
      ok(b.dentro, `${caso} 1: el mapa se sale de su caja`);
      ok(ARTE.nat.mapa && b.w <= ARTE.nat.mapa[0] / 3 + .5, `${caso} 1: el mapa pasa de un tercio de su ancho natural`);
      ok(b.imgs === 1, `${caso} 1: la caja tiene ${b.imgs} imágenes`);
    }
    await pg.evaluate(() => document.querySelector('#wizBanner') && document.querySelector('#wizBanner').scrollIntoView({ block: 'center' })); await foto(pg, `${caso.replace(' ', '-')}-1-tarjeta`);
    // 2 · primer paso de Armá tu plan
    const p1 = await pg.evaluate(async () => { wizOpen(); await new Promise(r => setTimeout(r, 900)); const s = document.querySelector('#view>section.onb.wiz'); if (!s) return null;
      const a = s.querySelector('.onb-art'), vis = e => { if (!e) return false; const r = e.getBoundingClientRect(), c = getComputedStyle(e); return r.width > 1 && r.height > 1 && c.display !== 'none' && c.visibility !== 'hidden'; };
      const botones = [...s.querySelectorAll('button')].filter(vis).map(x => { const r = x.getBoundingClientRect(); return r.left >= -.5 && r.right <= innerWidth + .5 && r.bottom <= document.documentElement.scrollHeight; });
      return { hay: !!a, vis: vis(a), h1: vis(s.querySelector('h1')), botones, ancho: document.documentElement.scrollWidth, paso: wiz && wiz.step };
    });
    ok(!!p1, `${caso} 2: Armá tu plan no abrió`);
    if (p1) { ok(!p1.vis, `${caso} 2: el primer paso de Armá tu plan todavía tiene dibujo`); ok(p1.h1 && p1.botones.length && p1.botones.every(Boolean), `${caso} 2: el título o los botones del primer paso no se ven bien`); ok(p1.ancho <= w, `${caso} 2: la página es más ancha que la pantalla`); }
    await foto(pg, `${caso.replace(' ', '-')}-2-paso1`);
    await pg.evaluate(() => { try { wizClose ? wizClose() : null; } catch (e) {} wiz = null; tab = 'today'; render(); });
    // 3 · el consejo después de «Ya pagué»
    const pg3 = await pagina(ctx, th);
    await pg3.evaluate(() => { wiz = null; loadDemo('base'); S.toured = true; save(true); tab = 'today'; render(); }); await pg3.waitForTimeout(500);
    let p3 = null;
    try { await pg3.click('#view [data-action=pay] >> nth=0', { timeout: 4000 }); await pg3.waitForTimeout(1200); await pg3.click('#sheet.open [data-action=pay-confirm] >> nth=0', { timeout: 4000 }); await pg3.waitForTimeout(1500);
      p3 = await pg3.evaluate(() => { const c = document.getElementById('tipCard'); if (!c) return null; const a = c.querySelector('.card-art'), r = a && a.getBoundingClientRect();
        const body = c.querySelector('.body'), rb = body && body.getBoundingClientRect();
        return { art: !!a && r.width > 1 && r.height > 1 && getComputedStyle(a).display !== 'none', texto: !!body && rb.width > 40 && rb.right <= innerWidth + .5 }; });
    } catch (e) { p3 = { error: String(e.message).slice(0, 120) }; }
    ok(p3 && !p3.error, `${caso} 3: no salió el consejo de «Ya pagué» (${p3 && p3.error})`);
    if (p3 && !p3.error) { ok(!p3.art, `${caso} 3: el consejo de «Ya pagué» todavía tiene dibujo`); ok(p3.texto, `${caso} 3: el texto del consejo no se ve bien`); }
    await pg3.evaluate(() => { const c = document.getElementById('tipCard'); if (c) c.scrollIntoView({ block: 'center' }); }); await foto(pg3, `${caso.replace(' ', '-')}-3-consejo`);
    // 4 · «Logro nuevo»
    const pg4 = await pagina(ctx, th);
    await pg4.evaluate(() => { wiz = null; S.ach = {}; loadDemo('base'); S.toured = true; save(true); tab = 'today'; render(); });
    let p4 = null;
    try { await pg4.waitForSelector('#toast.ach.on', { timeout: 6000 });
      p4 = await pg4.evaluate(() => { const j = document.querySelector('#toast .ach-jar'), ims = j ? [...j.querySelectorAll('img')] : [], r = j && j.getBoundingClientRect();
        return { srcs: ims.map(i => i.src.slice(0, 40) + '|' + (i.src.match(/base64,(.*)$/) || [])[1]), n: ims.length, caja: r ? [r.width, r.height] : null,
          dentro: ims.every(i => { const q = i.getBoundingClientRect(); return q.left >= r.left - .5 && q.right <= r.right + .5 && q.top >= r.top - .5 && q.bottom <= r.bottom + .5; }) }; });
    } catch (e) { p4 = { error: String(e.message).slice(0, 120) }; }
    ok(p4 && !p4.error, `${caso} 4: no salió «Logro nuevo» (${p4 && p4.error})`);
    if (p4 && !p4.error) {
      ok(p4.n === 1 && p4.srcs[0].split('|')[1] === ARTE.tarrito, `${caso} 4: el aviso no lleva el tarrito del juego (${p4.n} imágenes)`);
      ok(p4.caja && Math.round(p4.caja[0]) === 26 && Math.round(p4.caja[1]) === 36, `${caso} 4: la caja del tarrito mide ${p4.caja && p4.caja.map(Math.round).join(' × ')}`);
      ok(p4.dentro, `${caso} 4: el tarrito se sale de su caja`);
    }
    await foto(pg4, `${caso.replace(' ', '-')}-4-aviso`);
    // 5 y 6 · el álbum y el sticker grande: iguales (los dibujos son stickers, no íconos del juego)
    const p5 = await pg4.evaluate(async () => { closeSheet && closeSheet(true); tab = 'progress'; render(); await new Promise(r => setTimeout(r, 500));
      const b = [...document.querySelectorAll('#view [data-action]')].find(x => /logros|achievements/i.test(x.innerText)); if (b) b.click(); await new Promise(r => setTimeout(r, 1200));
      const A = window.__V8_FLOTA_ARTE || {}, todos = new Set(Object.values(A));
      const ims = [...document.querySelectorAll('#sheet.open img')].map(i => (i.src.match(/base64,(.*)$/) || [])[1] || '');
      return { n: ims.length, juego: ims.filter(x => todos.has(x)).length }; });
    ok(p5.n > 0 && p5.juego === 0, `${caso} 5: el álbum cambió (${p5.n} imágenes, ${p5.juego} del juego)`);
    ok(!pg.__err.length && !pg3.__err.length && !pg4.__err.length, `${caso}: errores de consola: ${pg.__err.concat(pg3.__err, pg4.__err).slice(0, 3).join(' | ')}`);
    await ctx.close();
  }
  await br.close();
  console.log(`${casos - fallas.length} de ${casos} · íconos del juego por lugar (spec 6v8.12, PASE fila 27)`);
  for (const f of fallas.slice(0, 20)) console.log(' ✗ ' + f);
  process.exit(fallas.length ? 1 : 0);
})();
