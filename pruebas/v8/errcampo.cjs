// spec 6v8.66 (P199; Wil 24 nov 04:14Z, «Sí, así» en la tarjeta de Diseño, hallazgo 2 parte A): el error debajo de su campo.
// Llega por los toques de la persona: Deudas › «Rehacer mi plan» (o la tarjeta «Armá tu plan» de Hoy sin deudas), «Siguiente», «Agregar»;
// «Anotar» de la barra › «Anotar un pago extra». Mide, en cada caso, con la capa 92 prendida:
//   el texto del aviso es el mismo que con la capa apagada (window.__v8ErrCampo = false en otra página, mismos toques);
//   un aviso de campo empieza a 8 ± 2 px debajo del campo o de su fila de dos (.two) y el campo lleva el borde del color del aviso;
//   un aviso sin campo («Anotá al menos una deuda.») queda en su lugar de antes, sin borde rojo en ningún campo;
//   al escribir en el campo el aviso se borra, el borde se quita y #wErr vuelve a su lugar de antes;
//   tocar el tema con el aviso abierto lo deja debajo de su campo, con el mismo texto y el borde;
//   paso 2 (num_big en wBudget) igual; «Anotar un pago extra»: pasarse de todas las deudas (#xPrev.warn) va debajo de «Monto»;
//   pasarse de una sola (#xPrev.hint) se queda antes de #xRestW, como antes; sin desborde a lo ancho; consola sin errores.
// 440 y 320, día y noche, ES y EN. MUTANTE=1 (la capa apagada también en la página «prendida») tiene que fallar.
// Uso: CHROME=… NODE_PATH=$(npm root -g) node v8/errcampo.cjs   (SOLO=sin-datos,extra-de-mas corre algunos casos)
const { chromium } = require('playwright');
const path = require('path');
const APP = process.env.APP || path.resolve(__dirname, '../../app/index.html');
const SOLO = process.env.SOLO ? process.env.SOLO.split(',') : null;
const fallas = []; const cuenta = {}; let casos = 0;
const ok = (regla, c, m) => { casos++; cuenta[regla] = cuenta[regla] || [0, 0]; cuenta[regla][1]++; if (c) cuenta[regla][0]++; else fallas.push(regla + ' · ' + m); };
const espera = ms => new Promise(r => setTimeout(r, ms));

// lo que se mide de un aviso (sel) y su campo (campo)
const MEDIR = ([sel, campo]) => {
  const e = document.querySelector(sel), i = campo && document.getElementById(campo);
  const fila = i && (i.closest('.two') || i.closest('.mn-amt') || i);
  const r = x => { if (!x) return null; const q = x.getBoundingClientRect(); return { t: q.top, b: q.bottom, h: q.height }; };
  const prev = e && e.previousElementSibling, next = e && e.nextElementSibling;
  const lugar = e ? [e.parentElement && (e.parentElement.id || e.parentElement.className), prev && (prev.id || prev.className || prev.tagName), next && (next.id || next.className || next.tagName)].join(' | ') : '';
  return { hay: !!e, texto: e ? e.textContent : '', visible: !!e && e.getClientRects().length > 0, err: r(e), fila: r(fila), lugar,
    color: e && getComputedStyle(e).color, borde: i && getComputedStyle(i).borderTopColor, rojos: [...document.querySelectorAll('.p199-err')].map(x => x.id),
    sw: document.documentElement.scrollWidth, vw: innerWidth };
};

