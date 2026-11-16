// Atacante C · ¿la misma cantidad dice lo mismo en cada pantalla? Solo lee la app (file://). Reloj fijo, reducedMotion, DPR 1, 440×956.
// Uso: NODE_PATH=$(npm root -g) node cruce.cjs   (N=200 SEED0=1 FECHA=2026-11-14T10:00:00-06:00 SALIDA=cruce.json APP=ruta HOJAS=1 SOLO=semilla)
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const APP = process.env.APP || '/home/user/Homecoming/app/index.html';
const GEN = fs.readFileSync(path.join(__dirname, 'gen.js'), 'utf8');
const N = +(process.env.N || 200), SEED0 = +(process.env.SEED0 || 1), FECHA = process.env.FECHA || '2026-11-14T10:00:00-06:00';
const SOLO = process.env.SOLO ? process.env.SOLO.split(',').map(Number) : null;
const OPTS = process.env.OPTS ? JSON.parse(process.env.OPTS) : {};
const SALIDA = process.env.SALIDA || path.join(__dirname, 'cruce.json');
const SHOTS = process.env.SHOTS || path.join(__dirname, 'shots');

// ---------- lectura de números (lo que se VE) ----------
const S_nc = M => Object.keys(M.bal).filter(id => M.types[id] !== 'cuotas' && M.bal[id] > .005).reduce((s, id) => s + M.bal[id], 0);
const num = s => { if (s == null) return null; const m = String(s).replace(/−/g, '-').match(/-?(?:₡|US\$|\$)?\s?-?[\d,]+(?:\.\d+)?/); if (!m) return null; return +m[0].replace(/[₡$US,\s]/g, ''); };
const money = s => { if (s == null) return null; const m = String(s).replace(/−/g, '-').match(/(-?)(?:₡|US\$|\$)\s?(-?[\d,]+(?:\.\d+)?)/); return m ? (m[1] ? -1 : 1) * +m[2].replace(/,/g, '') : null; };
const moneys = s => [...String(s || '').replace(/−/g, '-').matchAll(/(?:₡|US\$|\$)\s?([\d,]+(?:\.\d+)?)/g)].map(m => +m[1].replace(/,/g, ''));
const hrsOf = s => { const m = String(s || '').match(/([\d,]+)\s*h\b/); return m ? +m[1].replace(/,/g, '') : null; };
const pctOf = s => { const m = String(s || '').match(/(\d+)\s*%/); return m ? +m[1] : null; };
// «este mes», «en 1 mes», «en 3 meses», «en 2 años y 4 meses», «terminás en 1 año», «unos 40 meses» · EN «this month», «in 1 month», «in 2 years and 4 months», «about 40 months»
function meses(s) {
  if (s == null) return null; s = String(s).toLowerCase();
  if (/este mes|this month/.test(s)) return 0;
  const y = s.match(/(\d+)\s*(?:años?|years?)/), m = s.match(/(\d+)\s*(?:mes(?:es)?|months?)\b/);
  if (!y && !m) return null; return (y ? +y[1] * 12 : 0) + (m ? +m[1] : 0);
}

