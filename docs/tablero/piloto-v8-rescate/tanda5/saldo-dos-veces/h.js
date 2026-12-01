// Arnés de «saldo-dos-veces» (tanda 5), copia del de arreglos-persona-nueva. Copia recortada de reacomodo-tu-plata/h.js con UN puerto propio: 8201 = v8 de hoy (wv8/app).
const fs = require('fs'), path = require('path'), { spawn } = require('child_process');
const S0 = process.env.HC_SCRATCH || '/tmp/claude-0/-home-user/ed6fd163-376d-57e1-9393-593cb13c290f/scratchpad';
const PUERTO = 8201, CARPETA = S0 + '/wv8/app';
const CAPTURA_CSS = '#toast{display:none!important}';
const AQUI = __dirname;
let srv = null;
const http = require('http');
const vivo = () => new Promise(r => http.get('http://127.0.0.1:' + PUERTO + '/index.html', s => { s.resume(); r(s.statusCode === 200); }).on('error', () => r(false)));
async function servir() {
  if (await vivo()) return; // otra corrida mía ya lo sirve
  srv = spawn('/usr/local/bin/python3', ['-m', 'http.server', String(PUERTO), '--bind', '127.0.0.1'], { cwd: CARPETA, stdio: 'ignore' });
  for (let i = 0; i < 60; i++) { if (await vivo()) break; await new Promise(r => setTimeout(r, 200)); }
}
function cerrar() { if (srv) try { srv.kill(); } catch (e) {} srv = null; } // solo lo que abrí yo, por PID
process.on('exit', cerrar);
// página nueva, sin datos (bienvenida desde cero). lang: 'es-CR' o 'en-US' (el idioma del teléfono); th: 'light' | 'dark'
async function nuevo(br, w, h, o = {}) {
  const ctx = await br.newContext({ viewport: { width: w, height: h || 956 }, deviceScaleFactor: 2, locale: o.locale || 'es-CR', timezoneId: 'America/Costa_Rica', serviceWorkers: 'block', colorScheme: o.th === 'dark' ? 'dark' : 'light', hasTouch: true });
  const pg = await ctx.newPage();
  pg._err = []; pg.on('console', m => { if (m.type() === 'error') pg._err.push(m.text()); }); pg.on('pageerror', e => pg._err.push(String(e)));
  await pg.clock.setFixedTime(new Date(o.reloj || '2026-11-14T10:00:00-06:00')); // el ejemplo de Dani: abre la app el 14 de noviembre
  await pg.goto('http://127.0.0.1:' + PUERTO + '/index.html'); await pg.waitForTimeout(2500);
  await pg.addStyleTag({ content: CAPTURA_CSS });
  return [ctx, pg];
}
async function capa(pg, prop) {
  await pg.evaluate(p => document.documentElement.setAttribute('data-sd', p), prop);
  await pg.addStyleTag({ content: fs.readFileSync(path.join(AQUI, 'sd.css'), 'utf8') });
  await pg.addScriptTag({ content: fs.readFileSync(path.join(AQUI, 'sd.js'), 'utf8') });
  await pg.evaluate(() => document.fonts.ready);
  await pg.waitForTimeout(500);
}
module.exports = { servir, cerrar, nuevo, capa, PUERTO, AQUI };
