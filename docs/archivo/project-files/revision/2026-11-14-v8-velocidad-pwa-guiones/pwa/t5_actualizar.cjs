// P: actualizaciones. Versión A abierta; se publica otra; la persona vuelve a la app (visibilitychange -> registration.update()).
// Perfil en disco. «abrir» carga los datos de ejemplo y cierra el recorrido de Hoy (con el recorrido abierto la app no recarga: swBusy).
// Casos (SOLO=s1,s2,... para correr algunos):
//  s1 · dos pestañas libres (una en Deudas): ¿se recargan las dos? ¿en qué pestaña quedan? ¿cuánto tarda?
//  s2 · hoja «Deuda» nueva con el nombre escrito (cursor en el campo): ¿protege? luego se toca fuera del campo (sigue la hoja), luego se cierra con X
//  s3 · Armá tu plan con el nombre de una deuda escrito: ¿protege? ¿y si la persona recarga sola?
//  s4 · bienvenida a medias con un monto escrito sin «Siguiente»: ¿protege?
//  s5 · solo cambió index.html (C; sw.js igual, se olvidó subir CACHE): ¿qué ve y cuándo? ¿y la guía (CORE)?
//  s6 · sw.js cambió pero APP_V no (D): ¿se actualiza? ¿qué versión dice «Contanos»?
//  s8 · apertura en frío después de publicar: la página se carga dos veces (B de la red y otra vez al tomar el SW nuevo)
//  s7 · dos pestañas, una ocupada (hoja abierta) y otra libre: la libre pasa a B, la ocupada sigue con el código de A bajo el SW de B
const C = require('./comun.cjs'); const fs = require('fs');
const SOLO = (process.env.SOLO || '').split(',').filter(Boolean);
async function perfil(n) { const d = C.W + '/perfiles/t5-' + n; fs.rmSync(d, { recursive: true, force: true }); return C.chromium.launchPersistentContext(d, { viewport: { width: 440, height: 956 }, args: ['--disable-gpu'] }); }
async function abrir(ctx, demo = true) { const p = ctx.pages().find(x => x.url() === 'about:blank') || await ctx.newPage(); await p.goto(C.BASE, { waitUntil: 'load' }); await C.esperarSW(p); if (demo && await p.$('[data-action=onb-demo]')) { await p.click('[data-action=onb-demo]'); await C.dormir(800); /* sin el recorrido de Hoy que abre el ejemplo (tourI>=0 cuenta como ocupado) */ await p.evaluate(() => { try { if (tourI >= 0) endTour(); } catch (e) {} S.toured = true; S.tourStep = null; save(true); }); await p.reload({ waitUntil: 'load' }); await C.dormir(800); } return p; }
const volver = (p) => p.evaluate(() => document.dispatchEvent(new Event('visibilitychange'))); // el manejador real de index.html:5913
async function esperarMarca(p, m, ms) { const t0 = Date.now(); while (Date.now() - t0 < ms) { const x = await p.evaluate(() => typeof S !== 'undefined' && document.readyState === 'complete' ? window.MARCA : null).catch(() => null); if (x === m) return Date.now() - t0; await C.dormir(200); } return null; }
async function swInfo(p) { return p.evaluate(async () => { const r = await navigator.serviceWorker.getRegistration(); return { active: r && r.active && r.active.state, waiting: !!(r && r.waiting), installing: !!(r && r.installing), caches: await caches.keys() }; }); }
const casos = {
  async s1() {
    await C.publicar('A'); const ctx = await perfil('s1'); const p1 = await abrir(ctx); const p2 = await ctx.newPage(); await p2.goto(C.BASE, { waitUntil: 'load' }); await C.dormir(500);
    await p1.evaluate(() => { tab = 'debts'; render(true); }); await C.dormir(300);
    await C.publicar('B'); const t0 = Date.now(); await volver(p1);
    const t1 = await esperarMarca(p1, 'B', 40000), t2 = await esperarMarca(p2, 'B', 10000);
    const r = { p1_paso_a_B_ms: t1, p2_paso_a_B: t2 != null, total_ms: Date.now() - t0, p1_pestana_despues: await p1.evaluate(() => tab), p1_appv: await p1.evaluate(() => APP_V), sw: await swInfo(p1) };
    await ctx.close(); return r;
  },
  async s2() {
    await C.publicar('A'); const ctx = await perfil('s2'); const p = await abrir(ctx);
    await p.evaluate(() => shDebt('')); await C.dormir(700); await p.click('#dName'); await p.keyboard.type('Préstamo del carro');
    await C.publicar('B'); await volver(p); await C.dormir(8000);
    const con_cursor = { marca: await p.evaluate(() => window.MARCA), texto: await p.inputValue('#dName').catch(() => null), sw: await swInfo(p), swPend: await p.evaluate(() => swPend) };
    await p.click('#sheet h3'); await C.dormir(3000);
    const fuera_del_campo = { marca: await p.evaluate(() => window.MARCA), texto: await p.inputValue('#dName').catch(() => null), activo: await p.evaluate(() => document.activeElement.tagName) };
    const t0 = Date.now(); await p.evaluate(() => closeSheet()); const t = await esperarMarca(p, 'B', 10000);
    const r = { con_cursor, fuera_del_campo, al_cerrar_la_hoja: { paso_a_B_ms: t, borrador_de_la_deuda_quedo: await p.evaluate(() => JSON.stringify(S.debts.map(d => d.name))) } };
    await ctx.close(); return r;
  },
  async s3() {
    await C.publicar('A'); const ctx = await perfil('s3'); const p = await abrir(ctx);
    await p.evaluate(() => wizOpen()); await C.dormir(600);
    for (let i = 0; i < 3 && !(await p.$('#wName')); i++) { await p.click('.wiz [data-action=wiz-next]').catch(() => {}); await C.dormir(400); }
    const hay = !!(await p.$('#wName')); if (hay) { await p.click('#wName'); await p.fill('#wName', ''); await p.keyboard.type('Tarjeta A'); await p.fill('#wBal', '250000').catch(() => {}); }
    await p.click('body', { position: { x: 5, y: 300 } }).catch(() => {}); // sin cursor en un campo
    await C.publicar('B'); await volver(p); await C.dormir(8000);
    const r = { hay_campo: hay, sigue_A_en_el_asistente: await p.evaluate(() => window.MARCA), paso: await p.evaluate(() => wiz && wiz.step), texto: hay ? await p.inputValue('#wName').catch(() => null) : null, swPend: await p.evaluate(() => swPend), borrador_guardado: await p.evaluate(() => (localStorage.getItem(KEY + '.wiz') || '').slice(0, 160)) };
    await ctx.close(); return r;
  },
  async s4() {
    await C.publicar('A'); const ctx = await perfil('s4'); const p = await abrir(ctx, false);
    for (let i = 0; i < 6 && !(await p.$('#onbIn')); i++) { const b = await p.$('[data-action=onb-next]'); if (!b) break; await b.click().catch(() => {}); await C.dormir(700); }
    const hay = !!(await p.$('#onbIn')); if (hay) { await p.fill('#onbIn', '1500000'); await p.click('body', { position: { x: 5, y: 200 } }).catch(() => {}); }
    await C.publicar('B'); await volver(p); await C.dormir(8000);
    const r = { hay_campo: hay, onbStep: await p.evaluate(() => onbStep), marca_despues_8s: await p.evaluate(() => window.MARCA), monto_escrito: hay ? await p.inputValue('#onbIn').catch(() => null) : null, swPend: await p.evaluate(() => swPend) };
    await ctx.close(); return r;
  },
  async s5() {
    await C.publicar('A'); const ctx = await perfil('s5'); const p = await abrir(ctx);
    await C.publicar('C'); await volver(p); await C.dormir(5000);
    const sin_recargar = { marca: await p.evaluate(() => window.MARCA), sw: await swInfo(p) };
    await p.reload({ waitUntil: 'load' }); await C.dormir(800);
    const primera_apertura = { marca: await p.evaluate(() => window.MARCA) };
    await p.goto(C.BASE + 'guia.html', { waitUntil: 'load' }); const guia1 = await p.evaluate(() => (document.getElementById('marca-guia') || {}).textContent || 'guía vieja');
    await p.goto(C.BASE + 'guia.html', { waitUntil: 'load' }); const guia2 = await p.evaluate(() => (document.getElementById('marca-guia') || {}).textContent || 'guía vieja');
    // ¿y la guía que la app pide como recurso (no navegación)? CORE es cache-first
    await p.goto(C.BASE, { waitUntil: 'load' }); const guiaFetch = await p.evaluate(async () => { const t = await (await fetch('guia.html')).text(); return t.includes('marca-guia') ? 'nueva' : 'vieja (de la caché)'; });
    // con señal mala: la red tarda 10 s -> sale la copia vieja y la nueva se guarda por detrás
    await C.publicar('A'); await p.goto(C.BASE, { waitUntil: 'load' }); await C.dormir(1500); // la caché queda con A
    await C.publicar('C'); await C.ctl('delay=10000'); await p.reload({ waitUntil: 'load', timeout: 30000 }).catch(() => {}); const lenta1 = await p.evaluate(() => window.MARCA);
    await C.dormir(9000); await C.ctl('delay=0'); await p.reload({ waitUntil: 'load' }); const lenta2 = await p.evaluate(() => window.MARCA);
    const r = { sin_recargar, primera_apertura, guia_navegacion_1: guia1, guia_navegacion_2: guia2, guia_como_recurso: guiaFetch, senal_mala_apertura_1: lenta1, senal_mala_apertura_2: lenta2 };
    await ctx.close(); return r;
  },
  async s6() {
    await C.publicar('A'); const ctx = await perfil('s6'); const p = await abrir(ctx);
    await C.publicar('D'); await volver(p); const t = await esperarMarca(p, 'D', 40000);
    const r = { paso_a_D_ms: t, appv: await p.evaluate(() => APP_V), cache: (await swInfo(p)).caches, linea_contanos: await p.evaluate(() => { shFb(); return fbLine; }) };
    await ctx.close(); return r;
  },
  async s7() {
    await C.publicar('A'); const ctx = await perfil('s7'); const p1 = await abrir(ctx); const p2 = await ctx.newPage(); await p2.goto(C.BASE, { waitUntil: 'load' }); await C.dormir(500);
    await p2.evaluate(() => shFund('add')); await C.dormir(600);
    await C.publicar('B'); await volver(p1); const t1 = await esperarMarca(p1, 'B', 40000); await C.dormir(3000);
    const r = { libre_paso_a_B_ms: t1, ocupada_marca: await p2.evaluate(() => window.MARCA), ocupada_controlada_por_B: await p2.evaluate(async () => { const r = await navigator.serviceWorker.getRegistration(); return navigator.serviceWorker.controller && navigator.serviceWorker.controller.scriptURL; }), caches: await p2.evaluate(() => caches.keys()), ocupada_appv: await p2.evaluate(() => APP_V) };
    // la ocupada pide un archivo que no estaba en caché (sticker grande): sale de la red sin problema
    r.ocupada_pide_sticker = await p2.evaluate(async () => (await fetch('stk/stk-02.webp')).status);
    r.ocupada_antes_de_cerrar = await p2.evaluate(() => ({ swPend, busy: swBusy(), sheet: sheetOpen(), vis: document.visibilityState, focus: document.hasFocus() }));
    await p2.bringToFront(); await p2.evaluate(() => closeSheet()); await C.dormir(300);
    r.ocupada_despues_de_cerrar = await p2.evaluate(() => ({ swPend, busy: swBusy(), sheet: sheetOpen(), toast: !!(document.getElementById('toast') || { classList: { contains: () => false } }).classList.contains('on'), activo: document.activeElement && document.activeElement.tagName })).catch(e => String(e).slice(0, 60));
    r.ocupada_al_cerrar_paso_a_B_ms = await esperarMarca(p2, 'B', 10000);
    await ctx.close(); return r;
  },
  async s8() {
    // apertura en frío después de publicar B (iPhone que cerró la app): ¿cuántas veces se carga la página?
    await C.publicar('A'); const ctx = await perfil('s8'); let p = await abrir(ctx); await p.close();
    await C.publicar('B'); p = await ctx.newPage(); const navs = []; const t0 = Date.now();
    p.on('load', () => navs.push(Date.now() - t0));
    await p.goto(C.BASE, { waitUntil: 'load' }); const m1 = await p.evaluate(() => window.MARCA);
    await C.dormir(6000);
    const r = { marca_primera_carga: m1, cargas_ms: navs, marca_final: await p.evaluate(() => window.MARCA), sw: await swInfo(p) };
    await ctx.close(); return r;
  },
};
(async () => {
  const R = {};
  for (const [k, f] of Object.entries(casos)) { if (SOLO.length && !SOLO.includes(k)) continue; try { R[k] = await f(); } catch (e) { R[k] = { error: String(e).slice(0, 300) }; } console.error(k, JSON.stringify(R[k]).slice(0, 600)); await C.publicar('A'); }
  console.log(JSON.stringify(R, null, 1));
})();
