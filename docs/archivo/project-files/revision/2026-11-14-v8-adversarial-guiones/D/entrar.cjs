// D · D3: el teléfono cambia de claro a oscuro (tema «Automático») durante la salida de «Entrar» en Tus horas.
const { abrir } = require('./lib.cjs');
(async () => { const { br, pg, errores, ir, listo } = await abrir(); await ir();
  for (const [que, ms] of [['nada', 0], ['tema', 300]]) {
    await pg.emulateMedia({ colorScheme: 'light' }); await pg.evaluate(() => localStorage.clear()); await pg.reload(); await listo(); await pg.waitForTimeout(500);
    await pg.evaluate(() => { S.theme = 'auto'; save(true); });
    const b = n => pg.getByRole('button', { name: n, exact: true }).first().click({ timeout: 5000 });
    await b('Empezar'); await pg.waitForTimeout(400); await b('Saltar'); await pg.waitForTimeout(400);
    await pg.fill('#onbIn', '500000'); await b('Siguiente'); await pg.waitForTimeout(400); await pg.fill('#onbIn', '50000'); await b('Siguiente'); await pg.waitForTimeout(400);
    await pg.fill('#onbIn', '850000'); await pg.fill('#onbDay', '24'); await b('Siguiente'); await pg.waitForTimeout(400);
    await pg.click('[data-action=onb-hw] >> nth=0'); await b('Ver mis horas'); await pg.waitForTimeout(2600);
    await pg.click('#view [data-action=th-sig]'); await pg.waitForTimeout(1400);
    await pg.click('#view [data-action=onb-finish]'); await pg.waitForTimeout(ms);
    if (que === 'tema') await pg.emulateMedia({ colorScheme: 'dark' });
    await pg.waitForTimeout(2000);
    const VER = () => { const bar = document.querySelector('.brand-bar'), s = document.querySelector('#view>section.th'); const vis = e => e && e.checkVisibility({ opacityProperty: true }) && parseFloat(getComputedStyle(e).opacity) > 0.05;
      return { bienvenida: onb(), barraOpacidad: bar ? bar.style.opacity || getComputedStyle(bar).opacity : null, seccion: s ? s.className : null, th: __v8Th(), botones: s ? [...s.querySelectorAll('[data-action]')].map(e => e.dataset.action + (vis(e) ? '' : '(invisible)') + ':' + (e.innerText || '').trim()).join(' | ') : '' }; };
    console.log('\n' + que + ' a ' + ms + ' ms →', JSON.stringify(await pg.evaluate(VER)));
    for (let i = 1; i <= 6 && await pg.evaluate(() => onb()); i++) {
      const vis = await pg.evaluate(() => { const e = [...document.querySelectorAll('#view section.th [data-action=th-sig],#view section.th [data-action=onb-finish]')].find(e => !e.classList.contains('th-oculto')); return e ? e.dataset.action : null; });
      if (!vis) { console.log('  toque', i, ': no hay botón visible'); break; }
      await pg.click('#view [data-action=' + vis + ']'); await pg.waitForTimeout(1500);
      console.log('  toque', i, 'en', vis, '→', JSON.stringify(await pg.evaluate(VER)));
    }
    if (!(await pg.evaluate(() => onb()))) console.log('  en Hoy · barra de arriba opacidad', await pg.evaluate(() => { const b = document.querySelector('.brand-bar'); return b ? [b.style.opacity, getComputedStyle(b).opacity] : null; }));
  }
  console.log('errores', errores); await br.close(); })();
