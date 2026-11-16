// Revisión del inglés de la v8 (solo lectura). Recorre la app en ES y EN con los mismos toques y compara.
// Uso: node ingles.cjs <app/index.html> <estado> <salida.json>   (estado: onb | wiz | base | cards | small | house | tight | split | cuotas | pro)
const { chromium } = require('playwright'); const fs = require('fs');
const [APP, EST, OUT] = process.argv.slice(2);
const W = 440, H = 956;
const SALTAR = new Set(['csv', 'backup', 'fb-wa', 'fb-copy', 'sync-copy', 'sync-on', 'sync-pair', 'sync-join', 'sync-join-go', 'sync-rot', 'sync-stop', 'sync-del', 'sync-confirm', 'sync-show', 'restore', 'close', 'sheet-back', 'full-back', 'set-close', 'set-back', 'ing-back', 'confirm-no', 'tab', 'home', 'tour-skip', 'lang', 'reset', 'wipe', 'ics', 'cal-dl', 'theme']);
const DIRECTAS = ['shCal()', 'shInst()', 'shCurrency()', 'shMore()', 'shFb()', 'shYearlyWhich(S.yearly[0].id)', 'shYearlyAgain(S.yearly[0].id)', 'shYp()', 'shQuin()', 'shPaste()',
  'shBgGroup((bgState().grp[0] || {}).id)', 'shBgList("all")', 'bgDraft = JSON.parse(JSON.stringify(bgState().grp)); shBgColor(bgDraft[0].id)', 'shGasto(((S.pro && S.pro.g) || [])[0] && S.pro.g[0].id)',
  'shPayAll(S.debts[0], { plan: S.debts[0].min, paid: 0 })', 'shDCol(S.debts[0].id)', 'shSettings()', 'wizOpen()'];

