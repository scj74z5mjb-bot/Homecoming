const { abrir, ESTADO, TEXTO } = require('./lib.cjs');
(async () => { const { br, pg, errores, ir } = await abrir();
  await ir();
  for (let i = 0; i < 9; i++) {
    const st = await pg.evaluate(ESTADO);
    const acc = await pg.evaluate(() => [...document.querySelectorAll('#view [data-action],#view input')].filter(e => e.checkVisibility()).map(e => (e.dataset.action || ('input#' + e.id)) + (e.dataset.l ? ':' + e.dataset.l : '') + (e.dataset.h ? ':' + e.dataset.h : '') + ' «' + (e.textContent || e.placeholder || '').trim().slice(0, 25) + '»'));
    console.log(i, JSON.stringify(st), acc.join(' | '));
    // llenar
    await pg.evaluate(() => { const f = document.querySelector('#view input#onbIn'); if (f) { const st = onbStep; f.value = st === 1 ? 'Ana' : st <= 3 ? '600000' : '150000'; f.dispatchEvent(new Event('input', { bubbles: true })); } const h = document.querySelector('#view [data-action=onb-hw][data-h="48"]'); if (h) h.click(); });
    await pg.waitForTimeout(300);
    await pg.evaluate(() => { const b = document.querySelector('#view [data-action=onb-next]') || document.querySelector('#view [data-action=onb-finish]'); if (b) b.click(); });
    await pg.waitForTimeout(1200);
  }
  console.log('err', errores); await br.close(); })();
