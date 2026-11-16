// Ayudas compartidas: servidor en 127.0.0.1:8303 sirviendo ./app (copia de app/ del repo), Chromium de Playwright, 440×956.
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const DIR = __dirname, BASE = process.env.BASE || 'http://127.0.0.1:8303/';
const KEY = 'homecoming.v7.proto';
const VW = { width: 440, height: 956 };
const loadavg = () => fs.readFileSync('/proc/loadavg', 'utf8').trim();
const med = a => { const s = [...a].sort((x, y) => x - y), n = s.length; return n ? (n % 2 ? s[(n - 1) / 2] : (s[n / 2 - 1] + s[n / 2]) / 2) : NaN; };
const stat = a => ({ n: a.length, med: +med(a).toFixed(1), min: +Math.min(...a).toFixed(1), max: +Math.max(...a).toFixed(1) });
const state = n => n === 'vacio' ? null : fs.readFileSync(path.join(DIR, n + '.json'), 'utf8');

// Lo que corre antes del script de la app en cada página: tareas largas, eventos (Event Timing) y «Hoy dibujado».
const INIT = () => {
  window.__lt = []; window.__ev = [];
  try { new PerformanceObserver(l => { for (const e of l.getEntries()) window.__lt.push({ s: e.startTime, d: e.duration }); }).observe({ type: 'longtask', buffered: true }); } catch (e) {}
  try { new PerformanceObserver(l => { for (const e of l.getEntries()) window.__ev.push({ n: e.name, s: e.startTime, d: e.duration, ps: e.processingStart - e.startTime, pe: e.processingEnd - e.processingStart }); }).observe({ type: 'event', buffered: true, durationThreshold: 16 }); } catch (e) {}
  if (!/index[^/]*\.html/.test(location.pathname)) return;
  const chk = () => {
    let ok = false; try { ok = typeof tab !== 'undefined' && tab === 'today' && !document.body.classList.contains('onb-mode') && !!document.querySelector('#view h1') && /₡/.test(document.getElementById('view').textContent); } catch (e) {}
    if (ok) { window.__hoyRaf = performance.now(); const ch = new MessageChannel(); ch.port1.onmessage = () => { window.__hoyPaint = performance.now(); }; requestAnimationFrame(() => ch.port2.postMessage(0)); return; }
    let onb = false; try { onb = document.body && document.body.classList.contains('onb-mode'); } catch (e) {}
    if (onb) window.__onb = performance.now();
    requestAnimationFrame(chk);
  };
  requestAnimationFrame(chk);
};

async function launch() {
  const browser = await chromium.launch({ executablePath: process.env.CHROME || undefined, args: ['--enable-precise-memory-info', '--js-flags=--expose-gc'] });
  return browser;
}
async function newPage(browser, { dpr = 3 } = {}) {
  const ctx = await browser.newContext({ viewport: VW, deviceScaleFactor: dpr, isMobile: true, hasTouch: false, serviceWorkers: 'block', locale: 'es-CR' });
  const page = await ctx.newPage(); await page.addInitScript(INIT);
  const errs = []; page.on('pageerror', e => errs.push(String(e))); page.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  const cdp = await ctx.newCDPSession(page); await cdp.send('Performance.enable');
  return { ctx, page, cdp, errs };
}
async function seed(page, name, extra) {
  await page.goto(BASE + 'blank.html');
  await page.evaluate(([K, s]) => { localStorage.clear(); if (s) localStorage.setItem(K, s); }, [KEY, state(name)]);
  if (extra) await page.evaluate(extra);
}
async function openApp(page, file = 'index.html') {
  await page.goto(BASE + file, { waitUntil: 'load', timeout: 120000 });
  await page.waitForFunction(() => window.__hoyPaint || window.__onb, null, { timeout: 120000, polling: 50 });
  return page.evaluate(() => ({ hoyRaf: window.__hoyRaf, hoyPaint: window.__hoyPaint, onb: window.__onb || null,
    dcl: performance.getEntriesByType('navigation')[0].domContentLoadedEventEnd, load: performance.getEntriesByType('navigation')[0].loadEventEnd,
    fcp: (performance.getEntriesByName('first-contentful-paint')[0] || {}).startTime }));
}
async function metrics(cdp) { const m = (await cdp.send('Performance.getMetrics')).metrics, o = {}; m.forEach(x => o[x.name] = x.value); return o; }
// RSS por tipo de proceso: CDP SystemInfo.getProcessInfo (sesión del navegador) da pid y tipo; el RSS sale de /proc/<pid>/status (VmRSS)
async function rendererRSS(browser) {
  try { const s = await browser.newBrowserCDPSession(); const { processInfo } = await s.send('SystemInfo.getProcessInfo'); await s.detach().catch(() => {});
    return processInfo.map(p => { let kb = 0; try { kb = +(/VmRSS:\s+(\d+)/.exec(fs.readFileSync(`/proc/${p.id}/status`, 'utf8')) || [0, 0])[1]; } catch (e) {} return { type: p.type, pid: p.id, rssMB: +(kb / 1024).toFixed(1) }; });
  } catch (e) { return [{ error: String(e) }]; }
}
module.exports = { chromium, DIR, BASE, KEY, VW, loadavg, med, stat, state, launch, newPage, seed, openApp, metrics, rendererRSS };