// lo que se ve en el alcance actual, más los problemas de ancho
const LEER = () => {
  const conf = document.querySelector('#confirm.open'), sh = document.querySelector('#sheet.open');
  const raiz = conf || sh || document.body;
  const vw = innerWidth;
  const vis = el => { if (!el.checkVisibility({ opacityProperty: true, visibilityProperty: true })) return false; let op = 1; for (let e = el; e && e.nodeType === 1; e = e.parentElement) { op *= parseFloat(getComputedStyle(e).opacity); if (op <= 0.05) return false; } const r = el.getBoundingClientRect(); return r.width >= 1 && r.height >= 1; };
  const camino = el => { const p = []; for (let e = el; e && e !== document.body && e.nodeType === 1; e = e.parentElement) { let i = 0, s = e; while ((s = s.previousElementSibling)) i++; p.unshift(e.tagName.toLowerCase() + (e.id ? '#' + e.id : '') + ':' + i); } return p.join('>'); };
  const T = [], A = [], P = [], L = {};
  const tw = document.createTreeWalker(raiz, NodeFilter.SHOW_TEXT);
  const vistos = new Set();
  for (let n; (n = tw.nextNode());) {
    const t = n.nodeValue.replace(/\s+/g, ' ').trim(); if (!t) continue;
    const el = n.parentElement; if (!el || el.closest('script,style,noscript,template,title,desc,#toast')) continue;
    if (el.closest('svg') && !el.closest('svg text')) continue;
    if (!vis(el)) continue;
    const rg = document.createRange(); rg.selectNodeContents(n); const rr = rg.getBoundingClientRect(); if (rr.width < 0.5 || rr.height < 0.5) continue;
    // recortado por un padre con overflow hidden
    let recorte = '';
    for (let a = el; a && a !== document.documentElement; a = a.parentElement) {
      const sa = getComputedStyle(a);
      if (/(hidden|clip)/.test(sa.overflowX) && a.scrollWidth > a.clientWidth + 1 && !/(auto|scroll)/.test(sa.overflowX)) { const q = a.getBoundingClientRect(); if (rr.right > q.right + 1 || rr.left < q.left - 1) { recorte = 'recortado por ' + a.tagName.toLowerCase() + (a.className ? '.' + String(a.className).split(' ')[0] : ''); break; } }
    }
    const fuera = rr.right > vw + 0.5 || rr.left < -0.5;
    const ell = getComputedStyle(el).textOverflow === 'ellipsis' && el.scrollWidth > el.clientWidth + 1;
    const ac = el.closest('[data-action]');
    T.push(t);
    if (fuera || recorte || ell) P.push({ t, k: camino(el), por: fuera ? 'fuera de pantalla (' + Math.round(rr.left) + '–' + Math.round(rr.right) + ' px)' : ell ? 'cortado con «…»' : recorte });
    // renglones de botones, títulos y rótulos
    const blk = el.closest('button,[data-action],h1,h2,h3,h4,label,.btn,.chip,.pill,th,td');
    if (blk && !vistos.has(blk)) { vistos.add(blk); const tops = new Set(); const r2 = document.createRange(); r2.selectNodeContents(blk); for (const c of r2.getClientRects()) if (c.width > 1) tops.add(Math.round(c.top / 4)); const rb = blk.getBoundingClientRect(); L[camino(blk)] = { n: tops.size, t: blk.innerText.replace(/\s+/g, ' ').trim().slice(0, 90), w: Math.round(rb.width), h: Math.round(rb.height), a: ac ? ac.dataset.action : '' }; }
  }
  for (const el of raiz.querySelectorAll('[aria-label],[placeholder],[title],[alt]')) {
    if (el.closest('#toast')) continue;
    for (const at of ['aria-label', 'placeholder', 'title', 'alt']) { const v = el.getAttribute(at); if (v && /[A-Za-zÀ-ÿ]{2}/.test(v)) A.push(at + ': ' + v.replace(/\s+/g, ' ').trim()); }
  }
  const hs = document.documentElement.scrollWidth > vw + 1 ? 'la página se corre de lado: ' + document.documentElement.scrollWidth + ' px' : '';
  const faltan = (document.body.innerText.match(/⟨[a-zA-Z0-9_]+⟩/g) || []);
  return { donde: conf ? 'confirmacion' : sh ? 'hoja' : 'pantalla', T, A, P, L, hs, faltan };
};

async function abrir(br) {
  const ctx = await br.newContext({ viewport: { width: W, height: H }, deviceScaleFactor: 1, locale: 'es-CR', timezoneId: 'America/Costa_Rica', serviceWorkers: 'block', reducedMotion: 'reduce', acceptDownloads: false });
  const pg = await ctx.newPage(); pg._err = [];
  pg.on('console', m => { if (m.type() === 'error') pg._err.push(m.text().slice(0, 200)); }); pg.on('pageerror', e => pg._err.push(String(e).slice(0, 200)));
  pg.on('dialog', d => d.dismiss().catch(() => {})); ctx.on('page', p => p.close().catch(() => {}));
  await pg.clock.setFixedTime(new Date('2026-11-11T10:00:00-06:00'));
  await pg.goto('file://' + APP); await pg.waitForTimeout(1500);
  await pg.addStyleTag({ content: '#toast{display:none!important}' });
  return pg;
}
const R = { estado: EST, pantallas: [], errores: [] };
async function cap(pg, ruta) { const x = await pg.evaluate(LEER); x.ruta = ruta; x.lang = await pg.evaluate(() => S.lang); x.datos = await pg.evaluate(() => { const o = []; try { (S.debts || []).forEach(d => o.push(d.name)); (S.yearly || []).forEach(d => o.push(d.name)); ((S.pro && S.pro.g) || []).forEach(d => o.push(d.name)); if (S.name) o.push(S.name); } catch (e) {} return o.filter(Boolean); }); R.pantallas.push(x); }

