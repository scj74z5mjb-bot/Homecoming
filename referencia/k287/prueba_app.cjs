// K287 · la app contra la referencia independiente (referencia/k287/k287_ref.py, casos-k287.json).
// Spec 6v8.129 en 05a837fd. Escrita sin leer el código de la app ni las pruebas del Constructor: el estado se arma
// con los campos que la app muestra al correrla (S.debts: balance, apr, min, ins, b0, balAt; S.payments: debt, date,
// total, interest, ins, extra, all, anotT; deuda: balT; S.k287.n: d, ym, a, at), mirados en la app abierta al tocarla
// (escribir el saldo en la hoja de la deuda, anotar «Ya pagué» y contestar «Sí»/«No»), no en su código.
//
// Cada caso: el día del alta se abre la app y se escribe el estado; después, en orden, cada evento. En cada «abrir»
// se pone el reloj en ese día y se recarga: ahí corren los cierres (punto 2). Se compara, deuda por deuda:
//   · el saldo (S.debts[].balance) y el saldo de inicio (b0) contra la foto de la referencia, a menos de ₡0.005;
//   · las notas (S.k287.n: deuda, mes, monto) contra las de la referencia, a menos de ₡0.005.
// Con un empate de medio céntimo o de medio colón (H1 del LEEME) vale también la otra forma de redondear.
// Al final, en los casos fijos con fila, la hoja de la deuda tiene que mostrar el renglón votado y «+₡…».
//
// Uso: APP=ruta/a/app/index.html CHROME=/opt/pw-browsers/chromium node prueba_app.cjs
//      [SOLO=borrador,azar-3] [N=200] [HILOS=4] [MUTANTE=k287|k287h2|k287h3|k287h7] [SALIDA=resultado.json]
const {chromium} = require('playwright');
const fs = require('fs');
const path = require('path');

