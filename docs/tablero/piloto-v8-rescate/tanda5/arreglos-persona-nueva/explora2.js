const { chromium } = require('playwright'); const H = require('./h.js'), C = require('./camino.js');
(async () => {
  await H.servir(); const br = await chromium.launch();
  const [ctx, pg] = await H.nuevo(br, 440, 956);
  await C.bienvenida(pg, { lang: 'es', name: 'Dani', debt: 2480000, pay: 74000, sal: 520000, day: 30, hw: 40 }, 'revela');
  console.log('revela', await pg.evaluate(() => JSON.stringify({ step: onbStep, txt: document.querySelector('#view').innerText.replace(/\s+/g, ' ').slice(0, 500), acts: [...document.querySelectorAll('#view [data-action]')].filter(b => b.offsetParent).map(b => b.dataset.action + ':' + b.innerText.trim()) })));
  const a = await pg.evaluate(() => [...document.querySelectorAll('#view [data-action]')].filter(b => b.offsetParent).map(b => b.dataset.action).pop());
  await pg.click(`#view [data-action="${a}"]`); await pg.waitForTimeout(2500);
  console.log('tras', await pg.evaluate(() => JSON.stringify({ tab, tourI, acts: [...document.querySelectorAll('[data-action]')].filter(b => b.offsetParent && /tour/.test(b.dataset.action)).map(b => b.dataset.action + ':' + b.innerText.trim()), debts: S.debts, payday: S.payday })));
  await pg.screenshot({ path: 'capturas/x-tour.png' });
  await C.saltarRecorrido(pg);
  await pg.screenshot({ path: 'capturas/x-hoy.png' });
  console.log('hoy', await pg.evaluate(() => { const v = document.querySelector('#view'); const out = []; const w = (e, dp) => { if (dp > 5) return; for (const c of e.children) { const r = c.getBoundingClientRect(); if (!r.height) continue; out.push(' '.repeat(dp * 2) + c.tagName.toLowerCase() + (c.id ? '#' + c.id : '') + (c.className && typeof c.className === 'string' ? '.' + c.className.trim().split(/\s+/).join('.') : '') + ' [' + Math.round(r.top + scrollY) + ',' + Math.round(r.height) + '] ' + (c.children.length ? '' : c.innerText.trim().slice(0, 50))); if (!/^(svg|img)$/i.test(c.tagName)) w(c, dp + 1); } }; w(v, 0); return out.join('\n'); }));
  console.log('err', pg._err);
  await br.close(); H.cerrar();
})();
