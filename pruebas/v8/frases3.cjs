// spec 6v8.76 (frases, tercera tanda de Diseño; Wil 24 nov 19:00:47Z, «Los tres cambios», decisión cmsg_0133ZathTTJuAGqCPyYETvPGPkMUWLRqZQfoFM7B69Gw2e):
// 24 claves cambian (14 del paso 4 sin «Empezar por»; 7 avisos de Tu plan sin el monto repetido; «quien te prestó» en vez de «el banco») y ninguna más.
// A · el diccionario: con la capa 99b las 24 claves dicen letra por letra es_nueva / en_nueva de la maqueta; con la capa apagada (window.__v8Frases3 = false)
//     dicen es_antes / en_antes; todas las demás claves iguales con y sin la capa (plan_budget_min y plan_budget_min_cuo entre ellas).
// B · en la pantalla, por los toques: Deudas › el aviso de Tu plan (los 7 avisos y los dos de control); Deudas › «Revisar mi plan paso a paso» (o «Empezar») › «Siguiente» o «Atrás»
//     hasta el paso 3 (wz3_gap_tight) o el paso 4 (variantes _cuo, _onb, _cuo_onb, aval_onb, first_cuo); Deudas › «¿Y si…?» › «Me quedo sin ingreso»
//     (wi_job_t con ahorro, wi_job_zero sin ahorro). La frase que sale es t(clave, sus datos) entera, sin llaves; con la capa su texto es el nuevo de la maqueta y con
//     la capa apagada el de antes, y la frase en pantalla cambia; nada fuera de la pantalla. No todas las 24 se ven en pantalla (las variantes _costs, _cheaper y first_onb dependen de
//     montos): esas se miden solo en A.
// Datos: los de pruebas/galeria-v8/datos (solo se leen), armados como la maqueta de Diseño (tanda3/maqueta3/f5.cjs y f5m.cjs). 440 y 320, día y noche, ES y EN.
// Uso, desde pruebas/: CHROME=… NODE_PATH=$(npm root -g) node v8/frases3.cjs   (APP=otra/index.html; MAQ=carpeta de la maqueta; SOLO=paso4 corre los casos de B con ese nombre). MUTANTE=1 la capa apagada: tiene que fallar.
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
const MAQ = process.env.MAQ || '/mnt/project-files/diseno/v8-piloto/semana-16nov/frases/tanda3/maqueta3';
const GAL = path.join(__dirname, '..', 'galeria-v8', 'datos');
const MUT = process.env.MUTANTE || '';
const fallas = []; let casos = 0; const ok = (c, m) => { casos++; if (!c) fallas.push(m); };
const PROP = JSON.parse(fs.readFileSync(path.join(MAQ, 'prop.json'), 'utf8')), MB = JSON.parse(fs.readFileSync(path.join(MAQ, 'monto-banco.json'), 'utf8'));
const T3 = {}; for (const [k, v] of Object.entries(PROP)) if (v.cambia === true) T3[k] = v;
for (const [k, v] of Object.entries(MB)) if (v.propuesta === true || ['wz3_gap_tight', 'wi_job_t', 'wi_job_zero'].includes(k)) T3[k] = v;
const CLAVES = Object.keys(T3);
const lee = n => JSON.parse(fs.readFileSync(path.join(GAL, n + '.json'), 'utf8')).S, cp = o => JSON.parse(JSON.stringify(o));
const REFRI = { id: 'q1', name: 'Refri', type: 'cuotas', balance: 245000, apr: 0, min: 35000, due: 5, ins: 0 };
const ONB = { id: 'ob1', name: 'Todas mis deudas', type: 'loan', onb: true, balance: 2500000, apr: 20, aprAssumed: true, min: 120000, due: 15, ins: 0, color: 0 };
const una = (d, budget) => { const s = lee('pro'); s.debts = [d]; s.payments = []; s.budget = budget; return s; };
const bienvenida = extra => { const s = lee('dos-caminos'); s.debts = [cp(ONB), ...s.debts.slice(0, 2), ...(extra || [])]; s.payments = []; s.planDone = false; s.onboarded = true; return s; };
// [datos, dónde, clave que tiene que salir]; una clave fuera de las 24 es control: la frase igual con y sin la capa
const CASOS = {
  'crece': [() => una({ id: 't1', name: 'Tarjeta', type: 'card', balance: 4000000, apr: 36, min: 100000, due: 5, ins: 0 }, 100000), 'deudas', /^plan_under$/],
  'no-baja': [() => una({ id: 't1', name: 'Tarjeta', type: 'card', balance: 4000000, apr: 36, min: 100000, due: 5, ins: 0 }, 120000), 'deudas', /^plan_eq$/],
  'no-baja-poliza': [() => una({ id: 'l1', name: 'Préstamo personal', type: 'loan', balance: 9000000, apr: 20, min: 168000, due: 15, ins: 18000 }, 168000), 'deudas', /^plan_eq_ins$/],
  'crece-poliza': [() => una({ id: 'l1', name: 'Préstamo personal', type: 'loan', balance: 9000000, apr: 20, min: 150000, due: 15, ins: 18000 }, 150000), 'deudas', /^plan_under_ins$/],
  'faltan': [() => { const s = lee('pro'); s.budget = 400000; return s; }, 'deudas', /^plan_budget_short$/],
  'faltan-tarjeta': [() => una({ id: 't1', name: 'Tarjeta', type: 'card', balance: 620000, apr: 36, min: 55500, due: 5, ins: 0 }, 40000), 'deudas', /^plan_budget_short_one_card$/],
  'faltan-prestamo': [() => una({ id: 'l1', name: 'Préstamo personal', type: 'loan', balance: 620000, apr: 20, min: 55500, due: 15, ins: 0 }, 40000), 'deudas', /^plan_budget_short_one_loan$/],
  'justo (control)': [() => { const s = lee('pro'); s.budget = 435500; return s; }, 'deudas', /^plan_budget_min$/],
  'justo-cuotas (control)': [() => una(cp(REFRI), 35000), 'deudas', /^plan_budget_min_cuo$/],
  'paso4-cuotas': [() => { const s = lee('dos-caminos'); s.debts.push(cp(REFRI)); return s; }, 4, /^wz4_why_snow(_costs|_cheaper)?_cuo$/],
  'paso4-anotaste (control)': [() => bienvenida(), 4, /^wz4_why_equal_onb$/],   // con estos datos sale «Da casi igual…», que no cambia
  'paso4-anotaste-cuotas': [() => bienvenida([cp(REFRI)]), 4, /^wz4_why_snow(_costs|_cheaper)?_cuo_onb$/],
  'paso4-anotaste-cara': [() => { const s = bienvenida(); s.planDone = true; s.method = 'avalanche'; return s; }, 4, /^wz4_why_aval(_costs)?_onb$/],
  'paso4-cuotas-primera': [() => { const s = lee('pro'); s.debts = [{ id: 'a', name: 'Tarjeta chica', type: 'card', balance: 100000, apr: 45, min: 6000, due: 5, ins: 0 }, { id: 'b', name: 'Préstamo', type: 'loan', balance: 600000, apr: 20, min: 25000, due: 15, ins: 0 },
    { id: 'c', name: 'Zapatos', type: 'cuotas', balance: 30000, apr: 0, min: 10000, due: 20, ins: 0 }]; s.payments = []; s.budget = 100000; return s; }, 4, /^wz4_why_first_cuo$/],   // como v727test c6
  'paso3-no-alcanza': [() => lee('no-alcanza'), 3, /^wz3_gap_tight$/],
  'ysi-sin-ingreso': [() => { const s = lee('pro'); s.fund = Object.assign({}, s.fund, { balance: Math.max(300000, (s.fund && s.fund.balance) || 0) }); return s; }, 'job', /^wi_job_t$/],
  'ysi-sin-ingreso-sin-ahorro': [() => { const s = lee('pro'); s.fund = Object.assign({}, s.fund, { balance: 0, log: [] }); return s; }, 'job', /^wi_job_zero$/] };

