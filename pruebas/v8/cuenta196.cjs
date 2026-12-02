// spec 6v8.61 (P196; Wil 24 nov 01:32:39Z, tarjeta cmsg_0133ZathTTJuAGqCPyYETvPGFVzbQFVDFGCcd7LWiReXRH, «La cuenta a la vista»): la hoja
// «Lo básico hasta tu día de pago» sin grupos. Mide, con ₡90,000 de casa y ₡120,000 de «Otros» sobre lo básico de ₡800,000:
//  arriba: «Te quedan» (o «Lo que te pasaste») encima del número, el número = pfSigned(X) a 40 px sin cortar, «{n} días · hasta el {payday}»
//  con n y payday iguales a la cajita «Hasta tu día de pago» de Tu plata, la barra llena con X ÷ M (vacía si te pasaste);
//  abajo: «Lo básico {M}» sin toque ni «›» a la vista, «Lo gastado −{Sg}» que abre la lista de lo básico, «Fuera de lo básico» y «Otros {O}»
//  sin línea chica, 44 px, dentro y sin cortar, la resta M − Sg = número a la vista; los casos «te pasaste», «sin Otros» (sin el bloque),
//  «nada anotado» (sin renglones) y Sg = 0 («Lo gastado ₡0» sin toque, voto A de Wil del 24 nov 02:28:19Z); con la capa apagada el número y Tu plata iguales;
//  «No alcanza» con gastos (caso 6, sin subir el salario: «No alcanza por» encima del número; el número = la franja de Tu plata = lo que falta,
//  ₡78,708 «corto» y ₡178,708 «corto-pasado», a 40/32/28 px sin cortar; «{n} días…» como la cajita; «Lo básico: {M}» debajo; barra X ÷ M; renglones
//  y montos; «Lo básico» sin toque; «Lo gastado» y «Otros» con toque, tocados por su nombre, abren su lista; mE a mO de Revisión 3 fallan);
//  controles con grupos (sin cambio); quitar el último gasto deja la hoja al día (6v8.60 punto 5) y Escape devuelve el foco (punto 6), los dos
//  también con el mes que no alcanza; «se ve» pide caja, letra y opacidad mayores que 0, dentro de la hoja, y que el toque en su centro caiga en
//  él (mT a mY de la cuarta vuelta de Revisión 3); el rótulo a 17 px y «Lo básico: {M}» a 15 px; una cifra que no cabe a 40 px (caso 7) y otra que a 320 px solo cabe a 28 (caso 7b, Q3); «se ve al abrir» mide sin mover la hoja, el orden
//  de arriba abajo y el color (Q1 y Q2 de la quinta vuelta de Revisión 3: mD, mE2 y mC fallan).
//  440/390/320, día y noche, ES y EN; consola sin errores. MUTANTE=1 (window.__v8Cuenta196 = false) y MUTANTE=2 («Lo básico» con toque y «›»)
//  tienen que fallar. Uso: CHROME=… NODE_PATH=$(npm root -g) node v8/cuenta196.cjs · APP= la ruta de otro index.html (la copia de un mutante,
//  con la carpeta app/ entera al lado; sin APP, ../../app/index.html)
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
const APP = process.env.APP || path.resolve(__dirname, '../../app/index.html');
const CHROME = process.env.CHROME;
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
    if (process.env.MUTANTE === '1') await pg.addInitScript(() => { window.__v8Cuenta196 = false; });
    // MUTANTE=2 (Revisión 24 nov, punto 5): cada fila sin toque nace como botón con toque y «›», antes de que la prueba la lea
    if (process.env.MUTANTE === '2') await pg.addInitScript(() => { new MutationObserver(() => { document.querySelectorAll('#sheetBody .p196-fija').forEach(d => {
      const b = document.createElement('button'); b.className = d.className.replace('p196-fija', ''); b.innerHTML = d.innerHTML; b.setAttribute('data-action', 'bg-list'); b.setAttribute('data-l', 'basico'); d.replaceWith(b); }); })
      .observe(document, { childList: true, subtree: true }); });
    await pg.clock.setFixedTime(new Date('2026-11-19T10:00:00-06:00'));
    await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof loadDemo === 'function' && typeof bgState === 'function');
    return { ctx, pg, err };
  };
  const prep = (pg, lang, tema, como) => pg.evaluate(([l, th, como, G]) => {
    loadDemo('base'); S.onboarded = true; S.toured = true; S.lang = l; S.theme = th; S.swHint = true;
    S.tips = { today: 1, debts: 1, savings: 1, money: 1, progress: 1, pro: 1 }; S.proTour = 2;
    if (como.grupos) proS().grp = eval('(' + G + ')')();
    proS().g.push(...como.gastos.map((x, i) => ({ id: 'sp' + i, d: localISO(), a: x[1], k: x[0], src: 'mano' })));
    // 6v8.83 (Wil 25 nov 14:50:03Z, «El número grande es lo que falta»): en un mes que no alcanza la hoja dice «No alcanza por».
    // Esta prueba mide la hoja de 6v8.61, que es la de un mes que alcanza (6v8.83 punto 6): el salario sube lo justo para que
    // leftNow() quede en ₡100,000 o más (Revisión 2, 29 nov, 2.1). Con los datos de ejemplo solos leftNow() da +₡41,292; con los ₡120,000 de
    // «Otros» de estos casos da −₡78,708 y no alcanza (corregido por Revisión 3, 1 dic)
    if (!como.noSube) { const f = leftNow(); if (f < 100000) S.salary = (S.salary || 0) + Math.ceil(100000 - f); }   // 6: «No alcanza» sin subir
    save(true); if (typeof applyTheme === 'function') applyTheme(); tab = 'savings'; render(); window.scrollTo(0, 0);
  }, [lang, tema, como, GRUPOS.toString()]);
  const abrir = async pg => { if (await pg.evaluate(() => typeof sheetOpen === 'function' && sheetOpen())) { await pg.evaluate(() => closeSheet(true)); await pg.waitForTimeout(400); }
    await pg.click('#view [data-action="ess"]'); await pg.waitForTimeout(800); };

  const T = l => ({ rot: l === 'es' ? 'Te quedan' : 'You have left', over: l === 'es' ? 'Lo que te pasaste' : 'What you went over', bas: l === 'es' ? 'Lo básico' : 'Essentials',
    gas: l === 'es' ? 'Lo gastado' : 'Spent', fuera: l === 'es' ? 'Fuera de lo básico' : 'Outside the basics', otros: l === 'es' ? 'Otros' : 'Other',
    dias: (n, d) => l === 'es' ? `${n} días · hasta el ${d}` : `${n} days · until the ${d}th` });
  const leer = pg => pg.evaluate(() => {
    const b = document.getElementById('sheetBody'), sh = document.getElementById('sheet').getBoundingClientRect(), B = bgState(), w = b.querySelector('.tp-num');
    const big = w && w.querySelector('.big'), rot = w && w.querySelector('.p196-rot'), pm = w && w.querySelector('p.money'), bar = w && w.querySelector('.bar'), bi = bar && bar.querySelector('i');
    const bloques = [...b.querySelectorAll('.tp-rows')].map(g => ({ eye: (g.querySelector(':scope > .eyebrow') || {}).textContent || null,
      filas: [...g.querySelectorAll(':scope > .row-btn')].map(e => { const r = e.getBoundingClientRect(), n = e.querySelector('.name'), ch = e.querySelector('.chev');
        return { nombre: n.textContent.trim(), small: !!n.querySelector('small'), amt: (e.querySelector('.amt') || {}).textContent, l: e.dataset.l || null, dis: e.tagName !== 'BUTTON' && !e.hasAttribute('tabindex') && !e.hasAttribute('role') && !e.disabled, act: e.getAttribute('data-action'),
          chev: ch ? getComputedStyle(ch).visibility : 'no', h: r.height, x0: r.left, x1: r.right, cortado: n.scrollWidth > n.clientWidth + 1 }; }) }));
    // tercera vuelta de Revisión 3 (K240, 1 dic): lo que se ve (mQ, mR) y el tamaño más grande que cabe (mP)
    // cuarta vuelta de Revisión 3 (K240, 1 dic, mT a mY): además ancho y alto mayores que 0, letra mayor que 0, opacidad mayor que 0 en él y
    // en todos sus padres, la caja dentro de la hoja a lo ancho, y que el toque en su centro caiga en él (lo recortado o tapado no cuenta)
    const ve = e => { if (!e || !e.getClientRects().length || getComputedStyle(e).visibility === 'hidden' || e.closest('[hidden]')) return false;
      if (!(parseFloat(getComputedStyle(e).fontSize) > 0)) return false;
      for (let a = e; a && a.nodeType === 1; a = a.parentElement) if (!(parseFloat(getComputedStyle(a).opacity) > 0)) return false;
      e.scrollIntoView({ block: 'center' }); const r = e.getBoundingClientRect(); if (!(r.width > 0 && r.height > 0)) return false;
      const H = document.getElementById('sheet').getBoundingClientRect(); if (r.left < H.left - 0.5 || r.right > H.right + 0.5) return false;
      const x = Math.min(Math.max(r.left + r.width / 2, 0), innerWidth - 1), y = Math.min(Math.max(r.top + r.height / 2, 0), innerHeight - 1), h = document.elementFromPoint(x, y);
      return !!h && (h === e || e.contains(h)); };
    // quinta vuelta de Revisión 3 (K240, 1 dic, Q1 y Q2): «arriba se ve» al abrir la hoja, sin moverla (mD), en su orden de arriba abajo
    // como se dibuja (mE2) y con color que no es transparente ni el del fondo (mC). Se mide antes de ve(), que mueve la hoja
    const fondo = e => { for (let a = e; a && a.nodeType === 1; a = a.parentElement) { const c = getComputedStyle(a).backgroundColor, m = c.match(/[\d.]+/g); if (m && (m.length < 4 || +m[3] > 0.5)) return c; } return getComputedStyle(document.body).backgroundColor; };
    const va = e => { if (!e || !e.getClientRects().length || getComputedStyle(e).visibility === 'hidden' || e.closest('[hidden]')) return false;
      if (!(parseFloat(getComputedStyle(e).fontSize) > 0)) return false;
      for (let a = e; a && a.nodeType === 1; a = a.parentElement) if (!(parseFloat(getComputedStyle(a).opacity) > 0)) return false;
      const r = e.getBoundingClientRect(); if (!(r.width > 0 && r.height > 0)) return false;
      const H = document.getElementById('sheet').getBoundingClientRect();
      if (r.left < H.left - 0.5 || r.right > H.right + 0.5 || r.top < Math.max(0, H.top) - 0.5 || r.bottom > Math.min(innerHeight, H.bottom) + 0.5) return false;
      const c = getComputedStyle(e).color, m = c.match(/[\d.]+/g); if (!m || (m.length >= 4 && !(+m[3] > 0.5)) || c === fondo(e)) return false;
      const h = document.elementFromPoint(r.left + r.width / 2, r.top + r.height / 2); return !!h && (h === e || e.contains(h)); };
    const bx = e => e ? e.getBoundingClientRect() : null, RR = bx(rot), RB = bx(big), RP = bx(pm);
    const alAbrir = { rot: va(rot), big: va(big), pm: va(pm), orden: !!(RR && RB && RP && RR.bottom <= RB.top + 1 && RB.bottom <= RP.top + 1) };
    let fsMax = null; if (big) for (const px of [40, 32, 28]) { const c = big.cloneNode(true); c.style.setProperty('font-size', px + 'px', 'important'); c.style.setProperty('line-height', (px + 4) + 'px', 'important');
      big.after(c); const cabe = c.scrollWidth <= c.clientWidth + 0.5; c.remove(); if (cabe) { fsMax = px + 'px'; break; } }
    const bas = w && w.querySelector('.p196-bas'); if (bas) alAbrir.bas = va(bas);
    const md = document.querySelector('#view #mnDays'), mdt = md ? [...md.querySelectorAll('*')].filter(e => !e.children.length).map(e => e.textContent.trim()).filter(Boolean) : [];
    return { k: SHCUR && SHCUR.k, alAbrir, alcanza: leftNow() >= 0, B: { ok: B.ok, M: B.M, X: B.X, Sg: B.Sg, O: B.O }, rot: rot ? rot.textContent : null, rotAntes: !!(rot && big && (rot.compareDocumentPosition(big) & 4)),
      big: big ? big.textContent : null, fs: big ? getComputedStyle(big).fontSize : null, fsMax, ve: { rot: ve(rot), big: ve(big), pm: ve(pm), bas: bas ? ve(bas) : null }, fsRot: rot ? getComputedStyle(rot).fontSize : null, fsBas: bas ? getComputedStyle(bas).fontSize : null, bigCabe: big ? big.scrollWidth <= big.clientWidth + 0.5 : null,
      pm: pm ? pm.textContent : null, barPct: bar && bi ? bi.getBoundingClientRect().width / bar.getBoundingClientRect().width * 100 : null,
      esp: { big: pfSigned(B.X), pct: B.M > 0 ? Math.max(0, Math.min(100, B.X / B.M * 100)) : 0, M: money(B.M), Sg: '−' + money(B.Sg), O: money(B.O), cero: money(0) },
      mnDays: mdt, bloques, shL: sh.left, shR: sh.right, smalls: b.querySelectorAll('.tp-rows small').length };
  });
  // K240 Q4 (sexta vuelta de Revisión 3, 1 dic, revision/2026-12-01-k240/INFORME.md): «se pinta». Al abrir la hoja, sin moverla, se toma la caja
  // del texto (un Range sobre su contenido, no la del <p> de 342 px, donde el toque al centro cae en espacio vacío) con y sin visibility:hidden en
  // el elemento. Los píxeles que cambian más de 48 en algún canal tienen que ser 60 o más y el 5 % o más de la caja; la caja, de 12 px de alto o
  // más, dentro de la hoja y de la pantalla. Lo transparente, con filtro, recortado, del color del fondo, tapado, con letra de 1 px o corrido fuera
  // no se pinta (mFil, mTF, mClip, mInk, mTap, mM1, mOp y mInd del revisor de la sexta vuelta fallan)
  const pinta = async pg => {
    const out = {};
    for (const [k, sel] of [['rot', '.tp-num .p196-rot'], ['big', '.tp-num .big'], ['pm', '.tp-num p.money'], ['bas', '.tp-num .p196-bas']]) {
      const c = await pg.evaluate(s => { const e = document.querySelector('#sheetBody ' + s); if (!e) return null;
        const rg = document.createRange(); rg.selectNodeContents(e); const r = rg.getBoundingClientRect(), H = document.getElementById('sheet').getBoundingClientRect();
        const dentro = r.width > 0 && r.height > 0 && r.left >= H.left - 0.5 && r.right <= H.right + 0.5 && r.top >= Math.max(0, H.top) - 0.5 && r.bottom <= Math.min(innerHeight, H.bottom) + 0.5;
        return { x: r.left + scrollX, y: r.top + scrollY, w: r.width, h: r.height, dentro }; }, sel);
      if (!c) { out[k] = null; continue; }
      if (!c.dentro || c.h < 12) { out[k] = { ok: false, n: 0, w: Math.round(c.w), h: Math.round(c.h), dentro: c.dentro }; continue; }
      const clip = { x: Math.floor(c.x), y: Math.floor(c.y), width: Math.ceil(c.x + c.w) - Math.floor(c.x), height: Math.ceil(c.y + c.h) - Math.floor(c.y) };
      const a = await pg.screenshot({ clip });
      await pg.evaluate(s => document.querySelector('#sheetBody ' + s).style.setProperty('visibility', 'hidden', 'important'), sel);
      const b = await pg.screenshot({ clip });
      await pg.evaluate(s => document.querySelector('#sheetBody ' + s).style.removeProperty('visibility'), sel);
      const n = await pg.evaluate(async ([A, B]) => { const im = s => new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = no; i.src = 'data:image/png;base64,' + s; });
        const [ia, ib] = await Promise.all([im(A), im(B)]), cv = document.createElement('canvas'); cv.width = ia.width; cv.height = ia.height; const x = cv.getContext('2d');
        x.drawImage(ia, 0, 0); const da = x.getImageData(0, 0, cv.width, cv.height).data; x.clearRect(0, 0, cv.width, cv.height); x.drawImage(ib, 0, 0); const db = x.getImageData(0, 0, cv.width, cv.height).data;
        let n = 0; for (let i = 0; i < da.length; i += 4) if (Math.max(Math.abs(da[i] - db[i]), Math.abs(da[i + 1] - db[i + 1]), Math.abs(da[i + 2] - db[i + 2])) > 48) n++; return n; }, [a.toString('base64'), b.toString('base64')]);
      out[k] = { ok: n >= 60 && n >= 0.05 * c.w * c.h, n, w: Math.round(c.w), h: Math.round(c.h) };
    }
    return out;
  };
  const pin = p => Object.entries(p).filter(([, v]) => v).map(([k, v]) => `${k}:${v.n}/${v.w}x${v.h}${v.ok ? '' : '✗'}`).join(' ');
  const lista = async (pg, l) => {
    const b = await pg.$(`#sheetBody .tp-rows .row-btn[data-l="${l}"]`); if (!b) return { k: null, h3: null, filas: [] };
    await b.click(); await pg.waitForTimeout(700);
    return pg.evaluate(() => ({ k: SHCUR && SHCUR.k, h3: (document.querySelector('#sheetBody h3') || {}).textContent,
      filas: [...document.querySelectorAll('#bgList .row-btn .amt')].map(e => e.textContent) }));
  };
  // la fila por su nombre (no la primera con ese data-l: con «Lo básico» tocable las dos dirían basico; hallazgo de la segunda vuelta de K240)
  const listaDe = async (pg, nombre) => {
    const h = await pg.evaluateHandle(n => [...document.querySelectorAll('#sheetBody .tp-rows .row-btn')].find(x => x.querySelector('.name').textContent.trim() === n) || null, nombre);
    const el = h.asElement(); if (!el) return { k: null, h3: null, filas: [] };
    await el.click(); await pg.waitForTimeout(700);
    return pg.evaluate(() => ({ k: SHCUR && SHCUR.k, h3: (document.querySelector('#sheetBody h3') || {}).textContent,
      filas: [...document.querySelectorAll('#bgList .row-btn .amt')].map(e => e.textContent) }));
  };
  // toque de verdad al centro de una fila
  const tocarFija = async (pg, nombre) => {
    const h = await pg.evaluateHandle(n => [...document.querySelectorAll('#sheetBody .tp-rows .row-btn')].find(x => x.querySelector('.name').textContent.trim() === n) || null, nombre);
    const el = h.asElement(); if (!el) return { llega: false, k: null };
    const r = await el.boundingBox(), cx = r.x + r.width / 2, cy = r.y + r.height / 2;
    const llega = await pg.evaluate(([x, y, n]) => { const e = document.elementFromPoint(x, y), b = e && e.closest('.row-btn'); return !!b && b.querySelector('.name').textContent.trim() === n; }, [cx, cy, nombre]);
    await pg.mouse.click(cx, cy); await pg.waitForTimeout(600);
    const s = await pg.evaluate(() => ({ k: SHCUR && SHCUR.k, abierta: document.getElementById('sheet').classList.contains('open') }));
    return { llega, ...s };
  };
  const fila44 = (r, f) => f.h >= 44 && f.x0 >= r.shL - 0.5 && f.x1 <= r.shR + 0.5 && !f.cortado;

  for (const lang of ['es', 'en']) for (const W of [440, 390, 320]) for (const tema of ['light', 'dark']) {
    const et = `${lang}_${W}_${tema}`, X = T(lang);
    // ---- 1 · con «Otros» y sin grupos
    { const { ctx, pg, err } = await nueva(W, tema);
      await prep(pg, lang, tema, { gastos: [['casa', 90000], ['otros', 120000]] }); await pg.waitForTimeout(300);
      const vOn = await pg.evaluate(() => document.getElementById('view').innerText);
      await abrir(pg); const p = await pinta(pg), r = await leer(pg);
      ok('control: el mes alcanza (6v8.83 punto 6)', r.alcanza === true, `${et}: leftNow ≤ 0`);
      ok('hoja tpbg sin grupos y cifras del escenario', r.k === 'tpbg' && !r.B.ok && r.B.M === 800000 && r.B.Sg === 90000 && r.B.O === 120000 && r.B.X === 710000, `${et} ${r.k} ${JSON.stringify(r.B)}`);
      ok('arriba: «Te quedan» encima del número', r.rot === X.rot && r.rotAntes, `${et} ${r.rot} ${r.rotAntes}`);
      ok('arriba: el número = pfSigned(X), 40 px, sin cortar', r.big === r.esp.big && r.fs === '40px' && r.bigCabe, `${et} ${r.big}/${r.esp.big} ${r.fs} ${r.bigCabe}`);
      const dias = r.mnDays[1] && r.mnDays[1].match(/\d+/), hasta = r.mnDays[2] && r.mnDays[2].match(/\d+/);
      ok('arriba: «Te quedan», el número y los días se ven (tercera vuelta de Revisión 3)', r.ve.rot && r.ve.big && r.ve.pm, `${et} ${JSON.stringify(r.ve)}`);
      ok('arriba: se ven al abrir la hoja, sin moverla, en su orden y con color (quinta vuelta de Revisión 3, Q1 y Q2: mD, mE2, mC)', r.alAbrir.rot && r.alAbrir.big && r.alAbrir.pm && r.alAbrir.orden, `${et} ${JSON.stringify(r.alAbrir)}`);
      ok('arriba: «Te quedan», el número y los días se pintan al abrir la hoja (K240 Q4, sexta vuelta de Revisión 3)', !!(p.rot && p.rot.ok && p.big && p.big.ok && p.pm && p.pm.ok), `${et} ${pin(p)}`);
      ok('arriba: el rótulo a 17 px (6v8.61 punto 1; mV de Revisión 3)', r.fsRot === '17px', `${et} ${r.fsRot}`);
      ok('arriba: los días como la cajita de Tu plata', !!dias && !!hasta && r.pm === X.dias(dias[0], hasta[0]), `${et} «${r.pm}» ${JSON.stringify(r.mnDays)}`);
      ok('arriba: la barra llena con lo que queda', r.barPct != null && Math.abs(r.barPct - r.esp.pct) <= 1, `${et} ${r.barPct} / ${r.esp.pct}`);
      const [g1, g2] = r.bloques, f1 = g1 ? g1.filas : [], f2 = g2 ? g2.filas : [];
      ok('renglones: «Lo básico» y «Lo gastado» en su orden', r.bloques.length === 2 && f1.length === 2 && f1[0].nombre === X.bas && f1[1].nombre === X.gas, `${et} ${JSON.stringify(r.bloques.map(g => g.filas.map(f => f.nombre)))}`);
      ok('renglones: montos M y −Sg', f1.length === 2 && f1[0].amt === r.esp.M && f1[1].amt === r.esp.Sg, `${et} ${f1.map(f => f.amt)}`);
      ok('la resta a la vista', f1.length === 2 && num(f1[0].amt) - num(f1[1].amt) === num(r.big), `${et} ${f1.map(f => f.amt)} ${r.big}`);
      ok('«Lo básico» sin toque ni «›» a la vista, y no es un botón (Revisión 24 nov, punto 4)', f1.length && f1[0].dis && !f1[0].act && f1[0].chev === 'hidden', `${et} ${JSON.stringify(f1[0])}`);
      ok('«Lo gastado» con toque y «›»', f1.length === 2 && !f1[1].dis && f1[1].act === 'bg-list' && f1[1].l === 'basico' && f1[1].chev === 'visible', `${et} ${JSON.stringify(f1[1])}`);
      ok('«Fuera de lo básico» y «Otros» aparte', g2 && g2.eye === X.fuera && f2.length === 1 && f2[0].nombre === X.otros && f2[0].amt === r.esp.O && f2[0].l === 'otros', `${et} ${JSON.stringify(g2)}`);
      ok('sin la línea chica', r.smalls === 0, `${et} ${r.smalls}`);
      ok('44 px, dentro, sin cortar', [...f1, ...f2].length === 3 && [...f1, ...f2].every(f => fila44(r, f)), `${et} ${JSON.stringify([...f1, ...f2].map(f => [f.h, f.x0, f.x1, f.cortado]))}`);
      const t1 = await tocarFija(pg, X.bas);
      ok('tocar «Lo básico» no hace nada', t1.llega && t1.k === 'tpbg' && t1.abierta, `${et} ${JSON.stringify(t1)}`);
      const l1 = await lista(pg, 'basico');
      ok('«Lo gastado» abre la lista de lo básico', l1.k === 'bgl:basico' && l1.h3 === X.bas && l1.filas.length === 1 && num(l1.filas[0]) === 90000, `${et} ${JSON.stringify(l1)}`);
      await abrir(pg); const l2 = await lista(pg, 'otros');
      ok('«Otros» abre su lista', l2.k === 'bgl:otros' && l2.h3 === X.otros && l2.filas.length === 1 && num(l2.filas[0]) === 120000, `${et} ${JSON.stringify(l2)}`);
      const all = await pg.evaluate(() => { closeSheet(true); shBgList('all'); return { k: SHCUR && SHCUR.k, n: document.querySelectorAll('#bgList .row-btn').length, pfk: PF_K.join() }; });
      ok('control: «all» y PF_K iguales', all.k === 'bgl:all' && all.n === 2 && all.pfk === 'casa,comida,pasajes,familia,gustos,otros', `${et} ${JSON.stringify(all)}`);
      await pg.evaluate(() => closeSheet(true)); await pg.waitForTimeout(400);
      await pg.evaluate(() => { window.__v8Cuenta196 = false; }); await abrir(pg); const off = await leer(pg); await pg.evaluate(() => closeSheet(true)); await pg.waitForTimeout(400);
      const vOff = await pg.evaluate(() => document.getElementById('view').innerText);
      ok('capa apagada: mismo número, sin «Te quedan» y Tu plata igual', off.big === r.big && off.rot === null && vOn === vOff, `${et} ${off.big}/${r.big} ${off.rot} ${vOn === vOff}`);
      ok('consola sin errores', err.length === 0, `${et} ${err.join(' | ')}`);
      await ctx.close(); }
    // ---- 2 · te pasaste, sin «Otros», nada anotado, solo «Otros» (Sg = 0)
    for (const [nom, gastos] of [['pasado', [['casa', 900000], ['otros', 120000]]], ['sin-otros', [['casa', 90000]]], ['nada', []], ['sg0', [['otros', 120000]]]]) {
      const { ctx, pg, err } = await nueva(W, tema);
      await prep(pg, lang, tema, { gastos }); await pg.waitForTimeout(300); await abrir(pg); const p = await pinta(pg), r = await leer(pg);
      const nombres = r.bloques.map(g => g.filas.map(f => f.nombre));
      ok('control: el mes alcanza (6v8.83 punto 6)', r.alcanza === true, `${et} ${nom}: leftNow ≤ 0`);
      ok(`${nom}: número, barra y días`, r.k === 'tpbg' && r.big === r.esp.big && r.fs === '40px' && r.bigCabe && Math.abs(r.barPct - r.esp.pct) <= 1 && /·/.test(r.pm || ''), `${et} ${r.big} ${r.fs} ${r.barPct}/${r.esp.pct} ${r.pm}`);
      ok(`${nom}: el rótulo, el número y los días se ven, rótulo a 17 px (cuarta vuelta de Revisión 3, mT)`, r.ve.rot && r.ve.big && r.ve.pm && r.fsRot === '17px', `${et} ${nom}: ${JSON.stringify(r.ve)} ${r.fsRot}`);
      ok(`${nom}: se ven al abrir la hoja, sin moverla, en su orden y con color (Q1 y Q2)`, r.alAbrir.rot && r.alAbrir.big && r.alAbrir.pm && r.alAbrir.orden, `${et} ${nom}: ${JSON.stringify(r.alAbrir)}`);
      ok(`${nom}: el rótulo, el número y los días se pintan al abrir la hoja (K240 Q4)`, !!(p.rot && p.rot.ok && p.big && p.big.ok && p.pm && p.pm.ok), `${et} ${nom}: ${pin(p)}`);
      if (nom === 'pasado') ok('pasado: «Lo que te pasaste» y barra vacía', r.rot === X.over && r.B.X < 0 && r.barPct < 0.5 && JSON.stringify(nombres) === JSON.stringify([[X.bas, X.gas], [X.otros]]), `${et} ${r.rot} ${r.barPct} ${JSON.stringify(nombres)}`);
      if (nom === 'sin-otros') ok('sin «Otros»: sin el bloque de afuera', r.rot === X.rot && JSON.stringify(nombres) === JSON.stringify([[X.bas, X.gas]]) && r.bloques[0].eye === null, `${et} ${JSON.stringify(r.bloques)}`);
      if (nom === 'nada') ok('nada anotado: sin renglones', r.rot === X.rot && r.bloques.length === 0, `${et} ${JSON.stringify(r.bloques)}`);
      if (nom === 'sg0') {
        const g = r.bloques[0] ? r.bloques[0].filas : [];
        ok('Sg 0: «Lo gastado ₡0» sin toque ni «›», y no es un botón', JSON.stringify(nombres) === JSON.stringify([[X.bas, X.gas], [X.otros]]) && g[1].amt === r.esp.cero && g[1].dis && !g[1].act && g[1].chev === 'hidden', `${et} ${JSON.stringify(g[1])}`);
        const tt = await tocarFija(pg, X.gas);
        ok('Sg 0: tocarla no cierra la hoja', tt.llega && tt.k === 'tpbg' && tt.abierta, `${et} ${JSON.stringify(tt)}`);
      }
      ok(`consola sin errores (${nom})`, err.length === 0, `${et} ${err.join(' | ')}`);
      await ctx.close(); }
    // ---- 3 · quitar el último gasto de «Otros» desde la lista (6v8.60 punto 5), sin y con grupos
    // cuarta vuelta de Revisión 3: también con el mes que no alcanza (sin subir el salario); al quitar «Otros» el mes vuelve a alcanzar
    for (const [grupos, noSube] of [[0, false], [1, false], [0, true]]) { const { ctx, pg, err } = await nueva(W, tema);
      await prep(pg, lang, tema, { grupos, noSube, gastos: [['casa', 90000], ['otros', 120000]] }); await pg.waitForTimeout(300); await abrir(pg);
      const antes = await pg.evaluate(() => leftNow() >= 0);
      const sel = grupos ? '#sheetBody .tp-rows [data-tp-src="#bgOther"]' : '#sheetBody .tp-rows .row-btn[data-l="otros"]';
      const b = await pg.$(sel); if (b) { await b.click(); await pg.waitForTimeout(700); }
      try { await pg.click('#bgList .row-btn', { timeout: 3000 }); await pg.waitForTimeout(700);
        await pg.click('#sheetBody [data-action="pf-rm"]', { timeout: 3000 }); await pg.waitForTimeout(300); await pg.click('#confirmYes', { timeout: 3000 }); await pg.waitForTimeout(1200); } catch (e) { /* sin la fila: los ok de abajo fallan */ }
      const v = await pg.evaluate(() => { const B = bgState(); return { k: SHCUR && SHCUR.k, O: B.O, Sg: B.Sg, eye: document.querySelectorAll('#sheetBody .p196-eye').length,
        alcanza: leftNow() >= 0, rot: (document.querySelector('#sheetBody .p196-rot') || {}).textContent || null,
        filas: [...document.querySelectorAll('#sheetBody .tp-rows > .row-btn:not(.tp-g):not(.tp-edit)')].map(e => [e.querySelector('.name').textContent.trim(), (e.querySelector('.amt') || {}).textContent]) }; });
      ok(noSube ? 'quitar el último con el mes que no alcanza: vuelve a la hoja al día y el mes alcanza' : 'quitar el último: vuelve a la hoja al día',
        !!b && v.k === 'tpbg' && v.O === 0 && v.Sg === 90000 && v.eye === 0 && !v.filas.some(f => /^(Otros|Other)/.test(f[0])) && antes === !noSube && (!noSube || (v.alcanza && v.rot === X.rot)), `${et} g${grupos} ${noSube} ${antes} ${JSON.stringify(v)}`);
      ok('consola sin errores (quitar)', err.length === 0, `${et} ${err.join(' | ')}`);
      await ctx.close(); }
    // ---- 4 · con el teclado, Escape desde la lista devuelve el foco a la fila que la abrió (6v8.60 punto 6)
    if (tema === 'light') for (const noSube of [false, true]) { const { ctx, pg, err } = await nueva(W, tema);
      await prep(pg, lang, tema, { noSube, gastos: [['casa', 90000], ['otros', 120000]] }); await pg.waitForTimeout(300); await abrir(pg);
      const al = await pg.evaluate(() => leftNow() >= 0); ok('Escape: control, el mes alcanza o no según el caso', al === !noSube, `${et} ${noSube} ${al}`);
      for (const l of ['basico', 'otros']) {
        const fb = await pg.$(`#sheetBody .tp-rows .row-btn[data-l="${l}"]`); if (!fb) { ok('Escape: el foco vuelve a la fila', false, `${et} ${l} sin la fila`); continue; }
        await fb.focus(); await pg.keyboard.press('Enter'); await pg.waitForTimeout(700);
        const enLista = await pg.evaluate(() => SHCUR && SHCUR.k);
        await pg.keyboard.press('Escape'); await pg.waitForTimeout(700);
        const f = await pg.evaluate(() => { const a = document.activeElement; return { k: SHCUR && SHCUR.k, l: a && a.dataset ? a.dataset.l || null : null }; });
        ok(noSube ? 'Escape con el mes que no alcanza: el foco vuelve a la fila' : 'Escape: el foco vuelve a la fila', enLista === 'bgl:' + l && f.k === 'tpbg' && f.l === l, `${et} ${l} ${enLista} ${JSON.stringify(f)}`);
      }
      ok('consola sin errores (teclado)', err.length === 0, `${et} ${err.join(' | ')}`);
      await ctx.close(); }
    // ---- 6 · «No alcanza» con gastos (6v8.83 puntos 2 a 5; Revisión 3, 1 dic 00:03Z y 02:20Z, P196): sin subir el salario el mes no alcanza
    // (leftNow() < 0 por los ₡120,000 de «Otros») y la hoja dice «No alcanza por» con la misma cifra de la franja de Tu plata (punto 2; mutante mI);
    // «Lo gastado» sigue abriendo la lista de lo básico (punto 5; mutante mJ); «Lo básico: {M}» va debajo de «{n} días…» (mutante mK); debajo «Lo básico: {M}» con M, no X; la barra con X ÷ M
    // (vacía si te pasaste); abajo los mismos renglones que cuando alcanza. Los mutantes mE, mF y mG de Revisión 3 lo hacen fallar.
    for (const [nom, gastos] of [['corto', [['casa', 90000], ['otros', 120000]]], ['corto-pasado', [['casa', 900000], ['otros', 120000]]]]) {
      const { ctx, pg, err } = await nueva(W, tema);
      await prep(pg, lang, tema, { gastos, noSube: true }); await pg.waitForTimeout(300); await abrir(pg); const p = await pinta(pg), r = await leer(pg);
      const bas = await pg.evaluate(() => (document.querySelector('#sheetBody .p196-bas') || {}).textContent || null);
      const fr = await pg.evaluate(() => { const f = document.querySelector('#view #moneyCard .big'), l = document.querySelector('#sheetBody .p196-bas');
        return { franja: f ? f.textContent : null, falta: money(-leftNow()), basDespues: !!(l && l.previousElementSibling && l.previousElementSibling.matches('p.money')) }; });
      const ROT = lang === 'es' ? 'No alcanza por' : 'Short by', BAS = (lang === 'es' ? 'Lo básico: ' : 'Basics: ') + r.esp.M;
      const [g1, g2] = r.bloques, f1 = g1 ? g1.filas : [], f2 = g2 ? g2.filas : [];
      ok('no alcanza: control, el mes no alcanza', r.alcanza === false && r.k === 'tpbg' && !r.B.ok && r.B.Sg > 0, `${et} ${nom}: ${r.alcanza} ${r.k} ${JSON.stringify(r.B)}`);
      ok('no alcanza: «No alcanza por» encima del número', r.rot === ROT && r.rotAntes, `${et} ${nom}: ${r.rot}`);
      ok('no alcanza: «Lo básico: {M}» con M', bas === BAS, `${et} ${nom}: «${bas}» / «${BAS}»`);
      ok('no alcanza: el número grande = la franja de Tu plata = lo que falta', r.big === fr.franja && r.big === fr.falta, `${et} ${nom}: hoja «${r.big}» franja «${fr.franja}» falta «${fr.falta}»`);
      ok('no alcanza: «Lo básico: {M}» debajo de «{n} días…»', fr.basDespues, `${et} ${nom}`);
      ok('no alcanza: la barra con X ÷ M (vacía si te pasaste)', r.barPct != null && Math.abs(r.barPct - r.esp.pct) <= 1 && (nom === 'corto' ? r.esp.pct > 50 : r.esp.pct === 0), `${et} ${nom}: ${r.barPct} / ${r.esp.pct}`);
      ok('no alcanza: renglones «Lo básico» M y «Lo gastado» −Sg', f1.length === 2 && f1[0].nombre === X.bas && f1[1].nombre === X.gas && f1[0].amt === r.esp.M && f1[1].amt === r.esp.Sg, `${et} ${nom}: ${JSON.stringify(r.bloques)}`);
      ok('no alcanza: «Fuera de lo básico» y «Otros» aparte', !!g2 && g2.eye === X.fuera && f2.length === 1 && f2[0].nombre === X.otros && f2[0].amt === r.esp.O, `${et} ${nom}: ${JSON.stringify(g2)}`);
      ok('no alcanza: 44 px, dentro, sin cortar', [...f1, ...f2].length === 3 && [...f1, ...f2].every(f => fila44(r, f)), `${et} ${nom}`);
      // segunda vuelta de Revisión 3 (K240, 1 dic): mL, mM, mN y mO pasaban; las cifras fijas de cada estado; «Lo gastado» se toca por su nombre
      const dias6 = r.mnDays[1] && r.mnDays[1].match(/\d+/), hasta6 = r.mnDays[2] && r.mnDays[2].match(/\d+/);
      ok('no alcanza: el número con su cifra fija (₡78,708 / ₡178,708)', num(r.big) === (nom === 'corto' ? 78708 : 178708), `${et} ${nom}: ${r.big}`);
      ok('no alcanza: «{n} días…» como la cajita de Tu plata (mM)', !!dias6 && !!hasta6 && r.pm === X.dias(dias6[0], hasta6[0]), `${et} ${nom}: «${r.pm}» ${JSON.stringify(r.mnDays)}`);
      ok('no alcanza: el número a 40, 32 o 28 px y sin cortar (6v8.61 punto 2; mN)', ['40px', '32px', '28px'].includes(r.fs) && r.bigCabe === true, `${et} ${nom}: ${r.fs} ${r.bigCabe}`);
      ok('no alcanza: el número al tamaño más grande que cabe, 40 px si cabe (6v8.61 punto 2; mP de Revisión 3)', !!r.fsMax && r.fs === r.fsMax, `${et} ${nom}: ${r.fs}, cabe ${r.fsMax}`);
      ok('no alcanza: «No alcanza por», el número, «{n} días…» y «Lo básico: {M}» se ven (6v8.83 puntos 2 y 3; mQ y mR de Revisión 3)', r.ve.rot && r.ve.big && r.ve.pm && r.ve.bas === true, `${et} ${nom}: ${JSON.stringify(r.ve)}`);
      ok('no alcanza: se ven al abrir la hoja, sin moverla, en su orden y con color (Q1 y Q2)', r.alAbrir.rot && r.alAbrir.big && r.alAbrir.pm && r.alAbrir.bas === true && r.alAbrir.orden, `${et} ${nom}: ${JSON.stringify(r.alAbrir)}`);
      ok('no alcanza: «No alcanza por», el número, «{n} días…» y «Lo básico: {M}» se pintan al abrir la hoja (K240 Q4)', !!(p.rot && p.rot.ok && p.big && p.big.ok && p.pm && p.pm.ok && p.bas && p.bas.ok), `${et} ${nom}: ${pin(p)}`);
      ok('no alcanza: el rótulo a 17 px y «Lo básico: {M}» a 15 px (6v8.61 punto 1, 6v8.83 punto 3; mV de Revisión 3)', r.fsRot === '17px' && r.fsBas === '15px', `${et} ${nom}: ${r.fsRot} ${r.fsBas}`);
      ok('no alcanza: «Lo básico» sin toque ni «›», y no es un botón (6v8.61 punto 5; mO)', f1.length === 2 && f1[0].dis && !f1[0].act && f1[0].chev === 'hidden', `${et} ${nom}: ${JSON.stringify(f1[0])}`);
      ok('no alcanza: «Lo gastado» con toque y «›»', f1.length === 2 && !f1[1].dis && f1[1].act === 'bg-list' && f1[1].l === 'basico' && f1[1].chev === 'visible', `${et} ${nom}: ${JSON.stringify(f1[1])}`);
      ok('no alcanza: «Otros» con toque y «›» (mL)', f2.length === 1 && !f2[0].dis && f2[0].act === 'bg-list' && f2[0].l === 'otros' && f2[0].chev === 'visible', `${et} ${nom}: ${JSON.stringify(f2[0])}`);
      const t6 = await tocarFija(pg, X.bas);
      ok('no alcanza: tocar «Lo básico» no hace nada (mO)', t6.llega && t6.k === 'tpbg' && t6.abierta, `${et} ${nom}: ${JSON.stringify(t6)}`);
      const l6 = await listaDe(pg, X.gas), g6 = gastos.find(x => x[0] === 'casa')[1];
      ok('no alcanza: «Lo gastado» abre la lista de lo básico', l6.k === 'bgl:basico' && l6.h3 === X.bas && l6.filas.length === 1 && num(l6.filas[0]) === g6, `${et} ${nom}: ${JSON.stringify(l6)}`);
      await abrir(pg); const o6 = await listaDe(pg, X.otros);
      ok('no alcanza: «Otros» abre su lista (mL)', o6.k === 'bgl:otros' && o6.h3 === X.otros && o6.filas.length === 1 && num(o6.filas[0]) === 120000, `${et} ${nom}: ${JSON.stringify(o6)}`);
      ok(`consola sin errores (no alcanza ${nom})`, err.length === 0, `${et} ${err.join(' | ')}`);
      await ctx.close(); }
    // ---- 7 · cuarta vuelta de Revisión 3 (punto 3): una cifra que no cabe a 40 px (₡40,000,000,000 de «Otros», sin subir el salario; ₡399,958,708 todavía cabe a 40 a 320 px).
    // El número tiene que quedar al tamaño más grande que cabe y sin cortar; a 320 px 40 no cabe, así que un mutante que quite el paso a 32 y 28 falla
    { const { ctx, pg, err } = await nueva(W, tema);
      await prep(pg, lang, tema, { noSube: true, gastos: [['casa', 90000], ['otros', 40000000000]] }); await pg.waitForTimeout(300); await abrir(pg); const r = await leer(pg);
      ok('cifra grande: control, el mes no alcanza', r.alcanza === false && r.k === 'tpbg', `${et}: ${r.alcanza} ${r.k}`);
      ok('cifra grande: el número al tamaño más grande que cabe y sin cortar (6v8.61 punto 2)', !!r.fsMax && r.fs === r.fsMax && r.bigCabe === true && r.ve.big, `${et}: ${r.big} ${r.fs}, cabe ${r.fsMax}, ${r.bigCabe}`);
      if (W === 320) ok('cifra grande: a 320 px no cabe a 40 (el estado sirve)', r.fsMax === '32px' || r.fsMax === '28px', `${et}: ${r.big} cabe ${r.fsMax}`);
      ok('consola sin errores (cifra grande)', err.length === 0, `${et} ${err.join(' | ')}`);
      await ctx.close(); }
    // ---- 7b · quinta vuelta de Revisión 3 (Q3): ₡400,000,000,000 de «Otros» (₡399,999,958,708). Medido el 1 dic: a 320 px no cabe a 32 y
    // cabe a 28 (a 390, a 32; a 440, a 40). Así se usa el paso a 28 y un mutante que lo quite falla
    { const { ctx, pg, err } = await nueva(W, tema);
      await prep(pg, lang, tema, { noSube: true, gastos: [['casa', 90000], ['otros', 400000000000]] }); await pg.waitForTimeout(300); await abrir(pg); const r = await leer(pg);
      ok('cifra muy grande: el número al tamaño más grande que cabe y sin cortar (6v8.61 punto 2)', !!r.fsMax && r.fs === r.fsMax && r.bigCabe === true && r.ve.big && r.alAbrir.big, `${et}: ${r.big} ${r.fs}, cabe ${r.fsMax}, ${r.bigCabe}`);
      if (W === 320) ok('cifra muy grande: a 320 px solo cabe a 28 (el estado sirve)', r.fsMax === '28px', `${et}: ${r.big} cabe ${r.fsMax}`);
      ok('consola sin errores (cifra muy grande)', err.length === 0, `${et} ${err.join(' | ')}`);
      await ctx.close(); }
    // ---- 5 · control: con grupos, la hoja como con la capa apagada
    { const { ctx, pg, err } = await nueva(W, tema);
      await prep(pg, lang, tema, { grupos: 1, gastos: [['casa', 90000], ['otros', 120000]] }); await pg.waitForTimeout(300); await abrir(pg);
      const on = await pg.evaluate(() => ({ ok: bgState().ok, p: document.querySelectorAll('#sheetBody .p196, #sheetBody .p196-rot, #sheetBody .p196-eye').length, txt: document.getElementById('sheetBody').innerText }));
      await pg.evaluate(() => { closeSheet(true); window.__v8Cuenta196 = false; }); await pg.waitForTimeout(400); await abrir(pg);
      const off = await pg.evaluate(() => document.getElementById('sheetBody').innerText);
      ok('control con grupos: sin cambio', on.ok && on.p === 0 && on.txt === off, `${et} ok=${on.ok} p=${on.p} ${on.txt === off}`);
      ok('consola sin errores (grupos)', err.length === 0, `${et} ${err.join(' | ')}`);
      await ctx.close(); }
  }
  await br.close();
  const pasan = casos - fallas.length;
  for (const [k, [a, b]] of Object.entries(cuenta)) console.log(`${a === b ? 'ok  ' : 'FALLA'} ${k}: ${a} de ${b}`);
  fallas.slice(0, 30).forEach(f => console.log('  · ' + f));
  console.log(`cuenta196: ${pasan} de ${casos}`);
  process.exit(fallas.length ? 1 : 0);
})();
