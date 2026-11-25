// Copia de la sonda de Revisión (17 nov, revision/2026-11-17-v8-filas-44-46-48b-guiones/fila47/giro.cjs), igual salvo esta cabecera, las rutas por defecto y el hallazgo 6
// (los grupos del PRO con el PRO prendido, y cada pantalla tiene que tener campos).
// Falla con 1a8f15cc. VIEJA = una app sin la capa 66: git worktree add /tmp/claude-0/wt-3afd 3afd7e72. Uso (desde pruebas/): NODE_PATH=$(npm root -g) VIEJA=/tmp/claude-0/wt-3afd/app/index.html node v8/moneda-giro.cjs
// Revisión 17 nov · fila 47: la capa 66 puede fijar el ancho de la envoltura en px (w.style.width = antes+'px') cuando el campo cambia de ancho
// al envolverlo. Pregunta: ¿qué campos quedan con ancho fijo, y al girar el teléfono (o cambiar el ancho de la ventana) sin otro render, el campo
// queda con la caja que tendría si se abriera ya con ese ancho, y dentro de la pantalla? Se compara con la misma app sin la capa (VIEJA).
// Uso: NUEVA=<index.html> VIEJA=<index.html> node giro.cjs   (SOLO=plan-3,y-si,… corre solo esas pantallas)
const { chromium } = require('playwright');
const P = {
  'deuda-nueva': () => { tab = 'debts'; render(); shDebt(''); },
  'deuda-anotada': () => { tab = 'debts'; render(); shDebt(S.debts[0].id, 'dBal'); },
  'plan-1': () => { S.debts = []; S.payments = []; save(true); render(); wizOpen(); wiz.step = 1; renderWiz(); },
  'plan-2': () => { wizOpen(); wiz.step = 2; renderWiz(); },
  'plan-5': () => { wizOpen(); wiz.step = 5; wiz.moreEdit = true; renderWiz(); },
  'te-llega': () => { S.aguinaldo = 400000; shIng(true); },
  'lo-basico': () => { shEss(); },
  'gasto-del-año': () => { shYearly(); },
  'pago-extra': () => { shExtra(); },
  'y-si': () => { shWhatIf('extra'); },
  'pro-grupos': () => { S.pro = Object.assign({}, S.pro && typeof S.pro === 'object' ? S.pro : {}, { on: true }); save(true); shBgSplit(); },   // hallazgo 6 de Revisión: sin el PRO prendido la hoja no tiene campos
  'pro-a-mano': () => { shHand(); },
  'bienvenida-2': () => { S.onboarded = false; S.debts = []; onbStep = 2; render(); },
  // agregadas después de la revisión independiente (corrida aparte con SOLO=…)
  'plan-3': () => { wizOpen(); wiz.step = 3; renderWiz(); },
  'ahorro-al-mes': () => { shSetField('fund'); },
  'ahorro-agregue': () => { shFund('add'); },
  'cambiar-mi-pago': () => { shBudget(); },
};
async function abrir(br, app, w, h, fn) {
  const ctx = await br.newContext({ serviceWorkers: 'block', timezoneId: 'America/Costa_Rica', viewport: { width: w, height: h } }); const pg = await ctx.newPage(); const err = [];
  // spec 6v8.81 (punto 6): desde 390 el paso 1 pone el saldo y la tasa en una fila, y #wBal mide la mitad; esta prueba compara el símbolo de la moneda contra
  // una app sin la capa 66 (VIEJA, sin la fila), así que la fila va apagada en las dos (__v8Paso1 = false; Revisión, punto 6). La fila la mide v8/paso1-fila.cjs.
  await ctx.addInitScript(() => { window.__v8Paso1 = false; });
  pg.on('pageerror', e => err.push(String(e.message).slice(0, 120)));
  await pg.clock.setFixedTime(new Date('2026-11-11T10:00:00-06:00')); await pg.goto('file://' + app); await pg.waitForFunction(() => typeof loadDemo === 'function');
  await pg.evaluate(f => { loadDemo('base'); S.demo = false; S.onboarded = true; S.toured = true; S.tourStep = null; S.lang = 'es'; S.cur = '₡'; S.tips = { today: 1, debts: 1, savings: 1, progress: 1 };
    S.nudge = { k36: '2026-11-11', yp: localISO(paydays().next) }; S.tasaUnaVez = { d: '2026-11-10', ok: 1 }; save(true); (0, eval)('(' + f + ')')(); }, fn);
  await pg.waitForTimeout(900); return { ctx, pg, err };
}
// también el deslizador de ¿Y si…? (.ys-rango), que la capa 66 deja dentro de la envoltura del símbolo
const medir = pg => pg.evaluate(() => [...document.querySelectorAll('input[data-amt], #sheet input.ys-rango')].filter(i => i.type !== 'hidden' && i.checkVisibility() && !i.closest('.yp-amt')).map(i => {
  const r = i.getBoundingClientRect(), w = i.parentElement && i.parentElement.classList.contains('mn-amt') ? i.parentElement : null;
  return { id: i.id || 'deslizador', x: Math.round(r.left * 10) / 10, ancho: Math.round(r.width * 10) / 10, der: Math.round(r.right * 10) / 10, vw: innerWidth, fijo: w && /px$/.test(w.style.width) ? w.style.width : null }; }));