async function abrir(br, { W, tema, lang, off, datos }) {
  const d = datos(); d.lang = lang; d.theme = tema;
  const ctx = await br.newContext({ viewport: { width: W, height: W === 320 ? 568 : 956 }, colorScheme: tema, serviceWorkers: 'block', reducedMotion: 'reduce', locale: 'es-CR', timezoneId: 'America/Costa_Rica' });
  await ctx.addInitScript(({ v, off }) => { if (!sessionStorage.getItem('f')) { sessionStorage.setItem('f', '1'); localStorage.clear(); localStorage.setItem('homecoming.v7.proto', v); } if (off) window.__v8Frases3 = false; },
    { v: JSON.stringify(d), off });
  const pg = await ctx.newPage(); pg._err = []; pg.on('pageerror', e => pg._err.push(String(e).slice(0, 200))); pg.on('console', m => { if (m.type() === 'error') pg._err.push(m.text().slice(0, 200)); });
  await pg.clock.setFixedTime(new Date('2026-11-11T10:00:00-06:00'));
  await pg.goto('file://' + APP); await pg.waitForTimeout(1200); await pg.addStyleTag({ content: '#toast{display:none!important}' });
  await pg.evaluate(() => { window.__ks = []; const t0 = window.t; window.t = function (k, v) { const r = t0(k, v); if (/^(wz4_why|wz3_gap|wi_job|plan_(under|eq|budget))/.test(k)) window.__ks.push([k, v, r]); return r; }; });
  const saltar = async () => { for (let i = 0; i < 4; i++) { const sk = pg.locator('[data-action="tour-skip"]').filter({ visible: true }); if (!(await sk.count())) break; await sk.first().click(); await pg.waitForTimeout(700); } };
  await saltar(); await pg.locator('nav [data-action=tab][data-tab=debts]').first().click(); await pg.waitForTimeout(900); await saltar();
  pg._saltar = saltar; return pg;
}
async function ir(pg, donde) {
  if (donde === 'deudas') return true;
  if (donde === 'job') {
    const w = pg.locator('#view [data-action=whatif]').filter({ visible: true }); if (!(await w.count())) return false;
    await w.first().scrollIntoViewIfNeeded(); await w.first().click(); await pg.waitForTimeout(800);
    const j = pg.locator('#sheet [data-action=whatif][data-k=job]'); if (!(await j.count())) return false; await j.click(); await pg.waitForTimeout(800); return true; }
  const o = pg.locator('#view [data-action=wiz-open]').filter({ visible: true }); if (!(await o.count())) return false;
  await o.first().scrollIntoViewIfNeeded(); await o.first().click(); await pg.waitForTimeout(900); await pg._saltar();
  for (let i = 0; i < 8; i++) { const st = await pg.evaluate(() => typeof wiz !== 'undefined' && wiz ? wiz.step : null); if (st === donde) return true; if (st === null) return false;
    const n = pg.locator(`#view [data-action=${st > donde ? 'wiz-back' : 'wiz-next'}]`).filter({ visible: true }); if (!(await n.count())) return false; await n.first().click(); await pg.waitForTimeout(800); }
  return false;
}
const LEER = re => { const R = new RegExp(re); const hechas = window.__ks.filter(x => R.test(x[0])); const u = hechas[hechas.length - 1]; if (!u) return { k: null };
  const d = document.createElement('div'); d.innerHTML = u[2]; const esperado = d.textContent.replace(/\s+/g, ' ').trim();
  const vis = e => e.checkVisibility && e.checkVisibility() && e.getBoundingClientRect().height > 0;
  const el = [...document.querySelectorAll('#view p, #view div, #sheet p, #sheet div')].filter(vis).filter(e => e.innerText.replace(/\s+/g, ' ').trim().includes(esperado)).sort((a, b) => a.innerText.length - b.innerText.length)[0];
  const r = el && el.getBoundingClientRect();
  return { k: u[0], tpl: (I18N[S.lang] || {})[u[0]], esperado, seVe: !!el, llaves: /[{}]/.test(esperado), dentro: !!r && r.left >= -0.5 && r.right <= innerWidth + 0.5, sw: document.documentElement.scrollWidth, vw: innerWidth };
};
const DIC = () => JSON.stringify([I18N.es, I18N.en]);

