// Atacante F · utilidades comunes. Solo lee el repo. Servidor http propio (en este mismo proceso, se cierra con close()),
// perfil de Chromium persistente en el scratchpad (para que localStorage sobreviva a cerrar y reabrir el navegador),
// y el PID del navegador sacado de los hijos de ESTE proceso de node (nunca por nombre).
const { chromium } = require('playwright');
const http = require('http'), fs = require('fs'), path = require('path'), { execSync } = require('child_process');
const APPDIR = '/home/user/Homecoming/app';
const V8 = APPDIR + '/index.html';
const SCR = process.env.SCR || '/tmp/claude-0/-home-user/8c5dd440-bb6f-56b0-ab1e-a1660a9a178e/scratchpad/adv/F';
const V7 = SCR + '/v7115.html';
const RELOJ = new Date('2026-11-14T10:00:00-06:00');

function server(port) {
  let cur = V8; const cache = {};
  const srv = http.createServer((q, r) => {
    let p = decodeURIComponent(q.url.split('?')[0]);
    if (p === '/' || p === '/index.html') p = cur; else p = path.join(APPDIR, path.normalize(p).replace(/^(\.\.[\/\\])+/, ''));
    if (p.startsWith(APPDIR + '/api') || !fs.existsSync(p) || fs.statSync(p).isDirectory()) { r.writeHead(404); return r.end(); }
    const ct = p.endsWith('.html') ? 'text/html; charset=utf-8' : p.endsWith('.js') ? 'text/javascript' : p.endsWith('.png') ? 'image/png' : p.endsWith('.webmanifest') ? 'application/manifest+json' : 'application/octet-stream';
    if (!cache[p]) cache[p] = fs.readFileSync(p);
    r.writeHead(200, { 'content-type': ct, 'cache-control': 'no-store' }); r.end(cache[p]);
  });
  return new Promise(res => srv.listen(port || 0, '127.0.0.1', () => res({ url: 'http://127.0.0.1:' + srv.address().port + '/', use: f => { cur = f; }, close: () => new Promise(z => srv.close(z)) })));
}

async function abrir(dir, extra) {
  const antes = hijos();
  const ctx = await chromium.launchPersistentContext(dir, Object.assign({ viewport: { width: 440, height: 956 }, serviceWorkers: 'block', locale: 'es-CR', timezoneId: 'America/Costa_Rica', hasTouch: true, acceptDownloads: true, reducedMotion: 'reduce' }, extra || {}));
  const nuevos = hijos().filter(p => !antes.includes(p));
  if (nuevos.length !== 1) throw new Error('no sé cuál es mi navegador: ' + nuevos);
  return { ctx, pid: nuevos[0] };
}
// PID del navegador que ESTE proceso acaba de lanzar: el único hijo directo nuevo de este node (no se busca por nombre)
function hijos() { return execSync('ps -o pid= --ppid ' + process.pid).toString().split('\n').map(s => +s.trim()).filter(Boolean).filter(p => { try { return !/^ps$|^sh$/.test(fs.readFileSync('/proc/' + p + '/comm', 'utf8').trim()); } catch (e) { return false; } }); }
function pidNavegador() { throw new Error('usar el pid que devuelve abrir()'); }
async function pagina(ctx, url, errores) {
  const pg = ctx.pages()[0] || await ctx.newPage();
  if (errores) pg.on('pageerror', e => errores.push(String(e.message).slice(0, 160)));
  pg.on('dialog', d => d.dismiss().catch(() => {}));
  await pg.clock.setFixedTime(RELOJ);
  if (url) { await pg.goto(url); await listo(pg); }
  return pg;
}
const listo = pg => pg.waitForFunction(() => typeof render === 'function' && typeof loadDemo === 'function' && typeof S === 'object', null, { timeout: 60000 });
const leerLS = pg => pg.evaluate(() => Object.fromEntries(Object.entries(localStorage)));
// compara dos objetos, devuelve lista de diferencias «ruta: a ≠ b»
function dif(a, b, p, out) {
  out = out || []; p = p || '';
  if (a === b) return out;
  if (typeof a !== typeof b || a === null || b === null || typeof a !== 'object' || Array.isArray(a) !== Array.isArray(b)) {
    if (!(typeof a === 'number' && typeof b === 'number' && isNaN(a) && isNaN(b))) out.push(p + ': ' + JSON.stringify(a)?.slice(0, 80) + ' ≠ ' + JSON.stringify(b)?.slice(0, 80));
    return out;
  }
  const ks = new Set([...Object.keys(a), ...Object.keys(b)]);
  for (const k of ks) {
    if (!(k in a)) { out.push(p + '.' + k + ': (falta antes) ≠ ' + JSON.stringify(b[k])?.slice(0, 80)); continue; }
    if (!(k in b)) { out.push(p + '.' + k + ': ' + JSON.stringify(a[k])?.slice(0, 80) + ' ≠ (falta después)'); continue; }
    dif(a[k], b[k], p + (Array.isArray(a) ? '[' + k + ']' : '.' + k), out);
  }
  return out;
}
function limpiaDir(d) { fs.rmSync(d, { recursive: true, force: true }); fs.mkdirSync(d, { recursive: true }); }
module.exports = { chromium, server, abrir, pagina, listo, leerLS, dif, pidNavegador, limpiaDir, V8, V7, SCR, RELOJ };
