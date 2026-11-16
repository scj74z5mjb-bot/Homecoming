// ¿El arreglo de C1 (fitRound en las filas del anillo) crea otra diferencia? Copia de la app en esta carpeta con las filas del anillo = fitRound(saldos, total redondeado).
// Estado: el que rc-1-usonormal.cjs CAMINO=A dejó por la interfaz (pólizas con céntimos + «Ya pagué»): 620000, 6343345.30, 9091617.40.
// Lee el anillo y, tocando la fila de Carro, su hoja. Sin MUTANTE corre contra la app real.
const fs = require('fs'), path = require('path');
let APP = '/home/user/Homecoming/app/index.html';
if (process.env.MUTANTE) { const L = fs.readFileSync(APP, 'utf8').split('\n'); const i = L.findIndex(l => l.startsWith('  const rows=live.map((d,i)=>`<button class="row-btn" data-action="dhist"'));
  if (i < 0 || L.filter(l => l.startsWith('  const rows=live.map((d,i)=>`<button class="row-btn" data-action="dhist"')).length !== 1 || L[i].split('${money(d.balance)}').length !== 2) throw new Error('no calza');
  L[i] = L[i].replace('  const rows=live.map(', '  const FRm=fitRound(live.map(d=>d.balance),Math.round(total)),rows=live.map(').replace('${money(d.balance)}', '${money(FRm[i])}');
  APP = path.join(__dirname, 'rc-mut-anillo.html'); fs.writeFileSync(APP, L.join('\n')); process.on('exit', () => { try { fs.unlinkSync(APP); } catch (e) {} }); }
process.env.APP = APP;
const { abrir, recargar, m } = require('./rc-lib.cjs');
(async () => {
  const { br, pg, errs, listo } = await abrir(); const out = { app: APP };
  try {
    await pg.evaluate(() => { loadDemo('base'); S.toured = true; const b = { d1: 620000, d2: 6343345.3, d3: 9091617.4 }; S.debts.forEach(d => d.balance = b[d.id]); save(true); });
    await recargar(pg, listo);
    await pg.click('nav [data-action=tab][data-tab=debts]'); await pg.waitForTimeout(2500);
    out.deudas = await pg.evaluate(() => ({ franja: document.querySelector('#totalCard .big').innerText, paradas: [...document.querySelectorAll('#dList .rc-parada')].map(f => [f.querySelector('.rc-nombre').innerText.trim(), f.querySelector('.amt').innerText.trim()]) }));
    await pg.click('#totalCard [data-action=total]'); await pg.waitForTimeout(2500);
    out.anillo = await pg.evaluate(() => ({ centro: [...document.querySelectorAll('#ringC text')].map(t => t.textContent), filas: [...document.querySelectorAll('#sheet .ring-rows .row-btn')].map(b => [b.dataset.id, b.querySelector('.amt').innerText.trim()]) }));
    await pg.click('#sheet .ring-rows .row-btn[data-id="d3"]'); await pg.waitForTimeout(2000);
    out.hojaCarro = await pg.evaluate(() => [...document.querySelectorAll('#dvRows .runway, #sheetBody .runway')].map(r => r.innerText.replace(/\s+/g, ' ').trim()).slice(0, 6));
    out.cuenta = { centro: m(out.anillo.centro[1]), sumaFilas: out.anillo.filas.reduce((a, f) => a + m(f[1]), 0), carroAnillo: m((out.anillo.filas.find(f => f[0] === 'd3') || [])[1]), carroParada: m((out.deudas.paradas.find(p => p[0] === 'Carro') || [])[1]), carroHoja: m((out.hojaCarro.find(r => /saldo|debés|falta/i.test(r)) || '')) };
    out.errores = errs; console.log(JSON.stringify(out, null, 1));
  } finally { await br.close(); }
})().catch(e => { console.error(e); process.exit(2); });
