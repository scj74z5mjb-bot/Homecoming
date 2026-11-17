// Copia de la sonda de Revisión (17 nov, revision/2026-11-17-v8-filas-44-46-48b-guiones/fila47/), igual salvo esta cabecera y las rutas por defecto.
// Falla con 1a8f15cc. VIEJA = una app sin la capa 66: git worktree add /tmp/claude-0/wt-3afd 3afd7e72. Uso (desde pruebas/): NODE_PATH=$(npm root -g) VIEJA=/tmp/claude-0/wt-3afd/app/index.html node v8/moneda-ocultos.cjs
// Revisión 17 nov · fila 47 (pedido del revisor independiente): campos de monto que nacen escondidos y se muestran sin otro render, y dos que
// ninguna prueba abría (bAmt, bgAmt). La capa 66 los envuelve aunque estén escondidos; ahí el ancho de antes da 0 y no se guarda.
// Lo esperado sale del spec 6v8.38: «El campo no cambia de tamaño»: la caja (x, ancho, alto) igual a la de la misma pantalla en 3afd7e72 (±0,5 px),
// dentro de la pantalla, y con el símbolo S.cur. Uso: NUEVA=<index.html> VIEJA=<index.html> DATOS=<pruebas/galeria-v8/datos/> node ocultos.cjs
const { chromium } = require('playwright'); const fs = require('fs');
const KEY = 'homecoming.v7.proto';
const P = [
  ['quincena', 'base', 'sSal', async pg => { await pg.evaluate(() => { S.aguinaldo = 400000; shIng(true); }); await pg.waitForTimeout(700); await pg.click('[data-action="pf-qm"][data-v="q"]'); }, 'sQ1'],
  ['poliza-deuda-nueva', 'base', null, async pg => { await pg.evaluate(() => { tab = 'debts'; render(); shDebt(''); }); await pg.waitForTimeout(700); await pg.click('#dType [data-v="loan"]'); }, 'dIns'],
  ['poliza-plan-paso-1', 'base', null, async pg => { await pg.evaluate(() => { S.debts = []; S.payments = []; save(true); render(); wizOpen(); wiz.step = 1; renderWiz(); }); await pg.waitForTimeout(700); await pg.click('#wType [data-v="loan"]'); }, 'wIns'],
  ['saldo-deuda-de-cuotas', 'cuotas', null, async pg => { const ok = await pg.evaluate(() => { const d = S.debts.find(x => x.type === 'cuotas' && x.balance > .005); if (!d) return false; tab = 'debts'; render(); shDebt(d.id); return true; });
    if (!ok) throw new Error('no hay deuda a cuotas en los datos'); await pg.waitForTimeout(700); await pg.click('#dType [data-v="card"]'); }, 'dBal'],
  ['cambiar-mi-pago', 'base', null, async pg => { await pg.evaluate(() => { shBudget(); }); }, 'bAmt'],
  ['pro-anotar-gasto', 'pro', null, async pg => { const ok = await pg.evaluate(() => { const B = bgState(); const g = B && B.grp && B.grp[0]; if (!g) return false; shBgGroup(g.id); return true; });
    if (!ok) throw new Error('el PRO de los datos no tiene grupos'); }, 'bgAmt'],
];
async function abrir(br, app, W, datos, paso) {
  const ctx = await br.newContext({ serviceWorkers: 'block', timezoneId: 'America/Costa_Rica', viewport: { width: W, height: { 440: 956, 390: 844, 320: 568 }[W] } });
  const val = datos === 'base' ? null : JSON.stringify(JSON.parse(fs.readFileSync((process.env.DATOS || require('path').join(__dirname, '..', 'galeria-v8', 'datos') + '/') + datos + '.json', 'utf8')).S);
  await ctx.addInitScript(({ key, val }) => { if (sessionStorage.getItem('__g')) return; sessionStorage.setItem('__g', '1'); try { localStorage.clear(); if (val) localStorage.setItem(key, val); } catch (e) {} }, { key: KEY, val });
  const pg = await ctx.newPage(); const err = []; pg.on('pageerror', e => err.push(String(e.message).slice(0, 140)));
  await pg.clock.setFixedTime(new Date('2026-11-11T10:00:00-06:00')); await pg.goto('file://' + app); await pg.waitForFunction(() => typeof loadDemo === 'function'); await pg.waitForTimeout(600);
  await pg.evaluate(base => { if (base) loadDemo('base'); S.demo = false; S.onboarded = true; S.toured = true; S.tourStep = null; S.lang = 'es'; S.cur = '₡'; S.tips = { today: 1, debts: 1, savings: 1, progress: 1 };
    S.nudge = { k36: '2026-11-11', yp: localISO(paydays().next) }; S.tasaUnaVez = { d: '2026-11-10', ok: 1 }; save(true); render(); }, datos === 'base');
  let fallo = null; try { await paso(pg); } catch (e) { fallo = String(e.message).slice(0, 120); }
  await pg.waitForTimeout(700);
  return { ctx, pg, err, fallo };
}
const medir = (pg, id) => pg.evaluate(id => { const i = document.getElementById(id); if (!i || !i.checkVisibility()) return null; const r = i.getBoundingClientRect(), w = i.parentElement;
  const s = w && w.classList.contains('mn-amt') ? w.querySelector(':scope>.mn-sym') : null;
  return { x: Math.round(r.left * 10) / 10, ancho: Math.round(r.width * 10) / 10, alto: Math.round(r.height * 10) / 10, der: Math.round(r.right), vw: innerWidth, simbolo: s ? s.textContent : null,
    envoltura: w && w.classList.contains('mn-amt') ? getComputedStyle(w).display + (w.style.width ? ' ' + w.style.width : '') : null }; }, id);
