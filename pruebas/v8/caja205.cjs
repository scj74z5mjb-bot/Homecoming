// spec 6v8.75 (P205, punto 8; Wil 24 nov 17:10:47Z «Dice qué pasa y qué hacer» y 18:46:49Z «La caja se queda»): cuando el teléfono no pudo guardar,
// la caja roja se queda con save_fail, save_fail_l2, la «×» y «Descargar respaldo». Por los toques (Progreso › «Agregué» › monto › Guardar), con
// localStorage.setItem dando error (la falla es simulada, como en la maqueta de Diseño, despues.cjs OPCION=queda). Pasos:
//  1 la falla: la caja con sus dos líneas, la «×» y el botón; dentro de la pantalla, 16 px a los lados, arriba de la barra; lo de la pantalla cambió y lo guardado no;
//  2 «Descargar respaldo» (el reloj está quieto: el toque llega antes de 1,5 s de la falla): baja el archivo con lo no guardado; la caja sigue y dice backup_done;
//  2b a los 3 s sigue; 3 abrir una hoja la esconde y cerrarla la trae igual (backup_done); 4 otra falla: vuelve save_fail_l2;
//  5 la «×»: se va y no vuelve sola; 6 otra falla la trae; el teléfono vuelve a guardar: la caja se va y sale el aviso de siempre; lo guardado = lo de la pantalla.
// Control: sin falla, el aviso de siempre y ninguna caja. 440/390/320, día y noche, ES y EN. Datos: falta204/pro.json.
// Uso, desde pruebas/: CHROME=… NODE_PATH=$(npm root -g) node v8/caja205.cjs   (APP=otra/index.html). MUTANTE=1 la capa 99 apagada: tiene que fallar.
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
const BASE = JSON.parse(fs.readFileSync(path.join(__dirname, 'falta204', 'pro.json'), 'utf8'));
const MUT = process.env.MUTANTE || '', KEY = 'homecoming.v7.proto';
const TX = { es: { f: 'No se pudo guardar en este teléfono.', l2: 'Si cerrás la app ahora, lo que acabás de hacer se pierde.', bk: 'Descargar respaldo', listo: 'Archivo listo. Guardalo donde lo encontrés.', x: 'Cerrar' },
  en: { f: "Couldn't save on this phone.", l2: "If you close the app now, you'll lose what you just did.", bk: 'Download backup', listo: 'File ready. Keep it somewhere you can find it.', x: 'Close' } };
const fallas = []; let casos = 0; const ok = (c, m) => { casos++; if (!c) fallas.push(m); };

