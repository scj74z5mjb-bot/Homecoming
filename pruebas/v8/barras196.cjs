// spec 6v8.62 (P196; Wil 24 nov 01:56:40Z, tarjeta cmsg_0133ZathTTJuAGqCPyYETvPGLDZDJL7sJumziW4vSjyFCR, «Con lo que queda»): la barrita de cada
// grupo llena con lo que le queda (r ÷ a). Mide, con los cinco grupos y lo básico de la demo:
//  la hoja «Lo básico hasta tu día de pago» con grupos: casa sin gastos (llena, sin borde), comida con un cuarto gastado (75 %), pasajes en cero
//  (vacía, sin borde), familia pasada (vacía, con el borde fino de 1,5 px en el color del grupo), gustos sin monto con gastos (como antes: llena,
//  rayada, con borde); la hoja de cada grupo con la misma barrita; el período sin gastos (todas llenas; gustos sin monto vacía); la muestra de
//  «Color y emoji» llena; el ejemplo de la capa 60 (Casa un tercio, Gustitos vacía con borde). El ancho esperado sale de los montos que pone la
//  prueba, no de bgState. Con la capa apagada, los textos de la hoja y de Tu plata y el alto de la hoja iguales (solo cambian las barritas).
//  440/390/320, día y noche, ES y EN; consola sin errores. MUTANTE=1 (window.__v8Barras196 = false), MUTANTE=2 (el pasado lleno y rayado) y
//  MUTANTE=3 (el grupo en cero con borde) tienen que fallar. Uso: CHROME=… NODE_PATH=$(npm root -g) node v8/barras196.cjs
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
const APP = process.env.APP || path.resolve(__dirname, '../../app/index.html');
const fallas = []; const cuenta = {}; let casos = 0;
const ok = (regla, c, m) => { casos++; cuenta[regla] = cuenta[regla] || [0, 0]; cuenta[regla][1]++; if (c) cuenta[regla][0]++; else fallas.push(regla + ' · ' + m); };
const IDS = ['casa', 'comida', 'pasajes', 'familia', 'gustos'];
// lo repartido: la demo con gustos sin monto (su parte va a casa)
const GRUPOS = () => { const e = S.essentials, ids = ['casa', 'comida', 'pasajes', 'familia', 'gustos'], par = [0.5, 0.25, 0.15, 0.1, 0];
  const a = ids.map((id, i) => Math.round(e * par[i])); a[0] += e - a.reduce((u, x) => u + x, 0);
  return ids.map((id, i) => ({ id, n: '', a: a[i], c: ['dorado', 'verde', 'celeste', 'rosado', 'violeta'][i] })); };
// lo gastado de cada grupo según lo repartido a: casa 0, comida a/4, pasajes a (cero), familia a + 5000 (pasado), gustos 3000 (sin monto)
const GASTO = { casa: a => 0, comida: a => Math.round(a / 4), pasajes: a => a, familia: a => a + 5000, gustos: a => 3000 };
// lo que dice la regla (6v8.62 punto 1): [ancho %, borde]
const regla = (a, s) => { if (!(a > 0)) return s > 0 ? [100, true] : [0, false]; const r = a - s; return r < 0 ? [0, true] : [r / a * 100, false]; };

