// Banco común del atacante A. Solo lee la app; todo corre en local (file://).
const { chromium } = require('playwright');
const APP = process.env.APP || '/home/user/Homecoming/app/index.html';
const MALO = /\b(NaN|Infinity|undefined|null)\b|\[object Object\]|∞|e\+\d{2,}/;
async function abrir(br, o = {}) {
  const w = o.w || 440, h = o.h || 956;
  const ctx = await br.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: 1, serviceWorkers: 'block', reducedMotion: 'reduce', locale: 'es-CR', timezoneId: 'America/Costa_Rica', hasTouch: !!o.touch, colorScheme: o.th || 'light' });
  const pg = await ctx.newPage(); pg._err = [];
  pg.on('pageerror', e => pg._err.push(String(e.message).slice(0, 200)));
  pg.on('console', m => { if (m.type() === 'error') pg._err.push('console: ' + m.text().slice(0, 200)); });
  pg.on('dialog', d => { pg._dlg = (pg._dlg || []).concat(d.message().slice(0, 100)); d.dismiss().catch(() => {}); });
  ctx.on('page', p => p.close().catch(() => {}));
  await pg.clock.setFixedTime(new Date(o.fecha || '2026-11-14T10:00:00-06:00'));
  await pg.addInitScript(() => { window.__x = 0; });
  pg._ctx = ctx; return pg;
}
const listo = pg => pg.waitForFunction(() => typeof render === 'function' && typeof loadDemo === 'function', null, { timeout: 30000 });
async function sembrar(pg, est, extra) {
  await pg.goto('file://' + APP); await listo(pg); await pg.waitForTimeout(500);
  await pg.evaluate(([est, extra]) => { loadDemo(est); S.toured = true; S.theme = 'light'; if (extra) (new Function('S', extra))(S); save(true); }, [est, extra || '']);
  await pg.goto('about:blank'); await pg.goto('file://' + APP); await listo(pg); await pg.waitForTimeout(700);
  return await pg.evaluate(() => Object.fromEntries(Object.entries(localStorage)));
}
async function restaurar(pg, snap) {
  await pg.goto('file://' + APP); await listo(pg);
  await pg.evaluate(sn => { localStorage.clear(); for (const [a, b] of Object.entries(sn)) localStorage.setItem(a, b); }, snap);
  await pg.goto('about:blank'); await pg.goto('file://' + APP); await listo(pg); await pg.waitForTimeout(600);
}
async function irTab(pg, tb) { await pg.evaluate(tb => { try { closeSheet(true); } catch (e) {} const n = document.querySelector('nav [data-action=tab][data-tab=' + tb + ']'); if (n) n.click(); else { tab = tb; render(); } scrollTo(0, 0); }, tb); await pg.waitForTimeout(+(process.env.TABMS || 300)); }
// barrido: texto malo, desborde, código ejecutado
async function barrer(pg, etq, quitar) {
  return await pg.evaluate(([etq, src, quitar]) => {
    let txt0 = document.body.innerText; if (quitar) txt0 = txt0.split(quitar).join(' ');
    const MALO = new RegExp(src); const r = [];
    const txt = txt0; const m = txt.match(new RegExp(MALO.source, 'g'));
    if (m) { const i = txt.search(MALO); r.push('texto «' + [...new Set(m)].join(',') + '»: …' + txt.slice(Math.max(0, i - 60), i + 40).replace(/\s+/g, ' ') + '…'); }
    const de = document.documentElement; if (de.scrollWidth > de.clientWidth + 1) r.push('desborde página ' + de.scrollWidth + '>' + de.clientWidth);
    const sh = document.querySelector('#sheet.open #sheetBody') || document.querySelector('#sheet.open');
    if (sh && sh.scrollWidth > sh.clientWidth + 1) r.push('desborde hoja ' + sh.scrollWidth + '>' + sh.clientWidth);
    // elementos que se salen de la pantalla a la derecha
    const W = innerWidth; const fuera = [...document.querySelectorAll('#view *,#sheet.open *')].filter(e => { if (!e.checkVisibility || !e.checkVisibility({ opacityProperty: true, visibilityProperty: true })) return false; const b = e.getBoundingClientRect(); return b.width > 0 && b.right > W + 1 && !e.closest('[class*=franja],[class*=flot],.bz-escena,.cr-camino,svg'); });
    const hojas = fuera.filter(e => ![...e.children].some(c => fuera.includes(c)));
    if (hojas.length) r.push('fuera de pantalla: ' + hojas.slice(0, 3).map(e => e.tagName + '.' + (typeof e.className === 'string' ? e.className.split(' ')[0] : '') + ' «' + (e.textContent || '').trim().slice(0, 30) + '» right=' + Math.round(e.getBoundingClientRect().right)).join(' | '));
    if (window.__x) r.push('CÓDIGO EJECUTADO __x=' + window.__x);
    if (document.querySelectorAll('img[src="x"],svg[onload],[onerror],[onload]:not(body):not(iframe)').length) r.push('HTML inyectado');
    return r.map(x => etq + ': ' + x);
  }, [etq, MALO.source, quitar || '']);
}
async function barrerTodo(pg, etq, quitar) { let r = []; for (const tb of ['today', 'debts', 'savings', 'progress']) { await irTab(pg, tb); r = r.concat(await barrer(pg, etq + '/' + tb, quitar)); } return r; }
// reparte casos entre N páginas del MISMO navegador
async function pool(br, o, casos, fn, N) { N = N || +(process.env.N || 2); const res = []; let i = 0; const pgs = []; for (let k = 0; k < N; k++) pgs.push(await abrir(br, o));
  await Promise.all(pgs.map(async pg => { while (i < casos.length) { const j = i++; try { res[j] = await fn(pg, casos[j]); } catch (e) { res[j] = { excepcion: e.message.split('\n')[0].slice(0, 200) }; } res[j].caso = casos[j].et || casos[j].n || j; if (o.log) o.log(res[j], casos[j]); } })); return res; }
module.exports = { pool, chromium, APP, abrir, listo, sembrar, restaurar, irTab, barrer, barrerTodo, MALO };
