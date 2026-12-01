const { chromium } = require('playwright'); const H = require('./h.js'), C = require('./camino.js');
(async () => {
  await H.servir(); const br = await chromium.launch();
  const [ctx, pg] = await H.nuevo(br, 440, 956);
  await C.bienvenida(pg, { lang: 'es', name: 'Dani', debt: 2480000, pay: 74000, sal: 520000, day: 30, hw: 40 }); await C.saltarRecorrido(pg);
  console.log(await pg.evaluate(() => JSON.stringify({
    orden: [...document.querySelector('.pila-body').children].map(c => [c.className, getComputedStyle(c).order, getComputedStyle(c).gridArea, getComputedStyle(c).marginTop]),
    body: [getComputedStyle(document.querySelector('.pila-body')).display, getComputedStyle(document.querySelector('.pila-body')).flexDirection],
    caj2: (c => [c.borderTop, getComputedStyle(document.querySelector('#untilCard'), '::before').content, getComputedStyle(document.querySelector('#untilCard'), '::before').height, getComputedStyle(document.querySelector('#hoursCard'), '::after').content])(getComputedStyle(document.querySelector('#untilCard'))),
    ics: (remindersICS() || '').split(/\r?\n/).filter(l => /RRULE|SUMMARY|DTSTART/.test(l)).slice(0, 6),
    linea: document.querySelector('.pila .linea').innerHTML.slice(0, 200), lineaFont: getComputedStyle(document.querySelector('.pila .linea')).font, doorFont: getComputedStyle(document.querySelector('.pila .door .dl')).font, doorColor: getComputedStyle(document.querySelector('.pila .door .dl')).color
  })));
  await pg.click('#hoursCard'); await pg.waitForTimeout(900);
  console.log('hoja horas', await pg.evaluate(() => { const s = [...document.querySelectorAll('.sheet,#sheet,[role=dialog]')].filter(x => x.offsetParent); return s.map(x => x.id + '.' + x.className + ' | ' + x.innerText.replace(/\s+/g, ' ').slice(0, 80)); }));
  await pg.evaluate(() => closeSheet(true)); await pg.waitForTimeout(600);
  await pg.click('[data-action="tab"][data-tab="debts"]'); await pg.waitForTimeout(1200); await C.saltarRecorrido(pg);
  console.log('fila', await pg.evaluate(() => { const r = document.querySelector('#view .row-btn'); return r ? r.innerHTML.replace(/style="[^"]*"/g, '').slice(0, 500) : 'no hay'; }));
  await br.close(); H.cerrar();
})();
