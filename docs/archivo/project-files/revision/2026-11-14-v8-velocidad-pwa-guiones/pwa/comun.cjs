// Utilidades compartidas por las pruebas PWA.
const { chromium } = require('/opt/node-tools/node_modules/playwright');
const BASE = 'http://localhost:8302/';
const W = __dirname;
const ctl = async (q) => (await fetch('http://127.0.0.1:8302/__ctl?' + q)).json();
const log = async (reset) => (await fetch('http://127.0.0.1:8302/__log' + (reset ? '?reset=1' : ''))).json();
const publicar = (v) => ctl('delay=0&rate=0&stall=0&down=0&root=' + encodeURIComponent(W + '/v/' + v));
async function lanzar() { return chromium.launch({ args: ['--disable-gpu'] }); }
async function contexto(browser, extra = {}) {
  const c = await browser.newContext({ viewport: { width: 440, height: 956 }, deviceScaleFactor: 1, ...extra });
  return c;
}
function vigilar(page, nombre, errores) {
  page.on('console', m => { if (m.type() === 'error') errores.push(`[${nombre}] console: ${m.text().slice(0, 200)}`); });
  page.on('pageerror', e => errores.push(`[${nombre}] pageerror: ${String(e).slice(0, 200)}`));
}
async function esperarSW(page, ms = 60000) {
  return page.evaluate(async (ms) => {
    const t0 = Date.now();
    const r = await navigator.serviceWorker.ready;
    while (!navigator.serviceWorker.controller && Date.now() - t0 < ms) await new Promise(o => setTimeout(o, 100));
    return { active: !!r.active, controller: !!navigator.serviceWorker.controller, ms: Date.now() - t0 };
  }, ms);
}
async function cachesInfo(page) {
  return page.evaluate(async () => { const out = {}; for (const k of await caches.keys()) { const c = await caches.open(k); out[k] = (await c.keys()).length; } return out; });
}
const marca = (page) => page.evaluate(() => ({ marca: window.MARCA, appv: typeof APP_V !== 'undefined' ? APP_V : null }));
const dormir = (ms) => new Promise(r => setTimeout(r, ms));
function mediana(a) { const s = [...a].sort((x, y) => x - y); const n = s.length; return n ? (n % 2 ? s[(n - 1) / 2] : (s[n / 2 - 1] + s[n / 2]) / 2) : null; }
module.exports = { chromium, BASE, W, ctl, log, publicar, lanzar, contexto, vigilar, esperarSW, cachesInfo, marca, dormir, mediana };