(async () => {
  const br = await chromium.launch(process.env.CHROME ? { executablePath: process.env.CHROME } : {}); let total = 0, malos = 0;
  const reg = (ok, que) => { total++; if (!ok) { malos++; console.log('MAL  ' + que); } };
  for (const [nom, datos, , paso, id] of P) for (const W of [440, 390, 320]) {
    const n = await abrir(br, (process.env.NUEVA || require('path').join(__dirname, '..', '..', 'app', 'index.html')), W, datos, paso), v = await abrir(br, process.env.VIEJA, W, datos, paso);
    const a = await medir(n.pg, id), b = await medir(v.pg, id), k = `${nom}·${W}·#${id}`;
    if (n.fallo || v.fallo) { reg(false, `${k}: no se pudo abrir (${n.fallo || v.fallo})`); }
    else {
      reg(!!a && !!b, `${k}: el campo no se ve (con la capa ${!!a}, sin ella ${!!b})`);
      if (a && b) {
        reg(a.simbolo === '₡', `${k}: símbolo ${JSON.stringify(a.simbolo)}`);
        reg(Math.abs(a.x - b.x) <= .5 && Math.abs(a.ancho - b.ancho) <= .5 && Math.abs(a.alto - b.alto) <= .5, `${k}: la caja cambia: ${a.x}+${a.ancho}×${a.alto} con la capa, ${b.x}+${b.ancho}×${b.alto} sin ella (envoltura ${a.envoltura})`);
        reg(a.der <= a.vw && a.x >= 0, `${k}: fuera de la pantalla`);
      }
    }
    reg(!n.err.length, `${k}: errores ${n.err.join(' | ')}`);
    console.log(`     ${k}: ${a ? a.x + '+' + a.ancho + ' (envoltura ' + a.envoltura + ')' : '—'} · sin la capa ${b ? b.x + '+' + b.ancho : '—'}`);
    await n.ctx.close(); await v.ctx.close();
  }
  await br.close(); console.log(`${total - malos} de ${total} comprobaciones de campos que se muestran después`); process.exit(malos ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
