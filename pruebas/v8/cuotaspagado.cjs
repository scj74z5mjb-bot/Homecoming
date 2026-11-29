// spec 6v8.1 fila 32 (PASE fila 32, Wil 14 nov 07:05:16Z): en la hoja «Tus cuotas», una compra con la cuota de este mes ya anotada dice
// «pagado el N» (paid_on, con el día del pago anotado); sin pagar, «toca pagar el N»; al mes siguiente vuelve a «toca pagar el N».
// Lo esperado sale de S.payments (un pago de esa compra en el mes del reloj), no del código de la app.
// Desde el 25 nov (6v8.86 T1, K151): sin pagar y con el día de este mes ya pasado, «tocaba pagar el N» / «was due the Nth» (K175, 29 nov).
// Uso (desde pruebas/): NODE_PATH=$(npm root -g) node v8/cuotaspagado.cjs   · APP= otra index.html · MUTANTE=1 apaga la capa 19 y la rama «pagado»
// de dueOrPaid en la base (6bz.2), que hace lo mismo; con solo la capa apagada la base ya decía «pagado el N» y el mutante no podía fallar (tiene que fallar)
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
const CHROME = process.env.CHROME || '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome';
const fallas = []; let casos = 0;
const ok = (c, m) => { casos++; if (!c) fallas.push(m); };

async function pagina(ctx, fecha) {
  const pg = await ctx.newPage(); pg.__err = []; pg.on('pageerror', e => pg.__err.push(String(e.message).slice(0, 160)));
  await pg.clock.setFixedTime(new Date(fecha + 'T10:00:00-06:00'));
  await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof loadDemo === 'function' && typeof shCuotas === 'function');
  if (process.env.MUTANTE === '1') await pg.evaluate(() => { window.__v8CuoPagado = false; window.dueOrPaid = d => sinDia(d) ? '' : dueTxt(d, 'due_day'); });
  return pg;
}
// lo que dice cada fila de la hoja, y lo esperado desde los datos
const LEER = () => { closeSheet && closeSheet(); shCuotas();
  const hoy = new Date(), mes = hoy.getFullYear() + '-' + String(hoy.getMonth() + 1).padStart(2, '0');
  return [...document.querySelectorAll('#sheet.open #cuoList [data-action=dhist][data-id]')].map(b => {
    const d = S.debts.find(x => x.id === b.dataset.id), sm = b.querySelector('.name>small');
    const pagos = S.payments.filter(p => p.debt === d.id && p.date.slice(0, 7) === mes).sort((a, b) => a.date < b.date ? -1 : 1);
    const ultimo = pagos.length ? pagos[pagos.length - 1] : null;
    const r = sm.getBoundingClientRect(), caja = b.getBoundingClientRect();
    return { id: d.id, txt: sm.textContent.replace(/\s+/g, ' ').trim(), saldo: d.balance, due: d.due, hoy: hoy.getDate(), pago: ultimo ? +ultimo.date.slice(8, 10) : 0,
      fuera: sm.scrollWidth > sm.clientWidth + 1 || r.right > caja.right + 1 || r.right > innerWidth };
  }); };
const ORD = (n, lang) => lang === 'es' ? String(n) : n + (['th', 'st', 'nd', 'rd'][((n % 100) > 20 || (n % 100) < 10) ? n % 10 < 4 ? n % 10 : 0 : 0]);
const FRASE = { es: { pagado: d => `pagado el ${d}`, toca: d => `toca pagar el ${d}`, tocaba: d => `tocaba pagar el ${d}` },
  en: { pagado: d => `paid on the ${d}`, toca: d => `due the ${d}`, tocaba: d => `was due the ${d}` } };
const TOCA = (f, lang) => FRASE[lang][f.due < f.hoy ? 'tocaba' : 'toca'](ORD(f.due, lang));   // 6v8.86 T1: los días de la prueba (5, 7, 20, 28) existen en noviembre y diciembre
function revisar(caso, filas, lang, sinPago) {
  ok(filas.length === 4, `${caso}: la hoja tiene ${filas.length} filas, se esperaban 4`);
  for (const f of filas) {
    if (!(f.saldo > .005)) continue;
    const pagada = f.pago && !sinPago.includes(f.id);
    const quiere = pagada ? FRASE[lang].pagado(ORD(f.pago, lang)) : TOCA(f, lang);
    const otra = pagada ? TOCA(f, lang) : FRASE[lang].pagado(ORD(f.pago || f.due, lang));
    ok(f.txt.endsWith(quiere), `${caso} ${f.id}: dice «${f.txt}», tenía que terminar en «${quiere}»`);
    ok(!f.txt.includes(otra) || otra === quiere, `${caso} ${f.id}: dice «${f.txt}», no tenía que decir «${otra}»`);
    ok(!f.fuera, `${caso} ${f.id}: la línea chica se sale de la fila`);
  }
}

