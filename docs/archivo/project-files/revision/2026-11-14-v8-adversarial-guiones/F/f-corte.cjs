// F · prueba 1: escritura cortada. Cada acción que guarda se hace con toques reales; después se corta el navegador
// (cerrar la página sin beforeunload + cerrar el contexto, cerrar el contexto, o SIGKILL al PID propio del navegador)
// a los N ms. Se reabre el mismo perfil y se compara lo guardado campo por campo contra lo esperado (corrida de control)
// y contra lo de antes. Uso: node corte.cjs [acciones] [métodos] [esperas]
const L = require('./f-lib.cjs'), fs = require('fs');
const ACC = (process.argv[2] || 'pago,deuda,anotar,plan').split(',');
const MET = (process.argv[3] || 'pageclose,ctxclose,kill9').split(',');
const ESP = (process.argv[4] || '0,5,50,500').split(',').map(Number);
const SAL = process.env.SALIDA || __dirname + '/corte.json';
const SEMILLA = () => { let a = 42; Math.random = () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; };
// estado inicial de cada acción (se siembra y se recarga antes de tocar)
const SIEMBRA = {
  pago: () => { loadDemo('base'); delete S.demo; delete S.demoSig; S.toured = true; S.nameAsked = true; S.bkAt = '2026-11-10'; save(true); },
  deuda: () => { loadDemo('base'); delete S.demo; delete S.demoSig; S.toured = true; S.nameAsked = true; S.bkAt = '2026-11-10'; save(true); },
  anotar: () => { loadDemo('base'); delete S.demo; delete S.demoSig; S.toured = true; S.nameAsked = true; S.bkAt = '2026-11-10'; save(true); },
  plan: () => { loadDemo('base'); delete S.demo; delete S.demoSig; S.toured = true; S.nameAsked = true; S.planDone = false; delete S.bkAt; save(true); },
};
// la acción, con toques; termina justo después del toque que guarda
const ACCION = {
  async pago(pg) { await pg.click('#view .pila [data-action=pay]'); await pg.waitForSelector('#sheet.open [data-action=pay-confirm]'); await pg.waitForTimeout(400); await pg.click('#sheet.open [data-action=pay-confirm]'); },
  async deuda(pg) { await pg.click('nav [data-action=tab][data-tab=debts]'); await pg.waitForTimeout(500); await pg.click('#view [data-action=edit]:has-text("Agregar")');
    await pg.waitForSelector('#sheet.open #dName'); await pg.waitForTimeout(400);
    await pg.fill('#dName', 'Deuda de prueba F'); for (const [k, v] of [['#dBal', '123456'], ['#dMin', '10000'], ['#dApr', '20']]) if (await pg.$(k)) await pg.fill(k, v);
    await pg.click('#sheet.open [data-action=debt-save]'); },
  async anotar(pg) { await pg.click('[data-lg-anotar]'); await pg.waitForSelector('#sheet.open .an-fila[data-an=add]'); await pg.waitForTimeout(400); await pg.click('#sheet.open .an-fila[data-an=add]');
    await pg.waitForSelector('#sheet.open #fAmt'); await pg.waitForTimeout(400); await pg.fill('#fAmt', '4321'); await pg.click('#sheet.open [data-action=fund-save]'); },
  async plan(pg) { await pg.click('nav [data-action=tab][data-tab=debts]'); await pg.waitForTimeout(500); await pg.click('#view [data-action=wiz-open]'); await pg.waitForTimeout(600);
    for (let i = 0; i < 12; i++) { if (await pg.$('[data-action=wiz-finish]')) break; const b = await pg.$('[data-action=wiz-choose]:not([aria-pressed=false])') || null;
      if (await pg.$('[data-action=wiz-next]')) await pg.click('[data-action=wiz-next]'); else if (b) await b.click(); else if (await pg.$('[data-action=wiz-choose]')) await pg.click('[data-action=wiz-choose]'); await pg.waitForTimeout(500); }
    await pg.click('[data-action=wiz-finish]'); },
};
const leerRaw = async (ctx, url) => { const pg = ctx.pages()[0] || await ctx.newPage(); await pg.goto(url + 'no-existe-solo-para-leer'); return pg.evaluate(() => Object.fromEntries(Object.entries(localStorage))); };
const S_ = ls => { try { return JSON.parse(ls['homecoming.v7.proto']); } catch (e) { return { __roto: String(ls['homecoming.v7.proto']).slice(0, 80) }; } };

