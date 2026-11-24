// spec 6v8.68 (P204, «Te falta repartir»; Wil 24 nov 07:25:57Z): «Cuánto va a cada grupo» sin la fila «Lo básico al mes» abajo; la frase de arriba
// sale siempre y lleva la cuenta (lo básico menos lo escrito, el monto en negrita); al bajar la lista queda pegada debajo de la barra de «‹ Atrás»,
// de lado a lado, con el fondo de la hoja, y el desvanecido de 14 px pasa de la barra a la frase. Las reglas de guardar no cambian (6u B8).
// Se llega por los toques de la persona: Tu plata › «Lo básico» › «Lo básico al mes» (grupos guardados) o «Repartí lo básico en grupos» (sin grupos).
// Cada estado se abre dos veces: con la capa 94 apagada (window.__v8FaltaRepartir = false, referencia) y prendida.
// Datos: falta204/pro.json (copia de pruebas/galeria-v8/datos/pro.json, campo S, 24 nov). Teclado simulado: falta204/teclado.js (de la maqueta de Diseño).
// Uso, desde pruebas/: CHROME=… NODE_PATH=$(npm root -g) node v8/falta204.cjs   (APP=otra/index.html; ANCHOS=440,320; TEMAS=dark)
// MUTANTE=1 la cuenta no resta lo escrito · 2 la capa apagada · 3 el brillo de la frase sin correr (costura con la barra) · 4 la frase sin pegar · 5 la frase con fondo también sin pegar (tapa el anillo del foco del nombre de abajo, v799/aw-d).
// Todos tienen que fallar. Sale con 1 si algo falla.
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'), zlib = require('zlib');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
const DIR = path.join(__dirname, 'falta204');
const BASE = JSON.parse(fs.readFileSync(path.join(DIR, 'pro.json'), 'utf8'));
const TECLADO = fs.readFileSync(path.join(DIR, 'teclado.js'), 'utf8');
const MUT = process.env.MUTANTE || '';
const KEY = 'homecoming.v7.proto', RELOJ = '2026-11-11T10:00:00-06:00';
const ALTO = { 440: 956, 390: 844, 320: 568 }, KB = { 440: 378, 390: 336, 320: 260 };
const ANCHOS = (process.env.ANCHOS || '440,390,320').split(',').map(Number), TEMAS = (process.env.TEMAS || 'light,dark').split(',');
const G = ['casa', 'comida', 'pasajes', 'familia', 'gustos'];
const fmt = n => '₡' + String(n).replace(/\B(?=(\d{3})+(?!\d))/g, ',');
const T = { es: { falta: (x, t) => `Te falta repartir ${x} de ${t}.`, mas: x => `Son ${x} más que lo básico.` },
            en: { falta: (x, t) => `${x} of ${t} left to split.`, mas: x => `${x} over your basics.` } };
const fallas = []; const cuenta = {}; let casos = 0; let pegadasMedidas = 0, tecladoMedido = 0;
const ok = (regla, c, m) => { casos++; cuenta[regla] = cuenta[regla] || [0, 0]; cuenta[regla][1]++; if (c) cuenta[regla][0]++; else fallas.push(regla + ' · ' + m); };
function pix(png) { // PNG de 1×1 (como v8/color-arriba.cjs)
  let o = 8, idat = []; while (o < png.length) { const n = png.readUInt32BE(o), t = png.toString('ascii', o + 4, o + 8); if (t === 'IDAT') idat.push(png.slice(o + 8, o + 8 + n)); o += 12 + n; }
  const d = zlib.inflateSync(Buffer.concat(idat)); return [d[1], d[2], d[3]]; }

// los datos de cada caso y lo que se escribe, en orden; después de cada paso se lee la frase
const CASOS = {
  primera: { datos: d => { delete d.pro.grp; }, M: 800000, inicio: [0, 0, 0, 0, 0],
    pasos: [null, ['casa', 250000], ['comida', 200000], ['pasajes', 50000], ['familia', 200000], ['gustos', 100000], ['gustos', 150000], ['casa', '']] },
  guardado: { datos: () => {}, M: 800000, inicio: [300000, 250000, 100000, 60000, 90000], pasos: [null, ['gustos', 70000], ['casa', 400000]] },
  descuadre: { datos: d => { d.essentials = 700000; }, M: 700000, inicio: [300000, 250000, 100000, 60000, 90000], pasos: [null, ['casa', 200000], ['comida', 50000]] },
};

