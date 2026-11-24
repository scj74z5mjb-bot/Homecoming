// spec 6v8.60 (P178 H4; Wil 23 nov 21:36:29Z, «A. Dos filas»): en la hoja «Lo básico hasta tu día de pago» sin grupos, con «Otros»,
// «Lo que anotaste {Sg + O}» se cambia por «De lo básico {Sg}» y «Otros {O}» con su línea chica. Escenario de Revisión (h4_otros.cjs):
// ₡90,000 de casa y ₡120,000 de «Otros» con lo básico de ₡800,000: 800,000 − 90,000 = 710,000 tiene que leerse en la hoja.
// Mide: el orden y el texto exacto de las dos filas (ES y EN), los montos = bgState() y la resta a la vista, sin «Lo que anotaste»,
// la línea chica entera (sin cortar), filas de 44 px o más dentro de la hoja, cada toque abre su lista (solo casa / solo «Otros»),
// las cifras de la hoja y la pantalla de Tu plata iguales con la capa apagada, y tres controles: sin «Otros» la fila de siempre,
// con grupos las filas de siempre, y la lista «all» igual que antes. 440/390/320, día y noche, ES y EN; consola sin errores.
// MUTANTE=1 (window.__v8Otros178 = false) tiene que fallar; MUTANTE=2 (la fila ₡0 con toque) también. Uso: CHROME=… NODE_PATH=$(npm root -g) node v8/otros178.cjs
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
const APP = process.env.APP || path.resolve(__dirname, '../../app/index.html');
const CHROME = process.env.CHROME;
const TXT = { es: { b: 'De lo básico', o: 'Otros', n: 'No sale de lo básico; baja lo que te queda.', all: 'Lo que anotaste' },
              en: { b: 'From the basics', o: 'Other', n: 'Not part of the basics; it lowers what you have left.', all: 'What you logged' } };
const fallas = []; const cuenta = {}; let casos = 0;
const ok = (regla, c, m) => { casos++; cuenta[regla] = cuenta[regla] || [0, 0]; cuenta[regla][1]++; if (c) cuenta[regla][0]++; else fallas.push(regla + ' · ' + m); };
const GRUPOS = () => { const e = S.essentials, ids = ['casa', 'comida', 'pasajes', 'familia', 'gustos'], par = [0.4, 0.25, 0.15, 0.1, 0.1];
  const a = ids.map((id, i) => Math.round(e * par[i])); a[0] += e - a.reduce((u, x) => u + x, 0);
  return ids.map((id, i) => ({ id, n: '', a: a[i], c: ['dorado', 'verde', 'celeste', 'rosado', 'violeta'][i] })); };
const num = s => +String(s).replace(/[^\d.]/g, '');
const money0 = n => '₡' + n.toLocaleString('en-US');

