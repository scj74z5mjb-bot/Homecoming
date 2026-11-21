// Arnés de la prueba de Ajustes «Tus números a la vista» (spec 6v8.40, fila 45). Copia del arnés de la maqueta de Diseño
// (semana-16nov/ajustes/maqueta/h.js) con estos cambios del constructor (17 nov): sirve la app de la rama (APP_DIR= otra carpeta) en un solo
// puerto (8181); la capa ya está en la app, así que capa() no inyecta nada; la «v8 de hoy» (fila 24) es la misma app con
// window.__v8AjVista=false (nuevo(..., {vieja:true})); Chromium de CHROME; la bóveda es servidor/boveda.mjs de la rama. Reloj fijo 2026-11-11T10:00:00-06:00, sin service worker.
// El respaldo se enciende como en las pruebas (window.HC_RESPALDO=true) y /api/sync lo atiende servidor/boveda.mjs EN ESTE PROCESO
// (page.route, tienda en memoria): no usa otro puerto ni sale a internet. La clave de rescate nunca se imprime ni se guarda.
const fs = require('fs'), path = require('path'), { spawn } = require('child_process');
const RAIZ = path.join(__dirname, '..', '..', '..');
const S0 = process.env.HC_SCRATCH || require('os').tmpdir();
const PUERTOS = { v8: +(process.env.PUERTO || 8181) };
const CARPETA = { v8: process.env.APP_DIR || path.join(RAIZ, 'app') };
const CAPTURA_CSS = '#toast{display:none!important}';
const AQUI = __dirname;
const RELOJ = new Date('2026-11-11T10:00:00-06:00');
let srv = [];
async function servir() {
  const http = require('http');
  const vive = p => new Promise(r => http.get('http://127.0.0.1:' + p + '/index.html', s => { s.resume(); r(s.statusCode === 200); }).on('error', () => r(false)));
  for (const k of Object.keys(PUERTOS)) {
    if (await vive(PUERTOS[k])) continue;
    srv.push(spawn('python3', ['-m', 'http.server', String(PUERTOS[k]), '--bind', '127.0.0.1'], { cwd: CARPETA[k], stdio: 'ignore' }));
  }
  for (const k of Object.keys(PUERTOS)) for (let i = 0; i < 60; i++) { if (await vive(PUERTOS[k])) break; await new Promise(r => setTimeout(r, 200)); }
}
function cerrar() { for (const p of srv) try { p.kill(); } catch (e) {} srv = []; }
process.on('exit', cerrar);
let boveda = null;
async function nuevo(br, w, h, cual, op = {}) {
  const ctx = await br.newContext({ viewport: { width: w, height: h || 900 }, deviceScaleFactor: 2, locale: 'es-CR', timezoneId: 'America/Costa_Rica', serviceWorkers: 'block', ...(op.reduce ? { reducedMotion: 'reduce' } : {}) });
  // MUTANTE=1: la propuesta también con la capa apagada (la Ajustes de la fila 24); la prueba tiene que fallar
  if (op.vieja || process.env.MUTANTE === '1') await ctx.addInitScript('window.__v8AjVista=false;');
  if (op.respaldo) {
    if (!boveda) { const m = await import(path.join(RAIZ, 'servidor', 'boveda.mjs')); boveda = { manejar: m.manejar, T: m.tiendaMemoria() }; }
    await ctx.addInitScript('window.HC_RESPALDO=true;');
    await ctx.route(/\/api\/sync/, async route => {
      const q = route.request(), m = q.method();
      const req = new Request(q.url(), { method: m, headers: q.headers(), body: ['GET', 'HEAD', 'DELETE'].includes(m) ? undefined : q.postDataBuffer() });
      const r = await boveda.manejar(req, boveda.T, RELOJ.getTime());
      await route.fulfill({ status: r.status, headers: Object.fromEntries(r.headers), body: Buffer.from(await r.arrayBuffer()) });
    });
  }
  const pg = await ctx.newPage();
  if (op.area) { const cdp = await ctx.newCDPSession(pg); await cdp.send('Emulation.setSafeAreaInsetsOverride', { insets: { top: 62, topMax: 62, left: 0, right: 0, bottom: 34, bottomMax: 34 } }); } // 21 nov, 6v8.52 g: el área segura del iPhone 17 Pro Max simulada (solo Chromium)
  pg._err = []; pg.on('console', m => { if (m.type() === 'error') pg._err.push(m.text()); }); pg.on('pageerror', e => pg._err.push(String(e)));
  pg._r4 = []; pg.on('response', r => { if (r.status() >= 400) pg._r4.push(r.status() + ' ' + new URL(r.url()).pathname.slice(0, 9)); }); // solo el estado y el inicio de la ruta: el número de la bóveda no se guarda
  await pg.clock.setFixedTime(RELOJ);
  await pg.goto('http://127.0.0.1:' + PUERTOS[cual || 'v8'] + '/index.html'); await pg.waitForTimeout(2200);
  return [ctx, pg];
}
// Estados del encargo:
//  base     ejemplo «base» (S.demo='base'), sin PRO; «Préstamo Popular» se renombra a «Préstamo personal» (encargo: sin marcas en las capturas)
//  nueva    persona nueva: sin nombre, sin día de pago contestado (S.diaOk=false, el 30 de fábrica), datos propios
//  pro      PRO encendido con sus 5 grupos
//  propios  los mismos números, pero como datos propios (S.demo=null): la frase de «Datos de ejemplo» cambia (fila 21)
//  en       inglés
//  largo    nombre de 30 letras y montos largos (₡11,162,200 y ₡1,116,220,000)
//  respaldo respaldo encendido y activado (solo con nuevo(..., {respaldo:true}); activar() lo deja activado por el camino real)
const ESTADOS = ['base', 'nueva', 'pro', 'propios', 'en', 'largo', 'respaldo'];
async function estado(pg, st, th) {
  await pg.evaluate(cfg => {
    const { st, th } = cfg;
    if (typeof sheetOpen === 'function' && sheetOpen()) closeSheet(true);
    if (typeof setScr !== 'undefined' && setScr) setClose();
    S.lang = 'es'; loadDemo('base'); S.theme = th; S.toured = true; S.tips = { today: 1, debts: 1, money: 1, savings: 1, progress: 1 }; S.proTour = 2;
    S.name = 'Wil'; S.nameAsked = true; S.lang = st === 'en' ? 'en' : 'es';
    S.debts.forEach(d => { if (/Popular/.test(d.name)) d.name = 'Préstamo personal'; });
    S.pro = { on: false, g: [], q: { on: false, a: 0 } };
    if (st === 'pro') {
      const e = S.essentials, ids = ['casa', 'comida', 'pasajes', 'familia', 'gustos'], par = [0.4, 0.25, 0.15, 0.1, 0.1];
      const a = ids.map((id, i) => Math.round(e * par[i])); a[0] += e - a.reduce((u, x) => u + x, 0);
      S.pro = { on: true, g: [], q: { on: false, a: 0 }, grp: ids.map((id, i) => ({ id, n: '', a: a[i], c: ['dorado', 'verde', 'celeste', 'rosado', 'violeta'][i] })) };
    }
    if (st === 'nueva') { S.name = ''; S.nameAsked = true; S.demo = null; S.diaOk = false; S.payday = 30; }
    if (st === 'propios' || st === 'respaldo') { S.demo = null; }
    if (st === 'largo') { S.name = 'María Fernanda de los Ángeles'; S.salary = 11162200; S.essentials = 1116220000; S.fund.monthly = 1116220; }
    save(true); applyTheme(); tab = 'today'; render();
  }, { st, th });
  await pg.waitForTimeout(400);
}
// «Activar» el respaldo por el camino real (Ajustes → Tu respaldo → Activar → Ya la guardé → las 4 últimas → Confirmar). No devuelve ni imprime la clave.
async function activar(pg) {
  const ya = await pg.evaluate(() => !!SY); if (ya) return true;
  await pg.evaluate(() => { closeSheet(true); shSync(); }); await pg.waitForTimeout(500);
  await pg.click('#sheet [data-action=sync-on]'); await pg.waitForTimeout(500);
  await pg.evaluate(() => { window.__u4 = document.getElementById('syncKey').innerText.trim().slice(-4); });
  await pg.click('#sheet [data-action=sync-saved]'); await pg.waitForTimeout(400);
  await pg.evaluate(() => { const i = document.getElementById('syConf'); i.value = window.__u4; delete window.__u4; });
  await pg.click('#sheet [data-action=sync-confirm]');
  await pg.waitForFunction(() => !!SY && SY.ver >= 1 && !syncBusy, null, { timeout: 20000 }); await pg.waitForTimeout(300);
  await pg.evaluate(() => { closeSheet(true); clearTimeout(syncT); }); await pg.waitForTimeout(300);
  // Al activar, la app pregunta por una bóveda que todavía no existe y el servidor contesta 404: Chromium lo anota en la consola. Es de la app (pasa igual sin la capa).
  // Se quita de la lista SOLO si lo único que falló fue /api/sync con 404; cualquier otro error se queda.
  if (pg._r4.length && pg._r4.every(x => x === '404 /api/sync')) pg._err = pg._err.filter(e => !/status of 404/.test(e)); pg._r4.length = 0;
  return pg.evaluate(() => !!SY);
}
// entra a Ajustes con el engranaje (clic real)
async function entrar(pg) { await pg.click('header [data-action=settings]'); await pg.waitForTimeout(700); }
async function capa(pg, prop, extraCss) {
  await pg.addStyleTag({ content: CAPTURA_CSS });
  if (!prop) return;
  if (extraCss) await pg.addStyleTag({ content: extraCss });
  await pg.evaluate(() => { render(); });
  await pg.evaluate(() => document.fonts.ready);
  await pg.waitForTimeout(500);
}
module.exports = { ESTADOS, servir, cerrar, nuevo, estado, activar, entrar, capa, PUERTOS, CAPTURA_CSS, RELOJ };
