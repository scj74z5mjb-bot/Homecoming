// spec 6v8.79 (punto 4 de la revisión de la v8; Wil 24 nov 22:25:18Z «démosle antes de la beta»): el rótulo del número grande va arriba del número en las
// cuatro pestañas (capa v8/css/72-rotulo-arriba.css, la regla de la maqueta de Diseño puntos-456/maqueta2/m4.cjs). Por los toques a cada pestaña (Hoy es la
// de entrada; Deudas, Tu plata y Progreso por la barra de abajo), con los datos de la galería (solo se leen). En cada pestaña, con la capa prendida y apagada
// (<html data-rot-abajo>) en la misma página: el rótulo arriba del número y debajo con la capa apagada (control); 12 px (±1) del rótulo al número; mismo
// número, mismo rótulo y mismo alto del bloque (±1) que con la capa apagada; nada encimado en el bloque; nada fuera de la pantalla; sin errores de consola.
// Donde no hay número grande o el rótulo no se ve, se pide que nada cambie. Cada pestaña tiene que tener al menos un caso con el rótulo visible.
// Uso, desde pruebas/: CHROME=… NODE_PATH=$(npm root -g) node v8/rotulo-arriba.cjs   (APP=otra/index.html). MUTANTE=1 (la capa apagada): tiene que fallar.
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
const GAL = path.join(__dirname, '..', 'galeria-v8'); const RELOJ = require(path.join(GAL, 'comun.cjs')).RELOJ;
const MUT = process.env.MUTANTE || '';
const CASOS = [];
for (const W of [440, 390, 320]) { for (const e of ['pro', 'no-alcanza', 'sin-datos', 'terminadas', 'muchas-deudas', 'ingles']) CASOS.push([e, 'dark', W]); for (const e of ['pro', 'ingles']) CASOS.push([e, 'light', W]); }
const fallas = []; let casos = 0; const ok = (c, m) => { casos++; if (!c) fallas.push(m); }; const vistos = { today: 0, debts: 0, savings: 0, progress: 0 };
const MEDIR = () => { const R = x => { const q = x.getBoundingClientRect(); return [q.left, q.top, q.width, q.height]; };
  const h = [...document.querySelectorAll('#view .pila-body, #view .fr-body, #view #jarHero')].find(x => x.checkVisibility() && x.querySelector(':scope > .big'));
  const o = { vw: innerWidth, sw: document.documentElement.scrollWidth, heroe: !!h }; if (!h) return o;
  const big = h.querySelector(':scope > .big'), rot = h.querySelector(':scope > .eyebrow') || (h.id === 'jarHero' ? h.querySelector(':scope > .big + .body') : null);
  o.num = big.innerText.trim(); o.rnum = R(big); o.rh = R(h); o.rot = rot && rot.checkVisibility() && rot.getBoundingClientRect().height > 0 ? rot.innerText.trim() : null; o.rrot = o.rot ? R(rot) : null;
  const H = [...h.children].filter(x => x.checkVisibility() && getComputedStyle(x).position !== 'absolute' && x.getBoundingClientRect().height > 0).map(x => R(x)).sort((a, b) => a[1] - b[1]);
  o.encima = H.some((r, i) => i > 0 && r[1] < H[i - 1][1] + H[i - 1][3] - 1); o.dentro = H.every(r => r[0] >= -0.5 && r[0] + r[2] <= innerWidth + 0.5); return o; };
