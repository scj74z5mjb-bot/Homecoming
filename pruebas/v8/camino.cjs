// spec 6v8.1 fila 31 (PASE fila 31, P045) · Deudas, «El camino a casa». Sale con 1 si algo falla.
//  A. el orden y el plegado (como tanda5/pagina-camino/probar.js de Diseño, sobre la app): en los 7 ejemplos con los dos métodos, cada uno también
//     con una deuda en ₡0, un empate y N casos al azar (2 a 9 deudas), a 440: las paradas en el orden de «Tu lista» (tlData().live) con las de ₡0
//     arriba; la resaltada = moreTo(); con más de 5 vivas y 2 o más por guardar, plegado: a la vista hasta la resaltada y dos más (mínimo tres),
//     «Ver las otras {n}» del diccionario con n = guardadas, fila de 44 px o más; un toque abre todas; al volver a la pestaña, plegado otra vez;
//  B. la pantalla en 9 anchos, día y noche, ES (EN a 320, 390 y 440), con el ejemplo base y uno de 8 deudas: salen «Tus deudas», «Cuánto va a
//     cada deuda este mes», «Al mes, en total», «Pagás…» y «Lo de más va a»; se ven el pago al mes, «Tus pagos», «Lo de más», cada parada con
//     «Este mes {amt}» (rc_month_amt) y la marca con «Terminás…»; la marca con la forma del logo (fila 30); las cuatro acciones en el bloque de abajo;
//     nada fuera de la pantalla ni más ancho que ella; K101: ningún «·» a la vista al final de un renglón;
//  C. el «?» de Deudas: el paso 2 ilumina el camino, no #planOrder; D. plan que no termina: sin línea, sin resaltada, sin marca, sin plegar;
//     sin deudas: como antes; E. «Reducir movimiento»: la línea quieta; F. claves nuevas en ES y EN; G. sin errores de consola.
// Uso (desde pruebas/): node v8/camino.cjs   (APP=ruta; ANCHOS=320,390; N=casos al azar, 30; MUTANTE=1 a 4 tienen que fallar)
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
let APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
// MUTANTE=1 orden de wiOrder(); 2 se ve una parada menos al plegar; 3 sin esconder el «·» del final del renglón; 4 el «?» sigue en #planOrder
const MUT = { 1: ['ord = tlData().live.map(x => x.d.id);', 'ord = wiOrder().map(i => S.debts[i].id);'], 2: ['hasta = Math.max(k0 + 2, ultima + 2)', 'hasta = Math.max(k0 + 1, ultima + 1)'],
  3: ['if (c && c.top > a.top + a.height / 2) sp.classList.add(\'rc-sep-fin\');', ''], 4: ["p && p.sel === '#planOrder' ?", 'false ?'] }[process.env.MUTANTE];
if (MUT) { const src = fs.readFileSync(APP, 'utf8'); if (src.split(MUT[0]).length !== 2) throw new Error('el mutante no calza'); APP = path.join(path.dirname(APP), '.camino-mutante.html'); fs.writeFileSync(APP, src.replace(MUT[0], MUT[1])); process.on('exit', () => { try { fs.unlinkSync(APP); } catch (e) {} }); }
const ALTO = { 320: 568, 360: 780, 375: 812, 390: 844, 393: 852, 402: 874, 414: 896, 430: 932, 440: 956 };
const ANCHOS = (process.env.ANCHOS || '320,360,375,390,393,402,414,430,440').split(',').map(Number);
const N = +(process.env.N || 30);
const OCHO = [['Tarjeta azul', 'card', 11620000, 36, 148000, 5], ['Tarjeta de la tienda', 'card', 900000, 34, 45000, 8], ['Préstamo personal', 'loan', 3200000, 22, 98000, 12],
  ['Préstamo de la asociación', 'loan', 1800000, 9, 63000, 15], ['Carro', 'loan', 6400000, 12, 190000, 22], ['Celular a plazos', 'loan', 420000, 0, 35000, 3],
  ['Préstamo de mamá', 'loan', 600000, 0, 50000, 28], ['Tarjeta verde', 'card', 2300000, 30, 92000, 18]];
