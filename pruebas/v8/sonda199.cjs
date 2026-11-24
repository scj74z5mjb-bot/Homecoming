// Sonda de Revisión para P199 (spec 6v8.66), escrita por Revisión desde el spec y la capa 92, aparte de v8/errcampo.cjs.
// Mira lo que errcampo.cjs no toca: los avisos por su texto en compra a cuotas (wz_err_bal con todo vacío, wz_err_min, wz_err_left, wz_err_due),
// wz_err_due en tarjeta, el foco (igual que con la capa apagada), un aviso que pasa de un campo a otro (un solo borde, una sola marca),
// editar una deuda, «Atrás» desde el paso 2 con el aviso abierto, el tema en el paso 2, «Anotar un pago extra» de .warn a .hint y a vacío,
// y textos repetidos del diccionario (otra clave con el mismo texto que una de DE).
// Cada caso corre dos páginas con los mismos toques: la capa 92 apagada (referencia) y prendida.
// Uso: CHROME=… NODE_PATH=$(npm root -g) APP=…/app/index.html node sonda199.cjs   (SOLO=cuo-vacio,foco)
const { chromium } = require('playwright');
const APP = process.env.APP;
const SOLO = process.env.SOLO ? process.env.SOLO.split(',') : null;
const fallas = []; const cuenta = {}; let casos = 0; const notas = [];
const ok = (regla, c, m) => { casos++; cuenta[regla] = cuenta[regla] || [0, 0]; cuenta[regla][1]++; if (c) cuenta[regla][0]++; else fallas.push(regla + ' · ' + m); };

const MEDIR = ([sel, campo]) => {
  const e = document.querySelector(sel), i = campo && document.getElementById(campo);
  const fila = i && (i.closest('.two') || i.closest('.mn-amt') || i);
  const r = x => { if (!x) return null; const q = x.getBoundingClientRect(); return { t: q.top, b: q.bottom, h: q.height, w: q.width }; };
  const prev = e && e.previousElementSibling, next = e && e.nextElementSibling;
  const lugar = e ? [e.parentElement && (e.parentElement.id || e.parentElement.className), prev && (prev.id || prev.className || prev.tagName), next && (next.id || next.className || next.tagName)].join(' | ') : '';
  let oculto = null; for (let x = e; x; x = x.parentElement) { if (getComputedStyle(x).display === 'none') { oculto = x.id || x.className || x.tagName; break; } }
  const ae = document.activeElement;
  const foco = ae ? (ae.id || ae.getAttribute('data-action') || ae.tagName) : '';
  let marcas = 0; const tw = document.createTreeWalker(document.body, NodeFilter.SHOW_COMMENT); while (tw.nextNode()) if (tw.currentNode.data === 'p199') marcas++;
  return { hay: !!e, texto: e ? e.textContent : '', visible: !!e && e.getClientRects().length > 0 && !oculto, oculto, err: r(e), fila: r(fila), lugar,
    color: e && getComputedStyle(e).color, borde: i && getComputedStyle(i).borderTopColor, rojos: [...document.querySelectorAll('.p199-err')].map(x => x.id),
    nErr: document.querySelectorAll('#wErr').length, marcas, foco, clase: e ? e.className : '' };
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
  await b.scrollIntoViewIfNeeded(); await b.click(); await pg.waitForTimeout(600); return true;
}
async function alPlan(pg, tag) {
  if (!await toque(pg, '#view [data-action="wiz-open"]:visible', tag, '«Rehacer mi plan»')) return false;
  return toque(pg, '#view [data-action="wiz-next"]', tag, '«Siguiente» del paso 0');
}
const cuotas = (pg, tag) => toque(pg, '#wType button[data-v="cuotas"]', tag, 'el tipo «compra a cuotas»');
const agregar = (pg, tag) => toque(pg, '#view [data-action="wiz-add"]', tag, '«Agregar»');