(async () => {
  const br = await chromium.launch({ executablePath: process.env.CHROME || undefined });
  for (const [est, tema, W] of CASOS) {
    const S0 = JSON.parse(fs.readFileSync(path.join(GAL, 'datos', est + '.json'), 'utf8')).S; S0.theme = tema;
    const ctx = await br.newContext({ viewport: { width: W, height: W === 320 ? 568 : W === 390 ? 844 : 956 }, colorScheme: tema, serviceWorkers: 'block', reducedMotion: 'reduce', locale: 'es-CR', timezoneId: 'America/Costa_Rica', hasTouch: true, isMobile: true });
    await ctx.addInitScript(s => { try { if (!sessionStorage.getItem('f')) { sessionStorage.setItem('f', '1'); localStorage.clear(); localStorage.setItem('homecoming.v7.proto', s); } } catch (e) {} }, JSON.stringify(S0));
    const pg = await ctx.newPage(), err = []; pg.on('pageerror', e => err.push(String(e).slice(0, 160))); pg.on('console', m => { if (m.type() === 'error' && !/Failed to load resource/.test(m.text())) err.push(m.text().slice(0, 160)); });
    await pg.clock.setFixedTime(new Date(RELOJ)); await pg.goto('file://' + APP); await pg.waitForTimeout(1300); await pg.addStyleTag({ content: '#toast{display:none!important}' });
    for (let i = 0; i < 4; i++) { const sk = pg.locator('[data-action="tour-skip"]').filter({ visible: true }); if (!(await sk.count())) break; await sk.first().click(); await pg.waitForTimeout(600); }
    if (MUT === '1') await pg.evaluate(() => document.documentElement.setAttribute('data-rot-abajo', ''));
    for (const tb of ['today', 'debts', 'savings', 'progress']) {
      const k = `${est} ${tema} ${W} ${tb}`;
      if (tb !== 'today') { const n = pg.locator(`nav [data-action=tab][data-tab=${tb}]`).filter({ visible: true }); ok(await n.count(), `${k}: no está la pestaña en la barra`); if (!(await n.count())) continue; await n.first().tap(); await pg.waitForTimeout(1500); }
      await pg.evaluate(() => { scrollTo(0, 0); try { document.getAnimations().forEach(a => { try { a.finish(); } catch (e) {} }); } catch (e) {} }); await pg.waitForTimeout(200);
      const on = await pg.evaluate(MEDIR);
      const tenia = await pg.evaluate(() => document.documentElement.hasAttribute('data-rot-abajo')); await pg.evaluate(() => document.documentElement.setAttribute('data-rot-abajo', '')); await pg.waitForTimeout(150);
      const off = await pg.evaluate(MEDIR); if (!tenia) await pg.evaluate(() => document.documentElement.removeAttribute('data-rot-abajo')); await pg.waitForTimeout(100);
      ok(on.sw <= on.vw, `${k}: la página se sale de lo ancho (${on.sw} > ${on.vw})`);
      ok(on.heroe === off.heroe, `${k}: el bloque del número aparece con una y no con la otra`);
      if (!on.heroe) continue;
      ok(on.num === off.num && on.rot === off.rot, `${k}: cambió el texto: «${on.num}»/«${on.rot}» contra «${off.num}»/«${off.rot}»`);
      ok(Math.abs(on.rh[3] - off.rh[3]) <= 1, `${k}: el alto del bloque cambió de ${off.rh[3].toFixed(1)} a ${on.rh[3].toFixed(1)}`);
      ok(!on.encima && on.dentro, `${k}: piezas del bloque encimadas o fuera de la pantalla`);
      if (!on.rrot) continue; vistos[tb]++;
      ok(off.rrot[1] >= off.rnum[1] + off.rnum[3] - 1, `${k}: control: con la capa apagada el rótulo no queda debajo del número`);
      ok(on.rrot[1] + on.rrot[3] <= on.rnum[1] + 1, `${k}: el rótulo «${on.rot}» no queda arriba del número «${on.num}»`);
      const gap = on.rnum[1] - (on.rrot[1] + on.rrot[3]); ok(Math.abs(gap - 12) <= 1, `${k}: del rótulo al número hay ${gap.toFixed(1)} px (espera 12)`);
    }
    ok(err.length === 0, `${est} ${tema} ${W}: consola ${err.slice(0, 2).join(' / ')}`);
    await ctx.close();
  }
  await br.close();
  for (const tb in vistos) ok(vistos[tb] > 0, `${tb}: ningún caso con el rótulo visible (la prueba no mide esa pestaña)`);
  console.log(`${casos - fallas.length} de ${casos} comprobaciones pasan` + (MUT ? ` (MUTANTE=${MUT})` : '') + ' · con rótulo visible: ' + JSON.stringify(vistos));
  fallas.slice(0, 25).forEach(f => console.log(' - ' + f)); process.exit(fallas.length ? 1 : 0);
})().catch(e => { console.log('ERR', String(e && e.stack || e).slice(0, 700)); process.exit(1); });