async function reiniciar(pg, tab, lang) {
  await pg.evaluate(([tab, lang]) => {
    try { if (typeof tourI === 'number' && tourI >= 0) endTour(); } catch (e) {}
    try { const c = document.querySelector('#confirm.open'); if (c) { const no = c.querySelector('[data-action=confirm-no]'); if (no) no.click(); if (typeof confirmResolve === 'function') confirmResolve(false); } } catch (e) {}
    try { closeSheet(true); } catch (e) {}
    try { wiz = null; } catch (e) {} try { setScr = null; } catch (e) {}
    S = JSON.parse(window.__SNAP); S.lang = lang; save(true);
    const n = document.querySelector('nav [data-action=tab][data-tab=' + tab + ']');
    if (n) n.click(); else { window.tab = tab; render(); }
    scrollTo(0, 0);
  }, [tab, lang]);
  await pg.waitForTimeout(400);
}
const acciones = pg => pg.evaluate(SALT => {
  const conf = document.querySelector('#confirm.open'), sh = document.querySelector('#sheet.open'), raiz = conf || sh || document.getElementById('view') || document.body;
  const out = [], seen = new Set();
  [...raiz.querySelectorAll('[data-action]')].forEach((e, i) => { const a = e.dataset.action; if (SALT.includes(a)) return; if (!e.checkVisibility()) return; const k = a + '|' + (e.dataset.id || '') + '|' + (e.dataset.k || '') + '|' + (e.dataset.l || ''); if (seen.has(k)) return; seen.add(k); out.push({ k, i }); });
  return out;
}, [...SALTAR]);
const tocar = (pg, i) => pg.evaluate(i => { const conf = document.querySelector('#confirm.open'), sh = document.querySelector('#sheet.open'), raiz = conf || sh || document.getElementById('view') || document.body; const e = [...raiz.querySelectorAll('[data-action]')][i]; if (e) { e.scrollIntoView({ block: 'center' }); e.click(); } }, i);