(async () => {
  const br = await chromium.launch(process.env.CHROME ? { executablePath: process.env.CHROME } : {}); let total = 0, malos = 0; const fijos = new Set();
  const reg = (ok, que) => { total++; if (!ok) { malos++; console.log('MAL  ' + que); } };
  for (const [nom, fn] of Object.entries(P).filter(([n]) => !process.env.SOLO || process.env.SOLO.split(',').includes(n))) {
    for (const [de, a] of [[[440, 956], [956, 440]], [[956, 440], [440, 956]], [[390, 844], [320, 568]]]) {
      const n = await abrir(br, (process.env.NUEVA || require('path').join(__dirname, '..', '..', 'app', 'index.html')), de[0], de[1], fn.toString());
      (await medir(n.pg)).forEach(c => { if (c.fijo) fijos.add(`${nom}·${de[0]}·${c.id} ${c.fijo}`); });
      await n.pg.setViewportSize({ width: a[0], height: a[1] }); await n.pg.waitForTimeout(600);
      const tras = await medir(n.pg);
      const f = await abrir(br, (process.env.NUEVA || require('path').join(__dirname, '..', '..', 'app', 'index.html')), a[0], a[1], fn.toString()), fresco = await medir(f.pg);
      const v = await abrir(br, process.env.VIEJA, de[0], de[1], fn.toString()); await v.pg.setViewportSize({ width: a[0], height: a[1] }); await v.pg.waitForTimeout(600); const viejo = await medir(v.pg);
      const id = `${nom} ${de[0]}→${a[0]}`;
      reg(tras.length > 0, `${id}: la pantalla no tiene campos de monto que medir`);   // hallazgo 6: una pantalla sin campos pasaba sin medir nada
      reg(tras.length === viejo.length, `${id}: ${tras.length} campos con la capa, ${viejo.length} sin ella`);
      for (const c of tras) { const o = viejo.find(x => x.id === c.id), fr = fresco.find(x => x.id === c.id);
        reg(c.der <= c.vw + .5 && c.x >= -.5, `${id} #${c.id}: fuera de la pantalla (x ${c.x}, derecha ${c.der}, pantalla ${c.vw})`);
        reg(!!o && Math.abs(o.ancho - c.ancho) <= .5 && Math.abs(o.x - c.x) <= .5, `${id} #${c.id}: tras girar mide ${c.x}+${c.ancho}; sin la capa ${o && o.x + '+' + o.ancho}${fr ? '; abierta así de entrada ' + fr.x + '+' + fr.ancho : ''}`); }
      reg(!n.err.length, `${id}: errores ${n.err.join(' | ')}`);
      await n.ctx.close(); await f.ctx.close(); await v.ctx.close();
    }
  }
  await br.close();
  console.log('anchos fijos en px: ' + (fijos.size ? [...fijos].join(' · ') : 'ninguno'));
  console.log(`${total - malos} de ${total} comprobaciones al girar`); process.exit(malos ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