async function abrir(br, { W, tema, lang }) {
  const d = JSON.parse(JSON.stringify(BASE)); d.lang = lang; d.theme = tema;
  const ctx = await br.newContext({ viewport: { width: W, height: W === 320 ? 568 : W === 390 ? 844 : 956 }, colorScheme: tema, serviceWorkers: 'block', reducedMotion: 'reduce', locale: 'es-CR', timezoneId: 'America/Costa_Rica', acceptDownloads: true });
  await ctx.addInitScript(({ v, off }) => { if (!sessionStorage.getItem('f')) { sessionStorage.setItem('f', '1'); localStorage.clear(); localStorage.setItem('homecoming.v7.proto', v); } if (off) window.__v8CajaGuardar = false;
    window.__set = Storage.prototype.setItem; window.__romper = () => { Storage.prototype.setItem = function () { throw new DOMException('lleno', 'QuotaExceededError'); }; }; window.__arreglar = () => { Storage.prototype.setItem = window.__set; };
    const o = URL.createObjectURL.bind(URL); window.__bl = null; URL.createObjectURL = x => { window.__bl = x; return o(x); }; }, { v: JSON.stringify(d), off: MUT === '1' });
  const pg = await ctx.newPage(); pg._err = []; pg.on('pageerror', e => pg._err.push(String(e).slice(0, 200))); pg.on('console', m => { if (m.type() === 'error') pg._err.push(m.text().slice(0, 200)); });
  await pg.clock.setFixedTime(new Date('2026-11-11T10:00:00-06:00'));
  await pg.goto('file://' + APP); await pg.waitForTimeout(1200);
  await pg.locator('nav [data-action=tab][data-tab=progress]').first().click(); await pg.waitForTimeout(800);
  return pg;
}
async function agregar(pg, monto, espera = 2700) {
  const b = pg.locator('#view [data-action=fund][data-k=add]').first(); await b.scrollIntoViewIfNeeded(); await b.click(); await pg.waitForTimeout(700);
  await pg.locator('#sheet.open input').first().fill(String(monto)); await pg.waitForTimeout(150);
  await pg.locator('#sheet.open [data-action=fund-save]').first().click(); await pg.waitForTimeout(espera);
}
const M = () => { const e = document.getElementById('toast'), r = e.getBoundingClientRect(), t1 = e.querySelector('.cg-t'), l2 = e.querySelector('.cg-2'), b = e.querySelector('.cg-b'), x = e.querySelector('.cg-x');
  const nav = [...document.querySelectorAll('nav,.tabs')].filter(n => n.checkVisibility && n.checkVisibility() && n.getBoundingClientRect().height > 30).map(n => n.getBoundingClientRect().top)[0];
  const cs = getComputedStyle(e), vis = e.classList.contains('on') && cs.visibility !== 'hidden' && parseFloat(cs.opacity) > 0.5;
  return { on: e.classList.contains('on'), vis, caja: !!t1, l1: t1 ? [...t1.childNodes].filter(n => n.nodeType === 3).map(n => n.textContent).join('').trim() : e.textContent.trim(), l2: l2 ? l2.textContent.trim() : null,
    bk: b ? b.textContent.trim() : null, x: x ? x.getAttribute('aria-label') : null, xw: x ? [Math.round(x.getBoundingClientRect().width), Math.round(x.getBoundingClientRect().height)] : null, bh: b ? Math.round(b.getBoundingClientRect().height) : null,
    izq: Math.round(r.left), der: Math.round(innerWidth - r.right), abajo: r.bottom, nav: nav === undefined ? null : nav, top: r.top, sw: document.documentElement.scrollWidth, vw: innerWidth }; };
const MEM = pg => pg.evaluate(() => JSON.stringify([S.fund.balance, (S.fund.log || []).length]));
const GUARD = pg => pg.evaluate(k => { const o = JSON.parse(window.localStorage.getItem(k)); return JSON.stringify([o.fund.balance, (o.fund.log || []).length]); }, KEY);

