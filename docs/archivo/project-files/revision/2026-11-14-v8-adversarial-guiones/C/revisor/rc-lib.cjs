// utilidades comunes del revisor C (solo lee la app; nada se escribe en el repo)
const { chromium } = require('playwright');
const APP = process.env.APP || '/home/user/Homecoming/app/index.html';
async function abrir(opts = {}) {
  const br = await chromium.launch();
  const ctx = await br.newContext({ viewport: { width: 440, height: 956 }, deviceScaleFactor: 1, serviceWorkers: 'block', locale: 'es-CR', timezoneId: 'America/Costa_Rica', ...(opts.rm ? { reducedMotion: 'reduce' } : {}) });
  const pg = await ctx.newPage(); const errs = [];
  pg.on('pageerror', e => errs.push(String(e.message).slice(0, 200)));
  pg.on('console', m => { if (m.type() === 'error') errs.push('console: ' + m.text().slice(0, 200)); });
  pg.on('dialog', d => d.accept().catch(() => {}));
  await pg.clock.setFixedTime(new Date(opts.fecha || '2026-11-14T10:00:00-06:00'));
  const listo = () => pg.waitForFunction(() => typeof render === 'function' && typeof loadDemo === 'function', null, { timeout: 30000 });
  await pg.goto('file://' + APP); await listo();
  return { br, pg, errs, listo };
}
async function recargar(pg, listo) { await pg.goto('about:blank'); await pg.goto('file://' + APP); await listo(); await pg.waitForTimeout(700); }
// lo que se VE: innerText, después de que los carretes terminan (1.9 s)
const VE = `(sel)=>{const e=document.querySelector(sel);return e?e.innerText.replace(/\\s+/g,' ').trim():null}`;
const m = s => { if (s == null) return null; const x = String(s).replace(/−/g, '-').match(/(-?)(?:₡|US\$|\$|€|£|MX\$)\s?([\d,]+(?:\.\d+)?)/); return x ? (x[1] ? -1 : 1) * +x[2].replace(/,/g, '') : null; };
module.exports = { abrir, recargar, VE, m, APP };