const K064 = JSON.parse(fs.readFileSync(path.join(__dirname, '..', 'v7116', 'k064_estados.json'), 'utf8'));
const N2 = [
  { k: 'caso14', budget: 23000, debts: [['d0', 'Tarjeta Roja', 'loan', 607000, 36, 18000, 15, 1500], ['d1', 'Banco Azul', 'card', 66000, 24, 5000, 20, 0]], payments: [['p1', 'd1', 5000, 1520, 0], ['p2', 'd1', 5000, 0, 0, true], ['p3', 'd0', 9000, 7500, 1500], ['p4', 'd0', 9000, 9000, 0]] },
  { k: 't2_entero', budget: 30000, debts: [['d0', 'Banco Azul', 'card', 38000, 24, 5000, 20, 0], ['n2', 'Tarjeta Roja', 'card', 616500, 36, 18000, 15, 0]], payments: [['p1', 'd0', 12000, 1000, 0], ['p2', 'n2', 18000, 18000, 0]] },
  { k: 'nopf_poliza', budget: 23000, debts: [['d0', 'Préstamo Rojo', 'loan', 607000, 36, 18000, 15, 1500], ['d1', 'Banco Azul', 'card', 71000, 24, 5000, 20, 0]], payments: [['p1', 'd1', 5000, 1520, 0], ['p2', 'd0', 18000, 18000, 0]] },
  { k: 'sie_todo', budget: 50000, debts: [['d0', 'Tarjeta Roja', 'card', 700000, 36, 18000, 15, 0], ['d1', 'Banco Azul', 'card', 880000, 12, 20000, 20, 0]], payments: [['p1', 'd1', 20000, 9000, 0], ['p2', 'd0', 18000, 18000, 0]] },
  { k: 'c8_cero_n2_extra', budget: 20000, debts: [['d0', 'Préstamo Azul', 'loan', 0, 24, 5000, 15, 1500], ['d1', 'Tarjeta Roja', 'card', 300000, 36, 15000, 20, 0]], payments: [['p1', 'd0', 1000, 1000, 0], ['p2', 'd0', 50000, 0, 0, true]] },
  { k: 'c9b_centimos_n2', budget: 16002, debts: [['d0', 'Banco Azul', 'card', 50123, 24, 1002, 20, 0], ['d1', 'Tarjeta Roja', 'card', 300000, 36, 15000, 15, 0]], payments: [['p1', 'd0', 1002, 1002, 0]] }
];
const fallas = []; const res = {}; const ok = (k, c, d) => { res[k] = res[k] || { bien: 0, de: 0 }; res[k].de++; if (c) res[k].bien++; else if (fallas.filter(f => f.startsWith(k)).length < 3) fallas.push(k + ': ' + JSON.stringify(d).slice(0, 300)); };
const DEUDAS = () => { const p = document.querySelector('nav [data-action=tab][data-tab=debts]'); if (p) p.click(); else { tab = 'debts'; render(); } };
const ESP = () => { const ce = S.debts.filter(d => !(d.balance > .005) && d.type !== 'cuotas').map(d => d.id);
  return { ce, lista: tlData().live.map(x => x.d.id).filter(id => S.debts.find(d => d.id === id).type !== 'cuotas'), va: document.querySelector('#view #planOrder strong') || document.querySelector('#view .rc-va-a strong') ? moreTo(S.debts, S.budget, S.method).map(i => S.debts[i].id) : [],
    hayOrden: !!document.querySelector('#view #planOrder') }; };
