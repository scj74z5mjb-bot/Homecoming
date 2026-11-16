// Estado al que llega la persona si sigue el arreglo propuesto de C2 (ahorro ₡2,399,999.60): texto completo de Progreso (tarjeta del ahorro) y de la hoja «Siguiente paso», app real vs copia con el arreglo.
const fs = require('fs'), path = require('path');
let APP = '/home/user/Homecoming/app/index.html';
if (process.env.MUTANTE) { const src = fs.readFileSync(APP, 'utf8'), a = 'const miss=Math.ceil(nxt[0]-f);'; if (src.split(a).length !== 2) throw new Error('no calza');
  APP = path.join(__dirname, 'rc-mut-ahorro2.html'); fs.writeFileSync(APP, src.replace(a, 'const miss=Math.ceil(nxt[0])-Math.round(f);')); process.on('exit', () => { try { fs.unlinkSync(APP); } catch (e) {} }); }
process.env.APP = APP;
const { abrir, recargar } = require('./rc-lib.cjs');
(async () => { const { br, pg, errs, listo } = await abrir(); const o = { app: APP };
  try { await pg.evaluate(() => { loadDemo('base'); S.toured = true; S.fund.balance = 2399999.6; S.fund.log.push({ id: 'fx', date: '2026-11-14', amount: 599999.6 }); save(true); }); await recargar(pg, listo);
    await pg.click('nav [data-action=tab][data-tab=progress]'); await pg.waitForTimeout(2500);
    o.tarjeta = await pg.evaluate(() => { const e = document.querySelector('#savNext') ; const c = e && e.closest('.card, section'); return (c || e || {}).innerText.replace(/\s+/g, ' ').slice(0, 300); });
    await pg.locator('#view [data-action=sav-next]:visible').first().click(); await pg.waitForTimeout(2000);
    o.hoja = await pg.evaluate(() => document.querySelector('#sheetBody').innerText.replace(/\s+/g, ' ').slice(0, 400));
    o.motor = await pg.evaluate(() => savNext()); o.errores = errs.filter(e => !/ERR_FILE/.test(e)); console.log(JSON.stringify(o, null, 1));
  } finally { await br.close(); } })().catch(e => { console.error(e); process.exit(2); });
