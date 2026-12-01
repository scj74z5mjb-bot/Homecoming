// Arnés de reacomodo-deudas (copia adaptada de v8-piloto/lib.js): sirve wv8 (8143) y w114 (8144) desde aquí mismo.
const fs = require('fs'), path = require('path'), { spawn } = require('child_process'), http = require('http');
const S = process.env.HC_SCRATCH || '/tmp/claude-0/-home-user/ed6fd163-376d-57e1-9393-593cb13c290f/scratchpad';
const PU = { v8: 8143, v114: 8144 }, DIRS = { v8: S + '/wv8/app', v114: S + '/w114/app' };
const procs = [];
function ping(p) { return new Promise(r => { const q = http.get('http://127.0.0.1:' + p + '/index.html', x => { x.resume(); r(true); }); q.on('error', () => r(false)); }); }
async function servir() {
  for (const k of ['v8', 'v114']) {
    if (await ping(PU[k])) continue;
    const p = spawn('python3', ['-m', 'http.server', String(PU[k]), '--bind', '127.0.0.1'], { cwd: DIRS[k], stdio: 'ignore' }); procs.push(p);
    for (let i = 0; i < 50 && !(await ping(PU[k])); i++) await new Promise(r => setTimeout(r, 200));
  }
}
function cerrar() { for (const p of procs) p.kill(); }
process.on('exit', cerrar);
const CAPTURA_CSS = '#toast{display:none!important}';
async function nuevo(br, w, h, cual = 'v8', opt = {}) {
  const ctx = await br.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: opt.dsf || 2, locale: 'es-CR', timezoneId: 'America/Costa_Rica', serviceWorkers: 'block', reducedMotion: opt.reduce ? 'reduce' : 'no-preference' });
  const pg = await ctx.newPage();
  pg._err = []; pg.on('console', m => { if (m.type() === 'error') pg._err.push(m.text()); }); pg.on('pageerror', e => pg._err.push(String(e)));
  await pg.clock.setFixedTime(new Date('2026-11-11T10:00:00-06:00'));
  await pg.goto('http://127.0.0.1:' + PU[cual] + '/index.html'); await pg.waitForTimeout(2000);
  return [ctx, pg];
}
module.exports = { servir, cerrar, nuevo, CAPTURA_CSS, S };
