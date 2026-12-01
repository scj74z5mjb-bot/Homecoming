// spec 6v8.56 (P141, persona nueva punto 5) · la deuda de la bienvenida «sin día» hasta que la persona guarda su día. Sale con 1 si algo falla.
// Persona nueva por onbFinish() el 23 nov 2026 (reloj fijo, hora de Costa Rica), con día de pago 30 y con día de pago 15; 440 y 320, ES y EN.
// Mide: a. Hoy, la tarjeta del próximo pago trae el nombre y no «Toca/Tocaba pagar el 15…»; su cifra igual que con la capa apagada;
//  b. Deudas, la fila de la deuda sin «toca pagar el 15» ni un « · » colgando; su cifra igual que con la capa apagada;
//  c. «Pagos de este mes» (con una deuda de control) sin «toca pagar el 15» en su fila; la de control con el suyo;
//  d. «Cuánto va a cada deuda este mes» (#splitCard) igual: sin el 15 en su fila, la de control con su día;
//  e. el .ics sin evento de esa deuda; con el del día de pago y el de la de control;
//  f. su hoja: el campo del día vacío; guardar sin tocarlo deja due 15 sin dueOk; elegir 20 y guardar pone dueOk y sale «toca pagar el 20» en Deudas;
//  g. con su pago del mes anotado sale «pagado el …»; h. sin errores de consola;
//  i. la hoja del color (su hoja › «Color»): la tarjeta de muestra sin «toca pagar el 15» (6v8.56 punto 8);
//  j. «¿Ya pagaste?»: la tarjeta de Hoy (si sale) y su hoja sin la fecha del 15 en su fila (6v8.56 punto 9).
// Uso (desde pruebas/): node v8/dia15.cjs   (APP=ruta; MUTANTE=1 apaga la capa → tiene que fallar)
const { chromium } = require('playwright'); const path = require('path');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
const MUT = process.env.MUTANTE === '1';
(async () => { const br = await chromium.launch({ executablePath: process.env.CHROME || undefined }); const fallas = []; let comprob = 0;
  const ok = (c, m) => { comprob++; if (!c) fallas.push(m); };
  const nueva = async (w, lang, dia, apagada) => {
    const ctx = await br.newContext({ viewport: { width: w, height: w === 320 ? 568 : 956 }, serviceWorkers: 'block' }); const pg = await ctx.newPage(); pg.__err = [];
    pg.on('pageerror', e => pg.__err.push(String(e.message).slice(0, 150))); pg.on('console', m => { if (m.type() === 'error' && !/favicon/.test(m.text())) pg.__err.push(m.text().slice(0, 150)); });
    await pg.addInitScript(() => { const F = new Date('2026-11-23T12:00:00-06:00').getTime(), O = Date; class D extends O { constructor(...a) { super(...(a.length ? a : [F])); } static now() { return F; } } window.Date = D; });
    if (MUT || apagada) await pg.addInitScript(() => { window.__v8SinDia = false; });
    await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof onbFinish === 'function', null, { timeout: 20000 });
    await pg.evaluate(([lang, dia]) => { S.lang = lang; onbData.debt = 570000; onbData.pay = 50000; onbData.sal = 520000; onbData.hw = 40; onbData.day = String(dia); onbData.name = 'Dani'; onbFinish(); }, [lang, dia]);
    await pg.waitForTimeout(900);
    await pg.evaluate(() => { try { if (typeof tourEnd === 'function') tourEnd(); } catch (e) {} S.toured = true; save(); render(); }); await pg.waitForTimeout(500);
    return [ctx, pg]; };
  const ir = (pg, tb) => pg.evaluate(tb => { tab = tb; render(); }, tb).then(() => pg.waitForTimeout(400));
  const LEE = () => { const D = S.debts.find(d => isOnbDebt(d)); const mo = monthName(today().getMonth());
    const f15 = [t('focus_body', { date: t('date_dm', { day: ordDay(15), month: mo }) }), t('focus_body_late', { date: t('date_dm', { day: ordDay(15), month: mo }) })];
    const fc = document.querySelector('#view .focus-card'); const lin = fc && fc.querySelector('.linea');
    return { id: D && D.id, name: D && D.name, due: D && D.due, dueOk: D && D.dueOk, f15, d15: t('due_past', { day: ordDay(15) }), o15: t('due_past', { day: ordDay(15) }),   // 6v8.86 punto 2 (T1, K151): el reloj va fijo en el 23 y el 15, el 10 y el 20 ya pasaron: la app dice due_past («tocaba pagar el N»), no «toca pagar»
   
      linea: lin ? lin.innerText.replace(/\s+/g, ' ').trim() : null, big: fc ? (fc.querySelector('.big') || {}).textContent : null }; };
  const fila = (pg, id) => pg.evaluate(id => { const b = document.querySelector(`#view [data-action=dhist][data-id="${id}"]`); return b ? { t: b.innerText.replace(/\s+/g, ' ').trim(), amt: (b.querySelector('.amt') || {}).textContent } : null; }, id);
  const casos = [[440, 'es', 30], [320, 'es', 30], [440, 'en', 30], [320, 'en', 30], [440, 'es', 15]];
  for (const [w, lang, dia] of casos) { const k = `${w} ${lang} pago ${dia}`; const [ctx, pg] = await nueva(w, lang, dia); try {
      // a. Hoy
      const L = await pg.evaluate(LEE); ok(!!L.id && L.due === 15, `${k}: no está la deuda de la bienvenida con due 15 (${JSON.stringify([L.id, L.due])})`);
      ok(L.linea && L.linea.includes(L.name), `${k}: Hoy no trae el nombre (${L.linea})`);
      ok(L.linea && !L.f15.some(x => L.linea.includes(x)), `${k}: Hoy dice el 15: «${L.linea}»`);
      // b. Deudas
      await ir(pg, 'debts'); const F = await fila(pg, L.id); ok(!!F, `${k}: no está su fila en Deudas`);
      if (F) { ok(!F.t.includes(L.d15), `${k}: Deudas dice «${L.d15}»: ${F.t}`); ok(!/·\s*$/.test(F.t.replace(F.amt || '', '').trim()) && !/· ?[₡$]/.test(F.t), `${k}: Deudas con « · » colgando: ${F.t}`); }
      // cifras contra la capa apagada
      const [c2, p2] = await nueva(w, lang, dia, true); const L2 = await p2.evaluate(LEE); await ir(p2, 'debts'); const F2 = await fila(p2, L2.id);
      ok(L.big === L2.big, `${k}: la cifra de Hoy cambia (${L.big} / ${L2.big})`); ok(F && F2 && F.amt === F2.amt, `${k}: la cifra de Deudas cambia`);
      if (!MUT) ok(L2.linea && L2.f15.some(x => L2.linea.includes(x)), `${k}: control: con la capa apagada Hoy no decía el 15 (la prueba no mide nada)`);
      // i. la hoja del color (su hoja › «Color»): la tarjeta de muestra sin «toca pagar el 15» (Revisión, galería del 25 nov, A1)
      const color = async (p, id) => { await p.evaluate(id => { closeSheet(true); shHist(id); }, id); await p.waitForTimeout(400);
        const b = await p.$('#sheet.open [data-action=dcol]'); if (!b) return null; await b.click(); await p.waitForTimeout(400);
        return p.evaluate(() => { const e = document.querySelector('#sheet.open .dc-prev .dcar-sub'); return e ? e.textContent : null; }); };
      const C1 = await color(pg, L.id), C2 = await color(p2, L2.id);
      ok(C1 !== null, `${k}: no llegué a la hoja del color por su hoja`); ok(C1 !== null && !C1.includes(L.d15), `${k}: la hoja del color dice «${C1}»`);
      if (!MUT) ok(C2 !== null && C2.includes(L.d15), `${k}: control: con la capa apagada la hoja del color no decía el 15 («${C2}»)`);
      await pg.evaluate(() => closeSheet(true)); await pg.waitForTimeout(300);
      // j. «¿Ya pagaste?» (6bo): en la tarjeta de Hoy (si sale) y en su hoja, su fila sin la fecha del 15 (6v8.56 punto 9; Revisión, A1b)
      const yp = async p => { await ir(p, 'today'); const card = await p.evaluate(id => { const e = document.querySelector(`#view [data-yp-row="${id}"] [data-yp-d]`); return e ? e.textContent : null; }, (await p.evaluate(LEE)).id);
        await p.evaluate(() => shYp()); await p.waitForTimeout(400);
        const hoja = await p.evaluate(id => { const e = document.querySelector(`#sheet.open #payList .mp-row[data-id="${id}"] .mp-l small`); return e ? e.textContent : null; }, (await p.evaluate(LEE)).id);
        await p.evaluate(() => closeSheet(true)); await p.waitForTimeout(300); return { card, hoja }; };
      const mo15 = await pg.evaluate(() => t('date_dm', { day: ordDay(15), month: monthName(today().getMonth()) }));
      const Y1 = await yp(pg), Y2 = await yp(p2);
      if (Y2.hoja !== null || Y1.hoja !== null) {
        ok(Y1.hoja !== null && !Y1.hoja.includes(mo15), `${k}: «¿Ya pagaste?» dice la fecha del 15 en su fila: «${Y1.hoja}»`);
        ok(Y1.card === null || !Y1.card.includes(mo15), `${k}: la tarjeta «¿Ya pagaste?» de Hoy dice la fecha del 15: «${Y1.card}»`);
        if (!MUT) ok(Y2.hoja !== null && Y2.hoja.includes(mo15), `${k}: control: con la capa apagada «¿Ya pagaste?» no decía el 15 («${Y2.hoja}»)`);
      }
      await c2.close();
      // control: otra deuda anotada, con su día 10
      await pg.evaluate(() => { S.debts.push({ id: 'k10', name: 'Tarjeta', onb: false, type: 'card', balance: 300000, apr: 30, min: 20000, due: 10, ins: 0 }); S.budget = 120000; save(); render(); }); await pg.waitForTimeout(300);
      // c. Pagos de este mes
      await pg.evaluate(() => shMonth()); await pg.waitForTimeout(500);
      const M = await pg.evaluate(([id, o15, o10]) => { const sh = document.getElementById('sheet'); const rows = [...sh.querySelectorAll('.mp-l')]; const r = rows.find(x => x.querySelector(`[data-id="${id}"]`)), c = rows.find(x => x.querySelector('[data-id="k10"]'));
        return { r: r ? r.innerText.replace(/\s+/g, ' ') : null, c: c ? c.innerText.replace(/\s+/g, ' ') : null, o10 }; }, [L.id, L.o15, null]);
      const o10 = await pg.evaluate(() => t('due_past', { day: ordDay(10) }));   // 6v8.86 T1: el 10 ya pasó (hoy es 23)
      ok(M.r && !M.r.includes(L.o15), `${k}: «Pagos de este mes» dice el 15: ${M.r}`); ok(M.c && M.c.includes(o10), `${k}: control: la otra deuda sin «${o10}» en «Pagos de este mes» (${M.c})`);
      await pg.evaluate(() => { if (typeof closeSheet === 'function') closeSheet(); }); await pg.waitForTimeout(400);
      // d. «Cuánto va a cada deuda este mes»
      let sp = null; for (const tb of ['debts', 'today', 'savings', 'progress']) { await ir(pg, tb); sp = await pg.evaluate(id => { const c = document.querySelector('#splitCard'); if (!c) return null; const b = [...c.querySelectorAll('.wz-row')]; const f = x => (x || {}).innerText; return { r: f(b.find(x => x.dataset.id === id)), c: f(b.find(x => x.dataset.id === 'k10')) }; }, L.id); if (sp) break; }
      ok(!!sp, `${k}: no encontré «Cuánto va a cada deuda este mes»`);
      if (sp) { ok(sp.r && !sp.r.includes(L.o15), `${k}: «Cuánto va» dice el 15: ${sp.r}`); ok(sp.c && sp.c.includes(o10), `${k}: control: «Cuánto va» sin el 10 de la otra (${sp.c})`); }
      // e. .ics
      const ics = await pg.evaluate(() => remindersICS(false));
      ok(!ics.includes('UID:homecoming-' + L.id), `${k}: el .ics trae un recordatorio de la deuda sin día`);
      ok(ics.includes('UID:homecoming-payday@'), `${k}: el .ics sin el día de pago`); ok(ics.includes('UID:homecoming-k10'), `${k}: el .ics sin la deuda de control`);
      // f. su hoja: campo vacío; guardar sin tocar; elegir 20
      if (w === 440) {
        await pg.evaluate(id => shDebt(id), L.id); await pg.waitForTimeout(600);
        const v0 = await pg.evaluate(() => { const e = document.getElementById('dDue'); return e ? e.value : '(sin campo)'; }); ok(v0 === '', `${k}: el campo del día de su hoja dice «${v0}»`);
        await pg.evaluate(id => debtSave(id), L.id); await pg.waitForTimeout(500);
        const g0 = await pg.evaluate(id => { const d = S.debts.find(x => x.id === id); return [d.due, d.dueOk]; }, L.id); ok(g0[0] === 15 && g0[1] !== true, `${k}: guardar sin tocar el día cambió ${JSON.stringify(g0)}`);
        await pg.evaluate(() => { if (typeof closeSheet === 'function') closeSheet(); }); await pg.waitForTimeout(300);
        await pg.evaluate(id => shDebt(id), L.id); await pg.waitForTimeout(600);
        await pg.selectOption('#dDue', '20').catch(async () => { await pg.fill('#dDue', '20'); }); await pg.evaluate(id => debtSave(id), L.id); await pg.waitForTimeout(600);
        const g1 = await pg.evaluate(id => { const d = S.debts.find(x => x.id === id); return [d.due, d.dueOk, isOnbDebt(d)]; }, L.id); ok(g1[0] === 20 && g1[1] === true, `${k}: guardar el 20 dejó ${JSON.stringify(g1)}`);
        await pg.evaluate(() => { if (typeof closeSheet === 'function') closeSheet(); }); await ir(pg, 'debts'); const F3 = await fila(pg, L.id); const d20 = await pg.evaluate(() => t('due_past', { day: ordDay(20) }));   // 6v8.86 T1: el 20 ya pasó (hoy es 23)
        ok(F3 && F3.t.includes(d20), `${k}: con el día guardado Deudas no dice «${d20}»: ${F3 && F3.t}`);
        const ics2 = await pg.evaluate(() => remindersICS(false)); ok(ics2.includes('UID:homecoming-' + L.id), `${k}: con el día guardado el .ics sigue sin su recordatorio`);
      }
      // g. con su pago del mes anotado: «pagado el …»
      if (w === 320) {
        await pg.evaluate(id => { const d = S.debts.find(x => x.id === id); S.payments.push({ id: uid(), debt: id, date: '2026-11-20', total: 50000, interest: 0, ins: 0 }); d.balance -= 50000; save(); render(); }, L.id);
        await ir(pg, 'debts'); const F4 = await fila(pg, L.id); const pd = await pg.evaluate(() => paidOn('2026-11-20'));
        ok(F4 && F4.t.includes(pd), `${k}: con el pago anotado Deudas no dice «${pd}»: ${F4 && F4.t}`);
      }
      ok(!pg.__err.length, `${k}: errores de consola ${pg.__err.join(' | ')}`);
    } catch (e) { fallas.push(`${k}: ${String(e.message).slice(0, 220)}`); } await ctx.close(); }
  await br.close();
  console.log(JSON.stringify({ prueba: 'dia15', mutante: MUT, comprobaciones: comprob, pasan: comprob - fallas.length, fallas }, null, 1));
  process.exit(fallas.length ? 1 : 0); })();
