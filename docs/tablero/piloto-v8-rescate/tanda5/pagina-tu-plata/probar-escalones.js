// Prueba de «El mes en escalones». Compara el lugar y el ancho de cada pedazo con los montos que la app pinta en cada fila (leídos del texto,
// no de las funciones que usa la capa) y la suma con el número grande de arriba. Estados: los 11 de h.js más cinco con algo ya anotado
// (una deuda pagada, todas pagadas, medio ahorro apartado, las dos cosas, y un pago más medio ahorro con el PRO).
// FALLA=1 infla cada pedazo 10 %; FALLA=2 vuelve a restar dos veces la fila partida (el error que encontró la revisión).
// FALLA=3 corre cada pedazo 3 % y FALLA=4 lo pinta 20 % más ancho (los propuso la revisión: pasan por encima de la comprobación de la capa
// y hacen fallar las reglas de lugar y de ancho).
// Uso: node probar-escalones.js   Sale con 1 si algo falla.
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const R = path.join(__dirname, '..', 'reacomodo-tu-plata'); const h = require(R + '/h');
let JS = fs.readFileSync(R + '/reac.js', 'utf8'); const CSS = fs.readFileSync(R + '/reac.css', 'utf8');
const sab = (a, b) => { if (!JS.includes(a)) throw new Error('sabotaje sin ancla'); JS = JS.replace(a, b); };
if (process.env.FALLA === '1') sab('const a = q; q += partes[j];', 'const a = q; q += partes[j] * 1.1;');
if (process.env.FALLA === '3') sab("r.style.left = (de * 100).toFixed(3)", "r.style.left = ((de + 0.03) * 100).toFixed(3)");
if (process.env.FALLA === '4') sab("r.style.width = ((a - de) * 100).toFixed(3)", "r.style.width = ((a - de) * 120).toFixed(3)");
if (process.env.FALLA === '2') sab('if (g.bs.length > 1) {', 'if (g.bs.length > 1) { partes = g.bs.map(() => g.m); } if (false) {');
const res = {}; const ok = (k, c, d) => { res[k] = res[k] || { bien: 0, de: 0, fallas: [] }; res[k].de++; if (c) res[k].bien++; else if (res[k].fallas.length < 3) res[k].fallas.push(d); };
const EXTRA = { 'una-pagada': () => { const r = monthPayments().find(x => !x.paid); payCommit(r.d.id, Math.round(r.amount), 0, 0, localISO(), false); },
  'todas-pagadas': async () => { for (let i = 0; i < 9; i++) { const r = monthPayments().find(x => !x.paid); if (!r) break; payCommit(r.d.id, Math.round(r.amount), 0, 0, localISO(), false); await new Promise(z => setTimeout(z, 700)); if (typeof sheetOpen === 'function' && sheetOpen()) { closeSheet(true); await new Promise(z => setTimeout(z, 500)); } } },
  'medio-ahorro': () => { S.fund.log.push({ id: 'zz', date: localISO(), amount: Math.round(S.fund.monthly / 2) }); save(true); },
  'pagada-y-medio-ahorro': () => { const r = monthPayments().find(x => !x.paid); payCommit(r.d.id, Math.round(r.amount), 0, 0, localISO(), false); S.fund.log.push({ id: 'zz', date: localISO(), amount: Math.round(S.fund.monthly / 2) }); save(true); } };
