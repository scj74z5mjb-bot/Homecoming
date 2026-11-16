// P: sin internet después de la primera visita. Recarga, cada pestaña, las hojas principales, guía, encuesta, sticker grande.
// Sin red = el servidor corta toda conexión (down=1): así lo que llega al log es lo que la app intentó pedir a la red.
// Segunda pasada con context.setOffline(true) para ver lo que la app hace con navigator.onLine=false.
const C = require('./comun.cjs');
async function recorrido(p, R, etiqueta) {
  const ok = {};
  await p.reload({ waitUntil: 'load', timeout: 30000 }).catch(e => ok.recarga_error = String(e).slice(0, 150));
  await C.dormir(1500);
  ok.marca = await C.marca(p).catch(() => null);
  ok.vista = await p.evaluate(() => ({ view: (document.getElementById('view') || {}).innerText?.slice(0, 80), onb: document.body.classList.contains('onb-mode') })).catch(e => String(e));
  for (const t of ['today', 'debts', 'savings', 'progress']) {
    ok['tab_' + t] = await p.evaluate(async (t) => { tab = t; render(true); await new Promise(r => setTimeout(r, 500)); return { tab, txt: document.getElementById('view').innerText.length, imgsRotas: [...document.images].filter(i => i.complete && i.naturalWidth === 0 && i.src && !i.src.startsWith('data:')).map(i => i.src.replace(location.origin, '')) }; }, t).catch(e => String(e).slice(0, 150));
  }
  const hojas = { mes: 'shMonth()', pagar: 'shPay(S.debts[0].id)', extra: 'shExtra()', deuda: 'shDebt(S.debts[0].id)', yque: 'shWhatIf()', ahorro: "shFund('add')", ajustes: 'shSettings()', album: 'shAlbum()', sticker: "shStk(achievements()[0].id)", calendario: 'shCal()', contanos: 'shFb()', instalar_iphone: 'shInst()' };
  for (const [k, js] of Object.entries(hojas)) {
    ok['hoja_' + k] = await p.evaluate(async (js) => { try { closeSheet(true); } catch (e) {} await new Promise(r => setTimeout(r, 200)); try { (0, eval)(js); } catch (e) { return 'error: ' + e; } await new Promise(r => setTimeout(r, 900)); const sh = document.getElementById('sheet'); const r = { abierta: !!sh && sh.classList.contains('open'), h3: (sh && sh.querySelector('h3,h2') || {}).textContent?.slice(0, 50), imgsRotas: [...(sh ? sh.querySelectorAll('img') : [])].filter(i => i.complete && i.naturalWidth === 0 && !i.src.startsWith('data:')).map(i => i.src.replace(location.origin, '')) }; try { closeSheet(true); } catch (e) {} return r; }, js).catch(e => String(e).slice(0, 150));
  }
  // sticker grande: stk/stk-NN.webp
  ok.stk_grande = await p.evaluate(async () => { const r = await fetch('stk/stk-01.webp').then(x => x.status).catch(e => 'falla: ' + e.message); return r; });
  // calendario y respaldo bajo /api/: nunca salen de la caché
  ok.api_cal = await p.evaluate(async () => fetch('/api/cal/x').then(x => x.status).catch(e => 'falla: ' + e.message));
  R[etiqueta] = ok;
}
(async () => {
  await C.publicar('A');
  const b = await C.lanzar(); const ctx = await C.contexto(b); const p = await ctx.newPage(); const err = []; C.vigilar(p, 't3', err);
  await p.goto(C.BASE, { waitUntil: 'load', timeout: 120000 }); await C.esperarSW(p);
  await p.click('[data-action=onb-demo]'); await C.dormir(800);
  const R = { caches: await C.cachesInfo(p) };
  // pasada 1: servidor caído
  await C.ctl('down=1'); await C.log(true);
  await recorrido(p, R, 'servidor_caido');
  // guía y encuesta como navegación
  for (const u of ['guia.html', 'encuesta.html', 'index.html', '?x=1', 'no-existe.html']) {
    const r = await p.goto(C.BASE + u, { waitUntil: 'load', timeout: 20000 }).then(x => ({ status: x && x.status(), fromSW: x && x.fromServiceWorker(), titulo: null })).catch(e => ({ error: String(e).slice(0, 120) }));
    r.titulo = await p.title().catch(() => null); R['nav_' + u] = r;
  }
  R.intentos_de_red_sin_internet = (await C.log()).map(e => e.url);
  await C.ctl('down=0');
  // pasada 2: navigator.onLine=false
  await p.goto(C.BASE, { waitUntil: 'load' }); await C.dormir(500);
  await ctx.setOffline(true);
  const fallas = []; p.on('requestfailed', r => fallas.push(r.url().replace(/^http:\/\/localhost:8302/, '') + ' ' + (r.failure() || {}).errorText));
  await recorrido(p, R, 'offline_navegador');
  R.requestfailed_offline = fallas;
  await ctx.setOffline(false);
  R.consola = err;
  console.log(JSON.stringify(R, null, 1));
  await b.close();
})();