const PARADAS = () => [...document.querySelectorAll('#view .rc-ruta .rc-parada:not(.rc-pliegue)')].map(f => { const id = f.dataset.id || (f.querySelector('[data-id]') || { dataset: {} }).dataset.id; return { id, visible: f.getBoundingClientRect().height > 0, va: !!f.querySelector('.rc-va') || f.classList.contains('rc-va') }; });
(async () => { const br = await chromium.launch({ executablePath: process.env.CHROME || undefined }); let casos = 0;
  const nueva = async (w, th, lang, reduce) => { const ctx = await br.newContext({ viewport: { width: w, height: ALTO[w] }, serviceWorkers: 'block', reducedMotion: reduce ? 'reduce' : 'no-preference' }); const pg = await ctx.newPage(); pg.__err = [];
    pg.on('pageerror', e => pg.__err.push(String(e.message).slice(0, 150))); pg.on('console', m => { if (m.type() === 'error' && !/favicon/.test(m.text())) pg.__err.push(m.text().slice(0, 150)); });
    await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof render === 'function', null, { timeout: 20000 });
    await pg.addStyleTag({ content: '#toast{display:none!important}' });
    await pg.evaluate(([th, lang]) => { S.theme = th; S.lang = lang; applyTheme(); }, [th, lang]); return [ctx, pg]; };
  const poner = async (pg, f, arg) => { await pg.evaluate(([f, arg]) => { (new Function('arg', f))(arg); S.toured = true; S.tips = { today: true, debts: true, savings: true, progress: true }; S.swHint = true; save(true); tab = 'today'; render(); }, [f, arg]);
    await pg.waitForTimeout(80); await pg.evaluate(DEUDAS); await pg.waitForTimeout(700); };
  const ocho = "loadDemo('base'); S.debts = arg.map((o, i) => ({ id: 'o' + (i + 1), name: o[0], type: o[1], balance: o[2], apr: o[3], min: o[4], due: o[5], ins: 0 })); S.payments = []; S.budget = S.debts.reduce((a, d) => a + d.min, 0) + 84500; fixCols(S);";

  // ---------- A. orden y plegado ----------
  { const [ctx, pg] = await nueva(440, 'light', 'es');
    const caso = async nombre => { casos++;
      const e = await pg.evaluate(ESP), p = await pg.evaluate(PARADAS);
      if (!e.hayOrden) { ok('A sin plan que termine: sin plegar', !(await pg.$('#view .rc-pliegue')), { nombre }); return; }
      ok('A orden de «Tu lista», las de ₡0 arriba', [...e.ce, ...e.lista].join('|') === p.map(x => x.id).join('|'), { nombre, quiero: [...e.ce, ...e.lista], hay: p.map(x => x.id) });
      ok('A resaltada = moreTo()', p.filter(x => x.va).map(x => x.id).sort().join('|') === e.va.filter(id => p.some(x => x.id === id)).sort().join('|'), { nombre });
      const vivas = p.filter(x => !e.ce.includes(x.id)), ult = Math.max(-1, ...vivas.map((x, i) => x.va ? i : -1)), aLaVista = Math.max(3, ult + 3), ocultas = vivas.length - aLaVista, debe = vivas.length > 5 && ocultas >= 2;
      const b = await pg.evaluate(() => { const b = document.querySelector('#view .rc-pliegue'); return b ? { tx: b.querySelector('span').textContent, alto: b.getBoundingClientRect().height, esp: t('rc_see_other', { n: '{n}' }) } : null; });
      ok('A se pliega solo con más de 5 vivas y 2 o más por guardar', !!b === debe, { nombre, vivas: vivas.length, ocultas });
      if (b && debe) {
        ok('A a la vista hasta la resaltada y dos más (mínimo tres)', vivas.filter(x => x.visible).length === aLaVista && vivas.slice(0, aLaVista).every(x => x.visible), { nombre, vista: vivas.filter(x => x.visible).length, aLaVista });
        ok('A «Ver las otras {n}» con n = guardadas', b.tx === b.esp.replace('{n}', ocultas), { nombre, tx: b.tx });
        ok('A la fila del pliegue de 44 px o más', b.alto >= 44, { nombre, alto: b.alto });
        await pg.evaluate(() => document.querySelector('#view .rc-pliegue').click()); await pg.waitForTimeout(150);
        ok('A un toque abre todas y quita la fila', (await pg.evaluate(PARADAS)).every(x => x.visible) && !(await pg.$('#view .rc-pliegue')), { nombre });
        await pg.evaluate(() => { tab = 'today'; render(); }); await pg.waitForTimeout(100); await pg.evaluate(DEUDAS); await pg.waitForTimeout(500);
        ok('A al volver a Deudas, plegado otra vez', !!(await pg.$('#view .rc-pliegue')), { nombre });
      } else ok('A sin plegar, todas a la vista', p.every(x => x.visible), { nombre }); };
    await poner(pg, ocho, OCHO); await caso('ocho');
    for (const k of ['base', 'cards', 'small', 'house', 'tight', 'split', 'cuotas']) for (const m of ['snowball', 'avalanche']) {
      await poner(pg, "loadDemo(arg[0]); S.method = arg[1];", [k, m]); await caso(k + '|' + m);
      await poner(pg, "loadDemo(arg[0]); S.method = arg[1]; const d = S.debts.find(x => x.type !== 'cuotas' && x.balance > .005); if (d) d.balance = 0;", [k, m]); await caso(k + '|' + m + '|una en ₡0'); }
    await poner(pg, "loadDemo('split'); S.method = 'avalanche';", 0); await caso('empate');
    ok('A el empate tiene dos deudas con el mismo mes', await pg.evaluate(() => { const m = tlData().live.map(x => x.m); return new Set(m).size < m.length; }), {});
    await pg.clock.setFixedTime(new Date('2026-10-14T10:00:00-06:00'));
    for (const [k, c] of Object.entries(K064)) {
      await poner(pg, "loadDemo('base'); S.debts = arg.hoy; S.payments = arg.ps; S.budget = arg.bud; S.method = arg.met; fixCols(S);", c);
      await caso('k064-' + k);
    }
    for (const c of N2) {
      const arg = { budget: c.budget, debts: c.debts.map(([id, name, type, balance, apr, min, due, ins]) => ({ id, name, type, balance, apr, min, due, ins, onb: false })),
        payments: c.payments.map(([id, debt, total, interest, ins, extra], i) => ({ id, debt, total, interest, ins, extra: !!extra, date: '2026-10-15' })) };
      await poner(pg, "loadDemo('base'); S.debts = arg.debts; S.payments = arg.payments; S.budget = arg.budget; S.method = 'snowball'; fixCols(S);", arg);
      await caso('n2-' + c.k);
    }
    for (let k = 0; k < N; k++) {
      await poner(pg, "let s = 7919 * (arg + 1) + 20261114; const rnd = () => (s = (s * 1664525 + 1013904223) >>> 0) / 4294967296, ri = (a, b) => Math.round(a + rnd() * (b - a)); const n = ri(2, 9); loadDemo('base'); S.debts = Array.from({ length: n }, (_, i) => { const card = rnd() < .5, bal = ri(1, 80) * 100000, apr = card ? ri(20, 36) : ri(0, 30); return { id: 'z' + (i + 1), name: 'Deuda ' + (i + 1), type: card ? 'card' : 'loan', balance: bal, apr, min: Math.max(10000, Math.round(bal * (card ? .04 : (.015 + rnd() * .04)) / 500) * 500), due: ri(1, 28), ins: 0 }; }); S.payments = []; S.budget = S.debts.reduce((a, d) => a + d.min, 0) + ri(0, 30) * 10000; S.method = rnd() < .5 ? 'snowball' : 'avalanche'; fixCols(S);", k);
      await caso('azar-' + k); }
    // D. plan que no termina y sin deudas
    await poner(pg, "loadDemo('base'); S.budget = S.debts.reduce((a, d) => a + d.min, 0) - 1000;", 0);
    { const x = await pg.evaluate(() => ({ orden: !!document.querySelector('#view #planOrder'), sin: !!document.querySelector('#view .rc-ruta.rc-sin-fin'), va: !!document.querySelector('#view .rc-va'), marca: !!document.querySelector('#view .rc-marca'), pl: !!document.querySelector('#view .rc-pliegue'),
        linea: [...document.querySelectorAll('#view .rc-parada')].some(f => getComputedStyle(f, '::before').display !== 'none') }));
      ok('D plan que no termina: sin línea, resaltada, marca ni pliegue', !x.orden && x.sin && !x.va && !x.marca && !x.pl && !x.linea, x); }
    await poner(pg, "loadDemo('base'); S.debts = []; S.payments = [];", 0);
    { const x = await pg.evaluate(() => ({ rc: (document.querySelector('#view #planCard') || { dataset: {} }).dataset.rc || null, ruta: !!document.querySelector('#view .rc-ruta') })); ok('D sin deudas: como antes', !x.ruta && (x.rc === 'vacio' || x.rc === null), x); }
    // F. claves nuevas
    ok('F claves en ES y EN', await pg.evaluate(() => ['rc_month_amt', 'rc_see_other'].every(k => I18N.es[k] && I18N.en[k] && (I18N.es[k].match(/\{\w+\}/g) || []).join() === (I18N.en[k].match(/\{\w+\}/g) || []).join())), {});
    if (pg.__err.length) fallas.push('A consola: ' + pg.__err.slice(0, 3).join(' | '));
    await ctx.close(); }

  // ---------- B. la pantalla; C. el «?» ----------
  for (const w of ANCHOS) for (const th of ['light', 'dark']) for (const lang of ['es', 'en']) { if (lang === 'en' && ![320, 390, 440].includes(w)) continue;
    const [ctx, pg] = await nueva(w, th, lang);
    for (const [ej, f, arg] of [['base', "loadDemo('base');", 0], ['ocho', ocho, OCHO]]) { casos++; const k = `B ${w} ${th} ${lang} ${ej}`;
      await poner(pg, f, arg);
      const x = await pg.evaluate(() => { const v = document.getElementById('view'), q = s => v.querySelector(s);
        const vis = e => { if (!e) return false; let n = e; while (n && n !== document.body) { const c = getComputedStyle(n); if (c.display === 'none' || c.visibility === 'hidden') return false; n = n.parentElement; } const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0; };
        const W = innerWidth, fuera = [...v.querySelectorAll('.rc-ruta *, #planHead *, .rc-acciones *')].filter(e => vis(e) && e.children.length === 0 && e.textContent.trim()).filter(e => { const r = e.getBoundingClientRect(); return r.left < -.5 || r.right > W + .5; }).map(e => e.textContent.trim().slice(0, 30));
        const mk = q('.rc-marca'), rr = s => mk ? ['borderTopLeftRadius', 'borderTopRightRadius', 'borderBottomRightRadius', 'borderBottomLeftRadius'].map(k => parseFloat(getComputedStyle(mk, s)[k])).join(' ') : null;
        const pre = t('rc_month_amt', { amt: '\u0001' }).split('\u0001')[0];
        const vivas = [...v.querySelectorAll('.rc-parada:not(.rc-pliegue)')].filter(f => vis(f) && !f.querySelector('.rc-cero'));
        // K101: un «·» a la vista con el pedazo que sigue en otro renglón
        const colgados = [...v.querySelectorAll('.rc-linea-chica')].filter(vis).flatMap(sm => { const pts = [...sm.querySelectorAll(':scope>span.pt')]; return pts.slice(0, -1).filter((pt, i) => { const s = pt.querySelector('.rc-sep') || pt.querySelector('.rc-pt'); if (!s || !vis(s)) return false;
          const nx = pts[i + 1], r1 = s.getBoundingClientRect(), r2 = nx.getClientRects()[0]; return r2 && r2.top > r1.top + r1.height / 2; }).map(pt => pt.textContent.trim().slice(0, 40)); });
        const acc = q('.rc-acciones');
        const tips = (() => { try { return TIPS.debts().map(p => p && p.sel); } catch (e) { return ['error ' + e.message]; } })();
        return { W, sx: document.documentElement.scrollWidth, rc: (q('#planCard') || { dataset: {} }).dataset.rc,
          salen: { tusDeudas: vis(q('#debtsBlk')), cuanto: vis(q('#splitCard')), alMes: vis(q('#planSum .brk-row.tot')), vaA: vis(q('.rc-va-a')) }, pagas: vis(q('#planHead>p.body')) && !q('#planHead>p.body .warn'),
          extra: Math.round(S.budget - mins()), big: vis(q('#planHead .big')), datos: [...v.querySelectorAll('#planSum .brk-row:not(.tot)')].filter(vis).length,
          paradas: vivas.length, esteMes: vivas.filter(f => { const e = f.querySelector('.rc-este-mes'); return e && vis(e) && e.textContent.startsWith(pre) && e.querySelector('strong'); }).length,
          marca: vis(mk), radios: [rr('::before'), rr('::after')], fin: vis(q('.rc-fin #planOrder')) ? q('.rc-fin #planOrder').innerText.trim() : null, finEsp: t('plan_end_about', { n: '\u0001' }).split('\u0001')[0].trim(),
          acc: acc ? ['budget', 'whatif', 'wiz-open', 'edit'].map(a => !!acc.querySelector(`[data-action="${a}"]`)) : null, fuera, colgados, tips }; });
      if (x.rc !== 'camino') { fallas.push(`${k}: no está el camino (${x.rc})`); continue; }
      for (const [n, v] of Object.entries(x.salen)) if (v) fallas.push(`${k}: se ve ${n}`);
      if (x.pagas && x.extra > 0) fallas.push(`${k}: se ve «Pagás…»`);
      if (!x.big || x.datos !== 2) fallas.push(`${k}: arriba falta el pago al mes o «Tus pagos»/«Lo de más» (${x.datos})`);
      if (x.esteMes !== x.paradas || !x.paradas) fallas.push(`${k}: «Este mes» en ${x.esteMes} de ${x.paradas} paradas`);
      if (!x.marca || x.radios[0] !== '3 3 6 3' || x.radios[1] !== '3 8 3 3') fallas.push(`${k}: la marca ${x.marca ? 'con radios ' + x.radios.join(' / ') : 'no se ve'}`);
      if (!x.fin || (x.finEsp && !x.fin.startsWith(x.finEsp))) fallas.push(`${k}: al final «${x.fin}» (espera «${x.finEsp}…»)`);
      if (!x.acc || x.acc.some(a => !a)) fallas.push(`${k}: acciones abajo ${JSON.stringify(x.acc)}`);
      if (x.fuera.length || x.sx > x.W) fallas.push(`${k}: fuera de la pantalla ${JSON.stringify(x.fuera.slice(0, 3))} (ancho ${x.sx})`);
      if (x.colgados.length) fallas.push(`${k}: «·» al final de un renglón en ${JSON.stringify(x.colgados.slice(0, 2))}`);
      if (x.tips.includes('#planOrder') || !x.tips.includes('#view .rc-ruta')) fallas.push(`${k}: el «?» apunta a ${JSON.stringify(x.tips)}`);
    }
    if (pg.__err.length) fallas.push(`B ${w} ${th} ${lang} consola: ${pg.__err.slice(0, 3).join(' | ')}`);
    await ctx.close(); }

  // ---------- E. reducir movimiento ----------
  for (const red of [true, false]) { casos++; const [ctx, pg] = await nueva(390, 'light', 'es', red);
    await pg.evaluate(() => { loadDemo('base'); S.toured = true; S.tips = { today: true, debts: true, savings: true, progress: true }; save(true); tab = 'today'; render(); }); await pg.waitForTimeout(100);
    await pg.evaluate(DEUDAS); await pg.waitForTimeout(50);
    const an = await pg.evaluate(() => [...document.querySelectorAll('#view .rc-parada')].map(f => getComputedStyle(f, '::before').animationName));
    if (red && an.some(a => a !== 'none')) fallas.push(`E con «Reducir movimiento» la línea se anima (${an.join(',')})`);
    if (!red && !an.some(a => a === 'rc-traza')) fallas.push(`E sin «Reducir movimiento» la línea no se dibuja (${an.join(',')})`);
    await ctx.close(); }
  await br.close();
  for (const k in res) if (res[k].bien !== res[k].de) console.log('FALLA ' + k + ': ' + res[k].bien + ' de ' + res[k].de);
  console.log(`${casos} casos · ${fallas.length} fallas`); fallas.forEach(f => console.log('FALLA ' + f)); process.exit(fallas.length ? 1 : 0); })();
