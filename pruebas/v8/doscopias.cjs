// spec 6v8.15 (pruebas adversariales de la v8, H2): con la app abierta en dos lugares, la copia vieja no pisa lo que guardó la otra,
// y «Borrar todo» en una no se deshace por la otra. Dos páginas del mismo contexto comparten localStorage, como dos pestañas
// (o, en Android, la app instalada y Chrome). Lo esperado se lee de localStorage después de recargar, no del código de la capa.
// Uso (desde pruebas/): NODE_PATH=$(npm root -g) node v8/doscopias.cjs   · APP= otra index.html · MUTANTE=1 apaga el arreglo (tiene que fallar)
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
const CHROME = process.env.CHROME || '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome';
const fallas = []; let casos = 0;
const ok = (c, m) => { casos++; if (!c) fallas.push(m); };
const KEY = 'homecoming.v7.proto';

async function abrir(ctx) {
  const pg = await ctx.newPage(); pg.__err = []; pg.on('pageerror', e => pg.__err.push(String(e.message).slice(0, 160)));
  await pg.clock.setFixedTime(new Date('2026-11-11T10:00:00-06:00'));
  await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof loadDemo === 'function' && typeof render === 'function');
  if (process.env.MUTANTE === '1') await pg.evaluate(() => { window.__v8DosCopias = false; });
  await pg.evaluate(() => { let n = 0; const l0 = load; load = function () { n++; return l0.apply(this, arguments); }; window.__cargas = () => n; });
  await pg.waitForTimeout(200);
  return pg;
}
const guardado = pg => pg.evaluate(k => { const r = localStorage.getItem(k); return r ? JSON.parse(r) : null; }, KEY);
const nombres = d => d ? d.debts.map(x => x.name) : [];

