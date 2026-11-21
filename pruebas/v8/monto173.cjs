// spec 6v8.53 (P173; Wil 21 nov 16:30:57Z, «Monto»): el rótulo de los campos de monto de la bienvenida (pasos 2, 3 y 4) y de
// Armá tu plan (pasos 2 y 3) dice a la vista solo «Monto» / «Amount», sin «(₡)»; el lector de pantalla sigue oyendo la moneda:
// el nombre accesible del campo (árbol de accesibilidad de Chromium, CDP) es «Monto (₡)» / «Amount ($)».
// Mide: el texto que se ve (sin lo que va en .sr), que la parte escondida mida 1 px y esté recortada, el nombre accesible,
// que el símbolo dentro del campo siga (6v8.38) y sin errores de consola. 5 pantallas × ES/EN × ₡/$ × 390 y 320, de día y de noche.
// MUTANTE=1: el rótulo de antes («Monto (₡)» a la vista) tiene que fallar. MUTANTE=2: el rótulo sin la moneda escondida
// (el lector la pierde) tiene que fallar. Sale con 1 si algo falla.
const { chromium } = require('playwright');
const path = require('path');
const APP = path.resolve(__dirname, '../../app/index.html');
const MUT = process.env.MUTANTE || '';
const PANT = [
  ['bienvenida-deuda', () => { onbStep = 2; renderOnb(); }, 'onbIn'],
  ['bienvenida-pago', () => { onbStep = 3; renderOnb(); }, 'onbIn'],
  ['bienvenida-salario', () => { onbStep = 4; renderOnb(); }, 'onbIn'],
  ['plan-2', () => { wizOpen(); wiz.step = 2; renderWiz(); }, 'wBudget'],
  ['plan-3', () => { wizOpen(); wiz.step = 3; renderWiz(); }, 'wFund'],
];
const R = {}; const fallas = []; let n = 0;
const ok = (k, c, d) => { R[k] = R[k] || [0, 0]; R[k][1]++; n++; if (c) R[k][0]++; else fallas.push(k + ': ' + d); };
(async () => {
  const br = await chromium.launch(process.env.CHROME ? { executablePath: process.env.CHROME } : {});
  for (const W of [390, 320]) for (const tema of ['light', 'dark']) for (const lang of ['es', 'en']) for (const cur of ['₡', '$']) {
    const ctx = await br.newContext({ serviceWorkers: 'block', viewport: { width: W, height: 844 }, colorScheme: tema === 'dark' ? 'dark' : 'light', timezoneId: 'America/Costa_Rica' });
    const pg = await ctx.newPage(); const err = [];
    pg.on('pageerror', e => err.push(String(e.message).slice(0, 160)));
    pg.on('console', m => { if (m.type() === 'error') err.push(m.text().slice(0, 160)); });
    await pg.clock.setFixedTime(new Date('2026-11-21T10:00:00-06:00'));
    await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof loadDemo === 'function');
    const cdp = await ctx.newCDPSession(pg);
    for (const [nom, abrir, id] of PANT) {
      const et = `${nom}_${W}_${tema}_${lang}_${cur === '₡' ? 'crc' : 'usd'}`;
      await pg.evaluate(([l, tm, c, plan]) => {
        if (typeof closeSheet === 'function' && document.querySelector('#sheet.open')) closeSheet(true);
        if (typeof wiz !== 'undefined' && wiz) { wiz = null; document.body.classList.remove('onb-mode'); }
        loadDemo('base'); S.demo = false; S.lang = l; S.theme = tm; S.cur = c; S.onboarded = plan; S.toured = true;
        S.tips = { today: 1, debts: 1, savings: 1, progress: 1 }; save(true); if (typeof applyTheme === 'function') applyTheme();
        if (plan) { tab = 'today'; render(); }
      }, [lang, tema, cur, nom.startsWith('plan')]);
      await pg.evaluate(abrir); await pg.waitForTimeout(450);
      if (MUT) await pg.evaluate(([m, i]) => { const lb = document.querySelector(`label[for="${i}"]`); const sr = lb && lb.querySelector('.sr');
        if (!sr) return; if (m === '1') sr.classList.remove('sr'); if (m === '2') sr.remove(); }, [MUT, id]);
      const L = await pg.evaluate(i => { const inp = document.getElementById(i); const lb = document.querySelector(`label[for="${i}"]`);
        if (!inp || !lb) return null; const cl = lb.cloneNode(true); cl.querySelectorAll('.sr').forEach(x => x.remove());
        const sr = lb.querySelector('.sr'); const r = sr ? sr.getBoundingClientRect() : null; const cs = sr ? getComputedStyle(sr) : null;
        const w = inp.closest('.mn-campo') || inp.parentElement; const sym = w ? w.querySelector('.mn-sym') : null;
        return { vis: cl.textContent.replace(/\s+/g, ' ').trim(), sr: sr ? sr.textContent : null, srW: r ? r.width : null, srClip: cs ? cs.clip : null,
          esperado: t('ob_amount'), sym: sym ? sym.textContent : null, symHid: sym ? sym.getAttribute('aria-hidden') : null, inView: inp.getBoundingClientRect().width > 0 };
      }, id);
      ok('pantalla abierta', !!L && L.inView, `${et}: no está el campo ${id}`); if (!L) continue;
      ok('a la vista solo «Monto»', L.vis === L.esperado && !/[(₡$]/.test(L.vis), `${et}: se ve «${L.vis}», espera «${L.esperado}»`);
      ok('la moneda va escondida en .sr', L.sr === ` (${cur})` && L.srW !== null && L.srW <= 1 && /rect\(0/.test(L.srClip || ''), `${et}: .sr=${JSON.stringify(L.sr)} ancho ${L.srW} clip ${L.srClip}`);
      ok('el símbolo sigue dentro del campo (6v8.38)', L.sym === cur && L.symHid === 'true', `${et}: símbolo ${L.sym} aria-hidden ${L.symHid}`);
      const doc = await cdp.send('DOM.getDocument', { depth: 0 });
      const q = await cdp.send('DOM.querySelector', { nodeId: doc.root.nodeId, selector: '#' + id });
      const ax = await cdp.send('Accessibility.getPartialAXTree', { nodeId: q.nodeId, fetchRelatives: false });
      const nm = ((ax.nodes || []).find(x => x.name) || {}).name; const nombre = nm ? String(nm.value).replace(/\s+/g, ' ').trim() : '';
      ok('el lector oye la moneda', nombre === `${L.esperado} (${cur})`, `${et}: nombre accesible «${nombre}»`);
    }
    ok('sin errores de consola', !err.length, `${W}_${tema}_${lang}_${cur}: ${err.slice(0, 2).join(' | ')}`);
    await ctx.close();
  }
  await br.close();
  const tot = Object.values(R).reduce((a, b) => a + b[0], 0);
  const out = { total: `${tot} de ${n}`, reglas: Object.fromEntries(Object.entries(R).map(([k, v]) => [k, `${v[0]} de ${v[1]}`])), fallas: fallas.slice(0, 12), mutante: MUT || null };
  console.log(JSON.stringify(out, null, 1)); process.exit(fallas.length ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