async function abrir(br, { lang, W, tema, off, sinDeudas }) {
  const ctx = await br.newContext({ serviceWorkers: 'block', viewport: { width: W, height: 900 }, colorScheme: tema }); const pg = await ctx.newPage();
  pg._err = []; pg.on('pageerror', e => pg._err.push(String(e.message).slice(0, 160))); pg.on('console', m => { if (m.type() === 'error') pg._err.push(m.text().slice(0, 160)); });
  if (off) await pg.addInitScript(() => { window.__v8ErrCampo = false; });
  await pg.clock.setFixedTime(new Date('2026-11-19T10:00:00-06:00'));
  await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof loadDemo === 'function' && typeof wizOpen === 'function');
  await pg.evaluate(([l, th, sd]) => { loadDemo('base'); S.onboarded = true; S.toured = true; S.lang = l; S.theme = th; S.swHint = true;
    S.tips = { today: 1, debts: 1, savings: 1, money: 1, progress: 1, pro: 1 }; S.proTour = 2;
    if (sd) { S.debts = []; S.payments = []; } save(true); if (typeof applyTheme === 'function') applyTheme(); tab = sd ? 'today' : 'debts'; render(); window.scrollTo(0, 0); }, [lang, tema, !!sinDeudas]);
  await pg.waitForTimeout(500);
  return pg;
}
async function toque(pg, sel, tag, que) {
  const b = await pg.$(sel); ok('camino', !!b, `${tag} no está ${que} (${sel})`); if (!b) return false;
  await b.scrollIntoViewIfNeeded(); await b.click(); await pg.waitForTimeout(700); return true;
}
async function alPlan(pg, tag, sinDeudas) {
  if (!await toque(pg, '#view [data-action="wiz-open"]:visible', tag, sinDeudas ? '«Armá tu plan» en Hoy' : '«Rehacer mi plan» en Deudas')) return false;
  return toque(pg, '#view [data-action="wiz-next"]', tag, '«Siguiente» del paso 0');
}
// cada caso: pasos hasta el aviso; sel y campo; mueve (true = debajo del campo; false = en su lugar de antes)
const CASOS = {
  'sin-datos': { sinDeudas: false, sel: '#wErr', campo: 'wBal', mueve: true, escribir: '5', pasos: async (pg, tag) => {
    if (!await alPlan(pg, tag)) return false; return toque(pg, '#view [data-action="wiz-add"]', tag, '«Agregar» del paso 1'); } },
  'sin-minimo': { sinDeudas: false, sel: '#wErr', campo: 'wMin', mueve: true, escribir: '15000', tema: true, pasos: async (pg, tag) => {
    if (!await alPlan(pg, tag)) return false;
    await pg.fill('#wName', 'Tienda'); await pg.fill('#wBal', '300000'); await pg.fill('#wApr', '30');
    return toque(pg, '#view [data-action="wiz-add"]', tag, '«Agregar» del paso 1'); } },
  'sin-tasa': { sinDeudas: false, sel: '#wErr', campo: 'wApr', mueve: true, escribir: '3', pasos: async (pg, tag) => {
    if (!await alPlan(pg, tag)) return false;
    await pg.fill('#wName', 'Tienda'); await pg.fill('#wBal', '300000');
    return toque(pg, '#view [data-action="wiz-add"]', tag, '«Agregar» del paso 1'); } },
  // sin deudas: primero un aviso de campo (wBal) y después «Siguiente» vacío da «Anotá al menos una deuda.», que no es de un campo
  'sin-campo': { sinDeudas: true, sel: '#wErr', campo: null, mueve: false, pasos: async (pg, tag) => {
    if (!await alPlan(pg, tag, true)) return false;
    if (!await toque(pg, '#view [data-action="wiz-add"]', tag, '«Agregar» del paso 1')) return false;
    pg._antes = await pg.evaluate(MEDIR, ['#wErr', 'wBal']);
    return toque(pg, '#view [data-action="wiz-next"]', tag, '«Siguiente» del paso 1'); } },
  'paso2-grande': { sinDeudas: false, sel: '#wErr', campo: 'wBudget', mueve: true, escribir: '', pasos: async (pg, tag) => {
    if (!await alPlan(pg, tag)) return false;
    if (!await toque(pg, '#view [data-action="wiz-next"]', tag, '«Siguiente» del paso 1')) return false;
    const i = await pg.$('#wBudget'); ok('camino', !!i, tag + ' no está el campo del paso 2'); if (!i) return false;
    await pg.fill('#wBudget', '999999999999');
    return toque(pg, '#view [data-action="wiz-next"]', tag, '«Siguiente» del paso 2'); } },
  'extra-de-mas': { sinDeudas: false, sel: '#xPrev', campo: 'xAmt', mueve: true, extra: true, pasos: async (pg, tag) => {
    await pg.evaluate(() => { tab = 'today'; render(); window.scrollTo(0, 0); }); await pg.waitForTimeout(400);
    if (!await toque(pg, '#nav [data-lg-anotar]', tag, '«Anotar» en la barra')) return false;
    if (!await toque(pg, '#sheet .an-fila[data-an="extra"]', tag, 'la fila «Anotar un pago extra»')) return false; await pg.waitForTimeout(500);
    // 6v8.78 (Wil 25 nov 04:44:44Z, «Aviso hasta contestar»): sin contestar «¿De dónde salió esta plata?» no sale ningún aviso; se contesta «De otro lado» (Revisión 2, 29 nov, 2.5)
    if (!await toque(pg, '#xFromSeg button[data-v="otro"]', tag, '«De otro lado» en «¿De dónde salió esta plata?»')) return false; await pg.waitForTimeout(300);
    // más que lo que piden las deudas con intereses y pólizas (6v8.78 punto 4; con los datos de ejemplo ₡16,440,767 contra ₡16,220,000 de saldos): saldos × 1.12 + ₡1,000
    const v = await pg.evaluate(() => Math.round(S.debts.filter(d => d.balance > .005).reduce((a, d) => a + d.balance, 0) * 1.12 + 1000));
    await pg.fill('#xAmt', String(v)); await pg.waitForTimeout(700); return true; } },
  'extra-sobra': { sinDeudas: false, sel: '#xPrev', campo: 'xAmt', mueve: false, extra: true, pasos: async (pg, tag) => {
    await pg.evaluate(() => { tab = 'today'; render(); window.scrollTo(0, 0); }); await pg.waitForTimeout(400);
    if (!await toque(pg, '#nav [data-lg-anotar]', tag, '«Anotar» en la barra')) return false;
    if (!await toque(pg, '#sheet .an-fila[data-an="extra"]', tag, 'la fila «Anotar un pago extra»')) return false; await pg.waitForTimeout(500);
    // 6v8.78 (Wil 25 nov 04:44:44Z, «Aviso hasta contestar»): sin contestar «¿De dónde salió esta plata?» no sale ningún aviso; se contesta «De otro lado» (Revisión 2, 29 nov, 2.5)
    if (!await toque(pg, '#xFromSeg button[data-v="otro"]', tag, '«De otro lado» en «¿De dónde salió esta plata?»')) return false; await pg.waitForTimeout(300);
    // un poco más que la deuda elegida y menos que todas: la sugerencia, no el error
    const v = await pg.evaluate(() => { const id = document.getElementById('xDebt').value, d = S.debts.find(x => x.id === id); return Math.round(d.balance + 1000); });
    await pg.fill('#xAmt', String(v)); await pg.waitForTimeout(700); return true; } },
};

