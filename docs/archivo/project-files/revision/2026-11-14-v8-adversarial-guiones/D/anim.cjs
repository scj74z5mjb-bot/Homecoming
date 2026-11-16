// D · interrupciones durante animaciones: (1) los carretes de las horas de Hoy después de «Ya pagué»: tema del sistema (Automático) y recarga a 150/600 ms;
// (2) «Entrar» de Tus horas (salida de 650 ms): tema del sistema y recarga a mitad. Mide la cifra final contra el dato y que se llegue a Hoy.
const { abrir, URL0 } = require('./lib.cjs');
(async () => { const { br, ctx, pg, errores, ir, listo } = await abrir(); await ir();
  await pg.evaluate(() => { loadDemo('base'); S.toured = true; S.theme = 'auto'; save(true); }); const SNAP = await pg.evaluate(() => JSON.stringify(S));
  const CIFRAS = () => [...document.querySelectorAll('#view [data-roll]')].filter(e => e.checkVisibility()).map(e => ({ ve: e.innerText.replace(/\s+/g, ''), dato: hrs(+e.dataset.roll), reel: !!e.querySelector('.reel') }));
  for (const [que, ms] of [['nada', 0], ['tema', 150], ['tema', 600], ['tema', 1200], ['recarga', 150], ['recarga', 600]]) {
    await pg.emulateMedia({ colorScheme: 'light' }); await pg.evaluate(sn => { localStorage.clear(); localStorage.setItem(KEY, sn); }, SNAP); await pg.reload(); await listo(); await pg.waitForTimeout(2500);
    const e0 = errores.length; await pg.click('#view .pila [data-action=pay]'); await pg.waitForTimeout(700); await pg.click('#sheet [data-action=pay-confirm]');
    await pg.waitForTimeout(260 + ms); // el aviso y los carretes empiezan a los 260 ms
    const rodando = await pg.evaluate(() => !!document.querySelector('#view .reel'));
    if (que === 'tema') await pg.emulateMedia({ colorScheme: 'dark' });
    if (que === 'recarga') { await pg.reload(); await listo(); }
    await pg.waitForTimeout(3500);
    const c = await pg.evaluate(CIFRAS); const mal = c.filter(x => x.ve !== x.dato || x.reel); const pagos = await pg.evaluate(() => JSON.parse(localStorage.getItem(KEY)).payments.length);
    console.log('carretes |', que, ms, 'ms | rodaba:', rodando, '| cifras', JSON.stringify(c), '| pagos guardados', pagos, mal.length ? '  <<< cifra distinta del dato' : '', errores.length > e0 ? 'errores ' + errores.slice(e0).join(' | ') : '');
  }
  // Tus horas: «Entrar» y algo a mitad de la salida
  for (const [que, ms] of [['nada', 0], ['tema', 300], ['tema', 640], ['recarga', 300]]) {
    await pg.emulateMedia({ colorScheme: 'light' }); await pg.evaluate(() => localStorage.clear()); await pg.reload(); await listo(); await pg.waitForTimeout(500);
    await pg.evaluate(() => { S.theme = 'auto'; save(true); });
    const b = n => pg.getByRole('button', { name: n, exact: true }).first().click({ timeout: 5000 });
    await b('Empezar'); await pg.waitForTimeout(400); await b('Saltar'); await pg.waitForTimeout(400);
    await pg.fill('#onbIn', '500000'); await b('Siguiente'); await pg.waitForTimeout(400); await pg.fill('#onbIn', '50000'); await b('Siguiente'); await pg.waitForTimeout(400);
    await pg.fill('#onbIn', '850000'); await pg.fill('#onbDay', '24'); await b('Siguiente'); await pg.waitForTimeout(400);
    await pg.click('[data-action=onb-hw] >> nth=0'); await b('Ver mis horas'); await pg.waitForTimeout(2600);
    await pg.click('#view [data-action=th-sig]'); await pg.waitForTimeout(1400); const e0 = errores.length;
    await pg.click('#view [data-action=onb-finish]'); await pg.waitForTimeout(ms);
    if (que === 'tema') await pg.emulateMedia({ colorScheme: 'dark' });
    if (que === 'recarga') { await pg.reload(); await listo(); }
    await pg.waitForTimeout(2500);
    const r = await pg.evaluate(() => ({ onb: onb(), paso: onbStep, tab, onboarded: JSON.parse(localStorage.getItem(KEY) || '{}').onboarded, th: window.__v8Th ? __v8Th() : null, panel: !!document.querySelector('.th-panel') }));
    console.log('Tus horas Entrar |', que, ms, 'ms |', JSON.stringify(r), errores.length > e0 ? 'errores ' + errores.slice(e0).join(' | ') : '');
    if (r.onb) { // ¿se puede entrar con otro toque?
      const ok = await pg.evaluate(() => !!document.querySelector('#view [data-action=onb-finish]')); if (ok) { await pg.click('#view [data-action=th-sig]').catch(() => {}); await pg.waitForTimeout(1400); await pg.click('#view [data-action=onb-finish]').catch(() => {}); await pg.waitForTimeout(2000); }
      console.log('   segundo intento →', JSON.stringify(await pg.evaluate(() => ({ onb: onb(), th: window.__v8Th ? __v8Th() : null }))));
    }
  }
  console.log('errores', errores); await br.close(); })();
