// spec 6v8.38 (PASE fila 47; Wil 17 nov 13:46:32Z, «El símbolo y una línea»): el símbolo de la moneda dentro de cada campo de monto y la línea
// «Montos en colones. Si debés en dólares, pasalo a colones.» debajo del saldo de la deuda.
// Casos, en cada pantalla con campos de monto (las hojas de una deuda nueva y de una anotada, Armá tu plan pasos 1, 2, 3 y 5 con «Cambiar»,
// Ajustes › ahorro al mes, lo que te llega, lo básico, los gastos del año, el ahorro, el pago extra, ¿Y si…?, el PRO):
//   A  cada campo visible con data-amt (menos «Ya pagué», que ya lo tiene) lleva un solo símbolo, igual a S.cur, gris, con la letra del campo,
//      dentro de la caja del campo, centrado en alto (±2 px) y antes del número (el texto empieza 4 px o más después del símbolo)
//   B  el campo no cambia de caja: ancho, alto y lado izquierdo iguales con la capa apagada (±0,5 px)
//   C  ₡12,500,000 cabe entero en cada campo (sin cortar) a 440, 390, 360 y 320
//   D  la línea: una sola vez en la hoja de una deuda y en el paso 1, justo debajo de la fila del saldo, con el texto aprobado en ES y EN;
//      no sale en las demás pantallas ni con la app en dólares (y ahí el símbolo es «$»)
//   E  el foco: «Cambiar» del paso 5 deja el cursor en el campo y lo escrito entra; escribir en un campo envuelto da la coma de miles (6l M)
//   F  nada se sale de la pantalla; sin errores de consola; los rótulos «Monto (₡)» no cambian
// Uso (desde pruebas/): NODE_PATH=$(npm root -g) node v8/moneda.cjs · APP= otra index.html · ANCHOS=440,320 TEMAS=dark para corta
//   MUTANTE=1 la capa apagada · MUTANTE=2 el símbolo sin padding (pisa el número) · MUTANTE=3 la línea dos veces. Los tres tienen que fallar.
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
const CHROME = process.env.CHROME || '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome';
const ANCHOS = (process.env.ANCHOS || '440,390,360,320').split(',').map(Number);
const TEMAS = (process.env.TEMAS || 'light,dark').split(',');
const ALTO = { 440: 956, 390: 844, 360: 780, 320: 568 };
const LINEA = { es: 'Montos en colones. Si debés en dólares, pasalo a colones.', en: 'Amounts in colones. If you owe in dollars, convert it first.' };
const fallas = []; let casos = 0; const vistos = {};
const ok = (c, m) => { casos++; if (!c) fallas.push(m); };

// las pantallas: cada una se abre desde la app con datos «base»
const PANTALLAS = [
  ['deuda-nueva', () => { tab = 'debts'; render(); shDebt(''); }, true],
  ['deuda-anotada', () => { tab = 'debts'; render(); shDebt(S.debts[0].id, 'dBal'); }, true],
  ['plan-1', () => { S.debts = []; S.payments = []; save(true); render(); wizOpen(); wiz.step = 1; renderWiz(); }, true],
  ['plan-2', () => { wizOpen(); wiz.step = 2; renderWiz(); }, false],
  ['plan-3', () => { wizOpen(); wiz.step = 3; renderWiz(); }, false],
  ['plan-5', () => { wizOpen(); wiz.step = 5; wiz.moreEdit = true; renderWiz(); }, false],
  ['ahorro-al-mes', () => { shSetField('fund'); }, false],
  ['te-llega', () => { shIng(true); }, false],
  ['lo-basico', () => { shEss(); }, false],
  ['gasto-del-año', () => { shYearly(); }, false],
  ['ahorro-agregue', () => { shFund('add'); }, false],
  ['pago-extra', () => { shExtra(); }, false],
  ['y-si', () => { shWhatIf('extra'); }, false],
  ['pro-grupos', () => { shBgSplit(); }, false],
];