// clave: el aviso que se espera con la capa apagada (para saber que el caso es el que dice)
const CASOS = {
  'cuo-vacio': { campo: 'wBal', clave: 'wz_err_bal', pasos: async (pg, tag) => (await alPlan(pg, tag)) && (await cuotas(pg, tag)) && agregar(pg, tag) },
  'cuo-min': { campo: 'wMin', clave: 'wz_err_min', pasos: async (pg, tag) => { if (!(await alPlan(pg, tag)) || !(await cuotas(pg, tag))) return false; await pg.fill('#wName', 'Tele'); return agregar(pg, tag); } },
  'cuo-left': { campo: 'wLeft', clave: 'wz_err_left', pasos: async (pg, tag) => { if (!(await alPlan(pg, tag)) || !(await cuotas(pg, tag))) return false; await pg.fill('#wName', 'Tele'); await pg.fill('#wMin', '25000'); return agregar(pg, tag); } },
  'cuo-due': { campo: 'wDue', clave: 'wz_err_due', pasos: async (pg, tag) => { if (!(await alPlan(pg, tag)) || !(await cuotas(pg, tag))) return false; await pg.fill('#wName', 'Tele'); await pg.fill('#wMin', '25000'); await pg.fill('#wLeft', '6'); return agregar(pg, tag); } },
  'tarjeta-due': { campo: 'wDue', clave: 'wz_err_due', pasos: async (pg, tag) => { if (!(await alPlan(pg, tag))) return false; await pg.fill('#wName', 'Tienda'); await pg.fill('#wBal', '300000'); await pg.fill('#wApr', '30'); await pg.fill('#wMin', '15000'); return agregar(pg, tag); } },
  'editar-bal': { campo: 'wBal', clave: 'wz_err_bal', pasos: async (pg, tag) => {
    if (!(await alPlan(pg, tag))) return false;
    if (!(await toque(pg, '#view [data-action="wiz-edit"]', tag, 'el lápiz de una deuda'))) return false;
    const tipo = await pg.evaluate(() => (document.querySelector('#wType .on') || {}).dataset?.v);
    if (tipo === 'cuotas') notas.push(tag + ': la primera deuda es a cuotas');
    await pg.fill('#wBal', ''); return agregar(pg, tag); } },
};

async function dosPaginas(br, cfg, c, tag) {
  const ref = await abrir(br, { ...cfg, off: true }); const l1 = await c.pasos(ref, tag + ' (apagada)'); await ref.waitForTimeout(300);
  const R = l1 ? await ref.evaluate(MEDIR, ['#wErr', c.campo]) : null;
  const esperado = await ref.evaluate(k => t(k), c.clave);
  const errR = ref._err.slice(); await ref.context().close();
  const pg = await abrir(br, { ...cfg, off: process.env.MUTANTE === '1' }); const l2 = await c.pasos(pg, tag); await pg.waitForTimeout(300);
  const M = l2 ? await pg.evaluate(MEDIR, ['#wErr', c.campo]) : null;
  return { R, M, pg, esperado, errR };
}