(async () => {
  const br = await chromium.launch({ executablePath: process.env.CHROME || undefined });
  for (const W of [440, 390, 320]) for (const tema of ['light', 'dark']) for (const lang of ['es', 'en']) {
    const k = `${W} ${tema} ${lang}`, T = TX[lang];
    const pg = await abrir(br, { W, tema, lang }); const err0 = () => pg._err.filter(x => !/lleno|QuotaExceeded/.test(x));
    const enCaja = (m, l2) => m.vis && m.caja && m.l1 === T.f && m.l2 === l2 && m.bk === T.bk && m.x === T.x;
    const g0 = await GUARD(pg), m0 = await MEM(pg);
    // 1 · la falla
    await pg.evaluate(() => window.__romper()); await agregar(pg, 12000); let m = await pg.evaluate(M); const m1 = await MEM(pg);
    ok(enCaja(m, T.l2), `${k} 1: la caja no está entera ${JSON.stringify(m)}`);
    ok(m.izq >= 15 && m.izq <= 17 && m.der >= 15 && m.der <= 17 && m.top >= 0 && (m.nav === null || m.abajo <= m.nav + 0.5) && m.sw <= m.vw, `${k} 1: fuera de lugar ${JSON.stringify([m.izq, m.der, m.top, m.abajo, m.nav])}`);
    ok(!!m.xw && m.xw[0] >= 44 && m.xw[1] >= 44 && m.bh >= 44, `${k} 1: la «×» ${JSON.stringify(m.xw)} o el botón ${m.bh} miden menos de 44`);
    ok(m1 !== m0 && (await GUARD(pg)) === g0, `${k} 1: la pantalla no cambió o sí se guardó`);
    // 2 · «Descargar respaldo»
    let bajo = false; try { await Promise.all([pg.waitForEvent('download', { timeout: 8000 }).then(() => { bajo = true; }), pg.locator('#toast .cg-b').click({ timeout: 3000 })]); } catch (e) {}
    await pg.waitForTimeout(500); m = await pg.evaluate(M);
    const arch = await pg.evaluate(async () => { try { const o = JSON.parse(await window.__bl.text()); return JSON.stringify([o.fund.balance, (o.fund.log || []).length]); } catch (e) { return null; } });
    ok(bajo && arch === m1, `${k} 2: el archivo no bajó con lo no guardado (${arch} contra ${m1})`);
    ok(enCaja(m, T.listo), `${k} 2: después de bajar el archivo ${JSON.stringify([m.vis, m.l1, m.l2])}`);
    await pg.waitForTimeout(3000); m = await pg.evaluate(M); ok(enCaja(m, T.listo), `${k} 2b: a los 3 s la caja se fue o cambió`);
    // 3 · una hoja la esconde; cerrarla la trae igual
    const b = pg.locator('#view [data-action=fund][data-k=add]').first(); await b.scrollIntoViewIfNeeded(); await b.click(); await pg.waitForTimeout(700);
    m = await pg.evaluate(M); ok(!m.vis, `${k} 3: la caja tapa la hoja`);
    await pg.keyboard.press('Escape'); await pg.waitForTimeout(1200); m = await pg.evaluate(M);
    ok(enCaja(m, T.listo), `${k} 3: al cerrar la hoja la caja no volvió igual ${JSON.stringify([m.vis, m.l2])}`);
    // 4 · otra falla: vuelve la línea de «se pierde»
    await agregar(pg, 5000); m = await pg.evaluate(M); ok(enCaja(m, T.l2), `${k} 4: con otra falla ${JSON.stringify([m.vis, m.l2])}`);
    // 5 · la «×»
    try { await pg.locator('#toast .cg-x').click({ timeout: 3000 }); } catch (e) {} await pg.waitForTimeout(500); m = await pg.evaluate(M); ok(!m.vis, `${k} 5: la «×» no la cerró`);
    await pg.waitForTimeout(2500); m = await pg.evaluate(M); ok(!m.vis, `${k} 5: volvió sola`);
    // 6 · otra falla la trae; el teléfono vuelve a guardar: se va y sale el aviso de siempre
    await agregar(pg, 3000); m = await pg.evaluate(M); ok(enCaja(m, T.l2), `${k} 6: después de la «×», otra falla no la trajo`);
    await pg.evaluate(() => window.__arreglar()); await agregar(pg, 2000, 900); m = await pg.evaluate(M); const m6 = await MEM(pg);
    ok(m.vis && !m.caja && m.bk === null && m.l1 !== T.f && m.l1.length > 3, `${k} 6: con el teléfono guardando otra vez ${JSON.stringify([m.vis, m.caja, m.l1])}`);
    ok((await GUARD(pg)) === m6, `${k} 6: lo guardado no es lo de la pantalla`);
    ok(err0().length === 0, `${k}: consola ${err0().slice(0, 2).join(' / ')}`);
    await pg.context().close();
    // control: sin falla, el aviso de siempre
    const p2 = await abrir(br, { W, tema, lang }); await agregar(p2, 1000, 900); m = await p2.evaluate(M);
    ok(m.vis && !m.caja && m.l1 !== T.f, `${k} control: sin falla ${JSON.stringify([m.vis, m.caja, m.l1])}`);
    await p2.context().close();
  }
  await br.close();
  console.log(`${casos - fallas.length} de ${casos} comprobaciones pasan` + (MUT ? ` (MUTANTE=${MUT})` : ''));
  fallas.slice(0, 25).forEach(f => console.log(' - ' + f)); process.exit(fallas.length ? 1 : 0);
})().catch(e => { console.log('ERR', String(e && e.stack || e).slice(0, 700)); process.exit(1); });