(async () => {
  if (!fs.existsSync(APP)) { console.log('no está ' + APP); process.exit(1); }
  const br = await chromium.launch({ executablePath: CHROME });
  const nueva = async (W, tema) => {
    const ctx = await br.newContext({ serviceWorkers: 'block', viewport: { width: W, height: 900 }, colorScheme: tema }); const pg = await ctx.newPage();
    const err = []; pg.on('pageerror', e => err.push(String(e.message).slice(0, 160))); pg.on('console', m => { if (m.type() === 'error') err.push(m.text().slice(0, 160)); });
    if (process.env.MUTANTE === '1') await pg.addInitScript(() => { window.__v8Otros178 = false; });
    await pg.clock.setFixedTime(new Date('2026-11-19T10:00:00-06:00'));
    await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof loadDemo === 'function' && typeof bgState === 'function');
    return { ctx, pg, err };
  };
  const prep = (pg, lang, tema, como) => pg.evaluate(([l, th, como, G]) => {
    loadDemo('base'); S.onboarded = true; S.toured = true; S.lang = l; S.theme = th; S.swHint = true;
    S.tips = { today: 1, debts: 1, savings: 1, money: 1, progress: 1, pro: 1 }; S.proTour = 2;
    if (como.grupos) proS().grp = eval('(' + G + ')')();
    proS().g.push(...como.gastos.map((x, i) => ({ id: 'sp' + i, d: localISO(), a: x[1], k: x[0], src: 'mano' })));
    save(true); if (typeof applyTheme === 'function') applyTheme(); tab = 'savings'; render(); window.scrollTo(0, 0);
  }, [lang, tema, como, GRUPOS.toString()]);
  const abrir = async pg => { if (await pg.evaluate(() => typeof sheetOpen === 'function' && sheetOpen())) { await pg.evaluate(() => closeSheet(true)); await pg.waitForTimeout(400); }
    await pg.click('#view [data-action="ess"]'); await pg.waitForTimeout(800); };
  const leer = pg => pg.evaluate(() => {
    const b = document.getElementById('sheetBody'), sh = document.getElementById('sheet').getBoundingClientRect(), B = bgState();
    const filas = [...b.querySelectorAll('.tp-rows > .row-btn')].map(e => { const r = e.getBoundingClientRect(), n = e.querySelector('.name'), sm = n && n.querySelector('small');
      const sr = sm ? sm.getBoundingClientRect() : null;
      return { nombre: n ? (n.firstChild && n.firstChild.nodeType === 3 ? n.firstChild.nodeValue : n.textContent).trim() : '', linea: sm ? sm.textContent.trim() : null,
        amt: (e.querySelector('.amt') || {}).textContent, l: e.dataset.l || null, src: e.dataset.tpSrc || null, h: r.height, x0: r.left, x1: r.right,
        lineaEntera: sm ? sm.scrollWidth <= sm.clientWidth + 1 && sr.right <= r.right + 0.5 && sr.height > 0 && getComputedStyle(sm).display !== 'none' : null,
        cortado: n ? n.scrollWidth > n.clientWidth + 1 : false }; });
    return { k: SHCUR && SHCUR.k, B: { ok: B.ok, M: B.M, X: B.X, Sg: B.Sg, O: B.O }, filas, shL: sh.left, shR: sh.right,
      big: (b.querySelector('.tp-num .big') || {}).textContent, money: (b.querySelector('.tp-num p.money') || {}).textContent,
      bar: (b.querySelector('.tp-num .bar i') || { style: {} }).style.width, sMoney: money(B.Sg), oMoney: money(B.O), allMoney: money(B.Sg + B.O) };
  });
  const lista = async (pg, l) => {
    const b = await pg.$(`#sheetBody .tp-rows .row-btn[data-l="${l}"]`); if (!b) return { k: null, h3: null, filas: [] };
    await b.click(); await pg.waitForTimeout(700);
    return pg.evaluate(() => ({ k: SHCUR && SHCUR.k, h3: (document.querySelector('#sheetBody h3') || {}).textContent,
      filas: [...document.querySelectorAll('#bgList .row-btn .amt')].map(e => e.textContent) }));
  };

  for (const lang of ['es', 'en']) for (const W of [440, 390, 320]) for (const tema of ['light', 'dark']) {
    const et = `${lang}_${W}_${tema}`, T = TXT[lang];
    // ---- 1 · con «Otros» y sin grupos: dos filas
    { const { ctx, pg, err } = await nueva(W, tema);
      await prep(pg, lang, tema, { gastos: [['casa', 90000], ['otros', 120000]] }); await pg.waitForTimeout(300);
      await abrir(pg); const r = await leer(pg);
      ok('hoja tpbg sin grupos', r.k === 'tpbg' && !r.B.ok, `${et} k=${r.k} ok=${r.B.ok}`);
      ok('cifras del escenario', r.B.M === 800000 && r.B.Sg === 90000 && r.B.O === 120000 && r.B.X === 710000, `${et} ${JSON.stringify(r.B)}`);
      const f = r.filas;
      ok('dos filas en su orden', f.length === 2 && f[0].nombre === T.b && f[1].nombre === T.o, `${et} ${JSON.stringify(f.map(x => x.nombre))}`);
      ok('sin «Lo que anotaste»', !f.some(x => x.nombre === T.all || x.src === '#bgAll'), `${et}`);
      ok('montos = bgState', f.length === 2 && f[0].amt === r.sMoney && f[1].amt === r.oMoney, `${et} ${f.map(x => x.amt)}`);
      ok('la resta a la vista', f.length === 2 && num(r.big) === 710000 && num(r.money) === 800000 && num(r.money) - num(f[0].amt) === num(r.big), `${et} ${r.big} ${r.money} ${f[0] && f[0].amt}`);
      ok('línea chica de «Otros»', f.length === 2 && f[1].linea === T.n && f[0].linea === null, `${et} ${f[1] && f[1].linea}`);
      ok('línea entera', f.length === 2 && f[1].lineaEntera === true, `${et}`);
      ok('44 px, dentro, sin cortar', f.length === 2 && f.every(x => x.h >= 44 && x.x0 >= r.shL - 0.5 && x.x1 <= r.shR + 0.5 && !x.cortado), `${et} ${JSON.stringify(f.map(x => [x.h, x.x0, x.x1, x.cortado]))}`);
      // los toques
      const l1 = await lista(pg, 'basico');
      ok('«De lo básico» abre su lista', l1.k === 'bgl:basico' && l1.h3 === T.b && l1.filas.length === 1 && num(l1.filas[0]) === 90000, `${et} ${JSON.stringify(l1)}`);
      await abrir(pg);
      const l2 = await lista(pg, 'otros');
      ok('«Otros» abre su lista', l2.k === 'bgl:otros' && l2.h3 === T.o && l2.filas.length === 1 && num(l2.filas[0]) === 120000, `${et} ${JSON.stringify(l2)}`);
      // la lista «all» de la app sigue igual (control: el envoltorio no la toca)
      const all = await pg.evaluate(() => { closeSheet(true); shBgList('all'); return { k: SHCUR && SHCUR.k, n: document.querySelectorAll('#bgList .row-btn').length, pfk: PF_K.join() }; });
      ok('control: «all» y PF_K iguales', all.k === 'bgl:all' && all.n === 2 && all.pfk === 'casa,comida,pasajes,familia,gustos,otros', `${et} ${JSON.stringify(all)}`);
      // las cifras y Tu plata, iguales con la capa apagada
      await pg.evaluate(() => closeSheet(true)); await pg.waitForTimeout(400);
      const vista = () => pg.evaluate(() => document.getElementById('view').innerText);
      await abrir(pg); const on = await leer(pg); await pg.evaluate(() => closeSheet(true)); await pg.waitForTimeout(400); const vOn = await vista();
      await pg.evaluate(() => { window.__v8Otros178 = false; }); await abrir(pg); const off = await leer(pg); await pg.evaluate(() => closeSheet(true)); await pg.waitForTimeout(400); const vOff = await vista();
      ok('cifras iguales con la capa apagada', on.big === off.big && on.money === off.money && on.bar === off.bar && off.filas.length === 1 && off.filas[0].amt === r.allMoney, `${et} ${on.big}/${off.big} ${on.bar}/${off.bar}`);
      ok('Tu plata igual con la capa apagada', vOn === vOff, `${et}`);
      ok('consola sin errores', err.length === 0, `${et} ${err.join(' | ')}`);
      await ctx.close(); }
    // ---- 4 · punto 4: solo «Otros» (Sg = 0): «De lo básico ₡0» sin toque, sin «›» visible, monto calzado con el de «Otros»
    { const { ctx, pg, err } = await nueva(W, tema);
      await prep(pg, lang, tema, { gastos: [['otros', 120000]] }); await pg.waitForTimeout(300); await abrir(pg);
      const c = await pg.evaluate(() => { const f = [...document.querySelectorAll('#sheetBody .tp-rows > .row-btn')];
        const a = f.map(e => e.querySelector('.amt').getBoundingClientRect().right), ch = f[0] && f[0].querySelector('.chev');
        return { n: f.length, tag: f[0] && f[0].tagName, act: f[0] && f[0].getAttribute('data-action'), dis: !!(f[0] && f[0].disabled), nombre: f[0] && f[0].querySelector('.name').textContent,
          amt: f[0] && f[0].querySelector('.amt').textContent, cero: money(0), chevVis: ch ? getComputedStyle(ch).visibility : 'no', calza: a.length === 2 && Math.abs(a[0] - a[1]) <= 1 }; });
      ok('Sg 0: fila sin toque', c.n === 2 && c.tag === 'BUTTON' && c.dis && !c.act && c.nombre === T.b && c.amt === c.cero, `${et} ${JSON.stringify(c)}`);
      ok('Sg 0: sin «›» visible y monto calzado', c.chevVis === 'hidden' && c.calza, `${et} ${JSON.stringify(c)}`);
      // un toque de verdad al centro de la fila (Revisión 24 nov: pg.click esperaba a que el botón se habilitara y no tocaba nada);
      // MUTANTE=2 la habilita como fila de lista justo antes del toque, y entonces tiene que fallar
      let llega = false;
      if (c.n) { if (process.env.MUTANTE === '2') await pg.evaluate(() => { const b = document.querySelector('#sheetBody .tp-rows > .row-btn:first-child'); b.disabled = false; b.setAttribute('data-action', 'bg-list'); b.setAttribute('data-l', 'basico'); });
        const r = await (await pg.$('#sheetBody .tp-rows > .row-btn:first-child')).boundingBox();
        llega = await pg.evaluate(([x, y]) => { const b = document.querySelector('#sheetBody .tp-rows > .row-btn:first-child'), e = document.elementFromPoint(x, y); return !!(e && b.contains(e)); }, [r.x + r.width / 2, r.y + r.height / 2]);
        await pg.mouse.click(r.x + r.width / 2, r.y + r.height / 2); await pg.waitForTimeout(600); }
      const sigue = await pg.evaluate(() => ({ k: SHCUR && SHCUR.k, abierta: document.getElementById('sheet').classList.contains('open') }));
      ok('Sg 0: tocarla no cierra la hoja', llega && sigue.k === 'tpbg' && sigue.abierta, `${et} llega=${llega} ${JSON.stringify(sigue)}`);
      ok('consola sin errores (Sg 0)', err.length === 0, `${et} ${err.join(' | ')}`);
      await ctx.close(); }
    // ---- 5 · punto 5: quitar el último gasto de una lista abierta desde la hoja; al volver, las filas dicen lo de bgState (sin y con grupos)
    for (const grupos of [0, 1]) { const { ctx, pg, err } = await nueva(W, tema);
      await prep(pg, lang, tema, { grupos, gastos: [['casa', 90000], ['otros', 120000]] }); await pg.waitForTimeout(300); await abrir(pg);
      const sel = grupos ? '#sheetBody .tp-rows [data-tp-src="#bgOther"]' : '#sheetBody .tp-rows .row-btn[data-l="otros"]';
      const b = await pg.$(sel); if (b) { await b.click(); await pg.waitForTimeout(700); }
      try { await pg.click('#bgList .row-btn', { timeout: 3000 }); await pg.waitForTimeout(700);
        await pg.click('#sheetBody [data-action="pf-rm"]', { timeout: 3000 }); await pg.waitForTimeout(300); await pg.click('#confirmYes', { timeout: 3000 }); await pg.waitForTimeout(1200); } catch (e) { /* sin la fila: los ok de abajo fallan */ }
      const v = await pg.evaluate(() => { const B = bgState(); return { k: SHCUR && SHCUR.k, O: B.O, Sg: B.Sg, big: (document.querySelector('#sheetBody .big') || {}).textContent, X: pfSigned(B.X),
        filas: [...document.querySelectorAll('#sheetBody .tp-rows > .row-btn:not(.tp-g):not(.tp-edit)')].map(e => [(e.querySelector('.name').firstChild || {}).nodeValue || e.querySelector('.name').textContent, e.querySelector('.amt') && e.querySelector('.amt').textContent]),
        sg: money(B.Sg), sgo: money(B.Sg + B.O) }; });
      const montos = v.filas.map(f => f[1]);
      ok('quitar el último: vuelve a la hoja', !!b && v.k === 'tpbg' && v.O === 0 && v.Sg === 90000, `${et} g${grupos} ${JSON.stringify(v)}`);
      ok('quitar el último: filas al día', !montos.includes(money0(120000, lang)) && !montos.includes(money0(210000, lang)) && montos.includes(v.sgo) && !v.filas.some(f => /Otros|Other/.test(f[0])), `${et} g${grupos} ${JSON.stringify(v.filas)}`);
      if (!grupos) ok('quitar el último: número al día', v.big && v.big.replace(/\s+/g, '') === v.X.replace(/\s+/g, ''), `${et} g${grupos} ${v.big} ${v.X}`);
      ok('consola sin errores (quitar)', err.length === 0, `${et} ${err.join(' | ')}`);
      await ctx.close(); }
    // ---- 6 · punto 6: con el teclado, Escape desde la lista devuelve el foco a la fila que la abrió
    if (tema === 'light') { const { ctx, pg, err } = await nueva(W, tema);
      await prep(pg, lang, tema, { gastos: [['casa', 90000], ['otros', 120000]] }); await pg.waitForTimeout(300); await abrir(pg);
      for (const l of ['basico', 'otros']) {
        const fb = await pg.$(`#sheetBody .tp-rows .row-btn[data-l="${l}"]`); if (!fb) { ok('Escape: el foco vuelve a la fila', false, `${et} ${l} sin la fila`); continue; }
        await fb.focus(); await pg.keyboard.press('Enter'); await pg.waitForTimeout(700);
        const enLista = await pg.evaluate(() => SHCUR && SHCUR.k);
        await pg.keyboard.press('Escape'); await pg.waitForTimeout(700);
        const f = await pg.evaluate(() => { const a = document.activeElement; return { k: SHCUR && SHCUR.k, l: a && a.dataset ? a.dataset.l || null : null, id: a && a.id }; });
        ok('Escape: el foco vuelve a la fila', enLista === 'bgl:' + l && f.k === 'tpbg' && f.l === l, `${et} ${l} ${enLista} ${JSON.stringify(f)}`);
      }
      ok('consola sin errores (teclado)', err.length === 0, `${et} ${err.join(' | ')}`);
      await ctx.close(); }
    // ---- 2 · control: sin «Otros», la fila de siempre
    { const { ctx, pg, err } = await nueva(W, tema);
      await prep(pg, lang, tema, { gastos: [['casa', 90000]] }); await pg.waitForTimeout(300); await abrir(pg); const r = await leer(pg);
      ok('control sin «Otros»: «Lo que anotaste»', r.filas.length === 1 && r.filas[0].nombre === T.all && r.filas[0].amt === r.sMoney, `${et} ${JSON.stringify(r.filas.map(x => [x.nombre, x.amt]))}`);
      ok('consola sin errores (control)', err.length === 0, `${et} ${err.join(' | ')}`);
      await ctx.close(); }
    // ---- 3 · control: con grupos, las filas de siempre
    { const { ctx, pg, err } = await nueva(W, tema);
      await prep(pg, lang, tema, { grupos: 1, gastos: [['casa', 90000], ['otros', 120000]] }); await pg.waitForTimeout(300); await abrir(pg); const r = await leer(pg);
      const nombres = r.filas.map(x => x.nombre);
      ok('control con grupos: sin las dos filas', r.B.ok && !r.filas.some(x => x.l === 'basico') && nombres.includes(T.all), `${et} ok=${r.B.ok} ${JSON.stringify(nombres)}`);
      ok('consola sin errores (grupos)', err.length === 0, `${et} ${err.join(' | ')}`);
      await ctx.close(); }
  }
  await br.close();
  const pasan = casos - fallas.length;
  for (const [k, [a, b]] of Object.entries(cuenta)) console.log(`${a === b ? 'ok  ' : 'FALLA'} ${k}: ${a} de ${b}`);
  fallas.slice(0, 30).forEach(f => console.log('  · ' + f));
  console.log(`otros178: ${pasan} de ${casos}`);
  process.exit(fallas.length ? 1 : 0);
})();