async function porEstado(pg) {
  await pg.evaluate(k => { if (k === 'pro') { loadDemo('base'); S.pro = { on: true, g: [], q: { on: false, a: 0 } }; save(true); render(); } else loadDemo(k); }, EST); await pg.waitForTimeout(400);
  await pg.evaluate(() => { const y = document.querySelector('#confirm.open [data-action=confirm-yes]'); if (y) y.click(); }); await pg.waitForTimeout(400);
  await pg.evaluate(() => { S.toured = true; save(true); window.__SNAP = JSON.stringify(S); });
  const tabs = (process.env.TABS || 'today,debts,savings,progress').split(',');
  for (const lang of ['es', 'en']) {
    for (const tab of tabs) {
      await reiniciar(pg, tab, lang); await cap(pg, tab);
      const acc = await acciones(pg);
      for (const a of acc) {
        await reiniciar(pg, tab, lang); await tocar(pg, a.i); await pg.waitForTimeout(450);
        await cap(pg, tab + ' › ' + a.k);
        if (EST === 'base') { // segundo nivel dentro de hojas
          const dentro = await pg.evaluate(() => !!(document.querySelector('#sheet.open') || document.querySelector('#confirm.open')));
          if (dentro) {
            const acc2 = await acciones(pg);
            for (const b of acc2.slice(0, 25)) {
              await reiniciar(pg, tab, lang); await tocar(pg, a.i); await pg.waitForTimeout(400);
              await tocar(pg, b.i); await pg.waitForTimeout(400); await cap(pg, tab + ' › ' + a.k + ' › ' + b.k);
            }
          }
        }
      }
    }
    for (const tb of tabs) { // recorrido de cada pestaña
      await reiniciar(pg, tb, lang);
      const ok = await pg.evaluate(tb => { try { startTour(tb); return true; } catch (e) { return String(e); } }, tb); await pg.waitForTimeout(900);
      if (ok !== true) { R.errores.push('tour ' + tb + ': ' + ok); continue; }
      for (let s = 0; s < 12; s++) {
        await cap(pg, 'recorrido ' + tb + ' paso ' + (s + 1));
        const nx = await pg.evaluate(() => { const b = [...document.querySelectorAll('[data-action=tour-next]')].find(e => e.checkVisibility()); if (b) { b.click(); return true; } return false; });
        await pg.waitForTimeout(1000); if (!nx) break;
        if (!(await pg.evaluate(() => typeof tourI === 'number' && tourI >= 0))) break;
      }
    }
    if (process.env.TABS) continue;
    for (const d of DIRECTAS) {
      await reiniciar(pg, 'today', lang);
      const ok = await pg.evaluate(d => { try { eval(d); return true; } catch (e) { return String(e); } }, d); await pg.waitForTimeout(500);
      if (ok === true) await cap(pg, 'directa ' + d); else R.errores.push(d + ': ' + ok);
      if (d === 'wizOpen()') { // pasos de Armá tu plan
        for (let s = 0; s < 10; s++) {
          const ok2 = await pg.evaluate(() => { const b = [...document.querySelectorAll('#view [data-action=wiz-pre],#view [data-action=wiz-next],#view [data-action=wiz-finish]')].find(e => e.checkVisibility() && !e.disabled); if (b) { b.click(); return b.dataset.action || b.innerText; } return ''; });
          await pg.waitForTimeout(700); if (!ok2) break; await cap(pg, 'Armá tu plan paso ' + (s + 2) + ' (' + ok2 + ')');
        }
      }
    }
  }
}
async function bienvenida(br) {
  for (const lang of ['es', 'en']) {
    const pg = await abrir(br);
    await pg.evaluate(() => localStorage.clear()); await pg.reload(); await pg.waitForTimeout(1500);
    await pg.addStyleTag({ content: '#toast{display:none!important}' });
    if (lang === 'en') { await pg.evaluate(() => { const p = document.getElementById('langPill'); if (p) p.click(); else { S.lang = 'en'; render(); } }); await pg.waitForTimeout(600); }
    await cap(pg, 'bienvenida 0');
    for (let s = 1; s < 16; s++) {
      const hizo = await pg.evaluate(() => {
        const f = document.getElementById('onbIn'); const vals = ['500000', '50000', '1450000'];
        window.__k = (window.__k || 0);
        if (f && f.checkVisibility() && !f.value) { f.value = vals[Math.min(window.__k++, 2)]; f.dispatchEvent(new Event('input', { bubbles: true })); }
        const dy = document.getElementById('onbDay'); if (dy && dy.checkVisibility() && !dy.value) { dy.value = '24'; dy.dispatchEvent(new Event('input', { bubbles: true })); }
        const hw = document.querySelector('[data-action=onb-hw]'); if (hw && hw.checkVisibility() && !window.__hw) { hw.click(); window.__hw = 1; }
        const cand = [...document.querySelectorAll('button,[data-action]')].filter(e => e.checkVisibility() && !e.disabled && !/lang|langPill|back|skip|onb-hw/.test((e.dataset.action || '') + e.id));
        const pri = cand.find(e => e.classList.contains('primary')) || cand.find(e => /onb-|th-sig|ob-/.test(e.dataset.action || ''));
        if (pri) { pri.click(); return (pri.dataset.action || '') + ' ' + pri.innerText.replace(/\s+/g, ' ').slice(0, 30); } return '';
      });
      await pg.waitForTimeout(1400); if (!hizo) break; await cap(pg, 'bienvenida ' + s + ' (' + hizo + ')');
    }
    R.errores.push(...pg._err.map(e => lang + ': ' + e)); await pg.context().close();
  }
}
(async () => {
  const br = await chromium.launch();
  try {
    if (EST === 'onb') await bienvenida(br);
    else { const pg = await abrir(br); await porEstado(pg); R.errores.push(...pg._err); }
  } catch (e) { R.errores.push('FALLO: ' + String(e).slice(0, 300)); }
  fs.writeFileSync(OUT, JSON.stringify(R)); await br.close(); console.log(EST, R.pantallas.length, 'pantallas', R.errores.length, 'errores');
})();