async function abrir(br, W, tema, lang, cur, mut) {
  const ctx = await br.newContext({ serviceWorkers: 'block', timezoneId: 'America/Costa_Rica', viewport: { width: W, height: ALTO[W] }, colorScheme: tema === 'dark' ? 'dark' : 'light' });
  const pg = await ctx.newPage(); const err = [];
  pg.on('pageerror', e => err.push(String(e.message).slice(0, 160)));
  pg.on('console', m => { if (m.type() === 'error') err.push(m.text().slice(0, 160)); });
  if (mut === '1') await pg.addInitScript(() => { window.__v8Moneda = false; });
  if (mut === '2') await pg.addInitScript(() => { window.__v8MonedaMal = 'pisa'; });
  await pg.clock.setFixedTime(new Date('2026-11-11T10:00:00-06:00'));
  await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof loadDemo === 'function');
  if (mut === '3') await pg.evaluate(() => { const f = () => document.querySelectorAll('.mn-linea').forEach(x => { if (!x.nextElementSibling || !x.nextElementSibling.classList.contains('mn-linea')) { const y = x.cloneNode(true); y.classList.add('mn-linea'); x.after(y); } }); new MutationObserver(() => setTimeout(f, 0)).observe(document.body, { childList: true, subtree: true }); });
  return { ctx, pg, err };
}
async function prep(pg, lang, tema, cur) {
  await pg.evaluate(([l, tm, c]) => { if (typeof closeSheet === 'function' && document.querySelector('#sheet.open')) closeSheet(true);
    if (typeof wiz !== 'undefined' && wiz) { wiz = null; document.body.classList.remove('onb-mode'); }
    loadDemo('base'); S.demo = false; S.onboarded = true; S.toured = true; S.tourStep = null; S.lang = l; S.theme = tm; S.cur = c;
    S.tips = { today: 1, debts: 1, savings: 1, progress: 1 }; S.nudge = { k36: '2026-11-11', yp: localISO(paydays().next) }; S.tasaUnaVez = { d: '2026-11-10', ok: 1 };
    S.pro = Object.assign({}, S.pro && typeof S.pro === 'object' ? S.pro : {}, { on: true });
    save(true); if (typeof applyTheme === 'function') applyTheme(); tab = 'today'; render(); scrollTo(0, 0); }, [lang, tema, cur]);
}
const LEER = () => {
  const vis = e => e && e.offsetParent !== null && e.getBoundingClientRect().width > 0;
  const campos = [...document.querySelectorAll('input[data-amt]')].filter(vis).filter(i => !i.closest('.yp-amt')).map(i => {
    const r = i.getBoundingClientRect(), cs = getComputedStyle(i), w = i.parentElement, s = w && w.classList.contains('mn-amt') ? w.querySelector(':scope>.mn-sym') : null;
    const o = { id: i.id || i.className || i.getAttribute('aria-label') || '?', x: r.left, w: r.width, h: r.height, top: r.top, pl: parseFloat(cs.paddingLeft), bl: parseFloat(cs.borderLeftWidth),
      n: w ? w.querySelectorAll('.mn-sym').length : 0, lab: (document.querySelector('label[for="' + i.id + '"]') || {}).textContent || '' };
    if (s) { const q = s.getBoundingClientRect(), qs = getComputedStyle(s), g = document.createElement('span'); g.style.color = 'var(--cr-muted)'; w.appendChild(g); const gris = getComputedStyle(g).color; g.remove();
      o.sym = { txt: s.textContent, l: q.left, r: q.right, cy: (q.top + q.bottom) / 2, cyI: (r.top + r.bottom) / 2, color: qs.color, fs: qs.fontSize, fsI: cs.fontSize, fw: qs.fontWeight, fwI: cs.fontWeight, aria: s.getAttribute('aria-hidden'), gris }; }
    o.textoEmpieza = r.left + parseFloat(cs.borderLeftWidth) + parseFloat(cs.paddingLeft);
    return o; });
  // spec 6v8.81 (punto 6): en el paso 1 desde 390 la línea va en .v8-pie, dentro de la columna del saldo (#wBalWrap), sin hermano antes: cuenta como
  // «debajo del saldo» si está en esa columna, debajo del campo y con su mismo borde izquierdo
  const debajoSaldo = p => { const w = p.closest('#wBalWrap'), i = w && w.querySelector('#wBal'); if (!i) return null; const a = i.getBoundingClientRect(), b = p.getBoundingClientRect();
    return b.top >= a.bottom - 0.5 && Math.abs(b.left - a.left) <= 1.5 ? 'saldo' : 'fuera de la columna del saldo'; };
  const lineas = [...document.querySelectorAll('.mn-linea')].filter(vis).map(p => ({ txt: p.textContent, prev: p.previousElementSibling ? (p.previousElementSibling.querySelector('#dBal,#wBal') ? 'saldo' : p.previousElementSibling.id || p.previousElementSibling.className) : debajoSaldo(p) }));
  const muted = getComputedStyle(document.documentElement).getPropertyValue('--cr-muted').trim();
  return { campos, lineas, cur: S.cur, sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth, muted };
};
// el color gris del tema, resuelto como rgb (para comparar con el del símbolo)
const GRIS = () => { const d = document.createElement('span'); d.style.color = 'var(--cr-muted)'; document.body.appendChild(d); const c = getComputedStyle(d).color; d.remove(); return c; };
const cabe = async (pg, id) => pg.evaluate(id => { const i = document.getElementById(id) || document.querySelector('input[data-amt].' + id); if (!i) return null;
  const v0 = i.value; i.value = '12,500,000'; const o = { sw: i.scrollWidth, cw: i.clientWidth }; i.value = v0; return o; }, id);