(async () => {
  const srv = await L.server(); const out = { control: {}, casos: [] };
  const dir = L.SCR + '/perfil-corte';
  for (const a of ACC) {
    // control: la acción con 1,5 s de espera y cierre normal → lo esperado
    L.limpiaDir(dir); let { ctx } = await L.abrir(dir); await ctx.addInitScript(SEMILLA); const err = [];
    let pg = await L.pagina(ctx, srv.url, err); await pg.evaluate(SIEMBRA[a]); await pg.reload(); await L.listo(pg); await pg.waitForTimeout(800);
    const antes = S_(await L.leerLS(pg)); await ACCION[a](pg); await pg.waitForTimeout(1500);
    const enMemoria = await pg.evaluate(() => JSON.parse(JSON.stringify(S, restOut)));
    await ctx.close(); ({ ctx } = await L.abrir(dir)); const esperado = S_(await leerRaw(ctx, srv.url)); await ctx.close();
    const cambios = L.dif(antes, esperado);
    out.control[a] = { cambios, memoriaVsDisco: L.dif(enMemoria, esperado), err };
    console.log('CONTROL', a, 'cambios:', cambios.length, JSON.stringify(cambios).slice(0, 400), '| memoria≠disco:', out.control[a].memoriaVsDisco.length, 'err', err.length);
    for (const m of MET) for (const ms of ESP) {
      L.limpiaDir(dir); let o = await L.abrir(dir); ctx = o.ctx; await ctx.addInitScript(SEMILLA); const e2 = [];
      pg = await L.pagina(ctx, srv.url, e2); await pg.evaluate(SIEMBRA[a]); await pg.reload(); await L.listo(pg); await pg.waitForTimeout(800);
      // control del corte: después de sembrar se cierra y reabre normal, así lo sembrado ya está en disco (no lo mide esta prueba)
      await ctx.close(); o = await L.abrir(dir); ctx = o.ctx; await ctx.addInitScript(SEMILLA); pg = await L.pagina(ctx, srv.url, e2); await pg.waitForTimeout(800);
      const t0 = Date.now(); await ACCION[a](pg); if (ms) await new Promise(r => setTimeout(r, ms)); const tc = Date.now() - t0;
      if (m === 'pageclose') { await pg.close({ runBeforeUnload: false }); await ctx.close(); }
      else if (m === 'ctxclose') await ctx.close();
      else { const cerrado = new Promise(r => ctx.once('close', r)); process.kill(o.pid, 'SIGKILL'); await Promise.race([cerrado, new Promise(r => setTimeout(r, 5000))]); }
      o = await L.abrir(dir); ctx = o.ctx; const despues = S_(await leerRaw(ctx, srv.url));
      // y la app abre con eso sin errores
      const e3 = []; const pg3 = await L.pagina(ctx, srv.url, e3); await pg3.waitForTimeout(600); const abre = await pg3.evaluate(() => ({ onboarded: S.onboarded, deudas: S.debts.length, pagos: S.payments.length }));
      await ctx.close();
      const dE = L.dif(esperado, despues), dA = L.dif(antes, despues);
      const r = dE.length === 0 ? 'COMPLETO' : dA.length === 0 ? 'PERDIDO (quedó lo de antes)' : 'MEZCLA';
      out.casos.push({ a, m, ms, tc, r, difEsperado: dE.slice(0, 12), abre, err: e2.concat(e3) });
      console.log(a, m, ms + 'ms', '(acción+espera ' + tc + 'ms)', r, dE.length ? JSON.stringify(dE).slice(0, 300) : '', JSON.stringify(abre), e3.length ? 'ERR ' + e3 : '');
    }
  }
  fs.writeFileSync(SAL, JSON.stringify(out, null, 1)); await srv.close();
})().catch(e => { console.error('FALLA', e); process.exit(1); });