async function main() {
  const br = await chromium.launch(); const out = { casos: [], dif: [], errores: [], cuentas: {}, lugares: {} };
  const ctx = await br.newContext({ viewport: { width: 440, height: 956 }, deviceScaleFactor: 1, serviceWorkers: 'block', reducedMotion: 'reduce', locale: 'es-CR', timezoneId: 'America/Costa_Rica' });
  const pg = await ctx.newPage(); let errs = [];
  pg.on('pageerror', e => errs.push(String(e.message).slice(0, 200))); pg.on('dialog', d => d.dismiss().catch(() => {}));
  pg.on('console', m => { if (m.type() === 'error') errs.push('console: ' + m.text().slice(0, 200)); });
  await pg.clock.setFixedTime(new Date(FECHA));
  const listo = () => pg.waitForFunction(() => typeof render === 'function' && typeof loadDemo === 'function', null, { timeout: 30000 });
  await pg.goto('file://' + APP); await listo();
  const semillas = SOLO || Array.from({ length: N }, (_, i) => SEED0 + i);
  for (const seed of semillas) {
    errs = [];
    await pg.goto('file://' + APP); await listo(); await pg.evaluate(GEN);
    const info = await pg.evaluate(([s, o]) => window.__gen(s, o), [seed, OPTS]);
    const estado = await pg.evaluate(() => localStorage.getItem(KEY));
    await pg.goto('about:blank'); await pg.goto('file://' + APP); await listo(); await pg.waitForTimeout(500);
    const L = {}; // lo leído
    const tab = async tb => { await pg.evaluate(() => { try { closeSheet(true); } catch (e) {} }); await pg.click(`nav [data-action=tab][data-tab=${tb}]`); await pg.waitForTimeout(450); };
    const hoja = async (sel, fn) => { await pg.evaluate(() => { try { closeSheet(true); } catch (e) {} }); await pg.waitForTimeout(150);
      const ok = await pg.evaluate(s => { const e = document.querySelector(s); if (!e) return false; e.click(); return true; }, sel); if (!ok) return null;
      await pg.waitForTimeout(450); const r = await pg.evaluate(fn); return r; };
    const T = s => s ? s.textContent.replace(/\s+/g, ' ').trim() : null;
    // ---- Hoy
    await tab('today');
    L.hoy = await pg.evaluate(() => { const T = s => s ? s.textContent.replace(/\s+/g, ' ').trim() : null, q = s => document.querySelector(s);
      const pb = q('#view .cr-franja [data-action=pay]');
      return { next: T(q('#view .cr-franja .big')), linea: T(q('#view .cr-franja .linea')), nextId: pb && pb.dataset.id, nextAmt: pb && pb.dataset.amount, horas: T(q('#hoursCard .num')), horasSub: T(q('#hoursCard .sub')), until: T(q('#untilCard .num')), door: T(q('#view [data-action=month]')), franja: T(q('#view .cr-franja')) }; });
    L.mes = await hoja('#view [data-action=month]', () => { const T = s => s ? s.textContent.replace(/\s+/g, ' ').trim() : null, q = s => document.querySelector(s);
      return { porPagar: T(q('#mpHero .big')), pagaste: T(q('#mpHero .hint')), lab: T(q('#mpHero .mx-lab')), filas: [...document.querySelectorAll('#payList .mp-row')].map(r => ({ id: r.dataset.id, amt: T(r.querySelector('.mp-r .amt')), st: T(r.querySelector('.mp-r small')), l: T(r.querySelector('.mp-l small')), done: r.classList.contains('done') })) }; });
    // ---- Deudas
    await tab('debts');
    L.deudas = await pg.evaluate(() => { const T = s => s ? s.textContent.replace(/\s+/g, ' ').trim() : null, q = s => document.querySelector(s);
      const vis = e => e && e.checkVisibility && e.checkVisibility() && e.getBoundingClientRect().width > 0;
      const po = q('#planOrder'); let fin = null; if (po) { const c = po.cloneNode(true); c.querySelectorAll('.rc-fuera').forEach(x => x.remove()); fin = T(c); }
      return { total: T(q('#totalCard .big')), cuenta: T(q('#totalCard p.money')), plan: T(q('#planHead .big')), planMoney: T(q('#planHead p.money')),
        brk: [...document.querySelectorAll('#planSum .brk-row')].filter(vis).map(r => [T(r.querySelector('span')), T(r.querySelector('strong'))]),
        avisos: [...document.querySelectorAll('#planHead .warn, #planCard .warn')].filter(vis).map(T),
        paradas: [...document.querySelectorAll('#dList .rc-parada[data-id], #dList [data-id].sw-row, #dList > .row-btn[data-id]')].map(f => { const rb = f.matches('.row-btn') ? f : f.querySelector('.row-btn');
          return { id: f.dataset.id || (rb && rb.dataset.id), name: T(f.querySelector('.rc-nombre') || f.querySelector('.name')), amt: T(rb && rb.querySelector('.amt')), mes: T(f.querySelector('.rc-este-mes strong')), linea: T(f.querySelector('small.rc-linea-chica')), plegada: f.classList.contains('rc-plegada'), pagada: !!(rb && rb.classList.contains('rc-pagada')) }; }),
        split: [...document.querySelectorAll('#splitCard .wz-row[data-id]')].map(r => ({ id: r.dataset.id, amt: T(r.querySelector('strong')) })), splitHint: T(q('#splitCard p.hint')),
        cuo: T(q('#view .cuo-blk .dl') || q('#view .cuo-blk #cuoGroup')), cuoFilas: [...document.querySelectorAll('#view .cuo-blk .row-btn[data-id]')].map(b => ({ id: b.dataset.id, amt: T(b.querySelector('.amt')), sm: T(b.querySelector('small')) })), fin, sinFin: !!q('#view .rc-ruta.rc-sin-fin'), vista: T(q('#view .rc-ruta')) }; });
    L.anillo = await hoja('#totalCard [data-action=total]', () => { const T = s => s ? s.textContent.replace(/\s+/g, ' ').trim() : null, q = s => document.querySelector(s);
      const r = { centro: [...document.querySelectorAll('#ringC text')].map(T), filas: [...document.querySelectorAll('#sheet .ring-rows .row-btn')].map(b => ({ id: b.dataset.id, amt: T(b.querySelector('.amt')), sm: T(b.querySelector('small')) })), tot: T(q('#sheet .ring-total')), piezas: [] };
      if (typeof RING !== 'undefined' && RING && q('#ringC')) { RING.parts.forEach((p, k) => { ringPick(k); r.piezas.push({ ids: p.ids, centro: [...document.querySelectorAll('#ringC text')].map(T) }); ringPick(k); }); }
      return r; });
    // la hoja de cada deuda (hasta 8)
    const ids = (L.deudas.paradas || []).map(p => p.id).filter(Boolean);
    L.hojaDeuda = {};
    for (const id of ids.slice(0, +(process.env.MAXD || 8))) {
      L.hojaDeuda[id] = await hoja(`#view [data-action=dhist][data-id="${id}"]`, () => { const T = s => s ? s.textContent.replace(/\s+/g, ' ').trim() : null, q = s => document.querySelector(s);
        const runs = {}; document.querySelectorAll('#dvRows .runway').forEach(r => { runs[T(r.querySelector('span'))] = T(r.querySelector('strong')); });
        const keys = [...document.querySelectorAll('#sheetBody .mx-key')].map(k => [T(k.querySelector('span')), T(k.querySelector('strong'))]);
        const ex = [...document.querySelectorAll('#sheetBody .mx-runs .runway')].map(r => [T(r.querySelector('span')), T(r.querySelector('strong'))]);
        return { runs, pagaste: T(q('#dhHero .big')), keys, ex, filas: [...document.querySelectorAll('#dhList .row-btn')].map(r => { const a = r.querySelector('.amt'), c = a && a.cloneNode(true); if (c) c.querySelectorAll('small').forEach(x => x.remove()); return { amt: T(c), h: T(a && a.querySelector('small')), sm: T(r.querySelector('.name small')) }; }), texto: T(q('#sheetBody')).slice(0, 600) }; });
    }
    if (L.deudas.cuo && !(L.deudas.cuoFilas || []).length) L.cuotas = await hoja('#view [data-action=cuotas]', () => { const T = s => s ? s.textContent.replace(/\s+/g, ' ').trim() : null, q = s => document.querySelector(s);
      return { alMes: T(q('#cuoMes .num')), filas: [...document.querySelectorAll('#cuoList .row-btn')].map(r => ({ id: r.dataset.id, sm: T(r.querySelector('small')), amt: T(r.querySelector('.amt')) })) }; });
    // ---- Tu plata
    await tab('savings');
    L.plata = await pg.evaluate(() => { const T = s => s ? s.textContent.replace(/\s+/g, ' ').trim() : null, q = s => document.querySelector(s);
      return { queda: T(q('#view .cr-franja .big')), deudas: [...document.querySelectorAll('#payOrder [data-action=month]')].map(r => ({ sm: T(r.querySelector('small')), amt: T(r.querySelector('.nw')), ok: r.classList.contains('ok') })), salario: T(q('#payOrder [data-action=settings] .amt')), tot: T(q('#mnTot .amt')) }; });
    // ---- Progreso
    await tab('progress');
    L.prog = await pg.evaluate(() => { const T = s => s ? s.textContent.replace(/\s+/g, ' ').trim() : null, q = s => document.querySelector(s);
      return { horas: T(q('#jarHero .big')), horasSub: T(q('#jarHero p.body')), camino: T(q('#view [data-action=way] .val')), barra: (q('#view [data-action=way] .bar i') || {}).dataset ? q('#view [data-action=way] .bar i').dataset.w : null,
        int: T(q('#intCard .big')), ahorras: T(q('#intCard .runway strong')), intTxt: T(q('#intCard')),
        lista: [...document.querySelectorAll('#tuLista .tl-row')].map(r => ({ name: T(r.querySelector('.tl-name')), b: T(r.querySelector('.tl-cdi b')), mo: T(r.querySelector('.tl-mo')), txt: T(r) })),
        fondo: T(q('#fundTop .big')), faltan: T(q('#savNext .val')), pagos: T(q('#paysRow .val')), abbr: t('months_abbr') }; });
    L.camino = await hoja('#view [data-action=way]', () => { const T = s => s ? s.textContent.replace(/\s+/g, ' ').trim() : null; return { body: T(document.querySelector('#sheetBody p.body')), barra: (document.querySelector('#sheetBody .bar i') || { style: {} }).style.width }; });
    L.intereses = await hoja('#view [data-action=intereses]', () => { const T = s => s ? s.textContent.replace(/\s+/g, ' ').trim() : null, q = s => document.querySelector(s);
      return { hero: T(q('#intHero .big')), filas: [...document.querySelectorAll('#intRows .runway')].map(r => [T(r.querySelector('span')), T(r.querySelector('strong'))]), ahorras: T(q('#intSave .big')),
        cmp: [...document.querySelectorAll('#intCmp .runway')].map(r => ({ sub: T(r.querySelector('small')), amt: T(r.querySelector('strong')) })), texto: T(q('#sheetBody')).slice(0, 500) }; });
    L.sig = await hoja('#view [data-action=sav-next]', () => { const T = s => s ? s.textContent.replace(/\s+/g, ' ').trim() : null, q = s => document.querySelector(s);
      return { big: T(q('#sheetBody .big')), filas: [...document.querySelectorAll('#snRows .runway')].map(r => [T(r.querySelector('span')), T(r.querySelector('strong'))]) }; });
    L.historial = await hoja('#view [data-action=pays]', () => { const T = s => s ? s.textContent.replace(/\s+/g, ' ').trim() : null, q = s => document.querySelector(s);
      return { total: T(q('#paysHero .big')), keys: [...document.querySelectorAll('#sheetBody .mx-key')].map(k => [T(k.querySelector('span')), T(k.querySelector('strong'))]), ex: [...document.querySelectorAll('#sheetBody .mx-runs .runway')].map(r => [T(r.querySelector('span')), T(r.querySelector('strong'))]), filas: document.querySelectorAll('#paysList .row-btn').length }; });
    // verdad del motor (para separar «la pantalla miente» de «el motor dice otra cosa»)
    L.motor = await pg.evaluate(() => { const live = S.debts.filter(d => d.balance > .005); return { total: totalDebt(), hourly: hourly(), salary: S.salary, hours: S.hours, budget: S.budget, mins: mins(), live: live.length,
      hasCuo: S.debts.some(d => d.type === 'cuotas' && d.balance > .005), hot: S.debts.some(d => d.type !== 'cuotas' && d.balance > .005 && d.apr > 0), principal: principalPaid(), start: startingDebt(), way: wayPct(), hoursFloor: hoursFloor(), lang: S.lang,
      bal: Object.fromEntries(S.debts.map(d => [d.id, d.balance])), types: Object.fromEntries(S.debts.map(d => [d.id, d.type])), names: Object.fromEntries(S.debts.map(d => [d.id, d.name])), ym: localISO().slice(0, 7) }; });
    L.errores = errs.slice();
    // ---------- comparaciones ----------
    const dif = []; const cnt = out.cuentas;
    const cmp = (q, a, la, b, lb, tol) => { cnt[q] = (cnt[q] || 0) + 1; out.lugares[q] = [la, lb]; out.nulos = out.nulos || {}; out.tolUsada = out.tolUsada || {}; if (a == null || b == null || (typeof a === 'number' && isNaN(a)) || (typeof b === 'number' && isNaN(b))) { out.nulos[q] = (out.nulos[q] || 0) + 1; return; } if (a !== b) { out.tolUsada[q] = (out.tolUsada[q] || 0) + 1; out.ejTol = out.ejTol || []; if (out.ejTol.length < 30) out.ejTol.push({ seed, q, a, b, tol: tol || 0 }); } if (Math.abs(a - b) > (tol || 0)) dif.push({ q, [la]: a, [lb]: b }); };
    const M = L.motor, Dd = L.deudas;
    const tot = money(Dd.total);
    // 1 · deuda total
    const sumParadas = (Dd.paradas || []).reduce((s, p) => s + (money(p.amt) || 0), 0);
    if (Dd.paradas && Dd.paradas.length) cmp('deuda total: franja Deudas vs suma de paradas del camino + hoja «Tus cuotas»', tot, 'franja', sumParadas + (L.cuotas ? L.cuotas.filas.reduce((s, f) => s + (money(f.amt) || 0), 0) : (Dd.cuoFilas || []).reduce((s, f) => s + (money(f.amt) || 0), 0)), 'paradas', +(process.env.TOL0 ? 0 : Dd.paradas.length));
    if (L.anillo) { const c = (L.anillo.centro || []).map(money).find(x => x != null); const ct = c != null ? c : money(L.anillo.tot);
      cmp('deuda total: franja Deudas vs centro del anillo', tot, 'franja', ct, 'anillo');
      const sf = L.anillo.filas.reduce((s, f) => s + money(f.amt), 0); cmp('deuda total: centro del anillo vs suma de filas del anillo', ct, 'anillo', sf, 'filas', +(process.env.TOL0 ? 0 : L.anillo.filas.length));
      // horas del anillo vs Hoy
      const ha = (L.anillo.centro || []).map(hrsOf).find(x => x != null), hh = hrsOf(L.hoy.horas);
      if (ha != null && hh != null) { const d9 = M.hasCuo && M.hot; if (d9) { out.d9 = (out.d9 || 0) + 1; if (hh !== ha) out.d9dif = (out.d9dif || 0) + 1; const nc = S_nc(M); cmp('horas (D9, con cuotas): Hoy vs deuda sin cuotas ÷ (salario ÷ horas)', hh, 'hoy', Math.round(nc / M.hourly), 'cuenta'); } else cmp('horas: Hoy vs centro del anillo', hh, 'hoy', ha, 'anillo'); }
      // cada pedazo: centro = su fila
      for (const p of L.anillo.piezas || []) { const c2 = p.centro.map(money).find(x => x != null), s2 = p.ids.reduce((s, id) => s + (money((L.anillo.filas.find(f => f.id === id) || {}).amt) || 0), 0);
        cmp('pedazo del anillo: centro vs su(s) fila(s)', c2, 'centro', s2, 'filas', +(process.env.TOL0 ? 0 : p.ids.length)); }
      // filas del anillo vs paradas, por deuda
      for (const f of L.anillo.filas) { const p = (Dd.paradas || []).find(x => x.id === f.id); if (p) cmp('saldo de una deuda: anillo vs parada del camino', money(f.amt), 'anillo', money(p.amt), 'parada'); }
    }
    const hh = hrsOf(L.hoy.horas);
    if (hh != null && M.hourly > 0) { const base = (M.hasCuo && M.hot) ? 'sin' : 'con'; out.lugares['horas Hoy vs deuda que se ve ÷ (salario ÷ horas)'] = ['hoy', 'cuenta']; }
    // saldo de cada deuda: parada vs hoja de la deuda
    for (const id in L.hojaDeuda) { const h = L.hojaDeuda[id]; if (!h) continue; const p = Dd.paradas.find(x => x.id === id); const sal = Object.entries(h.runs).find(([k]) => /saldo|balance|te falta|left|falta/i.test(k || ''));
      if (p && sal) cmp('saldo de una deuda: parada vs hoja de la deuda', money(p.amt), 'parada', money(sal[1]), 'hoja');
      const tp = money(h.pagaste), ks = h.keys.map(k => money(k[1])).filter(x => x != null); if (tp != null && ks.length) cmp('hoja de la deuda: «Pagaste en total» vs suma de sus partes', tp, 'total', ks.reduce((a, b) => a + b, 0), 'partes', ks.length);
      const sumF = h.filas.reduce((s, f) => s + (money(f.amt) || 0), 0); if (tp != null && h.filas.length) cmp('hoja de la deuda: «Pagaste en total» vs suma de filas', tp, 'total', sumF, 'filas', h.filas.length);
      const hc = h.ex.find(e => /hora|hour/i.test(e[0] || '')), shf = h.filas.reduce((s, f) => s + (hrsOf(f.h) || 0), 0); if (hc && h.filas.length) cmp('hoja de la deuda: «Horas a casa» vs suma de horas de las filas', hrsOf(hc[1]), 'total', shf, 'filas');
    }
    // 2 · plan y pagos del mes
    const plan = money(Dd.plan); const brk = (Dd.brk || []).map(r => money(r[1]));
    if (brk.length === 2) cmp('Tu plan: pago al mes vs «Tus pagos» + «Lo de más»', plan, 'plan', brk[0] + brk[1], 'suma');
    if (L.mes) { const pp = money(L.mes.porPagar), pa = money(L.mes.pagaste) || 0, sf = L.mes.filas.reduce((s, f) => s + (money(f.amt) || 0), 0);
      if (!L.mes.filas.some(f => !f.done && f.st && /\d/.test(f.st))) cmp('Pagos de este mes: «Pagaste» vs suma de filas con ✓ (sin filas a medias)', pa, 'hero', L.mes.filas.filter(f => f.done).reduce((s, f) => s + (money(f.amt) || 0), 0), 'filas', L.mes.filas.length);
      for (const p of Dd.paradas || []) { if (!p.mes) continue; const f = L.mes.filas.find(x => x.id === p.id); if (f) cmp('lo de este mes de una deuda: parada del camino vs «Pagos de este mes»', money(p.mes), 'camino', money(f.amt), 'mes'); }
      const sumMes = (Dd.paradas || []).filter(p => p.mes).reduce((s, p) => s + money(p.mes), 0) + (Dd.cuo ? (L.mes.filas.filter(f => M.types[f.id] === 'cuotas').reduce((s, f) => s + money(f.amt), 0)) : 0);
      const pend = L.mes.filas.filter(f => !f.done).reduce((s, f) => s + (money(f.amt) || 0), 0);
      if (pp != null) cmp('Pagos de este mes: «Por pagar» vs suma de filas sin ✓', pp, 'hero', pend, 'filas');
      // Tu plata: Tus deudas
      const pz = (L.plata.deudas || []).filter(r => !r.ok).map(r => -money(r.amt)), ok = (L.plata.deudas || []).filter(r => r.ok).map(r => -money(r.amt));
      if (pz.length) cmp('por pagar este mes: Tu plata «Tus deudas» vs «Pagos de este mes»', pz[0], 'tuplata', pp, 'mes');
      if (ok.length) cmp('pagado este mes: Tu plata «Tus deudas ✓» vs «Pagos de este mes»', ok[0], 'tuplata', pa, 'mes');
      // Hoy: próximo pago
      const nx = money(L.hoy.next); if (nx != null && L.hoy.nextId) { const f = L.mes.filas.find(x => x.id === L.hoy.nextId); if (f) cmp('próximo pago: Hoy vs su fila en «Pagos de este mes»', nx, 'hoy', money(f.amt), 'mes'); }
      const dm = (L.hoy.door || '').match(/(\d+)/); if (dm) cmp('cuántos pagos del mes: botón de Hoy vs filas', +dm[1], 'hoy', L.mes.filas.length, 'filas');
    }
    // 3 · meses que faltan
    const fin = meses(Dd.fin), li = (L.prog.lista || []).map(r => meses(r.b)), maxLi = li.length ? Math.max(...li.filter(x => x != null)) : null;
    if (fin != null && maxLi != null) cmp('meses que faltan: Deudas «Terminás todo» vs la última de Tu lista', fin, 'deudas', maxLi, 'tulista');
    if (L.intereses && L.intereses.cmp[0]) { const mi = meses(L.intereses.cmp[0].sub); if (fin != null) cmp('meses que faltan: Deudas «Terminás todo» vs «Tus intereses» con tu plan', fin, 'deudas', mi, 'intereses'); }
    // Tu lista: «en N meses» vs su fecha (meses de calendario desde hoy)
    const abbr = (L.prog.abbr || '').split(',').map(s => s.trim().toLowerCase().replace(/\./g, ''));
    const now = new Date(FECHA); for (const r of L.prog.lista || []) { const m = (r.mo || '').toLowerCase().replace(/\./g, '').match(/([a-zñé]+)\s+(\d{4})/); if (!m) continue; const k = abbr.indexOf(m[1]); if (k < 0) continue;
      const [yy, mm0] = M.ym.split('-').map(Number), nCal = (+m[2] - yy) * 12 + k - (mm0 - 1); cmp('Tu lista: «en N meses» vs meses de calendario a su fecha', meses(r.b), 'N', nCal, 'fecha'); }
    // 4 · camino recorrido
    const wp = pctOf(L.prog.camino); if (L.camino) { const ws = pctOf(L.camino.body), mm = moneys(L.camino.body); cmp('Cuánto del camino llevás: Progreso vs la hoja', wp, 'progreso', ws, 'hoja');
      if (mm.length >= 2) { cmp('camino: «de ₡X» (deuda de partida) vs deuda total + pagado', mm[1], 'hoja', (tot || 0) + mm[0], 'suma', +(process.env.TOL0 ? 0 : 1));
        const ex = mm[1] > 0 ? (mm[1] && !(tot > 0) ? 100 : Math.min(99, Math.floor(mm[0] / mm[1] * 100 + 1e-9))) : 0; cmp('camino: % que se ve vs pagado ÷ partida hacia abajo (con lo que se ve)', ws, 'hoja', ex, 'cuenta');
        const hb = L.historial && L.historial.keys[0] ? money(L.historial.keys[0][1]) : null; if (hb != null) cmp('lo que bajó la deuda: hoja del camino vs Historial de pagos', mm[0], 'camino', hb, 'historial'); } }
    // 5 · horas a casa
    const hc = hrsOf(L.prog.horas), hsub = (L.hoy.horasSub || '').match(/([\d,]+)\s*h/);
    if (hsub) cmp('horas a casa: Progreso vs Hoy «N h menos»', hc, 'progreso', +hsub[1].replace(/,/g, ''), 'hoy');
    if (L.historial) { const he = L.historial.ex.find(e => /hora|hour/i.test(e[0] || '')); if (he) cmp('horas a casa: Progreso vs Historial de pagos', hc, 'progreso', hrsOf(he[1]), 'historial'); }
    // suma de hojas de deudas vs historial (solo si se leyeron todas)
    if (L.historial && ids.length && ids.length <= +(process.env.MAXD || 8) && Object.values(L.hojaDeuda).every(Boolean)) { const st = Object.values(L.hojaDeuda).reduce((s, h) => s + (money(h.pagaste) || 0), 0);
      const pagadas = new Set(Object.keys(M.bal)); if (ids.length === pagadas.size) cmp('pagado en total: Historial de pagos vs suma de hojas de deudas', money(L.historial.total), 'historial', st, 'hojas'); }
    // 6 · intereses
    if (L.intereses) { cmp('intereses de este año: Progreso vs hoja «Tus intereses»', money(L.prog.int), 'progreso', money(L.intereses.hero), 'hoja');
      const sf = L.intereses.filas.reduce((s, f) => s + (money(f[1]) || 0), 0); if (L.intereses.filas.length) cmp('intereses de este año: hoja vs suma por deuda', money(L.intereses.hero), 'hoja', sf, 'filas', +(process.env.TOL0 ? 0 : L.intereses.filas.length));
      cmp('te ahorrás: Progreso vs hoja «Tus intereses»', money(L.prog.ahorras), 'progreso', money(L.intereses.ahorras), 'hoja');
      if (L.intereses.cmp.length === 2) cmp('te ahorrás: hoja vs «Solo el mínimo» − «Con tu plan»', money(L.intereses.ahorras), 'ahorras', money(L.intereses.cmp[1].amt) - money(L.intereses.cmp[0].amt), 'resta', +(process.env.TOL0 ? 0 : 1)); }
    // 7 · ahorro de emergencia
    if (L.sig) { const fl = Object.fromEntries(L.sig.filas.map(([a, b]) => [a, b])); const ten = L.sig.filas[0] ? money(L.sig.filas[0][1]) : null, fal = L.sig.filas[1] ? money(L.sig.filas[1][1]) : null;
      cmp('ahorro: Progreso vs «Tenés hoy» de Siguiente paso', money(L.prog.fondo), 'progreso', ten, 'hoja');
      cmp('ahorro que falta: Progreso «faltan» vs hoja «Te faltan»', money(L.prog.faltan), 'progreso', fal, 'hoja');
      if (ten != null && fal != null) cmp('ahorro: meta vs tenés + faltan', money(L.sig.big), 'meta', ten + fal, 'suma', +(process.env.TOL0 ? 0 : 1)); }
    // 8 · compras a cuotas
    if (L.cuotas) { cmp('cuotas al mes: Deudas «Tus cuotas · ₡X» vs hoja «Al mes»', money(Dd.cuo), 'deudas', money(L.cuotas.alMes), 'hoja');
      const sc = L.cuotas.filas.reduce((s, f) => s + Math.min(money(f.sm) || 0, money(f.amt) || 0), 0); cmp('cuotas al mes: hoja «Al mes» vs suma de lo que cobra cada fila (cuota o saldo)', money(L.cuotas.alMes), 'hoja', sc, 'filas', +(process.env.TOL0 ? 0 : L.cuotas.filas.length));
      for (const f of L.cuotas.filas) { const p = L.anillo && L.anillo.filas.find(x => x.id === f.id); if (p) cmp('saldo de una compra a cuotas: hoja «Tus cuotas» vs anillo', money(f.amt), 'cuotas', money(p.amt), 'anillo'); } }
    out.casos.push({ seed, info, n: dif.length, errores: L.errores.length });
    if (L.errores.length) out.errores.push({ seed, e: L.errores });
    if (dif.length) { out.dif.push({ seed, info, dif, L, estado }); }
    if (process.env.LOG) console.log(seed, JSON.stringify(info), dif.length, L.errores.length);
    fs.appendFileSync(SALIDA + 'l', JSON.stringify({ seed, info, dif, errores: L.errores, cuentas: Object.assign({}, cnt), nulos: Object.assign({}, out.nulos), tolUsada: Object.assign({}, out.tolUsada), ejTol: (out.ejTol || []).filter(e => e.seed === seed), L: dif.length ? L : undefined, estado: dif.length ? estado : undefined }) + '\n');
  }
  fs.writeFileSync(SALIDA, JSON.stringify(out, null, 1));
  const porQ = {}; out.dif.forEach(c => c.dif.forEach(d => { porQ[d.q] = (porQ[d.q] || 0) + 1; }));
  console.log('casos', out.casos.length, 'con diferencias', out.dif.length, 'errores', out.errores.length); console.log(JSON.stringify(porQ, null, 1));
  console.log('comparaciones', Object.values(out.cuentas).reduce((a, b) => a + b, 0), 'tipos', Object.keys(out.cuentas).length);
  const tot = Object.values(out.cuentas).reduce((a, b) => a + b, 0), nul = Object.values(out.nulos || {}).reduce((a, b) => a + b, 0); console.log('REVISOR: comparaciones contadas', tot, 'con un lado nulo (no comparadas)', nul, 'reales', tot - nul); console.log('REVISOR nulos por tipo', JSON.stringify(out.nulos, null, 1)); console.log('REVISOR distintas escondidas por la tolerancia o no', JSON.stringify(out.tolUsada, null, 1)); console.log('REVISOR ejemplos', JSON.stringify(out.ejTol));
  await br.close();
}
main().catch(e => { console.error(e); process.exit(2); });