(async () => {
  if (!fs.existsSync(APP)) { console.log('no está ' + APP); process.exit(1); }
  const br = await chromium.launch({ executablePath: process.env.CHROME });
  const nueva = async (W, tema, apagada) => {
    const ctx = await br.newContext({ serviceWorkers: 'block', viewport: { width: W, height: 900 }, colorScheme: tema }); const pg = await ctx.newPage();
    const err = []; pg.on('pageerror', e => err.push(String(e.message).slice(0, 160))); pg.on('console', m => { if (m.type() === 'error') err.push(m.text().slice(0, 160)); });
    if (apagada || process.env.MUTANTE === '1') await pg.addInitScript(() => { window.__v8Barras196 = false; });
    if (process.env.MUTANTE === '2' || process.env.MUTANTE === '3') await pg.addInitScript(m => { addEventListener('load', () => { const b = bgBq;
      bgBq = g => (m === '2' && g.a > 0 && g.r < 0) ? bgB(g.c, 100, true) : (m === '3' && g.a > 0 && g.r === 0) ? bgB(g.c, 0, true) : b(g); }); }, process.env.MUTANTE);
    await pg.clock.setFixedTime(new Date('2026-11-19T10:00:00-06:00'));
    await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof loadDemo === 'function' && typeof bgState === 'function');
    return { ctx, pg, err };
  };
  // pone los grupos y los gastos; devuelve lo repartido y lo gastado de cada grupo
  const prep = (pg, lang, tema, conGastos) => pg.evaluate(([l, th, G, GS, con]) => {
    loadDemo('base'); S.onboarded = true; S.toured = true; S.lang = l; S.theme = th; S.swHint = true;
    S.tips = { today: 1, debts: 1, savings: 1, money: 1, progress: 1, pro: 1 }; S.proTour = 2;
    proS().grp = eval('(' + G + ')')(); proS().g = []; const gas = eval('(' + GS + ')'); const out = {};
    proS().grp.forEach((g, i) => { const s = con ? gas[g.id](g.a) : 0; out[g.id] = { a: g.a, s }; if (s > 0) proS().g.push({ id: 'b' + i, d: localISO(), a: s, k: g.id, src: 'mano' }); });
    save(true); if (typeof applyTheme === 'function') applyTheme(); tab = 'savings'; render(); window.scrollTo(0, 0); return out;
  }, [lang, tema, GRUPOS.toString(), '({' + Object.entries(GASTO).map(([k, f]) => k + ':' + f.toString()).join(',') + '})', conGastos]);
  const cerrar = async pg => { if (await pg.evaluate(() => typeof sheetOpen === 'function' && sheetOpen())) { await pg.evaluate(() => closeSheet(true)); await pg.waitForTimeout(400); } };
  const abrir = async pg => { await cerrar(pg); await pg.click('#view [data-action="ess"]'); await pg.waitForTimeout(800); };
  // una barrita: ancho a la vista en %, borde (box-shadow), rayas (fondo de la i)
  const medir = sel => [...document.querySelectorAll(sel)].map(s => { const i = s.querySelector('i'), rs = s.getBoundingClientRect(), ri = i.getBoundingClientRect(), cs = getComputedStyle(s);
    return { pct: rs.width > 0 ? ri.width / rs.width * 100 : -1, borde: cs.boxShadow !== 'none' && /inset/.test(cs.boxShadow), raya: /gradient/.test(getComputedStyle(i).backgroundImage), w: rs.width, over: s.classList.contains('over') }; });
  const filasHoja = pg => pg.evaluate(m => { const f = eval('(' + m + ')');
    return [...document.querySelectorAll('#sheetBody .tp-rows .tp-g')].map(e => { const src = e.getAttribute('data-tp-src') || '', b = f.call(null, '#sheetBody [data-tp-src="' + src + '"] .bg-b')[0]; return { id: src.replace('#bgC_', ''), b }; }); }, medir.toString());
  const tol = (x, y) => Math.abs(x - y) <= 0.6;
  const mira = (r, nom, b, esp, donde) => {
    ok(r + '-ancho', b && tol(b.pct, esp[0]), `${donde} ${nom} ancho ${b && b.pct.toFixed(1)} en vez de ${esp[0].toFixed(1)}`);
    ok(r + '-borde', b && b.borde === esp[1], `${donde} ${nom} borde ${b && b.borde} en vez de ${esp[1]}`);
    ok(r + '-se-ve', b && b.w > 20, `${donde} ${nom} la barrita mide ${b && b.w}`);
  };
  const textos = pg => pg.evaluate(() => ({ hoja: document.getElementById('sheetBody').innerText, alto: Math.round(document.getElementById('sheet').getBoundingClientRect().height), view: document.getElementById('view').innerText }));

  for (const lang of ['es', 'en']) for (const W of [440, 390, 320]) for (const tema of ['light', 'dark']) {
    const tag = `${lang}-${W}-${tema}`;
    // A · con gastos
    let { ctx, pg, err } = await nueva(W, tema);
    let mon = await prep(pg, lang, tema, true); await abrir(pg);
    ok('A-hoja', await pg.evaluate(() => SHCUR && SHCUR.k === 'tpbg'), tag + ' no abrió la hoja de lo básico');
    let fs_ = await filasHoja(pg);
    ok('A-cinco', fs_.length === 5 && IDS.every(id => fs_.some(x => x.id === id)), tag + ' filas ' + fs_.map(x => x.id).join(','));
    for (const x of fs_) mira('A-' + x.id, x.id, x.b, regla(mon[x.id].a, mon[x.id].s), tag + ' hoja');
    const conTx = await textos(pg);
    // la hoja de cada grupo, por el toque de su fila
    for (const id of IDS) {
      await abrir(pg); const f = await pg.$(`#sheetBody [data-tp-src="#bgC_${id}"]`); if (!f) { ok('G-' + id + '-toque', false, tag + ' sin fila ' + id); continue; }
      await f.click(); await pg.waitForTimeout(700);
      const k = await pg.evaluate(() => SHCUR && SHCUR.k); ok('G-toque', k === 'bg:' + id, `${tag} ${id} abrió ${k}`);
      const b = (await pg.evaluate(m => eval('(' + m + ')')('#sheetBody > .bg-b'), medir.toString()))[0];
      mira('G-' + id, id, b, regla(mon[id].a, mon[id].s), tag + ' hoja del grupo');
    }
    // la muestra de «Color y emoji» (casa): llena
    await abrir(pg); const ed = await pg.$('#sheetBody [data-tp-src="#bgEdit"]');
    if (ed) { await ed.click(); await pg.waitForTimeout(700); const c = await pg.$('#sheetBody [data-action="bg-color"][data-g="casa"]');
      if (c) { await c.click(); await pg.waitForTimeout(700); const b = (await pg.evaluate(m => eval('(' + m + ')')('#bgCSample .bg-b'), medir.toString()))[0]; mira('M-muestra', 'casa', b, [100, false], tag + ' muestra'); }
      else ok('M-muestra-ancho', false, tag + ' sin el botón de color'); }
    else ok('M-muestra-ancho', false, tag + ' sin la fila de repartir');
    // el ejemplo de la capa 60 (sin entrada; se abre con shPro)
    await cerrar(pg); await pg.evaluate(() => shPro()); await pg.waitForTimeout(700);
    const ej = await pg.evaluate(m => eval('(' + m + ')')('#sheetBody .pm-riel .bg-b'), medir.toString());
    ok('E-dos', ej.length === 2, tag + ' ejemplo con ' + ej.length + ' barritas');
    if (ej.length === 2) { mira('E-casa', 'Casa', ej[0], [100000 / 300000 * 100, false], tag + ' ejemplo'); mira('E-gustitos', 'Gustitos', ej[1], [0, true], tag + ' ejemplo'); }
    ok('A-consola', err.length === 0, tag + ' consola: ' + err.slice(0, 2).join(' / '));
    await ctx.close();
    // A con la capa apagada: los mismos textos y el mismo alto
    ({ ctx, pg, err } = await nueva(W, tema, true)); await prep(pg, lang, tema, true); await abrir(pg);
    const offTx = await textos(pg); const fsOff = await filasHoja(pg);
    ok('C-textos-hoja', offTx.hoja === conTx.hoja, tag + ' la hoja cambia de texto');
    ok('C-alto', offTx.alto === conTx.alto, `${tag} alto ${offTx.alto} contra ${conTx.alto}`);
    ok('C-tu-plata', offTx.view === conTx.view, tag + ' Tu plata cambia de texto');
    if (!process.env.MUTANTE) ok('C-antes', fsOff.length === 5 && fsOff.every(x => { const a = mon[x.id].a, s = mon[x.id].s, w = a > 0 ? Math.min(100, s / a * 100) : s > 0 ? 100 : 0; return x.b && tol(x.b.pct, w); }), tag + ' apagada no es lo de antes (lo gastado)');
    await ctx.close();
    // B · el período sin gastos
    ({ ctx, pg, err } = await nueva(W, tema)); mon = await prep(pg, lang, tema, false); await abrir(pg);
    fs_ = await filasHoja(pg);
    for (const x of fs_) mira('B-' + x.id, x.id, x.b, regla(mon[x.id].a, 0), tag + ' sin gastos');
    ok('B-consola', err.length === 0, tag + ' consola: ' + err.slice(0, 2).join(' / '));
    await ctx.close();
  }
  await br.close();
  const res = Object.entries(cuenta).map(([k, v]) => `${k} ${v[0]} de ${v[1]}`).join(' · ');
  fallas.slice(0, 30).forEach(f => console.log('  ✗ ' + f)); if (fallas.length > 30) console.log(`  … y ${fallas.length - 30} más`);
  console.log('\nbarras196: ' + res); const bien = casos - fallas.length; console.log(`${bien} de ${casos}`); process.exit(fallas.length ? 1 : 0);
})().catch(e => { console.log('ERR', String(e && e.stack || e).slice(0, 800)); process.exit(1); });
