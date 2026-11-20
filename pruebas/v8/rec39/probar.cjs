// probar.cjs · spec 6v8.29 (fila 39), copiado de la maqueta de Diseño (probar.js): el comportamiento del recorrido «con Anotar» en la app. Sale con 1 si algo falla.
// FALLA=saltar | sordo | pro | fila | consejos   → un sabotaje por prueba, para verla fallar. MUTANTE=1 (sin las capas de la fila 39) también falla.
// Todo con clics de verdad (ratón de Playwright sobre el centro de cada cosa), a 440 × 956 y a 320 × 568, de noche.
const { chromium } = require('playwright'); const L = require('./lib.cjs');
const capa = process.env.MUTANTE === '1' ? 'mutante' : 'app', FALLA = process.env.FALLA || '', ANCHOS = (process.env.ANCHOS || '440,320').split(',').map(Number);
const R = []; const anota = (w, nombre, ok, que) => { R.push({ w, nombre, ok: !!ok, que }); console.log(`${ok ? '✓' : '✗'} ${w} · ${nombre}${que ? ' · ' + que : ''}`); };
const est = pg => pg.evaluate(() => ({ i: typeof tourI === 'number' ? tourI : -1, tb: tourTab, tab, n: tourL.length, t: tourI >= 0 ? document.getElementById('tourT').textContent : '', b: tourI >= 0 ? document.getElementById('tourB').textContent : '', hoja: sheetOpen(), h3: sheetOpen() ? (document.querySelector('#sheet h3') || {}).textContent : '', toured: S.toured, paso: S.tourStep ? S.tourStep.t + ':' + S.tourStep.i : '', tips: JSON.stringify(S.tips || null), proTour: S.proTour, mnTot: !!(document.getElementById('mnTot') && document.getElementById('mnTot').getClientRects().length), bgCard: !!(document.getElementById('bgCard') && document.getElementById('bgCard').getClientRects().length) }));
const espera = async (pg, f, ms) => { const t0 = Date.now(); for (;;) { const e = await est(pg); if (f(e)) return e; if (Date.now() - t0 > (ms || 4000)) return null; await pg.waitForTimeout(80); } };
const clicEn = async (pg, sel) => { const b = await pg.evaluate(s => { const e = document.querySelector(s); if (!e) return null; const r = e.getBoundingClientRect(); return { x: r.left + r.width / 2, y: r.top + r.height / 2 }; }, sel); if (!b) return false; await pg.mouse.click(b.x, b.y); return true; };
const hasta = async (pg, titulo) => { for (let k = 0; k < 8; k++) { const e = await est(pg); if (e.i < 0) return null; if (e.t === titulo) return e; if (!(await L.siguiente(pg))) return null; } return null; };
(async () => {
  const br = await chromium.launch(process.env.CHROME ? { executablePath: process.env.CHROME } : {});
  for (const w of ANCHOS) {
    // ---------- 1 · «Saltar» en el paso 1 del que sale solo NO apaga los recorridos de las otras pestañas
    { const [ctx, pg] = await L.abrirCapa(br, { estado: 'base', tema: 'dark', w, h: L.ALTO[w], capa });
      await L.iniciar(pg, 'entrar'); const e0 = await est(pg);
      anota(w, 'sale-solo-en-hoy', e0.i === 0 && e0.tb === 'today', `paso ${e0.i + 1} de ${e0.n}, «${e0.t}»`);
      await pg.locator('#tourSkip').click(); await espera(pg, e => e.i < 0, 3000); await pg.waitForTimeout(400);
      if (FALLA === 'saltar') await pg.evaluate(() => { S.tips = { debts: true, money: true, progress: true }; save(true); });   // lo que hacía el viaje del sábado
      const e1 = await est(pg); const salen = [], siSale = [];
      for (const tb of ['debts', 'savings', 'progress']) { await clicEn(pg, `nav [data-action=tab][data-tab=${tb}]`); const e = await espera(pg, e => e.i >= 0 && e.tb === tb, 4500); salen.push(tb + (e ? ' sale' : ' NO sale')); siSale.push(!!e); if (e) { await L.quieto(pg); await pg.locator('#tourSkip').click(); await espera(pg, e => e.i < 0, 3000); await pg.waitForTimeout(500); } }
      anota(w, 'saltar-no-apaga-los-otros', e1.toured === true && siSale.length === 3 && siSale.every(Boolean), `después de «Saltar» en el paso 1: visto=${e1.toured}, marcas=${e1.tips}; ${salen.join(', ')}`);
      if (pg._err.length) anota(w, 'sin-errores-1', false, pg._err.join(' | ')); await ctx.close(); }
    // ---------- 2 · «Anotar» iluminado responde (Hoy): abre la hoja, y al cerrarla el recorrido sigue en el paso que sigue
    { const [ctx, pg] = await L.abrirCapa(br, { estado: 'base', tema: 'dark', w, h: L.ALTO[w], capa });
      if (FALLA === 'sordo') await pg.evaluate(() => { window.__v8Rec39Sordo = true; });
      await L.iniciar(pg, 'today'); const e0 = await est(pg);
      anota(w, 'hoy-tiene-5-pasos', e0.n === 5, `${e0.n} pasos`);
      const a = await hasta(pg, 'Anotar');
      anota(w, 'paso-anotar-en-hoy', !!a && a.i === 3 && a.b === 'Lo que pagás, ahorrás o gastás se anota aquí.', a ? `paso ${a.i + 1} de ${a.n}: «${a.t}» · «${a.b}»` : 'no llegó');
      // otro lugar de la barra, que no está iluminado, no responde
      await clicEn(pg, 'nav [data-action=tab][data-tab=progress]'); await pg.waitForTimeout(500); const e1 = await est(pg);
      anota(w, 'lo-no-iluminado-no-responde', e1.i === 3 && e1.tab === 'today' && !e1.hoja, `tocar «Progreso»: paso ${e1.i + 1}, pestaña ${e1.tab}`);
      await clicEn(pg, '#nav [data-lg-anotar]'); const e2 = await espera(pg, e => e.hoja, 3000);
      anota(w, 'anotar-iluminado-abre-la-hoja', !!e2 && e2.h3 === '¿Qué querés anotar?' && e2.i < 0, e2 ? `hoja «${e2.h3}»` : 'la hoja no abrió');
      await pg.waitForTimeout(500); await pg.evaluate(() => closeSheet()); const e3 = await espera(pg, e => e.i >= 0 && !e.hoja, 4000);
      anota(w, 'al-cerrar-sigue-el-recorrido', !!e3 && e3.i === 4 && e3.t === 'Tu plan está en Deudas', e3 ? `paso ${e3.i + 1} de ${e3.n}, «${e3.t}»` : 'el recorrido no volvió');
      if (pg._err.length) anota(w, 'sin-errores-2', false, pg._err.join(' | ')); await ctx.close(); }
    // ---------- 3 · Tu plata: el recordatorio de «Anotar» es el último paso, responde, y deja el recorrido visto. Nada escondido se enseña
    { const [ctx, pg] = await L.abrirCapa(br, { estado: 'base', tema: 'dark', w, h: L.ALTO[w], capa });
      await pg.evaluate(() => { S.toured = true; S.tips = {}; save(true); }); if (FALLA === 'sordo') await pg.evaluate(() => { window.__v8Rec39Sordo = true; });
      await L.iniciar(pg, 'savings'); const vistos = []; let e = await est(pg); vistos.push(e);
      const m = await hasta(pg, 'Tu mes'); if (m) vistos.push(m);
      anota(w, 'tu-mes-frase', !!m && m.b === 'Lo que te llega y lo que sale cada mes.', m ? `«${m.b}»` : 'no llegó');
      const a = await hasta(pg, 'Anotar'); if (a) vistos.push(a);
      anota(w, 'recordatorio-en-tu-plata', !!a && a.i === a.n - 1 && a.n === 3, a ? `paso ${a.i + 1} de ${a.n}: «${a.b}»` : 'no llegó');
      anota(w, 'no-ensena-lo-escondido', vistos.every(v => !v.mnTot && !v.bgCard), 'fila «Lo que te queda» a la vista en algún paso: ' + vistos.some(v => v.mnTot) + ' · bloque de grupos: ' + vistos.some(v => v.bgCard));
      await clicEn(pg, '#nav [data-lg-anotar]'); const e2 = await espera(pg, e => e.hoja, 3000);
      await pg.waitForTimeout(500); await pg.evaluate(() => closeSheet()); await pg.waitForTimeout(1500); const e3 = await est(pg);
      anota(w, 'tu-plata-queda-visto', !!e2 && e3.i < 0 && /"money":true/.test(e3.tips), `hoja «${e2 ? e2.h3 : '—'}»; después: recorrido ${e3.i < 0 ? 'cerrado' : 'abierto'}, marcas=${e3.tips}`);
      if (pg._err.length) anota(w, 'sin-errores-3', false, pg._err.join(' | ')); await ctx.close(); }
    // ---------- 4 · el del PRO: un paso, la fila «Lo básico»; tocarla abre la hoja de los grupos y queda visto
    { const [ctx, pg] = await L.abrirCapa(br, { estado: 'pro', tema: 'dark', w, h: L.ALTO[w], capa });
      if (FALLA === 'sordo') await pg.evaluate(() => { window.__v8Rec39Sordo = true; });
      if (FALLA === 'pro') await pg.addStyleTag({ content: 'html body #view #bgCard.tp-fuera{display:block!important}' });
      await pg.evaluate(() => { S.toured = true; S.tips = { debts: true, money: true, progress: true }; S.proTour = 1; save(true); });
      await L.iniciar(pg, 'pro'); const e0 = await est(pg); const nb = await pg.evaluate(L.nombradoEnPagina, [{ n: 'la fila «Lo básico»', sel: '#view #payOrder .row-btn[data-action="ess"]' }]), hueco = !!(nb && nb[0] && nb[0].hay && nb[0].mejor.dentro >= .9 && nb[0].mejor.tapado < .05);   // la tinta de la fila, dentro del marco y sin tapar
      anota(w, 'pro-un-paso-en-la-fila', e0.i === 0 && e0.n === 1 && e0.t === 'Tus grupos' && hueco === true && !e0.bgCard, `paso ${e0.i + 1} de ${e0.n}, «${e0.t}» · «${e0.b}» · fila dentro del marco: ${hueco} · bloque de grupos a la vista: ${e0.bgCard}`);
      await clicEn(pg, '#view #payOrder .row-btn[data-action="ess"]'); const e1 = await espera(pg, e => e.hoja, 3000); await pg.waitForTimeout(400); const e2 = await est(pg);
      anota(w, 'pro-la-fila-abre-los-grupos', !!e1 && /Lo básico/.test(e1.h3 || '') && e2.i < 0 && e2.proTour == null, e1 ? `hoja «${e1.h3}»; pendiente del PRO: ${e2.proTour}` : 'la hoja no abrió');
      if (pg._err.length) anota(w, 'sin-errores-4', false, pg._err.join(' | ')); await ctx.close(); }
    // ---------- 5 · recién llegado (una deuda, sin lo básico): la frase no promete «gastás»; en inglés salen las frases en inglés
    { const [ctx, pg] = await L.abrirCapa(br, { estado: 'faltan-de-anotar', tema: 'dark', w, h: L.ALTO[w], capa });
      await L.iniciar(pg, 'today'); const a = await hasta(pg, 'Anotar');
      await clicEn(pg, '#nav [data-lg-anotar]'); await espera(pg, e => e.hoja, 3000); const filas = await pg.evaluate(() => [...document.querySelectorAll('#sheet .an-fila .an-t')].map(f => f.textContent.trim()));
      anota(w, 'sin-lo-basico-no-dice-gastas', !!a && a.b === 'Lo que pagás o ahorrás se anota aquí.' && !filas.includes('Anotar un gasto'), a ? `«${a.b}» · filas de la hoja: ${filas.join(', ')}` : 'no llegó');
      await ctx.close();
      const [c2, p2] = await L.abrirCapa(br, { estado: 'ingles', tema: 'dark', w, h: L.ALTO[w], capa });
      await L.iniciar(p2, 'today'); const b = await hasta(p2, 'Log');
      anota(w, 'en-ingles', !!b && /^What you pay(, save or spend| or save) gets logged here\.$/.test(b.b), b ? `«${b.t}» · «${b.b}»` : 'no llegó al paso «Log»');
      await c2.close(); }
    // ---------- 6 · persona nueva, paso «Anotar» de Hoy, y toca una FILA de la hoja (no la cierra). Si la fila lleva a otra pestaña, el recorrido de Hoy
    //               queda visto y no vuelve; los consejos de la otra pestaña salen al cerrar la hoja. Si la fila se queda en Hoy, el recorrido sigue.
    // `lento` = cuánto se queda la persona en la hoja antes de cerrarla: 600 ms y 3000 ms (con 3 s la app sola no sacaba los consejos; lo halló la revisión)
    // 18 nov (spec 6v8.41, capa 69): el PRO viene prendido. La fila «Lo básico» toca el botón de Tu plata (fila 26) y con el PRO ese botón abre la hoja
    // de los grupos (fila 35, k 'tpbg', título bg_title «Lo básico hasta tu día de pago»); sin el PRO, la hoja «Lo básico». Se prueban los dos: `sinPro`
    // es alguien que apagó el PRO (S.proBeta = 1, S.pro.on = false, como dice 6v8.41).
    // 20 nov (spec 6v8.45, sin PRO): a quien lo apagó la capa 69 se lo prende otra vez en el siguiente render(); el caso «-sin-pro» espera ahora la
    // hoja de los grupos, como los demás (antes esperaba la hoja «Lo básico»).
    for (const [fila, pest, h3fijo, lento, sinPro] of [['add', 'progress', 'Agregué a mi ahorro', 600], ['ess', 'savings', null, 600], ['add', 'progress', 'Agregué a mi ahorro', 3000], ['ess', 'savings', null, 3000], ['ess', 'savings', null, 600, true], ['pay', 'today', 'Ya pagué', 600]]) {
      const cu = (lento > 600 ? '-con-3-s-en-la-hoja' : '') + (sinPro ? '-sin-pro' : '');
      const [ctx, pg] = await L.abrirCapa(br, { estado: 'base', tema: 'dark', w, h: L.ALTO[w], capa });
      if (FALLA === 'fila') await pg.evaluate(() => { window.__v8Rec39NoFila = true; });
      if (FALLA === 'consejos') await pg.evaluate(() => { window.__v8Rec39SinConsejos = true; });
      if (sinPro) await pg.evaluate(() => { S.proBeta = 1; proS().on = false; save(true); render(); });   // 6v8.45: render() lo vuelve a prender
      const h3 = h3fijo || await pg.evaluate(() => proOn() ? t('bg_title') : 'Lo básico');
      await L.iniciar(pg, 'entrar'); const a = await hasta(pg, 'Anotar');
      await clicEn(pg, '#nav [data-lg-anotar]'); await espera(pg, e => e.hoja, 3000); await pg.waitForTimeout(500);
      await clicEn(pg, `#sheet .an-fila[data-an=${fila}]`); const e1 = await espera(pg, e => e.hoja && e.h3 === h3, 4000); await pg.waitForTimeout(lento); const e2 = await est(pg);
      if (pest === 'today') {
        await pg.evaluate(() => closeSheet()); const e3 = await espera(pg, e => e.i >= 0 && !e.hoja, 4000);
        anota(w, `fila-${fila}-se-queda-y-el-recorrido-sigue`, !!a && !!e1 && e2.tab === 'today' && !!e3 && e3.i === 4 && e3.t === 'Tu plan está en Deudas', `hoja «${e1 ? e1.h3 : '—'}»; al cerrar: ${e3 ? `paso ${e3.i + 1} de ${e3.n}, «${e3.t}»` : 'el recorrido no volvió'}`);
      } else {
        anota(w, `fila-${fila}-deja-visto-el-de-hoy${cu}`, !!a && !!e1 && e2.tab === pest && e2.i < 0 && e2.toured === true && e2.paso === '', `hoja «${e1 ? e1.h3 : '—'}» en ${e2.tab}; visto=${e2.toured}; paso guardado=«${e2.paso}»`);
        await pg.evaluate(() => closeSheet()); const e3 = await espera(pg, e => e.i >= 0 && !e.hoja, 6000);
        anota(w, `fila-${fila}-salen-los-consejos-de-esa-pestana${cu}`, !!e3 && e3.tb === pest && e3.i === 0, e3 ? `recorrido de ${e3.tb}, paso ${e3.i + 1} de ${e3.n}, «${e3.t}»` : 'no salió ningún recorrido al cerrar la hoja');
        if (e3) { await L.quieto(pg); await pg.locator('#tourSkip').click(); await espera(pg, e => e.i < 0, 3000); await pg.waitForTimeout(500); }
        await clicEn(pg, 'nav [data-action=tab][data-tab=today]'); await pg.waitForTimeout(2500); const e4 = await est(pg);
        await pg.reload(); await pg.waitForTimeout(2500); const e5 = await pg.evaluate(() => ({ i: typeof tourI === 'number' ? tourI : -1, toured: S.toured, paso: S.tourStep ? S.tourStep.t + ':' + S.tourStep.i : '' }));
        anota(w, `fila-${fila}-el-de-hoy-no-vuelve${cu}`, e4.tab === 'today' && e4.i < 0 && e5.i < 0 && e5.toured === true && e5.paso === '', `al volver a Hoy: recorrido ${e4.i < 0 ? 'cerrado' : 'abierto en el paso ' + (e4.i + 1)}; al recargar: ${e5.i < 0 ? 'cerrado' : 'abierto'}, visto=${e5.toured}, paso guardado=«${e5.paso}»`);
      }
      if (pg._err.length) anota(w, 'sin-errores-6-' + fila + cu, false, pg._err.join(' | ')); await ctx.close(); }
  }
  await br.close();
  const ok = R.filter(r => r.ok).length; console.log(`\n${capa}${FALLA ? ' [sabotaje ' + FALLA + ']' : ''}: ${ok} de ${R.length}`);
  require('fs').writeFileSync(require('path').join(require('os').tmpdir(), 'rec39-probar-' + capa + (FALLA ? '-falla-' + FALLA : '') + '.json'), JSON.stringify(R, null, 1));
  process.exit(ok === R.length ? 0 : 1);
})();
