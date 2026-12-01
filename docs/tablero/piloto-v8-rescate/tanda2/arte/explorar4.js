// Exploración 4 (7.114, 440 de día): bienvenida paso a paso, estado vacío por pestaña, Hoy después de pagar, Ajustes, álbum, sticker de cerca, aviso de logro, Armá tu plan.
const { chromium } = require('playwright'); const L = require('../../lib'); const dib = require('./dib');
const b = (pg, n) => pg.getByRole('button', { name: n, exact: true }).first().click({ timeout: 4000 });
const log = async (pg, nombre, sel) => { const d = await dib(pg, sel); const g = {}; for (const x of d) { const k = x.en + ' ' + x.k; g[k] = g[k] ? g[k] + 1 : 1; } const caja = d.filter(x => !/bz-|house/.test(x.en)).map(x => x.k + ' ' + x.caja.join(',')); console.log(nombre.padEnd(34), d.length, JSON.stringify(caja).slice(0, 300), d.some(x => /bz-|house/.test(x.en)) ? '· escena: ' + d.filter(x => /bz-|house/.test(x.en)).length + ' piezas' : ''); };
(async () => { const br = await chromium.launch(); let [ctx, pg] = await L.nuevo(br, 440, 956);
  await log(pg, 'bienvenida (primera)'); await b(pg, 'Empezar'); await pg.waitForTimeout(800); await log(pg, 'nombre');
  await b(pg, 'Saltar'); await pg.waitForTimeout(800); await log(pg, 'pregunta 1 (deuda)');
  await pg.fill('#onbIn', '500000'); await b(pg, 'Siguiente'); await pg.waitForTimeout(800); await log(pg, 'pregunta 2');
  await pg.fill('#onbIn', '50000'); await b(pg, 'Siguiente'); await pg.waitForTimeout(800); await log(pg, 'pregunta 3 (salario)');
  await pg.fill('#onbIn', '1450000'); await pg.fill('#onbDay', '24'); await b(pg, 'Siguiente'); await pg.waitForTimeout(800); await log(pg, 'pregunta horas (reloj)');
  await pg.click('[data-action=onb-hw] >> nth=0'); await b(pg, 'Ver mis horas'); await pg.waitForTimeout(2600); await log(pg, 'revelación (puerta)');
  await b(pg, 'Entrar'); await pg.waitForTimeout(1500); if (await pg.evaluate(() => typeof tourI === 'number' && tourI >= 0)) { await log(pg, 'recorrido abierto'); await pg.evaluate(() => endTour()); await pg.waitForTimeout(500); }
  for (const tab of ['today', 'debts', 'savings', 'progress']) { await pg.click(`nav [data-action=tab][data-tab=${tab}]`); await pg.waitForTimeout(1000); await log(pg, 'con 1 deuda sin plan · ' + tab); }
  await ctx.close();
  [ctx, pg] = await L.nuevo(br, 440, 956); await L.estado(pg, 'vacio', 'light');
  for (const tab of ['today', 'debts', 'savings', 'progress']) { await pg.click(`nav [data-action=tab][data-tab=${tab}]`); await pg.waitForTimeout(1000); await log(pg, 'vacío · ' + tab); }
  await pg.click('nav [data-action=tab][data-tab=today]'); await pg.waitForTimeout(800);
  const wb = await pg.$('#view #wizBanner [data-action]'); console.log('wizBanner acciones', await pg.evaluate(() => [...document.querySelectorAll('#wizBanner [data-action]')].map(e => e.dataset.action + '«' + e.innerText.trim() + '»')));
  await ctx.close();
  [ctx, pg] = await L.nuevo(br, 440, 956); await L.estado(pg, 'base', 'light');
  await pg.click('#view [data-action=pay]'); await pg.waitForTimeout(1500); await pg.click('#sheet [data-action=pay-confirm]'); await pg.waitForTimeout(3500); await log(pg, 'Hoy después de pagar');
  await pg.evaluate(() => { const t = document.querySelector('#toast'); return t && t.className; }).then(x => console.log('toast clase', x));
  await pg.click('[data-action=settings-open], [data-action=gear], header [data-action]').catch(e => console.log('sin engranaje directo', String(e).slice(0, 80)));
  await pg.waitForTimeout(1500); await log(pg, 'Ajustes'); console.log(await pg.evaluate(() => [...document.querySelectorAll('header [data-action], #top [data-action]')].map(e => e.dataset.action)));
  await ctx.close();
  [ctx, pg] = await L.nuevo(br, 440, 956); await L.estado(pg, 'base', 'light'); await pg.click('nav [data-action=tab][data-tab=progress]'); await pg.waitForTimeout(1000);
  await pg.click('#view [data-action=album]'); await pg.waitForTimeout(1800); const al = await dib(pg, '#sheet.open'); console.log('álbum', al.length, 'dibujos; tamaños', JSON.stringify([...new Set(al.map(x => x.caja[2] + 'x' + x.caja[3]))]), 'claves', JSON.stringify(al.map(x => x.k)));
  await pg.click('#sheet [data-action=stk-zoom].on'); await pg.waitForTimeout(1800); await log(pg, 'sticker de cerca');
  await pg.evaluate(() => console.log(document.querySelector('#sheet.open') && document.querySelector('#sheet.open').className));
  await ctx.close();
  [ctx, pg] = await L.nuevo(br, 440, 956); await L.estado(pg, 'base', 'light'); await pg.addStyleTag({ content: '#toast{display:block!important}' });
  await pg.evaluate(() => { toast(t('ach_new', { name: t('ach_' + achievements()[0].id) })); }).catch(e => console.log('toast', String(e).slice(0, 120))); await pg.waitForTimeout(800);
  console.log('aviso de logro', JSON.stringify(await dib(pg, '#toast')), await pg.evaluate(() => document.querySelector('#toast').className + ' «' + document.querySelector('#toast').innerText + '»'));
  await ctx.close();
  [ctx, pg] = await L.nuevo(br, 440, 956); await L.estado(pg, 'base', 'light'); await pg.click('nav [data-action=tab][data-tab=debts]'); await pg.waitForTimeout(1000); await pg.click('#view [data-action=wiz-open]'); await pg.waitForTimeout(1500);
  for (let i = 0; i < 7; i++) { await log(pg, 'Armá tu plan paso ' + await pg.evaluate(() => wiz && wiz.step)); const ok = await pg.evaluate(() => { const x = [...document.querySelectorAll('#view button')].find(e => /^(Siguiente|Empezar|Seguir|Listo|Usar este)/.test(e.innerText.trim())); if (x) { x.click(); return x.innerText.trim(); } return null; }); if (!ok) break; await pg.waitForTimeout(1200); }
  await ctx.close(); await br.close(); })();