(async () => {
  if (!fs.existsSync(APP)) { console.log('no está ' + APP); process.exit(1); }
  const br = await chromium.launch({ executablePath: CHROME }); const MUT = process.env.MUTANTE || '';
  // B: las cajas con la capa apagada, una vez por ancho (en claro, ES)
  const cajas = {};
  for (const W of ANCHOS) { const { ctx, pg } = await abrir(br, W, 'light', 'es', '₡', '1');
    for (const [nom, fn] of PANTALLAS) { await prep(pg, 'es', 'light', '₡'); await pg.evaluate(fn); await pg.waitForTimeout(1300);
      cajas[W + nom] = (await pg.evaluate(LEER)).campos; }
    await ctx.close(); }

  const combos = [];
  for (const W of ANCHOS) for (const tema of TEMAS) combos.push([W, tema, 'es']);
  for (const W of ANCHOS.filter(w => w === 390 || w === 320)) combos.push([W, 'dark', 'en']);
  for (const [W, tema, lang] of combos) {
    const { ctx, pg, err } = await abrir(br, W, tema, lang, '₡', MUT);
    for (const [nom, fn, conLinea] of PANTALLAS) {
      const et = `${lang}_${W}_${tema}_${nom}`;
      await prep(pg, lang, tema, '₡'); await pg.evaluate(fn); await pg.waitForTimeout(1300);
      const L = await pg.evaluate(LEER);
      vistos[nom] = (vistos[nom] || 0) + L.campos.length;
      ok(L.campos.length > 0, `${et}: no hay campos de monto a la vista (la pantalla no abrió)`);
      for (const c of L.campos) {
        const ec = `${et} #${c.id}`;
        ok(c.n === 1 && c.sym && c.sym.txt === '₡' && c.sym.aria === 'true', `${ec}: no lleva un solo «₡» (${c.n}, ${JSON.stringify(c.sym)})`);
        if (c.sym) {
          ok(c.sym.color === c.sym.gris && c.sym.fs === c.sym.fsI && c.sym.fw === c.sym.fwI, `${ec}: el símbolo no es gris o no tiene la letra del campo (${c.sym.color} vs ${c.sym.gris}; ${c.sym.fs}/${c.sym.fsI}; ${c.sym.fw}/${c.sym.fwI})`);
          ok(c.sym.l >= c.x + c.bl - 0.5 && c.sym.r <= c.x + c.w && Math.abs(c.sym.cy - c.sym.cyI) <= 2, `${ec}: el símbolo no queda dentro del campo o no está centrado (${JSON.stringify([c.sym.l, c.sym.r, c.x, c.w, c.sym.cy, c.sym.cyI])})`);
          ok(c.textoEmpieza >= c.sym.r + 4, `${ec}: el número empieza encima del símbolo (texto en ${c.textoEmpieza.toFixed(1)}, símbolo hasta ${c.sym.r.toFixed(1)})`);
        }
        const antes = (cajas[W + nom] || []).find(x => x.id === c.id);
        ok(antes && Math.abs(antes.w - c.w) <= 0.5 && Math.abs(antes.h - c.h) <= 0.5 && Math.abs(antes.x - c.x) <= 0.5, `${ec}: la caja del campo cambió (${JSON.stringify(antes && [antes.x, antes.w, antes.h])} → ${JSON.stringify([c.x, c.w, c.h])})`);
        if (/\(.\)\s*$/.test(c.lab)) ok(/\(₡\)\s*$/.test(c.lab), `${ec}: el rótulo «Monto (₡)» cambió (${c.lab})`);
        if (c.id && c.id !== '?' && !/\s/.test(c.id)) { const k = await cabe(pg, c.id); if (k) ok(k.sw <= k.cw + 1, `${ec}: ₡12,500,000 no cabe (${k.sw} > ${k.cw})`); }
      }
      const nL = L.lineas.length;
      if (conLinea) ok(nL === 1 && L.lineas[0].txt === LINEA[lang] && L.lineas[0].prev === 'saldo', `${et}: la línea no sale una vez debajo del saldo con el texto aprobado (${JSON.stringify(L.lineas)})`);
      else ok(nL === 0, `${et}: la línea sale donde no va (${nL})`);
      ok(L.sw <= L.cw, `${et}: algo se sale de la pantalla (${L.sw} > ${L.cw})`);
    }
    // E: el foco con «Cambiar» del paso 5 y la coma de miles en un campo envuelto
    if (W === 390 || W === 320) {
      await prep(pg, lang, tema, '₡'); await pg.evaluate(() => { wizOpen(); wiz.step = 5; wiz.moreEdit = false; renderWiz(); }); await pg.waitForTimeout(1300);
      const b = await pg.$('.rc-edit'); if (b) { await b.click(); await pg.waitForTimeout(600); await pg.keyboard.type('84500');
        const f = await pg.evaluate(() => { const a = document.activeElement; return { id: a && a.id, v: a && a.value, sym: !!(a && a.parentElement && a.parentElement.classList.contains('mn-amt')) }; });
        ok(f.id === 'wMore5' && f.v === '84,500' && f.sym, `${lang}_${W}_${tema}: «Cambiar» del paso 5 no deja el cursor en el campo con el símbolo, o no entra lo escrito (${JSON.stringify(f)})`); }
      else ok(false, `${lang}_${W}_${tema}: no hay «Cambiar» en el paso 5`);
      await prep(pg, lang, tema, '₡'); await pg.evaluate(() => { tab = 'debts'; render(); shDebt(''); }); await pg.waitForTimeout(1300);
      await pg.click('#dBal'); await pg.keyboard.type('1234567');
      const v = await pg.evaluate(() => document.getElementById('dBal').value);
      ok(v === '1,234,567', `${lang}_${W}_${tema}: en el saldo envuelto la coma de miles no sale (${v})`);
    }
    ok(err.length === 0, `${lang}_${W}_${tema}: errores ${JSON.stringify(err.slice(0, 3))}`);
    await ctx.close();
  }
  // D: en dólares, sin la línea y con «$»
  { const { ctx, pg, err } = await abrir(br, 390, 'light', 'es', '$', MUT);
    for (const [nom, fn] of PANTALLAS.slice(0, 3)) { await prep(pg, 'es', 'light', '$'); await pg.evaluate(fn); await pg.waitForTimeout(1300);
      const L = await pg.evaluate(LEER);
      ok(L.lineas.length === 0, `dólares ${nom}: sale la línea de los colones`);
      ok(L.campos.length > 0 && L.campos.every(c => c.sym && c.sym.txt === '$'), `dólares ${nom}: el símbolo no es «$» (${JSON.stringify(L.campos.map(c => c.sym && c.sym.txt))})`); }
    ok(err.length === 0, `dólares: errores ${JSON.stringify(err.slice(0, 3))}`); await ctx.close(); }
  // paridad
  { const { ctx, pg } = await abrir(br, 390, 'light', 'es', '₡', MUT); const P = await pg.evaluate(() => [I18N.es.mn_linea, I18N.en.mn_linea]);
    ok(P[0] === LINEA.es && P[1] === LINEA.en, `paridad: mn_linea no es el texto aprobado (${P})`); await ctx.close(); }

  await br.close();
  console.log(JSON.stringify({ campos_vistos_por_pantalla: vistos }, null, 0));
  console.log(fallas.slice(0, 40).join('\n'));
  console.log(`\n${casos - fallas.length} de ${casos}` + (MUT ? ` (MUTANTE=${MUT})` : ''));
  process.exit(fallas.length ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
