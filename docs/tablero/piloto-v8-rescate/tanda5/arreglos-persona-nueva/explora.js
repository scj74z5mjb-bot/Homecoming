// Exploración: recorre la bienvenida por el camino real e imprime lo que hay en cada paso (texto corto, sin imágenes).
const { chromium } = require('playwright'); const H = require('./h.js');
(async () => {
  await H.servir(); const br = await chromium.launch();
  const [ctx, pg] = await H.nuevo(br, 440, 956);
  const ver = async n => { const o = await pg.evaluate(() => ({ step: typeof onbStep !== 'undefined' ? onbStep : null, txt: document.querySelector('#view').innerText.replace(/\s+/g, ' ').slice(0, 420), btns: [...document.querySelectorAll('#view button,[data-action]')].filter(b => b.offsetParent).map(b => (b.dataset.action || '') + ':' + b.innerText.trim().slice(0, 24)).slice(0, 14), ins: [...document.querySelectorAll('#view input')].map(i => i.id) })); console.log(n, JSON.stringify(o)); };
  await ver('0');
  await pg.click('[data-action="onb-next"]'); await pg.waitForTimeout(900); await ver('1');
  await pg.fill('#onbName', 'Dani'); await pg.click('[data-action="onb-next"]'); await pg.waitForTimeout(900); await ver('2');
  await pg.fill('#onbIn', '2480000'); await pg.click('[data-action="onb-next"]'); await pg.waitForTimeout(900); await ver('3');
  await pg.fill('#onbIn', '74000'); await pg.click('[data-action="onb-next"]'); await pg.waitForTimeout(900); await ver('4');
  await pg.fill('#onbIn', '520000'); await pg.fill('#onbDay', '30'); await pg.click('[data-action="onb-next"]'); await pg.waitForTimeout(900); await ver('5');
  console.log('html5', await pg.evaluate(() => document.querySelector('#view').innerHTML.replace(/src="data:[^"]*"/g, 'src=""').slice(0, 1800)));
  await br.close(); H.cerrar();
})();
