// spec 6v8.45 (20 nov): sin PRO. Lo que era del PRO es de todos y la palabra «PRO» no sale; y P178, la hoja «Lo básico hasta tu día de pago»
// sin grupos con el número y la barra. La escribió quien construye (la revisión independiente la hace Revisión).
// Qué mide, a 440, 390 y 320, de día y de noche, ES y EN:
//  A · siempre prendido: datos nuevos, quien lo apagó (S.proBeta = 1 y S.pro.on = false), apagado sin marca y un archivo con el PRO apagado
//      (restIn): después de render() el PRO está prendido; si estaba apagado, el recorrido de los grupos queda pendiente (S.proTour = 1).
//      En la bienvenida (nada guardado) se prende sin guardar y onbFinish() lo guarda prendido (Revisión 20 nov, H2; falla con 8c117ece).
//  B · sin «PRO»: en las cuatro pestañas y en las hojas «Lo básico» (la corta y la de los grupos) no se ve «PRO», «US$» ni «beta»;
//      Tu plata no tiene la fila pf-pro; la hoja corta sin lo básico no tiene la puerta a la hoja del PRO y con lo básico sí tiene «Presupuesto
//      por grupo ›» (bg-go, control); la clave pro_beta_free no está en ningún idioma.
//  C · P178: sin grupos, la hoja trae debajo del título el número = pfSigned(X), la línea bg_of / bg_over_of con money(M) y la barra con el ancho
//      bgPct(Sg, M), dentro de la hoja y sin cortar, antes de «Lo que anotaste» y de «Repartí…»; tres casos: nada anotado, anotado, te pasaste.
//      Control: con grupos, la hoja no trae el número (no cambia).
//  D · los grupos se alcanzan: «Repartí lo básico en grupos ›» de esa hoja abre «Cuánto va a cada grupo» con 5 nombres.
// Uso (desde pruebas/): NODE_PATH=$(npm root -g) node v8/sinpro.cjs · APP= otra index.html
//   MUTANTE=1 apaga la capa (window.__v8ProBeta = false) y MUTANTE=2 solo el número de P178 (window.__v8LoBasicoNum = false): las dos tienen que fallar.
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
const CHROME = process.env.CHROME || '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome';
const fallas = []; const cuenta = {}; let casos = 0;
const ok = (regla, c, m) => { casos++; cuenta[regla] = cuenta[regla] || [0, 0]; cuenta[regla][1]++; if (c) cuenta[regla][0]++; else fallas.push(regla + ' · ' + m); };

const VIS = () => {   // texto visible con «PRO», «US$» o «beta»
  const out = [], w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); let n;
  while ((n = w.nextNode())) {
    const v = n.nodeValue; if (!/\bPRO\b|US\$|\bbeta\b/i.test(v)) continue;
    const e = n.parentElement; if (!e || e.closest('script,style')) continue;
    const r = e.getBoundingClientRect(); if (r.width < 1 || r.height < 1) continue;
    let p = e, vis = true; while (p) { const s = getComputedStyle(p); if (s.display === 'none' || s.visibility === 'hidden' || +s.opacity === 0) { vis = false; break; } p = p.parentElement; }
    if (vis) out.push(v.trim().slice(0, 80));
  }
  return out;
};
const GRUPOS = () => { const e = S.essentials, ids = ['casa', 'comida', 'pasajes', 'familia', 'gustos'], par = [0.4, 0.25, 0.15, 0.1, 0.1];
  const a = ids.map((id, i) => Math.round(e * par[i])); a[0] += e - a.reduce((u, x) => u + x, 0);
  return ids.map((id, i) => ({ id, n: '', a: a[i], c: ['dorado', 'verde', 'celeste', 'rosado', 'violeta'][i] })); };

