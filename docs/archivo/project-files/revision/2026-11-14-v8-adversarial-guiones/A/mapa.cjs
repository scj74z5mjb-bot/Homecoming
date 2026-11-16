// Mapa: qué hojas abre cada toque y qué campos tiene cada una (estado base y cuotas).
const L = require('./lib.cjs');
const VIS = () => { window.__vis = e => e.checkVisibility && e.checkVisibility({ opacityProperty: true, visibilityProperty: true }) && e.getBoundingClientRect().width > 0; };
(async () => { const br = await L.chromium.launch(); const pg = await L.abrir(br);
  const out = {};
  for (const est of (process.env.EST || 'base,cuotas').split(',')) {
    const snap = await L.sembrar(pg, est, process.env.EXTRA);
    for (const tb of ['today', 'debts', 'savings', 'progress']) {
      await L.restaurar(pg, snap); await L.irTab(pg, tb);
      const acc = await pg.evaluate(() => [...document.querySelectorAll('#view [data-action]')].filter(e => e.checkVisibility({ opacityProperty: true, visibilityProperty: true }) && e.getBoundingClientRect().width > 0).map(e => e.dataset.action + (e.dataset.k ? '[' + e.dataset.k + ']' : '') + (e.dataset.id ? '#' + e.dataset.id : '')));
      for (let i = 0; i < acc.length; i++) {
        if (/^(theme|reset|wipe|tab|lang|csv|backup)/.test(acc[i])) continue;
        await L.restaurar(pg, snap); await L.irTab(pg, tb);
        await pg.evaluate(i => { const L = [...document.querySelectorAll('#view [data-action]')].filter(e => e.checkVisibility({ opacityProperty: true, visibilityProperty: true }) && e.getBoundingClientRect().width > 0); if (L[i]) L[i].click(); }, i);
        await pg.waitForTimeout(600);
        const d = await pg.evaluate(() => { const sh = document.querySelector('#sheet.open'); if (!sh) return null; const v = e => e.checkVisibility({ opacityProperty: true, visibilityProperty: true }) && e.getBoundingClientRect().width > 0;
          return { t: ((sh.querySelector('h3') || {}).textContent || '').trim().slice(0, 50), in: [...sh.querySelectorAll('input,textarea,select')].filter(v).map(e => e.id + ':' + e.type + '=' + e.value.slice(0, 20)), b: [...sh.querySelectorAll('[data-action]')].filter(v).map(e => e.dataset.action + (e.dataset.k ? '[' + e.dataset.k + ']' : '')) }; });
        if (d && d.in.length) out[est + '/' + tb + '/' + acc[i]] = d;
      }
    }
  }
  console.log(JSON.stringify(out, null, 0).replace(/\},"/g, '},\n"')); console.log('err', pg._err); await br.close(); })();