async function abrir(br, { caso, W, tema, lang, off }) {
  const d = JSON.parse(JSON.stringify(BASE)); CASOS[caso].datos(d); d.lang = lang; d.theme = tema;
  const ctx = await br.newContext({ viewport: { width: W, height: ALTO[W] }, deviceScaleFactor: 1, colorScheme: tema, locale: 'es-CR', timezoneId: 'America/Costa_Rica', serviceWorkers: 'block', reducedMotion: 'reduce' });
  await ctx.addInitScript(({ key, val, off, mal }) => {
    if (!sessionStorage.getItem('__f204')) { sessionStorage.setItem('__f204', '1'); try { localStorage.clear(); localStorage.setItem(key, val); } catch (e) {} }
    if (off) window.__v8FaltaRepartir = false; if (mal) window.__v8FaltaMal = mal;
  }, { key: KEY, val: JSON.stringify(d), off: off || MUT === '2', mal: !off && MUT === '1' ? 'suma' : '' });
  await ctx.addInitScript(TECLADO);
  const pg = await ctx.newPage(); pg._err = [];
  pg.on('console', m => { if (m.type() === 'error') pg._err.push(m.text().slice(0, 200)); }); pg.on('pageerror', e => pg._err.push(String(e).slice(0, 200)));
  pg.on('dialog', x => x.dismiss().catch(() => {}));
  await pg.clock.setFixedTime(new Date(RELOJ));
  await pg.goto('file://' + APP); await pg.waitForTimeout(1200);
  await pg.addStyleTag({ content: '#toast{display:none!important}' });
  if (!off && MUT === '3') await pg.addStyleTag({ content: '#sheet.full #sheetBody p.bg-now{background-position:0 0!important;background-size:auto!important}' });
  if (!off && MUT === '5') await pg.addStyleTag({ content: '#sheet.full #sheetBody p.bg-now{background-color:var(--vd-sheet-full)!important}' });
  if (!off && MUT === '4') await pg.addStyleTag({ content: '#sheet.full #sheetBody p.bg-now{position:static!important}' });
  await pg.evaluate(() => document.fonts.ready);
  // los toques: Tu plata › «Lo básico» › la puerta a «Cuánto va a cada grupo»
  await pg.locator('nav [data-action=tab][data-tab=savings]').first().click(); await pg.waitForTimeout(600);
  await pg.locator('#view [data-action="ess"]').filter({ visible: true }).first().click(); await pg.waitForTimeout(800);
  const ed = pg.locator('#sheet button.tp-edit').filter({ visible: true });
  if (await ed.count()) await ed.first().click(); else await pg.locator('#sheet button.door').filter({ visible: true }).first().click();
  await pg.waitForTimeout(900);
  pg._llego = await pg.evaluate(() => document.querySelectorAll('#sheet.open #sheetBody input[id^=bgA_]').length === 5);
  return pg;
}

const LEER = () => {
  const b = document.getElementById('sheetBody'), ps = b ? b.querySelectorAll('p.bg-now') : [], p = ps[0], x = p && p.querySelectorAll('.n204-x');
  const cs = e => getComputedStyle(e);
  return { n: ps.length, texto: p ? p.textContent : null, prev: p && p.previousElementSibling ? p.previousElementSibling.className : null,
    x: x && x.length === 1 ? [x[0].textContent, +cs(x[0]).fontWeight, cs(x[0]).fontSize] : x ? ['n=' + x.length] : null, pPeso: p ? +cs(p).fontWeight : null, pTam: p ? cs(p).fontSize : null,
    visible: !!p && p.getClientRects().length > 0, sum: b ? b.querySelectorAll('.bg-sum').length : -1, bgSum: !!document.getElementById('bgSum'),
    sw: document.documentElement.scrollWidth, vw: innerWidth };
};
const GEOM = () => {
  const sh = document.getElementById('sheet'), bar = sh.querySelector('.full-bar'), p = document.querySelector('#sheetBody p.bg-now');
  const r = e => { const q = e.getBoundingClientRect(); return { l: q.left, t: q.top, r: q.right, b: q.bottom, w: q.width, h: q.height }; };
  const sr = r(sh), pr = p && r(p), c = pr && document.elementFromPoint(pr.l + pr.w / 2, pr.t + pr.h / 2);
  const mask = e => { const s = getComputedStyle(e); return s.maskImage || s.webkitMaskImage || 'none'; };
  return { sh: sr, cl: sh.clientLeft, ct: sh.clientTop, cw: sh.clientWidth, st: sh.scrollTop, sH: sh.scrollHeight, cH: sh.clientHeight, bar: r(bar), p: pr,
    encima: !!c && (c === p || p.contains(c)), pegada: !!p && p.classList.contains('n204-pegada'), maskBarra: mask(bar), maskP: p ? mask(p) : 'none',
    fondoP: p && getComputedStyle(p).backgroundColor, bgY: p ? parseFloat(getComputedStyle(p).backgroundPositionY) : NaN, bgS: p ? getComputedStyle(p).backgroundPositionY + ' / ' + getComputedStyle(p).backgroundSize : '', fondoHoja: getComputedStyle(sh).backgroundColor, kb: sh.classList.contains('kb') };
};