(async () => {
  if (!fs.existsSync(APP)) { console.log('no está ' + APP); process.exit(1); }
  const br = await chromium.launch({ executablePath: CHROME });
  const nueva = async (W, tema, lang) => {
    const ctx = await br.newContext({ serviceWorkers: 'block', viewport: { width: W, height: 900 }, colorScheme: tema }); const pg = await ctx.newPage();
    const err = []; pg.on('pageerror', e => err.push(String(e.message).slice(0, 160)));
    // spec 6v8.61 (P196): la hoja de lo básico sin grupos cambió arriba y abajo; esta prueba mide P178 de 6v8.45 con P196 apagada (la mide v8/cuenta196.cjs)
    if (process.env.CUENTA196 === '0') await pg.addInitScript(() => { window.__v8Cuenta196 = false; });   // desde el 24 nov (Revisión, punto 2) corre con la hoja real
    if (process.env.MUTANTE === '1') await pg.addInitScript(() => { window.__v8ProBeta = false; });
    if (process.env.MUTANTE === '2') await pg.addInitScript(() => { window.__v8LoBasicoNum = false; });
    await pg.clock.setFixedTime(new Date('2026-11-19T10:00:00-06:00'));
    await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof loadDemo === 'function' && typeof bgState === 'function');
    return { ctx, pg, err };
  };
  const prep = (pg, lang, tema, como) => pg.evaluate(([l, th, como, G]) => {
    loadDemo('base'); S.onboarded = true; S.toured = true; S.lang = l; S.theme = th; S.swHint = true;
    S.tips = { today: 1, debts: 1, savings: 1, money: 1, progress: 1, pro: 1 }; S.proTour = 2;
    const g = eval('(' + G + ')');
    if (como.apagado) { S.pro = { on: false, g: [], q: { on: false, a: 0 } }; if (como.marca) S.proBeta = 1; }
    if (como.grupos) proS().grp = g();
    if (como.gastos) proS().g.push(...como.gastos.map((x, i) => ({ id: 'sp' + i, d: localISO(), a: x[1], k: x[0], src: 'mano' })));
    if (como.ess0) S.essentials = 0;
    // 6v8.83 (Wil 25 nov 14:50:03Z, «El número grande es lo que falta»): en un mes que no alcanza la hoja dice «No alcanza por»; los casos que miden P178 y 6v8.61
    // («Te quedan») van con un mes que alcanza: el salario sube lo justo para que leftNow() quede en ₡100,000 o más (Revisión 2, 29 nov, 2.1)
    if (como.alcanza) { const f = leftNow(); if (f < 100000) S.salary = (S.salary || 0) + Math.ceil(100000 - f); }
    save(true); tab = 'savings'; render(); window.scrollTo(0, 0);
  }, [lang, tema, como, GRUPOS.toString()]);
  const quitarAviso = pg => pg.evaluate(() => { const t = document.getElementById('toast'); if (t) t.style.display = 'none'; });

  for (const lang of ['es', 'en']) for (const W of [440, 390, 320]) for (const tema of ['light', 'dark']) {
    const et = `${lang}_${W}_${tema}`;
    // ---- A · siempre prendido
    for (const [nom, como] of [['nuevo', {}], ['lo-apago', { apagado: 1, marca: 1 }], ['apagado-sin-marca', { apagado: 1 }]]) {
      const { ctx, pg, err } = await nueva(W, tema, lang);
      await pg.evaluate(([l, th]) => { loadDemo('base'); S.lang = l; S.theme = th; S.onboarded = true; S.toured = true; }, [lang, tema]);
      if (nom === 'nuevo') await pg.evaluate(() => { delete S.pro; delete S.proBeta; S.proTour = 0; save(true); render(); });
      else await pg.evaluate(m => { S.pro = { on: false, g: [], q: { on: false, a: 0 } }; if (m) S.proBeta = 1; else delete S.proBeta; S.proTour = 0; save(true); render(); }, !!como.marca);
      await pg.waitForTimeout(250);
      const r = await pg.evaluate(() => ({ on: proOn(), tour: S.proTour, guardado: (() => { try { const d = JSON.parse(localStorage.getItem(Object.keys(localStorage).find(k => /hc|home/i.test(k)) || 'x')); return d && d.pro ? d.pro.on : null; } catch (e) { return 'x'; } })() }));
      ok('A-siempre', r.on === true, `${et} ${nom}: el PRO no quedó prendido (${JSON.stringify(r)})`);
      ok('A-recorrido', r.tour === 1, `${et} ${nom}: el recorrido de los grupos no quedó pendiente (S.proTour ${r.tour})`);
      ok('A-consola', !err.length, `${et} ${nom}: errores ${JSON.stringify(err)}`);
      await ctx.close();
    }
    // A en la bienvenida (Revisión 20 nov, H2; v751 r2-08 caso 8): con nada guardado, la capa prende el PRO en S pero no guarda;
    // al terminar la bienvenida (onbFinish) queda guardado prendido.
    {
      const { ctx, pg, err } = await nueva(W, tema, lang);
      await pg.waitForTimeout(250);
      const r0 = await pg.evaluate(() => ({ onb: onb(), on: proOn(), guardado: !!localStorage.getItem(KEY) }));
      ok('A-bienvenida', r0.onb === true && r0.on === true && r0.guardado === false, `${et} bienvenida: ${JSON.stringify(r0)} (se esperaba onb, prendido y nada guardado)`);
      const r1 = await pg.evaluate(() => { onbFinish(); const d = JSON.parse(localStorage.getItem(KEY) || 'null'); return { on: d && d.pro ? d.pro.on : null, onb: d ? d.onboarded : null }; });
      ok('A-bienvenida', r1.on === true, `${et} al terminar la bienvenida: ${JSON.stringify(r1)} (se esperaba pro.on guardado en true)`);
      ok('A-consola', !err.length, `${et} bienvenida: errores ${JSON.stringify(err)}`);
      await ctx.close();
    }
    // A con un archivo de respaldo con el PRO apagado (lo que entra por restIn)
    {
      const { ctx, pg, err } = await nueva(W, tema, lang);
      const r = await pg.evaluate(([l, th]) => { loadDemo('base'); S.lang = l; S.theme = th; S.onboarded = true; S.toured = true;
        const d = JSON.parse(JSON.stringify(S)); d.pro = { on: false, g: [], q: { on: false, a: 0 } }; d.proBeta = 1;
        if (typeof restIn === 'function') { S = restIn(normPlan(Object.assign({}, d))); } else { S = d; }
        save(true); render(); return { on: proOn() }; }, [lang, tema]).catch(e => ({ error: String(e).slice(0, 120) }));
      await pg.waitForTimeout(250);
      const on = await pg.evaluate(() => proOn()).catch(() => null);
      ok('A-archivo', on === true, `${et} archivo: el PRO no quedó prendido (${JSON.stringify(r)}, después ${on})`);
      await ctx.close();
    }

    // ---- B · sin «PRO» en las pestañas y en las hojas
    {
      const { ctx, pg, err } = await nueva(W, tema, lang);
      await prep(pg, lang, tema, {}); await pg.waitForTimeout(400); await quitarAviso(pg);
      for (const tb of ['today', 'debts', 'savings', 'progress']) {
        await pg.evaluate(x => { tab = x; render(); window.scrollTo(0, 0); }, tb); await pg.waitForTimeout(350);
        const v = await pg.evaluate(VIS);
        ok('B-pestanas', v.length === 0, `${et} ${tb}: se ve ${JSON.stringify(v)}`);
      }
      await pg.evaluate(() => { tab = 'savings'; render(); }); await pg.waitForTimeout(300);
      const fila = await pg.evaluate(() => document.querySelectorAll('#view [data-action="pf-pro"]').length);
      ok('B-fila', fila === 0, `${et}: Tu plata tiene ${fila} fila(s) pf-pro`);
      // la hoja corta con lo básico: «Presupuesto por grupo ›» lleva a bg-go (control) y no hay pf-pro
      await pg.evaluate(() => shEss()); await pg.waitForTimeout(500);
      const h1 = await pg.evaluate(() => ({ go: !!document.querySelector('#sheetBody [data-action="bg-go"]'), pro: document.querySelectorAll('#sheetBody [data-action="pf-pro"]').length }));
      ok('B-hoja-corta', h1.go && h1.pro === 0, `${et}: hoja corta con lo básico ${JSON.stringify(h1)}`);
      ok('B-hoja-corta-texto', (await pg.evaluate(VIS)).length === 0, `${et}: la hoja corta muestra «PRO»`);
      await pg.evaluate(() => closeSheet(true)); await pg.waitForTimeout(300);
      // la hoja de los grupos (fila «Lo básico»)
      await pg.click('#view [data-action="ess"]'); await pg.waitForTimeout(700);
      const h2 = await pg.evaluate(() => ({ k: typeof SHCUR !== 'undefined' && SHCUR ? SHCUR.k : null, v: [] }));
      const v2 = await pg.evaluate(VIS);
      ok('B-hoja-grupos', h2.k === 'tpbg' && v2.length === 0, `${et}: hoja «Lo básico» k=${h2.k}, se ve ${JSON.stringify(v2)}`);
      const clave = await pg.evaluate(() => [Object.prototype.hasOwnProperty.call(I18N.es, 'pro_beta_free'), Object.prototype.hasOwnProperty.call(I18N.en, 'pro_beta_free')]);
      ok('B-clave', !clave[0] && !clave[1], `${et}: pro_beta_free sigue en el diccionario ${JSON.stringify(clave)}`);
      ok('B-consola', !err.length, `${et}: errores ${JSON.stringify(err)}`);
      await ctx.close();
    }
    // la hoja corta sin lo básico: sin puerta a la hoja del PRO
    {
      const { ctx, pg, err } = await nueva(W, tema, lang);
      await prep(pg, lang, tema, { ess0: 1 }); await pg.waitForTimeout(300);
      await pg.evaluate(() => shEss()); await pg.waitForTimeout(500);
      const h = await pg.evaluate(() => ({ listo: pfReady(), pro: document.querySelectorAll('#sheetBody [data-action="pf-pro"]').length, campo: !!document.querySelector('#sheetBody #eEss') }));
      ok('B-sin-lo-basico', h.listo === false && h.pro === 0 && h.campo, `${et}: hoja corta sin lo básico ${JSON.stringify(h)}`);
      ok('B-consola', !err.length, `${et}: errores ${JSON.stringify(err)}`);
      await ctx.close();
    }

    // ---- C · P178 y D · los grupos se alcanzan
    for (const [nom, como] of [['nada', {}], ['anotado', { alcanza: 1, gastos: [['casa', 90000], ['otros', 120000]] }], ['te-pasaste', { alcanza: 1, gastos: [['comida', 950000]] }], ['con-grupos', { grupos: 1, gastos: [['casa', 90000]] }]]) {
      const { ctx, pg, err } = await nueva(W, tema, lang);
      await prep(pg, lang, tema, como); await pg.waitForTimeout(400); await quitarAviso(pg);
      await pg.click('#view [data-action="ess"]'); await pg.waitForTimeout(800);
      const r = await pg.evaluate(() => {
        const B = bgState(), body = document.getElementById('sheetBody'), sh = document.getElementById('sheet'), w = body.querySelector('.tp-num');
        const R = { k: typeof SHCUR !== 'undefined' && SHCUR ? SHCUR.k : null, ok: B.ok, hay: !!w, alcanza: leftNow() > 0 };
        // 6v8.61 (P196, desde el 24 nov la hoja real): la línea dice los días hasta el pago y la barra llena con lo que queda (X ÷ M);
        // con CUENTA196=0 (la capa 88 apagada) se mide P178 de 6v8.45 como antes: «te quedan de {M}» y la barra con lo gastado (Sg ÷ M)
        const p196 = window.__v8Cuenta196 !== false, n = daysToPayday();
        R.esperado = { big: pfSigned(B.X),
          linea: p196 ? t(n === 1 ? 'bg_day1_left' : 'bg_days_left', { n, payday: ordDay(paydays().next.getDate()) }) : t(B.X < 0 ? 'bg_over_of' : 'bg_of', { amount: money(B.M) }),
          pct: p196 ? +(B.M > 0 ? Math.max(0, Math.min(100, B.X / B.M * 100)) : 0).toFixed(1) : +bgPct(B.Sg, B.M).toFixed(1) };
        if (w) {
          const big = w.querySelector('.big'), lin = w.querySelector('.money'), bar = w.querySelector('.bar'), i = bar && bar.querySelector('i');
          R.big = big && big.textContent.trim(); R.linea = lin && lin.textContent.trim();
          R.pct = bar && i ? +(i.getBoundingClientRect().width / bar.getBoundingClientRect().width * 100).toFixed(1) : null;
          const sr = sh.getBoundingClientRect(), dentro = el => { const q = el.getBoundingClientRect(); return q.width > 0 && q.left >= sr.left - .5 && q.right <= sr.right + .5 && q.right <= innerWidth + .5; };
          R.dentro = [big, lin, bar].every(e => e && dentro(e));
          R.sinCorte = [big, lin].every(e => e && e.scrollWidth <= e.clientWidth + 1);
          R.barraAlta = bar ? bar.getBoundingClientRect().height : 0;
          R.relleno = i ? getComputedStyle(i).backgroundColor : null; R.riel = bar ? getComputedStyle(bar).backgroundColor : null;
          const h3 = body.querySelector('h3'), sig = [...body.querySelectorAll('.tp-rows,.doors,button.row-btn')].find(e => !w.contains(e));
          R.orden = !!h3 && (h3.compareDocumentPosition(w) & 4) > 0 && (!sig || (w.compareDocumentPosition(sig) & 4) > 0);
        }
        R.reparti = !!body.querySelector('[data-tp-src*="bg-split"]');
        return R;
      });
      if (nom === 'con-grupos') {
        ok('C-control-grupos', r.k === 'tpbg' && r.ok === true && !r.hay, `${et}: con grupos la hoja cambió (${JSON.stringify(r)})`);
      } else {
        if (como.alcanza) ok('C-control-alcanza', r.alcanza === true, `${et} ${nom}: el mes de la prueba no alcanza (leftNow ≤ 0); 6v8.83 pide un mes que alcance`);
        ok('C-hay', r.k === 'tpbg' && r.ok === false && r.hay, `${et} ${nom}: la hoja sin grupos no trae el número (${JSON.stringify({ k: r.k, ok: r.ok, hay: r.hay })})`);
        if (r.hay) {
          ok('C-numero', r.big === r.esperado.big, `${et} ${nom}: número ${r.big}, esperado ${r.esperado.big}`);
          ok('C-linea', r.linea === r.esperado.linea, `${et} ${nom}: línea «${r.linea}», esperada «${r.esperado.linea}»`);
          ok('C-barra', r.pct != null && Math.abs(r.pct - r.esperado.pct) <= 1, `${et} ${nom}: barra ${r.pct} %, esperado ${r.esperado.pct} %`);
          ok('C-barra-se-ve', r.barraAlta >= 6 && r.relleno && r.relleno !== r.riel && r.relleno !== 'rgba(0, 0, 0, 0)', `${et} ${nom}: barra alta ${r.barraAlta}, relleno ${r.relleno}, riel ${r.riel}`);
          ok('C-dentro', r.dentro && r.sinCorte, `${et} ${nom}: fuera de la hoja o cortado (${r.dentro}, ${r.sinCorte})`);
          ok('C-orden', r.orden, `${et} ${nom}: no va entre el título y lo de abajo`);
        }
        // D · «Repartí lo básico en grupos ›» abre «Cuánto va a cada grupo»
        if (nom === 'nada') {
          ok('D-reparti', r.reparti, `${et}: la hoja no trae «Repartí lo básico en grupos ›»`);
          if (r.reparti) {
            await pg.click('#sheetBody [data-tp-src*="bg-split"]'); await pg.waitForTimeout(900);
            const n = await pg.evaluate(() => document.querySelectorAll('#sheetBody .bg-name').length);
            ok('D-grupos', n === 5, `${et}: «Repartí…» abrió una hoja con ${n} nombres de grupo`);
            ok('D-sin-pro', (await pg.evaluate(VIS)).length === 0, `${et}: la hoja de los grupos muestra «PRO»`);
          }
        }
      }
      ok('C-consola', !err.length, `${et} ${nom}: errores ${JSON.stringify(err)}`);
      await ctx.close();
    }
  }
  await br.close();
  for (const f of fallas.slice(0, 40)) console.log('  ' + f);
  if (fallas.length > 40) console.log(`  … y ${fallas.length - 40} más`);
  console.log('\nsinpro' + (process.env.MUTANTE ? ` [MUTANTE=${process.env.MUTANTE}]` : '') + (process.env.APP ? ` [APP=${process.env.APP}]` : '') + ': ' +
    Object.entries(cuenta).map(([k, v]) => `${k} ${v[0]} de ${v[1]}`).join(' · '));
  console.log(`${casos - fallas.length} de ${casos}`);
  process.exit(fallas.length ? 1 : 0);
})();