(async () => {
  const br = await chromium.launch({ executablePath: process.env.CHROME });
  // 1. textos repetidos: otra clave del diccionario con el mismo texto que una de DE (en cada idioma)
  if (!SOLO || SOLO.includes('textos')) {
    const pg = await abrir(br, { lang: 'es', W: 440, tema: 'light', off: false });
    const rep = await pg.evaluate(() => { const DE = ['wz_err_bal', 'wz_err_rate', 'wz_err_min', 'wz_err_due', 'wz_err_left']; const out = {};
      for (const l of Object.keys(I18N)) for (const k of DE) { const v = I18N[l][k]; out[l + ':' + k] = Object.keys(I18N[l]).filter(k2 => k2 !== k && I18N[l][k2] === v); } return out; });
    for (const [k, v] of Object.entries(rep)) ok('textos', v.length === 0, `${k} tiene el mismo texto que ${v.join(', ')}`);
    await pg.context().close();
  }
  for (const lang of ['es', 'en']) for (const W of [440, 320]) for (const tema of ['light', 'dark']) {
    const cfg = { lang, W, tema };
    for (const [nombre, c] of Object.entries(CASOS)) {
      if (SOLO && !SOLO.includes(nombre)) continue;
      const tag = `${nombre} ${lang}-${W}-${tema}`;
      const { R, M, pg, esperado, errR } = await dosPaginas(br, cfg, c, tag);
      if (!R || !M) { await pg.context().close(); continue; }
      ok('caso', R.texto === esperado, `${tag} con la capa apagada sale «${R.texto}», el caso pide «${esperado}»`);
      ok('mismo-texto', M.texto === R.texto, `${tag} «${M.texto}» / apagada «${R.texto}»`);
      ok('a-la-vista', M.visible === R.visible, `${tag} visible ${M.visible} (escondido en ${M.oculto}); con la capa apagada ${R.visible}`);
      ok('foco', M.foco === R.foco, `${tag} foco en ${M.foco}; con la capa apagada en ${R.foco}`);
      if (M.visible && M.fila && M.fila.h > 0) {
        const hueco = M.err.t - M.fila.b;
        ok('debajo', Math.abs(hueco - 8) <= 2, `${tag} a ${hueco.toFixed(1)} px de ${c.campo}`);
        ok('borde', M.borde === M.color, `${tag} borde ${M.borde}, aviso ${M.color}`);
      }
      ok('una-marca', M.marcas <= 1 && M.nErr === 1, `${tag} marcas ${M.marcas}, #wErr ${M.nErr}`);
      ok('consola', pg._err.length === 0 && errR.length === 0, `${tag} consola: ${pg._err.concat(errR).slice(0, 2).join(' / ')}`);
      await pg.context().close();
    }
    // 1 b. el aviso abierto y la persona cambia el tipo: tarjeta con «Falta cuánto debés.» → «compra a cuotas» (wBalWrap se esconde),
    //      y compra a cuotas con «Falta cuántas cuotas quedan.» → tarjeta (wLeftWrap se esconde). Se compara con la capa apagada.
    if (!SOLO || SOLO.includes('tipo')) {
      // tipo-apr y tipo-ins: hallazgo de revisor-entrega (24 nov): wApr y wIns no van en .two y wizTypeUI esconde wAprWrap y wInsWrap
      const llenar = {
        'tipo-bal': async () => {},
        'tipo-left': async pg => { await pg.fill('#wName', 'Tele'); await pg.fill('#wMin', '25000'); },
        'tipo-apr': async pg => { await pg.fill('#wName', 'Tienda'); await pg.fill('#wBal', '300000'); },
        'tipo-ins': async pg => { await pg.fill('#wName', 'Banco'); await pg.fill('#wBal', '3000000'); await pg.fill('#wApr', '20'); await pg.fill('#wMin', '15000'); await pg.selectOption('#wDue', '5'); await pg.fill('#wIns', '20000'); },
      };
      const tipos = [['tipo-bal', 'wBal', null, 'cuotas'], ['tipo-left', 'wLeft', 'cuotas', 'card'], ['tipo-apr', 'wApr', null, 'cuotas'], ['tipo-ins', 'wIns', 'loan', 'card'], ['tipo-ins2', 'wIns', 'loan', 'cuotas']];
      for (const [nom, campo, desde, hacia] of tipos) {
        if (SOLO && SOLO.includes('tipo') === false && !SOLO.includes(nom)) continue;
        const tag = `${nom} ${lang}-${W}-${tema}`; const vis = {};
        for (const off of [true, false]) {
          const pg = await abrir(br, { ...cfg, off: off || process.env.MUTANTE === '1' });
          if (await alPlan(pg, tag)) {
            if (desde) await toque(pg, `#wType button[data-v="${desde}"]`, tag, 'el tipo');
            await llenar[nom.replace(/2$/, '')](pg);
            await agregar(pg, tag);
            const A = await pg.evaluate(MEDIR, ['#wErr', campo]);
            await toque(pg, `#wType button[data-v="${hacia}"]`, tag, 'el otro tipo');
            const B = await pg.evaluate(MEDIR, ['#wErr', campo]);
            vis[off ? 'R' : 'M'] = { antes: A.visible, antesTexto: A.texto, texto: B.texto, visible: B.visible, oculto: B.oculto, rojos: B.rojos };
          }
          await pg.context().close();
        }
        if (vis.R) ok('tipo-caso', vis.R.antes && vis.R.antesTexto.trim() !== '' && vis.R.texto === vis.R.antesTexto, `${tag} con la capa apagada el aviso antes del cambio: «${vis.R.antesTexto}» (visible ${vis.R.antes}), después «${vis.R.texto}»`);
        if (vis.R && vis.M) ok('tipo', vis.M.visible === vis.R.visible,
          `${tag} después de cambiar el tipo: «${vis.M.texto}» visible ${vis.M.visible} (escondido en ${vis.M.oculto}); con la capa apagada «${vis.R.texto}» visible ${vis.R.visible}`);
      }
    }
    // 2. de un campo a otro: Agregar vacío (wBal) y después con saldo (wApr): un solo borde, una sola marca, el aviso debajo de wApr
    if (!SOLO || SOLO.includes('cambia')) {
      const tag = `cambia ${lang}-${W}-${tema}`;
      const pg = await abrir(br, { ...cfg, off: process.env.MUTANTE === '1' });
      if (await alPlan(pg, tag) && await agregar(pg, tag)) {
        const A = await pg.evaluate(MEDIR, ['#wErr', 'wBal']);
        await pg.fill('#wName', 'Tienda'); await pg.fill('#wBal', '300000'); await pg.waitForTimeout(800); /* 6v8.19: el mismo «Agregar» no vale dos veces en 700 ms */ await agregar(pg, tag); await pg.waitForTimeout(300);
        const B = await pg.evaluate(MEDIR, ['#wErr', 'wApr']);
        const h = B.err.t - B.fila.b;
        ok('cambia', A.rojos.join() === 'wBal' && B.rojos.join() === 'wApr' && B.marcas === 1 && Math.abs(h - 8) <= 2,
          `${tag} antes rojos ${A.rojos}, después ${B.rojos}, marcas ${B.marcas}, ${h.toFixed(1)} px`);
        ok('consola', pg._err.length === 0, `${tag} consola: ${pg._err.slice(0, 2).join(' / ')}`);
      }
      await pg.context().close();
    }
    // 3. paso 2: aviso de wBudget, tema, y «Atrás» al paso 1 con el aviso abierto
    if (!SOLO || SOLO.includes('paso2')) {
      const tag = `paso2 ${lang}-${W}-${tema}`;
      const pg = await abrir(br, { ...cfg, off: process.env.MUTANTE === '1' });
      if (await alPlan(pg, tag) && await toque(pg, '#view [data-action="wiz-next"]', tag, '«Siguiente» del paso 1')) {
        await pg.fill('#wBudget', '999999999999'); await toque(pg, '#view [data-action="wiz-next"]', tag, '«Siguiente» del paso 2');
        const A = await pg.evaluate(MEDIR, ['#wErr', 'wBudget']);
        await toque(pg, 'header [data-action="theme"]', tag, 'el tema'); await pg.waitForTimeout(400);
        const T = await pg.evaluate(MEDIR, ['#wErr', 'wBudget']); const h = T.err.t - T.fila.b;
        ok('paso2-tema', A.texto.trim() !== '' && T.texto === A.texto && Math.abs(h - 8) <= 2 && T.rojos.join() === 'wBudget' && T.marcas === 1,
          `${tag} «${A.texto}» → «${T.texto}», ${h.toFixed(1)} px, rojos ${T.rojos}, marcas ${T.marcas}`);
        await toque(pg, '#view [data-action="wiz-back"]', tag, '«Atrás» del paso 2');
        const V = await pg.evaluate(MEDIR, ['#wErr', 'wBal']);
        ok('paso2-atras', V.rojos.length === 0 && V.marcas === 0 && !/p199-bajo/.test(V.clase), `${tag} en el paso 1: rojos ${V.rojos}, marcas ${V.marcas}, clase «${V.clase}»`);
        ok('consola', pg._err.length === 0, `${tag} consola: ${pg._err.slice(0, 2).join(' / ')}`);
      }
      await pg.context().close();
    }
    // 4. «Anotar un pago extra»: de .warn a .hint y a vacío, contra la capa apagada con los mismos montos
    if (!SOLO || SOLO.includes('extra')) {
      const tag = `extra ${lang}-${W}-${tema}`;
      const lugares = {};
      for (const off of [true, false]) {
        const pg = await abrir(br, { ...cfg, off: off || process.env.MUTANTE === '1' });
        await pg.evaluate(() => { tab = 'today'; render(); window.scrollTo(0, 0); }); await pg.waitForTimeout(300);
        if (!(await toque(pg, '#nav [data-lg-anotar]', tag, '«Anotar»')) || !(await toque(pg, '#sheet .an-fila[data-an="extra"]', tag, '«Anotar un pago extra»'))) { await pg.context().close(); continue; }
        const L = [];
        const todo = await pg.evaluate(() => Math.round(S.debts.filter(d => d.balance > .005).reduce((a, d) => a + d.balance, 0) + 1000));
        const una = await pg.evaluate(() => { const id = document.getElementById('xDebt').value, d = S.debts.find(x => x.id === id); return Math.round(d.balance + 1000); });
        for (const v of [String(todo), String(una), '', String(todo), '1000']) {
          await pg.fill('#xAmt', v); await pg.waitForTimeout(500);
          L.push(await pg.evaluate(MEDIR, ['#xPrev', 'xAmt']));
        }
        lugares[off ? 'R' : 'M'] = L;
        ok('consola', pg._err.length === 0, `${tag} consola: ${pg._err.slice(0, 2).join(' / ')}`);
        await pg.context().close();
      }
      if (lugares.R && lugares.M) {
        const nom = ['todas', 'una', 'vacío', 'todas otra vez', 'poquito'];
        lugares.M.forEach((m, k) => {
          const r = lugares.R[k];
          ok('extra-texto', m.texto === r.texto, `${tag} ${nom[k]}: «${m.texto}» / «${r.texto}»`);
          if (r.clase.split(' ').includes('warn') && r.texto.trim()) /* «yp-warn» no cuenta: la capa mira la clase warn */ { const h = m.err.t - m.fila.b; ok('extra-warn', Math.abs(h - 8) <= 2, `${tag} ${nom[k]}: ${h.toFixed(1)} px`); }
          else ok('extra-vuelve', m.lugar === r.lugar, `${tag} ${nom[k]} (${r.clase}): en «${m.lugar}», con la capa apagada «${r.lugar}»`);
        });
      }
    }
  }
  await br.close();
  for (const [k, [a, b]] of Object.entries(cuenta)) console.log(`${k}: ${a} de ${b}`);
  if (notas.length) console.log('NOTAS:\n' + [...new Set(notas)].join('\n'));
  if (fallas.length) console.log('FALLAS:\n' + fallas.slice(0, 60).join('\n'));
  console.log(`${casos - fallas.length} de ${casos}`);
  process.exit(fallas.length ? 1 : 0);
})().catch(e => { console.log('ERR', String(e && e.stack || e).slice(0, 800)); process.exit(1); });