(async () => { await h.servir(); const br = await chromium.launch(); let errores = 0;
  for (const w of [440, 320]) { const [ctx, pg] = await h.nuevo(br, w, 956, 'v8');
    await pg.addStyleTag({ content: CSS }); await pg.addScriptTag({ content: JS });
    const casos = h.ESTADOS.map(s => [s, s, null]).concat(Object.keys(EXTRA).map(k => [k, 'base', k]), [['pro-pagada-y-medio-ahorro', 'pro-gastos', 'pagada-y-medio-ahorro']]);
    for (const [nombre, st, extra] of casos) {
      const e0 = pg._err.length; pg._donde = pg._donde || {};
      await h.estado(pg, st, 'light');
      if (extra) { await pg.evaluate('(' + EXTRA[extra].toString() + ')()'); await pg.waitForTimeout(500); if (await pg.evaluate(() => typeof sheetOpen === 'function' && sheetOpen())) await pg.evaluate(() => closeSheet(true)); }
      await pg.evaluate(() => { document.documentElement.setAttribute('data-reac', 'escalones'); tab = 'today'; render(); }); await pg.waitForTimeout(450);
      await pg.evaluate(() => { tab = 'savings'; render(); scrollTo(0, 0); }); await pg.waitForTimeout(1300);
      const r = await pg.evaluate(() => { const po = document.getElementById('payOrder'); const dig = s => { const d = (s || '').replace(/[^\d]/g, ''); return d ? +d : null; };
        const filas = [...po.querySelectorAll(':scope > button.row-btn')].filter(b => b.checkVisibility()).map(b => { const q = b.querySelector('.reac-q'), i = q && q.querySelector('.reac-q-r'), Q = q && q.getBoundingClientRect(), I = i && i.getBoundingClientRect();
          return { nombre: (b.querySelector('.name') || b).innerText.replace(/\s+/g, ' ').slice(0, 30), monto: dig((b.querySelector('.amt') || {}).textContent), barra: !!q, W: Q ? Q.width : 0, x0: I ? I.left - Q.left : null, x1: I ? I.right - Q.left : null }; });
        const big = document.querySelector('#view .hero-n, #view .big-n, #view [id=leftBig]'); return { filas, LN: leftNow(), inc: monthParts().inc, ess: S.essentials }; });
      const F = r.filas, id = `${nombre}·${w}`; if (pg._err.length > e0) pg._donde[id] = pg._err.slice(e0);
      ok('cada fila de «Tu mes» lleva su barra', F.length > 0 && F.every(f => f.barra), { id, sin: F.filter(f => !f.barra).map(f => f.nombre) });
      if (!F.every(f => f.barra)) continue;
      // lo esperado, solo con los montos pintados: la primera fila es lo que te llega; cada una empieza donde terminó la anterior
      const inc = F[0].monto; let q = 0; const W = F[0].W;
      ok('«Te llega al mes» va llena', Math.abs(F[0].x0) <= 1 && Math.abs(F[0].x1 - W) <= 1, { id, f: F[0] });
      F.slice(1).forEach(f => { const m = f.monto || 0, de = Math.min(1, q / inc) * W, a = Math.min(1, (q + m) / inc) * W; q += m;
        if (a - de <= 0) { ok('una fila sin plata para ella no pinta nada', f.x0 === null, { id, f }); return; }
        ok('el pedazo empieza donde terminó la fila de arriba (±1 px)', f.x0 !== null && Math.abs(f.x0 - de) <= 1, { id, f, de });
        ok('el ancho del pedazo sale del monto de su fila (±1 px; mínimo 4)', f.x0 !== null && (Math.abs((f.x1 - f.x0) - Math.max(4, a - de)) <= 1 || (a >= W - 0.5 && Math.abs(f.x1 - W) <= 1)), { id, f, ancho: a - de }); });
      ok('lo que te llega menos las filas da el número de arriba', Math.abs(inc - q - r.LN) <= 1, { id, inc, q, LN: r.LN });
    }
    errores += pg._err.length; if (pg._err.length) console.log('ERRORES', w, JSON.stringify(pg._donde)); await ctx.close(); }
  await br.close(); h.cerrar();
  let mal = 0; for (const k in res) { const x = res[k]; if (x.bien !== x.de) mal++; console.log((x.bien === x.de ? 'OK   ' : 'FALLA') + ' ' + k + ': ' + x.bien + ' de ' + x.de + (x.fallas.length ? ' ' + JSON.stringify(x.fallas).slice(0, 500) : '')); }
  console.log('errores de consola: ' + errores); process.exit(mal || errores ? 1 : 0); })();