(async () => {
  const br = await chromium.launch({ executablePath: process.env.CHROME });
  for (const lang of ['es', 'en']) for (const W of [440, 320]) for (const tema of ['light', 'dark']) for (const [nombre, c] of Object.entries(CASOS)) {
    if (SOLO && !SOLO.includes(nombre)) continue;
    const tag = `${nombre} ${lang}-${W}-${tema}`;
    // referencia: la capa apagada, los mismos toques
    const ref = await abrir(br, { lang, W, tema, off: true, sinDeudas: c.sinDeudas });
    let llego = await c.pasos(ref, tag + ' (apagada)'); await ref.waitForTimeout(400);
    const R = llego ? await ref.evaluate(MEDIR, [c.sel, c.campo]) : null;
    if (c.extra && R) R.clase = await ref.evaluate(s => document.querySelector(s).className, c.sel);
    await ref.context().close();
    const pg = await abrir(br, { lang, W, tema, off: process.env.MUTANTE === '1', sinDeudas: c.sinDeudas });
    llego = await c.pasos(pg, tag) && llego; await pg.waitForTimeout(400);
    if (!llego || !R) { await pg.context().close(); continue; }
    const M = await pg.evaluate(MEDIR, [c.sel, c.campo]);
    ok('hay-aviso', R.texto.trim() !== '' && M.visible, `${tag} sin aviso: «${R.texto}» / visible ${M.visible}`);
    ok('mismo-texto', M.texto === R.texto, `${tag} «${M.texto}» y con la capa apagada «${R.texto}»`);
    // la clase entera, no un pedazo: «yp-warn hint» no es «warn» (Revisión 2, 29 nov, 2.5)
    if (c.extra) ok('clase', R.clase.split(/\s+/).includes(c.mueve ? 'warn' : 'hint'), `${tag} #xPrev con «${R.clase}»: el caso no es el que dice`);
    if (c.mueve) {
      const hueco = M.err.t - M.fila.b;
      ok('debajo', Math.abs(hueco - 8) <= 2, `${tag} el aviso empieza a ${hueco.toFixed(1)} px de ${c.campo} (pide 8 ± 2)`);
      // en Armá tu plan el borde va en el color del aviso; en «Anotar un pago extra» el aviso es una caja de color y el borde rojo de xAmt ya existía (punto 4): igual que antes
      if (c.extra) ok('borde', M.borde === R.borde, `${tag} borde de xAmt ${M.borde}, con la capa apagada ${R.borde}`);
      else ok('borde', M.borde === M.color, `${tag} borde de ${c.campo} ${M.borde}, aviso ${M.color}`);
      ok('se-movio', M.lugar !== R.lugar, `${tag} el aviso quedó donde estaba: ${M.lugar}`);
    } else {
      ok('en-su-lugar', M.lugar === R.lugar, `${tag} el aviso en «${M.lugar}», antes en «${R.lugar}»`);
      ok('sin-borde', M.rojos.length === 0, `${tag} campos con borde rojo: ${M.rojos.join(',')}`);
    }
    if (nombre === 'sin-campo' && pg._antes) {
      ok('antes-campo', pg._antes.rojos.includes('wBal') && pg._antes.lugar !== M.lugar, `${tag} el aviso de wBal no estaba debajo del campo antes: ${pg._antes.lugar} · rojos ${pg._antes.rojos}`);
    }
    ok('ancho', M.sw <= M.vw, `${tag} desborde ${M.sw} > ${M.vw}`);
    // tocar el tema con el aviso abierto
    if (c.tema) {
      await toque(pg, 'header [data-action="theme"]', tag, 'el botón del tema'); await pg.waitForTimeout(600);
      const T = await pg.evaluate(MEDIR, [c.sel, c.campo]); const h = T.err ? T.err.t - T.fila.b : NaN;
      ok('tema', T.texto === R.texto && Math.abs(h - 8) <= 2 && T.borde === T.color, `${tag} después del tema: «${T.texto}», ${h} px, borde ${T.borde} / ${T.color}`);
      await toque(pg, 'header [data-action="theme"]', tag, 'el botón del tema'); await pg.waitForTimeout(600);
    }
    // escribir en el campo borra el aviso: sin borde y #wErr en su lugar de antes
    if (c.escribir != null && c.campo && c.sel === '#wErr') {
      const ant = await pg.evaluate(() => { const e = document.getElementById('wErr'); return e.classList.contains('p199-bajo'); });
      await pg.click('#' + c.campo); await pg.keyboard.type(c.escribir || '1'); await pg.waitForTimeout(500);
      const B = await pg.evaluate(MEDIR, [c.sel, c.campo]);
      ok('al-escribir', ant && B.texto.trim() === '' && B.rojos.length === 0 && B.lugar === R.lugar, `${tag} al escribir: «${B.texto}», rojos ${B.rojos}, lugar ${B.lugar} (antes ${R.lugar})`);
    }
    ok('consola', pg._err.length === 0, tag + ' consola: ' + pg._err.slice(0, 2).join(' / '));
    await pg.context().close();
  }
  await br.close();
  for (const [k, [a, b]] of Object.entries(cuenta)) console.log(`${k}: ${a} de ${b}`);
  if (fallas.length) console.log('FALLAS:\n' + fallas.slice(0, 40).join('\n'));
  const bien = casos - fallas.length; console.log(`${bien} de ${casos}`);
  process.exit(fallas.length ? 1 : 0);
})().catch(e => { console.log('ERR', String(e && e.stack || e).slice(0, 800)); process.exit(1); });
