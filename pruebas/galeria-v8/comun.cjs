// Galería de estados de la v8 · lo que comparten los scripts (salvaguarda 4 de Wil, P034 unida a P045).
// No toca la app: la abre como archivo, con el reloj fijo, y le pone los datos fijos de cada estado en localStorage antes de cargar.
const fs = require('fs'), path = require('path');

const AQUI = __dirname;
const RAIZ = path.join(AQUI, '..', '..');
const APP = process.env.APP || path.join(RAIZ, 'app', 'index.html');
const KEY = 'homecoming.v7.proto';              // la llave de la app (const KEY en app/index.html)
const RELOJ = '2026-11-11T10:00:00-06:00';      // el mismo de las pruebas de la v8 (sinperdidas.cjs): miércoles 11 nov, dentro de la ventana del aguinaldo
const ANCHO = 440, ALTO = 956;                  // iPhone 17 Pro Max de Wil
const TEMAS = ['light', 'dark'];
const NOMBRE_TEMA = { light: 'día', dark: 'noche' };
const ESPERA = +(process.env.ESPERA || 450);    // ms después de abrir algo, con movimiento reducido

// Se lee la app sin la línea const WEBP= (regla del project: nunca imprimirla). Solo se usa para sacar listas del código.
function codigoApp(app = APP) {
  return fs.readFileSync(app, 'utf8').split('\n').filter(l => !l.includes('const WEBP=')).join('\n');
}
function huellaApp(app = APP) {
  return require('crypto').createHash('sha256').update(fs.readFileSync(app)).digest('hex').slice(0, 16);
}

// abre la app en un contexto nuevo, con los datos del estado ya guardados
async function abrir(br, { datos, crudo, tema, escala = 1, avisos = false }) {
  const ctx = await br.newContext({ viewport: { width: ANCHO, height: ALTO }, deviceScaleFactor: escala, locale: 'es-CR', timezoneId: 'America/Costa_Rica',
    serviceWorkers: 'block', reducedMotion: 'reduce', acceptDownloads: false });
  // crudo: texto tal cual (datos rotos); datos: objeto S; ninguno: localStorage vacío (primer uso)
  await ctx.addInitScript(({ key, val }) => {
    if (sessionStorage.getItem('__gal')) return; sessionStorage.setItem('__gal', '1');
    try { localStorage.clear(); if (val !== null) localStorage.setItem(key, val); } catch (e) {}
  }, { key: KEY, val: crudo != null ? crudo : datos ? JSON.stringify(datos) : null });
  const pg = await ctx.newPage(); pg._err = [];
  pg.on('console', m => { if (m.type() === 'error') pg._err.push(m.text().slice(0, 300)); });
  pg.on('pageerror', e => pg._err.push(String(e).slice(0, 300)));
  pg.on('dialog', d => d.dismiss().catch(() => {})); ctx.on('page', p => { if (p !== pg) p.close().catch(() => {}); });
  await pg.clock.setFixedTime(new Date(RELOJ));
  await pg.goto('file://' + APP); await pg.waitForTimeout(1300);
  if (!avisos) await pg.addStyleTag({ content: '#toast{display:none!important}' }); // «Logro nuevo» sale cuando quiere: se esconde, salvo en el estado de error
  await pg.evaluate(th => { try { S.theme = th; applyTheme(); render(); } catch (e) {} }, tema);
  await pg.evaluate(() => document.fonts.ready); await pg.waitForTimeout(300);
  return pg;
}

// vuelve al estado guardado sin recargar: cierra todo y deja la pestaña pedida arriba (como reiniciar() de v8/sinperdidas.cjs)
async function reiniciar(pg, pestana = 'today') {
  await pg.evaluate(tab => {
    try { if (typeof tourI === 'number' && tourI >= 0) endTour(); } catch (e) {}
    try { if (document.querySelector('#confirm.open')) { const n = document.getElementById('confirmNo'); if (n) n.click(); } } catch (e) {} // confirmResolve(false) no cierra el cuadro: se toca «Cancelar»
    try { closeSheet(true); } catch (e) {}
    try { wiz = null; } catch (e) {} try { setScr = null; } catch (e) {}
    try { localStorage.removeItem('homecoming.v7.proto.wiz'); localStorage.removeItem('homecoming.v7.proto.wizPausa'); } catch (e) {}
    if (window.__SNAP) { const th = S.theme; S = JSON.parse(window.__SNAP); S.theme = th; try { save(true); } catch (e) {} try { applyTheme(); } catch (e) {} }
    const n = document.querySelector('nav [data-action=tab][data-tab=' + tab + ']');
    if (n) n.click(); else { window.tab = tab; render(); }
    scrollTo(0, 0);
  }, pestana);
  await pg.waitForTimeout(ESPERA);
}