const APP = 'file://' + path.resolve(process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html'));
const CASOS = JSON.parse(fs.readFileSync(path.join(__dirname, 'casos-k287.json'), 'utf8'));
const SOLO = (process.env.SOLO || '').split(',').filter(Boolean);
const N = +(process.env.N || 200);
const HILOS = +(process.env.HILOS || 4);
const MUTANTE = process.env.MUTANTE || '';
const TOL = 0.005;
// Casos fijos que la app no puede armar sin leer su código: «Faltan de anotar» (cómo se marca la deuda de la
// bienvenida no se ve en el estado de un ejemplo). Se dicen aparte, no cuentan como verdes.
const SIN_APP = new Set(['bienvenida']);

const num = s => (s == null ? null : +s);

function lista() {
  let c = [...CASOS.fijos, ...CASOS.azar.slice(0, N)];
  if (SOLO.length) c = c.filter(x => SOLO.includes(x.nombre));
  return c;
}

async function correrCaso(b, cs) {
  const ctx = await b.newContext({viewport: {width: 440, height: 956}, serviceWorkers: 'block', reducedMotion: 'reduce',
    timezoneId: 'America/Costa_Rica'});
  if (MUTANTE) await ctx.addInitScript(`window.__${MUTANTE}=false;`);
  const pg = await ctx.newPage();
  const errores = [];
  pg.on('pageerror', e => errores.push(String(e)));
  const abrir = async (f, h) => {
    await pg.clock.setFixedTime(f + 'T' + (h || '06:00') + ':00-06:00');
    await pg.goto(APP);
    await pg.waitForFunction("typeof loadDemo==='function' && typeof save==='function'");
    await pg.waitForTimeout(60);
  };
  const ev = cs.eventos;
  const usd = cs.deudas.some(x => x.moneda === 'USD');
  // 8a: con «desde», la app con esta regla se abre por primera vez el día 1 de ese mes. La app no guarda un «desde» que
  // todavía no llegó (visto: lo baja al mes del reloj), así que el alta y lo de antes se escriben con el reloj en ese día,
  // como datos que dejó la versión de antes, y los «abrir» de antes no se comparan.
  const inicio = cs.desde ? cs.desde + '-01' : null;
  const antes = e => inicio && e.fecha < inicio;
  await abrir(inicio || ev[0].fecha);
  // El estado del alta: las deudas del caso, sin pagos, con el plan armado y sin recorridos.
  await pg.evaluate(([deudas, altas, usd, desde]) => {
    loadDemo('base');
    // S.cur: los valores que guarda la hoja «Moneda» de Ajustes al tocarla ('₡' y '$'; visto en la app corriendo).
    S.demo = false; S.cur = usd ? '$' : '₡'; S.lang = 'es';
    S.debts = deudas.map((x, j) => ({id: x.id, name: x.nombre, type: +x.poliza > 0 ? 'loan' : 'card',
      balance: +altas[x.id], apr: +x.apr, min: +x.minimo, due: 15, ins: +(x.poliza || 0), color: j % 12, b0: +altas[x.id]}));
    S.payments = [];
    S.budget = deudas.reduce((a, x) => a + +x.minimo, 0) + (usd ? 50 : 20000);
    S.onboarded = true; S.planDone = true; S.toured = true; S.nameAsked = true;
    S.tips = {today: true, debts: true, money: true, progress: true};
    if (desde) { S.k287 = S.k287 || {}; S.k287.desde = desde; }
    save(true);
  }, [cs.deudas, Object.fromEntries(ev.filter(e => e.tipo === 'alta').map(e => [e.deuda, e.saldo])), usd, cs.desde || null]);
  const fotos = cs.esperado.fotos, otra = cs.esperado.otra_mitad;
  let nf = 0;
  const fallas = [];
  for (const e of ev) {
    if (e.tipo === 'alta') continue;
    if (e.tipo === 'abrir' && antes(e)) { nf++; continue; }
    if (e.tipo === 'abrir') {
      await abrir(e.fecha, e.hora);
      const app = await pg.evaluate(() => JSON.stringify({d: S.debts.map(x => [x.id, x.balance, x.b0]),
        n: ((S.k287 || {}).n || []).map(x => [x.d, x.ym, x.a, x.at])}));
      const A = JSON.parse(app);
      const cmp = f => {
        const malo = [];
        for (const [id, bal, b0] of A.d) {
          if (f.saldo[id] == null) continue;
          if (!(Math.abs(bal - num(f.saldo[id])) < TOL)) malo.push(`saldo ${id}: app ${bal}, ref ${f.saldo[id]}`);
          if (!(Math.abs(b0 - num(f.b0[id])) < TOL)) malo.push(`b0 ${id}: app ${b0}, ref ${f.b0[id]}`);
        }
        const rn = f.notas.map(x => `${x.deuda}|${x.mes}`).sort().join(','), an = A.n.map(x => `${x[0]}|${x[1]}`).sort().join(',');
        if (rn !== an) malo.push(`notas: app [${an}], ref [${rn}]`);
        else for (const x of f.notas) {
          const y = A.n.find(z => z[0] === x.deuda && z[1] === x.mes);
          if (!(Math.abs(y[2] - num(x.monto)) < TOL)) malo.push(`nota ${x.deuda} ${x.mes}: app ${y[2]}, ref ${x.monto}`);
        }
        return malo;
      };
      let malo = cmp(fotos[nf]);
      if (malo.length && otra && cmp(otra[nf]).length === 0) malo = [];
      if (malo.length) fallas.push({fecha: e.fecha, foto: nf, malo});
      nf++;
      continue;
    }
    if (!antes(e)) await pg.clock.setFixedTime(e.fecha + 'T' + (e.hora || '11:00') + ':00-06:00');
    await pg.evaluate(e => {
      const cap = p => Math.max(0, Math.round((p.total - p.interest - p.ins) * 100) / 100);
      const deu = id => S.debts.find(x => x.id === id);
      const r2 = x => Math.round(x * 100) / 100;
      if (e.tipo === 'pago' || e.tipo === 'pago_atrasado') {
        const p = {id: e.id, debt: e.deuda, date: e.para || e.fecha, total: +e.total, interest: +e.interes, ins: +e.poliza};
        if (e.respuesta === 'si') p.all = 1;  // «Sí, era todo» (visto: la app guarda all: 1; con «No», nada)
        if (e.hora) p.anotT = Date.now();     // la hora en que se anotó (visto: anotT, ms; el reloj está en esa hora)
        S.payments.push(p); deu(e.deuda).balance = r2(deu(e.deuda).balance - cap(p));
      } else if (e.tipo === 'deshacer') {
        const i = S.payments.findIndex(x => x.id === e.id), p = S.payments[i];
        S.payments.splice(i, 1); deu(p.debt).balance = r2(deu(p.debt).balance + cap(p));
      } else if (e.tipo === 'extra') {
        S.payments.push({id: 'x' + e.fecha + e.deuda, debt: e.deuda, date: e.fecha, total: +e.total, interest: 0, ins: 0, extra: true});
        deu(e.deuda).balance = r2(deu(e.deuda).balance - +e.total);
      } else if (e.tipo === 'saldo') {
        // Visto al escribir el saldo en la hoja de la deuda: con un número distinto guarda balance, balAt y balT (ms) y
        // mueve b0 lo mismo que el saldo; con el mismo número no guarda nada. Sin hora (datos de antes de 3 d) no va balT.
        const x = deu(e.deuda);
        if (+e.valor !== x.balance) {
          x.b0 = r2(x.b0 + (+e.valor - x.balance)); x.balance = +e.valor; x.balAt = e.fecha;
          if (e.hora) x.balT = Date.now(); else delete x.balT;
        }
      }
      save(true);
    }, e);
  }
  // La fila del historial (punto 5), en los casos fijos con una sola fila K287 al final. Se mira la última versión de
  // cada (deuda, mes): si quedó en ₡0 (8d la quitó), la hoja ya no debe mostrar el renglón.
  let fila = null;
  const ult = {};
  for (const f of cs.esperado.filas) ult[f.deuda + '|' + f.mes] = f;
  const finales = Object.values(ult);
  const base = cs.esperado.filas.find(f => !f.rehecho);
  if (cs.nombre.indexOf('azar-') !== 0 && finales.length === 1 && base && base.clave) {
    const f = finales[0], queda = !f.rehecho || +f.monto > 0;
    await pg.evaluate(() => { tab = 'debts'; render(); });
    await pg.waitForTimeout(200);
    await pg.click(`#view [data-action=dhist][data-id=${f.deuda}]`);
    await pg.waitForTimeout(400);
    const txt = (await pg.evaluate(() => (document.querySelector('#sheet.open') || {}).innerText || ''))
      .replace(/\u00a0|\u202f/g, ' ');
    if (process.env.VER) console.log(txt);
    const renglon = (base.clave === 'dh_row_k287_ins' ? 'Intereses y póliza de ' : 'Intereses de ') + base.month_es + ' que el pago no cubrió';
    const monto = queda ? f.texto_monto : null;
    fila = queda ? {renglon: txt.includes(renglon), monto: txt.includes(monto), esperado: [renglon, monto]}
      : {renglon: !txt.includes(renglon), monto: true, esperado: ['sin «' + renglon + '» (8d la quitó)']};
    if (!fila.renglon || !fila.monto) fallas.push({fila});
  }
  await ctx.close();
  // Un caso con un hueco del spec (la referencia no lo llena) no cuenta como verde ni como rojo: se dice qué hizo la app.
  const huecos = cs.esperado.huecos || [];
  if (huecos.length && errores.length === 0)
    return {caso: cs.nombre, hueco: huecos.map(h => h.hueco), ok: null, fotos: nf, la_app: fallas.slice(0, 3)};
  return {caso: cs.nombre, ok: fallas.length === 0 && errores.length === 0, fotos: nf, fallas: fallas.slice(0, 3), errores: errores.slice(0, 3), fila};
}

(async () => {
  const b = await chromium.launch(process.env.CHROME ? {executablePath: process.env.CHROME} : {});
  const casos = lista().filter(c => !SIN_APP.has(c.nombre));
  const res = [];
  let i = 0;
  await Promise.all(Array.from({length: HILOS}, async () => {
    while (i < casos.length) {
      const cs = casos[i++];
      let r;
      try { r = await correrCaso(b, cs); } catch (err) { r = {caso: cs.nombre, ok: false, error: String(err).slice(0, 300)}; }
      res.push(r);
      if (r.ok !== true) console.log(JSON.stringify(r));
    }
  }));
  await b.close();
  const hue = res.filter(r => r.ok === null), cuentan = res.filter(r => r.ok !== null);
  const ok = cuentan.filter(r => r.ok).length, fotos = res.reduce((a, r) => a + (r.fotos || 0), 0);
  const fijos = cuentan.filter(r => r.caso.indexOf('azar-') !== 0), azar = cuentan.filter(r => r.caso.indexOf('azar-') === 0);
  const resumen = {resumen: 'k287 app contra referencia', mutante: MUTANTE || null, casos: `${ok} de ${cuentan.length}`,
    fijos: `${fijos.filter(r => r.ok).length} de ${fijos.length}`, azar: `${azar.filter(r => r.ok).length} de ${azar.length}`,
    fotos_comparadas: fotos, filas_de_historial: res.filter(r => r.fila).map(r => `${r.caso}: ${r.fila.renglon && r.fila.monto}`),
    huecos_del_spec: hue.map(r => `${r.caso} (${r.hueco.join(', ')}): la app ${r.la_app.length ? 'suma o cambia algo' : 'no cambia nada'}`),
    sin_app: [...SIN_APP], spec: CASOS.spec, semilla: CASOS.semilla};
  console.log(JSON.stringify(resumen));
  if (process.env.SALIDA) fs.writeFileSync(process.env.SALIDA, JSON.stringify({resumen, res}, null, 1));
  process.exitCode = ok === cuentan.length ? 0 : 1;
})();