async function bajar(pg) { // la persona baja la lista con el dedo (rueda del ratón sobre la hoja)
  const b = await pg.evaluate(() => { const q = document.getElementById('sheet').getBoundingClientRect(); return [q.left + q.width / 2, q.top + q.height / 2]; });
  await pg.mouse.move(b[0], b[1]); for (let i = 0; i < 8; i++) { await pg.mouse.wheel(0, 400); await pg.waitForTimeout(60); } await pg.waitForTimeout(400);
}
async function pegada(pg, g0, k) { // g0: antes de bajar (null: medir lo que haya, con el teclado)
  const g = await pg.evaluate(GEOM);
  if (!g.p || (g0 && !g0.p)) { ok('hay frase para pegar', false, `${k}: sin frase`); return; }
  const falta = g0 ? g0.p.t - g0.bar.b : null;
  if (g.st > 0 && (g0 ? g.st >= falta - 0.5 : g.p.t <= g.bar.b + 1)) { pegadasMedidas++;
    ok('al bajar, pegada debajo de la barra', Math.abs(g.p.t - g.bar.b) <= 1 && g.encima, `${k}: frase ${g.p.t.toFixed(1)} barra ${g.bar.b.toFixed(1)} scroll ${g.st} encima ${g.encima}`);
    ok('de lado a lado', Math.abs(g.p.l - (g.sh.l + g.cl)) <= 1 && Math.abs(g.p.w - g.cw) <= 1, `${k}: frase ${g.p.l}+${g.p.w}, hoja ${g.sh.l + g.cl}+${g.cw}`);
    ok('el desvanecido pasa a la frase', g.pegada && g.maskBarra === 'none' && /gradient/.test(g.maskP), `${k}: pegada ${g.pegada}, barra ${g.maskBarra}, frase ${g.maskP}`);
    ok('el color de la hoja', g.fondoP === g.fondoHoja, `${k}: ${g.fondoP} vs ${g.fondoHoja}`);
    ok('el brillo corrido lo que la frase está debajo del borde de la hoja', Math.abs(g.bgY + (g.p.t - g.sh.t - g.ct)) <= 1, `${k}: posición ${g.bgY} (${g.bgS}), frase a ${(g.p.t - g.sh.t - g.ct).toFixed(1)} del borde, mide ${g.p.h.toFixed(1)}`);
    await costura(pg, g, k);
  } else if (g0) ok('si la lista baja poco, la frase sube con ella y la barra queda igual', Math.abs(g.p.t - (g0.p.t - g.st)) <= 1 && !g.pegada && /gradient/.test(g.maskBarra), `${k}: frase ${g.p.t.toFixed(1)} (antes ${g0.p.t.toFixed(1)}, bajó ${g.st}), pegada ${g.pegada}, barra ${g.maskBarra}`);
}
async function costura(pg, g, k) { // el fondo justo arriba (barra) y justo abajo (frase, en su relleno) del borde: tienen que calzar
  const ys = [Math.floor(g.bar.b) - 2, Math.ceil(g.bar.b) + 2], dif = [];
  for (const f of [0.08, 0.5, 0.92]) { const x = Math.round(g.sh.l + g.cl + g.cw * f); const c = [];
    for (const y of ys) c.push(pix(await pg.screenshot({ clip: { x, y, width: 1, height: 1 }, animations: 'disabled' })));
    dif.push(Math.max(...[0, 1, 2].map(i => Math.abs(c[0][i] - c[1][i])))); }
  if (process.env.VER) console.log('costura', k, dif.join('/'));
  ok('costura', Math.max(...dif) <= 4, `${k}: diferencia ${dif.join('/')} entre la barra y la frase`);
}

