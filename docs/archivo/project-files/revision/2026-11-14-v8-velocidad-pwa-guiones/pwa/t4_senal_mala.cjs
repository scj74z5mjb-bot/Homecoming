// P: «señal mala». El SW corre red contra copia con un reloj de 3 s (app/sw.js:15-18).
// Perfil en disco (como un teléfono). Mide desde la recarga hasta que la app dibuja (#view con texto) y cuál copia salió (window.MARCA).
// Casos:
//  1 sin_respuesta_10s           · la red no contesta en 10 s; misma versión
//  2 baja_lento_misma_version    · 150 KB/s; misma versión (el navegador puede revalidar con 304)
//  3 baja_lento_version_nueva    · 150 KB/s; se publicó una versión nueva del index (C): hay que bajar los ~9,3 MB
//  4 se_cuelga_version_nueva     · contesta encabezados y se cuelga; versión nueva publicada
//  5 baja_lento_sin_cache_http   · 150 KB/s; misma versión, pero contexto de incógnito (caché HTTP en memoria, no guarda 9,3 MB)
// 3 repeticiones por caso, tope 25 s, mediana. Uso: node t4_senal_mala.cjs
const C = require('./comun.cjs'); const fs = require('fs');
async function preparar(b, disco) {
  let ctx;
  if (disco) { const d = C.W + '/perfiles/t4'; fs.rmSync(d, { recursive: true, force: true }); ctx = await C.chromium.launchPersistentContext(d, { viewport: { width: 440, height: 956 }, args: ['--disable-gpu'] }); }
  else ctx = await C.contexto(b);
  const p = ctx.pages()[0] || await ctx.newPage();
  await p.goto(C.BASE, { waitUntil: 'load' }); await C.esperarSW(p); await p.click('[data-action=onb-demo]'); await C.dormir(800);
  return { ctx, p };
}
async function medir(p, q, nueva) {
  await C.publicar('A'); await p.goto(C.BASE, { waitUntil: 'load', timeout: 90000 }).catch(() => {}); await C.dormir(600);
  if (nueva) await C.publicar(nueva);
  await C.ctl(q); await C.log(true);
  const t0 = Date.now();
  p.reload({ waitUntil: 'commit', timeout: 30000 }).catch(() => {});
  await C.dormir(50);
  let t;
  try { await p.waitForFunction(() => { const v = document.getElementById('view'); return document.readyState !== 'loading' && v && v.innerText.length > 50 && typeof S !== 'undefined' && performance.now() < 60000; }, null, { timeout: 25000, polling: 100 }); t = Date.now() - t0; } catch (e) { t = 'más de 25 s'; }
  const m = await p.evaluate(() => window.MARCA).catch(() => null);
  const L = (await C.log()).filter(e => e.url === '/').map(e => `${e.status}${e.inm ? ' condicional' : ''} ${e.bytes}B`);
  await C.ctl('delay=0&rate=0&stall=0');
  return { t, marca: m, pedidos_raiz: L };
}
(async () => {
  await C.publicar('A'); const b = await C.lanzar(); const R = {};
  const casos = [['sin_respuesta_10s', 'delay=10000', null, true], ['baja_lento_misma_version', 'rate=150000', null, true], ['baja_lento_version_nueva', 'rate=150000', 'C', true], ['se_cuelga_version_nueva', 'stall=1', 'C', true], ['baja_lento_sin_cache_http', 'rate=150000', null, false], ['control_red_normal', 'delay=0', null, true]];
  for (const [nombre, q, nueva, disco] of casos) {
    const { ctx, p } = await preparar(b, disco); const corr = [];
    for (let i = 0; i < 3; i++) corr.push(await medir(p, q, nueva));
    R[nombre] = { corridas: corr, mediana_ms: C.mediana(corr.map(x => x.t).filter(x => typeof x === 'number')), sin_dibujar_en_25s: corr.filter(x => typeof x.t !== 'number').length };
    await ctx.close(); await C.publicar('A');
    console.error(nombre, JSON.stringify(R[nombre]));
  }
  console.log(JSON.stringify(R, null, 1)); await b.close();
})();
