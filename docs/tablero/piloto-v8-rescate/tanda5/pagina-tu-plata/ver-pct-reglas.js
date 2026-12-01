// Capturas para votar dos reglas del porcentaje de «Barritas con porcentaje» (cifra nueva). Uso: node ver-pct-reglas.js
// Caso «chico»: una fila con plata que hoy dice «0 %» (estado largo). Variantes: cero (como está), uno (mínimo «1 %» si hay plata), menos («<1 %»).
// Caso «pasado»: una fila mayor que lo que te llega (base con S.salary = 400000). Variantes: tope (como está: «100 %») y real (el porcentaje sin tope).
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const R = path.join(__dirname, '..', 'reacomodo-tu-plata'); const h = require(R + '/h');
const JS0 = fs.readFileSync(R + '/reac.js', 'utf8'), CSS = fs.readFileSync(R + '/reac.css', 'utf8');
const ANCLA = "pc.textContent = Math.round((a - de) * 100) + ' %'";
if (JS0.split(ANCLA).length !== 2) throw new Error('ancla del porcentaje no es única');
const V = { cero: ANCLA, tope: ANCLA,
  uno: "pc.textContent = ((a - de) > 0 ? Math.max(1, Math.round((a - de) * 100)) : 0) + ' %'",
  menos: "pc.textContent = ((a - de) > 0 && (a - de) < 0.005 ? '<1' : Math.round((a - de) * 100)) + ' %'",
  real: "pc.textContent = Math.round((x.a - x.de) / p.inc * 100) + ' %'",
  // como la app ya escribe porcentajes: t('way_pct') («36%», sin espacio) y t('tot_lt1') («menos de 1%») por debajo de 1 %, igual que el anillo de «Debés en total» (pctTxt)
  app: "{ const fr = (x.a - x.de) / p.inc, chico = fr > 0 && fr < 0.01; pc.textContent = chico ? t('tot_lt1') : t('way_pct', { pct: Math.round(fr * 100) }); if (chico) { pc.style.width = 'auto'; pc.style.whiteSpace = 'nowrap'; x.b.appendChild(pc); s.style.right = (Math.ceil(pc.getBoundingClientRect().width) + 8) + 'px'; } }",
  votado: "{ const fr = (x.a - x.de) / p.inc; pc.textContent = (fr > 0 && fr < 0.005 ? '<1' : Math.round(fr * 100)) + ' %'; }" };
const CASOS0 = [['chico', 'largo', null, ['cero', 'uno', 'menos']], ['pasado', 'base', () => { S.salary = 400000; save(true); render(); }, ['tope', 'real']],
  ['forma', 'largo', null, ['votado', 'app']], ['forma-base', 'base', null, ['votado', 'app']], ['forma-pasado', 'base', () => { S.salary = 400000; save(true); render(); }, ['votado', 'app']]];
const CASOS = process.env.CASOS ? CASOS0.filter(c => process.env.CASOS.split(',').includes(c[0])) : CASOS0;
(async () => { await h.servir(); const br = await chromium.launch(); const out = {};
  for (const [caso, st, fn, vars] of CASOS) for (const v of vars) {
    const [ctx, pg] = await h.nuevo(br, 440, 956, 'v8'); await h.estado(pg, st, 'light'); await h.capa(pg, null);
    await pg.evaluate(() => { S.debts.forEach(d => { if (/Popular/.test(d.name)) d.name = 'Préstamo personal'; }); save(true); });
    if (fn) await pg.evaluate(fn);
    await pg.evaluate(() => { document.documentElement.setAttribute('data-reac', 'barritas'); document.documentElement.setAttribute('data-reac-pct', '1'); });
    await pg.addStyleTag({ content: CSS }); await pg.addScriptTag({ content: JS0.replace(ANCLA, V[v]) });
    await pg.evaluate(() => { tab = 'savings'; render(); scrollTo(0, 0); }); await pg.waitForTimeout(1600);
    const d = await pg.evaluate(() => { const po = document.getElementById('payOrder'); if (!po) return null; po.scrollIntoView({ block: 'center' });
      return { filas: [...po.querySelectorAll(':scope > button.row-btn')].filter(b => b.checkVisibility()).map(b => [(b.querySelector('.name') || b).innerText.replace(/\s+/g, ' ').slice(0, 28), (b.querySelector('.amt') || {}).textContent, (b.querySelector('.reac-pct') || {}).textContent || null]), arriba: (document.querySelector('#view .cr-franja') || {}).innerText }; });
    await pg.waitForTimeout(500); console.log(caso, v, JSON.stringify(d));
    await pg.screenshot({ path: path.join(R, 'capturas', `pct-regla-${caso}-${v}-440-dia.png`), animations: 'disabled' });
    out[caso + '-' + v] = d; console.log('errores', pg._err.length, JSON.stringify(pg._err.slice(0, 2))); await ctx.close(); }
  await br.close(); process.exit(0); })();