// qué quedó abierto (para el índice y para el barrido)
const QUE_SE_VE = () => {
  const sh = document.querySelector('#sheet.open'), conf = document.querySelector('#confirm.open');
  const txt = e => (e && e.textContent || '').replace(/\s+/g, ' ').trim().slice(0, 70);
  const tit = sh ? txt(sh.querySelector('#sheetT') || sh.querySelector('#sheetBody h3') || sh.querySelector('h3') || sh.querySelector('h2')) : '';
  let scr = false, wz = false, tr = false, onb = false;
  try { scr = !!setScr; } catch (e) {} try { wz = !!wiz; } catch (e) {} try { tr = typeof tourI === 'number' && tourI >= 0; } catch (e) {}
  try { onb = document.body.classList.contains('onb-mode') && !wz; } catch (e) {}
  const h = txt(document.querySelector('#view h1') || document.querySelector('#view h2'));
  const tipo = conf ? 'confirmacion' : sh ? 'hoja' : wz ? 'arma-tu-plan' : scr ? 'ajustes' : onb ? 'bienvenida' : 'pestaña';
  // clave: qué hoja es, sin el dato (SHCUR.k de la app: «hist:d2» → «hist»); si la app no la anota, el título
  let k = ''; try { k = sh && SHCUR && SHCUR.k ? String(SHCUR.k).split(':')[0] : ''; } catch (e) {}
  const titulo = conf ? txt(conf.querySelector('h3,p,.body') || conf) : sh ? tit : h;
  const clave = tipo === 'hoja' ? 'hoja:' + (k || titulo) : tipo === 'confirmacion' ? 'confirmacion:' + titulo : tipo === 'pestaña' ? 'pestaña:' + window.tab : tipo;
  return { tipo, tab: window.tab, titulo, clave, recorrido: tr };
};

// fotos de lo que se ve: la pantalla, y si lo abierto se desliza, más partes hacia abajo (hasta MAX_PARTES)
const MAX_PARTES = +(process.env.MAX_PARTES || 6);
async function fotografiar(pg, base) {
  const scroller = await pg.evaluate(() => {
    const vh = innerHeight, conf = document.querySelector('#confirm.open'); if (conf) return { tipo: 'nada' };
    let tr = false; try { tr = typeof tourI === 'number' && tourI >= 0; } catch (e) {} if (tr) return { tipo: 'nada' }; // el recorrido mueve la página solo
    const sh = document.querySelector('#sheet.open');
    if (sh) { // el primer elemento de la hoja que se desliza de verdad
      const c = [sh, ...sh.querySelectorAll('*')].find(e => { const s = getComputedStyle(e); return /(auto|scroll)/.test(s.overflowY) && e.scrollHeight > e.clientHeight + 4 && e.clientHeight > 100; });
      if (c) { c.setAttribute('data-gal-scroll', '1'); c.scrollTop = 0; return { tipo: 'el', alto: c.scrollHeight, vista: c.clientHeight }; }
      return { tipo: 'nada' };
    }
    const H = document.documentElement.scrollHeight; scrollTo(0, 0); return H > vh + 4 ? { tipo: 'win', alto: H, vista: vh } : { tipo: 'nada' };
  });
  const files = []; await pg.waitForTimeout(120);
  const shot = async i => { const f = `${base}-${i}.png`; await pg.screenshot({ path: f, animations: 'disabled', caret: 'hide' }); files.push(f); };
  await shot(1);
  if (scroller.tipo === 'nada') return files;
  const paso = Math.max(200, Math.round(scroller.vista * 0.8));
  for (let i = 2; i <= MAX_PARTES; i++) {
    const movio = await pg.evaluate(({ t, paso }) => {
      if (t === 'el') { const c = document.querySelector('[data-gal-scroll]'); const a = c.scrollTop; c.scrollTop = a + paso; return c.scrollTop > a + 2; }
      const a = scrollY; scrollTo(0, a + paso); return scrollY > a + 2;
    }, { t: scroller.tipo, paso });
    if (!movio) break;
    await pg.waitForTimeout(250); await shot(i);
  }
  await pg.evaluate(() => { const c = document.querySelector('[data-gal-scroll]'); if (c) { c.scrollTop = 0; c.removeAttribute('data-gal-scroll'); } scrollTo(0, 0); });
  return files;
}

module.exports = { AQUI, RAIZ, APP, KEY, RELOJ, ANCHO, ALTO, TEMAS, NOMBRE_TEMA, ESPERA, codigoApp, huellaApp, abrir, reiniciar, QUE_SE_VE, fotografiar };
