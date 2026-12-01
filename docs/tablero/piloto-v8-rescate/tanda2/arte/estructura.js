// Ayuda: la estructura de cada hoja (hijos de #sheetBody) en la 7.114, para elegir «lo primero que importa».
const { chromium } = require('playwright'); const C = require('./comun');
(async () => { const br = await chromium.launch();
  for (const h of Object.keys(C.HOJAS)) { let ctx, pg; try { [ctx, pg] = await C.abrir(br, h, 'app', 440, 'light'); } catch (e) { console.log(h, 'ERROR', String(e).slice(0, 200)); if (ctx) await ctx.close(); continue; }
    const s = await pg.evaluate(() => [...document.querySelector('#sheet.open #sheetBody').children].map(e => e.tagName.toLowerCase() + (e.id ? '#' + e.id : '') + (e.className && typeof e.className === 'string' ? '.' + e.className.split(' ').join('.') : '') + ' «' + e.innerText.replace(/\s+/g, ' ').trim().slice(0, 45) + '» ' + Math.round(e.getBoundingClientRect().top)));
    console.log('==', h, '| hoja top', await pg.evaluate(() => Math.round(document.querySelector('#sheet.open').getBoundingClientRect().top)), '\n  ' + s.join('\n  ')); await ctx.close(); }
  await br.close(); })();