(async () => {
  if (!fs.existsSync(APP)) { console.log('no está ' + APP); process.exit(1); }
  const br = await chromium.launch({ executablePath: CHROME });
  const ctx = await br.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: 'block', reducedMotion: 'reduce' });
  const A = await abrir(ctx);
  await A.evaluate(() => { loadDemo('base'); S.onboarded = true; S.toured = true; S.tips = { today: 1, debts: 1, savings: 1, progress: 1 }; save(true); tab = 'today'; render(); });
  const B = await abrir(ctx);   // la otra copia, abierta con los mismos datos
  await B.waitForTimeout(300);
  const n0 = await guardado(A);
  ok(n0 && n0.debts.length === 3, 'el ejemplo no quedó guardado con 3 deudas');

  // 1 · A agrega una deuda; después B guarda algo suyo (el tema): la deuda de A sigue
  await A.evaluate(() => { S.debts.push({ id: 'zz1', onb: false, name: 'Deuda de A', type: 'card', balance: 50000, apr: 30, min: 5000, due: 12, ins: 0, b0: 50000 }); save(); render(true); });
  await B.waitForTimeout(400);
  await B.evaluate(() => { S.theme = S.theme === 'dark' ? 'light' : 'dark'; save(); render(true); });
  await B.waitForTimeout(300);
  const g1 = await guardado(A);
  ok(nombres(g1).includes('Deuda de A'), `después de que B guardó, la deuda que agregó A ya no está (${nombres(g1).join(', ')})`);
  ok(g1 && g1.theme === (await B.evaluate(() => S.theme)), 'lo que guardó B (el tema) no quedó');
  ok((await B.evaluate(() => S.debts.some(d => d.name === 'Deuda de A'))), 'B no ve la deuda que agregó A');

  // 2 · con una hoja abierta en B: A anota un pago; B sigue con su hoja abierta y, al guardar, el pago de A sigue
  await B.evaluate(() => { tab = 'debts'; render(); shCuotas ? shDebt(S.debts[0].id) : 0; });
  await B.waitForTimeout(300);
  await A.evaluate(() => { const d = S.debts[1]; S.payments.push({ id: 'pA', debt: d.id, amt: 1234, date: '2026-11-11' }); d.balance -= 1234; save(); render(true); });
  await B.waitForTimeout(400);
  ok(await B.evaluate(() => document.querySelector('#sheet.open') !== null), 'la hoja que B tenía abierta se cerró cuando A guardó');
  await B.evaluate(() => { S.method = S.method === 'avalanche' ? 'snowball' : 'avalanche'; save(); });
  const g2 = await guardado(A);
  ok(g2 && g2.payments.some(p => p.id === 'pA'), 'con una hoja abierta en B, el pago que anotó A se perdió');

  // 3 · «Borrar todo» en A (lo mismo que hace la app: quitar la clave); B toca algo que guarda: los datos no vuelven, y B queda en la bienvenida
  await B.evaluate(() => { closeSheet && closeSheet(true); });
  await A.evaluate(k => { localStorage.removeItem(k); }, KEY);
  await B.waitForTimeout(400);
  await B.evaluate(() => { S.theme = S.theme === 'dark' ? 'light' : 'dark'; save(); render(true); });
  const g3 = await guardado(A);
  // (después de «Borrar todo» la app guarda el estado de la bienvenida: sin «onboarded» y sin lo que había anotado la persona)
  ok(!g3 || (g3.onboarded !== true && !nombres(g3).includes('Deuda de A')), `después de «Borrar todo» en A, B volvió a guardar los datos (${nombres(g3).join(', ')}; onboarded ${g3 && g3.onboarded})`);
  ok(await B.evaluate(() => S.onboarded !== true && document.body.classList.contains('onb-mode')), 'después de «Borrar todo» en A, B no quedó en la bienvenida');

  // 4 · sin aviso (una pestaña dormida que Safari no despierta): lo guardado cambia por fuera y B vuelve a la pantalla
  await A.evaluate(() => { loadDemo('base'); S.onboarded = true; S.toured = true; save(true); render(); });
  await B.waitForTimeout(400);
  const otro = await B.evaluate(k => { const d = JSON.parse(localStorage.getItem(k)); d.debts.push({ id: 'zz2', onb: false, name: 'Sin aviso', type: 'card', balance: 9000, apr: 20, min: 1000, due: 3, ins: 0, b0: 9000 }); return JSON.stringify(d); }, KEY);
  await B.evaluate(([k, v]) => { const set = Storage.prototype.setItem; set.call(localStorage, k, v); }, [KEY, otro]);   // la misma pestaña no recibe «storage»: es como un aviso perdido
  await B.evaluate(() => document.dispatchEvent(new Event('visibilitychange')));
  await B.waitForTimeout(200);
  ok(await B.evaluate(() => S.debts.some(d => d.name === 'Sin aviso')), 'al volver a la pantalla, B no leyó lo que cambió por fuera');

  // 5 · lo que guarda la propia copia no la hace leer otra vez, y un cambio de A no la hace leer más de una vez (sin bucles)
  const c0 = await B.evaluate(() => __cargas());
  await B.evaluate(() => { S.theme = 'light'; save(); document.dispatchEvent(new Event('visibilitychange')); });
  await B.waitForTimeout(200);
  ok(await B.evaluate(() => __cargas()) === c0, 'B volvió a leer lo que ella misma guardó');
  await A.waitForTimeout(300);
  const c1 = await B.evaluate(() => __cargas()), a1 = await A.evaluate(() => __cargas());
  await A.evaluate(() => { S.budget += 1; save(); });
  await B.waitForTimeout(600);
  const c2 = await B.evaluate(() => __cargas()), a2 = await A.evaluate(() => __cargas());
  ok(c2 - c1 === 1, `un guardado de A hizo que B leyera ${c2 - c1} veces (se esperaba 1)`);
  ok(a2 === a1, `un guardado de A hizo que A leyera ${a2 - a1} veces: algo rebota entre las dos copias`);

  // 6 · con Armá tu plan abierto en B: A agrega una deuda; B sigue en Armá tu plan y, al terminar, la deuda de A sigue
  await B.evaluate(() => { closeSheet && closeSheet(true); tab = 'today'; render(); wizOpen(); });
  await B.waitForTimeout(400);
  await A.evaluate(() => { S.debts.push({ id: 'zz3', onb: false, name: 'Otra de A', type: 'card', balance: 70000, apr: 30, min: 7000, due: 8, ins: 0, b0: 70000 }); save(); render(true); });
  await B.waitForTimeout(400);
  ok(await B.evaluate(() => !!wiz && document.body.classList.contains('onb-mode')), 'Armá tu plan se cerró en B cuando A guardó');
  await B.evaluate(() => wizFinish());
  await B.waitForTimeout(300);
  const g6 = await guardado(A);
  ok(nombres(g6).includes('Otra de A'), `al terminar Armá tu plan en B, la deuda que agregó A se perdió (${nombres(g6).join(', ')})`);
  ok(!A.__err.length && !B.__err.length, `errores de consola: ${A.__err.concat(B.__err).slice(0, 3).join(' | ')}`);

  // 7 · un texto dañado en A no lo puede pisar B con un guardado sano
  await A.evaluate(k => { localStorage.setItem(k, '{"debts":[]}'); }, KEY);
  await B.waitForTimeout(400);
  await B.evaluate(() => { S.theme = 'light'; save(); });
  await B.waitForTimeout(200);
  const crudo = await A.evaluate(k => localStorage.getItem(k), KEY);
  ok(crudo === '{"debts":[]}', `B pisó el texto dañado con un guardado sano (${crudo})`);
  const copia = await A.evaluate(k => localStorage.getItem(k + '.danado'), KEY);
  ok(copia === '{"debts":[]}', `la copia .danado no conserva el texto exacto (${copia})`);

  // 8 · terminar la bienvenida es una reparación consciente: el plan nuevo sí reemplaza el texto dañado
  const C = await abrir(ctx);
  await C.evaluate(() => { S.onboarded = true; save(); });
  const reparada = await guardado(C);
  ok(reparada && reparada.onboarded === true, 'terminar la bienvenida no guardó el plan nuevo por conservar el texto dañado');
  ok(await C.evaluate(k => localStorage.getItem(k + '.danado') === '{"debts":[]}', KEY), 'la reparación por bienvenida perdió la copia dañada');
  await C.close();

  // 9 · restaurar un respaldo (save(true, 1) en la app) también repara conscientemente
  await A.evaluate(k => { localStorage.setItem(k, '{"debts":[]}'); }, KEY);
  const D = await abrir(ctx);
  await D.evaluate(() => { S.onboarded = true; save(true, 1); });
  const restaurada = await guardado(D);
  ok(restaurada && restaurada.onboarded === true, 'restaurar un respaldo no reemplazó el texto dañado');
  ok(await D.evaluate(k => localStorage.getItem(k + '.danado') === '{"debts":[]}', KEY), 'restaurar perdió la copia dañada');
  await D.close();

  await br.close();
  console.log(`${casos - fallas.length} de ${casos} · dos copias abiertas no se pisan (spec 6v8.15)`);
  for (const f of fallas.slice(0, 20)) console.log(' ✗ ' + f);
  process.exit(fallas.length ? 1 : 0);
})();