(async () => {
  const br = await chromium.launch({ executablePath: process.env.CHROME || undefined });
  const combos = []; for (const W of ANCHOS) for (const tema of TEMAS) combos.push([W, tema, 'es']);
  if (ANCHOS.includes(440) && TEMAS.includes('dark')) combos.push([440, 'dark', 'en']); if (ANCHOS.includes(320) && TEMAS.includes('light')) combos.push([320, 'light', 'en']);
  for (const [W, tema, lang] of combos) for (const caso of Object.keys(CASOS)) {
    const k = `${caso} ${W} ${tema} ${lang}`, C = CASOS[caso];
    const ref = await abrir(br, { caso, W, tema, lang, off: true }); const pg = await abrir(br, { caso, W, tema, lang });
    ok('llega por toques', ref._llego && pg._llego, k);
    if (!pg._llego) { await ref.context().close(); await pg.context().close(); continue; }
    const r0 = await ref.evaluate(LEER); ok('control: la capa apagada deja la fila de abajo', r0.sum === 1, `${k}: con la capa apagada .bg-sum = ${r0.sum}`);
    const v = C.inicio.slice();
    for (const paso of C.pasos) {
      if (paso) { const [g, val] = paso; await pg.fill('#bgA_' + g, String(val)); await pg.waitForTimeout(120); v[G.indexOf(g)] = val === '' ? 0 : val; }
      const m = await pg.evaluate(LEER), s = v.reduce((a, b) => a + b, 0), d = C.M - s, x = fmt(Math.abs(d));
      const esp = d >= 0 ? T[lang].falta(x, fmt(C.M)) : T[lang].mas(x), kk = `${k} suma ${s}`;
      ok('una frase, debajo de la ayuda, a la vista', m.n === 1 && m.prev === 'hint' && m.visible, `${kk}: ${m.n} frases, antes «${m.prev}», visible ${m.visible}`);
      ok('el texto lleva la cuenta', m.texto === esp, `${kk}: «${m.texto}» en vez de «${esp}»`);
      ok('el monto en negrita (700), del tamaño de la frase', !!m.x && m.x[0] === x && m.x[1] >= 700 && m.x[2] === m.pTam && m.pPeso < 700, `${kk}: ${JSON.stringify(m.x)} frase ${m.pPeso} ${m.pTam}`);
      ok('sin la fila «Lo básico al mes» abajo', m.sum === 0 && !m.bgSum, `${kk}: .bg-sum ${m.sum}, #bgSum ${m.bgSum}`);
      ok('nada se sale a lo ancho', m.sw <= m.vw, `${kk}: ${m.sw} > ${m.vw}`);
    }
    // sin bajar: la frase en su lugar, la barra con su desvanecido
    const g0 = await pg.evaluate(GEOM);
    ok('sin bajar, la barra sigue con su desvanecido', !!g0.p && g0.st > 0 || (/gradient/.test(g0.maskBarra) && !g0.pegada), `${k}: máscara de la barra ${g0.maskBarra}, pegada ${g0.pegada}`);
    ok('sin pegar, la frase no tapa (sin fondo)', !!g0.p && (g0.st > 0 || /rgba\(0, 0, 0, 0\)|transparent/.test(g0.fondoP)), `${k}: fondo de la frase sin pegar ${g0.fondoP}`);
    // al bajar: pegada debajo de la barra, de lado a lado, con el fondo de la hoja (si la lista baja lo bastante)
    await bajar(pg); await pegada(pg, g0, k);
    // con el teclado: el campo con el foco a la vista, debajo de la frase, y la cuenta sigue
    await pg.locator('#bgA_gustos').click(); await pg.evaluate(px => window.__teclado(px), KB[W]); await pg.waitForTimeout(1000);
    await pg.keyboard.press('End'); await pg.keyboard.type('5'); await pg.waitForTimeout(300);
    const kbm = await pg.evaluate(() => { const i = document.activeElement, q = i.getBoundingClientRect(), p = document.querySelector('#sheetBody p.bg-now') || document.createElement('p'), pr = p.getBoundingClientRect(), bar = document.querySelector('#sheet .full-bar').getBoundingClientRect();
      const c = document.elementFromPoint(q.left + q.width / 2, q.top + q.height / 2), cp = document.elementFromPoint(pr.left + pr.width / 2, pr.top + pr.height / 2);
      return { id: i.id, t: q.top, b: q.bottom, pb: pr.bottom, pt: pr.top, bb: bar.bottom, vh: visualViewport.height, campo: c === i, frase: !!cp && (cp === p || p.contains(cp)), kb: !!document.querySelector('#sheet.kb'), texto: p.textContent, val: i.value }; });
    if (kbm.kb) { tecladoMedido++; await pegada(pg, null, k + ' con teclado');
      ok('con el teclado, el campo a la vista', kbm.id === 'bgA_gustos' && kbm.campo && kbm.t >= kbm.pb - 14 && kbm.b <= kbm.vh, `${k}: campo ${kbm.t.toFixed(0)}–${kbm.b.toFixed(0)}, frase hasta ${kbm.pb.toFixed(0)}, visible hasta ${kbm.vh}, encima ${kbm.campo}`);
      ok('con el teclado, la frase a la vista', kbm.frase && kbm.pt >= kbm.bb - 1, `${k}: frase ${kbm.pt.toFixed(0)} barra ${kbm.bb.toFixed(0)}`);
      const s = await pg.evaluate(() => [...document.querySelectorAll('#sheetBody input[id^=bgA_]')].reduce((a, i) => a + (Math.round(Number(String(i.value).replace(/,/g, ''))) || 0), 0));
      const d = C.M - s, esp = d >= 0 ? T[lang].falta(fmt(Math.abs(d)), fmt(C.M)) : T[lang].mas(fmt(Math.abs(d)));
      ok('con el teclado, la cuenta sigue', kbm.texto === esp, `${k}: «${kbm.texto}» en vez de «${esp}» (campo ${kbm.val})`);
    } else ok('el teclado simulado abre', false, k);
    ok('consola sin errores', pg._err.length === 0 && ref._err.length === 0, `${k}: ${pg._err.concat(ref._err).slice(0, 2).join(' / ')}`);
    await ref.context().close(); await pg.context().close();
  }
  // guardar: lo mismo con la capa prendida que apagada (6u B8), por los toques, en los tres casos
  const W = ANCHOS.includes(390) ? 390 : ANCHOS[0];
  for (const caso of Object.keys(CASOS)) for (const val of ['', '70000']) {
    const res = [];
    for (const off of [true, false]) { const pg = await abrir(br, { caso, W, tema: TEMAS[0], lang: 'es', off });
      if (val) await pg.fill('#bgA_gustos', val); await pg.waitForTimeout(150);
      await pg.locator('#sheet [data-action="bg-save"]').click(); await pg.waitForTimeout(900);
      res.push(await pg.evaluate(() => { const c = document.querySelector('#confirm.open'); const sh = document.querySelector('#sheet.open #sheetBody h3');
        return JSON.stringify({ grp: S.pro && S.pro.grp, ess: S.essentials, conf: c ? c.textContent.trim() : null, hoja: sh ? sh.textContent : null }); }));
      await pg.context().close(); }
    ok('guardar no cambia', res[0] === res[1], `${caso} «${val}»: apagada ${res[0].slice(0, 160)} · prendida ${res[1].slice(0, 160)}`);
  }
  ok('se midió lo pegado', pegadasMedidas > 0, 'en ningún estado la frase quedó pegada');
  ok('se midió el teclado', tecladoMedido > 0, 'el teclado no abrió en ningún estado');
  await br.close();
  for (const [r, [a, b]] of Object.entries(cuenta)) console.log((a === b ? 'ok  ' : 'MAL ') + r + ': ' + a + ' de ' + b);
  const pasan = casos - fallas.length; console.log(`\n${pasan} de ${casos} comprobaciones pasan` + (MUT ? ` (MUTANTE=${MUT})` : ''));
  if (fallas.length) { console.log('Fallas (primeras 25):'); fallas.slice(0, 25).forEach(f => console.log(' - ' + f)); }
  process.exit(fallas.length ? 1 : 0);
})().catch(e => { console.log('ERR', String(e && e.stack || e).slice(0, 800)); process.exit(1); });