(async () => {
  const br = await chromium.launch({ executablePath: process.env.CHROME || undefined });
  ok(CLAVES.length === 24 && !CLAVES.includes('plan_budget_min') && !CLAVES.includes('plan_budget_min_cuo'), `la maqueta no da 24 claves: ${CLAVES.length}`);
  // A · el diccionario
  for (const lang of ['es', 'en']) {
    const datos = () => lee('pro');
    const ref = await abrir(br, { W: 390, tema: 'light', lang, off: true, datos }), pg = await abrir(br, { W: 390, tema: 'light', lang, off: MUT === '1', datos });
    const [aes, aen] = JSON.parse(await ref.evaluate(DIC)), [bes, ben] = JSON.parse(await pg.evaluate(DIC));
    if (lang === 'es') {
      for (const k of CLAVES) { const v = T3[k];
        ok(bes[k] === v.es_nueva && ben[k] === v.en_nueva, `A ${k}: con la capa no dice el texto nuevo («${(bes[k] || '').slice(0, 70)}»)`);
        ok(aes[k] === v.es_antes && aen[k] === v.en_antes, `A ${k}: con la capa apagada no dice el de antes`);
        ok(v.es_nueva !== v.es_antes || v.en_nueva !== v.en_antes, `A ${k}: la maqueta no cambia nada`); }
      const otras = (x, y) => Object.keys(Object.assign({}, x, y)).filter(k => !CLAVES.includes(k) && x[k] !== y[k]);
      const d1 = otras(aes, bes), d2 = otras(aen, ben);
      ok(d1.length === 0 && d2.length === 0, `A: cambian otras claves ${d1.concat(d2).slice(0, 6).join(', ')}`);
      ok(bes.plan_budget_min === aes.plan_budget_min && bes.plan_budget_min_cuo === aes.plan_budget_min_cuo && ben.plan_budget_min === aen.plan_budget_min, 'A: plan_budget_min cambió');
    }
    ok(ref._err.length === 0 && pg._err.length === 0, `A ${lang}: consola ${ref._err.concat(pg._err).slice(0, 2).join(' / ')}`);
    await ref.context().close(); await pg.context().close();
  }
  // B · en la pantalla
  const G = [[440, 'dark', 'es'], [440, 'light', 'en'], [320, 'dark', 'es'], [320, 'light', 'en']];
  for (const [W, tema, lang] of G) for (const [nom, [datos, donde, re]] of Object.entries(CASOS).filter(([n]) => !process.env.SOLO || n.includes(process.env.SOLO))) {
    const k = `B ${W} ${tema} ${lang} ${nom}`;
    const ref = await abrir(br, { W, tema, lang, off: true, datos }), pg = await abrir(br, { W, tema, lang, off: MUT === '1', datos });
    const ia = await ir(ref, donde), ib = await ir(pg, donde); ok(ia && ib, `${k}: no se llegó por los toques (${ia}/${ib})`);
    const a = await ref.evaluate(LEER, re.source), b = await pg.evaluate(LEER, re.source);
    ok(!!b.k && b.k === a.k, `${k}: la frase no sale o cambia de clave (${b.k} / ${a.k})`);
    if (b.k && a.k) {
      ok(b.seVe && a.seVe && !b.llaves, `${k}: la frase no está entera en la pantalla «${b.esperado.slice(0, 80)}»`);
      ok(b.dentro && b.sw <= b.vw, `${k}: se sale de la pantalla`);
      if (T3[b.k]) {
        ok(b.tpl === T3[b.k][lang + '_nueva'], `${k}: ${b.k} con la capa no es el texto nuevo de la maqueta`);
        ok(a.tpl === T3[b.k][lang + '_antes'], `${k}: control, ${a.k} con la capa apagada no es el texto de antes`);
        ok(b.esperado !== a.esperado, `${k}: la frase en pantalla no cambió`);
      } else ok(b.esperado === a.esperado, `${k}: control, la frase cambió: «${b.esperado.slice(0, 80)}» contra «${a.esperado.slice(0, 80)}»`);
    }
    ok(ref._err.length === 0 && pg._err.length === 0, `${k}: consola ${ref._err.concat(pg._err).slice(0, 2).join(' / ')}`);
    await ref.context().close(); await pg.context().close();
  }
  await br.close();
  console.log(`${casos - fallas.length} de ${casos} comprobaciones pasan` + (MUT ? ` (MUTANTE=${MUT})` : ''));
  fallas.slice(0, 25).forEach(f => console.log(' - ' + f)); process.exit(fallas.length ? 1 : 0);
})().catch(e => { console.log('ERR', String(e && e.stack || e).slice(0, 700)); process.exit(1); });
