const D = '/mnt/project-files/diseno/v8-piloto/tanda5/reacomodo-deudas';
const { chromium } = require('playwright'); const L = require(D + '/lib'); const E = require(D + '/estados');
(async () => { await L.servir(); const br = await chromium.launch();
 const [ctx, pg] = await L.nuevo(br, 440, 956); await E.capa(pg);
 await pg.evaluate(() => { loadDemo('cuotas'); S.debts.forEach(d=>{ d.name=d.name.replace(' en Gollo','').replace(' Credix',''); }); S.theme='light'; S.toured = true; S.tips = { today: true, debts: true, savings: true, progress: true }; S.swHint = true; save(true); applyTheme(); tab = 'today'; render(); const H = document.documentElement; H.dataset.reacOrden = 'lista'; H.dataset.reacPlegar = '1'; });
 await E.deudas(pg, 'camino'); await pg.waitForTimeout(700);
 await pg.click('#cuoGroup'); await pg.waitForTimeout(1200);
 // BOCETO «la hoja dice pagado» (PAGADO=1): en las compras con pago anotado este mes, «toca pagar el N» pasa a la frase que la app ya usa en Hoy, t('paid_on').
 if (process.env.PAGADO) { const r = await pg.evaluate(() => { const out = []; const mp = monthPayments(); document.querySelectorAll('#sheetBody .row-btn[data-id]').forEach(b => { const x = mp.find(z => z.d.id === b.dataset.id); const sm = b.querySelector('small'); if (!x || !x.paid || !sm) return; const antes = sm.textContent, fr = t('paid_on', { day: ordDay(new Date(x.paid.date + 'T12:00').getDate()) }), pts = sm.querySelectorAll('.pt'); if (pts.length) pts[pts.length - 1].textContent = fr; else { const i = antes.lastIndexOf('·'); if (i < 0) return; sm.textContent = antes.slice(0, i + 1) + ' ' + fr; } out.push([antes, sm.textContent]); }); return out; }); console.log(JSON.stringify(r)); }
 await pg.screenshot({ path: process.env.PAGADO ? 'hoja-pagado-cuotas-440-dia.png' : 'hoja-cuotas-440-dia.png' });
 console.log(await pg.evaluate(() => document.querySelector('#sheetBody').innerText));
 // medidas del camino con cuotas a 320: nada fuera de pantalla
 await br.close(); L.cerrar(); })();
