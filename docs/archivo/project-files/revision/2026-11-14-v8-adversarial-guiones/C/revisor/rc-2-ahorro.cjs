// C2 por la interfaz, y el arreglo propuesto (MUTANTE=1: el mismo cambio del autor, «miss = ceil(meta) − round(ahorro)», en una copia).
// Ahorro › Agregué «0.60» (queda ₡1,800,000.60). Lee Progreso «Siguiente paso» y su hoja. Con SEGUIR=1 agrega lo que la hoja dice que falta y vuelve a leer.
const fs = require('fs'), path = require('path');
let APP = '/home/user/Homecoming/app/index.html';
if (process.env.MUTANTE) { const src = fs.readFileSync(APP, 'utf8'), a = 'const miss=Math.ceil(nxt[0]-f);'; if (src.split(a).length !== 2) throw new Error('no calza');
  APP = path.join(__dirname, 'rc-mut-ahorro.html'); fs.writeFileSync(APP, src.replace(a, 'const miss=Math.ceil(nxt[0])-Math.round(f);')); process.on('exit', () => { try { fs.unlinkSync(APP); } catch (e) {} }); }
process.env.APP = APP;
const { abrir, recargar, m } = require('./rc-lib.cjs');
(async () => {
  const { br, pg, errs, listo } = await abrir(); const out = { app: APP, lecturas: [] };
  try {
    await pg.evaluate(() => { loadDemo('base'); S.toured = true; save(true); }); await recargar(pg, listo);
    const agregar = async v => { await pg.click('nav [data-action=tab][data-tab=savings]'); await pg.waitForTimeout(900);
      const b = pg.locator('#view [data-action=fund][data-k=add]:visible'); if (await b.count()) await b.first().click(); else { out.nota = 'sin botón Agregué visible; abro shFund(add)'; await pg.evaluate(() => shFund('add')); }
      await pg.waitForTimeout(900); await pg.fill('#fAmt', ''); await pg.type('#fAmt', v); await pg.click('#sheet [data-action=fund-save]'); await pg.waitForTimeout(1500);
      await pg.evaluate(() => { try { closeSheet(true); } catch (e) {} }); await pg.waitForTimeout(700); };
    const leer = async () => { await pg.click('nav [data-action=tab][data-tab=progress]'); await pg.waitForTimeout(2500);
      const p = await pg.evaluate(() => ({ fondo: document.querySelector('#fundTop .big').innerText.trim(), faltan: (document.querySelector('#savNext .val') || {}).innerText }));
      const sn = pg.locator('#view [data-action=sav-next]:visible'); let h = null;
      if (await sn.count()) { await sn.first().click(); await pg.waitForTimeout(2000);
        h = await pg.evaluate(() => ({ titulo: (document.querySelector('#sheetT') || {}).innerText, meta: (document.querySelector('#sheetBody .big') || {}).innerText, filas: [...document.querySelectorAll('#snRows .runway')].map(r => r.innerText.replace(/\s+/g, ' ').trim()) }));
        await pg.evaluate(() => { try { closeSheet(true); } catch (e) {} }); await pg.waitForTimeout(700); }
      const ahorro = await pg.evaluate(() => S.fund.balance); out.lecturas.push({ ahorroGuardado: ahorro, progreso: p, hoja: h }); return h; };
    await agregar('0.60'); const h = await leer();
    if (process.env.SEGUIR && h) { const fal = m((h.filas.find(f => /faltan/i.test(f)) || '')); out.agrego = fal; await agregar(String(fal)); await leer(); }
    out.errores = errs; console.log(JSON.stringify(out, null, 1));
  } finally { await br.close(); }
})().catch(e => { console.error(e); process.exit(2); });