(async () => {
  if (!fs.existsSync(APP)) { console.log('no está ' + APP); process.exit(1); }
  const br = await chromium.launch({ executablePath: CHROME });
  for (const [w, lang] of [[390, 'es'], [320, 'es'], [390, 'en'], [320, 'en']]) {
    const ctx = await br.newContext({ viewport: { width: w, height: 900 }, serviceWorkers: 'block', reducedMotion: 'reduce' });
    const pg = await pagina(ctx, '2026-11-11');
    await pg.evaluate(l => { loadDemo('cuotas'); S.toured = true; S.lang = l; save(true); tab = 'debts'; render(); }, lang);
    const caso = `${w} ${lang}`;
    // 1: el ejemplo trae Celular y Refri pagadas el 5 de noviembre; Lentes (20) y Zapatos (28) sin pagar
    const f1 = await pg.evaluate(LEER); revisar(caso + ' ejemplo', f1, lang, []);
    ok(f1.filter(f => f.pago).length === 2, `${caso}: el ejemplo tenía que traer 2 compras pagadas este mes (trae ${f1.filter(f => f.pago).length})`);
    // 2: el día sale del pago anotado: Refri pagada el 7
    const f2 = await pg.evaluate(L => { const p = S.payments.find(p => p.debt === 'k3' && p.date === '2026-11-05'); p.date = '2026-11-07'; save(true); render(); return (0, eval)('(' + L + ')')(); }, LEER.toString());
    revisar(caso + ' Refri el 7', f2, lang, []);
    ok((f2.find(f => f.id === 'k3') || {}).pago === 7, `${caso}: el pago de Refri no quedó el 7`);
    // 3: sin el pago de Celular este mes vuelve a «tocaba pagar el 5» (el 11 de noviembre el 5 ya pasó; 6v8.86 T1)
    const f3 = await pg.evaluate(L => { S.payments = S.payments.filter(p => !(p.debt === 'k2' && p.date.slice(0, 7) === '2026-11')); save(true); render(); return (0, eval)('(' + L + ')')(); }, LEER.toString());
    revisar(caso + ' sin el pago de Celular', f3, lang, []);
    ok((f3.find(f => f.id === 'k2') || {}).pago === 0, `${caso}: Celular todavía tiene un pago en noviembre`);
    // 3b: regla 6bt.1 (v7.115, Wil 12 nov): si el pago que cubre el mes es de otro mes, la fila dice el mes («pagado el 31 oct.» / «paid on Oct 31»).
    //     El mes se fuerza en lo que devuelve monthPayments() (la hoja tiene que usar esa fecha, no la del día de pago)
    const f3b = await pg.evaluate(() => { const mp0 = monthPayments; window.monthPayments = function () { const r = mp0.apply(this, arguments); r.forEach(x => { if (x.d && x.d.id === 'k3' && x.paid) x.paid = { ...x.paid, date: '2026-10-31' }; }); return r; };
      try { closeSheet && closeSheet(); shCuotas(); const b = document.querySelector('#sheet.open #cuoList [data-id=k3] .name>small'); return b ? b.textContent.replace(/\s+/g, ' ').trim() : ''; } finally { window.monthPayments = mp0; } });
    const quiere3b = lang === 'es' ? 'pagado el 31 oct.' : 'paid on Oct 31';
    ok(f3b.endsWith(quiere3b), `${caso} pago de otro mes: Refri dice «${f3b}», tenía que terminar en «${quiere3b}»`);
    // 4: el mes siguiente, con los mismos datos guardados: ninguna dice «pagado» («tocaba pagar» las del 5 y el 7, «toca pagar» las del 20 y el 28)
    const pg2 = await pagina(ctx, '2026-12-11');
    const f4 = await pg2.evaluate(LEER); revisar(caso + ' diciembre', f4, lang, []);
    ok(f4.every(f => !f.pago), `${caso}: en diciembre ninguna tiene pago`);
    ok(!pg.__err.length && !pg2.__err.length, `${caso}: errores de consola: ${pg.__err.concat(pg2.__err).slice(0, 3).join(' | ')}`);
    await ctx.close();
  }
  await br.close();
  const fuente = fs.readFileSync(process.env.CAPA || path.join(__dirname, '..', '..', 'v8', 'js', '19-cuotas-pagado.js'), 'utf8');
  ok(!/const pagoDe\b/.test(fuente), 'la capa conserva una copia de paidOn en vez de llamar a la función de la base');
  console.log(`${casos - fallas.length} de ${casos} · hoja «Tus cuotas»: «pagado el N» con la cuota del mes anotada (fila 32)`);
  for (const f of fallas.slice(0, 20)) console.log(' ✗ ' + f);
  process.exit(fallas.length ? 1 : 0);
})();
